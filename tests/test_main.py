import datetime
import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from main import parse

class TimestampTests(unittest.TestCase):
    def test_utc(self):
        self.assertEqual(parse("2026-12-03T00:00:00Z").utcoffset(), datetime.timedelta(0))
    def test_offset(self):
        self.assertEqual(parse("2026-12-03T03:30:00+03:30").utcoffset(), datetime.timedelta(hours=3, minutes=30))
    def test_invalid_text(self):
        with self.assertRaises(ValueError): parse("yesterday")
    def test_invalid_date(self):
        with self.assertRaises(ValueError): parse("2026-02-30T12:00:00Z")

if __name__ == "__main__": unittest.main()
