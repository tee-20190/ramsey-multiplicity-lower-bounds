"""Bounds for the constant of Conlon, third program (Proposition prop:conlon).

Expanding 1/(e^z-1) in powers of e^(-z) gives X(h) = sum over n>=1 of E_2(n h), where E_2 is the exponential integral. Two
consecutive convergents of the Stieltjes continued fraction, all of whose coefficients are positive, bracket e^z E_2(z). The
tail of the sum is at most a geometric series, since E_2(z) <= e^(-z). Integer interval arithmetic with scale 10^40. Bisection
locates the root h_* between adjacent multiples of 10^-15. Floats are used for display, and to choose the numbers of
terms, for which every value gives valid bounds.
"""
from fractions import Fraction as F
S=10**40
def dn(a,b): return a*S//b
def up(a,b): return -((-a*S)//b)
def expneg(p,q):            # enclosure of exp(-p/q), scale S, via 1/exp(p/q) Taylor
    lo=hi=a=b=S; i=0
    while True:
        i+=1; a=a*p//(i*q); b=-((-b*p)//(i*q)); lo+=a; hi+=b
        if i*q>4*p and b<=1: break
    hi+=b                    # later ratios <1/4
    return dn(S,hi),up(S,lo)
def cf(p,q,K):               # K partial quotients of e^z E_2(z)=1/(z+2/(1+1/(z+3/(1+2/(z+...
    z=p*S//q; zl,zu=z,z+1
    # innermost tail truncated: denominators 1 or z alternately; interval arithmetic
    # denominators: d1=z, d2=1, d3=z,...; numerators a2=2,a3=1,a4=3,a5=2,...
    def d(j): return (zl,zu) if j%2 else (S,S)
    l,u=d(K)
    for j in range(K,1,-1):
        a=(j//2+1) if j%2==0 else (j//2)
        dl,du=d(j-1)
        l,u=dl+a*S*S//u, du-((-a*S*S)//l)
    return S*S//u, -((-S*S)//l)
def E2(p,q):
    K=max(60,int(900*q/p)+60); K+=K%2
    a=cf(p,q,K); b=cf(p,q,K+1)          # truth lies between consecutive convergents
    l=min(a[0],b[0]); u=max(a[1],b[1])
    e=expneg(p,q); return l*e[0]//S, -((-u*e[1])//S)
def X(p,q):
    lo=hi=0; M=int(60*q/p)+1
    for n in range(1,M+1):
        a,b=E2(n*p,q); lo+=a; hi+=b
    t=expneg((M+1)*p,q)[1]; r=expneg(p,q)[1]
    return lo,hi+up(t,S-r)
q=10**15; lo,hi=357772*10**9,357775*10**9
for p in(lo,hi):
    a,b=X(p,q); print('X',p/q,a/S,b/S,'width',(b-a)/S)
    assert (a>S) if p==lo else (b<S)
while hi-lo>1:
    m=(lo+hi)//2; a,b=X(m,q)
    if a>S: lo=m
    elif b<S: hi=m
    else: raise ArithmeticError('undecided')
print('h*',lo,hi,'/1e15')
x=F(expneg(hi,q)[0],S); y=F(expneg(lo,q)[1],S)
assert F(1,2)<x<y<1
def C2(z): return 1/(z*(1-z))
def bounds(v,D=10**13):
    from math import isqrt
    n=isqrt(v.numerator*D*D//v.denominator); return n
print('L in',float(x),float(y)); print('C floor*1e13',bounds(C2(x)),'ceil',bounds(C2(y))+1)
assert F(218058,10**5)**2<C2(x) and C2(y)<F(218059,10**5)**2
print("PASS 0.357772 < h_* < 0.357775 and 2.18058 < Conlon constant < 2.18059, sum of exponential integrals")
