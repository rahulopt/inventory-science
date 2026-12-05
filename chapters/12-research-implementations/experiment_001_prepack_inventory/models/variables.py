import gurobipy as gp
from gurobipy import GRB
from itertools import product

def create_variables(m, parameters):
    I,P,J,K,T,S = parameters.sets
    data = parameters.data
    idx = parameters.index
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
    for row in data["initial_pack_stock"]:
        x[row["pack_id"],1].LB=x[row["pack_id"],1].UB=row["quantity"]
    for row in data["initial_rdc_stock"]:
        y[row["sku_id"],1].LB=y[row["sku_id"],1].UB=row["quantity"]
    for row in data["initial_fdc_stock"]:
        z[row["sku_id"],row["fdc_id"],1].LB=z[row["sku_id"],row["fdc_id"],1].UB=row["quantity"]
    return dict(u=u,v=v,w=w,o=o,q=q,r=r,s=s,x=x,y=y,z=z)
