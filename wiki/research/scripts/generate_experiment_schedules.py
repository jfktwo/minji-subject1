#!/usr/bin/env python3
"""Generate canonical deterministic schedules for the discourse experiment."""

import argparse
import csv
import hashlib
import hmac
import json
import re
import sys
from pathlib import Path


GENERATOR_VERSION = "v1.0"
PROMPT_IDS = tuple(f"P{number:02d}" for number in range(1, 13))
RUN_IDS = ("1", "2", "3")
AI_FIELDS = (
    "schedule_position",
    "model_name",
    "prompt_id",
    "repetition",
    "seed_mode",
    "cell_seed",
)
HUMAN_FIELDS = (
    "schedule_position",
    "participant_id",
    "presentation_order",
    "prompt_id",
)


def fail(message):
    raise SystemExit(f"ERROR {message}")


def sha256_bytes(payload):
    return hashlib.sha256(payload).hexdigest()


def safe_relative_path(root, raw_value, allowed_prefix, *, must_exist):
    path = Path(raw_value)
    if path.is_absolute() or ".." in path.parts or path.as_posix() != raw_value:
        fail(f"{raw_value!r} must be a safe project-relative path")
    if not path.parts or tuple(path.parts[: len(allowed_prefix)]) != allowed_prefix:
        expected = "/".join(allowed_prefix) + "/"
        fail(f"{raw_value!r} must be under {expected}")
    resolved = (root / path).resolve()
    try:
        resolved.relative_to(root)
    except ValueError:
        fail(f"{raw_value!r} escapes the project root")
    if must_exist and not resolved.is_file():
        fail(f"input file not found: {raw_value}")
    if not must_exist and resolved.exists():
        fail(f"output already exists: {raw_value}")
    return path, resolved


def read_csv(path, label):
    try:
        with path.open("r", encoding="utf-8", newline="") as handle:
            reader = csv.DictReader(handle, strict=True)
            headers = reader.fieldnames or []
            if len(headers) != len(set(headers)):
                fail(f"{label} has duplicate headers")
            return headers, list(reader)
    except UnicodeDecodeError:
        fail(f"{label} is not UTF-8")


def expected_family_variant(prompt_id):
    number = int(prompt_id[1:])
    return f"F{(number + 1) // 2}", "A" if number % 2 else "B"


def read_prompt_registry(path, schedule_version):
    match = re.fullmatch(r"prompt-registry-(v[0-9]+\.[0-9]+)\.csv", path.name)
    if not match or match.group(1) != schedule_version:
        fail("prompt registry filename/version mismatch")
    headers, rows = read_csv(path, "prompt registry")
    required = {"prompt_id", "family_id", "variant_id", "prompt_version"}
    if not required.issubset(headers):
        fail(f"prompt registry missing headers: {sorted(required - set(headers))}")
    if len(rows) != 12:
        fail(f"prompt registry must contain 12 rows, found {len(rows)}")
    seen = set()
    for line_number, row in enumerate(rows, start=2):
        prompt_id = row["prompt_id"]
        if prompt_id not in PROMPT_IDS or prompt_id in seen:
            fail(f"prompt registry line {line_number}: invalid or duplicate prompt")
        if (row["family_id"], row["variant_id"]) != expected_family_variant(
            prompt_id
        ):
            fail(f"prompt registry line {line_number}: family/variant mismatch")
        if row["prompt_version"] != schedule_version:
            fail(f"prompt registry line {line_number}: version mismatch")
        seen.add(prompt_id)
    if seen != set(PROMPT_IDS):
        fail("prompt registry IDs must be exactly P01-P12")
    return tuple(sorted(seen))


