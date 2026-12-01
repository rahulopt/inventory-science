"""Small exact integer allocation and analytical risk-pooling examples."""
from math import sqrt

def pooled_sd(sd_a, sd_b, rho):
    if min(sd_a, sd_b) < 0 or not -1 <= rho <= 1:
        raise ValueError("Invalid standard deviations or correlation")
    return sqrt(max(0, sd_a**2 + sd_b**2 + 2*rho*sd_a*sd_b))

def allocate(stock, needs, penalties):
    """Minimize weighted unmet deterministic need, with identical unit resource use."""
    if not isinstance(stock,int) or stock<0 or len(needs)!=len(penalties):
        raise ValueError("Invalid stock or dimensions")
    if any(not isinstance(n,int) or n<0 for n in needs) or any(p<0 for p in penalties):
        raise ValueError("Invalid needs or penalties")
    result=[0]*len(needs)
    remaining=stock
    for i in sorted(range(len(needs)),key=lambda i:-penalties[i]):
        result[i]=min(remaining,needs[i])
        remaining-=result[i]
    return result,sum(p*(n-a) for p,n,a in zip(penalties,needs,result))

if __name__=="__main__":
    print("Independent pooled buffer:",1.645*pooled_sd(10,10,0))
    print("Allocation and unmet-demand cost:",allocate(20,[10,12,8],[5,9,2]))
