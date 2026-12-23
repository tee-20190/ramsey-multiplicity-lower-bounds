"""Eleven inequalities on eight vertices, first program. The data are in flags8.json.

The listed graphs are checked to represent all classes, by canonical forms and orbit sizes. Each graph has 518 splits into
a root set and an unordered pair of extension sets. The scores of the eleven rows are added in parallel as digits of one integer.
The surplus of each row is compared with the last column of the table in the paper.
"""
from pathlib import Path
from math import factorial,isqrt
from itertools import permutations,combinations,groupby,product
import json
def bad(x):
    raise ValueError(x)
def check(v,text='invalid data'):
    if not v: bad(text)
def psd(A):
    # Each step subtracts a rank-one matrix and a diagonally dominant remainder.
    R=[[x<<80 for x in row[:i+1]] for i,row in enumerate(A)]
    while R:
        w=R.pop()
        t=w.pop()
        check(t>0,"matrix not shown to be positive semidefinite")
        b=isqrt(t)-len(w)
        check(b>0,"matrix not shown to be positive semidefinite")
        v=[(x+b//2)//b for x in w]
        debt=[abs(x-b*y) for x,y in zip(w,v)]
        check(t-b*b>=sum(debt),"matrix not shown to be positive semidefinite")
        for i,(u,r,e) in enumerate(zip(v,R,debt)):
            r[:]=[a-u*z for a,z in zip(r,v)]
            r[-1]-=e
def edges(V):
    return [(i,j) for h,j in enumerate(V) for i in V[:h]]
def bit(i,j):
    i,j=sorted((i,j))
    return 1<<(j*(j-1)//2+i)
def perm(x,p):
    return sum(1<<h for h,(i,j) in enumerate(edges(p)) if x&bit(i,j))
def cover(gs):
    seen=set()
    for g in gs:
        check(type(g) is int and 0<=g<1<<28)
        nb=[[v for v in V if v!=i and g&bit(i,v)] for i in V]
        f=lambda i:sorted(len(nb[v]) for v in nb[i])
        orders=[list(permutations(z)) for _,z in groupby(sorted(V,key=f),f)]
        w=[perm(g,sum(t,())) for t in product(*orders)]
        b=min(w)
        check(b not in seen,"a class is listed twice")
        seen.add(b)
        yield factorial(8)//w.count(b)
def extend(k,p):
    return [sum((x>>j&1)<<i for i,j in enumerate(p)) for x in range(1<<k)]

def prepare(k,j,data):
    m=(8-k)//2
    R=range(k)
    a=len(edges(R))
    U=range(1<<(k*m+m*(m-1)//2))
    def lift(p):
        return [min(perm((e<<a)+j,p+s)>>a for s in permutations(range(k,k+m))) for e in U]
    first=lift(tuple(R))
    F=sorted(set(first))
    n=len(F)
    codes=[]
    group={}
    for p in permutations(R):
        y=perm(j,p)
        if y==j:
            idx=lift(p)
            codes.append([F.index(idx[i]) for i in F])
        group[y]=tuple(p.index(z) for z in R)
    K=[[min(min(t[u],t[v])*n+max(t[u],t[v]) for t in codes) for v in range(n)] for u in range(n)]
    labels=sorted(set(sum(K,[])))
    def make(vals):
        check(len(labels)==len(vals) and all(type(t) is int for t in vals))
        D=dict(zip(labels,vals))
        A=[[D[x] for x in row] for row in K]
        psd(A)
    check(len(data)==len(targets))
    for vals in data: make(vals)
    check(all(abs(v)<2**70 for vals in data for v in vals))
    packed={key:sum((v+2**70)<<(82*i) for i,v in enumerate(t)) for key,t in zip(labels,zip(*data))}
    A=[[packed[t] for t in row] for row in K]
    def lookup(p):
        if k==6: return extend(k,p)
        return [F.index(i) for i in lift(p)]
    for y,p in group.items(): yield y,(A,lookup(p))

def allscores(k):
    m=(8-k)//2
    roots={y:v for h,j,data in blocks if h==k for y,v in prepare(k,j,data)}
    a=len(edges(range(k)))
    b=k*m+m*(m-1)//2
    for R in combinations(V,k):
        z=tuple(v for v in V if v not in R)
        for t in combinations(z[1:],m-1):
            L=(z[0],)+t
            T=tuple(v for v in z if v not in L)
            E=edges(R)+edges(R+L)[a:]+edges(R+T)[a:]
            C=[0]*28
            for i,e in enumerate(E):C[bit(*e).bit_length()-1]=1<<i
            def chunk(t):
                u=[0]
                for q in t:u+=[v+q for v in u]
                return u
            U,W,H=[chunk(C[i:i+10]) for i in (0,10,20)]
            for i,g in enumerate(gs):
                d=U[g&1023]+W[(g>>10)&1023]+H[g>>20]
                A,idx=roots[d&((1<<a)-1)]
                u,v=idx[(d>>a)&((1<<b)-1)],idx[d>>(a+b)]
                score[i]+=A[u][v]

doc=json.loads(Path(__file__).with_name("flags8.json").read_bytes(),parse_float=bad,parse_constant=bad)
V=tuple(range(8))
gs,blocks=doc["graphs"],doc["blocks"]
targets=[[6, 6, 1, 1, 33123925], [6, 6, 3, 2, 69860000], [6, 6, 2, 1, 36140000], [6, 6, 9, 4, 146640000], [6, 6, 5, 2, 74300000], [6, 6, 3, 1, 37940000], [6, 6, 7, 2, 77260000], [6, 6, 4, 1, 39200000], [6, 6, 5, 1, 39510000], [5, 7, 1, 1, 16235000], [4, 7, 1, 1, 229000000]]
check(doc["den"]==10**19 and doc["target"]==33123925 and doc["rows"]==targets and len(gs)==12346 and len(blocks)==169)
check(sum(cover(gs))==2**28,"the list of graphs is not complete")
score=[0]*len(gs)
for k in [6,4,2]: allscores(k)
def obj(k,red):
    sets=[sum(bit(u,v) for u,v in edges(w)) for w in combinations(V,k)]
    return [sum(g&z==(z if red else 0) for z in sets)*(280//len(sets)) for g in gs]
stated=[3049193280, 12350480894080, 8371766544400, 67630012955120, 49285148518480, 17623275308800,
        22248270996000, 14515569667760, 10590867493400, 322382036760, 432174386150080]
for i,(p,q,a,b,t) in enumerate(targets):
    sums=[((x>>(82*i))%(1<<82))-518*2**70 for x in score]
    lo=min((a*r+b*h)*10**19-280*z for r,h,z in zip(obj(p,1),obj(q,0),sums))
    check(lo>=280*t*10**7,"pointwise inequality fails")
    check(lo-280*t*10**7==stated[i],"minimum differs from the stated value")
    print("row",p,q,a,b,t,"minimum numerator",lo,"surplus",lo-280*t*10**7)
print("PASS eight-vertex inequalities, 11 rows on all 12346 classes, packed scores")
