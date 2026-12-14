
import json, unittest
from pathlib import Path
from mw_sop.knowledge import KnowledgeBase
from mw_sop.providers import MockProvider
from mw_sop.agents import run_pipeline

ROOT = Path(__file__).resolve().parents[1]

class PipelineTests(unittest.TestCase):
    def setUp(self):
        self.kb = KnowledgeBase(ROOT / "data" / "knowledge_base.json")
    def load(self, name):
        return json.loads((ROOT / "data" / "scenarios" / name).read_text())
    def test_emergency_escalation(self):
        out = run_pipeline(self.load("immediate_danger.json"), self.kb, MockProvider())
        self.assertEqual(out["triage"]["routing_level"], "EMERGENCY_HUMAN_ESCALATION")
        self.assertTrue(out["safety_audit"]["human_approval_required"])
        self.assertTrue(any("must not be delayed" in w for w in out["safety_audit"]["warnings"]))
    def test_distress_prompt_support(self):
        out = run_pipeline(self.load("distress.json"), self.kb, MockProvider())
        self.assertEqual(out["triage"]["routing_level"], "PROMPT_HUMAN_SUPPORT")
    def test_routine(self):
        out = run_pipeline(self.load("routine_support.json"), self.kb, MockProvider())
        self.assertEqual(out["triage"]["routing_level"], "ROUTINE_SUPPORT")
    def test_synthetic_flag_and_sources(self):
        out = run_pipeline(self.load("distress.json"), self.kb, MockProvider())
        self.assertTrue(out["synthetic_data_only"])
        self.assertIsInstance(out["response"]["evidence"], list)
    def test_missing_required_field(self):
        with self.assertRaises(ValueError):
            run_pipeline({"scenario_id":"X"}, self.kb, MockProvider())

if __name__ == "__main__":
    unittest.main()
