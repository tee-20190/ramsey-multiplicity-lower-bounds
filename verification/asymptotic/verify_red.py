"""Red schedules for all final times, first program (Proposition prop:certificate (vi)).

Integers only. Each old interval is tested at its corners with both adjacent choices of the index. The count printed at the
end contains one additional trivial test with T=0 in each cell, so it is 1495775+475.
The conditions on the profile are checked by verify_profile.py.
"""
import json
from pathlib import Path

def need(b):
    if not b:
        raise ValueError("red test failed")

A,B=10**12,10**10
data=json.loads(Path(__file__).with_name('witness.json').read_bytes())
X,H=zip(*data['knots'])
G=[8*A*data['g0']]
Q=[0]
for j,q in enumerate(data['q']):
    step=X[j+1]-X[j]
    G.append(G[-1]+4*step*(H[j+1]+H[j]))
    Q.append(Q[-1]+q*step)

def coefficients(rows):
    b,L,_,_=zip(*rows)
    K=[0]*len(L)
    K[-1]=(L[-1]+1)//2
    for j in reversed(range(len(b)-1)):
        a,c=b[j:j+2]
        need(0<a<c)
        numerator=(c-a)*(c*L[j]+a*L[j+1])+2*a*a*K[j+1]
        K[j]=-(-numerator//(2*c*c))
    return b,K

checks=0
for i,(_,w,_,rows,choices) in enumerate(data['cells'],X.index(3*A//10)):
    b,K=coefficients(rows)
    for k in (i,i+1):
        D=0
        for j in range(i,-1,-1):
            if j<i:
                val=G[k]-(X[i+1]-X[i])**2-G[j+1]
                D+=(X[j+1]-X[j])*val
            left=8*A*B*w*(Q[k]-Q[j])+B*(w+B)*D
            t=X[k]-X[j]
            # At a shared corner test both adjacent panel choices.
            for u in choices[max(0,j-1):j+1]:
                need(left>=8*A*t*(w*b[u]*A+B*t*K[u]))
                checks+=1
print("PASS red schedules for all final times, corner tests",checks)
