"""The scalar inequality of the exchange criterion for orders 8, 9, 10, second program. The data are in exchange.json.

The rows in ../weighted/weights.json are used as proved inequalities; the programs in ../weighted prove them.
Homogeneous form of the concave term, and tangents with chords in the inner variable.
"""
from fractions import Fraction as Q
from math import lcm
import json
from pathlib import Path

def test(v,text='invalid data'):
    if not v:
        raise ValueError(text)

def lower_power(u,b,p):
    # Greatest integer k with k^p <= u^(p-1) * b.
    if u<=0 or b>=u:
        return u
    target=u**(p-1)*b
    high,low=u,0
    while high-low>1:
        m=(high+low)//2
        if m**p<=target:
            low=m
        else:
            high=m
    return low

def scalar(a,b,d,B,p):
    # Tangent of a*t^p on each cell. Secant of the remaining nonlinear term.
    N=352
    M=10**17
    test(a>=0 and B>=0)
    scale=lcm(a.denominator,b.denominator,J.denominator)
    P,R,W=[int(z*scale) for z in [a,b,J]]
    off=int(M*B/cap)
    start=d.numerator*(d.denominator-d.numerator)*N
    step=d.numerator**2
    den=d.denominator**2*N
    prev=None
    for i in range(N+1):
        root=lower_power((start-step*i)*M//den,off,p)
        v=(R*i*M+W*root*N)*2**p*N**(p-1)
        if i:
            delta=(2*i-1)**(p-1)*M*P
            val=min(prev+delta*(2*i-1-p),v+delta*(2*i-1+p))
            best=val if i==1 else min(best,val)
        prev=v
    return Q(best,M*scale*(2*N)**p)

base=Path(__file__).resolve().parent
bounds={}
for i,j,w,t,*aux in json.loads((base.parent/'weighted'/'weights.json').read_bytes()):
    test(all(type(v)==int for v in (i,j,w,t)))
    bounds.setdefault((i,j),{})[Q(w,100)]=Q(t,10**45)
bounds.setdefault((7,7),{})[1]=Q(225,10**10)
goals={8:Q(304,10**14),9:Q(775,10**19),10:Q(383,10**24)}
for entry in json.loads((base/'exchange.json').read_bytes()):
    test(type(entry)==list and all(type(k)==int for k in entry[:-1]))
    n,H,l,w,*controls,grid=entry
    T=goals.pop(n)
    p=n-1
    test(H>=2 and T*H**p<=1 and min(l,w)>0)
    eta,split,a,r,c,h=(Q(v,1000000) for v in controls)
    test(eta<=0 and 0<=split<=1 and 0<=r<=1 and c>0 and h>0)
    f=Q(p,n)
    cap=(p-1-l*f)/w
    test(cap>0)
    S=bounds[p,p][l]*Q(1,4**p)
    J=p*c**(p-1)*bounds[p,p][w]*cap/S
    # Active lines of the off-diagonal lower boundary, in order.
    lines=[]
    for g,t in sorted([*bounds[p,n].items(),(Q(0),Q(0))],reverse=True):
        while lines:
            old,b,v=lines[-1]
            s=(b-t)/(old-g)
            if s>v:
                break
            lines.pop()
        lines.append((g,t,s if lines else Q(0)))
    lo=Q(1,2)
    def small(u):
        return max(h,a-r*(1-split)*(2*u-1))
    def pair(z,m):
        return small(z)+(1-split)*(2*z-1) if m else small(z)
    for cell in grid:
        test(type(cell)==list and all(type(i)==int for i in cell))
        hi,b=(Q(i,10**6) for i in cell)
        test(lo<hi<=1 and 0<=b<f)
        z=(lo+hi)/2
        for x in (lo,hi):
            rhs=T*(x+small(x)-Q(H-1,H*n))/S
            v=eta*(z*z+x*(1-2*z))-J*c*(p-1)/p
            u0=split*z**(p-1)*((2*z-1)*z+(x-z)*(2*n*z-p))
            u1=b*z**p*(n*x-p*z)
            v+=min(u0*(t-g*s)+u1*s for g,t,s in lines)/S
            for maj in (True,False):
                d,mid=(x,z) if maj else (1-x,1-z)
                adj=abs(pair(hi,maj)-pair(lo,maj))*(hi-lo)/4
                if maj or hi<1:
                    B=d*pair(x,maj)-adj
                else:
                    B=d*min(pair(lo,maj),pair(hi,maj))
                pivot=mid if mid>=n*(hi-lo)/2 else mid-(hi-lo)/2
                coeff=(f-int(maj)*b)*pivot**p*(n*d-p*pivot)*4**p
                v+=scalar(coeff,-eta*mid*(2*d-mid),d,B,p)
            test(v>=rhs,'scalar inequality not proved')
        lo=hi
    test(lo==1,'segments do not cover the interval')
    print('order',n,'bound',T,'segments',len(grid))
test(not goals)
print('PASS bounds 304/10^14, 775/10^19, 383/10^24 for orders 8, 9, 10, tangents and chords')
