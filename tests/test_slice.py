import unittest
from copy import deepcopy
from grc_slice.core import evaluate_case,seal
from grc_slice.risk import decision,validate
from grc_slice.experiment import inputs,bundle,verify,score,maintenance,assess
from grc_slice.sql_reference import sql_rule

class SliceTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data=inputs()
    def case(self,id):
        return deepcopy(next(x for x in self.data["workload"] if x["id"]==id))
    def test_expected_python(self):
        b=bundle(self.data);s=score(b["results"],self.data["expected"])
        self.assertEqual((s["correct_claims"],s["claims"],s["correct_decisions"],s["false_passes"],s["correct_unknowns"]),(40,40,20,0,11))
    def test_reference_sql(self):
        b=bundle(self.data,"sqlite");s=score(b["results"],self.data["expected"])
        self.assertEqual((s["correct_claims"],s["correct_decisions"],s["false_passes"]),(40,20,0))
    def test_determinism_and_replay(self):
        b=bundle(self.data);self.assertEqual(b,bundle(self.data));self.assertTrue(verify(b))
        b["results"][0]["receipts"][0]["result"]="FAIL";self.assertFalse(verify(b))
        b["bundle_digest"]=seal({k:v for k,v in b.items() if k!="bundle_digest"});self.assertFalse(verify(b))
    def test_seal_not_sufficiency(self):
        for cid in ("F07","F08","F09","F16","F17"):
            r=evaluate_case(self.case(cid),self.data["catalog"])
            self.assertTrue(any(x["result"]=="UNKNOWN" for x in r))
    def test_invalid_catalog(self):
        c=deepcopy(self.data["catalog"]);c["controls"][0]["required_sources"]=[]
        with self.assertRaises(ValueError):evaluate_case(self.case("F01"),c)
    def test_malformed_iam(self):
        f=self.case("F01");s=f["sources"]["iam"];s["records"][0]["enabled"]="true"
        s["digest"]=seal({k:v for k,v in s.items() if k!="digest"})
        self.assertEqual(evaluate_case(f,self.data["catalog"])[0]["result"],"UNKNOWN")
    def test_risk_link(self):
        c,m=self.data["catalog"],self.data["model"]
        ds=[assess(self.case(id),c,m)["decision"] for id in ("F01","F04","F05","F06","F11")]
        self.assertLess(ds[0]["current"]["mean_annual_loss"],ds[1]["current"]["mean_annual_loss"])
        self.assertEqual(ds[0]["current"],ds[2]["current"])
        self.assertEqual([x["recommendation"] for x in ds],["MONITOR","RECOMMEND_TREATMENT","MONITOR","INVESTIGATE","REVIEW_EXCEPTION"])
        self.assertTrue(all(x["approval"].startswith("NOT_GRANTED") for x in ds))
        self.assertEqual(ds[1]["expected_loss_avoided"],round(ds[1]["current"]["mean_annual_loss"]-ds[1]["assumed_post_treatment"]["mean_annual_loss"],2))
    def test_unknown_does_not_hide_known_failure(self):
        f=self.case("F02");del f["sources"]["changes"]
        d=assess(f,self.data["catalog"],self.data["model"])["decision"]
        self.assertEqual(d["assumed_state"],"degraded")
        self.assertEqual(d["recommendation"],"INVESTIGATE_AND_TREAT_KNOWN_FAILURE")
        self.assertEqual(d["known_failed_controls"],["AC-001"])
        self.assertEqual(d["unresolved_controls"],["CM-001"])
    def test_exception_not_pass(self):
        c=self.data["catalog"]
        self.assertEqual(evaluate_case(self.case("F11"),c)[1]["result"],"EXCEPTION")
        self.assertEqual(evaluate_case(self.case("F12"),c)[1]["result"],"FAIL")
    def test_risk_scope(self):
        c,m=self.data["catalog"],deepcopy(self.data["model"]);m["scope"]="other"
        f=self.case("F01")
        with self.assertRaises(ValueError):decision(f,evaluate_case(f,c),m)
    def test_invalid_risk_probability(self):
        m=deepcopy(self.data["model"]);m["conditional_loss_probability"]["effective"]=[0,.1,1.2]
        with self.assertRaises(ValueError):validate(m)
    def test_change_drills(self):
        for backend in ("python","sqlite"):
            self.assertTrue(all(r["pass"] for r in maintenance(self.data,backend)))
    def test_closure_is_only_proposed(self):
        b=bundle(self.data)
        ts=b["synthetic_retest"]["transitions"];self.assertEqual(len(ts),2)
        self.assertTrue(all(t["disposition"]=="PROPOSE_CLOSURE_PENDING_REVIEW" and t["approval"]=="NOT_GRANTED" for t in ts))
    def test_empty_population_is_not_pass(self):
        r=evaluate_case(self.case("F20"),self.data["catalog"])
        self.assertEqual([x["result"] for x in r],["UNKNOWN","UNKNOWN"])
    def test_missing_evidence_never_passes(self):
        for cid in ("F06","F10"):
            r=evaluate_case(self.case(cid),self.data["catalog"])
            self.assertIn("UNKNOWN",[x["result"] for x in r])

if __name__=="__main__":unittest.main()
