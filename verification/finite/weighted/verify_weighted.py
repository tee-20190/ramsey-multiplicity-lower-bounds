"""The 124 weighted rows, first program. The data are in weights.json, in the order of the induction.

Each row uses only the starting inequalities, which are typed in below, and rows that were accepted before it.
Every polynomial inequality is proved by nonnegative Bernstein coefficients after bisection. The numbers are rational.
"""
import json
from fractions import Fraction as F
from math import comb, lcm
from pathlib import Path
def require(b,text='invalid data'):
    if not b:
        raise ValueError(text)
def split(a,depth=0):
    if min(a)>=0:
        return
    require(depth<32 and min(a[0],a[-1])>=0,'polynomial inequality not proved')
    l,r=[],[]
    while a:
        l.append(a[0]<<(len(a)-1))
        r.append(a[-1]<<(len(a)-1))
        a=[x+y for x,y in zip(a,a[1:])]
    split(l,depth+1)
    split(r[::-1],depth+1)
# A triple (c,i,j) contributes c*x^i*(1-x)^j.
def prove(terms,L=0,H=1):
    n=max(i+j for c,i,j in terms)
    v=[F(0)]*(n+1)
    for c,i,j in terms:
        if not c:
            continue
        w=[F(c)]
        for a,b in [(L,H)]*i+[(1-L,1-H)]*j+[(1,1)]*(n-i-j):
            w=[a*x+b*y for x,y in zip(w+[0],[0]+w)]
        v=[x+y for x,y in zip(v,w)]
    v=[x/comb(n,i) for i,x in enumerate(v)]
    d=lcm(*(x.denominator for x in v))
    split([int(d*x) for x in v])
claims=[]
def add(i,j,w,t):
    claims.extend([(i,j,w,t),(j,i,F(1,w),t/w)])

def vertices(p,q):
    c={}
    for i,j,w,t in claims:
        if i>=p and j>=q:
            c[w]=max(c.get(w,0),t)
    require(c)
    v={(max(c.values()),0),(0,max(t/w for w,t in c.items()))}
    for w,t in c.items():
        for l,r in c.items():
            if w>l:
                b=(t-r)/(w-l)
                a=t-w*b
                if min(a,b)>0 and all(a+x*b>=y for x,y in c.items()):
                    v.add((a,b))
    return v

D,S=10**45,10**12
add(3,3,1,F(1,4))
for j in range(3,11):
    add(2,j,F(1,comb(j,2)),F(1,comb(j,2)))
add(5,7,1,F(1604,10**8))
add(5,7,2,F(2620,10**8))
add(6,6,1,F(331239,10**10))
add(7,7,1,F(2150,10**11))
add(4,7,1,F(224,10**6))
add(3,7,1,F(5868,10**6))
for j,t in enumerate((349,361,371,379,386,389),3):
    add(6,6,F(j,2),F(t,10**7))
rows=json.loads(Path(__file__).with_name('weights.json').read_text(encoding='utf-8'))
for row in rows:
    require(type(row)==list and all(type(x)==int for x in row[:7]))
    p,q,g,n,*e=row
    require(3<=p<=q<=10 and g>0 and n>0)
    A,B=vertices(p-1,q),vertices(p,q-1)
    g,T=F(g,100),F(n,D)
    if len(e)==2:
        h,k=e
        require(min(h,k)>=1 and q*T*h**(p-1)<=p and T*k**(q-1)<=g)
        a=F(h,1+(p-1)*h)
        b=F(k,1+(q-1)*k)
        ar,br=(p*a,(p-1)*a) if h>1 else (1,1)
        ab,bb=(q*b,(q-1)*b) if k>1 else (1,1)
        for r,s in A:
            for m,f in B:
                prove([(ar*r,p,0),(g*bb*s,q,0),(br*m,0,p),(g*ab*f,0,q),(-T,0,0)])
    else:
        h,K,l,left,right=e
        require(h>=2 and q*T*h**(p-1)<=p and T*h**(q-1)<=g)
        K,l=F(K,S),F(l,D)
        require(K>0 and l>=0)
        u=F(p,q)
        dr,db=F(h-1,h*p),F(h-1,h*q)
        dr+=(1-u)*K*(1-dr-db)/(1+K)
        z=(1-dr+u*K*db)/(1+u*K)
        require(db<z<1-dr)
        mix=vertices(p-1,q-1)
        for side,data,other in [(0,left,right),(1,right,left)]:
            require(type(data)==list and data)
            start=z if side else 1-z
            L=start
            for end,w,t in data:
                require(all(type(v)==int for v in (end,w,t)))
                H=start+(1-start)*F(end,5000)
                d,I,J=F(w,S),F(t,D),F(other[0][2],D)
                require(L<=H<=1 and 0<=d<=1-F(1,q if side else p))
                C,E=(p-2,1-F(1,q)-d) if side else (1-F(1,p)-d,q-2)
                for r,s in mix:
                    prove([(C*r,p-1,0),(g*K*E*s,q-1,0),(-l,1,0),(-I,0,0)])
                if H>L:
                    base=[(l,1,1),(I,1,0),(J,0,1)]
                    for r,s in A if side else B:
                        if side:
                            a,b,m,n,t,h0=r*(1+u*K),g*K*d*s,p,q,T*K,db
                        else:
                            a,b,m,n,t,h0=g*s*(1/u+K),d*r,q,p,T/u,dr
                        prove(base+[(a,m,0),(-a*start,m-1,0),(b,n,0),
                                    (-t,1,0),(t*h0,0,0)],L,H)
                L=H
            require(L==1,'table does not cover the interval')
    add(p,q,g,T)
for k,m,d in [(8,257,14),(9,664,19),(10,322,24)]:
    require(any(i==j==k and w==1 and t*10**d>=m for i,j,w,t in claims),'diagonal bound missing')
require(len(rows)==124)
print('PASS weighted inequalities,',len(rows),'rows, Bernstein form')
