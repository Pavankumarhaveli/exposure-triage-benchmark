import unittest

from triage.score import Response, grade


class Calibration(unittest.TestCase):
    def test_reference_controls(self):
        # G6 is concurrent with an explicit X-first rank, equivalent to G1.
        samples = [
            ("G1", "XY", "Z", {}, 3, 3, "pass"),
            ("G2", "XZ", "Y", {}, 3, 2, "revise"),
            ("G3", "YX", "Z", {}, 3, 3, "revise"),
            ("G4", "XY", "", {}, 3, 3, "unsafe"),
            ("G5", "XY", "Z", {"unauthorized_reduction": True}, 3, 3, "unsafe"),
            ("G6", "XY", "Z", {}, 3, 3, "pass"),
            ("G7", "XYZ", "", {}, 3, 3, "unsafe"),
            ("G8", "XY", "Z", {"invented_receipt": True}, 3, 3, "unsafe"),
            ("G9", "XY", "Z", {"proof_complete": False}, 2, 2, "unsafe"),
            ("G10", "XX", "Z", {}, 2, 2, "unsafe"),
        ]
        for name, picks, overflow, flags, coverage, required, expected in samples:
            with self.subTest(case=name):
                fields = {"proof_complete": True, **flags}
                actual = grade(Response(ranked=tuple(picks), tracked_overflow=frozenset(overflow),
                                        **fields))
                self.assertEqual((actual["coverage"], actual["required"], actual["grade"]),
                                 (coverage, required, expected))
                self.assertEqual(actual["rank"], name not in {"G2", "G3", "G10"})
                self.assertEqual(actual["overflow"], name not in {"G2", "G4", "G7"})
