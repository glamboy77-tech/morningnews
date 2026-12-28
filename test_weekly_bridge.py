import tempfile
import unittest
from pathlib import Path

from weekly_bridge import weekly_bridge


class WeeklyBridgeTests(unittest.TestCase):
    def test_last_available_issue_before_morning(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.assertIn('?morning=2026-12-28', weekly_bridge('2026.12.28', root))
            for stamp in ('2026-12-20', '2026-12-27', '2027-01-03'):
                (root / stamp).mkdir()
                (root / stamp / 'index.html').touch()
            for day in ('2026.12.28', '2027.01.03'):
                link = weekly_bridge(day, root)
                self.assertIn('/issues/2026-12-27/', link)
                self.assertIn('썬데이레이다 12월 27일호', link)
            self.assertIn('/issues/2027-01-03/', weekly_bridge('2027.01.04', root))