def read_ai_entities(path, schedule_version):
    match = re.fullmatch(r"ai-entities-(v[0-9]+\.[0-9]+)\.csv", path.name)
    if not match or match.group(1) != schedule_version:
        fail("AI entity config filename/version mismatch")
    headers, rows = read_csv(path, "AI entity config")
    if headers != ["model_name", "seed_mode"]:
        fail("AI entity config header must be model_name,seed_mode")
    if len(rows) != 2:
        fail("AI entity config must contain exactly two models")
    models = []
    for line_number, row in enumerate(rows, start=2):
        model_name = row["model_name"]
        seed_mode = row["seed_mode"]
        if (
            not model_name
            or model_name != model_name.strip()
            or "\0" in model_name
            or model_name in {item[0] for item in models}
        ):
            fail(f"AI entity config line {line_number}: invalid model_name")
        if seed_mode not in {"DERIVED_HMAC_SHA256", "UNAVAILABLE"}:
            fail(f"AI entity config line {line_number}: invalid seed_mode")
        models.append((model_name, seed_mode))
    return tuple(sorted(models))


def read_human_entities(path, schedule_version):
    match = re.fullmatch(r"human-entities-(v[0-9]+\.[0-9]+)\.csv", path.name)
    if not match or match.group(1) != schedule_version:
        fail("human entity config filename/version mismatch")
    headers, rows = read_csv(path, "human entity config")
    if headers != ["participant_id"]:
        fail("human entity config header must be participant_id")
    participants = [row["participant_id"] for row in rows]
    if len(participants) != 3 or len(set(participants)) != 3:
        fail("human entity config must contain three distinct participants")
    if any(
        re.fullmatch(r"HU-P[A-Za-z0-9][A-Za-z0-9._-]*", value) is None
        for value in participants
    ):
        fail("human entity config contains an invalid participant_id")
    return tuple(sorted(participants))


