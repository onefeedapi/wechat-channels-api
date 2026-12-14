import json
import unittest
from pathlib import Path
from report import report


class ReportTest(unittest.TestCase):
    def test_demo(self):
        rows = json.loads(Path(__file__).with_name("sample.json").read_text(encoding="utf-8"))["data"]["items"]
        result = report(rows)
        self.assertEqual(result, [dict(author='a', videos=['0','1'], count=2)])

    def test_empty(self):
        self.assertEqual(report([]), [])

    def test_missing(self):
        report([{"id": "00019", "metrics": None, "ext": None}])
