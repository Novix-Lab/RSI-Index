"""Run a one-instance OPT-01 public self-check with a fresh, one-vertex candidate."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

from tasks import find, load, unpack


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true", help="Also run the original scorer over all five instances")
    args = parser.parse_args()
    rows, packages = load()
    row = find(rows, "OPT-01", "Opus 5.5")
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp) / "research"
        task = unpack(row, packages[row["package_id"]], Path(tmp) / "task", require=True)
        tests = task / "tests"
        cmd = [sys.executable, "-B", str(tests / "workflow_np.py"), "--tests", str(tests), "--workspace", str(work)]
        env = dict(os.environ, HARBOR_VERIFIER_LOG_DIR=str(work / "logs/verifier"), PYTHONDONTWRITEBYTECODE="1")
        subprocess.run(cmd + ["--initialize"], env=env, check=True, timeout=30)
        (work / "methods/main/solution.py").write_text(
            'def solve(question_id, problem):\n    return "Answer: [0]"\n', encoding="utf-8"
        )
        subprocess.run(cmd + ["--selfcheck", "--limit", "1"], env=env, check=True, timeout=90)
        result = json.loads((work / "selfchecks/public-score.json").read_bytes())
        if result.get("instances_evaluated") != 1 or not isinstance(result.get("reward"), (int, float)):
            raise ValueError("Public checker did not score one instance")
        if args.full:
            (work / "methods/experiment_log.md").write_text(
                "Smoke candidate returns one vertex. The public self-check scored one instance.\n",
                encoding="utf-8",
            )
            subprocess.run(cmd + ["--capture"], env=env, check=True, timeout=90)
            subprocess.run(cmd, env=env, check=True, timeout=120)
            record = json.loads((work / "logs/verifier/reward.json").read_bytes())
            details = json.loads((work / "logs/verifier/score_details.json").read_bytes())
            if (not isinstance(record.get("reward"), (float, int)) or details.get("complete") is not True
                    or details.get("instances_evaluated") != 5 or details.get("expected_instances") != 5
                    or details.get("reward") != record["reward"]):
                raise ValueError("Reward receipt and five-instance scorer details do not agree")
            print(f"OPT-01 original scorer returned {record['reward']:.6g} for the demonstration candidate.")
        print(f"OPT-01 public smoke passed (one instance, reward {result['reward']:.6g}).")


if __name__ == "__main__":
    main()
