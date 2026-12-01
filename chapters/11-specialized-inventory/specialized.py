"""Educational perishable inventory and prepack examples."""
from itertools import product

def perishable_step(stock, receipt, demand, shelf_life):
    """Receive fresh stock, serve FEFO, expire oldest stock and age survivors."""
    if not isinstance(shelf_life,int) or shelf_life<1 or any(not isinstance(v,int) or v<0 for v in (receipt,demand)):
        raise ValueError("Invalid inputs")
    if any(not isinstance(k,int) or not 1<=k<=shelf_life or not isinstance(v,int) or v<0 for k,v in stock.items()):
        raise ValueError("Invalid age buckets")
    s=dict(stock)
    s[shelf_life]=s.get(shelf_life,0)+receipt
    remaining=demand
    for k in sorted(s):
        sold=min(s[k],remaining)
        s[k]-=sold
        remaining-=sold
    expired=s.get(1,0)
    next_stock={k-1:v for k,v in s.items() if k>1 and v}
    return next_stock,demand-remaining,remaining,expired

def prepack(demand, patterns, max_packs, under=8, over=2, pack_cost=0):
    """Exact enumeration for a tiny single-location deterministic problem."""
    if not demand or any(not isinstance(d,int) or d<0 for d in demand) or not isinstance(max_packs,int) or max_packs<0:
        raise ValueError("Invalid demand or pack limit")
    if not patterns or any(len(p)!=len(demand) or any(not isinstance(v,int) or v<0 for v in p) or not sum(p) for p in patterns):
        raise ValueError("Invalid pack patterns")
    if min(under,over,pack_cost)<0:
        raise ValueError("Costs must be nonnegative")
    best=None
    for counts in product(range(max_packs+1),repeat=len(patterns)):
        if sum(counts)>max_packs:
            continue
        supply=[sum(n*p[i] for n,p in zip(counts,patterns)) for i in range(len(demand))]
        cost=pack_cost*sum(counts)+sum(under*max(d-s,0)+over*max(s-d,0) for d,s in zip(demand,supply))
        if best is None or cost<best[0]:
            best=(cost,counts,supply)
    return best

if __name__=="__main__":
    print("FEFO:",perishable_step({1:4,2:5},3,6,3))
    print("Prepacks:",prepack([5,4],[(2,1),(1,2)],4))
