import unittest
from specialized import perishable_step, prepack

class TestSpecialized(unittest.TestCase):
    def test_fefo(self):
        self.assertEqual(perishable_step({1:4,2:5},3,6,3),({1:3,2:3},6,0,0))
    def test_expiry(self):
        self.assertEqual(perishable_step({1:4},0,1,2),({},1,0,3))
    def test_conservation(self):
        s,f,l,e=perishable_step({1:4,2:5},3,2,3)
        self.assertEqual(12,sum(s.values())+f+e)
        self.assertEqual(2,f+l)
    def test_prepack(self):
        self.assertEqual(prepack([5,4],[(2,1),(1,2)],4),(0,(2,1),[5,4]))
    def test_no_packs(self):
        self.assertEqual(prepack([5,4],[(2,1)],0)[0],72)

if __name__=="__main__":
    unittest.main()
