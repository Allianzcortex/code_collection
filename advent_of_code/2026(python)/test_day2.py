import unittest

from day2 import solve_day2_part1, solve_day2_part2

question_input = "rybryb"


class TestSample(unittest.TestCase):
    def test_part1(self):
        self.assertEqual(solve_day2_part1(
            question_input), 16)

    def test_part1(self):
        self.assertEqual(solve_day2_part2(
            question_input), 32)

if __name__ == "__main__":
    unittest.main()
