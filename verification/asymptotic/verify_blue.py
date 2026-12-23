"""Blue schedules, first program (Proposition prop:certificate (v)).

The maximum of the affine functions of s is convex in s, so the trapezoidal rule with 80 steps bounds its integral from above.
The conditions on the profile are checked by verify_profile.py.
"""
from fractions import Fraction as F
from bisect import bisect_right
import json
from pathlib import Path

def need(b):
    if not b:
        raise ValueError("blue check")

d=json.loads(Path(__file__).with_name('witness.json').read_bytes())
X,H=zip(*[(F(x,10**12),F(h,10**12)) for x,h in d['knots']])
G=[F(d['g0'],10**12)]
for i in range(len(X)-1):
    G.append(G[-1]+(X[i+1]-X[i])*(H[i+1]+H[i])/2)

def tangent(y):
    i=bisect_right(X,y)-1
    h=H[i]+(y-X[i])*(H[i+1]-H[i])/(X[i+1]-X[i])
    return G[i]+(y-X[i])*(h+H[i])/2,h

B=10**10
n=80
def area(lines):
    # Round intercepts upward and sum the endpoint trapezoids.
    tab=[(int(-(-z*B//1))*n,b) for z,b in lines]
    vals=[max(c+i*b for c,b in tab) for i in range(n+1)]
    return F(2*sum(vals)-vals[0]-vals[-1],2*n*n*B)

margin=1
for i,(_,w,rows,_,_) in enumerate(d['cells'],X.index(F(3,10))):
    m=len(rows)-1
    b,L,_,_=zip(*rows)
    need(all(a<=c for a,c in zip(L,L[1:])))
    J=[F(0)]
    for a,c in zip(L,L[1:]):
        J.append(J[-1]+F(a+c,2*m*B))
    mid=(X[i]+X[i+1])/2
    T=[mid*(1-F(2*j+1,2*m)) for j in range(m)]
    planes=list(map(tangent,T))
    for k in (i,i+1):
        g=G[k]-(X[i+1]-X[i])**2/8
        lines=[]
        for j in range(m+1):
            y=X[k]*(1-F(j,m))
            candidates=[]
            for r in range(max(0,j-1),min(j+1,m)):
                value,h=planes[r]
                candidates.append(value+h*(y-T[r])+(y-T[r])**2/2)
            z=(X[k]*J[j]+max(candidates)-g)*B/w
            lines.append((z,b[j]))
        margin=min(margin,g-area(lines))
        need(margin>0)
print("minimum margin in trillionths at least",margin*10**12//1)
print("PASS blue schedules at both ends of all",len(d['cells']),"cells")
