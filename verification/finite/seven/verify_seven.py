"""The scalar inequality for seven-cliques on 150 panels, first program. The data are in seven.json.

Bernstein coefficients of degree seven in the majority density and in the codegree variable, with chords for the
concave codegree correction. All numbers are integers.
"""
import json
from math import comb
from pathlib import Path

def fail(text):
    raise ValueError(text)

def check(x,text="invalid data"):
    if not x:
        fail(text)

data=json.loads(Path(__file__).with_name("seven.json").read_bytes(),parse_float=fail,parse_constant=fail)
T,H,A,C,E,F3,B=[data[k] for k in ("target","eta","A","C","E","F","b")]
check(all(type(x)==int for x in [T,H,A,C,E,F3,*B]) and all(0<=x<=100 for x in B))
check((A,C,E,F3)==(1610000,3614000,3493000,3794000) and T>=2250)
check(T*200**6<=11**6*10**11 and 49*(600+11)<=50*600)
N=2*len(B)
check(N and N%60==0)
D=1000*N
S=60
R=10**10
W=7*R
K=E*44//25
def factors(*terms,unit=D):
    out=[1]
    for a,b in [*terms,*[(unit,unit)]*(7-len(terms))]:
        out=[a*x+b*y for x,y in zip(out+[0],[0]+out)]
    return out

def phi(z,l):
    # z and l are scaled by D*S
    v=R*z//(D*S)
    if z<=0 or 44*z<=25*l:
        return v
    u=25*l*z**5*R**6//(44*(D*S)**6)
    a=1<<((u.bit_length()+5)//6)
    while True:
        b=(5*a+u//a**5)//6
        if b>=a:
            return a
        a=b

def inner(j):
    x=(j,j+1)
    y=(S-j,S-j-1)
    def power(t,k):
        return factors(*[t]*k,unit=S)
    return list(zip(power(x,5),power(x,6),power(x,7),power(y,6),power(y,7),power(x,1)))
table=[inner(j) for j in range(S)]
def outer(i,main,b):
    pair=(1000*i,1000*(i+1))
    d=pair if main else tuple(D-x for x in pair)
    e=tuple(D-x for x in d)
    k=tuple(206*N-12*max(0,x-D//2)//100 for x in e)
    q=tuple(30*max(0,2*x-D)//100 for x in d)
    a=tuple(min(28*max(0,2*x-D),8*x)//100 for x in d)
    u=tuple(y+5*z for y,z in zip(q,a))
    p=factors(*[d]*6,u)
    r=factors(*[d]*6,a)
    o=factors(*[d]*7)
    t=factors(d,d)
    g=factors(e,*[k]*6)
    f=factors(d,*[k]*5,(1,0))
    l=[max(30*N,240*N-140*abs(x-D//2)//100)+140*max(0,D//2-x)//100 for x in e]
    z=[[phi(S*y-(S-j)*x,L*S) for j in range(S+1)] for x,y,L in zip(d,e,l)]
    def bound(h):
        M=A*W*p[h]
        J=6*A*W*r[h]
        U=A*o[h]*b*21*(W//2500)
        V=o[h]*6*(100-b)*(W//700)
        Y=o[h]*49*b*(W//5000)
        add0=(F3-C)*(49 if main else 59)*o[h]*(W//25)
        Q=H*W*t[h]
        F=6*D*K*S**7
        G=-5*K*g[h]*W*S**7
        P=[f[h]*x+(f[h-1] if h else 0)*y for x,y in zip(*z)]
        val=None
        for j,rows in enumerate(table):
            for a,(l,r6,r7,w,w7,x) in enumerate(rows):
                y=V*w+Y*w7
                val2=min(F3*y,(3*C-2*F3)*y+add0*w)
                raw=min(M*l-J*r6,U*r7)+val2+Q*x
                add=F*((7-a)*P[j]+a*P[j+1])
                score=raw//comb(7,a)+add+G
                if val is None or score<val:
                    val=score
        return val
    return list(map(bound,range(8)))

for i,b in enumerate(B,N//2):
    m=(1000*i,1000*(i+1))
    h=tuple(x+max(30*N,240*N-140*(x-D//2)//100)-135*N for x in m)
    rhs=zip(factors(h),factors(),factors(m),factors(m,m))
    for a,c,(y,o,r,z) in zip(outer(i,True,b),outer(i,False,0),rhs):
        check(a+c>=W*S**7*(T*y+H*(o-3*r+3*z)),"scalar inequality not proved")
print(f"PASS seven-clique bound {T}/10^11, Bernstein form on {len(B)} panels")
