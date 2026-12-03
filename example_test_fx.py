import unittest
import math

from .fx import f

class TestFx(unittest.TestCase):

    def test_case_fx_1(self):
        self.assertTrue(abs(f(1, 4, 10) - 0.060520) <= 1e-6)

    def test_case_fx_2(self):
        with self.assertRaises(TypeError):
            f('a', 4, 10)

      if __name__ == "__main__":
    unittest.main()
