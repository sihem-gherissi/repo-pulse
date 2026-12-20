import datetime as dt
import json
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from repo_pulse import audit_repos, format_json, format_markdown, format_table


class TestRepoPulse(unittest.TestCase):
    def test_audit_scores_and_skips_forks(self):
        now = dt.datetime(2026, 12, 20, tzinfo=dt.timezone.utc)
        repos = [
            {
                "name": "complete-repo",
                "html_url": "https://github.com/u/complete-repo",
                "description": "Nice tool",
                "topics": ["cli"],
                "license": {"spdx_id": "MIT"},
                "pushed_at": "2026-12-18T10:00:00Z",
                "stargazers_count": 5,
                "language": "Python",
            },
            {
                "name": "needs-work",
                "html_url": "https://github.com/u/needs-work",
                "description": "",
                "topics": [],
                "license": None,
                "pushed_at": "2025-01-01T00:00:00Z",
                "stargazers_count": 1,
                "language": "TypeScript",
            },
            {
                "name": "forked",
                "fork": True,
                "description": "",
                "topics": [],
                "license": None,
                "pushed_at": "2026-12-01T00:00:00Z",
            },
        ]
        items = audit_repos(repos, now=now)
        self.assertEqual(len(items), 2)
        self.assertEqual(items[0].name, "needs-work")
        self.assertEqual(items[0].score, 0)
        self.assertEqual(items[1].score, 100)

        self.assertIn("100/100", format_markdown(items))
        self.assertIn("needs-work", format_table(items))
        parsed = json.loads(format_json(items))
        self.assertEqual(parsed["average_score"], 50.0)


if __name__ == "__main__":
    unittest.main()
