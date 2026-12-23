"""Numbers for the profile in Proposition prop:obstruction:numbers, and one local price, second program.

The same statements as in verify_obstruction.py, with other enclosures and no common code. The profile is integrated backwards
from x=1, g(x) >= gamma x is tested by Bernstein coefficients, and 1-s is bounded from the other end with 512 panels.
The example for Theorem thm:product: the right sides are below 1.902581, hence below the price 39/20.
"""
import json

from pathlib import Path
from fractions import Fraction as Q
from bisect import bisect_right

def reject(x):
    raise ValueError(x)

def load(s):
    return json.loads(s,parse_float=reject,parse_constant=reject)

def test(x):
    if not x:
        raise ArithmeticError("obstruction numbers")

base=Path(__file__).parent
j=load((base/'witness.json').read_text(encoding="utf-8"))
price=Q(*j.pop('price'))
bound=Q(*j.pop('surplus'))
test(price<=Q(39,20) and bound>=Q(1,25))
test(j==dict(threshold=[49,100],tilt=[1,2],panels=256,chord=[764,1000]))
def expbounds(t):
    v=total=Q(1)
    for i in range(1,21):
        v*=t/i
        total+=v
    return total,total+v

def logtest(x,y):
    test(expbounds(x)[0]>y)

# log 2, log(100/49), log(149/98), and the root penalty
logtest(Q(694,1000),2)
logtest(Q(714,1000),Q(100,49))
logtest(Q(420,1000),Q(149,98))
test(expbounds(Q(693,1000))[1]<2)
test(8*49*365**2>51*1000**2)
test(200*(694+714+365)+149*420-51*693<200000*price)
# The same four numbers in units of 10^-9, for the bound 1.902581 printed in the paper
logtest(Q(693147181,10**9),2)
logtest(Q(713349888,10**9),Q(100,49))
logtest(Q(418978828,10**9),Q(149,98))
test(expbounds(Q(693147180,10**9))[1]<2)
test(392*360696605**2>51*10**18)
test(200*(693147181+713349888+360696605)+149*418978828-51*693147180<200*1902581000)
raw=load((base.parent/'asymptotic'/'witness.json').read_bytes())
D=10**12
knots,slopes=zip(*raw['knots'])
end=Q(763770671970521854168069,10**24)
test(all(type(v)==int for v in knots+slopes+(raw['g0'],)) and raw['g0']>0)
test(knots[0]==0 and knots[-1]==D and list(knots)==sorted(set(knots)) and all(v>0 for v in slopes))
test(end<Q(191,250))
# 0.693 < log 2 < 0.6937
logtest(Q(6937,10**4),2)
test(end-Q(693,1000)<Q(71,1000) and end-Q(6937,10**4)>Q(7,100))
v=end
table=[end]
for i in range(len(knots)-1,0,-1):
    step=Q(knots[i]-knots[i-1],D)
    u=v-step*Q(slopes[i]+slopes[i-1],2*D)
    # Bernstein coefficients of g(x)-gamma*x
    test(u>=end*Q(knots[i-1],D))
    test(v>=end*Q(knots[i],D))
    test(u+step*Q(slopes[i-1],2*D)>=end*Q(knots[i]+knots[i-1],2*D))
    table.append(u)
    v=u
test(v==Q(raw['g0'],D))
table.reverse()
def lower(x):
    return table[bisect_right(knots,x*D)-1]

def flow(i,high):
    if i==0:
        return Q(0)
    u=Q(357772 if high else 357775,10**6)*512/i
    a,b=expbounds(u/128)
    z=1/((a if high else b)**128-1)
    return Q(-(-z*10**8//1) if high else (z*10**8//1),10**8)

def kernel(v,high):
    # Bound for 1/(v^2 (exp(v)-1)) in units of 10**-18, 0<v<32.
    a,b=expbounds(v/32)
    a,b=a*10**24//1,-(-b*10**24//1)
    p=a if high else b
    z=10**18/(v*v*(Q(p**32,10**768)-1))
    return -(-z//1) if high else z//1

# X(h)=h*integral of 1/(v^2 (exp(v)-1)) over v>h, convex integrand, six dyadic intervals with 512 panels each.
# Beyond 64h the integral times h is at most 1/(64 (exp(64h)-1)).
below=above=Q(0)
for k in range(6):
    left,right=Q(357772*2**k,10**6),Q(357775*2**k,10**6)
    below+=Q(357772,10**6)*left/512*sum(kernel(left*Q(1024+2*i+1,1024),False) for i in range(512))
    ends=[kernel(right*Q(512+i,512),True) for i in range(513)]
    above+=Q(357775,10**6)*right/512*(sum(ends)-Q(ends[0]+ends[-1],2))
far=64*Q(357775,10**6)
above+=Q(357775,10**6)*far*kernel(far,True)
test(below>10**18>above)
test(flow(512,True)<Q(117,50))
s=r=low=high=Q(0)
for i in range(1,513):
    high=min(Q(1),high+flow(i,True)/512)
    s+=lower(low)+(1-high)*Q(693,1000)-end
    r+=lower(Q(i-1,512))+(1-Q(i,512))*Q(693,1000)-end
    low+=flow(i-1,False)/512
test(min(r,s)>512*bound)
test(lower(Q(1,2))-end+Q(693,2000)>Q(12,100))
print('PASS local price 39/20, bracket for h_*, g(x)>=gamma x, beta(1/2)>3/25, I_R>1/25, I_B>1/25, by complementary time')
