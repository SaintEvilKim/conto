"""Unit tests for .claude/hooks/check_report.py. Run: python -m unittest discover -s tests -v"""
import json
import os
import subprocess
import sys
import tempfile
import unittest

HOOK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".claude", "hooks", "check_report.py")


def report(**overrides):
    contract = {
        "task_id": "T-1", "team": "researcher", "status": "pass", "summary": "ok",
        "artifacts": ["out/findings.md"], "evidence": ["Opened https://example.com"],
        "assumptions": [], "unverified": [], "handoff": "writer",
    }
    contract.update(overrides)
    for key in [k for k, v in overrides.items() if v is None]:
        del contract[key]
    return "Done.\n\n```json\n" + json.dumps(contract, indent=2) + "\n```\n"


class CheckReportTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = self.tmp.name
        os.makedirs(os.path.join(self.root, ".claude", "agents"))
        os.makedirs(os.path.join(self.root, "out"))
        open(os.path.join(self.root, ".claude", "agents", "researcher.md"), "w").close()
        open(os.path.join(self.root, "out", "findings.md"), "w").close()

    def tearDown(self):
        self.tmp.cleanup()

    def run_hook(self, message, agent="researcher", **extra):
        payload = {"hook_event_name": "SubagentStop", "agent_type": agent,
                   "agent_id": "a1", "cwd": self.root, "last_assistant_message": message}
        payload.update(extra)
        env = dict(os.environ, CLAUDE_PROJECT_DIR=self.root)
        proc = subprocess.run([sys.executable, HOOK], input=json.dumps(payload).encode("utf-8"),
                              capture_output=True, env=env, timeout=30)
        self.assertEqual(proc.returncode, 0)
        out = proc.stdout.decode("utf-8").strip()
        return json.loads(out) if out else None

    def test_valid_report_passes(self):
        self.assertIsNone(self.run_hook(report()))

    def test_missing_keys_sent_back(self):
        result = self.run_hook(report(evidence=None, handoff=None))
        self.assertEqual(result["decision"], "block")
        self.assertIn("missing keys: evidence, handoff", result["reason"])

    def test_missing_artifact_sent_back(self):
        result = self.run_hook(report(artifacts=["out/findings.md", "out/nope.md"]))
        self.assertEqual(result["decision"], "block")
        self.assertIn("artifact not found: out/nope.md", result["reason"])
        self.assertNotIn("findings.md", result["reason"])

    def test_pass_without_evidence_sent_back(self):
        result = self.run_hook(report(evidence=[]))
        self.assertIn("status is pass but evidence is empty", result["reason"])

    def test_blocked_without_evidence_is_fine(self):
        self.assertIsNone(self.run_hook(report(status="blocked", evidence=[], artifacts=[])))

    def test_no_json_sent_back(self):
        result = self.run_hook("I finished the task.")
        self.assertIn("no JSON result block", result["reason"])

    def test_second_stop_passes(self):
        self.assertIsNone(self.run_hook("I finished the task.", stop_hook_active=True))

    def test_non_team_agent_skipped(self):
        self.assertIsNone(self.run_hook("anything", agent="Explore"))


if __name__ == "__main__":
    unittest.main()
