"""The 124 weighted rows, second program. The data are in weights.json, in the order of the induction.

Each row uses only the starting inequalities, which are typed in below, and rows that were accepted before it.
Every inequality is proved by a midpoint tangent for the convex part and a chord for the concave part. The numbers are rational.
"""
import json, math, pathlib
from fractions import Fraction as R
def check(ok,text='invalid data'):
    if not ok:
        raise ValueError(text)
# Sum c*t^k plus L*t*(1-t). The first sum is convex on [lo,1].
def tangent(terms,L=0,lo=R(0),hi=R(1)):
    n=max(2,max(k for k,c in terms))
    v=[R(0)]*(n+1)
    for k,c in terms:
        v[k]+=c
    scale=math.lcm(L.denominator,*(c.denominator for c in v))
    V=[int(c*scale) for c in v[::-1]]
    C=int(L*scale)
    check(C>=0)
    def interval(a,b,d,level):
        check(level<=36,'polynomial inequality not proved')
        mid=a+b
        d*=2
        w,s,dp=V[0],0,1
        for z in V[1:]:
            dp*=d
            s=s*mid+w
            w=w*mid+z*dp
        for e in [2*a,2*b]:
            if w+(e-mid)*s+C*e*(d-e)*d**(n-2)<0:
                interval(2*a,mid,d,level+1)
                interval(mid,2*b,d,level+1)
                break
    d=math.lcm(lo.denominator,hi.denominator)
    interval(int(lo*d),int(hi*d),d,0)
def hull(i,j):
    lines={R(0):R(0)}
    def line(k,v):
        lines[k]=max(lines.get(k,0),v)
    for p,q,w,t in proven:
        if p>=i and q>=j:
            line(w,t)
        if p>=j and q>=i:
            line(1/w,t/w)
    active=[]
    for k in sorted(lines,reverse=True):
        b=R(0)
        while active:
            last,L=active[-1]
            b=(lines[last]-lines[k])/(last-k)
            if b>L:
                break
            active.pop()
        active.append((k,b if active else R(0)))
    return [(lines[k]-k*b,b) for k,b in active]

proven=[(3,3,R(1),R(1,4)),(5,7,R(1),R(1604,10**8)),(5,7,R(2),R(262,10**7)),
        (6,6,R(1),R(331239,10**10)),(7,7,R(1),R(2150,10**11)),
        (4,7,R(1),R(224,10**6)),(3,7,R(1),R(5868,10**6))]
for u,v in [(3,349),(4,361),(5,371),(6,379),(7,386),(8,389)]:
    proven.append((6,6,R(u,2),R(v,10**7)))
for i in range(3,11):
    r=R(2,i*(i-1))
    proven.append((2,i,r,r))
cert=json.loads(pathlib.Path(__file__).with_name('weights.json').read_bytes())
for rec in cert:
    check(type(rec)==list and all(type(v) is int for v in rec[:7]))
    i,j,g,N,*tail=rec
    check(3<=i<=j<=10 and g>0 and N>0)
    g,T=R(g,100),R(N,10**45)
    if len(rec)==6:
        h,m=tail
        check(min(h,m)>0 and T<=min(R(i,j*h**(i-1)),R(g,m**(j-1))))
        a1,b1=(1,1) if h==1 else (R(i,i-1+R(1,h)),R(i-1,i-1+R(1,h)))
        a2,b2=(1,1) if m==1 else (R(j,j-1+R(1,m)),R(j-1,j-1+R(1,m)))
        for v,w in hull(i-1,j):
            for a,b in hull(i,j-1):
                S=[(0,-T),(i,v*a1),(j,g*w*b2)]
                for m,c in [(i,a*b1),(j,g*b*a2)]:
                    S.extend((k,c*(-1)**k*math.comb(m,k)) for k in range(m+1))
                tangent(S)
    else:
        r,A,P,X,Y=tail
        k,L=R(A,10**12),R(P,10**45)
        check(2<=r and T<=min(R(i,j*r**(i-1)),R(g,r**(j-1))) and k>0 and L>=0)
        u=R(j,i)
        r0,t0=R(r-1,i*r),R(r-1,j*r)
        m=(1-r0-t0)*k/(k+1)
        z=t0+m/k
        r1=1-z-m/u
        check(0<z<1 and m>0)
        V=hull(i-1,j-1)
        def pieces(table,start):
            prev=start
            for row in table:
                check(type(row)==list and all(type(v) is int for v in row))
                n,D,E=row
                w=start+R(n,5000)*(1-start)
                check(prev<=w<=1)
                yield R(D,10**12),R(E,10**45),prev,w
                prev=w
            check(prev==1,'table does not cover the interval')
        y0,h0=R(X[0][2],10**45),R(Y[0][2],10**45)
        for b,h,a,c in pieces(Y,z):
            check(0<=b<=R(j-1,j))
            for p,q in V:
                tangent([(i-1,p*(i-2)),(j-1,q*g*k*(R(j-1,j)-b)),(1,-L),(0,-h)])
            if c>a:
                for p,q in hull(i-1,j):
                    tangent([(0,y0+T*k*t0),(1,h-y0-T*k),(i,p*(1+k/u)),
                             (i-1,p*(r1-1-k*t0/u)),(j,q*g*b*k)],L,a,c)
        for b,y,a,c in pieces(X,1-z):
            check(0<=b<=R(i-1,i))
            for p,q in V:
                tangent([(i-1,p*(R(i-1,i)-b)),(j-1,q*g*k*(j-2)),(1,-L),(0,-y)])
            if c>a:
                for p,q in hull(i,j-1):
                    tangent([(0,h0+T*u*r1),(1,y-h0-T*u),(j,q*g*(u+k)),
                             (j-1,q*g*(k*(t0-1)-u*r1)),(i,p*b)],L,a,c)
    proven.append((i,j,R(g),T))
for k,t in [(8,R(257,10**14)),(9,R(664,10**19)),(10,R(322,10**24))]:
    check(max(v for i,j,w,v in proven if i==j==k and w==1)>=t,'diagonal bound missing')
check(len(cert)==124)
print('PASS weighted inequalities,',len(cert),'rows, tangents and chords')
