import unittest
from pathlib import Path
from imperium import load, rank, score

class ImperiumTests(unittest.TestCase):
    def test_demo(self):
        rows = load(Path(__file__).parent / "examples/demo.csv")
        self.assertEqual(len(rank(rows)), 3)
        self.assertEqual(rank(rows)[0]["name"], "Demo Office")
        self.assertEqual(score(rank(rows)[0]), 80)
    def test_closed(self):
        self.assertEqual(score({"stage": "lost", "fit": 5}), 0)
        self.assertEqual(rank([{"stage": "won"}]), [])

if __name__ == "__main__":
    unittest.main()
