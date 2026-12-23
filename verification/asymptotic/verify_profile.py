"""Profile, domains and local inequalities of the certificate, first program (Proposition prop:certificate (i)-(iv)).

Exact fractions and integers. Exponentials are bounded by reciprocals of partial Taylor sums, logarithms by the series of
2 artanh with 19 terms, rounded in the safe direction. The integrals (v) and (vi) are in verify_blue.py and verify_red.py.
"""
from fractions import Fraction as F
import json
from pathlib import Path

def check(t):
    if not t:
        raise ValueError("inequality or format")

def reject(s):
    raise ValueError(s)

A, B, M = 10**12, 10**10, 10**20

def integer(x):
    check(type(x) is int)
    return x

def upper_exp_neg(x):
    check(x>0)
    v=F(1)
    for j in range(48,0,-1):
        v=1+x*v/j
    return 1/v

def series(n,d):
    t=(n-d)*M//(n+d)
    check(0<=3*t<=M)
    a=t
    total=0
    for k in range(1,39,2):
        total+=a//k
        a=a*t*t//(M*M)
    return 2*total

two=series(2,1)
def loghi(n,d):
    check(n>0 and d>0)
    j=0
    while n<d:
        n*=2
        j-=1
    while n>=2*d:
        d*=2
        j+=1
    return F(series(n,d)+j*two+1000*(1+abs(j)),M)

def menu(rows,P,w):
    for row in rows:
        b,L,v,u=[F(integer(t),B) for t in row]
        check(0<v<1 and 0<u<1 and b>0 and L>0)
        q=P+v*(1-P)
        def lg(x):
            return loghi(x.numerator,x.denominator)
        kl=q*lg(q/P)+(1-q)*lg(1-v)
        check(b>kl/w+lg(1/u)-(1-v)*(1-u))
        check(L>lg(1/P)+w*lg(1/(1-u))+w*(1-v)*u/v)

data=json.loads(Path(__file__).with_name('witness.json').read_bytes(),parse_float=reject,parse_constant=reject)
X,H=zip(*[(F(integer(x),A),F(integer(h),A)) for x,h in data['knots']])
Q=[F(integer(q),A) for q in data['q']]
G=[F(integer(data['g0']),A)]
J=[F(0)]
check(X[0]==0 and X[-1]==1 and G[0]>0 and len(Q)==len(X)-1)
i=X.index(F(3,10))
j=X.index(F(169,200))
for k,(l,r,h,t,q) in enumerate(zip(X,X[1:],H,H[1:],Q)):
    check(0<=l<r and min(h,t)>0 and q>=0)
    check(k>=j or t-h<=r-l)
    G.append(G[-1]+(r-l)*(h+t)/2)
    J.append(J[-1]+(r-l)*(q+((2*l+r)*h+(l+2*r)*t)/6))
R=[z+G[-1]-J[-1] for z in J]
a=[2*g-x*h for x,g,h in zip(X,G,H)]
check(min(a)>0 and R[0]>0 and 2*upper_exp_neg(H[-1])<1)
check(G[-1]==F(1527541343941043708336138,2*10**24))
v=F(1146355,3146355)
check(G[-1]<sum(2*v**k/k for k in range(1,31,2)))
for k in range(len(X)):
    if k<=i or k>=j:
        check(upper_exp_neg(H[k])+upper_exp_neg(a[k])<1)
    for q in Q[max(0,k-1):k+1]:
        check(2*R[k]>=X[k]*(2*G[k]+q))
check(len(data['cells'])==j-i)
for k,(p,w,blue,red,choice) in enumerate(data['cells'],i):
    P,w=F(integer(p),B),F(integer(w),B)
    check(0<P<=1-upper_exp_neg(min(a[k:k+2])) and w>0)
    check(len(blue)>=2 and len(red)>=2 and len(choice)==k+1)
    check(all(0<=integer(s)<len(red) for s in choice))
    menu(blue+red,P,w)
print(len(X),"knots,",j-i,"cells, exponent",G[-1])
print("PASS profile, outer ranges and local cost inequalities of the certificate, exponent below log 2.146355")
