"""Bounds for the constant of Conlon, second program (Proposition prop:conlon).

X(h) = integral over [0,1] of du/(e^(h/u) - 1) is enclosed by midpoint and trapezoidal sums with 2048 panels. Exponentials
are enclosed by alternating Taylor sums and thirteen interval squarings, in integers. No code is shared with verify_conlon.py.
"""
from pathlib import Path
import json
from math import factorial

def stop(t):
    raise ValueError(t)

cert=json.loads(Path(__file__).with_name('conlon.json').read_bytes(),parse_float=stop,parse_constant=stop)
if cert['h']!=[357772,357775] or cert['base']!=[2180580,2180590] or cert['denominator']!=10**6:
    stop('unexpected witness')
Q=2**84
N=2048

def reciprocal_exp(p,q):
    # exp(-p/q) by interval squaring from exp(-p/(8192q)).
    q*=8192
    if not 0<p<q:
        stop('alternation fails')
    a=q**20*factorial(20)
    total=sum((-p)**j*q**(20-j)*(factorial(20)//factorial(j)) for j in range(21))
    bottom=(total-p**20)*Q//a
    top=(total*Q+a-1)//a
    for _ in range(13):
        bottom=bottom*bottom//Q
        top=(top*top+Q-1)//Q
    if not 0<=bottom<=top<Q:
        stop('bad interval')
    return bottom,top

def f(h,i):
    if i==0:
        return 0,0
    l,u=reciprocal_exp(h*2*N,10**6*i)
    return l*Q//(Q-l),u*Q//(Q-u)+1

a,b=cert['h']
midpoint=sum(f(a,i)[0] for i in range(1,2*N,2))
trapezoid=2*sum(f(b,i)[1] for i in range(2,2*N,2))+f(b,2*N)[1]
if midpoint<=N*Q or trapezoid>=2*N*Q:
    stop('integral enclosure')
x=reciprocal_exp(b,10**6)[0]
y=reciprocal_exp(a,10**6)[1]
if not Q//2<x<y<Q:
    stop('wrong branch')
if x*(Q-x)*218058**2>=Q**2*10**10 or y*(Q-y)*218059**2<=Q**2*10**10:
    stop('base comparison')
print("PASS 0.357772 < h_* < 0.357775 and 2.18058 < Conlon constant < 2.18059, unit interval")
