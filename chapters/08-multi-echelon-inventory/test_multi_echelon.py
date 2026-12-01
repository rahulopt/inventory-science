import unittest
from itertools import product
from multi_echelon import pooled_sd, allocate

class TestNetwork(unittest.TestCase):
    def test_pooling(self):
        self.assertAlmostEqual(pooled_sd(10,10,0),200**0.5)
        self.assertEqual(pooled_sd(10,10,1),20)
        self.assertEqual(pooled_sd(10,10,-1),0)
    def test_allocation(self):
        self.assertEqual(allocate(20,[10,12,8],[5,9,2]),([8,12,0],26))
    def test_exhaustive(self):
        needs=[2,3,1]
        penalties=[3,1,5]
        for s in range(8):
            q,cost=allocate(s,needs,penalties)
            expected=min(sum(p*(n-a) for p,n,a in zip(penalties,needs,x))
                for x in product(*(range(n+1) for n in needs)) if sum(x)<=s)
            self.assertEqual(cost,expected)
    def test_surplus(self):
        self.assertEqual(allocate(10,[2,3],[1,2]),([2,3],0))

if __name__=="__main__":
    unittest.main()
