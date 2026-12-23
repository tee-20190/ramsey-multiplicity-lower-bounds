"""Blue schedules, second program (Proposition prop:certificate (v)).

The upper envelope of the affine functions of s is found exactly by intersecting lines, and integrated exactly.
The conditions on the profile are checked by recount_profile.py.
"""
import json
from pathlib import Path
from fractions import Fraction as R
from bisect import bisect_left

def demand(c):
    if not c:
        raise ArithmeticError('blue profile')

def area(functions):
    stack=[]
    for slope,constant in sorted(set(functions)):
        while stack:
            m,n,t=stack[-1]
            if m==slope:
                stack.pop()
                continue
            cut=(n-constant)/(slope-m)
            if cut>t:
                break
            stack.pop()
        stack.append((slope,constant,cut if stack else R(0)))
    value=0
    stop=R(1)
    for m,n,t in reversed(stack):
        if t<stop:
            value+=(stop-t)*(2*n+(t+stop)*m)/2
            stop=t
    return value

raw=json.loads((Path(__file__).parent/'witness.json').read_text(encoding="utf-8"))
x,h=map(lambda column:[R(u,10**12) for u in column],zip(*raw['knots']))
curv=[(t-s)/(b-a) for a,b,s,t in zip(x,x[1:],h,h[1:])]
g=[R(raw['g0'],10**12)]
for i,a in enumerate(curv):
    size=x[i+1]-x[i]
    g.append(g[-1]+size*(h[i]+a*size/2))

def majorant(y):
    i=bisect_left(x,y)-1
    s=h[i]+curv[i]*(y-x[i])
    m=s-y
    c=g[i]+h[i]*(y-x[i])+curv[i]*(y-x[i])**2/2-y*m-y*y/2
    return lambda z:c+z*m+z*z/2

for j,cell in enumerate(raw['cells'],x.index(R(3,10))):
    mass=R(cell[1],10**10)
    path=[(R(b,10**10),R(L,10**10)) for b,L,v,u in cell[2]]
    segments=len(path)-1
    for k in [j+1,j]:
        base=g[k]-(x[j+1]-x[j])**2/8
        lines=[]
        loss=0
        for t,((b,L),(c,M)) in enumerate(zip(path,path[1:])):
            demand(L<=M)
            poly=majorant((x[j+1]+x[j])*(2*(segments-t)-1)/(4*segments))
            for cost,i in [(b,t),(c,t+1)]:
                height=poly(x[k]*(segments-i)/segments)
                lines.append((cost,(height+loss-base)/mass))
                if i==t:
                    loss+=x[k]*(L+M)/(2*segments)
        demand(area(lines)<base)
print('PASS blue schedules, exact integrals of the upper envelopes')
