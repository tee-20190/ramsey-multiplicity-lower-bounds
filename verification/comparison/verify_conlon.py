"""Bounds for the constant of Conlon, first program (Proposition prop:conlon).

X(h) = h * integral over [h, infinity) of dv/(v^2 (e^v - 1)) is enclosed by midpoint and trapezoidal sums on six dyadic
intervals with 1024 panels each, and a tail bound. This gives 0.357772 < h_* < 0.357775 for the root of X(h) = 1.
"""
import json
from pathlib import Path
from fractions import Fraction as F

def require(x):
    if not x:
        raise ValueError('failed Conlon comparison')

def reject(x):
    raise ValueError(x)

def unique(items):
    require(len(items)==len(dict(items)))
    return dict(items)

w=json.loads(Path(__file__).with_name('conlon.json').read_text(encoding="utf-8"),parse_float=reject,
             parse_constant=reject,object_pairs_hook=unique)
require(w==dict(denominator=1000000,h=[357772,357775],base=[2180580,2180590]))
D=w['denominator']
S=10**18

def exponential(x,d):
    # Lower and upper multiples of S for exp(x/d).
    require(0<x<=24*d)
    lo=hi=a=b=S
    for i in range(1,97):
        a=a*x//(i*d)
        b=-((-b*x)//(i*d))
        lo+=a
        hi+=b
    # All remaining ratios are below 1/4.
    return lo,hi+b

def integrand(x,d):
    a,b=exponential(x,d)
    num=d*d*S*S
    return num//(x*x*(b-S)),num//(x*x*(a-S))+1

def integral(h):
    N=1024
    low=high=0
    for j in range(6):
        r=h*2**j
        for i in range(N):
            low+=2*r*integrand(r*(2*N+2*i+1),2*N*D)[0]
            high+=r*(integrand(r*(N+i),N*D)[1]+integrand(r*(N+i+1),N*D)[1])
    tail=F(S,64*(exponential(64*h,D)[0]-S))
    scale=F(h,2*N*D*D*S)
    return low*scale,high*scale+tail

h0,h1=w['h']
require(integral(h0)[0]>1 and integral(h1)[1]<1)
l=F(S,exponential(h1,D)[1])
u=F(S,exponential(h0,D)[0])
require(F(1,2)<l<u<1)
require(F(w['base'][0],D)**2*l*(1-l)<1)
require(F(w['base'][1],D)**2*u*(1-u)>1)
print("PASS 0.357772 < h_* < 0.357775 and 2.18058 < Conlon constant < 2.18059, dyadic panels")
