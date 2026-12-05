import gurobipy as gp
from gurobipy import GRB
from itertools import product

def add_constraints(m, parameters, variables):
    I,P,J,K,T,S = parameters.sets
    data = parameters.data
    idx = parameters.index
    u,v,w,o,q,r,s,x,y,z = (variables[k] for k in ["u","v","w","o","q","r","s","x","y","z"])
    cfg = data["configuration"][0]
    n = {(r["sku_id"],r["pack_id"]):r["units_per_pack"] for r in data["pack_composition"]}
    N = lambda i,p: n.get((i,p),0)
    lead = {r["pack_id"]:r["lead_time"] for r in data["pack"]}
    cap = {r["fdc_id"]:r["capacity"] for r in data["fdc"]}
    pipeline = idx("pipeline_arrivals","pack_id","period_id")
    d = idx("demand","sku_id","zone_id","period_id")
    moq = idx("moq","sku_id","period_id")
    Q=gp.quicksum
    def arrival(p,t):
        return u[p,t-lead[p]] if t-lead[p]>=1 else pipeline.get((p,t),{}).get("quantity",0)
    m.addConstrs((Q((N(i,p) if cfg["moq_mode"]=="sku_units" else 1)*u[p,t] for p in P if N(i,p)>0)>=moq[i,t]["minimum"] for i,t in product(I,T)),name="BR-001")
    m.addConstrs((Q(y[i,t]+Q(N(i,p)*(x[p,t]+arrival(p,t)) for p in P) for i in I)<=cfg["rdc_capacity"] for t in T),name="BR-002")
    m.addConstrs((Q(z[i,j,t]+Q(N(i,p)*w[p,j,t] for p in P)+o[i,j,t] for i in I)<=cap[j] for j,t in product(J,T)),name="BR-003")
    m.addConstrs((x[p,t+1]==x[p,t]+arrival(p,t)-v[p,t]-Q(w[p,j,t] for j in J) for p,t in product(P,T)),name="BR-004")
    m.addConstrs((y[i,t+1]==y[i,t]+Q(N(i,p)*v[p,t] for p in P)-Q(o[i,j,t] for j in J)-Q(r[i,k,t] for k in K) for i,t in product(I,T)),name="BR-005")
    m.addConstrs((z[i,j,t+1]==z[i,j,t]+Q(N(i,p)*w[p,j,t] for p in P)+o[i,j,t]-Q(q[i,j,k,t] for k in K) for i,j,t in product(I,J,T)),name="BR-006")
    m.addConstrs((Q(q[i,j,k,t] for j in J)+r[i,k,t]+s[i,k,t]==d[i,k,t]["quantity"] for i,k,t in product(I,K,T)),name="BR-007")
    # BR-008/009 enforced by nonnegative variable domains.
