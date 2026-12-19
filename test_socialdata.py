import sys
import unittest
from unittest.mock import patch, Mock
from datetime import datetime, timedelta, timezone
from pathlib import Path
from tempfile import TemporaryDirectory

with patch.object(sys, "argv", ["gather", "weekly_summary"]):
    import gather_review_input as g
import paste_review as p


class SocialDataTests(unittest.TestCase):
    def setUp(self):
        self.start = datetime(2026, 1, 5, tzinfo=timezone.utc)
        self.row = dict(user={"screen_name": "example"}, full_text="$NVDA reported stronger quarterly earnings",
                        tweet_created_at="2026-01-05T10:00:00.000000Z", favorite_count=12, views_count=230)
        self.response = Mock(status_code=200)
        self.response.json.return_value = {"tweets": [self.row]}
        for name, value in [("SOCIALDATA_API_KEY", "fixture"), ("read_accounts", lambda mode: ["Example"]),
                            ("http_get", Mock(return_value=self.response))]:
            self.enterContext(patch.object(g, name, value))

    def gather(self, mode="weekly_summary"):
        return g.fetch_and_select_tweets(self.start, mode, self.start + timedelta(days=5))

    def test_weekly(self):
        posts, symbols = self.gather()
        self.assertEqual(g.http_get.call_count, 5)
        self.assertEqual(posts.count("$NVDA"), 1)
        self.assertIn("NVDA", symbols)
        self.assertIn("from:Example -filter:replies", g.http_get.call_args.kwargs["params"]["query"])

    def test_intraday(self):
        self.gather("intraday_update")
        self.assertEqual(g.http_get.call_count, 1)

    def test_reject_unusable(self):
        for change in [dict(in_reply_to_status_id_str="123"), dict(user={"screen_name": "other"}),
                       dict(tweet_created_at="invalid"), dict(tweet_created_at="2025-11-01T00:00:00Z")]:
            self.response.json.return_value = {"tweets": [dict(self.row, **change)]}
            with self.assertRaisesRegex(SystemExit, "No usable"):
                self.gather()

    def test_http_errors(self):
        for code in (401, 402, 410):
            self.response.status_code = code
            with self.assertRaisesRegex(SystemExit, str(code)):
                self.gather()

    def test_missing_key(self):
        with patch.object(g, "SOCIALDATA_API_KEY", ""), self.assertRaisesRegex(SystemExit, "SOCIALDATA"):
            self.gather()

    def test_search_outage(self):
        profile = Mock()
        profile.json.return_value = {"id_str": "123"}
        g.http_get.side_effect = [g.requests.RequestException(), profile, self.response]
        posts, _ = self.gather("daily_summary")
        self.assertIn("$NVDA", posts)
        self.assertTrue(g.http_get.call_args.args[0].endswith("/123/tweets-and-replies"))

    def test_sparse_week(self):
        profile = Mock()
        profile.json.return_value = {"id_str": "123"}
        g.http_get.side_effect = [g.requests.RequestException(), profile, self.response]
        with self.assertRaisesRegex(SystemExit, "fewer than three days"):
            self.gather()
        self.assertEqual(g.http_get.call_count, 3)

    def test_empty(self):
        self.response.json.return_value = {"tweets": []}
        with self.assertRaisesRegex(SystemExit, "No usable"):
            self.gather()

    def test_old_snapshot(self):
        with TemporaryDirectory() as folder:
            snapshot = Path(folder) / "snapshot.json"
            snapshot.write_text('{"mode":"weekly_summary"}', encoding="utf8")
            with patch.object(p, "SNAPSHOT_FILE", snapshot), self.assertRaisesRegex(SystemExit, "Missing source"):
                p.main()


if __name__ == "__main__":
    unittest.main()
