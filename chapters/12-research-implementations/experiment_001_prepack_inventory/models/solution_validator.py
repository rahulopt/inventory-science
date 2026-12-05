"""Validate reported primal values against the deterministic input contract."""
from itertools import product
from math import isfinite

def validate_solution(data, report, tolerance=1e-6):
    errors = []
    def check(name, residual):
        if not isfinite(residual) or residual > tolerance:
            errors.append({"rule": name, "residual": residual})
    def eq(name, a, b):
        check(name, abs(a-b))
    if not report.get("solution_count"):
        return {"valid": False, "violations": [{"rule": "no incumbent"}]}
    I,P,J,K,T = ([r[k] for r in data[a]] for a,k in [
        ("sku","sku_id"),("pack","pack_id"),("fdc","fdc_id"),
        ("zone","zone_id"),("period","period_id")])
    T = sorted(T)
    S = T + [T[-1]+1]
    def idx(table, *keys):
        return {tuple(r[k] for k in keys): r for r in data[table]}
    domains = dict(u=(P,T),v=(P,T),w=(P,J,T),o=(I,J,T),
                   q=(I,J,K,T),r=(I,K,T),s=(I,K,T),
                   x=(P,S),y=(I,S),z=(I,J,S))
    values = {}
    for name, axes in domains.items():
        rows = report["variables"].get(name, [])
        group = {tuple(row["index"]): float(row["value"]) for row in rows}
        if set(group) != set(product(*axes)) or len(group) != len(rows):
            errors.append({"rule": "variable domain", "group": name})
            return {"valid": False, "violations": errors}
        for key, val in group.items():
            if not isfinite(val):
                return {"valid": False, "violations": [{"rule": "nonfinite variable", "group": name}]}
            check("nonnegative", -val)
            if name in ("u","v","w","x"):
                eq("integrality", val, round(val))
        values[name] = group
    u,v,w,o,q,r,s,x,y,z = (values[k] for k in domains)
    cfg = data["configuration"][0]
    n = idx("pack_composition","sku_id","pack_id")
    def N(i,p):
        return n.get((i,p),{}).get("units_per_pack",0)
    lead = {row["pack_id"]:row["lead_time"] for row in data["pack"]}
    cap = {row["fdc_id"]:row["capacity"] for row in data["fdc"]}
    pipeline = idx("pipeline_arrivals","pack_id","period_id")
    d = idx("demand","sku_id","zone_id","period_id")
    moq = idx("moq","sku_id","period_id")
    def arrival(p,t):
        return u[p,t-lead[p]] if t-lead[p]>=1 else pipeline.get((p,t),{}).get("quantity",0)
    for table, keys, group in [
        ("initial_pack_stock",("pack_id",),x),
        ("initial_rdc_stock",("sku_id",),y),
        ("initial_fdc_stock",("sku_id","fdc_id"),z)]:
        for key,row in idx(table,*keys).items():
            eq("initial stock",group[key+(1,)],row["quantity"])
    for i,t in product(I,T):
        check("BR-001",moq[i,t]["minimum"]-sum((N(i,p) if cfg["moq_mode"]=="sku_units" else 1)*u[p,t] for p in P if N(i,p)>0))
    for t in T:
        check("BR-002",sum(y[i,t]+sum(N(i,p)*(x[p,t]+arrival(p,t)) for p in P) for i in I)-cfg["rdc_capacity"])
    for j,t in product(J,T):
        check("BR-003",sum(z[i,j,t]+sum(N(i,p)*w[p,j,t] for p in P)+o[i,j,t] for i in I)-cap[j])
    for p,t in product(P,T):
        eq("BR-004",x[p,t+1],x[p,t]+arrival(p,t)-v[p,t]-sum(w[p,j,t] for j in J))
    for i,t in product(I,T):
        eq("BR-005",y[i,t+1],y[i,t]+sum(N(i,p)*v[p,t] for p in P)-sum(o[i,j,t] for j in J)-sum(r[i,k,t] for k in K))
    for i,j,t in product(I,J,T):
        eq("BR-006",z[i,j,t+1],z[i,j,t]+sum(N(i,p)*w[p,j,t] for p in P)+o[i,j,t]-sum(q[i,j,k,t] for k in K))
    for i,k,t in product(I,K,T):
        eq("BR-007",sum(q[i,j,k,t] for j in J)+r[i,k,t]+s[i,k,t],d[i,k,t]["quantity"])
    pc=idx("pack_cost","pack_id","period_id")
    dc=idx("direct_fulfillment_cost","sku_id","zone_id","period_id")
    def cost(table,keys,group):
        return sum(row["cost"]*group[key] for key,row in idx(table,*keys).items())
    costs = {
        "procurement":sum(pc[p,t]["procurement"]*u[p,t] for p,t in product(P,T)),
        "unpacking":sum(pc[p,t]["unpacking"]*v[p,t] for p,t in product(P,T)),
        "pack_transfer":cost("pack_transfer_cost",("pack_id","fdc_id","period_id"),w),
        "loose_transfer":cost("loose_transfer_cost",("sku_id","fdc_id","period_id"),o),
        "fdc_fulfillment":cost("fdc_fulfillment_cost",("sku_id","fdc_id","zone_id","period_id"),q),
        "rdc_fulfillment":sum(dc[i,k,t]["rdc_cost"]*r[i,k,t] for i,k,t in product(I,K,T)),
        "drop_shipping":sum(dc[i,k,t]["drop_ship_cost"]*s[i,k,t] for i,k,t in product(I,K,T)),
        "pack_holding":sum(pc[p,t]["holding"]*x[p,t+1] for p,t in product(P,T)),
        "rdc_holding":sum(row["cost"]*y[i,t+1] for (i,t),row in idx("rdc_holding_cost","sku_id","period_id").items()),
        "fdc_holding":sum(row["cost"]*z[i,j,t+1] for (i,j,t),row in idx("fdc_holding_cost","sku_id","fdc_id","period_id").items()),
    }
    for name,value in costs.items():
        eq(name,value,report["costs"].get(name,float("inf")))
    eq("objective",sum(costs.values()),report["objective"])
    return {"valid": not errors, "violations": errors, "recomputed_costs": costs}
