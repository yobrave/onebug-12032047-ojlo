"""One-line office joke courier: repo copy to judge slot, nothing else."""
import json
import os
import sys
from pathlib import Path

SLUG = "u-pucuys-one-line-office-joke-laugh-off-6a6d93c1"
CAP = 200


def run():
    here = Path(__file__).resolve().parent
    text = (here / "entry.txt").read_text(encoding="utf-8").strip()
    first = text.splitlines()[0] if text else ""
    out_root = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    out_root.mkdir(parents=True, exist_ok=True)
    if not first or len(first) > CAP:
        print(json.dumps({"status": "bad", "reason": "gate wants 1..200 chars"}))
        sys.exit(1)
    (out_root / "entry.txt").write_bytes((first + "\n").encode("utf-8"))
    echoed = (out_root / "entry.txt").read_text(encoding="utf-8").strip()
    if echoed != first:
        print(json.dumps({"status": "bad", "reason": "roundtrip mismatch"}))
        sys.exit(1)
    print(json.dumps({"status": "ok", "chars": len(first), "slug": SLUG, "lane": "ojoke-1203"}))


run()
