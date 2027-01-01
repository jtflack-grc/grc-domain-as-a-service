import unittest
from copy import deepcopy
from grc_slice import contracts,review,scale,ibmi
from grc_slice.experiment import ROOT,inputs,assess,read
from grc_slice.core import seal

class Contracts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data=inputs()
        cls.base=contracts.make_contract(cls.data["catalog"],read(ROOT/"fixtures/framework_profiles.json"))
        cls.f=cls.data["workload"][0]
        cls.receipts=assess(cls.f,cls.data["catalog"],cls.data["model"])["receipts"]

    def rows(self,model=None,receipts=None):
        res=contracts.evaluate(self.base if model is None else model,self.f,self.receipts if receipts is None else receipts)
        return {x["claim_id"]:x for x in res["claims"]}

    def test_equivalent_non_equivalent(self):
        r=self.rows()
        self.assertEqual(r["IS-01"]["eligible_receipt"],r["SO-01"]["eligible_receipt"])
        for id,expected in {"AI-01":"UNKNOWN","SO-03":"UNKNOWN","SO-04":"PARTIAL_NOT_ASSESSED",
                            "AI-02":"NOT_ASSESSED","IS-03":"NOT_ASSESSED"}.items():
            self.assertEqual(r[id]["status"],expected)
            self.assertIsNone(r[id]["eligible_receipt"])

    def test_original_profile_results(self):
        from grc_slice.frameworks import report
        model,results=contracts.demo()
        self.assertEqual(model,self.base)
        old=report(self.data,read(ROOT/"fixtures/framework_profiles.json"))
        for a,b in zip(results["cases"],old["cases"]):
            self.assertEqual({r["claim_id"]:r["status"] for r in a["claims"]},
                             {r["claim_id"]:r["status"] for r in b["claims"]})

    def test_revision_immutable_and_cannot_inherit(self):
        m=deepcopy(self.base)
        m["objectives"][0]["statement"]="Changed without revision"
        with self.assertRaises(ValueError):contracts.validate(m,self.base)
        m=deepcopy(self.base)
        m["objectives"].append(dict(m["objectives"][0],revision=2,statement="Different claim"))
        contracts.validate(m,self.base)
        self.assertEqual(self.rows(m)["IS-01"]["status"],"UNKNOWN")

    def test_draft_does_not_replace_active(self):
        m=deepcopy(self.base)
        m["objectives"].append(dict(m["objectives"][0],revision=2,lifecycle="draft",statement="Proposed"))
        self.assertEqual(self.rows(m)["IS-01"]["status"],"PASS")

    def test_source_revision_stops_reuse(self):
        m=deepcopy(self.base)
        m["sources"].append(dict(m["sources"][0],revision=2,edition="2027-revision"))
        contracts.validate(m,self.base)
        self.assertEqual(self.rows(m)["IS-01"]["status"],"UNKNOWN")

    def test_review_and_authority(self):
        m=deepcopy(self.base);m["authorities"]["FIXTURE-ASSURANCE"]["active"]=False
        self.assertEqual(self.rows(m)["IS-01"]["status"],"NOT_ASSESSED")
        m=deepcopy(self.base);m["mappings"][0].update(review="candidate",reviewer=None,reviewed_at=None)
        self.assertEqual(self.rows(m)["IS-01"]["status"],"NOT_ASSESSED")

    def test_bad_procedure_and_bad_receipt(self):
        m=deepcopy(self.base);m["procedures"][0]["max_age_hours"]=1
        with self.assertRaises(ValueError):contracts.validate(m)
        r=deepcopy(self.receipts);r[0]["control_digest"]="changed"
        r[0]["receipt_id"]=seal({k:v for k,v in r[0].items() if k!="receipt_id"})
        self.assertEqual(self.rows(receipts=r)["IS-01"]["status"],"UNKNOWN")
        r=deepcopy(self.receipts);r[0]["result"]="FAIL"
        self.assertEqual(self.rows(receipts=r)["IS-01"]["status"],"UNKNOWN")

    def test_non_applicability_is_not_pass(self):
        m=deepcopy(self.base);m["applicability"][0]["state"]="not_applicable"
        self.assertEqual(self.rows(m)["IS-01"]["status"],"NOT_APPLICABLE")

    def test_rights_unknown_rejected(self):
        m=deepcopy(self.base);m["requirements"][0]["rights"]="unknown"
        with self.assertRaises(ValueError):contracts.validate(m)

