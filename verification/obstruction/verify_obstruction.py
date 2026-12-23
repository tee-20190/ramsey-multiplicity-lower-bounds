"""Numbers for the profile in Proposition prop:obstruction:numbers, and one local price, first program.

Tested: the order of the knots, h > 0, 0.07 < gamma - log 2 < 0.071, g(x) >= gamma x, the bracket 0.357772 < h_* < 0.357775,
s'(0) < 2.34, beta(1/2) > 3/25, I_R > 1/25, I_B > 1/25 (256 panels, forward in t). Separately: with both exponents 1, both
thresholds 49/100 and tilt 1/2, the price 39/20 for both colours satisfies the condition of Theorem thm:product,
whose right sides are below 1.902581.
The profile is read from ../asymptotic/witness.json. No other result of the certificate is used.
"""
from fractions import Fraction as F
from pathlib import Path
from bisect import bisect_right
import json

def reject(x):
    raise ValueError(x)

def load(s):
    return json.loads(s,parse_float=reject,parse_constant=reject)

def check(x):
    if not x:
        raise ValueError('diagonal check')

def logbox(z):
    v=(z-1)/(z+1)
    check(0<=v<1)
    a=2*sum(v**i/i for i in range(1,33,2))
    return a,a+2*v**33/(33*(1-v*v))

here=Path(__file__).resolve().parent
obj=load((here/'witness.json').read_bytes())
p,t,a,b,c=[F(*obj[key]) for key in ('threshold','tilt','price','surplus','chord')]
check((p,t,c)==(F(49,100),F(1,2),F(764,1000)))
check(0<a<=F(39,20) and b>=F(1,25))
n=obj['panels']
check(type(n)==int and n==256)
q=p+t*(1-p)
l,h=logbox(F(2))
space=a-h-logbox(1/p)[1]-q*logbox(q/p)[1]+(1-q)*l
check(space>0 and 2*space**2>(1-p)/p*(1-t)**2)
# The same with 1.902581, the bound printed in the paper, in place of the price
tight=space-a+F(1902581,10**6)
check(tight>0 and 2*tight**2>(1-p)/p*(1-t)**2)
check(l>F(693,1000))
data=load((here.parent/'asymptotic'/'witness.json').read_bytes())
X,H=zip(*[(F(i,10**12),F(j,10**12)) for i,j in data['knots']])
check(all(type(v)==int for row in data['knots'] for v in row) and type(data['g0'])==int and data['g0']>0)
check(X[0]==0 and X[-1]==1 and all(u<v for u,v in zip(X,X[1:])) and min(H)>0)
G=[F(data['g0'],10**12)]
for i in range(1,len(X)):
    G.append(G[-1]+(X[i]-X[i-1])*(H[i]+H[i-1])/2)
gamma=G[-1]
check(gamma<c)
check(F(7,100)<gamma-h and gamma-l<F(71,1000))
for i in range(1,len(X)):
    d=X[i]-X[i-1]
    f=G[i-1]-gamma*X[i-1]
    y,z=H[i-1]-gamma,H[i]-gamma
    check(f>=0)
    if y<0<z:
        check(2*f*(z-y)>=d*y*y)

def g(x):
    i=min(bisect_right(X,x)-1,len(X)-2)
    v=x-X[i]
    return G[i]+v*(H[i]+v*(H[i+1]-H[i])/(2*(X[i+1]-X[i])))

def rate(i,up):
    if i==n:
        return 0
    r=F(357772 if up else 357775,10**6)*n/(n-i)
    e=F(1)
    for k in range(20,0,-1):
        e=1+e*r/k
    if not up:
        if r>=10:
            return 0
        e+=2*r**21/51090942171709440000
    s=1/(e-1)
    return F(-(-s*10**9//1) if up else s*10**9//1,10**9)

def value(r,up):
    # Bound for 1/(exp(r)-1) in units of 10**-15, from the Taylor sum of degree 40.
    if r>=20 and not up:
        return 0
    e=term=F(1)
    for k in range(1,41):
        term*=r/k
        e+=term
    if not up:
        e+=2*term*r/41
    s=10**15/(e-1)
    return -(-s//1) if up else s//1

# The integrand 1/(exp(h/u)-1) is convex in u. The midpoint sum is below the integral, the trapezoidal sum above.
N=1024
low=sum(value(F(357772,10**6)*2*N/(2*i+1),False) for i in range(N))
high=sum(value(F(357775,10**6)*N/i,True) for i in range(1,N))+F(value(F(357775,10**6),True),2)
check(low>N*10**15>high)
check(l/2-gamma+g(F(1,2))>F(3,25))
check(rate(0,True)<F(234,100))
lo=hi=A=B=F(0)
for i in range(n):
    hi=min(1,hi+rate(i,True)/n)
    A+=F(i,n)*l-gamma+g(1-F(i+1,n))
    B+=lo*l-gamma+g(1-hi)
    lo+=F(rate(i+1,False),n)
check(min(A,B)>n*b)
print('PASS local price 39/20, bracket for h_*, g(x)>=gamma x, beta(1/2)>3/25, I_R>1/25, I_B>1/25')
