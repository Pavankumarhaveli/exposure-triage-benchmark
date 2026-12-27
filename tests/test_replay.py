"""The two measured runs are historical fixtures, not expected future predictions."""
import json
import unittest

from triage.data import ROOT, load_cases, units
from triage.model import fingerprint
from triage.report import compare


class Reproduction(unittest.TestCase):
    def test_published_snapshots(self):
        expected = {k: fingerprint(bundle) for k, bundle in units()}
        runs = []
        for filename in ("trace.json", "repeat.json"):
            capture = json.loads((ROOT / "reports" / filename).read_text())
            observations = capture["observations"]
            self.assertEqual({k: r["fingerprint"] for k, r in observations.items()}, expected)
            outcomes = compare(capture, load_cases())
            conflicts = [r["key"] for item in outcomes for r in item["rows"]
                         if r["check"] != "supported"]
            self.assertEqual(conflicts, ["B/12:08/S"])
            self.assertEqual(outcomes[3]["suggested"]["new"], 1)
            self.assertEqual(outcomes[3]["assisted"]["new"], 0)
            runs.append(capture)
        self.assertNotEqual(runs[0]["run"], runs[1]["run"])
        labels = [{k: r["label"] for k, r in t["observations"].items()} for t in runs]
        self.assertEqual(labels[0], labels[1])
