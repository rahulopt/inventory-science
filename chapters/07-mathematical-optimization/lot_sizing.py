"""Uncapacitated deterministic lot sizing: dynamic programming and optional Gurobi MILP."""
from math import inf

def lot_sizing(demand, setup, holding):
    """Zero initial/terminal inventory, no shortages, zero lead time.
    Constant unit purchasing cost is omitted from the objective.
    """
    if min([setup, holding, *demand]) < 0:
        raise ValueError("Nonnegative inputs required")
    n = len(demand)
    best = [0.0] + [inf]*n
    parent = [None]*(n+1)
    for j in range(1,n+1):
        for i in range(j):
            quantity = sum(demand[i:j])
            cost = (setup if quantity else 0) + holding*sum(
                (k-i)*demand[k] for k in range(i,j))
            candidate = best[i]+cost
            if candidate < best[j]:
                best[j], parent[j] = candidate, i
    orders = [0]*n
    j = n
    while j:
        i = parent[j]
        orders[i] = sum(demand[i:j])
        j = i
    return best[n], orders

def ledger(demand, orders, setup, holding):
    if len(demand) != len(orders):
        raise ValueError("Lengths must match")
    stock = 0
    rows = []
    for t,(d,q) in enumerate(zip(demand,orders)):
        stock += q-d
        if stock < -1e-8:
            raise ValueError("Infeasible stock balance")
        rows.append((t+1,d,q,stock,setup*(q>0)+holding*stock))
    return rows

def gurobi_lot_sizing(demand, setup, holding):
    """Requires gurobipy and a usable license. No solver required for DP."""
    import gurobipy as gp
    from gurobipy import GRB
    if min([setup, holding, *demand]) < 0:
        raise ValueError("Nonnegative inputs required")
    n = len(demand)
    if not n:
        return 0.0, []
    with gp.Model("lot_sizing") as model:
        q=model.addVars(n,lb=0,name="order")
        inv=model.addVars(n,lb=0,name="stock")
        y=model.addVars(n,vtype=GRB.BINARY,name="setup")
        for t in range(n):
            model.addConstr(inv[t]==(inv[t-1] if t else 0)+q[t]-demand[t])
            model.addConstr(q[t]<=sum(demand[t:])*y[t])
        model.addConstr(inv[n-1]==0)
        model.setObjective(gp.quicksum(setup*y[t]+holding*inv[t] for t in range(n)),GRB.MINIMIZE)
        model.Params.OutputFlag=0
        model.Params.MIPGap=0
        model.optimize()
        if model.Status != GRB.OPTIMAL:
            raise RuntimeError(f"Solver did not prove optimality: {model.Status}")
        return model.ObjVal,[q[t].X for t in range(n)]

if __name__=="__main__":
    d=[4,6,2,8]
    cost,orders=lot_sizing(d,10,1)
    print("Optimal setup + holding cost:",cost)
    print("Day, demand, order, ending stock, cost")
    for row in ledger(d,orders,10,1):
        print(row)
