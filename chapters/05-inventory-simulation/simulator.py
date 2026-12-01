"""Single-SKU daily lost-sales or backorder simulator (standard library only)."""
from collections import defaultdict
from dataclasses import dataclass
from random import Random
from statistics import mean, stdev
from math import sqrt

@dataclass(frozen=True)
class Policy:
    name: str
    target: int
    threshold: int = 0
    batch: int = 1

    def order(self, ip):
        if self.name == "base_stock":
            return max(0, self.target - ip)
        if self.name == "sS":
            return self.target - ip if ip <= self.threshold else 0
        if self.name == "QR":
            return self.batch * ((self.threshold - ip) // self.batch + 1) if ip <= self.threshold else 0
        raise ValueError("Unknown policy")

def simulate(demand, policy, initial=20, lead_time=2, mode="lost",
             purchase=2, fixed=5, holding=0.5, shortage=8):
    """Receive -> serve old backlog -> serve new demand -> review -> order.

    Orders placed after day t's demand arrive before demand on t+lead_time.
    Shortage cost is per lost unit in lost mode, per unit of ending backlog
    per day in backorder mode. Initial stock is treated as a sunk cost.
    """
    if initial < 0 or not isinstance(lead_time, int) or lead_time < 1:
        raise ValueError("Require nonnegative stock and positive integer lead time")
    if mode not in ("lost", "backorder"):
        raise ValueError("Unknown shortage mode")
    if min(purchase, fixed, holding, shortage) < 0:
        raise ValueError("Costs must be nonnegative")
    if policy.target < 0 or policy.threshold < 0 or policy.batch < 1 or (policy.name == "sS" and policy.target <= policy.threshold):
        raise ValueError("Invalid policy parameters")
    stock, backlog = initial, 0
    pipeline = defaultdict(int)
    rows = []
    for t, d in enumerate(demand):
        if not isinstance(d, int) or d < 0:
            raise ValueError("Demand must be a nonnegative integer")
        received = pipeline.pop(t, 0)
        stock += received
        old_served = min(stock, backlog)
        stock -= old_served
        backlog -= old_served
        served = min(stock, d)
        stock -= served
        unmet = d - served
        lost = unmet if mode == "lost" else 0
        if mode == "backorder":
            backlog += unmet
        ip = stock + sum(pipeline.values()) - backlog
        q = policy.order(ip)
        if q:
            pipeline[t + lead_time] += q
        cost = purchase*q + fixed*(q>0) + holding*stock + shortage*(lost if mode=="lost" else backlog)
        rows.append(dict(day=t, demand=d, received=received, served=served,
                         old_served=old_served, unmet=unmet, lost=lost,
                         stock=stock, backlog=backlog, order=q,
                         pipeline=sum(pipeline.values()), cost=cost))
    total_demand = sum(r["demand"] for r in rows)
    return dict(rows=rows, cost=sum(r["cost"] for r in rows),
                fill_rate=sum(r["served"] for r in rows)/total_demand if total_demand else None,
                ending_stock=stock, ending_backlog=backlog,
                ending_pipeline=sum(pipeline.values()))

def sample_demand(seed, days=90):
    return Random(seed).choices([6,8,10,12,14], weights=[1,2,4,2,1], k=days)

def compare():
    policies = [Policy("base_stock",30), Policy("sS",35,15), Policy("QR",0,15,20)]
    scenarios = [sample_demand(seed) for seed in range(30)]
    baseline = [simulate(d, policies[0]) for d in scenarios]
    for p in policies:
        outcomes = [simulate(d,p) for d in scenarios]
        differences = [a["cost"]-b["cost"] for a,b in zip(outcomes,baseline)]
        se = stdev(differences)/sqrt(len(differences))
        print(p.name, "mean cost", round(mean(a["cost"] for a in outcomes),2),
              "mean fill", round(mean(a["fill_rate"] for a in outcomes),4),
              "paired cost difference", round(mean(differences),2),
              "paired SE", round(se,2))

if __name__ == "__main__":
    compare()
