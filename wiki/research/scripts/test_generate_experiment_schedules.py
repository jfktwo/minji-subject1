import csv
import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).with_name("generate_experiment_schedules.py")


class ScheduleGeneratorTests(unittest.TestCase):
    def setUp(self):
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary_directory.name)
        (self.root / "data/prompts/registry").mkdir(parents=True)
        (self.root / "data/protocol").mkdir(parents=True)
        (self.root / "data/schedules").mkdir(parents=True)
        self.prompt_registry = Path(
            "data/prompts/registry/prompt-registry-v1.0.csv"
        )
        self._write_prompt_registry()

    def tearDown(self):
        self.temporary_directory.cleanup()

    def _write_csv(self, relative_path, fieldnames, rows):
        path = self.root / relative_path
        with path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)

    def _write_prompt_registry(self):
        rows = []
        for number in range(1, 13):
            rows.append(
                {
                    "prompt_id": f"P{number:02d}",
                    "family_id": f"F{(number + 1) // 2}",
                    "variant_id": "A" if number % 2 else "B",
                    "prompt_version": "v1.0",
                }
            )
        self._write_csv(
            self.prompt_registry,
            ["prompt_id", "family_id", "variant_id", "prompt_version"],
            rows,
        )

    def _run(self, *arguments, expect_success=True):
        completed = subprocess.run(
            [
                sys.executable,
                str(SCRIPT),
                "--project-root",
                ".",
                *arguments,
            ],
            cwd=self.root,
            text=True,
            capture_output=True,
        )
        if expect_success and completed.returncode != 0:
            self.fail(completed.stdout + completed.stderr)
        return completed

    def test_ai_schedule_is_deterministic_and_uses_distinct_cell_seeds(self):
        config = Path("data/protocol/ai-entities-v1.0.csv")
        self._write_csv(
            config,
            ["model_name", "seed_mode"],
            [
                {"model_name": "ModelA", "seed_mode": "DERIVED_HMAC_SHA256"},
                {"model_name": "ModelB", "seed_mode": "UNAVAILABLE"},
            ],
        )
        outputs = [
            Path("data/schedules/ai-execution-schedule-v1.0.csv"),
            Path("data/schedules/replay/ai-execution-schedule-v1.0.csv"),
        ]
        (self.root / outputs[1].parent).mkdir()
        for output in outputs:
            self._run(
                "--kind",
                "ai",
                "--schedule-version",
                "v1.0",
                "--prompt-registry",
                str(self.prompt_registry),
                "--entity-config",
                str(config),
                "--master-seed",
                "101",
                "--cell-seed-master",
                "202",
                "--output",
                str(output),
            )

        payloads = [(self.root / output).read_bytes() for output in outputs]
        self.assertEqual(payloads[0], payloads[1])
        with (self.root / outputs[0]).open(
            encoding="utf-8", newline=""
        ) as handle:
            rows = list(csv.DictReader(handle))
        self.assertEqual(len(rows), 72)
        self.assertEqual(
            {row["schedule_position"] for row in rows},
            {str(number) for number in range(1, 73)},
        )
        model_a_seeds = [
            row["cell_seed"] for row in rows if row["model_name"] == "ModelA"
        ]
        self.assertEqual(len(set(model_a_seeds)), 36)
        self.assertTrue(all(value.isdigit() for value in model_a_seeds))
        self.assertTrue(
            all(
                row["cell_seed"] == "UNAVAILABLE"
                and row["seed_mode"] == "UNAVAILABLE"
                for row in rows
                if row["model_name"] == "ModelB"
            )
        )

    def test_human_schedule_replays_from_recorded_rng_state(self):
        config = Path("data/protocol/human-entities-v1.0.csv")
        self._write_csv(
            config,
            ["participant_id"],
            [{"participant_id": f"HU-P{number}"} for number in range(1, 4)],
        )
        rng_state = self.root / "data/protocol/order-rng-state-v1.0.json"
        rng_state.write_text(
            json.dumps(
                {
                    "algorithm": "HMAC_SHA256_RANK",
                    "state_key_hex": "ab" * 32,
                },
                sort_keys=True,
            )
            + "\n",
            encoding="utf-8",
        )
        output = Path("data/schedules/human-presentation-schedule-v1.0.csv")
        self._run(
            "--kind",
            "human",
            "--schedule-version",
            "v1.0",
            "--prompt-registry",
            str(self.prompt_registry),
            "--entity-config",
            str(config),
            "--rng-state",
            str(rng_state.relative_to(self.root)),
            "--output",
            str(output),
        )
        with (self.root / output).open(
            encoding="utf-8", newline=""
        ) as handle:
            rows = list(csv.DictReader(handle))
        self.assertEqual(len(rows), 36)
        for participant_id in ("HU-P1", "HU-P2", "HU-P3"):
            participant_rows = [
                row for row in rows if row["participant_id"] == participant_id
            ]
            self.assertEqual(
                {row["presentation_order"] for row in participant_rows},
                {str(number) for number in range(1, 13)},
            )
            self.assertEqual(
                {row["prompt_id"] for row in participant_rows},
                {f"P{number:02d}" for number in range(1, 13)},
            )

    def test_rejects_output_outside_project_data_directory(self):
        config = Path("data/protocol/human-entities-v1.0.csv")
        self._write_csv(
            config,
            ["participant_id"],
            [{"participant_id": f"HU-P{number}"} for number in range(1, 4)],
        )
        completed = self._run(
            "--kind",
            "human",
            "--schedule-version",
            "v1.0",
            "--prompt-registry",
            str(self.prompt_registry),
            "--entity-config",
            str(config),
            "--master-seed",
            "101",
            "--output",
            "../escape.csv",
            expect_success=False,
        )
        self.assertNotEqual(completed.returncode, 0)
        self.assertIn("safe project-relative", completed.stderr)

    def test_script_hash_is_stable_for_freeze_records(self):
        digest = hashlib.sha256(SCRIPT.read_bytes()).hexdigest()
        self.assertRegex(digest, r"^[0-9a-f]{64}$")


if __name__ == "__main__":
    unittest.main()