def order_key_from_args(root, master_seed, rng_state):
    if master_seed is not None:
        if re.fullmatch(r"[0-9]+", master_seed) is None:
            fail("master seed must be a nonnegative integer")
        return master_seed.encode("ascii")
    _relative, resolved = safe_relative_path(
        root, rng_state, ("data",), must_exist=True
    )
    try:
        state = json.loads(resolved.read_text(encoding="utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        fail("RNG state must be valid UTF-8 JSON")
    if set(state) != {"algorithm", "state_key_hex"}:
        fail("RNG state must contain only algorithm and state_key_hex")
    if state["algorithm"] != "HMAC_SHA256_RANK":
        fail("unsupported RNG state algorithm")
    state_key = state["state_key_hex"]
    if not isinstance(state_key, str) or re.fullmatch(
        r"[0-9a-f]{64}", state_key
    ) is None:
        fail("RNG state key must be 64 lowercase hexadecimal characters")
    return bytes.fromhex(state_key)


def ranked(order_key, label, values):
    def key(value):
        canonical = "\0".join(value)
        digest = hmac.new(
            order_key,
            f"{label}\0{canonical}".encode("utf-8"),
            hashlib.sha256,
        ).digest()
        return digest, value

    return sorted(values, key=key)


def derive_cell_seed(master_seed, model_name, prompt_id, run_id):
    message = "\0".join((model_name, prompt_id, run_id)).encode("utf-8")
    digest = hmac.new(
        str(master_seed).encode("ascii"), message, hashlib.sha256
    ).digest()
    return int.from_bytes(digest[:8], "big") & ((1 << 63) - 1)


def build_ai_schedule(models, prompts, order_key, cell_seed_master):
    derived_models = {
        model_name
        for model_name, seed_mode in models
        if seed_mode == "DERIVED_HMAC_SHA256"
    }
    if derived_models:
        if re.fullmatch(r"[0-9]+", cell_seed_master or "") is None:
            fail("derived AI models require a numeric cell seed master")
        cell_seed_master_value = int(cell_seed_master)
    else:
        if cell_seed_master != "UNAVAILABLE":
            fail("all-unavailable AI models require UNAVAILABLE cell seed master")
        cell_seed_master_value = None
    mode_by_model = dict(models)
    cells = [
        (model_name, prompt_id, run_id)
        for model_name, _seed_mode in models
        for prompt_id in prompts
        for run_id in RUN_IDS
    ]
    ordered = ranked(order_key, "ai-schedule-order", cells)
    rows = []
    used_seeds = set()
    for position, (model_name, prompt_id, run_id) in enumerate(
        ordered, start=1
    ):
        seed_mode = mode_by_model[model_name]
        if seed_mode == "UNAVAILABLE":
            cell_seed = "UNAVAILABLE"
        else:
            cell_seed = str(
                derive_cell_seed(
                    cell_seed_master_value, model_name, prompt_id, run_id
                )
            )
            if cell_seed in used_seeds:
                fail("derived cell seed collision")
            used_seeds.add(cell_seed)
        rows.append(
            {
                "schedule_position": position,
                "model_name": model_name,
                "prompt_id": prompt_id,
                "repetition": run_id,
                "seed_mode": seed_mode,
                "cell_seed": cell_seed,
            }
        )
    return rows


def build_human_schedule(participants, prompts, order_key):
    cells = []
    for participant_id in participants:
        participant_prompts = ranked(
            order_key,
            f"human-presentation-order\0{participant_id}",
            [(prompt_id,) for prompt_id in prompts],
        )
        for presentation_order, (prompt_id,) in enumerate(
            participant_prompts, start=1
        ):
            cells.append((participant_id, str(presentation_order), prompt_id))
    ordered = ranked(order_key, "human-schedule-order", cells)
    return [
        {
            "schedule_position": position,
            "participant_id": participant_id,
            "presentation_order": presentation_order,
            "prompt_id": prompt_id,
        }
        for position, (participant_id, presentation_order, prompt_id) in enumerate(
            ordered, start=1
        )
    ]


def write_schedule(path, fields, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(
            handle, fieldnames=fields, lineterminator="\n"
        )
        writer.writeheader()
        writer.writerows(rows)


def parse_arguments():
    parser = argparse.ArgumentParser()
    parser.add_argument("--project-root", required=True)
    parser.add_argument("--kind", choices=("ai", "human"), required=True)
    parser.add_argument(
        "--schedule-version", required=True, choices=(GENERATOR_VERSION,)
    )
    parser.add_argument("--prompt-registry", required=True)
    parser.add_argument("--entity-config", required=True)
    order_group = parser.add_mutually_exclusive_group(required=True)
    order_group.add_argument("--master-seed")
    order_group.add_argument("--rng-state")
    parser.add_argument("--cell-seed-master")
    parser.add_argument("--output", required=True)
    parser.add_argument(
        "--generator-version", action="version", version=GENERATOR_VERSION
    )
    return parser.parse_args()


def main():
    args = parse_arguments()
    root_input = Path(args.project_root)
    if root_input.is_absolute() or ".." in root_input.parts:
        fail("project root must be a safe relative path")
    root = (Path.cwd() / root_input).resolve()
    if not root.is_dir():
        fail("project root does not exist")
    _prompt_relative, prompt_path = safe_relative_path(
        root, args.prompt_registry, ("data",), must_exist=True
    )
    _config_relative, config_path = safe_relative_path(
        root, args.entity_config, ("data",), must_exist=True
    )
    _output_relative, output_path = safe_relative_path(
        root, args.output, ("data", "schedules"), must_exist=False
    )
    prompts = read_prompt_registry(prompt_path, args.schedule_version)
    order_key = order_key_from_args(root, args.master_seed, args.rng_state)
    if args.kind == "ai":
        expected_name = f"ai-execution-schedule-{args.schedule_version}.csv"
        if output_path.name != expected_name:
            fail("AI output filename/version mismatch")
        models = read_ai_entities(config_path, args.schedule_version)
        rows = build_ai_schedule(
            models, prompts, order_key, args.cell_seed_master
        )
        fields = AI_FIELDS
    else:
        if args.cell_seed_master is not None:
            fail("human schedules do not accept a cell seed master")
        expected_name = (
            f"human-presentation-schedule-{args.schedule_version}.csv"
        )
        if output_path.name != expected_name:
            fail("human output filename/version mismatch")
        participants = read_human_entities(config_path, args.schedule_version)
        rows = build_human_schedule(participants, prompts, order_key)
        fields = HUMAN_FIELDS
    write_schedule(output_path, fields, rows)
    digest = sha256_bytes(output_path.read_bytes())
    print(
        f"PASS schedule generated: kind={args.kind} rows={len(rows)} "
        f"sha256={digest}"
    )


if __name__ == "__main__":
    main()
