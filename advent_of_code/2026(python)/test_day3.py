import unittest

from day3 import solve_day3_part1, solve_day3_part2

question_input = [
"..#....",
"....#..",
".#....#",
"...#...",
"#....#.",
"..#....",
"....#.."
]

class TestSample(unittest.TestCase):
    def test_part1(self):
        self.assertEqual(solve_day3_part1(
            question_input), 16)

    def test_part1(self):
        self.assertEqual(solve_day3_part2(
            question_input), 6)

if __name__ == "__main__":
    unittest.main()
