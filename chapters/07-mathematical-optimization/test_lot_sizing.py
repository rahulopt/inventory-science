import unittest
from itertools import product
from lot_sizing import lot_sizing, ledger

class TestLotSizing(unittest.TestCase):
    def test_example(self):
        cost,q=lot_sizing([4,6,2,8],10,1)
        self.assertEqual(cost,30)
        self.assertIn(q, [[10,0,10,0],[12,0,0,8]])
    def test_zero(self):
        self.assertEqual(lot_sizing([0,0],10,1),(0,[0,0]))
    def test_empty(self):
        self.assertEqual(lot_sizing([],10,1),(0,[]))
    def test_conservation(self):
        d=[2,0,3,7]
        cost,q=lot_sizing(d,5,2)
        rows=ledger(d,q,5,2)
        self.assertEqual(sum(q),sum(d))
        self.assertEqual(rows[-1][3],0)
        self.assertAlmostEqual(cost,sum(r[-1] for r in rows))
    def test_exhaustive_small(self):
        d=[2,1,3]
        for setup in (0,2,5):
            for h in (0,1,3):
                feasible=[]
                for q in product(range(sum(d)+1),repeat=len(d)):
                    if sum(q)!=sum(d): continue
                    try: rows=ledger(d,q,setup,h)
                    except ValueError: continue
                    feasible.append(sum(r[-1] for r in rows))
                self.assertEqual(lot_sizing(d,setup,h)[0],min(feasible))

if __name__=="__main__":
    unittest.main()
