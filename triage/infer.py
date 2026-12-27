"""Capture CPU model observations, independent of grades and policy outputs."""
import json
import os
import platform
from importlib.metadata import version
from pathlib import Path

from .data import units
from .model import EvidenceReader, MODEL, REVISION


def main():
    reader = EvidenceReader()
    results = {}
    for key, evidence in units():
        results[key] = reader.classify(evidence)
        print("Classified", key, results[key]["label"], flush=True)
    trace = {"model": MODEL, "revision": REVISION,
             "commit": os.getenv("GITHUB_SHA"), "run": os.getenv("GITHUB_RUN_ID"),
             "python": platform.python_version(),
             "packages": {p: version(p) for p in ("torch", "transformers", "tokenizers", "safetensors")},
             "observations": results}
    path = Path("reports/live.json")
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(trace, indent=2) + "\n")
    print("OBSERVATIONS", json.dumps(trace, separators=(",", ":")))


if __name__ == "__main__":
    main()
