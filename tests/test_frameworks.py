import csv
import tempfile
import unittest
from pathlib import Path
from copy import deepcopy
from grc_slice.experiment import ROOT, inputs, assess, read
from grc_slice.frameworks import evaluate, export_packages, report


class FrameworkTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = inputs()
        cls.profiles = read(ROOT / "fixtures/framework_profiles.json")
        cls.results = {x["case"]: x for x in report(cls.data, cls.profiles)["cases"]}

    def rows(self, case):
        return {x["claim_id"]: x for x in self.results[case]["claims"]}

    def test_duplicates_link_to_same_receipt(self):
        row = self.results["F01"]
        self.assertEqual((row["eligible_claims"], row["unique_eligible_receipts"]), (4, 2))
        r = self.rows("F01")
        self.assertEqual(r["IS-01"]["eligible_receipt"], r["SO-01"]["eligible_receipt"])
        self.assertEqual(r["IS-02"]["eligible_receipt"], r["SO-02"]["eligible_receipt"])

    def test_scope_period_partial_unmapped(self):
        for case in self.results:
            r = self.rows(case)
            for claim, expected in {"AI-01":"UNKNOWN","SO-03":"UNKNOWN","SO-04":"PARTIAL_NOT_ASSESSED",
                                    "AI-02":"NOT_ASSESSED","AI-03":"NOT_ASSESSED","IS-03":"NOT_ASSESSED"}.items():
                self.assertEqual(r[claim]["status"], expected)
                self.assertIsNone(r[claim]["eligible_receipt"])

    def test_failure_unknown_exception_retest(self):
        for case, claim, expected in [("F04","SO-01","FAIL"),("F04","SO-02","FAIL"),("F05","SO-01","PASS"),
                                      ("F06","SO-01","UNKNOWN"),("F11","SO-02","EXCEPTION")]:
            self.assertEqual(self.rows(case)[claim]["status"], expected)

    def test_stale_control_version_not_reused(self):
        case = self.data["workload"][0]
        receipts = deepcopy(assess(case, self.data["catalog"], self.data["model"])["receipts"])
        receipts[0]["control_version"] = 2
        row = evaluate(case, receipts, self.profiles)
        self.assertEqual(row["claims"][0]["status"], "UNKNOWN")
        self.assertIsNone(row["claims"][0]["eligible_receipt"])

    def test_package_shape_only(self):
        with tempfile.TemporaryDirectory() as directory:
            export_packages(self.profiles, directory)
            count = 0
            for path in Path(directory).glob("*.csv"):
                with path.open(newline="", encoding="utf-8") as handle:
                    rows = list(csv.reader(handle))
                self.assertTrue(all(len(r) == 7 and all(r) for r in rows))
                count += len(rows) - 1
            self.assertEqual(count, 10)

if __name__ == "__main__":
    unittest.main()
