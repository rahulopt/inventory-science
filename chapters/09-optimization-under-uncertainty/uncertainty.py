"""Exact finite-scenario newsvendor benchmark; standard library only."""
from math import isclose

DEMAND = (6, 8, 10, 12, 14)
PROB = (0.1, 0.2, 0.4, 0.2, 0.1)

def loss(q, d, over=2, under=8):
    return over*max(q-d,0)+under*max(d-q,0)

def scores(q, epsilon=0.25, demand=DEMAND, prob=PROB):
    if not demand or len(demand)!=len(prob) or any(p<0 for p in prob) or not isclose(sum(prob),1):
        raise ValueError("Invalid probability model")
    if not 0<=epsilon<=1:
        raise ValueError("epsilon must be in [0,1]")
    costs=[loss(q,d) for d in demand]
    expected=sum(p*c for p,c in zip(prob,costs))
    worst=max(costs)
    return expected,worst,(1-epsilon)*expected+epsilon*worst

def optimize(epsilon=0.25):
    quantities=range(max(DEMAND)+1)
    return {name:min(quantities,key=lambda q:scores(q,epsilon)[i])
            for i,name in enumerate(("stochastic","robust","dro"))}

def information_values():
    rp=min(scores(q)[0] for q in range(max(DEMAND)+1))
    ev=round(sum(d*p for d,p in zip(DEMAND,PROB)))
    eev=scores(ev)[0]
    ws=sum(p*loss(d,d) for d,p in zip(DEMAND,PROB))
    return {"RP":rp,"EEV":eev,"WS":ws,"VSS":eev-rp,"EVPI":rp-ws}

if __name__=="__main__":
    for name,q in optimize().items():
        print(name,q,tuple(round(v,3) for v in scores(q)))
    print(information_values())
