"""Contextual newsvendor: compare mean and cost-aware empirical quantile policies."""
from random import Random
from statistics import mean
from math import ceil

def generate(seed=42, days=210):
    rng=Random(seed)
    return [(int(t%7>=5), max(0, round(10+7*(t%7>=5)+rng.gauss(0,3)))) for t in range(days)]

def quantile(values, tau):
    if not values or not 0<tau<=1:
        raise ValueError("Require observations and 0 < tau <= 1")
    return sorted(values)[ceil(tau*len(values))-1]

def loss(q,d,under=8,over=2):
    return under*max(d-q,0)+over*max(q-d,0)

def choose(history, context, method, under=8, over=2):
    if under<=0 or over<=0 or not history:
        raise ValueError("Positive costs and nonempty history required")
    values=[d for x,d in history if x==context] or [d for _,d in history]
    if method=="mean":
        return round(mean(values))
    if method=="quantile":
        return quantile(values,under/(under+over))
    raise ValueError("Unknown method")

def evaluate(data, method, min_train=70, under=8, over=2):
    if not 0<min_train<len(data):
        raise ValueError("Need nonempty training and test periods")
    rows=[]
    for t in range(min_train,len(data)):
        context,d=data[t]
        q=choose(data[:t],context,method,under,over)
        rows.append((q,d,loss(q,d,under,over)))
    total=sum(d for q,d,c in rows)
    return {"mean_cost":mean(c for q,d,c in rows),
            "mae":mean(abs(q-d) for q,d,c in rows),
            "coverage":mean(q>=d for q,d,c in rows),
            "fill_rate":sum(min(q,d) for q,d,c in rows)/total if total else None}

if __name__=="__main__":
    for m in ("mean","quantile"):
        print(m,evaluate(generate(),m))
