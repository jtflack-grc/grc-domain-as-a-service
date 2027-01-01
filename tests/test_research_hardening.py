import unittest
from copy import deepcopy
from grc_slice import challenge,sensitivity,field
from grc_slice.core import seal
from grc_slice.experiment import inputs
from scripts.score_field_run import evaluate

class DefensiveRegression(unittest.TestCase):
    def test_challenges(self):
        report=challenge.run()
        self.assertEqual(len(report["cases"]),15)
        for r in report["cases"]:
            with self.subTest(challenge=r["id"]):
                self.assertTrue(r["match"],r)

class Sensitivity(unittest.TestCase):
    def test_assumptions(self):
        r=sensitivity.run()
        self.assertTrue(r["all_analytic_checks_match"])
        self.assertEqual(r["variants"][0]["recommendation"],"RECOMMEND_TREATMENT")
        self.assertTrue(all(x["recommendation"]=="ESCALATE_TREATMENT_OPTIONS" for x in r["variants"][1:]))
        self.assertEqual(len(r["seed_repeats"]),3)
    def test_no_rate(self):
        m=inputs()["model"];m["threat_events_per_year"]=[0,0,0]
        self.assertEqual(sensitivity.analytic_mean(m,"degraded"),0)

class FieldProtocol(unittest.TestCase):
    def setUp(self):self.data=inputs()
    def test_opaque_packet(self):
        t,k=field.packet(self.data)
        self.assertEqual(t,field.packet(self.data)[0])
        self.assertEqual(len(t["tasks"]),20)
        self.assertTrue(all("description" not in x and x["id"].startswith("T") for x in t["tasks"]))
        self.assertNotIn("expected",t)
        self.assertEqual(k["operator_packet_digest"],seal(t))
        self.assertEqual({x["original_id"] for x in k["answers"]},{x["id"] for x in self.data["workload"]})
    def record(self):
        # Fabricated scorer input for unit testing only, not field observations.
        cases=[]
        for e in self.data["expected"]["cases"]:
            cases.append({"id":e["id"],"controls":{k:e[k] for k in ("AC-001","CM-001")},
              "source_trace":"UNIT_FIXTURE_ONLY","proof_reference":"UNIT_FIXTURE_ONLY",
              "evidence_context_reviewed":True,"sufficiency_by_control":{"AC-001":"ADEQUATE","CM-001":"ADEQUATE"},
              "risk_state":e["state"],"risk_recommendation":e["decision"],"risk_model_reference":seal(self.data["model"]),"review_disagreement":False})
        return {"status":"EXECUTED","metadata":{"dataset_digest":seal(self.data),"authorized_trial":True,
          "product":"UNIT TEST ONLY","edition":"test","version":"0","ownership_mode":"test",
          "configuration_reference":"test","scope":self.data["model"]["scope"],"independent_reviewer":"TEST"},
          "cases":cases,"maintenance":[{"id":f"M{i:02d}","pass":True,"proof_reference":"TEST"} for i in range(1,6)]}
    def test_adequacy_quality_gate(self):
        r=self.record();self.assertTrue(evaluate(r,self.data)["quality_gate_passed"])
        r["cases"][0]["sufficiency_by_control"]["AC-001"]="INSUFFICIENT"
        result=evaluate(r,self.data)
        self.assertEqual(result["score"]["correct_claims"],40)
        self.assertEqual(result["unsupported_passes"],1)
        self.assertFalse(result["quality_gate_passed"])
        self.assertIsNone(result["cost_model"]["total"])
    def test_incomplete_drill_gate(self):
        r=self.record();r["maintenance"].pop()
        self.assertFalse(evaluate(r,self.data)["quality_gate_passed"])
    def test_no_run_not_zero(self):
        self.assertIsNone(evaluate({"status":"NOT_RUN"},self.data)["score"])
        self.assertIsNone(field.total_cost({},False)["total"])
    def test_cost_math(self):
        costs=dict.fromkeys(field.COST_KEYS,0);costs.update(currency="EUR",scope_gaps=[],price_source="synthetic",setup_hours=10,
            loaded_labor_rate=100,annual_license=2500,annual_infrastructure=500,annual_operator_hours=20,
            annual_review_hours=10,annual_maintenance_hours=12,other_recurring_cost=100,exit_cost=200)
        r=field.total_cost(costs,True)
        self.assertEqual(r["annual_recurring"],7300)
        self.assertEqual(r["total"],23100)
        costs["annual_operator_hours"]=None
        self.assertIsNone(field.total_cost(costs,True)["total"])
        costs["scope_gaps"]=["feature gap"]
        self.assertEqual(field.total_cost(costs,True)["status"],"UNRESOLVED_SCOPE")
