"""Safety regression tests for the cross-repository Paperclip PR publisher."""
import importlib.util
from pathlib import Path
import unittest
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "publish_paperclip_pr.py"
spec = importlib.util.spec_from_file_location("paperclip_publisher", SCRIPT)
publisher = importlib.util.module_from_spec(spec)
spec.loader.exec_module(publisher)

SHA = "a" * 40
REPO = "drakeg/example"
BRANCH = "paperclip/bob/first-feature"


class PublisherValidationTests(unittest.TestCase):
    def setUp(self):
        self.env = patch.dict("os.environ", {
            "REPOSITORY": REPO,
            "AGENT_BRANCH": BRANCH,
            "EXPECTED_SHA": SHA,
            "TRACKING_ISSUE": "18",
            "DEFAULT_BRANCH": "main",
        })
        self.env.start()
        self.addCleanup(self.env.stop)

    @staticmethod
    def replies(endpoint, *rest):
        data = {
            f"repos/{REPO}": {"default_branch": "main"},
            f"repos/{REPO}/git/ref/heads/{BRANCH}": {"object": {"sha": SHA}},
            f"repos/{REPO}/issues/18": {"state": "open"},
            f"repos/{REPO}/compare/main...{SHA}": {
                "status": "ahead", "behind_by": 0,
                "files": [{"filename": "tests/test_workflow.py"}],
            },
        }
        return data[endpoint]

    @patch.object(publisher, "gh")
    def test_valid_revision(self, gh):
        gh.side_effect = self.replies
        self.assertEqual(publisher.verify()[:4], (REPO, BRANCH, SHA, 18))

    @patch.object(publisher, "gh")
    def test_ref_moved_rejected(self, gh):
        def changed(endpoint, *rest):
            if "/git/ref/" in endpoint:
                return {"object": {"sha": "b" * 40}}
            return self.replies(endpoint, *rest)
        gh.side_effect = changed
        with self.assertRaisesRegex(ValueError, "Branch moved"):
            publisher.verify()

    @patch.object(publisher, "gh")
    def test_workflow_edit_rejected(self, gh):
        def malicious(endpoint, *rest):
            if "/compare/" in endpoint:
                return {"status": "ahead", "behind_by": 0,
                        "files": [{"filename": ".github/workflows/ci.yml"}]}
            return self.replies(endpoint, *rest)
        gh.side_effect = malicious
        with self.assertRaisesRegex(ValueError, "manual publication"):
            publisher.verify()

    @patch.object(publisher, "gh")
    def test_behind_main_rejected(self, gh):
        def outdated(endpoint, *rest):
            if "/compare/" in endpoint:
                return {"status": "diverged", "behind_by": 1,
                        "files": [{"filename": "README.md"}]}
            return self.replies(endpoint, *rest)
        gh.side_effect = outdated
        with self.assertRaisesRegex(ValueError, "current default branch"):
            publisher.verify()

    @patch.object(publisher, "gh")
    def test_non_main_default_branch(self, gh):
        def non_main(endpoint, *rest):
            if endpoint == f"repos/{REPO}":
                return {"default_branch": "feat/project-foundation"}
            if "/compare/" in endpoint:
                self.assertIn("feat%2Fproject-foundation", endpoint)
                return {"status": "ahead", "behind_by": 0,
                        "files": [{"filename": "app/feature.py"}]}
            return self.replies(endpoint, *rest)
        gh.side_effect = non_main
        self.assertEqual(publisher.verify()[-1], "feat/project-foundation")

    @patch.object(publisher, "gh")
    def test_unapproved_branch_rejected(self, gh):
        import os
        os.environ["AGENT_BRANCH"] = "main"
        with self.assertRaisesRegex(ValueError, "namespaced"):
            publisher.verify()
        gh.assert_not_called()


if __name__ == "__main__":
    unittest.main()
