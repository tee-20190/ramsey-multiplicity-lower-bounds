"""The scalar inequality of the exchange criterion for orders 8, 9, 10, first program. The data are in exchange.json.

The rows in ../weighted/weights.json are used as proved inequalities; the programs in ../weighted prove them.
Midpoint tangents in the degree, and Bernstein coefficients with integer p-th roots in the inner variable.
"""
import json
from fractions import Fraction as F
from math import lcm
from pathlib import Path

def require(v,text='invalid data'):
    if not v:
        raise ValueError(text)

folder=Path(__file__).resolve().parent
previous=json.loads((folder.parent/'weighted'/'weights.json').read_bytes())
rows=json.loads((folder/'exchange.json').read_bytes())
S=10**6
D=10**45
N=480
R=2**45

def iroot(v,p):
    a=1<<((v.bit_length()+p-1)//p)
    while a**p>v:
        a=((p-1)*a+v//a**(p-1))//p
    require(a**p<=v<(a+1)**p)
    return a

def inner(d,L,a,b,c):
    # a*t^p + b*t + c*F(1-d-d*t,L)
    require(a>=0 and c>=0 and L>0)
    w=lcm(a.denominator,b.denominator,c.denominator)
    A,B,C=[int(x*w) for x in (a,b,c)]
    z=L/kappa
    P=d.denominator*N
    num=z.numerator*R**p
    den=z.denominator*P**(p-1)
    high=None
    for i in range(N+1):
        v=P-d.numerator*(N+i)
        root=v*R//P
        if v*z.denominator>P*z.numerator:
            root=iroot(num*v**(p-1)//den,p)
        y=(B*i*R+C*root*N)*N**(p-1)
        if i:
            for j in range(p+1):
                g=(p-j)*last+j*y+p*R*A*(i-1)**(p-j)*i**j
                high=g if high is None else min(high,g)
        last=y
    return F(high,p*w*R*N**p)

def values(i,j):
    out={}
    for a,b,w,t,*_ in previous:
        require(all(type(u) is int for u in (a,b,w,t)))
        if a==i and b==j:
            out[F(w,100)]=F(t,D)
    return out

def points(V):
    yield max(V.values()),0
    yield 0,max(t/g for g,t in V.items())
    for g,a in V.items():
        for h,b in V.items():
            if h>=g:
                continue
            v=(a-b)/(g-h)
            u=a-g*v
            if min(u,v)>0 and all(u+k*v>=t for k,t in V.items()):
                yield u,v

require(len(rows)==3)
for k,row in enumerate(rows,8):
    require(type(row)==list and all(type(x)==int for x in row[:-1]))
    n,h,lam,xi,*pars,pieces=row
    require(n==k and lam>=1 and xi>=1 and h>=2)
    p=n-1
    T=[F(304,10**14),F(775,10**19),F(383,10**24)][k-8]
    require(T*h**p<=1)
    l,alpha,U,r,c,floor=(F(x,S) for x in pars)
    require(l<=0 and 0<=alpha<=1 and 0<=r<=1 and c>0 and floor>0)
    f,delta=F(p,n),F(h-1,h*n)
    V=values(p,p)
    if p==7:
        V[1]=F(225,10**10)
    hull=list(points(values(p,n)))
    kappa=(n-2-f*lam)/xi
    require(kappa>0)
    scale=V[lam]/4**p
    fac=kappa*V[xi]/scale
    slope=p*fac*c**(p-1)
    const=(p-1)*fac*c**p
    lo=F(1,2)
    for pair in pieces:
        require(type(pair)==list and all(type(x)==int for x in pair))
        hi,b=(F(x,S) for x in pair)
        require(lo<hi<=1 and 0<=b<f)
        z=(lo+hi)/2
        for x in (lo,hi):
            y=1-x
            m=max(floor,U-r*(2*x-1)*(1-alpha))
            def part(d,e,L,B):
                pivot=e if e>=n*(hi-lo)/2 else e-(hi-lo)/2
                a=(f-B)*4**p*pivot**p*(pivot+n*(d-pivot))
                return inner(d,L,a,-l*e*(2*d-e),slope*d)
            G=part(x,z,m+(1-alpha)*(2*x-1),b)+part(y,1-z,m,0)
            a=alpha*((2*z-1)*z**p+(x-z)*z**(p-1)*(2*z+p*(2*z-1)))
            j=b*z**p*(z+n*(x-z))
            G+=min(a*u+j*v for u,v in hull)/scale
            G+=l*(z*(1-z)+(1-2*z)*(x-z))-const-slope*(hi-lo)**2/(p*floor)
            require(G*scale>=T*(x+m-delta),'scalar inequality not proved')
        lo=hi
    require(lo==1,'segments do not cover the interval')
    print('order',n,'bound',T,'segments',len(pieces))
print('PASS bounds 304/10^14, 775/10^19, 383/10^24 for orders 8, 9, 10, Bernstein form')
