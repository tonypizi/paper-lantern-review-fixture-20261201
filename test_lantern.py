import unittest
from lantern import lantern_color


class LanternTest(unittest.TestCase):
    def test_moon(self):
        self.assertEqual(lantern_color("moon"), "silver")

    def test_star(self):
        self.assertEqual(lantern_color("star"), "gold")


if __name__ == "__main__":
    unittest.main()