class Review(unittest.TestCase):
    def setUp(self):
        d=inputs();self.old,self.new=[assess(d["workload"][i],d["catalog"],d["model"]) for i in (3,4)]
        self.f=self.old["findings"][0];self.r=review.demo()["records"]
    def test_lifecycle(self):
        self.assertEqual([x["disposition"] for x in review.demo()["events"]],
                         ["OPEN_REVIEW_REQUIRED","TEMPORARY_EXCEPTION","REOPENED","CLOSED_IN_SIMULATION"])
    def test_review_does_not_change_fact(self):
        a=review.adjudicate(self.old,self.f,self.r[0],"2027-01-02T00:00:00Z")
        self.assertEqual(a["observed_condition"],"FAIL")
        self.assertEqual(self.old["decision"]["recommendation"],"RECOMMEND_TREATMENT")
    def test_revoked_or_corrupt(self):
        a=deepcopy(review.AUTHORITIES);a["FIXTURE-RISK-OWNER"]["active"]=False
        self.assertEqual(review.adjudicate(self.old,self.f,self.r[0],"2027-01-02T00:00:00Z",authorities=a)["disposition"],"OPEN_REVIEW_REQUIRED")
        r=deepcopy(self.r[0]);r["rationale"]="changed"
        self.assertEqual(review.adjudicate(self.old,self.f,r,"2027-01-02T00:00:00Z")["disposition"],"OPEN_REVIEW_REQUIRED")
    def test_retest_required(self):
        self.assertEqual(review.adjudicate(self.old,self.f,self.r[1],"2027-02-01T00:00:00Z")["disposition"],"OPEN_REVIEW_REQUIRED")
        self.assertEqual(review.adjudicate(self.old,self.f,self.r[1],"2027-02-01T00:00:00Z",self.new["receipts"][1])["disposition"],"OPEN_REVIEW_REQUIRED")

class Scale(unittest.TestCase):
    def test_all_small(self):self.assertTrue(scale.run((50,))["all_match"])
    def test_reproducibility(self):self.assertEqual(scale.generate(500),scale.generate(500))
    def test_expected_count(self):self.assertEqual(len(scale.oracle(500,"mixed")["AC-001"]["failed"]),5)

class IBMi(unittest.TestCase):
    def test_oracle_and_partial(self):
        r=ibmi.demo();self.assertTrue(r["all_match"])
        combined=r["results"][6]
        self.assertEqual(combined["decision"]["recommendation"],"INVESTIGATE_AND_TREAT_KNOWN_FAILURE")
    def test_unknown_not_waived(self):
        c=ibmi.cases()[2]
        self.assertEqual(ibmi.evaluate(c)["receipt"]["result"],"UNKNOWN")

class NovaAdapter(unittest.TestCase):
    def test_local_equivalent_cases(self):
        from grc_slice.nova_reference import CASES,own_case
        for c in CASES:
            if c["expected"] is not None:self.assertEqual(own_case(c)["result"],c["expected"])
        self.assertEqual(own_case(CASES[-1])["result"],"UNKNOWN")

if __name__=="__main__":unittest.main()

class RequestReuseTests(unittest.TestCase):
    def test_context_and_access_bound_reuse(self):
        from grc_slice.reuse import demo
        report=demo()
        self.assertEqual(report["source_requests"],10)
        self.assertEqual(report["planned_collections"],7)
        self.assertEqual(report["changed_audience_collections"],8)
        self.assertEqual(report["changed_contract_collections"],10)
