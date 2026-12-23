"""Profile, domains and local inequalities of the certificate, second program (Proposition prop:certificate (i)-(iv)).

The profile is integrated backwards from x=1. Logarithms are bounded by means of four integer square roots, that is a
sixteenth root, and 15 terms of the series of 2 artanh. No code is shared with verify_profile.py.
"""
from fractions import Fraction as Rat
from math import isqrt
from pathlib import Path
import json

def ensure(cond):
    if not cond:
        raise ArithmeticError('inequality or format')

D=1<<82
def log_bound(z):
    ensure(z>0)
    if z==1:
        return Rat(0)
    u=max(z,1/z)
    c=(u.numerator*D)//u.denominator
    for _ in range(4):
        c=isqrt(c*D)
    v=(c-D)*D//(c+D)
    ensure(0<=v and 4*v<=D)
    p=v
    acc=0
    for i in range(1,30,2):
        acc+=p//i
        p=(p*v*v)>>(82*2)
    ans=Rat(acc*32,D)
    return ans+Rat(1,10**14) if z>1 else -ans

def ex(z):
    ensure(z>0)
    term=s=Rat(1)
    for i in range(1,24):
        term*=z/(4*i)
        s+=term
    return 1/s**4

def val(n,scale=10**12):
    ensure(type(n)==int)
    return Rat(n,scale)

o=json.loads((Path(__file__).parent/'witness.json').read_text(encoding="utf-8"))
nodes=[tuple(map(val,row)) for row in o['knots']]
Q=list(map(val,o['q']))
start=next(i for i,(x,_) in enumerate(nodes) if x==Rat(3,10))
end=start+len(o['cells'])
ensure(nodes[end][0]==Rat(169,200) and len(Q)+1==len(nodes))
ensure(nodes[0][0]==0 and nodes[-1][0]==1 and min(Q)>=0)
gam=Rat(1527541343941043708336138,2*10**24)
ensure(log_bound(Rat(1000000,2146355)) < -gam)
f=r=gam
slopes=[]
for k in reversed(range(len(nodes))):
    x,h=nodes[k]
    a=2*f-x*h
    ensure(min(h,a,r,f)>0)
    slopes.append(a)
    if k<=start or k>=end:
        ensure(ex(a)+ex(h)<1)
    for q in Q[max(k-1,0):k+1]:
        ensure(2*(r-x*f)>=x*q)
    if k:
        y,t=nodes[k-1]
        d=x-y
        ensure(d>0 and (k>end or h<=t+d))
        r-=d*(Q[k-1]+(x*h+y*t+(x+y)*(h+t))/6)
        f-=d*(t+h)/2
ensure(f==val(o['g0']) and 2*ex(nodes[-1][1])<1)
slopes.reverse()
for j,row in enumerate(o['cells'],start):
    p,w=[val(i,10**10) for i in row[:2]]
    ensure(0<p<1 and w>0 and log_bound(1/(1-p))<min(slopes[j:j+2]))
    ensure(len(row[4])==j+1 and all(type(n)==int and 0<=n<len(row[3]) for n in row[4]))
    for family in row[2:4]:
        ensure(len(family)>1)
        for entry in family:
            b,L,v,u=[val(i,10**10) for i in entry]
            ensure(0<v<1 and 0<u<1 and min(b,L)>0)
            z=(1-v)*(1-p)
            top=z*log_bound(1-v)+(1-z)*log_bound((1-z)/p)
            ensure(top+w*log_bound(1/u)<w*(b+(1-u)*(1-v)))
            ensure(log_bound(1/p)+w*log_bound(1/(1-u))<L-w*u*(1/v-1))
print('PASS profile, outer ranges and local cost inequalities of the certificate, by backward integration')
