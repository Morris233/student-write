"""Run paired Codex CLI trials and retain raw logs for local review."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import itertools
import json
import shutil
import subprocess
from pathlib import Path


HERE = Path(__file__).resolve().parent
SKILL = HERE.parent / "skills" / "student-write"


def run_trial(trial: tuple[dict, str], output: Path, model: str) -> dict:
    case, arm = trial
    trial_id = f"{case['id']}-{arm}"
    work = output / "work" / trial_id
    work.mkdir(parents=True)
    subprocess.run(["git", "init", "-q", str(work)], check=True)
    if arm == "B":
        shutil.copytree(SKILL, work / ".agents" / "skills" / SKILL.name)

    prompt = f"{case['prompt']}\n\n任务材料：{case['context']}"
    if case["expected_trigger"] == "explicit":
        prompt = "$student-write\n" + prompt
    (output / f"{trial_id}.input.txt").write_text(prompt, encoding="utf-8")
    command = [
        "codex", "exec", "--ignore-user-config", "--ephemeral", "--sandbox", "read-only",
        "--json", "--model", model, "-",
    ]
    with (output / f"{trial_id}.jsonl").open("wb") as trace, (
        output / f"{trial_id}.stderr.txt"
    ).open("wb") as errors:
        try:
            result = subprocess.run(
                command, cwd=work, input=prompt.encode(), stdout=trace, stderr=errors,
                timeout=180, check=False,
            )
            status = result.returncode
        except subprocess.TimeoutExpired:
            status = "timeout"
    print(f"{trial_id}: {status}", flush=True)
    return {"id": case["id"], "arm": arm, "exit_code": status}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", required=True)
    parser.add_argument("--ids", nargs="+", help="selected case IDs (default: all cases)")
    parser.add_argument("--jobs", type=int, choices=range(1, 5), default=1)
    parser.add_argument("--output", type=Path, required=True, help="new run directory")
    args = parser.parse_args()

    cases = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))
    if args.ids:
        unknown = set(args.ids) - {case["id"] for case in cases}
        if unknown:
            parser.error(f"unknown case IDs: {', '.join(sorted(unknown))}")
        cases = [case for case in cases if case["id"] in args.ids]
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=False)
    manifest = {
        "started_utc": datetime.now(timezone.utc).isoformat(),
        "cli_version": subprocess.check_output(["codex", "--version"], text=True).strip(),
        "model_requested": args.model,
        "jobs": args.jobs,
        "ids": [case["id"] for case in cases],
    }
    manifest_path = output / "manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    with ThreadPoolExecutor(max_workers=args.jobs) as executor:
        trials = itertools.product(cases, ("A", "B"))
        results = list(executor.map(lambda trial: run_trial(trial, output, args.model), trials))
    manifest["results"] = results
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    raise SystemExit(any(result["exit_code"] != 0 for result in results))


if __name__ == "__main__":
    main()
