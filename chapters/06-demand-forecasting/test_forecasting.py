import unittest
from forecasting import generate, seasonal_naive, evaluate, metrics, naive, ses

class TestForecasting(unittest.TestCase):
    def test_seasonal(self):
        self.assertEqual(seasonal_naive(list(range(1,8)),9),[1,2,3,4,5,6,7,1,2])

    def test_constant(self):
        self.assertEqual(ses([10]*5,3),[10]*3)

    def test_metrics(self):
        m=metrics([2,4],[3,3])
        self.assertEqual(m["MAE"],1)
        self.assertEqual(m["bias"],0)
        self.assertIsNone(metrics([0],[1])["WAPE"])

    def test_rolling_origin(self):
        observed=[]
        def model(history,horizon):
            observed.append(history[:])
            return naive(history,horizon)
        result=evaluate(list(range(10)),model,min_train=4,horizon=2,step=2)
        self.assertEqual(observed,[list(range(4)),list(range(6)),list(range(8))])
        self.assertEqual(result["folds"],3)

    def test_reproducible(self):
        self.assertEqual(generate(42),generate(42))

if __name__=="__main__":
    unittest.main()
