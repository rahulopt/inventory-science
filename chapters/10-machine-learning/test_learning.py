import unittest
from learning import generate, quantile, choose, loss, evaluate

class TestLearning(unittest.TestCase):
    def test_quantile(self):
        self.assertEqual(quantile([6,8,10,12,14],0.8),12)
    def test_cost(self):
        self.assertEqual(loss(8,10),16)
        self.assertEqual(loss(12,10),4)
    def test_context(self):
        self.assertEqual(choose([(0,5),(1,20)],1,"mean"),20)
    def test_constant(self):
        data=[(0,10)]*80
        self.assertEqual(evaluate(data,"quantile")["mean_cost"],0)
        self.assertEqual(evaluate(data,"quantile")["fill_rate"],1)
    def test_reproducibility(self):
        self.assertEqual(generate(),generate())

if __name__=="__main__":
    unittest.main()
