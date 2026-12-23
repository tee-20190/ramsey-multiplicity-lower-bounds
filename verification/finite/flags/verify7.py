"""Four inequalities on seven vertices, first program. The data are in flags7.json.

The sums of all blocks are tabulated on the 2^21 labelled graphs and added over all 7! orders of each listed graph.
Matrices are checked with a rounded integer Cholesky factor whose remainder is diagonally dominant.
The minimum of each row is compared with the last column of the table in the paper.
"""
from itertools import combinations, permutations
from math import isqrt, comb, factorial
from pathlib import Path
import json

def fail(value):
    raise ValueError(value)

def need(test,text="invalid data"):
    if not test:
        fail(text)

def fields(pairs):
    need(len(dict(pairs))==len(pairs))
    return dict(pairs)

def psd(A,n):
    need(len(A)==n and all(len(row)==n for row in A))
    need(all(type(z) is int for row in A for z in row))
    need(A==list(map(list,zip(*A))),"matrix not symmetric")
    # Equal rows and columns amount to repeated coordinates.
    idx=list({tuple(r):i for i,r in enumerate(A)}.values())
    # Subtract I before integer Cholesky. The residual is checked from scratch.
    L=[]
    for h,i in enumerate(idx):
        v=[]
        for j,row in zip(idx,L):
            t=(A[i][j]<<160)-sum(x*y for x,y in zip(v,row))
            v.append(t//row[-1])
        u=((A[i][i]-1)<<160)-sum(x*x for x in v)
        need(u>0,"matrix not positive semidefinite")
        L.append(v+[isqrt(u)])
    for i,v in zip(idx,L):
        d=(A[i][i]<<160)-sum(x*x for x in v)
        error=sum(abs((A[i][j]<<160)-sum(x*y for x,y in zip(v,row)))
                  for j,row in zip(idx,L) if j!=i)
        need(d>=error,"matrix not positive semidefinite")

V=tuple(range(7))
E=list(combinations(V,2))
def bit(i,j):
    return 1<<E.index((min(i,j),max(i,j)))

def masks(bits):
    vals=[0]
    for b in bits:
        vals += [x+b for x in vals]
    return vals

def table(claim):
    C=[0]*(1<<21)
    for k,s,Q in claim['squares']:
        need(type(k) is int and k in (1,3,5))
        need(type(s) is int and 0<=s<1<<comb(k,2))
        roots=V[:k]
        start=masks(bit(*e) for e in combinations(roots,2))[s]
        h=(7+k)//2
        L,R=V[k:h],V[h:]
        def flags(side):
            return masks(bit(i,j) for n,j in enumerate(side) for i in roots+side[:n])
        X,Y=flags(L),flags(R)
        psd(Q,len(X))
        free=masks(bit(i,j) for i in L for j in R)
        for x,row in zip(X,Q):
            for y,q in zip(Y,row):
                a=start+x+y
                for z in free:
                    C[a+z]+=q
    return C

data=json.loads(Path(__file__).with_name("flags7.json").read_bytes(),
                parse_constant=fail,parse_float=fail,object_pairs_hook=fields)
graphs,claims=data["graphs"],data["claims"]
need(set(claims)=={'57','572','47','37'} and len(graphs)==1044)
need(all(type(x) is int and 0<=x<2**21 for x in graphs))
stated={'57':5141091336644,'572':51527660613864,'47':2175796615742920,'37':1475743767538320}
lines=[]
seen=bytearray(2**21)
def sets(n):
    return [sum(bit(i,j) for i,j in combinations(c,2)) for c in combinations(V,n)]
M,N,O=sets(5),sets(4),sets(3)
for name,t in [('57',1456000),('572',2620000),('47',22400000),('37',586800000)]:
    d=claims[name]
    den=d['den']
    need(type(den) is int and den>0 and len(d['target'])==len(graphs))
    C=table(d)
    sums=[0]*len(graphs)
    for p in permutations(V):
        B=[bit(p[i],p[j]) for i,j in E]
        x,y,z=masks(B[:7]),masks(B[7:14]),masks(B[14:])
        for i,g in enumerate(graphs):
            seen[x[g&127]+y[(g>>7)&127]+z[g>>14]]=1
            sums[i]+=C[x[g&127]+y[(g>>7)&127]+z[g>>14]]
    gaps=[]
    for g,tar,total in zip(graphs,d['target'],sums):
        value=sum(g&m==m for m in M)+(21 if name=='57' else 42)*(g==0)
        if name=='47': value=sum(g&m==m for m in N)+35*(g==0)
        if name=='37': value=sum(g&m==m for m in O)+35*(g==0)
        b=35 if name in ('47','37') else 21
        need(type(tar) is int and tar*b*10**11==den*(value*10**11-b*t),"wrong target")
        gaps.append(tar*factorial(7)-total)
    need(min(gaps)>=0,"pointwise inequality fails")
    need(min(gaps)==stated[name],"minimum differs from the stated value")
    lines.append(f'row {name}: minimum gap numerator over 7! times den {min(gaps)}')
    del C
need(all(seen),"the list of graphs is not complete")
print(*lines,sep="\n")
print("PASS seven-vertex inequalities 57, 572, 47, 37 on all 1044 classes, full table")
