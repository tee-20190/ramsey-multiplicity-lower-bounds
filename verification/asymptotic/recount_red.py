"""Red schedules for all final times, second program (Proposition prop:certificate (vi)).

Each old interval is tested at its four corners. The constants K are computed in the reciprocal coordinate 1/b, and the
integrals of q and g are prefix sums that run forward. The conditions on the profile are checked by recount_profile.py.
"""
import json
from fractions import Fraction as F
from pathlib import Path

def enforce(condition):
    if not condition:
        raise ArithmeticError("red profile")

def table(rows):
    area=0
    t=f=0
    result=[]
    for s,h,_,_ in reversed(rows):
        z=F(10**10,s)
        y=F(h,s)
        enforce(t<z)
        area+=(z-t)*(y+f)/2
        t,f=z,y
        result.append((s,-(-(area*10**16/(t*t))//1)))
    return result[::-1]

o=json.loads((Path(__file__).parent/'witness.json').read_text(encoding="utf-8"))
M=10**12
X,V=zip(*o['knots'])
base=[2*M*o['g0']]
prefix=[0]
upper=[0]
for j,size in enumerate([r-l for l,r in zip(X,X[1:])]):
    base.append(base[j]+size*(V[j]+V[j+1]))
    prefix.append(prefix[j]+size*o['q'][j])
    upper.append(upper[-1]+size*base[-1])

for i,cell in enumerate(o['cells'],X.index(300000000000)):
    w=cell[1]
    lut=table(cell[3])
    for x in (i,i+1):
        lower=4*base[x]-(X[i+1]-X[i])**2
        prev=None
        for j,s in enumerate(cell[4]):
            b,K=lut[s]
            for k in (j,j+1):
                if k>x:
                    continue
                t=X[x]-X[k]
                u=min(i,k)
                gain=lower*(X[i]-X[u])-4*(upper[i]-upper[u])
                # Multiply the comparison by 8 M^3 w_integer 10^10.
                budget=(prefix[x]-prefix[k])*8*M*w*10**10+gain*(w+10**10)*10**10
                needed=(w*b*M+10**4*K*t)*t*8*M
                enforce(needed<=budget)
print("PASS red schedules for all final times, by integration in the reciprocal price")
