import gurobipy as gp
from gurobipy import GRB
from itertools import product

def set_objective(m, parameters, variables):
    I,P,J,K,T,S = parameters.sets
    data = parameters.data
    idx = parameters.index
    u,v,w,o,q,r,s,x,y,z = (variables[k] for k in ["u","v","w","o","q","r","s","x","y","z"])
    Q=gp.quicksum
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
    return components
