import copy
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1] / "scripts"))
import analyze

class CorpusTest(unittest.TestCase):
    def setUp(self):
        self.projects,self.modules=analyze.load()
    def test_valid(self):
        analyze.validate(self.projects,self.modules)
    def test_missing_id(self):
        with self.assertRaises(AssertionError):
            analyze.validate(self.projects[:-1],self.modules)
    def test_unknown_module(self):
        p=copy.deepcopy(self.projects)
        p[0]["modules"].append("UNKNOWN")
        with self.assertRaises(AssertionError):
            analyze.validate(p,self.modules)
    def test_invalid_score(self):
        p=copy.deepcopy(self.projects)
        p[0]["scores"]["technical"]=6
        with self.assertRaises(AssertionError):
            analyze.validate(p,self.modules)
    def test_dedup_and_concentration(self):
        s=analyze.compute(self.projects,self.modules)
        self.assertEqual(s["assignments"],30)
        self.assertEqual(s["distinct_role_leads"],35)
        self.assertEqual(s["role_mentions"],36)
        self.assertEqual(s["primary_employers"],22)
        self.assertEqual(s["all_employers"],27)
        self.assertEqual(s["primary_employer_counts"]["Anthropic"],5)
        self.assertEqual(s["employer_mention_counts"]["Anthropic"],6)
        self.assertEqual(s["control_evidence_focus"],20)
    def test_module_trace(self):
        s=analyze.compute(self.projects,self.modules)
        for m,ids in s["module_trace"].items():
            self.assertEqual(s["module_counts"][m],len(ids))
    def test_reproducibility(self):
        for path,body in analyze.outputs(self.projects,self.modules).items():
            self.assertEqual((analyze.ROOT/path).read_text(),body,path)

if __name__=="__main__":
    unittest.main()
