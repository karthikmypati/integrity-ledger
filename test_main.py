import json
import unittest
from pathlib import Path

from main import analyze


class AnalysisTest(unittest.TestCase):
    def check_result(self, data, expected):
        result = json.loads(json.dumps(analyze(data), allow_nan=False))
        self.assertEqual(result, expected)

    def test_documented_example(self):
        example = Path(__file__).with_name("example.json").read_text(encoding="utf-8")
        self.check_result(json.loads(example), {'moved': [['a', 'c']], 'added': ['d'], 'deleted': ['z'], 'changed': ['b']})

    def test_second_case(self):
        self.check_result({'old': {'a': 'x', 'b': 'x'}, 'new': {'c': 'x'}}, {'moved': [], 'added': ['c'], 'deleted': ['a', 'b'], 'changed': []})


if __name__ == "__main__":
    unittest.main()
