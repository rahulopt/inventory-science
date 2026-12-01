import unittest
from simulator import Policy, simulate, sample_demand

class TestInventory(unittest.TestCase):
    def test_lost_sales(self):
        r = simulate([12], Policy("base_stock",0), initial=10)
        self.assertEqual(r["rows"][0]["lost"],2)
        self.assertEqual(r["ending_stock"],0)
        self.assertAlmostEqual(r["fill_rate"],10/12)

    def test_lead_time(self):
        r = simulate([5,5,5],Policy("base_stock",10),initial=10,lead_time=2)
        self.assertEqual([x["received"] for x in r["rows"]],[0,0,5])

    def test_backlog(self):
        r = simulate([12,0],Policy("base_stock",5),initial=10,lead_time=1,mode="backorder")
        self.assertEqual(r["rows"][0]["backlog"],2)
        self.assertEqual(r["rows"][1]["old_served"],2)
        self.assertEqual(r["ending_stock"],5)

    def test_conservation(self):
        for mode in ("lost","backorder"):
            r = simulate(sample_demand(42),Policy("sS",35,15),mode=mode)
            rows=r["rows"]
            self.assertEqual(20+sum(x["received"] for x in rows),
                r["ending_stock"]+sum(x["served"]+x["old_served"] for x in rows))
            self.assertEqual(sum(x["order"]-x["received"] for x in rows),r["ending_pipeline"])
            self.assertEqual(sum(x["demand"] for x in rows),
                sum(x["served"]+x["old_served"]+x["lost"] for x in rows)+r["ending_backlog"])

    def test_zero_demand(self):
        self.assertIsNone(simulate([0],Policy("base_stock",10))["fill_rate"])

    def test_reproducibility(self):
        self.assertEqual(sample_demand(42),sample_demand(42))

if __name__ == "__main__":
    unittest.main()
