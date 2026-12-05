"""Known-demand prepack MILP; no adaptive DRO claims."""
import gurobipy as gp
from gurobipy import GRB
from itertools import product

def build_model(data):
    """Accept a validated input contract; return model and variable groups."""
    def idx(table, *keys):
        return {tuple(r[k] for k in keys): r for r in data[table]}
    I,P,J,K,T = ([r[k] for r in data[a]] for a,k in [
        ("sku","sku_id"),("pack","pack_id"),("fdc","fdc_id"),
        ("zone","zone_id"),("period","period_id")])
    T = sorted(T)
    S = T + [T[-1]+1]
    cfg = data["configuration"][0]
    n = {(r["sku_id"],r["pack_id"]):r["units_per_pack"] for r in data["pack_composition"]}
    N = lambda i,p: n.get((i,p),0)
    lead = {r["pack_id"]:r["lead_time"] for r in data["pack"]}
    cap = {r["fdc_id"]:r["capacity"] for r in data["fdc"]}
    pipeline = idx("pipeline_arrivals","pack_id","period_id")
    d = idx("demand","sku_id","zone_id","period_id")
    moq = idx("moq","sku_id","period_id")
    m = gp.Model("deterministic_prepack")
    u=m.addVars(P,T,vtype=GRB.INTEGER,name="u")
    v=m.addVars(P,T,vtype=GRB.INTEGER,name="v")
    w=m.addVars(P,J,T,vtype=GRB.INTEGER,name="w")
    o=m.addVars(I,J,T,name="o")
    q=m.addVars(I,J,K,T,name="q")
    r=m.addVars(I,K,T,name="r")
    s=m.addVars(I,K,T,name="s")
    x=m.addVars(P,S,vtype=GRB.INTEGER,name="x")
    y=m.addVars(I,S,name="y")
    z=m.addVars(I,J,S,name="z")
    Q=gp.quicksum
    def arrival(p,t):
        return u[p,t-lead[p]] if t-lead[p]>=1 else pipeline.get((p,t),{}).get("quantity",0)
    for row in data["initial_pack_stock"]:
        x[row["pack_id"],1].LB=x[row["pack_id"],1].UB=row["quantity"]
    for row in data["initial_rdc_stock"]:
        y[row["sku_id"],1].LB=y[row["sku_id"],1].UB=row["quantity"]
    for row in data["initial_fdc_stock"]:
        z[row["sku_id"],row["fdc_id"],1].LB=z[row["sku_id"],row["fdc_id"],1].UB=row["quantity"]
    m.addConstrs((Q((N(i,p) if cfg["moq_mode"]=="sku_units" else 1)*u[p,t] for p in P if N(i,p)>0)>=moq[i,t]["minimum"] for i,t in product(I,T)),name="BR-001")
    m.addConstrs((Q(y[i,t]+Q(N(i,p)*(x[p,t]+arrival(p,t)) for p in P) for i in I)<=cfg["rdc_capacity"] for t in T),name="BR-002")
    m.addConstrs((Q(z[i,j,t]+Q(N(i,p)*w[p,j,t] for p in P)+o[i,j,t] for i in I)<=cap[j] for j,t in product(J,T)),name="BR-003")
    m.addConstrs((x[p,t+1]==x[p,t]+arrival(p,t)-v[p,t]-Q(w[p,j,t] for j in J) for p,t in product(P,T)),name="BR-004")
    m.addConstrs((y[i,t+1]==y[i,t]+Q(N(i,p)*v[p,t] for p in P)-Q(o[i,j,t] for j in J)-Q(r[i,k,t] for k in K) for i,t in product(I,T)),name="BR-005")
    m.addConstrs((z[i,j,t+1]==z[i,j,t]+Q(N(i,p)*w[p,j,t] for p in P)+o[i,j,t]-Q(q[i,j,k,t] for k in K) for i,j,t in product(I,J,T)),name="BR-006")
    m.addConstrs((Q(q[i,j,k,t] for j in J)+r[i,k,t]+s[i,k,t]==d[i,k,t]["quantity"] for i,k,t in product(I,K,T)),name="BR-007")
    # BR-008/009 enforced by nonnegative variable domains.
    pc=idx("pack_cost","pack_id","period_id")
    dc=idx("direct_fulfillment_cost","sku_id","zone_id","period_id")
    def cost(table, keys, variables):
        return Q(row["cost"]*variables[key] for key,row in idx(table,*keys).items())
    components={
        "procurement":Q(pc[p,t]["procurement"]*u[p,t] for p,t in product(P,T)),
        "unpacking":Q(pc[p,t]["unpacking"]*v[p,t] for p,t in product(P,T)),
        "pack_transfer":cost("pack_transfer_cost",("pack_id","fdc_id","period_id"),w),
        "loose_transfer":cost("loose_transfer_cost",("sku_id","fdc_id","period_id"),o),
        "fdc_fulfillment":cost("fdc_fulfillment_cost",("sku_id","fdc_id","zone_id","period_id"),q),
        "rdc_fulfillment":Q(dc[i,k,t]["rdc_cost"]*r[i,k,t] for i,k,t in product(I,K,T)),
        "drop_shipping":Q(dc[i,k,t]["drop_ship_cost"]*s[i,k,t] for i,k,t in product(I,K,T)),
        "pack_holding":Q(pc[p,t]["holding"]*x[p,t+1] for p,t in product(P,T)),
        "rdc_holding":Q(row["cost"]*y[i,t+1] for (i,t),row in idx("rdc_holding_cost","sku_id","period_id").items()),
        "fdc_holding":Q(row["cost"]*z[i,j,t+1] for (i,j,t),row in idx("fdc_holding_cost","sku_id","fdc_id","period_id").items()),
    }
    m.setObjective(Q(components.values()),GRB.MINIMIZE)
    m.update()
    return m,dict(u=u,v=v,w=w,o=o,q=q,r=r,s=s,x=x,y=y,z=z),components
