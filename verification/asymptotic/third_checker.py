"""Third program for the certificate (Proposition prop:certificate (i)-(vi) and the margins printed in Table tab:cert).

Written separately from the other programs. All decisions are made with integers and fractions, exponentials and logarithms
being enclosed with outward rounding to multiples of 2^-96. Floats are used only to print margins, and to choose which corner
is printed. The margins of the table are tested exactly at the end, and for the red condition at every corner.
"""
import json
from pathlib import Path
from fractions import Fraction as F
from bisect import bisect_right
from math import lcm

class Reject(Exception): pass
def need(c, msg):
    if not c: raise Reject(msg)
E10, E12 = 10**10, 10**12
S = 1 << 96                                   # fixed point scale, outward rounding
def cd(a, b): return -((-a)//b)

def atanh2(n, d):
    """lo,hi integers with lo/S <= 2 atanh(n/d) <= hi/S, for 0<=n/d<=1/5"""
    assert 0 <= 5*n <= d
    vl, vh = n*S//d, cd(n*S, d)
    ql, qh = vl*vl//S, cd(vh*vh, S)
    lo = hi = 0; pl, ph = vl, vh; k = 1
    while k < 45:
        lo += pl//k; hi += cd(ph, k)
        pl = pl*ql//S; ph = cd(ph*qh, S); k += 2
    # tail <= v^k/(k(1-v^2)) <= 2 v^k/k
    return 2*lo, 2*(hi + cd(2*ph, k))
# 9 log(27/25) - log(4802/4800) + 4 log(8750/8748) = log 2, exactly:
assert F(27,25)**9*F(4800,4802)*F(8750,8748)**4 == 2
_a, _b, _c = atanh2(1,26), atanh2(1,4801), atanh2(1,8749)
LN2 = (9*_a[0]-_b[1]+4*_c[0], 9*_a[1]-_b[0]+4*_c[1])

def log2s(n, d):
    """enclosure (units 1/S) of log(n/d), n,d positive integers"""
    assert n > 0 and d > 0
    k = n.bit_length()-d.bit_length()
    if k >= 0: d <<= k
    else: n <<= -k
    # n/d in (1/2,2); move to [2/3,4/3]
    if 3*n > 4*d: d *= 2; k += 1
    elif 3*n < 2*d: n *= 2; k -= 1
    if n >= d: lo, hi = atanh2(n-d, n+d)
    else:
        lo, hi = atanh2(d-n, n+d); lo, hi = -hi, -lo
    if k >= 0: return lo+k*LN2[0], hi+k*LN2[1]
    return lo+k*LN2[1], hi+k*LN2[0]
def logF(x): return log2s(x.numerator, x.denominator)

def expneg(z):
    """enclosure (units 1/S) of exp(-z), z>=0 rational; Taylor at z/2^j<=1/4 then squaring"""
    assert z >= 0
    j = 0
    while z > F(2**j, 4): j += 1
    y = z/2**j; n, d = y.numerator, y.denominator
    tl = th = S; lo = hi = S
    for i in range(1, 26):
        tl = tl*n//(d*i); th = cd(th*n, d*i)
        if i % 2: lo, hi = lo-th, hi-tl
        else: lo, hi = lo+tl, hi+th
    lo -= th; hi += th                        # |remainder| <= last term size (y<1)
    lo = max(lo, 0)
    for _ in range(j): lo, hi = lo*lo//S, cd(hi*hi, S)
    return lo, hi

def isint(x): return type(x) is int

class W:
    def __init__(s, d):
        need(type(d) is dict and set(d) == {'g0','knots','q','cells'}, 'keys')
        kn, q, c = d['knots'], d['q'], d['cells']
        need(isint(d['g0']) and d['g0'] > 0, 'g0')
        need(len(kn) == 1267 and len(q) == 1266 and len(c) == 475, 'dimensions')
        need(all(len(a) == 2 and isint(a[0]) and isint(a[1]) for a in kn), 'knot types')
        need(all(isint(a) for a in q), 'q types')
        s.X = [a[0] for a in kn]; s.H = [a[1] for a in kn]; s.Q = q; s.cells = c; s.g0 = d['g0']
        X = s.X
        need(X[0] == 0 and X[-1] == E12 and all(a < b for a, b in zip(X, X[1:])), 'knot order')
        need(300*10**9 in X and 845*10**9 in X, 'interval ends')
        s.i0, s.i1 = X.index(300*10**9), X.index(845*10**9)
        need(s.i1-s.i0 == 475, 'cells versus knots')
        # G in units 1/(2e24)
        G = [2*E12*s.g0]
        for i in range(1266): G.append(G[-1]+(s.H[i]+s.H[i+1])*(X[i+1]-X[i]))
        s.G = G
        s.Xf = [F(a, E12) for a in X]; s.Hf = [F(a, E12) for a in s.H]; s.Gf = [F(a, 2*E12**2) for a in G]
    def gh(s, y):
        i = min(bisect_right(s.Xf, y)-1, 1265); t = y-s.Xf[i]
        sl = (s.Hf[i+1]-s.Hf[i])/(s.Xf[i+1]-s.Xf[i])
        return s.Gf[i]+s.Hf[i]*t+sl*t*t/2, s.Hf[i]+sl*t

def general(w):
    X, H, G, Q = w.Xf, w.Hf, w.Gf, [F(a, E12) for a in w.Q]
    m = {}
    def mn(k, v, tag=None):
        if k not in m or v < m[k][0]: m[k] = (v, tag)
    gam = F(763770671970521854168069, 10**24)
    need(G[-1] == gam, 'g(1)')
    p = F(2146355, 10**6)
    mn('log p - gamma', F(logF(p)[0], S)-gam); need(gam*S < logF(p)[0], 'gamma<log p')
    mn('h(1)-log2', H[-1]-F(LN2[1], S)); need(H[-1]*S > LN2[1], 'h(1)>log2')
    for i, h in enumerate(H): mn('h', h, i); need(h > 0, 'h>0')
    for i, q in enumerate(Q): mn('q', q, i); need(q >= 0, 'q>=0')
    # r backward from r(1)=g(1), Simpson exact for x*h
    r = [None]*1267; r[-1] = G[-1]
    for i in range(1265, -1, -1):
        d = X[i+1]-X[i]
        r[i] = r[i+1]-Q[i]*d-d*(X[i]*H[i]+(X[i]+X[i+1])*(H[i]+H[i+1])+X[i+1]*H[i+1])/6
    mn('r(0)', r[0]); need(r[0] >= 0, 'r(0)>=0')
    w.rf = r
    for i in range(1266):
        for j in (i, i+1):
            v = 2*r[j]-2*X[j]*G[j]-X[j]*Q[i]; mn('2r-2xg-xq', v, (i, j)); need(v >= 0, 'second derivative condition %d' % i)
    a = [2*G[i]-X[i]*H[i] for i in range(1267)]
    for i in range(1267): mn('a', a[i], i); need(a[i] > 0, 'a>0')
    for i in range(w.i1):
        sl = (H[i+1]-H[i])/(X[i+1]-X[i]); mn('1-slope(h)', 1-sl, i); need(sl <= 1, 'slope')
    # condition 2, twice: exponentials; and logs only (untrusted split e)
    for i in list(range(w.i0+1))+list(range(w.i1, 1267)):
        t = S-expneg(a[i])[1]-expneg(H[i])[1]
        mn('1-exp(-a)-exp(-h)', F(t, S), i); need(t >= 0, 'condition 2 at knot %d' % i)
        lo, hi = expneg(H[i]); e = F(hi, S)+F(t, 2*S)
        need(-logF(e)[1] <= H[i]*S*1 and -logF(e)[0] <= H[i]*S and -logF(1-e)[0] <= a[i]*S, 'condition 2 by logs %d' % i)
    for c, cell in enumerate(w.cells):
        need(len(cell) == 5, 'cell fields')
        P = cell[0]; need(isint(P) and 0 < P < E10 and isint(cell[1]) and cell[1] > 0, 'P,w domain')
        for i in (w.i0+c, w.i0+c+1):
            t = S-expneg(a[i])[1]; mn('1-exp(-a)-P', F(t, S)-F(P, E10), c)
            need(P*S <= E10*t, 'P bound, cell %d' % c)
            need(-log2s(E10-P, E10)[0] <= a[i]*S, 'P bound by logs, cell %d' % c)
    return m

def rows(cell):
    need(len(cell) == 5, 'cell fields')
    need(isint(cell[0]) and 0 < cell[0] < E10 and isint(cell[1]) and cell[1] > 0, 'P,w')
    for name in (2, 3):
        need(len(cell[name]) > 0, 'empty menu')
        for r in cell[name]:
            need(len(r) == 4 and all(isint(t) for t in r), 'row type')
            b, L, v, U = r
            need(b > 0 and L > 0 and 0 < v < E10 and 0 < U < E10, 'row domain')
            yield name, r

def partA(w, lo, hi):
    m = {}; n = 0
    for c in range(lo, hi):
        P, ww = w.cells[c][:2]
        lP = log2s(P, E10)[0]
        for name, (b, L, v, U) in rows(w.cells[c]):
            n += 1
            qn = P*E10+v*(E10-P); T = E10*E10
            D = cd(qn*log2s(qn, P*E10)[1]+(T-qn)*log2s(E10-v, E10)[1], T)    # upper, /S
            # t1 = b - D/w + log U + (1-v)(1-U), lower bound, units S*1e20*ww
            t1 = b*E10*S*ww - D*E10*T + log2s(U, E10)[0]*T*ww + (E10-v)*(E10-U)*S*ww
            # t2 = L + log P + w log(1-U) - w(1-v)U/v, units S*1e20*v
            t2 = L*E10*S*v + lP*T*v + ww*log2s(E10-U, E10)[0]*E10*v - ww*(E10-v)*U*S
            need(t1 > 0, 'A1 cell %d' % c); need(t2 > 0, 'A2 cell %d' % c)
            for k, z in (('A1', F(t1, S*T*ww)), ('A2', F(t2, S*T*v))):
                k += ' blue' if name == 2 else ' red'
                if k not in m or z < m[k][0]: m[k] = (z, c)
    m['rows'] = (n, None); return m

N30 = 10**30
def envelope(lines):
    """integral over [0,1] of max(A+s*B), integer pairs in units 1e-30; recursion on the
    sup oracle, no sorting. Returns exact Fraction in the same units."""
    ls = list(set(lines))
    def best(p, q, sg):   # maximum at s=p/q, ties by slope
        return max(ls, key=lambda l: (l[0]*q+l[1]*p, sg*l[1]))
    tot = F(0); st = [(F(0), best(0, 1, 1), F(1), best(1, 1, -1))]; pieces = 0
    while st:
        s0, a, s1, b = st.pop()
        if a == b or a[1] == b[1]:
            assert a == b
            tot += (s1-s0)*(a[0]+a[1]*(s0+s1)/2); pieces += 1; continue
        s = F(a[0]-b[0], b[1]-a[1]); assert s0 <= s <= s1
        c = best(s.numerator, s.denominator, 1)
        if c[0]+c[1]*s == a[0]+a[1]*s:
            tot += (s-s0)*(a[0]+a[1]*(s0+s)/2)+(s1-s)*(b[0]+b[1]*(s+s1)/2); pieces += 2
        else: st += [(s0, a, s, c), (s, c, s1, b)]
    return tot, pieces

def partB(w, lo, hi):
    m = {}
    for c in range(lo, hi):
        i = w.i0+c; l, r = w.Xf[i], w.Xf[i+1]; d = r-l
        P, ww = w.cells[c][:2]; ww = F(ww, E10); bl = w.cells[c][2]
        need(len(bl) == 61, 'blue menu length'); M = 60
        need(all(x[1] <= y[1] for x, y in zip(bl, bl[1:])), 'blue L order')
        J = [0]
        for x, y in zip(bl, bl[1:]): J.append(J[-1]+x[1]+y[1])
        J = [F(t, 2*M*E10) for t in J]
        for e, (x, gl) in enumerate(((l, w.Gf[i]-d*d/8), (r, w.Gf[i+1]-d*d/8))):
            lines = []
            for j in range(M):
                z = (l+r)/2*(1-F(2*j+1, 2*M)); gz, hz = w.gh(z)
                for k in (j, j+1):
                    y = x*(1-F(k, M))
                    A = (x*J[k]-gl+gz+hz*(y-z)+(y-z)**2/2)/ww
                    lines.append((cd(A.numerator*N30, A.denominator), bl[k][0]*10**20))
            val, pc = envelope(lines)
            sl = gl-val/N30
            need(sl >= 0, 'B cell %d end %d' % (c, e))
            if 'B' not in m or sl < m['B'][0]: m['B'] = (sl, (c, e, pc))
    return m

KS = 10**20
RED = 1192*10**18                            # 1.49e-4 in the units 1/(8e24) of the red test
def redK(red):
    """upper bounds, units 1e-20, for K_a = b_a^2 * int_0^{1/b_a} s L_*(1/s) ds"""
    b = [r[0] for r in red]; L = [r[1] for r in red]; n = len(b)-1
    need(b[0] > 0 and all(x < y for x, y in zip(b, b[1:])), 'red price order')
    I = F(L[n], 2*b[n]*b[n]); out = [None]*(n+1); s2 = 10**40
    I = cd(I.numerator*s2*E10, I.denominator)      # units 1e-40 / (scaled), upper
    for a in range(n, -1, -1):
        if a < n:
            t = F(b[a+1]-b[a], b[a]*b[a+1])*(F(L[a], b[a])+F(L[a+1], b[a+1]))/2
            I += cd(t.numerator*s2*E10, t.denominator)
        # K = b_a^2 * I/(s2*E10) in units of L/1e10
        out[a] = cd(b[a]*b[a]*I*KS, s2*E10*E10)
    return out

def partR(w, lo, hi):
    X, Q, G8 = w.X, w.Q, [4*g for g in w.G]     # G8 units 1/(8e24)
    m = {}; corners = zero = 0; ms = None
    IQ = [0]; IG = [0]                          # prefix from 0: q dX ; g(X_{f+1}) dX
    for f in range(1266):
        dx = X[f+1]-X[f]; IQ.append(IQ[-1]+Q[f]*dx); IG.append(IG[-1]+G8[f+1]*dx)
    for c in range(lo, hi):
        i = w.i0+c; P, ww, _, red, idx = w.cells[c]
        need(len(idx) == i+1 and all(isint(a) and 0 <= a < len(red) for a in idx), 'index array cell %d' % c)
        K = redK(red); d = X[i+1]-X[i]; w1 = ww+E10
        ends = [(X[i], G8[i]-d*d, 0), (X[i+1], G8[i+1]-d*d, Q[i]*d)]
        best = None
        for j in range(i):
            a = idx[j]; C = ww*red[a][0]*8*10**14; Ka = 800*K[a]
            for x, gx, qx in ends:
                for y, qy, gy in ((X[j], IQ[j], IG[j]), (X[j+1], IQ[j+1], IG[j+1])):
                    T = x-y
                    # integral of gx-g(X_{f+1}) over [y, X_i] ; zero used on [X_i, x]
                    v = ww*8*E12*(IQ[i]-qy+qx) + w1*(gx*(X[i]-y)-(IG[i]-gy)) - T*(C+Ka*T)
                    corners += 1
                    if v < 0: raise Reject('R cell %d j %d' % (c, j))
                    if T == 0: zero += 1; need(v == 0, 'T=0'); continue
                    need(v >= RED*ww*T, 'stated margin, R cell %d j %d' % (c, j))
                    k = v/(ww*T)                 # float, reporting only
                    if ms is None or v/ww < ms[0]: ms = (v/ww, F(v, 8*10**36*ww), (c, j))
                    if best is None or k < best[0]: best = (k, F(v, 8*10**36*ww), F(T, E12), (c, j))
        a = idx[i]; v = ww*8*E12*Q[i]*d - d*(ww*red[a][0]*8*10**14+800*K[a]*d)
        corners += 1; need(v >= RED*ww*d, 'R diagonal cell %d' % c)
        k = v/(ww*d)
        if k < best[0]: best = (k, F(v, 8*10**36*ww), F(d, E12), (c, i))
        if v/ww < ms[0]: ms = (v/ww, F(v, 8*10**36*ww), (c, i))
        z = best[1]/best[2]
        if 'R slack/T' not in m or z < m['R slack/T'][0]: m['R slack/T'] = (z, best[3])
        dg = F(v, 8*10**36*ww)/F(d, E12)
        if 'R diag slack/T' not in m or dg < m['R diag slack/T'][0]: m['R diag slack/T'] = (dg, c)
    m['R slack, T>0'] = ms[1:]
    m['corner tests'] = (corners, None); m['of which T=0'] = (zero, None)
    return m

def load(p):
    def nodup(prs):
        need(len({k for k, _ in prs}) == len(prs), 'duplicate key'); return dict(prs)
    return json.loads(Path(p).read_text(encoding='utf-8'), object_pairs_hook=nodup)
def show(m):
    for k, (v, t) in m.items(): print('  %-20s %s %s' % (k, v if isinstance(v, int) else '%.12e' % float(v), '' if t is None else 'at %s' % (t,)))

if __name__ == '__main__':
    w = W(load(Path(__file__).with_name('witness.json')))
    m = {}
    for name, part in (('profile', general), ('rows', partA), ('blue', partB), ('red', partR)):
        out = part(w) if part is general else part(w, 0, 475)
        print(name); show(out); m.update(out)
    need(m['rows'][0] == 66975 and m['corner tests'][0] == 1495775 and m['of which T=0'][0] == 475, 'counts')
    # least margins of the table, exact comparisons of fractions; the red margin was tested in partR
    for keys, least in ((('log p - gamma',), F(382, 10**9)), (('h(1)-log2',), F(668, 10**4)), (('h',), F(383, 1000)),
                        (('a',), F(183, 10**8)), (('r(0)',), F(444, 10**4)), (('1-slope(h)',), F(1, 10)),
                        (('1-exp(-a)-exp(-h)',), F(318, 10**9)), (('1-exp(-a)-P',), F(1, 10**9)),
                        (('A1 blue', 'A1 red'), F(355, 10**10)), (('A2 blue', 'A2 red'), F(593, 10**10)),
                        (('B',), F(967, 10**8))):
        for key in keys: need(m[key][0] >= least, 'stated margin ' + key)
    print('PASS all conditions of the certificate and the stated margins, 1495775 red corner tests')
