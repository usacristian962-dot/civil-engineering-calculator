import unittest
from calculator import concrete_volume, steel_mass, flow_rate, uniform_load_beam


class CalculatorTests(unittest.TestCase):
    def test_volume(self):
        self.assertAlmostEqual(concrete_volume(5, 4, 0.15), 3.0)

    def test_steel(self):
        self.assertAlmostEqual(steel_mass(10, 1), 0.616537558, places=6)

    def test_flow(self):
        self.assertAlmostEqual(flow_rate(100, 2), 15.70796327, places=6)

    def test_beam(self):
        self.assertEqual(uniform_load_beam(4, 10), (20, 20))

    def test_invalid(self):
        for v in (0, -1, float("nan"), float("inf")):
            with self.assertRaises(ValueError):
                concrete_volume(v, 1, 1)


if __name__ == "__main__":
    unittest.main()
