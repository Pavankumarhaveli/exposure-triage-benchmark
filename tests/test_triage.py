"""Policy contracts for three openings, their handovers and seven replay families."""
import json
import unittest
from copy import deepcopy

from triage.controls import response, treasury
from triage.data import ROOT, load_cases, snapshot
from triage.policy import assess, plan
from triage.report import compare


class Exercise(unittest.TestCase):
    def setUp(self):
        self.a, self.b, self.c = load_cases()
        self.trace = json.loads((ROOT / "reports" / "trace.json").read_text())

    def test_six_checkpoints(self):
        expected = [(0, 0, 0), (1, 1, 1), (1, 1, 1), (1, 0, 0), (3, 2, 2), (2, 0, 2)]
        results = compare(self.trace, [self.a, self.b, self.c])
        for arm in ("rules", "assisted"):
            self.assertEqual([tuple(x[arm][k] for k in ("urgent", "new", "slots"))
                              for x in results], expected)
        self.assertEqual([row["decision"] for row in results[1]["rows"]], ["propose", "act"])
        self.assertEqual([row["review"] for row in results[1]["rows"]], ["11:20", "11:26"])
        self.assertEqual(results[1]["assisted"]["work"][0]["ack_by"], "11:16")
        self.assertEqual(results[3]["assisted"]["holds"], 1)
        work = results[4]["rules"]["work"]
        self.assertEqual([j["id"] for j in work], ["X", "Y", "Z"])
        self.assertEqual(work[-1]["ack_from"], "Exposure Duty Manager")
        self.assertEqual(results[-1]["rows"][-1]["until"], "13:25")

    def test_t1_rename(self):
        self.a["assets"][1]["display"] = "Renamed"
        rows = assess(self.a, "11:00")
        self.assertEqual([r["decision"] for r in rows], ["propose", "propose"])

    def test_t2_superseded_approval(self):
        self.a["records"].extend([
            dict(id="R2", observed="11:06", type="request", scope="CA01 CA02 CA03",
                 revision="CA-R2", text="Revised request"),
            dict(id="old", observed="11:12", type="approve", authority="exposure",
                 revision="CA-R1", scope="CA01 CA02 CA03 CA04", text="Prior membership"),
            dict(id="new-job", observed="11:06", type="assignment", scope="CA05",
                 ack="11:10", text="Card Platform assigned")
        ])
        rows = assess(self.a, "11:12")
        self.assertEqual([r["decision"] for r in rows], ["propose", "act"])
        self.assertEqual(plan(rows, "11:12")["new"], 0)
        self.assertEqual(rows[1]["receipt"], "11:10")

    def test_t3_missing_proof_and_manager(self):
        x = response("12:10", start="12:00", deadline="12:15")
        self.assertEqual(x["reply_by"], "12:15")
        self.assertEqual(response("12:15", start="12:10", manager=True,
                                  deadline="12:15")["escalate"], "Shift Director")
        result = treasury("12:15")
        self.assertTrue(result["business_missed"])
        self.assertEqual((result["proof_slot"], result["next"]), (1, "Cloud Assurance"))

    def test_t4_authority(self):
        for choice, owner in [(None, "Deputy Exposure Approver"), ("accepted", None),
                              ("refused", "Exposure Reviewer")]:
            state = treasury("12:15", proof="12:08", reduction=choice,
                             decision="12:12" if choice else None, deferred="12:15")
            self.assertEqual(state["next"], owner)
            self.assertEqual(state["urgent"], choice != "accepted")
            self.assertEqual(state["access"], "deferred")
            self.assertEqual(state["business_due"], "12:35")
            self.assertFalse(state["business_missed"])
            self.assertEqual(state["proof_slot"], 0)
        with self.assertRaises(ValueError):
            treasury("12:15", reduction="accepted", decision="12:12")

    def test_t5_only_late_recipient(self):
        for missing in ("X", "Y", "manager"):
            late = {}
            for target in ("X", "Y", "manager"):
                r = response("13:10", start="13:00", manager=target == "manager",
                             receipt=None if target == missing else "13:09")
                if "escalate" in r:
                    late[target] = r["escalate"]
            self.assertEqual(late, {missing: "Shift Director" if missing == "manager"
                                   else "Exposure Duty Manager"})

    def test_t6_expiry_and_capacity(self):
        self.assertEqual(assess(self.c, "13:05")[-1]["decision"], "act")
        self.assertEqual(assess(self.c, "13:24")[-1]["decision"], "defer")
        full = assess(self.c, "13:25")
        self.assertEqual(full[-1]["decision"], "act")
        for slots, expected, recipient in [(full, "overflow", "Exposure Duty Manager"),
                                           (full[1:], "dispatch", "Cards Engineering")]:
            outcome = plan(slots, "13:25")
            z = outcome["work"][-1]
            self.assertEqual((z["state"], z["ack_by"], z["ack_from"], z["due"]),
                             (expected, "13:35", recipient, "13:40"))
            self.assertEqual(outcome["slots"], 2)
            self.assertEqual(next(j for j in outcome["work"] if j["id"] == "Y")["due"], "13:20")

    def test_t7_shared_approval(self):
        for a in self.c["assets"][1:]:
            a.update(job="CH-7", executor="Platform Operations")
        work = plan(assess(self.c, "13:00"), "13:00")["work"]
        self.assertEqual([j["id"] for j in work], ["X", "CH-7"])
        self.assertEqual(work[1]["subjects"], ["Y", "Z"])
        self.assertEqual(work[1]["due"], "13:20")

    def test_missing_stale_or_invalid_trace_preserves_work(self):
        for evidence in ({}, {"label": "clear", "fingerprint": "obsolete"}):
            row = assess(self.c, "13:00", {"C/13:00/X": evidence})[0]
            self.assertEqual((row["check"], row["decision"]), ("fallback", "act"))

    def test_false_clearance_challenged(self):
        trace = deepcopy(self.trace["observations"])
        trace["C/13:00/X"]["label"] = "clear"
        row = assess(self.c, "13:00", trace)[0]
        self.assertEqual((row["proposal"], row["decision"], row["check"]),
                         ("propose", "act", "challenge"))

    def test_clock_and_scope(self):
        b = list(snapshot(self.b, "12:00"))[0][1]
        self.assertTrue({"B5", "B4", "HB"}.isdisjoint(r["id"] for r in b))
        self.assertEqual(response("13:10", start="13:00", receipt="13:10")["status"],
                         "acknowledged")
        self.assertEqual(response("13:25", start="13:25", receipt="13:06")["status"], "pending")
        self.c["assets"].append(self.c["assets"][0])
        with self.assertRaises(ValueError):
            assess(self.c, "13:00")
