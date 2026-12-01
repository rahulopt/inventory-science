import unittest
from uncertainty import scores, optimize, information_values

class TestUncertainty(unittest.TestCase):
    def test_endpoints(self):
        for q in range(15):
            self.assertAlmostEqual(scores(q,0)[2],scores(q)[0])
            self.assertAlmostEqual(scores(q,1)[2],scores(q)[1])
    def test_optimality(self):
        for i,q in enumerate(optimize().values()):
            self.assertAlmostEqual(scores(q)[i],min(scores(k)[i] for k in range(15)))
    def test_newsvendor(self):
        self.assertEqual(optimize()["stochastic"],12)
    def test_information(self):
        r=information_values()
        self.assertAlmostEqual(r["VSS"],2)
        self.assertAlmostEqual(r["EVPI"],6)
    def test_invalid_epsilon(self):
        with self.assertRaises(ValueError):
            scores(10,1.1)

if __name__=="__main__":
    unittest.main()
