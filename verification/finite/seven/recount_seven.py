"""The scalar inequality for seven-cliques on 3600 boxes, second program. The data are in seven.json.

Monotone bounds in the root degree on each box, then tangents and chords in the codegree variable.
All numbers are integers.
"""
import json
from pathlib import Path
from math import isqrt

def bad(text='invalid data'):
    raise ValueError(text)

cert=json.loads(Path(__file__).with_name('seven.json').read_text(encoding='utf-8'),parse_float=bad,parse_constant=bad)
for name,val in zip(['A','C','E','F'],[1610000,3614000,3493000,3794000]):
    if type(cert[name])!=int or cert[name]!=val:
        bad()
T,L,B=cert['target'],cert['eta'],cert['b']
if not B or any(type(v)!=int for v in [T,L,*B]) or min(B)<0 or max(B)>100:
    bad()
if L>0 or T<2250 or T*1000**6>55**6*10**11 or 98*611>100*600:
    bad()

S=96
cuts=24
D=2000*cuts*len(B)
G=2*S
X=10**8
W=X*7
scale=W*G**7
J=cert['E']*44//25
# Precompute endpoint tangent coefficients for convex monomials.
def tangent(k,m,r):
    return m**(k-1)*(m+k*(r-m))*G**(7-k)

data=[]
for i in range(S):
    m=2*i+1
    for r in (2*i,2*i+2):
        data.append((r,tangent(5,m,r),r**6*G,tangent(7,m,r),
                     tangent(6,G-m,G-r),tangent(7,G-m,G-r)))

def scaled_phi(z,l):
    # z scaled by DG, l by D. Take the lower integer sixth root.
    u=z*X//(D*G)
    if u<=0 or 44*z<=25*l*G:
        return u
    n=isqrt(u**5*l*25*X//(44*D))
    lo,hi=0,u
    while hi-lo>1:
        k=(lo+hi)//2
        if k*k*k<=n:
            lo=k
        else:
            hi=k
    return lo

def orientation(a,b):
    t=a+1000
    e=D-a
    f=D-t
    def slope(x):
        return (206*D-120*max(0,x-D//2))//1000
    k,j=slope(e),slope(f)
    h=max(0,2*a-D)
    z=min(7*h,2*a)//25
    q=3*h//10
    p=cert['A']*a**6*W
    u,v=p*(q+5*z),p*6*z
    y=p*a*b*21//2500
    w=a**7*W
    g,r=w*6*(100-b)//700,w*49*b//5000
    C,F=cert["C"],cert["F"]
    bonus=(F-C)*(49 if a>=D//2 else 59)*w//25
    l=max(3*D//100, 6*D//25-7*abs(2*e-D)//10)
    l+=7*max(D-2*e,0)//10
    left=42*G**7*J*a*k**5*D
    right=42*G**7*J*t*j**5*D
    shift=-5*J*e*j**6*scale
    mult=L*t*t*D**5*W*G**6
    adj=[]
    for x in range(0,G+1,2):
        root=scaled_phi(f*G-t*(G-x),l)
        adj.append(min(left*root,right*root)+shift+mult*x)
    def weighted(m,n):
        v0=g*m+r*n
        return min(F*v0,(3*C-2*F)*v0+bonus*m)
    return min(min(u*x-v*d,y*c)+weighted(m,n)+adj[i//2] for i,x,d,c,m,n in data)

for ix,b in enumerate(B):
    for sub in range(cuts):
        a=D//2+1000*(cuts*ix+sub)
        t=a+1000
        total=orientation(a,b)+orientation(D-t,0)
        # h(m) is the max of two affine functions.
        def h(x):
            return x+max(3*D//100,6*D//25-7*(2*x-D)//10)-135*D//1000
        target=T*max(h(a),h(t))*D+L*(D**2-3*a*(D-a))
        if total<target*scale*D**5:
            bad('scalar inequality not proved')
print(f'PASS seven-clique bound {T}/10^11, tangents and chords on {len(B)*cuts} boxes')
