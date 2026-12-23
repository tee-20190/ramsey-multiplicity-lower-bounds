# Lower bounds for the Ramsey multiplicity of complete graphs

Thomas Shanahan (Independent), ORCID [0009-0002-8914-5603](https://orcid.org/0009-0002-8914-5603)

23 December 2026

*This is a Markdown copy of `paper.pdf`, made from the LaTeX source in `src/`. If the two differ, the PDF is the reference. Copyright (c) 2026 Thomas Shanahan. All rights reserved.*

## Abstract

Let $c_t$ be the limiting minimum proportion of $t$-sets that span a monochromatic clique in a two-colouring of the edges of $K_n$.
We prove that $c_t\ge 2.146355^{-t^2}$ for all sufficiently large $t$. Conlon proved in 2012 that $c_t\ge{C_{\mathrm{Con}}}^{-(1+o(1))t^2}$ for an explicit constant ${C_{\mathrm{Con}}}$ between $2.18058$ and $2.18059$.
The proof counts cliques along one stopping tree, with a score adapted from recent work of Chen, Fan and Wang on diagonal Ramsey numbers. The cost of each step is chosen by a multiplicative weights rule, so that different cost estimates can be used for the same path once its colours are known.
For small orders we prove $c_7\ge2.25\cdot10^{-8}$, $c_8\ge3.04\cdot10^{-12}$, $c_9\ge7.75\cdot10^{-17}$ and $c_{10}\ge3.83\cdot10^{-22}$. These proofs combine flag algebra inequalities on seven and eight vertices with incidence counts inside neighbourhoods and an exchange of the two ends of an edge.
We also show that, with the cost functions used here and density thresholds at most $\frac12$, a natural two-sided version of the large-order argument cannot improve Conlon's constant as long as it has to pay for every order of the pivot colours.
The computational parts of the proofs are certified in exact integer or rational arithmetic by at least two programs each.

## 1. Introduction

For a two-colouring of the edges of $K_n$ let $N_t$ be the number of $t$-sets of vertices that span a monochromatic clique, and put

$$
c_t=\lim_{n\to\infty}\min\frac{N_t}{\binom nt},
$$

where the minimum is over all two-colourings of $K_n$. The limit exists because the minimum proportion is nondecreasing in $n$, by averaging over induced subgraphs.
A uniformly random colouring gives $c_t\le2^{1-\binom t2}$, and Erdős [7] conjectured equality. This is true for $t=3$ by Goodman's formula [9]. Thomason [20] disproved it for every $t\ge4$.
The present paper is about lower bounds.

### 1.1. Large cliques

Counting copies of $K_t$ in vertex sets of size $R(t,t)$ gives $c_t\ge4^{-(1+o(1))t^2}$. Conlon [5] improved this to

$$
c_t\ge {C_{\mathrm{Con}}}^{-(1+o(1))t^2},\qquad 2.18058\lt {C_{\mathrm{Con}}}\lt 2.18059,
$$

where ${C_{\mathrm{Con}}}$ is defined by the solution of a differential equation. The numerical enclosure is proved in Section 7. In the other direction the random colouring gives $c_t\le(\sqrt2)^{-(1+o(1))t^2}$.

**Theorem 1.1.** We have

$$
\limsup_{t\to\infty}\frac{-\log c_t}{t^2}\enspace \le\enspace \gamma:=\frac{763770671970521854168069}{10^{24}}\enspace \lt \enspace \log 2.146355 .
$$

In particular $c_t\ge2.146355^{-t^2}$ for all sufficiently large $t$.

The proof does not give a useful value of $t$ from which the bound holds.

The upper bounds for diagonal Ramsey numbers that follow Campos, Griffiths, Morris and Sahasrabudhe [3] do not directly give lower bounds for $c_t$ of this quality, because a proof that some monochromatic clique exists need not produce many. Our starting point is a score function due to Chen, Fan and Wang [4]. Several preprints of December 2026 change the weights in this score or give prices to the steps of a descent, in order to bound Ramsey numbers [10, 11, 18]. A preprint of Tanaka [19] follows red and blue common neighbours at the same time. We found no multiplicity bound in them. The argument of Chen, Fan and Wang applies to every row of positive weight, and Section 3 records it in a form that keeps track of the number of available choices. Section 4 gives an explicit sufficient condition for a pair of costs of a red and a blue step, and shows that all convex combinations of finitely many pairs satisfying it are admissible for one fixed score. Section 5 contains the main counting argument. A path of random pivots is stopped when the second vertex set is still large compared with the number of red pivots so far, or when one of the two cliques is complete. The cost of each step is a weighted average over a finite menu, with weights updated according to the colours already seen. This one rule does as well, up to a lower-order error, as any cost schedule of bounded variation that depends only on the number of red steps so far and has values in the convex hull of the menu, including a schedule chosen after the whole colour word is known. The estimates for red and blue cliques can therefore use different schedules on the same path. Section 2 combines the count with an induction on two clique orders, and Section 6 describes the exact verification of the resulting inequalities on real intervals.

### 1.2. Small cliques

Table 1 gives our bounds for $7\le t\le10$.

| $t$ | lower bound for $c_t$ | earlier values | status and source |
| --- | --- | --- | --- |
| 7 | $2.25\cdot10^{-8}$ | $7.7755207\cdot10^{-9}$ | unrefereed, Gupta [12], listed in [15] |
| | | $1.0336\cdot10^{-8}$ | candidate, unrefereed, Arifuddin [1] |
| | | $2.231\cdot10^{-8}$ | unrefereed, with a proof in Lean, jamesal1 [13] |
| 8 | $3.04\cdot10^{-12}$ | $1.1407852\cdot10^{-13}$ | working paper, Eriksson [8] |
| | | $1.2317685\cdot10^{-13}$ | conditional, Eriksson [8] |
| 9 | $7.75\cdot10^{-17}$ | | |
| 10 | $3.83\cdot10^{-22}$ | | |

**Table 1.** Lower bounds for $c_t$ and the largest earlier explicit values that we found on 23 December 2026. Smaller earlier values are not all listed. The earlier values are quoted from their sources and were not checked by us. For $t=9,10$ we did not find an explicit earlier value. For $t=7$ the improvement over [13] is less than one percent.

**Theorem 1.2.** The bounds in the second column of Table 1 hold. More precisely, for every symmetric measurable $W\colon[0,1]^2\to[0,1]$ the sum of the homomorphism densities of $K_t$ in $W$ and in $1-W$ is at least the stated number.

The inputs are inequalities of the form $\lambda R_a+B_b\ge v$ between the densities of red $a$-cliques and blue $b$-cliques, proved by flag algebras [17] on seven and eight vertices in Section 8. For the symmetric pair $a=b=6$ we start from Pinho's certificate [16], listed in [14], and the resulting bound for $c_6$ is his. The passage from six to seven vertices in Section 9 builds on arguments of Tiruviluamala [21] and Arifuddin [1]. It keeps partial incidences between a clique and an additional vertex, and it reweights the mixed neighbourhood of an edge by codegrees. Sections 10 and 11 treat orders eight to ten.

### 1.3. Limits of the method

Section 12 considers a symmetric version of the large-order argument that keeps two extension sets, one for each colour. The local step works for a convex set of costs. Section 13 shows, however, that a count of this kind which has to pay for every possible order of red and blue pivots, and whose density thresholds for the two colours are at most $\frac12$, satisfies

$$
g(1)\enspace \ge\enspace \log{C_{\mathrm{Con}}}+U I_R+V I_B .
$$

Here $g$ is the cost profile of the count, which aims at the exponent $g(1)$ in place of the number $\gamma$ of Theorem 1.1. The numbers $U,V$ are the powers of the sizes of the two extension sets in the score, normalized so that the size of the set of pivot candidates has power one, and $I_R,I_B$ are explicit integrals that depend on $g$. Both are nonnegative if $g(x)\ge g(1)x$ on $[0,1]$ and $g(1)\le\log2$. They are also positive for the profile of this paper. The number $\log{C_{\mathrm{Con}}}$ is the exact value of the entropy problem that remains when the two extension sets are ignored. This is a statement about a method of proof. It gives no upper bound for the number of cliques in any colouring.

Appendix A concerns the opposite question, namely whether colourings of a certain type have few monochromatic cliques. Colour the pairs of random points on the unit sphere of ${\mathbb R}^{d}$, where $d=d(t)$ may depend on $t$, according to whether the absolute value of their inner product is below a threshold. We show that the expected proportion of monochromatic $t$-sets is at least $(1-o(1))2^{1-\binom t2}$ for every choice of dimensions and thresholds. The result is not used elsewhere.

### 1.4. Verification and use of AI tools

Every computational statement used in a proof is checked with integers or rational numbers by at least two programs that share the input data and the mathematical statement but no code. Section 14 lists them.
The constructions, proofs, programs and text were developed with substantial help from AI systems. Section 15 gives the details. The paper has not been peer reviewed.

## 2. The induction

This section reduces Theorem 1.1 to two inputs. The first is a list of inequalities for two functions $g$ and $r$ of one real variable, which is verified in Section 6. The second is the counting statement of Section 5. All logarithms are natural.

### 2.1. Densities and exponents

A colouring is a colouring of the edges of $K_n$ in red and blue. Its red density is the number of red edges divided by $\binom n2$, and its blue density is defined in the same way. The two add up to one.

For $j\ge1$ let $D_R(j)$ be the number of ordered $j$-tuples of distinct vertices that span a red clique, divided by $n^j$. Define $D_B(j)$ in the same way for blue. Thus $D_R(1)=D_B(1)=1$. We divide by $n^j$ and not by the number of ordered $j$-tuples of distinct vertices, because this makes the passage to a neighbourhood simple.

Let $g,r\colon[0,1]\to(0,\infty)$ be continuous and piecewise polynomial with finitely many pieces. Suppose that $g$ is continuously differentiable and that

$$
h=g',\qquad a(x)=2g(x)-xh(x)
$$

are Lipschitz. For real numbers $k\ge\ell\ge0$ with $k\gt 0$ define the exponent functions

$$
F(k,\ell)=k^2g(\ell/k),\qquad R(k,\ell)=k^2r(\ell/k).
$$

In this section $R(k,\ell)$ always denotes this function. It is neither the Ramsey number, which was written $R(t,t)$ in the introduction, nor one of the red clique probabilities $R_a$ of Section 8. We look for blue cliques of order $k$ at cost $F(k,\ell)$ or red cliques of order $\ell$ at cost $R(k,\ell)$. The two costs may be different, except on the diagonal $k=\ell$, where we need them to be equal.

We use the following conditions. At a break point of $r'$, an inequality that contains $r'$ is required for both one-sided derivatives.

- (0) $a\gt 0$ and $h\gt 0$ on $[0,1]$, $r(1)=g(1)$, and $h(1)\gt \log2$.

- (1) $r'(x)\ge xh(x)$ and $2r(x)-xr'(x)\ge xa(x)$ for $0\le x\le1$.

- (2) $e^{-a(x)}+e^{-h(x)}\le1$ for $x\in[0,\frac3{10}]\cup[\frac{169}{200},1]$.

- (3) The interval $[\frac3{10},\frac{169}{200}]$ is a union of finitely many closed intervals, called cells. Each cell carries fixed numbers $P,w$ with $w\gt 0$ and

  $$
  0\lt P\le1-e^{-a(x)}\qquad\text{for all $x$ in the cell},
  $$

  and a finite menu of rows $(b,L,v,U)$ with $b,L\gt 0$ and $0\lt v,U\lt 1$, all of which satisfy (5.1) for these $P,w$. For every $x$ in the cell there are a continuous blue schedule that satisfies (5.2) and, for every $T\in(0,x]$, a continuous red schedule that satisfies (5.3) and (5.4) with some constants $C_T,K_T\gt 0$. The schedules take values in the convex hull of the pairs $(b,L)$ of the menu, and their total variation is bounded uniformly in $x$ and $T$.

Schedules and the inequalities quoted in (3) are defined in Section 5. In the rest of this section the certificate means the functions $g,r$ together with the cells, their parameters, menus and schedules.

For $\varepsilon\gt 0$ and $B\ge0$ put

$$
E(k,\ell)=\varepsilon(k+\ell)^2+B(k+\ell). \tag{2.1}
$$

For a pair of integers $k\ge\ell\ge1$ and a colouring, consider the assertion that at least one of the following two inequalities holds:

$$
D_B(k)\ge e^{-F(k,\ell)-E(k,\ell)}\qquad\text{or}\qquad D_R(\ell)\ge e^{-R(k,\ell)-E(k,\ell)}. \tag{2.2}
$$

**Theorem 2.1.** Suppose that $g$ and $r$ satisfy conditions (0)–(3). Then for every $\varepsilon\gt 0$ there is a number $B=B(\varepsilon)\ge0$ with the following property. For all integers $k\ge\ell\ge1$ there is $n_0=n_0(k,\ell,\varepsilon)$ such that every colouring of $K_n$ with $n\ge n_0$ satisfies (2.2).

The number $B$ depends on $\varepsilon$ and on the certificate. It does not depend on $k$, $\ell$, $n$ or the colouring.

We use the counting statement of Section 5 in the following form. Let $\varepsilon\gt 0$. By Proposition 5.1 there is a number $k_1(\varepsilon)$, which depends only on $\varepsilon$ and the certificate, such that the following holds for every $B\ge0$ and all integers $k\ge k_1(\varepsilon)$ and $\ell\ge2$ for which $x=\ell/k$ lies in a cell with parameter $P$. Suppose that for each $m$ with $1\le m\lt \ell$ the assertion (2.2) for the pair $(k,\ell-m)$ holds in all colourings of sufficiently large order. Then (2.2) holds for $(k,\ell)$ in every colouring of sufficiently large order whose red density is at least $P$.

### 2.2. Vertices of large degree

The remaining cases need only one step to a neighbourhood. This step is the one of Conlon [5, Theorems 2 and 3]. He also proves by induction on the pair of orders that a colouring has many red cliques of one order or many blue cliques of the other, and he passes to the neighbourhoods of many vertices of large degree in one colour. Put

$$
Q=\max\Bigl\lbrace \max_{[0,1]}a,\enspace \max_{[0,1]}h,\enspace \log2\Bigr\rbrace ,\qquad c_\delta=\tfrac12e^{-Q}(1-e^{-\delta})\quad(\delta\gt 0). \tag{2.3}
$$

**Lemma 2.2.** Let $\delta\gt 0$, $0\le\kappa\le Q$ and $n\ge1/c_\delta$. If one colour has density at least $e^{-\kappa}$ in a colouring of $K_n$, then at least $c_\delta n$ vertices have degree at least $ne^{-\kappa-\delta}$ in that colour.

*Proof.* Let $\rho$ be the proportion of vertices with degree at least $ne^{-\kappa-\delta}$. The mean degree divided by $n$ is at least $(1-\frac1n)e^{-\kappa}$. Every degree divided by $n$ is at most $1$, and for the vertices not counted by $\rho$ it is at most $e^{-\kappa-\delta}$. Hence

$$
\Bigl(1-\frac1n\Bigr)e^{-\kappa}\le\rho+e^{-\kappa-\delta}, \qquad\text{that is,}\qquad \rho\ge e^{-\kappa}\Bigl(1-e^{-\delta}-\frac1n\Bigr).
$$

Since $n\ge1/c_\delta=2e^{Q}/(1-e^{-\delta})\ge2/(1-e^{-\delta})$, the last bracket is at least $\frac12(1-e^{-\delta})$. As $\kappa\le Q$, this gives $\rho\ge c_\delta$. ∎

### 2.3. Unit steps of the exponents

Let $\Lambda$ be a common Lipschitz constant of $a$ and $h$ on $[0,1]$, and put $M_1=Q+\Lambda$. This number depends only on the certificate.

**Lemma 2.3.** Suppose that (0) and (1) hold. Let $k\ge\ell\ge1$ be integers and $x=\ell/k$. If $k\gt \ell$, then

$$
\begin{align}F(k,\ell)-F(k-1,\ell)&\ge k\thinspace a(x)-M_1, \tag{2.4}\\ R(k,\ell)-R(k-1,\ell)&\ge \ell\thinspace a(x)-M_1. \tag{2.5}\end{align}
$$

If $\ell\ge2$, where $k=\ell$ is allowed, then

$$
\begin{align}F(k,\ell)-F(k,\ell-1)&\ge k\thinspace h(x)-M_1, \tag{2.6}\\ R(k,\ell)-R(k,\ell-1)&\ge \ell\thinspace h(x)-M_1. \tag{2.7}\end{align}
$$

*Proof.* Write $y$ for the ratio of the second argument to the first. At every point with $0\lt y\le1$ the partial derivatives of $F$ are

$$
\partial_kF=k(2g(y)-yh(y))=k\thinspace a(y),\qquad \partial_\ell F=k\thinspace h(y).
$$

Except at the finitely many ratios $y$ where $r'$ has a break, condition (1) gives

$$
\partial_kR=k(2r(y)-yr'(y))\ge ky\thinspace a(y)=\ell\thinspace a(y),\qquad \partial_\ell R=k\thinspace r'(y)\ge ky\thinspace h(y)=\ell\thinspace h(y).
$$

A continuous piecewise polynomial function is absolutely continuous. Along each of the unit segments below, $R$ is therefore the integral of its derivative, and the finitely many breaks do not matter.

Let $k\gt \ell$ and consider the segment from $(k-1,\ell)$ to $(k,\ell)$. For $s\in[k-1,k]$ we have $\ell\le k-1\le s$, so the ratio $\ell/s$ stays in $(0,1]$, and

$$
0\le\frac\ell s-\frac\ell k\le\frac{\ell}{k(k-1)}\le\frac1k .
$$

Hence $a(\ell/s)\ge a(x)-\Lambda/k$. Integration over $s$ gives

$$
F(k,\ell)-F(k-1,\ell)=\int_{k-1}^k s\thinspace a(\ell/s)\thinspace \mathrm d s\ge(k-1)a(x)-\Lambda\ge k\thinspace a(x)-Q-\Lambda
$$

and

$$
R(k,\ell)-R(k-1,\ell)\ge\int_{k-1}^k\ell\thinspace a(\ell/s)\thinspace \mathrm d s\ge\ell\thinspace a(x)-\frac{\ell\Lambda}k\ge\ell\thinspace a(x)-\Lambda .
$$

Now let $\ell\ge2$ and consider the segment from $(k,\ell-1)$ to $(k,\ell)$. For $u\in[\ell-1,\ell]$ the ratio $u/k$ lies in $(0,1]$ and differs from $x$ by at most $1/k$. Hence

$$
F(k,\ell)-F(k,\ell-1)=\int_{\ell-1}^{\ell}k\thinspace h(u/k)\thinspace \mathrm d u\ge k\thinspace h(x)-\Lambda
$$

and

$$
R(k,\ell)-R(k,\ell-1)\ge\int_{\ell-1}^{\ell}u\thinspace h(u/k)\thinspace \mathrm d u\ge(\ell-1)h(x)-\Lambda\ge\ell\thinspace h(x)-Q-\Lambda .
$$

∎

### 2.4. Proof of Theorem 2.1

#### Order of the constants

Fix $\varepsilon\gt 0$. The constants are chosen in the following order.

- (a) Put $\delta=\varepsilon/4$. This fixes $c_\delta$ by (2.3).

- (b) Choose an integer $k_0\ge k_1(\varepsilon)$ such that

  $$
  \varepsilon k\enspace \ge\enspace \delta k+M_1+\log\frac2{c_\delta}\qquad\text{for all }k\ge k_0 . \tag{2.8}
  $$

  This is possible because $\delta\lt \varepsilon$. The number $k_0$ depends only on $\varepsilon$ and the certificate.

- (c) Choose $B$ from the finitely many pairs with $2\le\ell\le k\lt k_0$, as described next.

- (d) For each pair $(k,\ell)$ choose $n_0(k,\ell,\varepsilon)$ after the numbers $n_0$ of all pairs with a smaller sum.

There is no circularity in (b) and (c), since the arguments for $k\ge k_0$ work for every $B\ge0$.

#### Red target one

If $\ell=1$, then $D_R(1)=1$. Since $R(k,1)$ and $E(k,1)$ are nonnegative, the second inequality in (2.2) holds for all $n\ge1$ and all $B\ge0$.

#### Small pairs

Let $2\le\ell\le k\lt k_0$ and put $M=\binom{k+\ell-2}{k-1}$. Then $M\ge\binom k{k-1}=k$. Every colouring of $K_M$ contains a blue $k$-clique or a red $\ell$-clique. This is the bound of Erdős and Szekeres [6]. It holds when one of the two orders is $1$. Otherwise Pascal's identity shows that a given vertex has at least $\binom{k+\ell-3}{k-2}$ blue neighbours or at least $\binom{k+\ell-3}{k-1}$ red neighbours, and induction applies to the pair $(k-1,\ell)$ or $(k,\ell-1)$ inside that neighbourhood. For this bound the order of $k$ and $\ell$ plays no role.

Consider a colouring of $K_n$ with $n\ge M$. For one of the two alternatives, at least half of the $M$-subsets of the vertex set contain the clique in question. Let $j$ be its order, so $j=k$ for blue and $j=\ell$ for red, and $j\le k\le M$. Let $p$ be the proportion of $j$-subsets that span a clique of that colour. The average number of such cliques in an $M$-subset is $p\binom Mj$, and it is at least $\frac12$. Hence $p\ge1/(2\binom Mj)$. The corresponding ordered density is $p\thinspace n(n-1)\cdots(n-j+1)/n^j$. For all sufficiently large $n$ it is at least $p/2\ge1/(4\binom Mj)$. We take

$$
B=\max\log\Bigl(4\binom Mj\Bigr),
$$

where the maximum is over all pairs with $2\le\ell\le k\lt k_0$ and $j\in\lbrace k,\ell\rbrace$. If there are no such pairs, we take $B=0$. Since $F$, $R$ are positive and $E(k,\ell)\ge B$, the assertion (2.2) holds for all pairs with $k\lt k_0$ when $n$ is sufficiently large. From now on $B$ is fixed.

#### The remaining pairs

Let $k\ge k_0$ and $2\le\ell\le k$, and suppose that the assertion of the theorem holds for all pairs with a smaller sum. Because $\ell\le k$, every pair is covered either by this case or by the two previous ones. Write $x=\ell/k$. We always take $n$ sufficiently large for the fixed pair $(k,\ell)$.

Suppose first that $k\gt \ell$. There are three possibilities.

- Let $x\in[\frac3{10},\frac{169}{200}]$. Choose a cell that contains $x$, with parameter $P$. If the red density is at least $P$, then Proposition 5.1 gives (2.2). Its hypothesis holds, because the pairs $(k,\ell-m)$ with $1\le m\lt \ell$ have a smaller sum and a positive second entry. If the red density is less than $P$, then the blue density is greater than $1-P\ge e^{-a(x)}$. In this case we choose blue as the pivot colour and put $\kappa=a(x)$.

- Let $x\notin[\frac3{10},\frac{169}{200}]$ and let the red density be at least $e^{-h(x)}$. We choose red as the pivot colour and put $\kappa=h(x)$.

- Let $x\notin[\frac3{10},\frac{169}{200}]$ and let the red density be less than $e^{-h(x)}$. By condition (2) the blue density is greater than $1-e^{-h(x)}\ge e^{-a(x)}$. We choose blue as the pivot colour and put $\kappa=a(x)$.

Now suppose that $k=\ell$. Then $F(k,k)=k^2g(1)=k^2r(1)=R(k,k)$, so the assertion (2.2) for the pair $(k,k)$ does not change when the two colours are exchanged. We may therefore assume that the red density is at least $\frac12$. We choose red as the pivot colour and put $\kappa=\log2$.

In all cases that are still open, the pivot colour has density at least $e^{-\kappa}$, and $0\lt \kappa\le Q$. Define the child pair $(k',\ell')$ to be $(k-1,\ell)$ if the pivot colour is blue and $(k,\ell-1)$ if it is red. Blue is used only for $k\gt \ell$, and red only for $\ell\ge2$. Hence $k'\ge\ell'\ge1$, and the induction hypothesis applies to the child pair.

#### One step to a neighbourhood

By Lemma 2.2 there are at least $c_\delta n$ vertices $v$ whose neighbourhood $N(v)$ in the pivot colour has at least $ne^{-\kappa-\delta}$ elements. These sizes tend to infinity with $n$. For $n$ sufficiently large we can therefore apply the induction hypothesis for $(k',\ell')$ to the colouring induced on each of these sets $N(v)$. Each such $v$ gives an output colour, namely a colour for which the inequality in (2.2) holds in $N(v)$. If both colours qualify we choose one arbitrarily. Some output colour occurs for at least $c_\delta n/2$ of these vertices. Fix it, and call the corresponding vertices $v$ good.

Let $j$ be the target order of the output colour for the pair $(k,\ell)$, so $j=k$ for blue and $j=\ell$ for red. Let $d=1$ if the output colour is the pivot colour and $d=0$ otherwise. Then the target order for the child pair is $j-d\ge1$. Let $C$ be the cost of the output colour for the pair $(k,\ell)$, that is, $C=F(k,\ell)$ for blue and $C=R(k,\ell)$ for red. Let $C'$ be the cost of the same colour for the child pair. For each good $v$ the set $N(v)$ contains at least

$$
\lvert N(v)\rvert^{\thinspace j-d}e^{-C'-E(k',\ell')}\enspace \ge\enspace n^{j-d}\exp\bigl(-(j-d)(\kappa+\delta)-C'-E(k',\ell')\bigr)
$$

ordered cliques of order $j-d$ in the output colour.

If $d=1$, we put $v$ in front of each of these cliques. This gives ordered cliques of order $j$ in the output colour, and cliques that come from different $v$ are different because their first vertices differ. The total number is at least $c_\delta n/2$ times the last bound. If $d=0$, the cliques already have order $j$, and each of them is counted for at most $n$ vertices $v$. The number of different ones is at least $c_\delta/2$ times the last bound. In both cases the density $D$ of ordered $j$-cliques in the output colour satisfies

$$
D\enspace \ge\enspace \frac{c_\delta}2\exp\bigl(-(j-d)(\kappa+\delta)-C'-E(k',\ell')\bigr). \tag{2.9}
$$

#### Comparison of the costs

We claim that

$$
C-C'\ge j\kappa-M_1 . \tag{2.10}
$$

For $k\gt \ell$ this is Lemma 2.3. The four combinations of pivot colour and output colour correspond to its four inequalities as follows.

| pivot | output | lower bound for $C-C'$ | source |
| --- | --- | --- | --- |
| blue | blue | $k\thinspace a(x)-M_1$ | (2.4) |
| blue | red | $\ell\thinspace a(x)-M_1$ | (2.5) |
| red | blue | $k\thinspace h(x)-M_1$ | (2.6) |
| red | red | $\ell\thinspace h(x)-M_1$ | (2.7) |

For $k=\ell$ the pivot is red, and the last two rows hold with $x=1$. Since $h(1)\gt \log2=\kappa$ by condition (0), they imply (2.10).

The child pair has sum $k+\ell-1$, so

$$
E(k,\ell)-E(k',\ell')=\varepsilon\bigl(2(k+\ell)-1\bigr)+B\enspace \ge\enspace \varepsilon k .
$$

We also have $(j-d)(\kappa+\delta)\le j\kappa+k\delta$. By (2.10) and (2.8),

$$
\begin{aligned}C+E(k,\ell) &\ge C'+j\kappa-M_1+E(k',\ell')+\varepsilon k\\ &\ge C'+j\kappa+k\delta+E(k',\ell')+\log\frac2{c_\delta}\\ &\ge C'+(j-d)(\kappa+\delta)+E(k',\ell')+\log\frac2{c_\delta}.\end{aligned}
$$

Together with (2.9) this gives $D\ge e^{-C-E(k,\ell)}$, which is one of the two inequalities in (2.2). Only finitely many conditions on $n$ were imposed for the given pair, and none of them depends on the colouring. This completes the induction and the proof of Theorem 2.1.∎

### 2.5. Proof of Theorem 1.1

By Proposition 6.1 there are functions $g,r$ that satisfy conditions (0)–(3) and

$$
g(1)=r(1)=\gamma=\frac{763770671970521854168069}{10^{24}}\lt \log2.146355 .
$$

Fix $\varepsilon\gt 0$ and let $B(\varepsilon)$ be the number from Theorem 2.1. Let $t\ge2$, and apply the theorem with $k=\ell=t$. We have $F(t,t)=R(t,t)=\gamma t^2$ and $E(t,t)=4\varepsilon t^2+2B(\varepsilon)t$. Hence for all sufficiently large $n$ every colouring of $K_n$ satisfies

$$
D_R(t)+D_B(t)\ge\exp\bigl(-(\gamma+4\varepsilon)t^2-2B(\varepsilon)t\bigr).
$$

A set of $t\ge2$ vertices cannot span both a red and a blue clique. The number of ordered monochromatic cliques of order $t$ is therefore $t!\thinspace N_t$, and

$$
\frac{N_t}{\binom nt}=\frac{t!\thinspace N_t}{n(n-1)\cdots(n-t+1)}\ge\frac{t!\thinspace N_t}{n^t}=D_R(t)+D_B(t).
$$

We take the minimum over all colourings and let $n\to\infty$ with $t$ and $\varepsilon$ fixed. This gives

$$
c_t\ge\exp\bigl(-(\gamma+4\varepsilon)t^2-2B(\varepsilon)t\bigr), \qquad\text{so}\qquad \frac{-\log c_t}{t^2}\le\gamma+4\varepsilon+\frac{2B(\varepsilon)}t
$$

for every $t\ge2$. Since $B(\varepsilon)$ depends on $\varepsilon$, we first let $t\to\infty$ with $\varepsilon$ fixed. The upper limit of the left side is at most $\gamma+4\varepsilon$. This holds for every $\varepsilon\gt 0$, and letting $\varepsilon\to0$ we obtain

$$
\limsup_{t\to\infty}\frac{-\log c_t}{t^2}\le\gamma .
$$

Finally, $\gamma\lt \log2.146355$ is a strict inequality. Hence $-\log c_t\lt t^2\log2.146355$ for all sufficiently large $t$, which is the last assertion of Theorem 1.1.∎

The argument gives no useful bound for the value of $t$ from which $c_t\ge2.146355^{-t^2}$ holds, because we do not estimate $k_0$ and $B(\varepsilon)$.

## 3. A score with a counting form

The score in this section is due to Chen, Fan and Wang [4]. We use it to choose the pivots of the tree in Section 5. For our purpose it is not enough that one good pivot exists. We need many of them, and we need the score to stay the same while the costs of the steps vary.

We first say what is taken from [4]. The definition of the score, its exponents and the two scalar conditions (3.2) come from that paper, where the loss $e^{-L}$ of a red step is a parameter. The convexity step (3.12) and the monotonicity after it are Lemma 3 there. Lemma 3.2 is Lemma 4, and the passage to a maximal subpair is made there just before Lemma 5. The removal of rows of weight zero and Lemma 3.4 follow Lemma 5, and Lemma 3.5 follows Lemma 6 closely. The proof of Lemma 3.3 follows Lemmas 7 and 8 and the proof of Claim 2.1. That claim is stated for some vertex, but its proof treats an arbitrary row of positive weight.
We add the statement for every such row, the lower bound for the number of these rows, the limiting criterion (3.1), and one choice of all parameters of the score that serves a compact set of costs. We give complete proofs, since the statement we need differs from the one in [4].

### 3.1. The criterion

All logarithms are natural. Fix $0\lt P\lt 1$ and $w\gt 0$. For $L\gt 0$ and $0\lt \mu\lt 1$ we consider the two conditions

$$
\begin{gathered} L+\log P+w\log(1-\mu)\gt 0,\\ Pe^{A(u)}+(1-P)e^{-PA(u)/(1-P)}\gt (\mu/u)^w\qquad(0\lt u\le\mu), \end{gathered} \tag{3.1}
$$

where

$$
A(u)=\frac{1-u}{u}\bigl(L+\log P+w\log(1-u)\bigr).
$$

Here $P$ plays the role of a red density, $e^{-L}$ is the factor that the score may lose in a red step, and $\mu^w$ is the factor that it may lose in a blue step. The score itself uses parameters $p\lt c\lt P$ and $\beta\lt 1$, and it needs the following perturbed form of the criterion.

**Lemma 3.1.** Let $Q\subset(0,\infty)\times(0,1)$ be a compact set of pairs $(L,\mu)$, all of which satisfy (3.1). There are $0\lt p\lt c\lt P$ and $0\lt \beta\lt 1$, depending only on $P,w,Q$, such that every $(L,\mu)\in Q$ satisfies

$$
\begin{gathered} L+\beta^{-1}\log p+w\log(1-\mu)\gt 0,\\ pe^{\beta A_p(u)}+(1-p)e^{-\beta pA_p(u)/(1-p)}\gt (\mu/u)^{w\beta}\qquad(0\lt u\le\mu), \end{gathered} \tag{3.2}
$$

where

$$
A_p(u)=\frac{1-u}{u}\bigl(L+\beta^{-1}\log p+w\log(1-u)\bigr).
$$

*Proof.* We may assume that $Q$ is nonempty. Let $d_0\gt 0$ be the minimum of $L+\log P+w\log(1-\mu)$ on $Q$. There is a compact neighbourhood $N$ of $(P,1)$ in the set of pairs $(p,\beta)$ with $0\lt p\le P$ and $0\lt \beta\le1$ such that $p\ge P/2$, $\beta\ge1/2$ and

$$
L+\beta^{-1}\log p+w\log(1-\mu)\ge d_0/2
$$

for all $(p,\beta)\in N$ and $(L,\mu)\in Q$. This gives the first condition.

For the second condition let first $u\le\min(\mu,1/2)$. Then $\log(1-u)\ge\log(1-\mu)$, so $\beta A_p(u)\ge\frac12\cdot\frac1{2u}\cdot\frac{d_0}2=d_0/(8u)$. The left side of the second condition is therefore at least $\frac P2e^{d_0/(8u)}$. There is $\delta\in(0,1/2]$, depending only on $P,w,d_0$, such that this exceeds $u^{-w}$ for all $u\le\delta$. Since $\mu\lt 1$, $\beta\le1$ and $\mu/u\ge1$, we have $u^{-w}\ge(\mu/u)^{w\beta}$. This settles the range $u\le\delta$.

The set of all $(L,\mu,u)$ with $(L,\mu)\in Q$ and $\delta\le u\le\mu$ is compact. The difference of the two sides of the second condition is jointly continuous in these variables and in $(p,\beta)\in N$, and at $(p,\beta)=(P,1)$ it is positive by (3.1). By compactness it stays positive on the whole set after we shrink $N$. Finally we choose a pair $(p,\beta)\in N$ with $p\lt P$ and $\beta\lt 1$, and any $c$ with $p\lt c\lt P$. ∎

### 3.2. The score and its maximal weights

Let $0\lt c\lt 1$, $0\lt \beta\lt 1$, $w\gt 0$ and $\tau\gt \max(w,1/\beta)$. Define $\rho$ and $\sigma$ by

$$
\frac1\rho=1-\frac w\tau,\qquad \frac1\sigma=1-\frac1{\beta\tau}.
$$

Both numbers are larger than $1$, and their conjugate exponents are $\tau/w$ and $\beta\tau$.

Consider a complete graph on a finite vertex set whose edges are coloured red and blue. Let $N_R(v)$ and $N_B(v)$ be the sets of red and blue neighbours of $v$. Neither contains $v$. For disjoint nonempty sets $X,Y$ of vertices let $H_{iy}=1$ if the edge between $i\in X$ and $y\in Y$ is red, and $H_{iy}=0$ otherwise. We call the elements of $X$ rows and those of $Y$ columns. Write $M=\lvert Y\rvert$ and let $d_R(X,Y)$ be the proportion of red edges between $X$ and $Y$. The score of the pair is

$$
\begin{gathered} \Phi(X,Y)=M^{1-1/\beta}\thinspace (K_+)^\tau,\\ K=K(X,Y)=\max_{\substack{a,b\ge0\\ \lVert a\rVert_\rho=\lVert b\rVert_\sigma=1}}\enspace \sum_{i\in X}\sum_{y\in Y}a_ib_y(H_{iy}-c), \end{gathered} \tag{3.3}
$$

where $K_+=\max(K,0)$. The maximum exists because the domain is compact. If $X$ or $Y$ is empty we put $\Phi(X,Y)=0$.

**Lemma 3.2.** For all disjoint nonempty $X,Y$,

$$
(d_R(X,Y)-c)_+^\tau\thinspace \lvert X\rvert^w\lvert Y\rvert\enspace \le\enspace \Phi(X,Y)\enspace \le\enspace \lvert X\rvert^w\lvert Y\rvert . \tag{3.4}
$$

*Proof.* Since $\lvert H_{iy}-c\rvert\le1$, Hölder's inequality gives

$$
K\le\sum_ia_i\sum_yb_y\le\lvert X\rvert^{w/\tau}M^{1/(\beta\tau)} .
$$

Raising this to the power $\tau$ and multiplying by $M^{1-1/\beta}$ gives the upper bound. For the lower bound take the constant vectors $a_i=\lvert X\rvert^{-1/\rho}$ and $b_y=M^{-1/\sigma}$. Their objective is $(d_R(X,Y)-c)\lvert X\rvert^{w/\tau}M^{1/(\beta\tau)}$. ∎

A subpair of $(X,Y)$ is a pair $(S,T)$ with $S\subseteq X$ and $T\subseteq Y$. We call $(X,Y)$ *maximal* if $\Phi(X,Y)\gt 0$ and no subpair has a larger score. Every pair of positive score has a subpair of maximum score, and this subpair is maximal. Passing to it does not decrease the score. A lower bound $\Phi(X,Y)\ge\lvert Y\rvert\tau^{3w}$ also persists, because the new second set is not larger than $Y$.

Let $(X,Y)$ be maximal, and let $a,b$ be vectors that attain the maximum in (3.3). We call them maximal weights, and we put $X_+=\lbrace i\in X:a_i\gt 0\rbrace$. The rows in $X_+$ are the *retained rows*. The pair $(X_+,Y)$ has the same score as $(X,Y)$. Indeed, the restriction of $a$ to $X_+$ is admissible for $(X_+,Y)$ with the same objective, and vectors on $X_+$ can be extended by zero to $X$. Every subpair of $(X_+,Y)$ is a subpair of $(X,Y)$, so $(X_+,Y)$ is again maximal. The upper bound in (3.4) for $(X_+,Y)$ gives

$$
\lvert X_+\rvert\enspace \ge\enspace \Bigl(\frac{\Phi(X,Y)}{\lvert Y\rvert}\Bigr)^{1/w}. \tag{3.5}
$$

We can now state the row choice lemma.

**Lemma 3.3 (Row choice).** Let $0\lt P\lt 1$ and $w\gt 0$, and let $Q\subset(0,\infty)\times(0,1)$ be a compact set of pairs $(L,\mu)$ that satisfy (3.1). There are $0\lt p\lt c\lt P$, $0\lt \beta\lt 1$ and $\tau_0\gt \max(w,1/\beta)$, depending only on $P,w,Q$, with the following property for every $\tau\ge\tau_0$.

Let $\Phi$ be the score with parameters $c,\beta,w,\tau$. Let $(X,Y)$ be a maximal pair in a finite complete graph with a red and blue colouring of its edges, and suppose that $\Phi(X,Y)\ge\lvert Y\rvert\tau^{3w}$. Let $X_+$ be the set of retained rows for some choice of maximal weights. Then $\lvert X_+\rvert\ge(\Phi(X,Y)/\lvert Y\rvert)^{1/w}$, and for every $v\in X_+$ and every $(L,\mu)\in Q$ at least one of the following two inequalities holds:

$$
\begin{align}\Phi\bigl(X_+\cap N_R(v),\thinspace Y\cap N_R(v)\bigr)&\ge e^{-L}\thinspace \Phi(X,Y), \tag{3.6}\\ \Phi\bigl(X_+\cap N_B(v),\thinspace Y\bigr)&\ge \mu^w\thinspace \Phi(X,Y). \tag{3.7}\end{align}
$$

The parameters $p,c,\beta,\tau$ do not depend on the order of the graph. The set $X_+$ does not depend on $(L,\mu)$. The score is one fixed function for all $(L,\mu)\in Q$, so the pair $(L,\mu)$ may change from step to step in the tree. The value of $\tau_0$ comes from a compactness argument and is not explicit. In (3.6) and (3.7) one may replace $X_+$ by $X$, since extending row weights by zero shows that the score does not decrease when rows are added.

### 3.3. Marginals, masses and degrees

For the rest of the section let $(X,Y)$ be maximal with maximal weights $a,b$, and delete the rows of weight zero. Thus $X=X_+$, and all $a_i$ are positive. Write $\Phi=\Phi(X,Y)$, $K=K(X,Y)\gt 0$ and $M=\lvert Y\rvert$, and put

$$
W_{iy}=\frac{a_ib_y(H_{iy}-c)}K,\qquad \alpha_i=a_i^\rho,\qquad \nu_y=b_y^\sigma .
$$

In this section $W$ denotes this matrix, whose entries may be negative. The vectors $\alpha$ and $\nu$ are probability vectors. For $S\subseteq X$ and $T\subseteq Y$ let $W(S,T)$, $\alpha(S)$ and $\nu(T)$ be the corresponding sums.

**Lemma 3.4.** For all $i\in X$ and $y\in Y$ we have $\sum_{z\in Y}W_{iz}=\alpha_i$ and $\sum_{j\in X}W_{jy}=\nu_y$. If $S\subseteq X$ and $T\subseteq Y$ satisfy $\alpha(S)\gt 0$ and $\nu(T)\gt 0$, then

$$
\frac{\Phi(S,T)}{\Phi(X,Y)}\enspace \ge\enspace \Bigl(\frac{\lvert T\rvert}M\Bigr)^{1-1/\beta}\alpha(S)^w\thinspace \nu(T)^{1/\beta}\Bigl(\frac{W(S,T)_+}{\alpha(S)\nu(T)}\Bigr)^\tau . \tag{3.8}
$$

*Proof.* Put $C_i=\sum_yb_y(H_{iy}-c)$ and let $\rho'=\tau/w$ be the exponent conjugate to $\rho$. For the fixed vector $b$ the vector $a$ maximizes $\sum_ia_iC_i$ over $a\ge0$ with $\lVert a\rVert_\rho=1$, and the maximum is $K\gt 0$. By Hölder's inequality this maximum equals $\lVert C_+\rVert_{\rho'}$, where $C_+$ is the vector of positive parts. Equality forces $a_i^\rho=(C_i)_+^{\rho'}/K^{\rho'}$ for every $i$. Hence $a_iC_i=K^{-\rho'/\rho}(C_i)_+^{\rho'}=Ka_i^\rho$, because $\rho'-\rho'/\rho=1$. This is the first identity. The second one follows in the same way with $a$ fixed.

For (3.8) we may assume $W(S,T)\gt 0$. We use the vectors $a_i/\alpha(S)^{1/\rho}$ on $S$ and $b_y/\nu(T)^{1/\sigma}$ on $T$. They have norm $1$, and their objective is $K\thinspace W(S,T)\thinspace \alpha(S)^{-1/\rho}\nu(T)^{-1/\sigma}$. We raise this to the power $\tau$, use $\tau/\rho=\tau-w$ and $\tau/\sigma=\tau-1/\beta$, and multiply by $\lvert T\rvert^{1-1/\beta}$. Division by $\Phi(X,Y)=M^{1-1/\beta}K^\tau$ gives the claim. ∎

**Lemma 3.5.** The following statements hold.

- (i) We have $\nu(T)\le(\lvert T\rvert/M)^{1-\beta}$ for every $T\subseteq Y$, and $M\nu_y\ge1-\beta$ for every $y\in Y$.

- (ii) Let $0\lt p\lt c$. If $\tau$ is sufficiently large in terms of $\beta$ and $c-p$, then $\nu(Y\cap N_R(i))\ge p$ for every $i\in X$.

- (iii) For every $i\in X$ we have

  $$
  \alpha_i\enspace \le\enspace \sum_{y\in Y}\lvert W_{iy}\rvert\enspace \le\enspace (M/\Phi)^{1/w}.
  $$

  The right side is at most $\tau^{-3}$ if $\Phi\ge M\tau^{3w}$.

*Proof.* (i) The first bound is clear if $\nu(T)=0$. Otherwise we apply (3.8) to $(X,T)$. By Lemma 3.4 we have $W(X,T)=\nu(T)$, and $\alpha(X)=1$. Maximality gives $1\ge(\lvert T\rvert/M)^{1-1/\beta}\nu(T)^{1/\beta}$, which is the first bound. For the second bound we take $T=Y\setminus\lbrace y\rbrace$ and use $(1-1/M)^{1-\beta}\le1-(1-\beta)/M$.

(ii) By Lemma 3.4, $\sum_yb_y(H_{iy}-c)=K\alpha_i/a_i\gt 0$. Thus $Y\cap N_R(i)$ has measure greater than $c$ in the probability measure $\pi_y=b_y/\sum_zb_z$. We show that $\pi$ is close to $\nu$.
Put $g_y=M\nu_y$. For $z\ge1$ let $T=\lbrace y:g_y\ge z\rbrace$. Then $\lvert T\rvert/M\le\nu(T)/z$, and (i) gives $\nu(T)\le(\nu(T)/z)^{1-\beta}$. Hence $\nu(T)\le z^{-(1-\beta)/\beta}$. We integrate this tail bound with $z=e^s$. The mean with respect to $\nu$ satisfies

$$
{\mathbb E}_\nu(\log g)_+=\int_0^\infty\nu(\log g\ge s)\thinspace \mathrm d s\le\int_0^\infty e^{-s(1-\beta)/\beta}\thinspace \mathrm d s=\frac\beta{1-\beta}.
$$

Let $f=((1-\beta)/g)^{1/(\beta\tau)}$. Then $0\lt f\le1$ by (i). Since $b_y=\nu_y^{1/\sigma}=\nu_y\cdot\nu_y^{-1/(\beta\tau)}$, the density of $\pi$ with respect to $\nu$ is $f/{\mathbb E}_\nu f$. From ${\mathbb E}_\nu f\le1$ we get

$$
\sum_y\lvert \pi_y-\nu_y\rvert=2\thinspace {\mathbb E}_\nu\Bigl(1-\frac f{{\mathbb E}_\nu f}\Bigr)_+\le2\thinspace {\mathbb E}_\nu(1-f).
$$

The inequality $1-e^{-x}\le x$ gives $1-f\le\frac1{\beta\tau}\bigl((\log g)_+-\log(1-\beta)\bigr)$. Therefore

$$
\sum_y\lvert \pi_y-\nu_y\rvert\le\frac2{\beta\tau}\Bigl(\frac\beta{1-\beta}-\log(1-\beta)\Bigr),
$$

and this is less than $c-p$ for large $\tau$. Then $\nu(Y\cap N_R(i))\gt c-(c-p)=p$.

(iii) The first inequality follows from $\alpha_i=\sum_yW_{iy}$. For the second one we use $\lvert H_{iy}-c\rvert\le1$, $a_i=\alpha_i^{1-w/\tau}$ and $\sum_yb_y\le M^{1/(\beta\tau)}$. Since $\Phi=M^{1-1/\beta}K^\tau$, we have $K^{-1}M^{1/(\beta\tau)}=(M/\Phi)^{1/\tau}$, and so

$$
\sum_y\lvert W_{iy}\rvert\le\alpha_i^{1-w/\tau}\Bigl(\frac M\Phi\Bigr)^{1/\tau}.
$$

The left side is at least $\alpha_i\gt 0$. Dividing by $\alpha_i^{1-w/\tau}$ gives $\alpha_i\le(M/\Phi)^{1/w}$. We insert this bound into the last display. The exponent of $M/\Phi$ becomes $\frac1w(1-\frac w\tau)+\frac1\tau=\frac1w$. ∎

### 3.4. Proof of the row choice lemma

*Proof of Lemma 3.3.* We take $p,c,\beta$ from Lemma 3.1. The bound for $\lvert X_+\rvert$ is (3.5). As above we delete the rows of weight zero and write $X$ for $X_+$. We assume throughout that $\tau$ is large enough for Lemma 3.5(ii).

*Two consequences of failure.* Suppose that $\Phi\ge M\tau^{3w}$ and that both (3.6) and (3.7) fail for some $v\in X$ and some $(L,\mu)\in Q$. Put

$$
\begin{gathered}C=X\cap N_B(v),\qquad U=X\cap N_R(v),\qquad V=Y\cap N_R(v),\\ u=\alpha(C),\qquad z=\alpha(U)=1-u-\alpha_v,\qquad m=\nu(V).\end{gathered}
$$

Lemma 3.5 gives $m\ge p$ and $\alpha_v\le\tau^{-3}$.

If $C$ is empty, then $u=0\lt \mu$. Otherwise $u\gt 0$ and $W(C,Y)=u$, so (3.8) for $(C,Y)$ shows that $\Phi(C,Y)\ge u^w\Phi$. Since (3.7) fails, $u\lt \mu$ in this case too. Hence $z\ge1-\mu-\tau^{-3}$. As $\mu$ is bounded away from $1$ on $Q$, this is bounded below by a positive constant for large $\tau$.

We next bound $W(U,V)$ from above. Put

$$
J=L+w\log z+\beta^{-1}\log p .
$$

We claim that

$$
W(U,V)\le zm\thinspace e^{-J/\tau}. \tag{3.9}
$$

This is clear if $W(U,V)\le0$. Otherwise we apply (3.8) to $(U,V)$. Its first factor is at least $1$, because $\lvert V\rvert\le M$ and $1-1/\beta\lt 0$. Since (3.6) fails, we get

$$
e^{-L}\gt z^wm^{1/\beta}\Bigl(\frac{W(U,V)}{zm}\Bigr)^\tau .
$$

Now $m\ge p$ gives (3.9).

The rows of $X$ are those of $C$, those of $U$, and $v$. Since $W(X,V)=m$ and $1-u=z+\alpha_v$, we have the identity

$$
\frac{W(C,V)}m-u=z+\alpha_v-\frac{W(U,V)}m-\frac{W(\lbrace v\rbrace ,V)}m .
$$

By Lemma 3.5(iii) the last term is at most $\tau^{-3}/p$ in absolute value. Together with $\alpha_v\ge0$ and (3.9) this yields

$$
\frac{W(C,V)}m-u\enspace \ge\enspace z\bigl(1-e^{-J/\tau}\bigr)-\frac{\tau^{-3}}p . \tag{3.10}
$$

By the first condition in (3.2), compactness of $Q$ and $z\ge1-\mu-\tau^{-3}$, there is a constant $d_1\gt 0$ with $J\ge d_1$ for all large $\tau$. Also $J$ is bounded above on $Q$. Hence there is a constant $d_2\gt 0$, depending only on $P,w,Q,p,\beta$, such that for all large $\tau$ the right side of (3.10) is at least $d_2/\tau$. If $C$ were empty, the left side would be $0$. Thus $u\gt 0$.

*The blue step.* For $y\in Y$ put $D_y=W(C,\lbrace y\rbrace )/(u\nu_y)$, where $\nu_y\gt 0$ by Lemma 3.5(i). Then ${\mathbb E}_\nu D=1$. The mean of $D$ over $V$ with respect to $\nu$ is $W(C,V)/(um)$. We write it as $1+t$, so that $ut$ is the left side of (3.10) and

$$
t\ge\frac{d_2}{u\tau}\gt 0 . \tag{3.11}
$$

Consider the row vector $a_i/u^{1/\rho}$ on $C$. In the objective for $(C,Y)$ the coefficient at the column $y$ is

$$
u^{-1/\rho}\sum_{i\in C}a_i(H_{iy}-c)=\frac{K\thinspace W(C,\lbrace y\rbrace )}{u^{1/\rho}b_y}=K\thinspace u^{w/\tau}\thinspace \nu_y^{1/(\beta\tau)}D_y .
$$

The best column vector for these coefficients gives the norm of their positive parts with exponent $\beta\tau$. Hence

$$
K(C,Y)\ge K\thinspace u^{w/\tau}\bigl({\mathbb E}_\nu(D_+)^{\beta\tau}\bigr)^{1/(\beta\tau)},\qquad \Phi(C,Y)\ge\Phi\thinspace u^w\bigl({\mathbb E}_\nu(D_+)^{\beta\tau}\bigr)^{1/\beta}.
$$

Since (3.7) fails, $(\mu/u)^{w\beta}\gt {\mathbb E}_\nu(D_+)^{\beta\tau}$.

We bound this mean from below. Since $m\ge p$, we can split off a part of $\nu$ of mass $p$ by taking the fraction $p/m$ of each atom in $V$. The mean of $D$ on this part is $1+t$. On the remaining part, of mass $1-p$, it is $1-pt/(1-p)$, because ${\mathbb E}_\nu D=1$. The second mean may be negative. As $\beta\tau\gt 1$, the function $x\mapsto(x_+)^{\beta\tau}$ is convex on all of ${\mathbb R}$, and Jensen's inequality on the two parts gives

$$
\Bigl(\frac\mu u\Bigr)^{w\beta}\gt p(1+t)^{\beta\tau}+(1-p)\Bigl(1-\frac{pt}{1-p}\Bigr)_+^{\beta\tau}. \tag{3.12}
$$

The right side is nondecreasing in $t\ge0$, since its derivative is

$$
p\beta\tau\Bigl[(1+t)^{\beta\tau-1}-\Bigl(1-\frac{pt}{1-p}\Bigr)_+^{\beta\tau-1}\Bigr]\ge0 .
$$

*The limit.* Suppose that no $\tau_0$ has the required property. Then for arbitrarily large $\tau$ there are a coloured complete graph, a maximal pair with $\Phi\ge M\tau^{3w}$, a retained row $v$ and a pair $(L,\mu)\in Q$ for which both choices fail. The graphs may have any order. Only the scalars $u,z,m,\alpha_v,t,L,\mu$ enter (3.10), (3.11) and (3.12). We pass to a sequence with $\tau\to\infty$ along which $(L,\mu)$ converges to some $(L^\ast ,\mu^\ast )\in Q$ and $u$ converges to some $u^\ast \in[0,\mu^\ast ]$. Since $\alpha_v\to0$, we have $z\to1-u^\ast$.

Let first $u^\ast \gt 0$. Then $J$ converges to $J^\ast =L^\ast +w\log(1-u^\ast )+\beta^{-1}\log p$. We multiply (3.10) by $\tau/u$ and take the limit. This gives

$$
\liminf\tau t\enspace \ge\enspace \frac{1-u^\ast }{u^\ast }J^\ast =A^\ast ,
$$

where $A^\ast$ is the value of $A_p(u^\ast )$ for $(L^\ast ,\mu^\ast )$. It is positive by the first condition in (3.2). Let $0\lt A'\lt A^\ast$. Then $t\ge A'/\tau$ from some point on. By monotonicity we may replace $t$ by $A'/\tau$ in (3.12), and in the limit we obtain

$$
\Bigl(\frac{\mu^\ast }{u^\ast }\Bigr)^{w\beta}\ge pe^{\beta A'}+(1-p)e^{-\beta pA'/(1-p)} .
$$

Letting $A'\to A^\ast$ contradicts the second condition in (3.2) for $(L^\ast ,\mu^\ast )$ at $u=u^\ast$. This condition is strict and includes the case $u^\ast =\mu^\ast$.

Let now $u^\ast =0$. Fix a number $q\gt w$. For fixed $h\gt 0$ the function $x\mapsto(1+h/x)^x$ is increasing in $x\gt 0$. With $h=d_2/u$, (3.11) gives for $\tau\ge q$

$$
(1+t)^{\beta\tau}\ge\Bigl(1+\frac{d_2}{u\tau}\Bigr)^{\beta\tau}\ge\Bigl(1+\frac{d_2}{uq}\Bigr)^{\beta q}\ge\Bigl(\frac{d_2}{uq}\Bigr)^{\beta q}.
$$

By (3.12) we get $u^{-w\beta}\gt (\mu/u)^{w\beta}\gt p\thinspace (d_2/q)^{\beta q}u^{-\beta q}$, that is,

$$
u^{\beta(q-w)}\gt p\thinspace (d_2/q)^{\beta q}.
$$

The right side is a positive constant and the left side tends to $0$. This contradiction proves the lemma. ∎

We apply Lemma 3.3 in Section 5 to the compact set $Q$ of all pairs $(L,e^{-b})$, where $(b,L)$ runs through the convex set of costs in Lemma 4.1. Only finitely many values of $P$, $w$ and $Q$ occur there, so finitely many scores suffice. The exponent $\tau$ is fixed before the clique orders are taken large, and the order of the graph is taken large after that.

## 4. Convexity of the admissible costs

Fix $P\in(0,1)$ and $w\gt 0$ throughout this section. We consider pairs $(b,L)$ with $b,L\gt 0$. The number $b$ is the cost of a blue step, which multiplies the score by at least $\mu^w$ with $\mu=e^{-b}$. The number $L$ is the cost of a red step, which multiplies the score by at least $e^{-L}$. For given $(b,L)$ and $0\lt u\lt 1$ put

$$
A(u)=\frac{1-u}{u}\bigl(L+\log P+w\log(1-u)\bigr).
$$

The criterion (3.1) of Section 3 for the pair $(L,\mu)$ with $\mu=e^{-b}$ consists of the following two strict inequalities:

$$
\begin{align}&L+\log P+w\log(1-\mu)\gt 0, \tag{4.1}\\ &Pe^{A(u)}+(1-P)e^{-PA(u)/(1-P)}\gt (\mu/u)^w\qquad(0\lt u\le\mu). \tag{4.2}\end{align}
$$

In Section 5 the cost of a step is a weighted average of finitely many pairs, and the weights change along the path. We therefore need (4.1) and (4.2) for all convex combinations of these pairs. Lemma 3.3 provides one score for every compact set of pairs that satisfy the criterion, and the set of these combinations is compact. We also give a margin that does not depend on the combination.

For $0\lt v\lt 1$ put

$$
q=P+v(1-P),\qquad D(v)=q\log\frac qP+(1-q)\log(1-v).
$$

Since $1-q=(1-P)(1-v)$, the number $D(v)$ is the relative entropy of a Bernoulli variable with mean $q$ with respect to one with mean $P$. We extend $D$ continuously by $D(0)=0$.

**Lemma 4.1.** Let $(b_i,L_i)$, $1\le i\le N$, be pairs with $b_i,L_i\gt 0$. Suppose that for each $i$ there are $v_i,U_i\in(0,1)$ with

$$
b_i\gt \frac{D(v_i)}w-\log U_i-(1-v_i)(1-U_i),\qquad L_i\gt -\log P-w\log(1-U_i)+\frac{w(1-v_i)U_i}{v_i}. \tag{4.3}
$$

Let $\mathcal H$ be the convex hull of the pairs $(b_i,L_i)$. Then there are $\delta,\kappa\gt 0$ such that every $(b,L)\in\mathcal H$ satisfies, with $\mu=e^{-b}$,

$$
\begin{align}&L+\log P+w\log(1-\mu)\ge\delta, \tag{4.4}\\ &\log\Bigl(Pe^{A(u)}+(1-P)e^{-PA(u)/(1-P)}\Bigr)-w\log\frac\mu u\ge\frac\kappa u\qquad(0\lt u\le\mu). \tag{4.5}\end{align}
$$

In particular (4.1) and (4.2) hold on all of $\mathcal H$.

Condition (4.3) is the condition (5.1) that is checked for every row of a menu. The proof defines a strictly convex function $J_\ast$ such that (4.3) implies $L_i\gt J_\ast (b_i)$, and such that $L\gt J_\ast (b)$ implies (4.1) and (4.2). We do not claim that the inequality $L\gt J_\ast (b)$ is necessary for (4.1) and (4.2).

### 4.1. A sufficient condition with one auxiliary variable

We first record the properties of $D$ that we use. Differentiation gives, for $0\lt v\lt 1$,

$$
D'(v)=(1-P)\log\frac{q}{P(1-v)},\qquad D''(v)=(1-P)\Bigl(\frac{1-P}{q}+\frac1{1-v}\Bigr)\gt 0 .
$$

As $v\to0$ both $D(v)$ and $D'(v)$ tend to $0$. Hence $D$ is positive, strictly increasing and strictly convex on $(0,1)$. As $v\to1$ we have $D(v)\to-\log P$ and $D'(v)\to\infty$.

Jensen's inequality for the logarithm, with weights $q$ and $1-q$, gives for every real $A$

$$
\begin{align}\log\Bigl(Pe^{A}+(1-P)e^{-PA/(1-P)}\Bigr) &\ge q\log\frac{Pe^A}{q}+(1-q)\log\frac{(1-P)e^{-PA/(1-P)}}{1-q}\\ &=vA-D(v). \tag{4.6}\end{align}
$$

Here the coefficient of $A$ is $q-P(1-v)=v$, and the constant term is $-D(v)$ because $(1-P)/(1-q)=1/(1-v)$.

For $0\lt u,v\lt 1$ and $b\gt 0$ define

$$
\Psi(u;b,v)=-\log P-w\log(1-u)+\frac{u}{v(1-u)}\bigl(D(v)-wb-w\log u\bigr),\qquad J(b,v)=\sup_{0\lt u\lt 1}\Psi(u;b,v).
$$

Let $\mu=e^{-b}$, so that $w\log(\mu/u)=-wb-w\log u$. The definition of $A(u)$ then gives the identity

$$
vA(u)-D(v)-w\log\frac\mu u=\frac{v(1-u)}{u}\bigl(L-\Psi(u;b,v)\bigr). \tag{4.7}
$$

At $u=\mu$ the bracket in the definition of $\Psi$ equals $D(v)$. Since $D(v)\ge0$, this gives

$$
L+\log P+w\log(1-\mu)=L-\Psi(\mu;b,v)+\frac{\mu D(v)}{v(1-\mu)}\ge L-J(b,v). \tag{4.8}
$$

By (4.6), (4.7) and (4.8), both (4.1) and (4.2) hold as soon as $L\gt J(b,v)$ for some $v\in(0,1)$. This $v$ may depend on $(b,L)$, but not on $u$.

Next we compute $J(b,v)$ when $D(v)\lt wb$. Differentiation in $u$ gives

$$
\frac{\partial\Psi}{\partial u}=\frac{w}{v(1-u)^2}\thinspace F(u;b,v),\qquad F(u;b,v)=\frac{D(v)}w-b-\log u-(1-v)(1-u). \tag{4.9}
$$

We have $\partial F/\partial u=-1/u+1-v\lt 0$. Moreover $F\to\infty$ as $u\to0$, and $F\to D(v)/w-b\lt 0$ as $u\to1$. Hence $F$ has a unique zero $u=u(b,v)$ in $(0,1)$, and $\Psi$ attains its maximum there. At the zero, $D(v)-wb-w\log u=w(1-v)(1-u)$. Substituting this into $\Psi$ gives

$$
J(b,v)=-\log P-w\log(1-u)+\frac{w(1-v)u}{v},\qquad u=u(b,v). \tag{4.10}
$$

We now show that a pair $(b_i,L_i)$ with (4.3) satisfies

$$
D(v_i)\lt wb_i\qquad\text{and}\qquad L_i\gt J(b_i,v_i). \tag{4.11}
$$

Since $-\log U_i\gt 1-U_i\gt (1-v_i)(1-U_i)$, the first inequality of (4.3) implies $b_i\gt D(v_i)/w$. The same inequality says that $F(U_i;b_i,v_i)\lt 0$, so $u(b_i,v_i)\lt U_i$. The right side of (4.10), considered as a function of $u$ for fixed $v$, is strictly increasing. Hence the second inequality of (4.3) gives $L_i\gt J(b_i,v_i)$.

### 4.2. The optimized threshold

For $b\gt 0$ let

$$
J_\ast (b)=\inf\lbrace J(b,v):0\lt v\lt 1,\enspace D(v)\lt wb\rbrace .
$$

Since $D$ is continuous and strictly increasing with $D(0)=0$, the admissible $v$ form an interval $(0,\bar v)$ with $0\lt \bar v\le1$. We show that the infimum is attained at exactly one point $v(b)$, and that $J_\ast$ is strictly convex.

Since $\partial F/\partial u\lt 0$, the implicit function theorem shows that $u(b,v)$ is smooth on the open set where $b\gt 0$, $0\lt v\lt 1$ and $D(v)\lt wb$. Differentiating $F(u;b,v)=0$ gives

$$
\frac{\partial u}{\partial v}=\frac{D'(v)/w+1-u}{1/u-1+v}\gt 0,\qquad \frac{\partial u}{\partial b}=-\frac{1}{1/u-1+v}\lt 0 . \tag{4.12}
$$

Because $\partial\Psi/\partial u=0$ at $u=u(b,v)$, the partial derivatives of $J$ are those of $\Psi$ with $u$ held fixed. For the derivative in $v$ we use again $D(v)-wb-w\log u=w(1-v)(1-u)$ and obtain

$$
\frac{\partial J}{\partial v}=\frac{u}{(1-u)v^2}\thinspace G(b,v),\qquad G(b,v)=vD'(v)-w(1-v)(1-u(b,v)). \tag{4.13}
$$

The derivative in $b$ is

$$
\frac{\partial J}{\partial b}=-\frac{wu}{v(1-u)} . \tag{4.14}
$$

*Existence and uniqueness of the minimizer.* Fix $b$. By (4.12),

$$
\frac{\partial G}{\partial v}=D'(v)+vD''(v)+w(1-u)+w(1-v)\frac{\partial u}{\partial v}\gt 0 .
$$

So $G(b,\cdot)$ is strictly increasing on $(0,\bar v)$. We determine its sign near the two ends.

The equation $F(u;b,v)=0$ gives $-\log u\lt b+1$, so $u(b,v)\gt e^{-b-1}$. As $v\to0$, the number $u(b,v)$ therefore decreases to the solution $u_0\in(0,1)$ of $-\log u_0-(1-u_0)=b$. Since $vD'(v)\to0$, we get $G(b,v)\to-w(1-u_0)\lt 0$.

At the upper end we distinguish two cases according to the value $D(1-)=-\log P$. Suppose first that $wb\lt -\log P$. Then $\bar v\lt 1$ and $D(\bar v)=wb$. As $v\to\bar v$, the increasing function $u(b,v)$ tends to a solution $u\in(0,1]$ of $-\log u=(1-\bar v)(1-u)$. Since $-\log u\gt 1-u$ for $0\lt u\lt 1$, this solution is $u=1$. Hence $G(b,v)\to\bar vD'(\bar v)\gt 0$. Suppose next that $wb\ge-\log P$. Then $\bar v=1$, and $G(b,v)\ge vD'(v)-w\to\infty$ as $v\to1$. In this case $u(b,v)$ tends to $P^{-1/w}e^{-b}$, which is $1$ if $wb=-\log P$ and less than $1$ otherwise, but we do not need this.

Therefore $G(b,\cdot)$ has a unique zero $v(b)$ in $(0,\bar v)$. By (4.13) the function $J(b,\cdot)$ is strictly decreasing before $v(b)$ and strictly increasing after it. Thus $J_\ast (b)=J(b,v(b))$, and $v(b)$ is the only minimizer.

*Convexity.* Since $\partial G/\partial v\gt 0$, the implicit function theorem shows that $v(b)$ is smooth. By (4.12) we have $\partial G/\partial b=w(1-v)\thinspace \partial u/\partial b\lt 0$, so

$$
v'(b)=-\frac{\partial G/\partial b}{\partial G/\partial v}\gt 0 .
$$

Write $u(b)=u(b,v(b))$. The equation $G(b,v(b))=0$ reads

$$
1-u(b)=\frac{vD'(v)}{w(1-v)}\qquad\text{at }v=v(b).
$$

The right side is strictly increasing in $v$, and $v(b)$ is strictly increasing in $b$. Hence $u(b)$ is strictly decreasing. Since $\partial J/\partial v=0$ at $v=v(b)$, equation (4.14) gives

$$
J_\ast '(b)=-\frac{w\thinspace u(b)}{v(b)\thinspace (1-u(b))} . \tag{4.15}
$$

Both $u(b)/(1-u(b))$ and $1/v(b)$ are positive and strictly decreasing in $b$. So $J_\ast '$ is strictly increasing, and $J_\ast$ is strictly convex on $(0,\infty)$. Consequently the set

$$
\lbrace (b,L):b\gt 0,\enspace L\gt J_\ast (b)\rbrace \tag{4.16}
$$

is convex.

### 4.3. The convex hull and the uniform margin

*Proof of Lemma 4.1.* By (4.11) and the definition of $J_\ast$ we have $L_i\gt J(b_i,v_i)\ge J_\ast (b_i)$ for each $i$. So all pairs $(b_i,L_i)$ lie in the convex set (4.16), and therefore $\mathcal H$ is contained in it.

The set $\mathcal H$ is compact, and $b\gt 0$ on it. The functions $J_\ast$ and $v(\cdot)$ are continuous on $(0,\infty)$. Hence the three numbers

$$
\delta=\min_{(b,L)\in\mathcal H}\bigl(L-J_\ast (b)\bigr),\qquad v_0=\min_{(b,L)\in\mathcal H}v(b),\qquad \mu_1=\max_{(b,L)\in\mathcal H}e^{-b}
$$

exist, and $\delta\gt 0$, $v_0\gt 0$, $\mu_1\lt 1$. Put $\kappa=v_0(1-\mu_1)\delta$.

Let $(b,L)\in\mathcal H$, $\mu=e^{-b}$ and $v=v(b)$. Then $J(b,v)=J_\ast (b)\le L-\delta$, so (4.4) follows from (4.8). For $0\lt u\le\mu$ we have $\Psi(u;b,v)\le J_\ast (b)$. By (4.6) and (4.7) the left side of (4.5) is at least

$$
vA(u)-D(v)-w\log\frac\mu u=\frac{v(1-u)}u\bigl(L-\Psi(u;b,v)\bigr)\ge\frac{v_0(1-\mu_1)\delta}{u}=\frac\kappa u .
$$

This proves (4.5). The right sides of (4.4) and (4.5) are positive, so (4.1) and (4.2) hold. ∎

The bounds (4.4) and (4.5) are uniform on $\mathcal H$, also near $u=0$, where the range $0\lt u\le\mu$ is not compact. Lemma 3.3 needs less, namely a compact set of pairs that satisfy (3.1). Let $Q$ be the set of all pairs $(L,e^{-b})$ with $(b,L)\in\mathcal H$. It is compact, and by Lemma 4.1 all its elements satisfy (3.1). So Lemma 3.3 applies to $Q$. Hence one choice of the parameters of the score serves every point of $\mathcal H$, and the score does not change when the costs change along a path. The score still depends on $P$ and $w$. In the application there are finitely many cells, each with its own numbers $P,w$ and its own finite menu, and Lemma 4.1 is applied to each cell separately.

## 5. One stopping tree with changing costs

This section contains the counting argument. We fix a pair of clique orders $k\ge\ell$ and a colouring with sufficiently large red density. We run one random process, whose cost at each step depends on the colours seen so far. The same process is then analysed twice, once if it tends to finish a blue clique and once otherwise. The result is Proposition 5.1.

### 5.1. Cells, menus and path conditions

Throughout, $g,r$ are the functions of Section 2. We use the following properties. Both are positive, continuous and piecewise polynomial on $[0,1]$, $g$ is continuously differentiable, and $h=g'\gt 0$. Put $h_{\max}=\max_{[0,1]}h$. For $0\le y\le1$, where the derivative exists, and for $0\le t\le x\le1$ let

$$
q(y)=r'(y)-y\thinspace h(y),\qquad \Delta(t)=\Delta_x(t)=g(x)-g(x-t).
$$

Thus $\Delta(0)=0$, and $\Delta$ is nonnegative and nondecreasing.

A *cell* is a closed interval in $(0,1]$ of values $x$ together with numbers $P\in(0,1)$ and $w\gt 0$ and a finite *menu* of rows $(b_i,L_i,v_i,U_i)$, $1\le i\le N$. For each row we require $b_i,L_i\gt 0$ and $0\lt v_i,U_i\lt 1$. With

$$
D(v)=\pi\log\frac{\pi}{P}+(1-\pi)\log(1-v),\qquad \pi=P+v(1-P),
$$

as in Section 4, where $\pi$ is called $q$, we also require, for every row $(b,L,v,U)$, the score condition

$$
b\gt \frac{D(v)}w-\log U-(1-v)(1-U),\qquad L\gt -\log P-w\log(1-U)+\frac{w(1-v)U}{v}. \tag{5.1}
$$

If several menus are given for one cell, we take their union. Let $\mathcal H$ be the convex hull of the pairs $(b_i,L_i)$. A point $(b,L)$ of $\mathcal H$ is called a *price*. A blue step made at this price is charged $b$, and a red step is charged $L/w$. The charge of a step is an upper bound for the decrease of the logarithm of the score in this step, divided by $w$. There are finitely many cells. Let $M_0$ be a common upper bound for all charges, that is, for $b$ and $L/w$ over the menus of all cells.

A *schedule* on $[0,S]$ is a function $(b,L)\colon[0,S]\to\mathcal H$. Its argument is the *red time* $m/k$, where $m$ is the number of red steps made so far. We say that its variation is at most $V$ if the total variations of $b$ and of $L/w$ on $[0,S]$ add up to at most $V$. Since $w$ takes finitely many positive values, a uniform bound for the variations of $b$ and $L$ gives a uniform bound of this kind.

Two path conditions are imposed at a point $x$ of a cell. The first concerns one continuous schedule $(b_B,L_B)$ on $[0,x]$. Put

$$
Z(t)=\frac1w\Bigl(\int_0^tL_B(v)\thinspace \mathrm d v-\Delta(t)\Bigr).
$$

The blue path condition is

$$
\int_0^1\max_{0\le t\le x}\bigl\lbrace Z(t)+s\thinspace b_B(t)\bigr\rbrace \thinspace \mathrm d s\enspace \le\enspace g(x). \tag{5.2}
$$

The second concerns a family of schedules, one for each $T\in(0,x]$. The schedule $(b_T,L_T)$ is continuous on $[0,T]$, and there are numbers $C_T,K_T\gt 0$ with

$$
(T-t)\thinspace b_T(t)\le T\thinspace C_T\quad(0\le t\le T),\qquad \int_0^T(T-t)L_T(t)\thinspace \mathrm d t\le T^2K_T . \tag{5.3}
$$

The red path condition is that, for every $T\in(0,x]$,

$$
\int_{x-T}^x\Bigl\lbrace q(y)+\Bigl(1+\frac1w\Bigr)\bigl(g(x)-g(y)\bigr)\Bigr\rbrace \thinspace \mathrm d y\enspace \ge\enspace T\thinspace C_T+\frac{T^2K_T}{w}. \tag{5.4}
$$

We say that *the path conditions hold on a cell* if such schedules exist for every $x$ in the cell, and if there is one number $V$ that bounds the variation of all of them, for all $x$ and $T$. In Section 6 the schedules run along fixed polygons with vertices in the menu, and this gives the uniform bound $V$.

### 5.2. The statement

As in Section 2, for a colouring of $K_n$ let $D_R(j)$ and $D_B(j)$ be the numbers of ordered red and blue $j$-cliques with distinct vertices, divided by $n^j$. Let $\varepsilon\gt 0$ and $B\ge0$, and put

$$
E(k,j)=\varepsilon(k+j)^2+B(k+j)\qquad(0\le j\le k).
$$

For $1\le j\le k$ consider the following disjunction, which is (2.2) for the pair $(k,j)$:

$$
D_B(k)\ge e^{-k^2g(j/k)-E(k,j)}\qquad\text{or}\qquad D_R(j)\ge e^{-k^2r(j/k)-E(k,j)} . \tag{5.5}
$$

**Proposition 5.1.** Suppose that every menu row satisfies (5.1) and that the path conditions hold on each of the finitely many cells. For every $\varepsilon\gt 0$ there is $k_0$, depending only on $\varepsilon$, $g$, $r$ and the data of the cells, including $V$, with the following property. Let $k\ge k_0$ and $1\le\ell\le k$ be integers such that $x=\ell/k$ lies in a cell with parameters $P,w$, and let $B\ge0$. Assume that for each $m$ with $1\le m\lt \ell$ the disjunction (5.5) with $j=\ell-m$ holds for all colourings of all sufficiently large complete graphs. Then, for all sufficiently large $n$, every colouring of $K_n$ in which at least a proportion $P$ of the edges is red satisfies (5.5) with $j=\ell$.

The order of the choices is as follows. The cells, the parameters of the score and $\varepsilon$ are fixed first, then $k$ and $\ell$, and then $n$. The number $k_0$ does not depend on $B$, on $\ell$ or on the colouring. The lower bound for $n$ may depend on $k$, $\ell$, $B$ and $\varepsilon$.

### 5.3. What we use about the score

Lemma 4.1 shows that all prices in $\mathcal H$ are admissible in Lemma 3.3, with one score for the whole cell. We record the consequences that are needed. For each cell we fix one such score. It gives a real number $\tau\gt 1$, a number $c$ with $0\lt c\lt P$ and a nonnegative function $\Phi(X,Y)$ of pairs of disjoint vertex sets, which is zero if $X$ or $Y$ is empty. For nonempty $X,Y$ we have

$$
(d_R(X,Y)-c)_+^\tau\thinspace \lvert X\rvert^w\lvert Y\rvert\enspace \le\enspace \Phi(X,Y)\enspace \le\enspace \lvert X\rvert^w\lvert Y\rvert , \tag{5.6}
$$

where $d_R(X,Y)$ is the red density between $X$ and $Y$. A pair of positive score is *maximal* if no pair $(X',Y')$ with $X'\subseteq X$ and $Y'\subseteq Y$ has a larger score. By *reducing* a pair we mean the following. Given a pair of positive score, pass to a pair contained in it with the largest possible score, choose optimal weights in the definition of the score, and delete the vertices of $X$ of weight zero. The reduced pair is maximal, and its score is at least the score of the original pair. The remaining vertices of $X$ are called *retained rows*. If $(X,Y)$ is reduced and $\Phi(X,Y)\ge\lvert Y\rvert\tau^{3w}\gt 0$, then for every price $(b,L)\in\mathcal H$ and *every* retained row $v\in X$ at least one of the following steps is permitted.

- The red step replaces $(X,Y)$ by $(X\cap N_R(v),Y\cap N_R(v))$, and the new score is at least $e^{-L}\Phi(X,Y)$.

- The blue step replaces $(X,Y)$ by $(X\cap N_B(v),Y)$, and the new score is at least $e^{-wb}\Phi(X,Y)$.

Here $N_R(v)$ and $N_B(v)$ are the red and blue neighbourhoods, which do not contain $v$. By the upper bound in (5.6) the number of retained rows satisfies

$$
\lvert X\rvert\enspace \ge\enspace \bigl(\Phi(X,Y)/\lvert Y\rvert\bigr)^{1/w}. \tag{5.7}
$$

Finally put

$$
c_0=\min\bigl\lbrace (P-c)^\tau\thinspace 3^{-1-w}\bigr\rbrace ,
$$

where the minimum is over the cells. Then $0\lt c_0\lt 1$.

### 5.4. Choosing the costs

The price of each step is a weighted average of the menu, and it is computed from the colours of the earlier steps. Let

$$
d=\lceil\sqrt k\thinspace \rceil,\qquad \eta=d^{-1/2}.
$$

Divide the sequence of steps into consecutive blocks of $d$ steps. The last block may be shorter. At the start of each block give weight $1$ to each of the $N$ menu rows. Before each step let the price be the average of the pairs $(b_i,L_i)$ with respect to the current weights, normalised to have sum one. After the colour of the step is seen, multiply the weight of row $i$ by $e^{-\eta a_i}$, where $a_i=b_i$ if the step was blue and $a_i=L_i/w$ if it was red.

The price is a point of $\mathcal H$. It is fixed before the pivot and its colour are known, and it is a function of the earlier colours only. This is the multiplicative weights method [2], restarted at the beginning of each block. The next lemma compares it with every schedule that has values in $\mathcal H$ and bounded variation as a function of red time.

**Lemma 5.2.** Consider any sequence of at most $2k$ colours and use the rule above. Let $f$ be a schedule on $[0,S]$, $S\ge0$, with variation at most $V$. Consider an initial segment of the sequence such that before each of its steps the red time is at most $S$. Then the total charge paid on this segment exceeds by at most

$$
\Bigl(1+\frac{2k}d\Bigr)\Bigl(\log N+\frac{M_0^2}2\Bigr)\sqrt d+dV\enspace \le\enspace e_k:=\bigl(4\log N+2M_0^2+2V\bigr)k^{3/4}
$$

the total charge that results when each step is priced at the value of $f$ at the red time before that step.

The inequality holds for each colour sequence separately, and the bound $e_k$ does not depend on the sequence, the segment, $S$ or $f$. Hence $f$ may be chosen after the whole sequence is known, and several schedules may be compared with the same sequence. We compare only with schedules that are functions of red time. The rule itself never uses $f$.

*Proof.* Consider the first $s\le d$ steps of one block. Let $a_{i,u}$ be the charge of row $i$ for the colour of the $u\text{th}$ of these steps, and let $\bar a_u$ be the weighted average of the numbers $a_{i,u}$ over $i$ with respect to the weights before this step. Since the charge is linear in the price, $\bar a_u$ is the charge that is paid. We have $e^{-z}\le1-z+z^2/2$ for $z\ge0$ and $\log z\le z-1$ for $z\gt 0$. Hence the logarithm of the sum of the weights changes in step $u$ by at most $-\eta\bar a_u+\eta^2M_0^2/2$. At the start the sum is $N$. After $s$ steps it is at least the weight $\exp(-\eta\sum_{u\le s}a_{i,u})$ of row $i$. Therefore, for every $i$,

$$
\sum_{u\le s}\bar a_u\enspace \le\enspace \sum_{u\le s}a_{i,u}+\frac{\log N}\eta+\frac{s\eta M_0^2}2 \enspace \le\enspace \sum_{u\le s}a_{i,u}+\Bigl(\log N+\frac{M_0^2}2\Bigr)\sqrt d .
$$

Taking convex combinations over $i$ gives the same bound for the charges at any fixed price in $\mathcal H$.

Apply this in each block to the value of $f$ at the red time at the start of the block. For each step of the block, the charge at this value differs from the charge at the value of $f$ at the red time before the step by at most the variation of $b$ or $L/w$ over the interval of red times that occur in the block. So the change of comparison costs at most $d$ times the variation over this interval. Red time never decreases, and hence the intervals of different blocks have at most endpoints in common. The sum over the blocks is at most $dV$. There are at most $1+2k/d$ blocks, and this gives the first bound.

For the second bound note that $\sqrt k\le d\le2\sqrt k$. So $\sqrt d+2k/\sqrt d\le(\sqrt2+2)k^{3/4}\le4k^{3/4}$ and $dV\le2Vk^{3/4}$. ∎

### 5.5. The random process

Let $x=\ell/k$ lie in the cell that is used, and let a colouring of $K_n$, $n\ge2$, have red density at least $P$. Choose a partition of the vertex set into two parts whose sizes differ by at most one, uniformly at random. Every edge joins the two parts with the same probability, and the number of pairs between the parts is fixed. So the expected red density between the parts equals the red density of the colouring. Fix a partition $(X,Y)$ with $d_R(X,Y)\ge P$. Both parts have at least $n/3$ vertices, and (5.6) gives $\Phi(X,Y)\ge c_0n^{1+w}$. Reduce this pair.

At any time let $(X,Y)$ denote the current reduced pair, and let $m$ and $j$ be the numbers of red and blue steps made so far. Test the following rules in this order, and stop if one of them applies.

- (S1) $j=k$.

- (S2) $m=\ell$.

- (S3) $1\le m\lt \ell$ and $\lvert Y\rvert\ge n\thinspace e^{-k\Delta(m/k)}$.

If no rule applies, choose a retained row $v\in X$ uniformly at random. We call $v$ the *pivot* of this step. Make a red or blue step for $v$ that is permitted at the current price, reduce the new pair, and test the rules again.

All other choices are made by fixed rules. For example, if both colours are permitted we choose red. Among finitely many sets we choose the first in a fixed order. Among the optimal weights, which form a nonempty compact set, we choose the lexicographically smallest vector. So the current pair, the retained rows and the colour of the step belonging to each row are determined by the colouring and by the earlier pivots. The only random element is the choice of the pivot.

A *word* is a finite sequence of colours. For a word $\sigma$ let $m(\sigma)$ be the number of its red letters. Let $A(\sigma)$ be the total charge that the rule of Section 5.4 pays along $\sigma$. It is a function of $\sigma$ alone. Define

$$
\varrho(\sigma)=c_0^{1/w}\thinspace n\thinspace \exp\Bigl(-A(\sigma)+\frac kw\thinspace \Delta\Bigl(\frac{m(\sigma)}k\Bigr)\Bigr) \tag{5.8}
$$

whenever $m(\sigma)\le\ell$.

**Lemma 5.3.** For all $n$ that are sufficiently large in terms of $k$ and $\ell$ the process is well defined and has the following properties.

- (a) It stops after at most $k+\ell-1$ steps.

- (b) At every time, if $\sigma$ is the word of the colours so far, then $\Phi(X,Y)\ge c_0n^{1+w}e^{-wA(\sigma)}$ and $\lvert Y\rvert\ge c_0\thinspace n\thinspace e^{-2kwM_0}$.

- (c) At every time at which the process does not stop, $\lvert Y\rvert\le n\thinspace e^{-k\Delta(m/k)}$, and there are at least $\varrho(\sigma)$ retained rows.

- (d) The pivots are distinct and lie outside the final set $Y$. The blue pivots form a blue clique. The red pivots form a red clique, and all edges between them and the final set $Y$ are red.

- (e) At most one of the conditions (S1), (S2), (S3) holds at any time. If the process stops by (S2) or (S3), then its last step is red.

*Proof.* Before each step we have $j\le k-1$ and $m\le\ell-1$, and each step raises $j$ or $m$ by one. This proves (a). In particular there are at most $2k$ steps, and $A(\sigma)\le2kM_0$ at every time.

At the start $\Phi(X,Y)\ge c_0n^{1+w}$. A step with charge $a$ multiplies the score by at least $e^{-wa}$, and reductions do not lower it. This proves the first part of (b). By (5.6) and $\lvert X\rvert\le n$ we get $\lvert Y\rvert\ge\Phi(X,Y)n^{-w}\ge c_0ne^{-wA(\sigma)}$, which gives the second part.

Suppose that the process does not stop at some time. If $m\ge1$, then (S3) fails, so $\lvert Y\rvert\lt ne^{-k\Delta(m/k)}$. If $m=0$, then $\Delta(0)=0$ and the bound $\lvert Y\rvert\le n$ is trivial. By (5.7) and (b) the number of retained rows is at least

$$
\Bigl(\frac{\Phi(X,Y)}{\lvert Y\rvert}\Bigr)^{1/w}\enspace \ge\enspace \Bigl(\frac{c_0n^{1+w}e^{-wA(\sigma)}}{n\thinspace e^{-k\Delta(m/k)}}\Bigr)^{1/w}=\varrho(\sigma).
$$

This proves (c). Moreover $\Delta\ge0$ and $A(\sigma)\le2kM_0$, so $\varrho(\sigma)\ge c_0^{1/w}ne^{-2kM_0}$. For $n$ sufficiently large this is at least $\tau^3$, and then $\Phi(X,Y)\ge\lvert Y\rvert\tau^{3w}\gt 0$. This is the hypothesis under which each retained row has a permitted step. So the process is well defined.

All later sets $X$ and $Y$ are subsets of the present ones, and $X$ and $Y$ are disjoint. A pivot lies in $X$ and is not in the next set $X$, because it is not its own neighbour. So the pivots are distinct and none of them lies in $Y$. After a blue step the new set $X$ lies in the blue neighbourhood of the pivot, so all later pivots are joined to it in blue. After a red step the new sets $X$ and $Y$ lie in its red neighbourhood. This proves (d).

It remains to prove (e). At the start $j=m=0$ and no condition holds. Consider a time after a step. Before the step we had $j\lt k$ and $m\lt \ell$, and (S3) failed. If the step was red, then $j\lt k$ still holds, so (S1) fails, while (S2) and (S3) exclude each other by their conditions on $m$. If the step was blue, then $m\lt \ell$ is unchanged, so (S2) fails. In this case (S3) also fails. For $m=0$ this is clear. For $m\ge1$ we had $\lvert Y\rvert\lt ne^{-k\Delta(m/k)}$ before the step, the right side is unchanged, and $Y$ has not become larger. Hence after a blue step only (S1) can hold. ∎

By (e) the order in which the rules are tested does not matter, and the three ways of stopping are disjoint events that together have probability one.

### 5.6. The probability of a prescribed tuple

**Lemma 5.4.** Let $n$ be as in Lemma 5.3. Let $\sigma=\sigma_1\cdots\sigma_{N'}$ be a word with $N'$ letters, at most $\ell$ of them red, let $I\subseteq\lbrace 1,\dots,N'\rbrace$, and let $z_i$, $i\in I$, be vertices. The probability that the process stops with word $\sigma$ and that its $i\text{th}$ pivot is $z_i$ for all $i\in I$ is at most

$$
\prod_{i\in I}\frac1{\varrho(\sigma_1\cdots\sigma_{i-1})}.
$$

This is a bound for the joint probability of the word and the pivots. It is not claimed for the conditional probability given the word.

*Proof.* We may assume that $\sigma$ is the word of a possible run. For $0\le i\le N'$ let $G_i$ be the event that the process makes at least $i$ steps, that the first $i$ colours are $\sigma_1,\dots,\sigma_i$, and that the pivots at the positions of $I$ up to $i$ are the prescribed ones. Fix a history of $i-1$ steps that belongs to $G_{i-1}$. If the process stops there, then $G_i$ has conditional probability zero. Otherwise the current pair and the colour belonging to each retained row are determined by the history, and only the uniform choice of the row is random. If $i\in I$, then at most one row is equal to $z_i$. By Lemma 5.3(c) the conditional probability of $G_i$ is at most $1/\varrho(\sigma_1\cdots\sigma_{i-1})$. This number is the same for all histories in $G_{i-1}$, because $\varrho$ depends on the colours only. If $i\notin I$, we bound the conditional probability by one. Summing over the histories gives ${\mathbb P}(G_i)\le{\mathbb P}(G_{i-1})/\varrho(\sigma_1\cdots\sigma_{i-1})$ for $i\in I$ and ${\mathbb P}(G_i)\le{\mathbb P}(G_{i-1})$ for $i\notin I$. The claim follows by induction on $i$. ∎

For a word $\sigma$ and a position $i$ define the *loss* at $i$ by

$$
\lambda_i=A(\sigma_1\cdots\sigma_{i-1})-\frac kw\Delta\Bigl(\frac{m(\sigma_1\cdots\sigma_{i-1})}k\Bigr), \qquad\text{so that}\qquad \frac1{\varrho(\sigma_1\cdots\sigma_{i-1})}=c_0^{-1/w}n^{-1}e^{\lambda_i}. \tag{5.9}
$$

The number of red steps and the charge are taken before the step $i$.

Let $I$ be the set of positions of one colour in $\sigma$, and suppose that the process stops with word $\sigma$ with probability at least $\theta$. Consider the tuples $(z_i)_{i\in I}$ of pivots at the positions of $I$ that occur in runs with the word $\sigma$. Summing Lemma 5.4 over them, we see that their number is at least

$$
\theta\thinspace c_0^{\lvert I\rvert/w}\thinspace n^{\lvert I\rvert}\exp\Bigl(-\sum_{i\in I}\lambda_i\Bigr). \tag{5.10}
$$

### 5.7. The blue estimate

**Lemma 5.5.** Assume (5.2). There is a constant $C_1$, depending only on $g$ and the data of the cells, such that the following holds for $n$ as in Lemma 5.3. If the process stops by (S1) with probability at least $1/2$, then

$$
D_B(k)\ge\exp\bigl(-k^2g(x)-C_1k^{7/4}\bigr).
$$

*Proof.* A word that ends by (S1) has $k$ blue letters, the last letter is blue, and there are at most $\ell-1$ red letters. The number of such words is at most

$$
\sum_{m=0}^{\ell-1}\binom{k-1+m}{m}=\binom{k+\ell-1}{k}\le2^{2k-1}.
$$

So the process stops with some such word $\sigma$ with probability at least $2^{-2k}$. Fix $\sigma$. Number its blue letters by $i=1,\dots,k$, and let $t_i$ be the red time before the $i\text{th}$ blue step, that is, the number of earlier red steps divided by $k$. Then $0\le t_i\le(\ell-1)/k\lt x$.

Let $A_i$ be the total charge before the $i\text{th}$ blue step. Apply Lemma 5.2 with the schedule $(b_B,L_B)$ on $[0,x]$. The earlier blue steps are those with numbers $i'\lt i$, and the earlier red steps have red times $0,1/k,\dots,t_i-1/k$. Hence

$$
A_i\le\sum_{i'\lt i}b_B(t_{i'})+\frac1w\sum_{0\le a\lt kt_i}L_B(a/k)+e_k .
$$

On each interval $[a/k,(a+1)/k]$ the function $L_B/w$ differs from its value at the left end by at most its variation on this interval. Therefore

$$
\frac1w\sum_{0\le a\lt kt_i}L_B(a/k)\le\frac kw\int_0^{t_i}L_B(v)\thinspace \mathrm d v+V .
$$

By the definition of $Z$ the loss at the $i\text{th}$ blue step is at most $\sum_{i'\lt i}b_B(t_{i'})+kZ(t_i)+V+e_k$. In the sum over $i$ the term $b_B(t_{i'})$ occurs once for each of the $k-i'$ later blue steps. So the sum of the losses at the blue positions is at most

$$
k\sum_{i=1}^k\Bigl\lbrace Z(t_i)+\Bigl(1-\frac ik\Bigr)b_B(t_i)\Bigr\rbrace +k(V+e_k).
$$

Put $f(s)=\max_{0\le t\le x}\lbrace Z(t)+s\thinspace b_B(t)\rbrace$. Each term in braces is at most $f(1-i/k)$. Since $b_B\gt 0$, the function $f$ is nondecreasing, and (5.2) gives

$$
k\sum_{i=1}^kf\Bigl(1-\frac ik\Bigr)=k\sum_{u=0}^{k-1}f\Bigl(\frac uk\Bigr)\le k^2\int_0^1f(s)\thinspace \mathrm d s\le k^2g(x).
$$

By Lemma 5.3(d) the tuples of blue pivots are ordered blue $k$-cliques. By (5.10) with $\theta=2^{-2k}$ their number is at least

$$
n^k\exp\Bigl(-k^2g(x)-k(V+e_k)-2k\log2-\frac kw\log\frac1{c_0}\Bigr).
$$

Since $e_k$ is a constant times $k^{3/4}$ and there are finitely many values of $w$, the error terms are at most $C_1k^{7/4}$. ∎

### 5.8. The red estimate

**Lemma 5.6.** Assume (5.3) and (5.4). There is a constant $C_2$, depending only on $g$ and the data of the cells, such that the following holds for all $k\ge2$, all $\varepsilon\gt 0$ and $B\ge0$, and all sufficiently large $n$. Assume that for each $m$ with $1\le m\lt \ell$ the disjunction (5.5) with $j=\ell-m$ holds for all colourings of all sufficiently large complete graphs. If the process stops by (S2) or (S3) with probability at least $1/2$, then either

$$
D_B(k)\ge\exp\bigl(-k^2g(x)-E(k,\ell)\bigr),
$$

or there is an $m$ with $1\le m\le\ell$ such that

$$
D_R(\ell)\ge\exp\bigl(-k^2r(x)-E(k,\ell-m)-C_2m\thinspace k^{3/4}\bigr).
$$

*Proof.* *Induction in the final set $Y$.* Consider a run that stops by (S3) with $m$ red steps, $1\le m\lt \ell$, and put $T=m/k$. The final set satisfies $\lvert Y\rvert\ge ne^{-k\Delta(T)}$. By Lemma 5.3(b) its size tends to infinity with $n$, for fixed $k$ and $\ell$. So for $n$ sufficiently large the disjunction with $j=\ell-m$ holds for the colouring of the edges inside $Y$. Here $j/k=x-T$. If its first alternative holds, then the number of ordered blue $k$-cliques in $Y$ is at least

$$
\lvert Y\rvert^ke^{-k^2g(x-T)-E(k,\ell-m)}\ge n^k\exp\bigl(-k^2[\Delta(T)+g(x-T)]-E(k,\ell-m)\bigr).
$$

Since $\Delta(T)+g(x-T)=g(x)$ and $E(k,\ell-m)\le E(k,\ell)$, this proves the first conclusion of the lemma. We may therefore assume that the second alternative holds for every run that stops by (S3). Since $(\ell-m)k\Delta(T)=k^2(x-T)\Delta(T)$, the set $Y$ then contains at least

$$
n^{\ell-m}\exp\bigl(-k^2[(x-T)\Delta(T)+r(x-T)]-E(k,\ell-m)\bigr) \tag{5.11}
$$

ordered red $(\ell-m)$-cliques. If a run stops by (S2), then $m=\ell$ and $T=x$. In this case we count the empty clique once, and (5.11) is again a lower bound, because $r(0)\ge0$ and $E(k,0)\ge0$.

*Choice of a word.* Some $m\in\lbrace 1,\dots,\ell\rbrace$ has the property that the process stops by (S2) or (S3) with exactly $m$ red steps with probability at least $1/(2k)$. Fix it and put $T=m/k$. The word of such a run has $m$ red letters and at most $k-1$ blue letters, and by Lemma 5.3(e) its last letter is red. The number of such words is at most

$$
\sum_{j=0}^{k-1}\binom{m-1+j}{j}=\binom{k+m-1}{m}\le(2k)^m .
$$

So the process stops with some such word $\sigma$ with probability at least $(2k)^{-m-1}$. Fix $\sigma$, let $j\le k-1$ be the number of its blue letters, and let $m_i$ be the number of red letters before the $i\text{th}$ blue letter. As the last letter is red, $m_i\le m-1$.

*The losses at the red positions.* Number the red steps by $a=0,\dots,m-1$, so that $a$ is the number of earlier red steps. All red times before steps of $\sigma$ are at most $(m-1)/k\lt T$. So Lemma 5.2 applies with the schedule $(b_T,L_T)$ on $[0,T]$ to the segment before each red step. The $i\text{th}$ blue step comes before red step $a$ exactly when $m_i\le a$. Hence the loss at red step $a$ is at most

$$
\sum_{i:\thinspace m_i\le a}b_T\Bigl(\frac{m_i}k\Bigr)+\frac1w\sum_{a'\lt a}L_T\Bigl(\frac{a'}k\Bigr)-\frac kw\Delta\Bigl(\frac ak\Bigr)+e_k .
$$

We sum over $a$. The $i\text{th}$ blue step is charged at the $m-m_i$ later red steps. By (5.3) the blue terms contribute at most

$$
\sum_{i=1}^j(m-m_i)\thinspace b_T\Bigl(\frac{m_i}k\Bigr)=k\sum_{i=1}^j\Bigl(T-\frac{m_i}k\Bigr)b_T\Bigl(\frac{m_i}k\Bigr)\le jk\thinspace T\thinspace C_T\le k^2T\thinspace C_T . \tag{5.12}
$$

Red step $a'$ is charged at the $m-1-a'$ later red steps. We increase this number to $m-a'$. The function $\varphi(v)=(T-v)L_T(v)/w$ has variation at most $T(V+M_0)$ on $[0,T]$. Comparing a left sum with the integral as before, we find that the red terms contribute at most

$$
\frac1w\sum_{a'=0}^{m-1}(m-a')L_T\Bigl(\frac{a'}k\Bigr)=k\sum_{a'=0}^{m-1}\varphi\Bigl(\frac{a'}k\Bigr) \le k^2\int_0^T\varphi(v)\thinspace \mathrm d v+kT(V+M_0)\le\frac{k^2T^2K_T}w+m(V+M_0).
$$

Since $\Delta$ is nondecreasing, $\Delta(0)=0$ and $\Delta(T)\le h_{\max}T$, the size terms satisfy

$$
-\frac kw\sum_{a=0}^{m-1}\Delta\Bigl(\frac ak\Bigr)\le-\frac{k^2}w\int_0^T\Delta(v)\thinspace \mathrm d v+\frac kw\Delta(T) \le-\frac{k^2}w\int_0^T\Delta(v)\thinspace \mathrm d v+\frac{m\thinspace h_{\max}}w .
$$

Altogether the sum of the losses at the red positions is at most

$$
k^2\Bigl[T\thinspace C_T+\frac{T^2K_T}w-\frac1w\int_0^T\Delta(v)\thinspace \mathrm d v\Bigr]+m\Bigl(e_k+V+M_0+\frac{h_{\max}}w\Bigr). \tag{5.13}
$$

*Counting red cliques.* By (5.10) with $\theta=(2k)^{-m-1}$, the number of distinct $m$-tuples of red pivots that occur in runs with word $\sigma$ is at least $(2k)^{-m-1}c_0^{m/w}n^m$ times the exponential of minus (5.13). For each of these tuples keep one run that has the word $\sigma$ and this tuple of red pivots, together with its final set $Y$. Append to the tuple all ordered red $(\ell-m)$-cliques in this set $Y$. The set $Y$ satisfies (5.11), because the run has the word $\sigma$ and hence stops with $m$ red steps. By Lemma 5.3(d) the entries of the resulting $\ell$-tuples are distinct and form a red clique. Two $\ell$-tuples obtained from different $m$-tuples differ in their first $m$ entries. Hence no $\ell$-tuple is counted twice, and

$$
\begin{gathered} D_R(\ell)\ge\exp\Bigl(-k^2\Bigl[T\thinspace C_T+\frac{T^2K_T}w-\frac1w\int_0^T\Delta(v)\thinspace \mathrm d v+(x-T)\Delta(T)+r(x-T)\Bigr]\\ -E(k,\ell-m)-\mathcal E\Bigr),\end{gathered} \tag{5.14}
$$

where

$$
\mathcal E=m\Bigl(e_k+V+M_0+\frac{h_{\max}}w+\frac1w\log\frac1{c_0}\Bigr)+(m+1)\log(2k).
$$

Since $m\ge1$, we have $(m+1)\log(2k)\le2m\log(2k)$. So $\mathcal E\le C_2m\thinspace k^{3/4}$ with a constant $C_2$ that depends only on $g$ and the cells. This includes the case $m=1$.

*The main term.* The derivative of $(x-v)\Delta(v)$ is $-\Delta(v)+(x-v)h(x-v)$. Integrating from $0$ to $T$ and substituting $y=x-v$ we get

$$
(x-T)\Delta(T)=-\int_0^T\Delta(v)\thinspace \mathrm d v+\int_{x-T}^xy\thinspace h(y)\thinspace \mathrm d y .
$$

By the definition of $q$ it follows that

$$
r(x)-r(x-T)-(x-T)\Delta(T)=\int_{x-T}^xq(y)\thinspace \mathrm d y+\int_0^T\Delta(v)\thinspace \mathrm d v .
$$

The same substitution gives $\int_0^T\Delta(v)\thinspace \mathrm d v=\int_{x-T}^x(g(x)-g(y))\thinspace \mathrm d y$. Therefore the bracket in (5.14) is equal to

$$
r(x)+T\thinspace C_T+\frac{T^2K_T}w-\int_{x-T}^x\Bigl\lbrace q(y)+\Bigl(1+\frac1w\Bigr)\bigl(g(x)-g(y)\bigr)\Bigr\rbrace \thinspace \mathrm d y ,
$$

and by (5.4) this is at most $r(x)$. This proves the second conclusion. ∎

**Remark 5.7.** The factor $m$ in the error term $C_2m\thinspace k^{3/4}$ matters when $m$ is small. We do not assume any slack in (5.4), so the error has to be paid by the difference between $E(k,\ell)$ and $E(k,\ell-m)$. For $m=1$ and fixed $B$ this difference is only of order $k$, and an error of order $k^{7/4}$, as in the blue estimate, would be too large. For $m=1$ the $1$-tuples of red pivots are single vertices. For different vertices the appended tuples have different first entries, so the disjointness used above holds without any condition on the sets $Y$, which may overlap.

### 5.9. Proof of Proposition 5.1

Let $C_1,C_2$ be the constants of Lemmas 5.5 and 5.6. Choose $k_0\ge2$ such that $\varepsilon k^2\ge C_1k^{7/4}$ and $2\varepsilon k\ge C_2k^{3/4}$ for all $k\ge k_0$. This choice depends only on $\varepsilon$, $g$ and the data of the cells. Let $k,\ell,B$ be as in the proposition, let $n$ be sufficiently large, and run the process. By Lemma 5.3 it stops by exactly one of the three rules.

If it stops by (S1) with probability at least $1/2$, then Lemma 5.5 and $E(k,\ell)\ge\varepsilon k^2\ge C_1k^{7/4}$ give the first alternative of (5.5) with $j=\ell$.

Otherwise it stops by (S2) or (S3) with probability at least $1/2$, and Lemma 5.6 applies. Its first conclusion is the first alternative of (5.5). If its second conclusion holds, we use

$$
E(k,\ell)-E(k,\ell-m)=\varepsilon m(2k+2\ell-m)+Bm\enspace \ge\enspace 2\varepsilon km\enspace \ge\enspace C_2m\thinspace k^{3/4},
$$

where the first inequality follows from $m\le\ell$ and $B\ge0$. Hence $D_R(\ell)\ge\exp(-k^2r(x)-E(k,\ell))$, which is the second alternative. ∎

## 6. Exact verification of the profile

This section describes the functions $g,r$ and the menus used in the proof of Theorem 1.1. It then reduces the conditions on them, which are inequalities on real intervals, to finitely many inequalities between rational numbers. The tables were found by numerical search. The search plays no role in the proof, because the inequalities below are checked for the tables as they stand.

### 6.1. The data and the statement

The data are a list of integers, distributed with the paper (Section 14). After division by $10^{12}$ they give

- $1{,}267$ knots $(X_i,H_i)$, $0\le i\le1266$, with $0=X_0\lt X_1\lt \dots\lt X_{1266}=1$,

- the number $g(0)\gt 0$, and

- $1{,}266$ numbers $q_i\ge0$, $0\le i\le1265$, one for each interval between adjacent knots.

Let $h$ be the continuous function on $[0,1]$ that is linear on each $[X_i,X_{i+1}]$ and has $h(X_i)=H_i$. Let $q$ be equal to $q_i$ on $(X_i,X_{i+1})$. The functions $g$ and $r$ are defined by

$$
g'=h,\qquad r'(x)=xh(x)+q(x)\enspace \text{ off the knots},\qquad r(1)=g(1), \tag{6.1}
$$

with the given value $g(0)$, and with $r$ continuous. We put $a=2g-xh$. Thus $g$ is continuously differentiable and piecewise quadratic, and $r$ is piecewise cubic. At an interior knot $r'$ and $q$ have two one-sided values.

The knots $X_{550}=\frac3{10}$ and $X_{1025}=\frac{169}{200}$ bound the range in which the counting argument of Section 5 is used. This range is divided into the $475$ cells $[X_i,X_{i+1}]$ with $550\le i\le1024$. The data for cell $i$, in units of $10^{-10}$ except for the indices, are

- two numbers $P$ and $w$,

- a blue menu of $61$ rows $(b,L,v,U)$,

- a red menu of $80$ rows $(b,L,v,U)$, and

- a list of indices $\alpha_0,\dots,\alpha_i$ of rows of the red menu.

The two menus of a cell use the same $P$ and $w$. The entries $L$ of each blue menu are nondecreasing. The entries $b$ of each red menu are strictly increasing. These two facts are used below and are part of the check. In the notation of Section 5 the menu of the cell is the union of the blue and the red menu. By the convex hull of a cell we mean the convex hull of the pairs $(b,L)$ from the rows of both menus.

**Proposition 6.1.** The functions $g,h,r,a$ and the menus just described have the following properties.

- (i) The numbers $g(1)$ and $r(1)$ are equal to $\gamma=763770671970521854168069/10^{24}$, and $\gamma\lt \log2.146355$. Moreover $h(1)\gt \log2$, and $g,h,r,a$ are positive on $[0,1]$.

- (ii) On $[0,1]$ we have $r'(x)\ge xh(x)$ and $2r(x)-xr'(x)\ge xa(x)$, for both one-sided derivatives at the knots.

- (iii) For $x\in[0,\frac3{10}]\cup[\frac{169}{200},1]$ we have $e^{-a(x)}+e^{-h(x)}\le1$.

- (iv) In every cell $w\gt 0$, and $0\lt P\le1-e^{-a(x)}$ for all $x$ in the cell. Every row of the two menus satisfies $b,L\gt 0$, $0\lt v,U\lt 1$ and the strict inequalities (5.1).

- (v) For every $x$ in a cell there is a continuous piecewise linear blue schedule on $[0,x]$, with values in the convex hull of the cell, that satisfies (5.2).

- (vi) For every $x$ in a cell and every $T\in(0,x]$ there is a continuous red schedule on $[0,T]$, with values in the convex hull of the cell, that satisfies (5.3) and (5.4) with some constants $C_T,K_T\gt 0$.

- (vii) The total variation of both coordinates of all these schedules, and the constants $C_T,K_T$, are bounded by one number that does not depend on the cell, on $x$ or on $T$.

At a common endpoint of two cells, or of a cell and one of the outer ranges, either rule may be used. The rest of the section proves the proposition. Statements that a particular finite list of rational inequalities holds are the computational part of the proof.

### 6.2. Conditions on the profile

The values $g(X_i)$ are rational and follow from the trapezoidal rule, which is exact for a piecewise linear $h$. Likewise

$$
\int_{X_i}^{X_{i+1}}xh(x)\thinspace \mathrm d x=\frac{X_{i+1}-X_i}6\bigl((2X_i+X_{i+1})H_i+(X_i+2X_{i+1})H_{i+1}\bigr),
$$

so the values $r(X_i)$ are rational. Exact summation gives $g(1)=\gamma$, and $r(1)=g(1)$ by definition. The inequalities $\gamma\lt \log2.146355$ and $e^{-h(1)}\lt \frac12$ are checked with the enclosures of Section 6.7.

The function $h$ is positive because all $H_i$ are positive. Hence $g$ is increasing, and it is positive because $g(0)\gt 0$. Exact summation also gives $r(0)\gt 0$. Since $r'=xh+q\ge0$ off the knots, the function $r$ is positive and nondecreasing. On an interval between adjacent knots we have

$$
a'=2h-h-xh'=h-xh',
$$

and this is constant because $h$ is linear there. So $a$ is affine on each such interval, and its positivity follows from its positivity at the knots. This proves (i).

The first inequality of (ii) is $q\ge0$. For the second we insert (6.1) and $a=2g-xh$ and obtain

$$
2r-xr'-xa=2r-2xg-xq . \tag{6.2}
$$

On an open interval between adjacent knots the derivative of the right side is $2(xh+q)-2g-2xh-q=q-2g$. It is decreasing because $h\gt 0$. Hence the right side of (6.2) is concave on the interval, and it is nonnegative there as soon as its limits at the two ends are nonnegative. At each interior knot this gives two tests, one with each adjacent value of $q$. At $x=1$ the expression is $0$, because $r(1)=g(1)$ and the last $q_i$ is $0$. This proves (ii).

Since $a$ and $h$ are affine on each interval between adjacent knots, the function $e^{-a}+e^{-h}$ is convex there. So (iii) follows from the inequality at the knots in $[0,\frac3{10}]$ and in $[\frac{169}{200},1]$, including the ends of both ranges. In the same way $P\le1-e^{-a(x)}$ holds in a cell if it holds at the end where $a$ is smaller.

The two inequalities (5.1) for a row involve only the numbers $P,w,b,L,v,U$ and logarithms of positive rational numbers. There are $475\cdot(61+80)=66{,}975$ rows, and each row is checked directly with the enclosures of Section 6.7. This proves (iv). By Lemma 4.1 every point of the convex hull of a cell is then an admissible pair of costs for the fixed numbers $P,w$ of the cell.

### 6.3. Two quadratic bounds

The remaining conditions contain $g$ at varying points. The next lemma replaces $g$ by simpler functions. It uses that $h$ has slope at most $1$ on each interval between adjacent knots in $[0,\frac{169}{200}]$, that is $H_{i+1}-H_i\le X_{i+1}-X_i$ for $0\le i\le1024$. This is again a finite check.

**Lemma 6.2.** Let $0\le l\lt \rho\le\frac{169}{200}$, and let $c$ be the affine function with $c(l)=g(l)$ and $c(\rho)=g(\rho)$. Then

$$
g(x)\ge c(x)-\frac{(\rho-l)^2}8\qquad(l\le x\le\rho). \tag{6.3}
$$

For all $y,z\in[0,\frac{169}{200}]$ we have

$$
g(y)\le g(z)+h(z)(y-z)+\frac{(y-z)^2}2 . \tag{6.4}
$$

*Proof.* The function $h$ is continuous and has slope at most $1$ on every piece, so $h(y)-y$ is nonincreasing on $[0,\frac{169}{200}]$. It is the derivative of $G(y)=g(y)-y^2/2$. Therefore $G$ is concave on this interval, also across knots. A concave function lies above its chord. The chord of $y^2/2$ on $[l,\rho]$ exceeds $x^2/2$ at $x$ by $(x-l)(\rho-x)/2\le(\rho-l)^2/8$. This gives (6.3). A concave function lies below its tangent, so $G(y)\le G(z)+(h(z)-z)(y-z)$. Adding $y^2/2=z^2/2+z(y-z)+(y-z)^2/2$ gives (6.4). ∎

For cell $i$ we write $d=X_{i+1}-X_i$, and

$$
\underline g(x)=c(x)-\frac{d^2}8, \tag{6.5}
$$

where $c$ is the affine function that agrees with $g$ at $X_i$ and $X_{i+1}$. By (6.3) we have $\underline g\le g$ on the cell.

### 6.4. The blue schedule

Fix a cell $[X_i,X_{i+1}]$. Let $(b_j,L_j)$, $0\le j\le60$, be the first two entries of the rows of its blue menu. Let $b(u),L(u)$, $0\le u\le1$, be the continuous functions that take the values $b_j,L_j$ at $u=j/60$ and are linear in between. For $x$ in the cell the blue schedule is

$$
b_B(t)=b(t/x),\qquad L_B(t)=L(t/x)\qquad(0\le t\le x).
$$

Its values lie in the convex hull of the cell. Its total variation is that of $(b(u),L(u))$ and does not depend on $x$. Put $\Lambda(u)=\int_0^uL(s)\thinspace \mathrm d s$. The substitution $v=xs$ gives $\int_0^tL_B(v)\thinspace \mathrm d v=x\Lambda(t/x)$. With $t=xu$ the expression under the maximum in (5.2) is therefore

$$
\psi_s(x,u)=\frac{x\Lambda(u)-g(x)+g(x(1-u))}w+s\thinspace b(u), \tag{6.6}
$$

and (5.2) says that $\int_0^1\max_{0\le u\le1}\psi_s(x,u)\thinspace \mathrm d s\le g(x)$.

Consider one panel, that is a rectangle $[X_i,X_{i+1}]\times[\frac j{60},\frac{j+1}{60}]$ with $0\le j\le59$. Let $z$ be the product of the midpoint of the cell and $1-\frac{2j+1}{120}$. In (6.6) we replace $g(x)$ by $\underline g(x)$, and we replace $g(y)$ at $y=x(1-u)$ by the right side of (6.4). All points $y,z$ which occur lie in $[0,\frac{169}{200}]$, so Lemma 6.2 applies. The result is a function $\overline\psi_s\ge\psi_s$ on the panel.

For fixed $u$ the function $\overline\psi_s$ is convex in $x$: the term $(y-z)^2/2$ is convex, and all other terms are affine. For fixed $x$ it is convex in $u$. Here $\Lambda$ is convex because the $L_j$ are nondecreasing, $(y-z)^2/2$ is convex, and the other terms are affine on the panel. A function that is convex in each variable separately is bounded on a rectangle by the bilinear interpolation of its four corner values. To see this, interpolate first in $u$ and then in $x$. For $e\in\lbrace X_i,X_{i+1}\rbrace$ let $M_e(s)$ be the maximum of $\overline\psi_s$ over all corners with $x=e$ of all $60$ panels. These are $120$ corners, since an interior value $u=j/60$ belongs to two panels with different $z$. If $x=(1-\theta)X_i+\theta X_{i+1}$ with $0\le\theta\le1$, then

$$
\max_{0\le u\le1}\psi_s(x,u)\le(1-\theta)M_{X_i}(s)+\theta M_{X_{i+1}}(s).
$$

We integrate over $s$. The computation shows that

$$
\int_0^1M_e(s)\thinspace \mathrm d s\le\underline g(e)\qquad\text{for }e=X_i\text{ and }e=X_{i+1}. \tag{6.7}
$$

Since $\underline g$ is affine, the integral of the maximum is at most $(1-\theta)\underline g(X_i)+\theta\underline g(X_{i+1})=\underline g(x)\le g(x)$. This proves (v).

The function $M_e$ is a maximum of $120$ affine functions of $s$ with rational coefficients. One program rounds the constant terms up to multiples of $10^{-10}$ and applies the trapezoidal rule with $80$ equal steps. This gives an upper bound for the integral, because $M_e$ is convex. The other program finds the pieces of $M_e$ exactly and integrates them exactly. In both cases (6.7) becomes $2\cdot475$ inequalities between rational numbers.

### 6.5. Red schedules indexed by the final time

Fix a cell again. Let $(b_j,L_j)$, $0\le j\le n=79$, now be the first two entries of the rows of its red menu, with $0\lt b_0\lt \dots\lt b_n$. Let $L_\ast$ be the function on $[b_0,\infty)$ that takes the value $L_j$ at $b_j$, is linear between adjacent $b_j$, and equals $L_n$ on $[b_n,\infty)$. For an index $\alpha$ and a final time $T\gt 0$ the red schedule is

$$
b_T(t)=\min\Bigl\lbrace b_n,\frac{b_\alpha}{1-t/T}\Bigr\rbrace ,\qquad L_T(t)=L_\ast (b_T(t))\qquad(0\le t\lt T), \tag{6.8}
$$

continued to $t=T$ by $b_T(T)=b_n$ and $L_T(T)=L_n$. It is continuous. It runs once, in order, through a part of the polygonal path with vertices $(b_j,L_j)$. So its values lie in the convex hull of the cell, and its total variation is at most that of the whole path, for every $T$.

We verify (5.3) and (5.4) with $C_T=b_\alpha$ and $K_T=K_\alpha$, where

$$
K_\alpha=\int_0^1uL_\ast (b_\alpha/u)\thinspace \mathrm d u . \tag{6.9}
$$

Both are positive, because all entries $b_j$ and $L_j$ are positive. By (6.8) we have $(T-t)b_T(t)\le Tb_\alpha$. Since $L_\ast$ is constant on $[b_n,\infty)$ we have $L_T(t)=L_\ast (b_\alpha/(1-t/T))$, and the substitution $u=1-t/T$ gives

$$
\int_0^T(T-t)L_T(t)\thinspace \mathrm d t=T^2K_\alpha .
$$

This proves (5.3). There are finitely many cells, and each has finitely many numbers $b_\alpha,K_\alpha$. Together with the bounds for the variation of the blue and the red schedules this proves (vii). Since each cell has a fixed $w\gt 0$, the variation of $L/w$, which is used in Section 5, is bounded uniformly as well.

The numbers $K_\alpha$ are rational. Clearly $K_n=L_n/2$. For $\alpha\lt n$ put $\zeta=b_\alpha/b_{\alpha+1}$. For $\zeta\le u\le1$ the number $b_\alpha/u$ lies in $[b_\alpha,b_{\alpha+1}]$, where $L_\ast$ is affine. Hence $uL_\ast (b_\alpha/u)$ is an affine function of $u$ on $[\zeta,1]$, with end values $\zeta L_{\alpha+1}$ and $L_\alpha$. On $[0,\zeta]$ we substitute $u=\zeta u'$. This gives

$$
K_\alpha=\frac{(1-\zeta)(L_\alpha+\zeta L_{\alpha+1})}2+\zeta^2K_{\alpha+1}. \tag{6.10}
$$

In the programs $K_\alpha$ is replaced by an upper bound, which only strengthens the inequality to be tested. One program uses (6.10) and rounds each result up to a multiple of $10^{-10}$. This is safe because the right side increases with $K_{\alpha+1}$. The other program computes $K_\alpha=b_\alpha^2\int_0^{1/b_\alpha}\sigma L_\ast (1/\sigma)\thinspace \mathrm d\sigma$, whose integrand is piecewise affine, and rounds up to a multiple of $10^{-16}$.

### 6.6. All final times

Let $x$ be in cell $i$, let $0\lt T\le x$ and put $y=x-T$. Then $0\le y\lt x$. With these constants (5.4) becomes

$$
\int_y^x\Bigl\lbrace q(v)+\Bigl(1+\frac1w\Bigr)(g(x)-g(v))\Bigr\rbrace \thinspace \mathrm d v\enspace \ge\enspace b_\alpha(x-y)+\frac{K_\alpha(x-y)^2}w . \tag{6.11}
$$

The index $\alpha$ may depend on $y$. For $X_j\le y\le X_{j+1}$, $0\le j\le i$, we use $\alpha=\alpha_j$. At a common endpoint both choices are tested, so either may be used.

We bound the left side of (6.11) from below. The integral of $q$ is kept exactly. For $v\in[X_f,X_{f+1}]$ with $f\lt i$ we use

$$
g(x)-g(v)\ge\underline g(x)-g(X_{f+1}), \tag{6.12}
$$

which holds because $\underline g\le g$ on the cell and $g$ is increasing. The right side may be negative, and the inequality is still valid. For $v\in[X_i,x]$ we use $g(x)-g(v)\ge0$.

*The case $j\lt i$.* The lower bound for the left side of (6.11) is

$$
\int_y^xq(v)\thinspace \mathrm d v+\Bigl(1+\frac1w\Bigr)\Bigl\lbrace (X_{j+1}-y)\bigl(\underline g(x)-g(X_{j+1})\bigr)+\sum_{f=j+1}^{i-1}(X_{f+1}-X_f)\bigl(\underline g(x)-g(X_{f+1})\bigr)\Bigr\rbrace .
$$

Since $q$ is constant on $(X_j,X_{j+1})$ and on $(X_i,X_{i+1})$, and $\underline g$ is affine, this expression is affine in $x$ for fixed $y$, and affine in $y$ for fixed $x$, on the rectangle $[X_i,X_{i+1}]\times[X_j,X_{j+1}]$. We subtract the right side of (6.11). Since $K_{\alpha_j}/w\gt 0$, the difference is concave in each variable separately. Such a function is bounded below on a rectangle by the bilinear interpolation of its corner values. So it is nonnegative if it is nonnegative at the four corners.

*The case $j=i$.* Now $0\lt T\le x-X_i\le d$. The difference is at least

$$
(q_i-b_{\alpha_i})T-\frac{K_{\alpha_i}T^2}w .
$$

This is concave in $T$ and vanishes at $T=0$. If it is nonnegative at $T=d$, then it is nonnegative for all $T\in[0,d]$. In this way one test covers all final times with $x-T\ge X_i$, however short.

Cell $i$ therefore needs $4i+1$ inequalities between rational numbers. Their total number is

$$
\sum_{i=550}^{1024}(4i+1)=1{,}495{,}775 .
$$

In $475$ of them $x=y=X_i$, and both sides are $0$. The computation shows that all of them hold. This proves (vi).

### 6.7. Enclosures of exponentials and logarithms

Exponentials occur only in the form of an upper bound for $e^{-z}$ with a rational $z\gt 0$. The reciprocal of a partial sum of the Taylor series of $e^z$ is such a bound. One program uses the partial sum of degree $48$. The other uses the reciprocal of the fourth power of the partial sum of degree $23$ of $e^{z/4}$. It tests the bound $P\le1-e^{-a}$ in the equivalent form $\log\frac1{1-P}\le a$, with an upper bound for the logarithm.

For logarithms both programs use the series

$$
\log p=2\sum_{j\ge0}\frac{v^{2j+1}}{2j+1},\qquad v=\frac{p-1}{p+1},\qquad p\ge1, \tag{6.13}
$$

whose terms are nonnegative. A partial sum is a lower bound for $\log p$. The first program applies this to $p=2.146355$ with $15$ terms and exact rational arithmetic, and compares the result with $\gamma$.

In (5.1) the logarithms are arranged so that each has a nonnegative coefficient on the side that has to be bounded above. So upper bounds for logarithms suffice. They are computed with integers as follows.

*First program.* Put $M=10^{20}$ and write the argument as $2^np$ with an integer $n$ and $1\le p\lt 2$. The series (6.13) is evaluated for $p$ and for $2$, so that $0\le v\le\frac13$. The number $v$, each odd power $v^{2j+1}$ and each quotient by $2j+1$ are stored as integer multiples of $1/M$, rounded down. The error of $v$ is below $1/M$. If a stored power is too small by $\epsilon/M$, then the next one is too small by at most $(\epsilon/9+\frac23+1)/M$, where $\frac23$ bounds the effect of the error of $v$ and $1$ that of rounding. The error of the first power is below $1/M$, so all of them are at most $2/M$. Together with the rounding of the quotient, and with the factor $2$, each term loses at most $6/M$. The first $19$ terms lose at most $114/M$. The omitted tail is at most

$$
\frac{2\cdot3^{-39}}{39(1-\frac19)}\lt \frac{200}M .
$$

So the stored value of each of the two series is below the true value by at most $314/M$. Adding $1000(1+\lvert n\rvert)/M$ to the computed value of $\log p+n\log2$ gives an upper bound for either sign of $n$.

*Second program.* Put $M'=2^{82}$. An argument below $1$ is first replaced by its reciprocal. The argument $u\ge1$ is rounded down to a multiple of $1/M'$, and then four successive square roots are taken, each rounded down to a multiple of $1/M'$. The first rounding makes an error below $1/M'$, and the square root has derivative at most $\frac12$ on $[1,\infty)$. So the error after each step is at most half of the previous error plus $1/M'$, and hence at most $2/M'$. The result $p$ approximates $u^{1/16}$. The map $p\mapsto(p-1)/(p+1)$ has derivative at most $\frac12$ for $p\ge1$, so after rounding down the error of $v$ is at most $2/M'$. The program checks that the stored $v$ is at most $\frac14$. By (6.13),

$$
\log u=32\sum_{j\ge0}\frac{v^{2j+1}}{2j+1}
$$

for the exact $v$. The right side has derivative $32/(1-v^2)\lt 40$ in $v$ on the relevant range, so the error of $v$ costs at most $80/M'$. Rounding in the first $15$ terms costs at most $32\cdot15\cdot3/M'$, by the argument used for the first program. The omitted tail is at most

$$
\frac{32\cdot4^{-31}}{31(1-\frac1{16})}\lt 3\cdot10^{-19}.
$$

The total error is less than $10^{-14}$. The computed sum is a lower bound for $\log u$, and the sum plus $10^{-14}$ is an upper bound. If the argument was replaced by its reciprocal, then the negative of the lower bound is an upper bound for its logarithm. For the final comparison this program bounds $\log(1/2.146355)$ from above.

All other operations are exact operations with integers and rational numbers. With the finite lists of inequalities named above this completes the proof of Proposition 6.1. ∎

### 6.8. Size of the margins

Each of the two programs checks all inequalities listed above. They share the data but no code. The proof does not use the size of the margins. Table 2 records them for the main tests, because some are small. It omits the conditions on signs, domains and order that can be read off from the data. The values were computed by a third implementation, also in exact arithmetic with outward rounding of exponentials and logarithms, and they are rounded down.

| inequality | number of tests | least margin |
| --- | --- | --- |
| $\gamma\lt \log2.146355$ | $1$ | $3.82\cdot10^{-7}$ |
| $h(1)\gt \log2$ | $1$ | $6.68\cdot10^{-2}$ |
| $h\gt 0$ at the knots | $1{,}267$ | $3.83\cdot10^{-1}$ |
| $a\gt 0$ at the knots | $1{,}267$ | $1.83\cdot10^{-6}$, at $x=0$ |
| $r(0)\gt 0$ | $1$ | $4.44\cdot10^{-2}$ |
| $2r-2xg-xq\ge0$, one-sided at the knots | $2{,}532$ | $0$, at $x=1$ |
| slope of $h$ at most $1$ on $[0,\frac{169}{200}]$ | $1{,}025$ | $1.00\cdot10^{-1}$ |
| $e^{-a}+e^{-h}\le1$ at the outer knots | $793$ | $3.18\cdot10^{-7}$ |
| $P\le1-e^{-a}$ at both ends of each cell | $950$ | $1.00\cdot10^{-9}$ |
| first inequality in (5.1) | $66{,}975$ | $3.55\cdot10^{-8}$ |
| second inequality in (5.1) | $66{,}975$ | $5.93\cdot10^{-8}$ |
| blue condition (6.7) | $950$ | $9.67\cdot10^{-6}$ |
| red condition (6.11) at the corners | $1{,}495{,}775$ | $1.49\cdot10^{-4}\thinspace T$ |

**Table 2.** The main finite tests and lower bounds for their least margins, that is for the least value of the larger side minus the smaller side. The margins in (5.1) are those of the inequalities solved for $b$ and for $L$. The margin in the red condition is at least the stated multiple of the final time $T$, and it is $0$ in the $475$ trivial tests with $T=0$.

The lower bound $1.49\cdot10^{-4}\thinspace T$ in the last line holds for all $x$ in the cells and all $T\in(0,x]$, not only at the corners. Indeed, subtracting a constant multiple of $T=x-y$ from the differences considered above keeps them concave in each variable, so the same argument applies.

## 7. Conlon's constant

In this section we evaluate the constant ${C_{\mathrm{Con}}}$ to the accuracy needed for a comparison with Theorem 1.1. We first recall its definition. All logarithms are natural.

### 7.1. The theorem of Conlon

For $0\lt \varepsilon\lt 1$ let $t_\varepsilon$ be the solution of the following initial value problem.

$$
t_\varepsilon'(x)=\log t_\varepsilon(x)\thickspace \frac{t_\varepsilon(x)\bigl(1-t_\varepsilon(x)\bigr)}{x-(1+x)t_\varepsilon(x)},\qquad t_\varepsilon(0)=\varepsilon . \tag{7.1}
$$

Theorem 1 of [5] states that $c_t\ge{C_{\mathrm{Con}}}^{-(1+o(1))t^2}$, where ${C_{\mathrm{Con}}}$ is defined by

$$
L=\lim_{\varepsilon\downarrow0}t_\varepsilon(1),\qquad {C_{\mathrm{Con}}}=\bigl(L(1-L)\bigr)^{-1/2}. \tag{7.2}
$$

In terms of exponents, this says that $\limsup_{t\to\infty}(-\log c_t)/t^2\le\log{C_{\mathrm{Con}}}$.
The value printed in [5] is ${C_{\mathrm{Con}}}\approx2.18$. The further digits given below are our evaluation of his constant and are not a quotation. We worked from the arXiv version of [5].

For $h\gt 0$ put

$$
f(h)=\frac1{e^h-1},\qquad X(h)=\int_0^1\frac{\thinspace \mathrm d u}{e^{h/u}-1}, \tag{7.3}
$$

where the integrand is extended by zero at $u=0$.

**Proposition 7.1.** For every $0\lt \varepsilon\lt 1$ the problem (7.1) has a unique solution on $[0,\infty)$ with values in $(0,1)$, and this solution is strictly increasing. The limit $L$ in (7.2) exists and equals $e^{-h_\ast }$, where $h_\ast$ is the unique positive root of the equation

$$
\int_0^1\frac{\thinspace \mathrm d u}{e^{h_\ast /u}-1}=1 . \tag{7.4}
$$

Consequently

$$
{C_{\mathrm{Con}}}=\bigl(e^{-h_\ast }(1-e^{-h_\ast })\bigr)^{-1/2}.
$$

Moreover $0.357772\lt h_\ast \lt 0.357775$ and

$$
2.18058\lt {C_{\mathrm{Con}}}\lt 2.18059 .
$$

### 7.2. Solution of the differential equation

We prove the statements of Proposition 7.1 that precede the numerical bounds.

Fix $0\lt \varepsilon\lt 1$ and put $H=-\log\varepsilon\gt 0$. We look for the inverse function of a solution, written in the variable $h=-\log q$ with $q=t_\varepsilon(x)$. Since $q=e^{-h}$ and $q/(1-q)=f(h)$, equation (7.1) gives

$$
\frac{\thinspace \mathrm d x}{\thinspace \mathrm d h}=-q\thinspace \frac{x-(1+x)q}{(\log q)\thinspace q(1-q)}=\frac{x(1-q)-q}{h(1-q)}=\frac{x-f(h)}h .
$$

Hence $(x/h)'=-f(h)/h^2$. The solution of this linear equation that vanishes at $h=H$ is

$$
X_H(h)=h\int_h^H\frac{f(v)}{v^2}\thinspace \mathrm d v=\int_{h/H}^1f(h/u)\thinspace \mathrm d u,\qquad 0\lt h\le H, \tag{7.5}
$$

where the second form follows from the substitution $v=h/u$.

We next show that $X_H$ is a decreasing bijection. The function $f$ is strictly decreasing, and $h/u\ge h$ for $0\lt u\le1$. The second form in (7.5) therefore gives

$$
X_H(h)\le\Bigl(1-\frac hH\Bigr)f(h)\lt f(h),\qquad 0\lt h\le H . \tag{7.6}
$$

It follows that $X_H'(h)=(X_H(h)-f(h))/h\lt 0$. For $h\le H/2$ the part $1/2\le u\le1$ of the integral gives $X_H(h)\ge\tfrac12f(2h)$, which tends to infinity as $h\downarrow0$. Since $X_H(H)=0$, the function $X_H$ maps $(0,H]$ bijectively onto $[0,\infty)$, and its inverse is continuously differentiable.

Let $h(x)$ be this inverse and put $q(x)=e^{-h(x)}$. Then $q(0)=\varepsilon$, the values of $q$ lie in $(0,1)$, and $q$ is strictly increasing. By (7.6) the denominator in (7.1) satisfies

$$
x-(1+x)q(x)=(1-q(x))\bigl(x-f(h(x))\bigr)\lt 0
$$

along this curve. The computation above can therefore be reversed, and $q$ solves (7.1) on $[0,\infty)$. The right side of (7.1) is a smooth function of $(x,q)$ on the open set where $0\lt q\lt 1$ and $x-(1+x)q\ne0$, and the curve stays in this set. By the uniqueness theorem for ordinary differential equations $q=t_\varepsilon$. In particular

$$
t_\varepsilon(1)=e^{-h_H},\qquad\text{where } h_H\in(0,H)\text{ is the unique solution of } X_H(h_H)=1 . \tag{7.7}
$$

Now let $\varepsilon\downarrow0$, that is, $H\to\infty$. For fixed $h\gt 0$ the second form in (7.5) shows that $X_H(h)$ increases strictly with $H$ and converges to $X(h)$. By (7.3) we have $\tfrac12f(2h)\le X(h)\le f(h)$, so $X(h)$ is finite, tends to infinity as $h\downarrow0$, and tends to zero as $h\to\infty$. The integrand $f(h/u)$ is strictly decreasing in $h$ for each $0\lt u\le1$, so $X$ is strictly decreasing. It is continuous by dominated convergence, because for $h\ge h'\gt 0$ the integrand is at most $f(h')$. Hence $X(h)=1$ has a unique root $h_\ast \gt 0$.

It remains to show that $h_H\to h_\ast$. For $H\gt h_\ast$ we have $X_H(h_\ast )\lt X(h_\ast )=1$. Since $X_H$ is decreasing, $h_H\lt h_\ast$. Conversely let $0\lt h\lt h_\ast$. Then $X(h)\gt 1$, so $X_H(h)\gt 1$ for all sufficiently large $H$, and $h_H\gt h$ for these $H$. Thus $h_H\to h_\ast$, and $L=\lim_{H\to\infty}e^{-h_H}=e^{-h_\ast }$. The formula for ${C_{\mathrm{Con}}}$ follows from (7.2).

### 7.3. The numerical bounds

Put $h_0=0.357772$ and $h_1=0.357775$. An exact computation, described below, proves the two inequalities

$$
X(h_0)\gt 1\gt X(h_1). \tag{7.8}
$$

Since $X$ is strictly decreasing, $h_0\lt h_\ast \lt h_1$, and therefore $e^{-h_1}\lt L\lt e^{-h_0}$. The same computation produces rational numbers $\ell\le e^{-h_1}$ and $m\ge e^{-h_0}$ with

$$
\tfrac12\lt \ell\lt m\lt 1,\qquad 2.18058^2\thinspace \ell(1-\ell)\lt 1\lt 2.18059^2\thinspace m(1-m). \tag{7.9}
$$

The function $y(1-y)$ is strictly decreasing on $[\tfrac12,1]$, and $\ell\lt L\lt m$. Hence $m(1-m)\lt L(1-L)\lt \ell(1-\ell)$, and (7.9) gives $2.18058\lt {C_{\mathrm{Con}}}\lt 2.18059$. This completes the proof of Proposition 7.1 once (7.8) and (7.9) are established.

Two programs, listed in Section 14 together with a third one, establish these inequalities. They use different integrals and different enclosures of the exponential function. In both, the integrand is convex, so on each panel the midpoint rule gives a lower bound for the integral and the trapezoid rule gives an upper bound. All roundings are outward and all operations are on integers or rational numbers.

*First computation.* Letting $H\to\infty$ in the first form of (7.5) gives

$$
X(h)=h\int_h^\infty\frac{\thinspace \mathrm d v}{v^2(e^v-1)} .
$$

The functions $v^{-2}$ and $1/(e^v-1)=\sum_{n\ge1}e^{-nv}$ are positive, decreasing and convex on $(0,\infty)$, so their product is convex. Each of the six intervals $[2^jh,2^{j+1}h]$ with $0\le j\le5$ is divided into $1024$ equal panels. The remaining part satisfies

$$
0\lt h\int_{64h}^\infty\frac{f(v)}{v^2}\thinspace \mathrm d v\le h f(64h)\int_{64h}^\infty\frac{\thinspace \mathrm d v}{v^2}=\frac{f(64h)}{64}.
$$

It is dropped in the lower bound and replaced by $f(64h)/64$ in the upper bound. All exponentials have arguments in $(0,24]$. They are enclosed by means of the Taylor polynomial of degree $96$, with every term rounded outward to a multiple of $10^{-18}$. The ratio of consecutive omitted terms, and of the first omitted term to the last retained one, is at most $24/97\lt 1/4$. The omitted tail is therefore smaller than the last retained term, which is added once more in the upper bound.

*Second computation.* This uses the integral in (7.3) with $2048$ equal panels on $[0,1]$. To see that the integrand is convex, put $z=h/u$. Differentiating twice with respect to $u$ gives

$$
\frac{\thinspace \mathrm d^2}{\thinspace \mathrm d u^2}f(h/u)=\frac h{u^3}\bigl(zf''(z)+2f'(z)\bigr)=\frac h{u^3}\thinspace \frac{e^z}{(e^z-1)^3}\thinspace P(z),\qquad P(z)=z(e^z+1)-2(e^z-1).
$$

Here $P(0)=P'(0)=0$ and $P''(z)=ze^z\gt 0$ for $z\gt 0$, so $P(z)\gt 0$ for $z\gt 0$. The integrand tends to zero as $u\downarrow0$, so its extension by zero is continuous and convex on $[0,1]$. For each node $u\gt 0$ the program encloses $e^{-z/8192}$ between the partial sums of degrees $19$ and $20$ of its alternating Taylor series. It checks that $0\lt z/8192\lt 1$, so the terms decrease and these sums bound the value from below and above. It then rounds outward to multiples of $2^{-84}$, squares the interval thirteen times with outward rounding, and applies the increasing function $y\mapsto y/(1-y)$ to obtain bounds for $f(z)$.

### 7.4. Comparison

Proposition 7.1 and Theorem 1.1 show that the upper bound for $\limsup_{t\to\infty}(-\log c_t)/t^2$ decreases from $\log{C_{\mathrm{Con}}}\gt \log2.18058$ to $\gamma\lt \log2.146355$. Conlon conjectured in the concluding remarks of [5] that his constant can be lowered. For comparison, the random colouring gives $c_t\le2^{1-\binom t2}$, and hence $\liminf_{t\to\infty}(-\log c_t)/t^2\ge\tfrac12\log2$. No bound of the form $c_t\ge B^{-(1+o(1))t^2}$ can therefore hold with $B\lt \sqrt2$.

Equation (7.4) returns in Section 13. There $h_\ast$ is the multiplier in the maximization of an entropy integral over the possible densities of blue steps among the red steps (Proposition 13.6), and the maximum is

$$
\log{C_{\mathrm{Con}}}=\tfrac12\bigl(h_\ast -\log(1-e^{-h_\ast })\bigr).
$$

That argument does not use the differential equation (7.1). It arrives at the same constant through (7.4).

## 8. Flag algebra inequalities

This section proves linear inequalities between the densities of red $a$-cliques and blue $b$-cliques. They are the inputs for Sections 9, 10 and 11. The method is the semidefinite method of Razborov's flag algebras [17]. We write it out for finite weighted models, so that repeated vertices and the diagonal are treated explicitly.

### 8.1. Weighted models and the result

A finite weighted model consists of a finite set $X$, a probability measure $\mu$ on $X$, and a symmetric function $W\colon X\times X\to[0,1]$. The diagonal values $W(x,x)$ are arbitrary, and points of measure zero are allowed. For $N\ge1$ we sample labels $x_1,\dots,x_N$ independently from $\mu$. Given the labels, we colour each pair of positions $i\lt j$ red with probability $W(x_i,x_j)$ and blue otherwise, independently over all pairs of positions. This rule is also used when $x_i=x_j$. For $a\le N$ let $R_a$ be the probability that a fixed set of $a$ positions spans a red clique, and let $B_a$ be the corresponding probability for a blue clique. These numbers do not depend on $N$ or on the choice of the positions.

**Theorem 8.1.** For every finite weighted model and every row of Table 3 we have

$$
\lambda R_a+B_b\enspace \ge\enspace v .
$$

The same inequalities hold with the two colours exchanged, that is, $\lambda B_a+R_b\ge v$.

| $N$ | $(a,b)$ | $\lambda$ | $10^{12}\thinspace v$ | $(\alpha,\beta)$ | surplus |
| --- | --- | --- | --- | --- | --- |
| 7 | $(5,7)$ | $1$ | 14560000 | $(1,1)$ | 5141091336644 |
| 7 | $(5,7)$ | $1/2$ | 13100000 | $(1,2)$ | 51527660613864 |
| 7 | $(4,7)$ | $1$ | 224000000 | $(1,1)$ | 2175796615742920 |
| 7 | $(3,7)$ | $1$ | 5868000000 | $(1,1)$ | 1475743767538320 |
| 8 | $(6,6)$ | $1$ | 33123925 | $(1,1)$ | 3049193280 |
| 8 | $(6,6)$ | $3/2$ | 34930000 | $(3,2)$ | 12350480894080 |
| 8 | $(6,6)$ | $2$ | 36140000 | $(2,1)$ | 8371766544400 |
| 8 | $(6,6)$ | $9/4$ | 36660000 | $(9,4)$ | 67630012955120 |
| 8 | $(6,6)$ | $5/2$ | 37150000 | $(5,2)$ | 49285148518480 |
| 8 | $(6,6)$ | $3$ | 37940000 | $(3,1)$ | 17623275308800 |
| 8 | $(6,6)$ | $7/2$ | 38630000 | $(7,2)$ | 22248270996000 |
| 8 | $(6,6)$ | $4$ | 39200000 | $(4,1)$ | 14515569667760 |
| 8 | $(6,6)$ | $5$ | 39510000 | $(5,1)$ | 10590867493400 |
| 8 | $(5,7)$ | $1$ | 16235000 | $(1,1)$ | 322382036760 |
| 8 | $(4,7)$ | $1$ | 229000000 | $(1,1)$ | 432174386150080 |

**Table 3.** The inequalities $\lambda R_a+B_b\ge v$ of Theorem 8.1. The number $N$ is the number of vertices of the graphs on which the inequality is checked. The integers $\alpha,\beta$ satisfy $\lambda=\alpha/\beta$. The last column is the minimum defined in Proposition 8.4, and only its sign is used.

The second row says that $R_5+2B_7\ge2620000/10^{11}$. The first and third rows are implied by the last two rows, and we keep them as smaller separate checks. The rows with $\lambda=9/4$ and $\lambda=5$ are not used later. Since the inequalities are linear, every convex combination of rows with the same pair $(a,b)$ is valid as well. We do not claim that any of the constants is optimal.

The symmetric row $R_6+B_6\ge33123925/10^{12}$ is due to Pinho; see Section 8.6.

### 8.2. Types, flags and the averaging inequality

We identify a two-colouring of the pairs of an ordered vertex set with the graph of its red edges. Let $N=k+2m$ with $k,m\ge1$. A type of size $k$ is a graph $\tau$ on $\lbrace 1,\dots,k\rbrace$. A labelled $\tau$-flag is a graph on $\lbrace 1,\dots,k+m\rbrace$ whose restriction to the first $k$ vertices, called the roots, equals $\tau$. Let $\varphi_\tau$ be a map from the set of labelled $\tau$-flags to a finite index set $\Phi_\tau$, and let $Q^\tau$ be a real symmetric matrix with rows and columns indexed by $\Phi_\tau$.

Let $G$ be a graph on $\lbrace 1,\dots,N\rbrace$ and let $\pi$ be a permutation of $\lbrace 1,\dots,N\rbrace$. The permutation selects the ordered roots $\pi(1),\dots,\pi(k)$ and two ordered lists

$$
U=(\pi(k+1),\dots,\pi(k+m)),\qquad U'=(\pi(k+m+1),\dots,\pi(N)).
$$

If the ordered roots induce exactly $\tau$ in $G$, then the roots followed by $U$ and the roots followed by $U'$ induce two labelled $\tau$-flags $F$ and $F'$, and we put $S_\tau(G,\pi)=Q^\tau_{\varphi_\tau(F),\varphi_\tau(F')}$. Otherwise we put $S_\tau(G,\pi)=0$. The edges of $G$ between $U$ and $U'$ play no role.

For $a\le N$ let $r_a(G)$ be the fraction of the $a$-subsets of the vertex set that are red cliques, and let $s_a(G)$ be the corresponding fraction for blue cliques.

**Lemma 8.2.** Let $\mathcal T$ be a finite set of types whose sizes $k$ satisfy $1\le k\lt N$ and $k\equiv N\pmod2$. Let $w_\tau\ge0$ for $\tau\in\mathcal T$, and let all matrices $Q^\tau$ be positive semidefinite. Let $\alpha,\beta,u$ be real numbers, let $c\gt 0$ and let $a,b\le N$. Suppose that every graph $G$ on $\lbrace 1,\dots,N\rbrace$ satisfies

$$
c\bigl(\alpha r_a(G)+\beta s_b(G)-u\bigr)\enspace \ge\enspace \sum_{\tau\in\mathcal T}w_\tau\sum_{\pi}S_\tau(G,\pi), \tag{8.1}
$$

where $\pi$ runs over all permutations of $\lbrace 1,\dots,N\rbrace$. Then $\alpha R_a+\beta B_b\ge u$ for every finite weighted model.

*Proof.* Let $G$ be the random graph of red pairs on the positions $1,\dots,N$. We first show that ${\mathbb E} S_\tau(G,\pi)\ge0$ for every $\tau$ and $\pi$. The labels are independent and identically distributed, and the colouring rule is symmetric. Hence the joint law of labels and colours is invariant under permutations of the positions, and we may assume that $\pi$ is the identity.

Let $x=(x_1,\dots,x_k)$ be the labels of the roots, and let $A$ be the event that the roots induce $\tau$. Consider a value of $x$ which has positive probability together with $A$, and condition on it and on $A$. The index $\varphi_\tau(F)$ is a function of the labels in $U$, the colours of the pairs between $U$ and the roots, and the colours of the pairs inside $U$. The index $\varphi_\tau(F')$ is the same function of the corresponding data for $U'$. The two families of data involve disjoint sets of positions outside the roots and disjoint sets of pairs. Given $x$ and $A$ they are therefore independent and identically distributed. Coincidences between labels do not matter, because the colours are attached to pairs of positions. Let $p_x$ be the common conditional law of the two indices, regarded as a vector indexed by $\Phi_\tau$. The conditional expectation of $S_\tau(G,\pi)$ is

$$
\sum_{f,f'\in\Phi_\tau}p_x(f)\thinspace p_x(f')\thinspace Q^\tau_{f,f'}=p_x^{\mathsf T}Q^\tau p_x\enspace \ge\enspace 0 .
$$

On the complement of $A$ we have $S_\tau(G,\pi)=0$. Summation over $x$ gives ${\mathbb E} S_\tau(G,\pi)\ge0$.

Every $a$-subset of the positions is a red clique with probability $R_a$, so ${\mathbb E} r_a(G)=R_a$. In the same way ${\mathbb E} s_b(G)=B_b$. Taking expectations in (8.1) gives $c(\alpha R_a+\beta B_b-u)\ge0$, and $c\gt 0$. ∎

**Remark 8.3.** The proof uses only that the labels are independent and identically distributed. It therefore applies without change to a symmetric measurable function $W\colon[0,1]^2\to[0,1]$ and uniform labels, if sums over $x$ are replaced by integrals. In that case $R_a$ and $B_a$ are the homomorphism densities of $K_a$ in $W$ and in $1-W$. Theorem 8.1 holds for these densities too.

Both sides of (8.1) depend only on the isomorphism class of $G$. For the right-hand side this holds because $\pi$ runs over all permutations. It is therefore enough to check one graph from each isomorphism class. There are $1044$ classes of graphs on seven vertices and $12346$ classes on eight vertices.

### 8.3. The matrices

The set $\mathcal T$ contains one representative of each isomorphism class of graphs on $k$ vertices, for the values of $k$ in the following table.

| $N$ | $7$ | $7$ | $7$ | $8$ | $8$ | $8$ |
| --- | --- | --- | --- | --- | --- | --- |
| $k$ | $1$ | $3$ | $5$ | $2$ | $4$ | $6$ |
| $m$ | $3$ | $2$ | $1$ | $3$ | $2$ | $1$ |
| $\text{number of types}$ | $1$ | $4$ | $34$ | $2$ | $11$ | $156$ |
| $\lvert \Phi_\tau\rvert$ | $64$ | $128$ | $32$ | $120$ | $272$ | $64$ |

This gives $39$ matrices for each row with $N=7$ and $169$ matrices for each row with $N=8$, hence $4\cdot39+11\cdot169=2015$ matrices in all.

For $N=7$ the map $\varphi_\tau$ is the identity, so $\Phi_\tau$ is the set of all $2^{km+\binom m2}$ labelled $\tau$-flags. All weights are $w_\tau=1$.

For $N=8$ the map $\varphi_\tau$ sends a labelled flag to its class under permutations of the $m$ vertices that are not roots. The matrices $Q^\tau$ are symmetric and invariant under the simultaneous action of the automorphism group $\mathop{\mathrm{Aut}}\nolimits (\tau)$ on both indices. The weights are

$$
w_\tau=\frac1{2\thinspace (m!)^2\thinspace \lvert \mathop{\mathrm{Aut}}\nolimits (\tau)\rvert} .
$$

With these weights the right-hand side of (8.1) is a short sum. Call a pair $(A,\lbrace U,U'\rbrace )$ a split of size $k$ if $A$ is a set of $k$ vertices and $\lbrace U,U'\rbrace$ is an unordered partition of the other vertices into two sets of size $m$. Exactly one type $\tau\in\mathcal T$ is isomorphic to the graph induced on $A$. There are $\lvert \mathop{\mathrm{Aut}}\nolimits (\tau)\rvert$ orders of $A$ that realize $\tau$, there are $(m!)^2$ orders of the two sets, and there are two choices of the set that comes first. By the invariance and the symmetry of $Q^\tau$, all these $2(m!)^2\lvert \mathop{\mathrm{Aut}}\nolimits (\tau)\rvert$ permutations have the same value $S_\tau(G,\pi)$, which we call the value of the split. The right-hand side of (8.1) is thus the sum of the values of all splits of $G$. Their number is

$$
\binom82\cdot10+\binom84\cdot3+\binom86\cdot1=280+210+28=518 .
$$

The next proposition states the finite computation. In each row we write the inequality with integer coefficients as $\alpha R_a+\beta B_b\ge\beta v$.

**Proposition 8.4.** For each row of Table 3 there are symmetric integer matrices $Q^\tau$, $\tau\in\mathcal T$, as described above and listed in the supplementary files, with the following properties.

- (i) Every matrix $Q^\tau$ is positive semidefinite.

- (ii) Let $c=7!\cdot21\cdot10^{16}$ in the first two rows, $c=7!\cdot35\cdot10^{16}$ in the third and fourth rows, and $c=10^{19}$ in the rows with $N=8$. Put $M=1$ if $N=7$ and $M=280$ if $N=8$. The minimum over all graphs $G$ on $N$ vertices of the integer

  $$
  M\Bigl(c\bigl(\alpha r_a(G)+\beta s_b(G)-\beta v\bigr)-\sum_{\tau\in\mathcal T}w_\tau\sum_\pi S_\tau(G,\pi)\Bigr)
  $$

  is the number in the last column of the table. In particular it is positive.

The factor $M=280$ makes the expression an integer, because $280$ is a common multiple of $\binom84=70$, $\binom85=56$, $\binom86=28$ and $\binom87=8$.

*Proof of Theorem 8.1.* Proposition 8.4 gives the hypotheses of Lemma 8.2 with $u=\beta v$. Hence $\alpha R_a+\beta B_b\ge\beta v$, and we divide by $\beta$. For the last statement we apply the result to the model with $1-W$ in place of $W$, which exchanges $R$ and $B$. ∎

### 8.4. The exact verification

Proposition 8.4 is verified in integer arithmetic by two programs for $N=7$ and two programs for $N=8$; see Section 14. We describe what has to be checked and why the tests are sufficient.

*Isomorphism classes.* For $N=7$ the list of $1044$ representatives is checked by generating their orbits under relabelling, which cover all $2^{21}$ graphs on seven labelled vertices. For $N=8$ the first program computes a canonical form and the order of the automorphism group of each of the $12346$ graphs in the list. The canonical forms are distinct and the orbit sizes add up to $2^{28}$, so the list is complete. The second program does not read this list. It generates all graphs by adding a vertex of minimum degree to the graphs with one vertex less. Every graph arises in this way, since we can delete a vertex of minimum degree, and the program again finds $12346$ classes.

*The pointwise inequality.* For every class and every row the integer in Proposition 8.4(ii) is computed from the definition. The two programs in each pair compute flag indices and clique counts in different ways and find the same minima.

*Positive semidefiniteness.* The programs use the following elementary facts, which allow rounding but never accept a matrix that is not positive semidefinite. For a real symmetric matrix $A$ we write $A\ge0$ if $A$ is positive semidefinite.

**Lemma 8.5.** Let $A$ be a real symmetric matrix.

- (a) If each diagonal entry of $A$ is at least the sum of the absolute values of the other entries in its row, then $A\ge0$.

- (b) Suppose that two rows of $A$ are equal, and let $A'$ be obtained by deleting one of them and the corresponding column. Then $A\ge0$ if and only if $A'\ge0$.

Now let

$$
A=\begin{pmatrix}B&z\\ z^{\mathsf T}&p\end{pmatrix}
$$

with a $d\times d$ matrix $B$, where $d\ge1$, a column $z$ and a number $p$.

- (c) If $p\gt 0$, then $A\ge0$ if and only if $pB-zz^{\mathsf T}\ge0$. If $p=0$, then $A\ge0$ if and only if $z=0$ and $B\ge0$.

- (d) Let $s$ be a real number and $y$ a real column, and put $e_i=\lvert z_i-sy_i\rvert$. If $p-s^2\ge\sum_ie_i$ and $B-yy^{\mathsf T}-\mathop{\mathrm{diag}}\nolimits (e)\ge0$, then $A\ge0$.

- (e) Let $p\gt 0$, and let $\lfloor zz^{\mathsf T}/p\rfloor$ be the matrix with entries $\lfloor z_iz_j/p\rfloor$. If $B-\lfloor zz^{\mathsf T}/p\rfloor-dI\ge0$, then $A\ge0$.

*Proof.* (a) We have $2\lvert x_ix_j\rvert\le x_i^2+x_j^2$. Hence $x^{\mathsf T}Ax\ge\sum_i\bigl(A_{ii}-\sum_{j\ne i}\lvert A_{ij}\rvert\bigr)x_i^2\ge0$.

(b) By symmetry the two corresponding columns are equal as well. Therefore $x^{\mathsf T}Ax$ depends on the two coordinates only through their sum, and it equals the form of $A'$ at the vector in which they are replaced by this sum. Every vector for $A'$ arises in this way.

(c) For $p\gt 0$ and a vector $(x,\xi)$ we complete the square and get

$$
x^{\mathsf T}Bx+2\xi z^{\mathsf T}x+p\xi^2=p\bigl(\xi+z^{\mathsf T}x/p\bigr)^2+x^{\mathsf T}\bigl(B-zz^{\mathsf T}/p\bigr)x .
$$

The right-hand side is nonnegative for all $x,\xi$ if and only if $B-zz^{\mathsf T}/p\ge0$. If $p=0$ and $A\ge0$, then the $2\times2$ principal minors give $-z_i^2\ge0$, so $z=0$. The rest is clear.

(d) We have

$$
A=\begin{pmatrix}y\\ s\end{pmatrix}\begin{pmatrix}y\\ s\end{pmatrix}^{\mathsf T} +\begin{pmatrix}\mathop{\mathrm{diag}}\nolimits (e)&z-sy\\ (z-sy)^{\mathsf T}&p-s^2\end{pmatrix} +\begin{pmatrix}B-yy^{\mathsf T}-\mathop{\mathrm{diag}}\nolimits (e)&0\\ 0&0\end{pmatrix}.
$$

The first matrix is positive semidefinite, the second is so by (a), and the third by assumption.

(e) Let $F=zz^{\mathsf T}/p-\lfloor zz^{\mathsf T}/p\rfloor$. This matrix is symmetric with entries in $[0,1)$. Each row of $F$ has sum less than $d$. In the matrix $dI-F$ the diagonal entry $d-F_{ii}$ is therefore larger than the sum $\sum_{j\ne i}F_{ij}$ of the absolute values of the other entries, and $dI-F\ge0$ by (a). Hence

$$
B-zz^{\mathsf T}/p=\bigl(B-\lfloor zz^{\mathsf T}/p\rfloor-dI\bigr)+(dI-F)\ge0,
$$

and (c) applies. ∎

For $N=7$ one program first removes repeated rows by (b). It then finds an integer lower triangular matrix $L$, a rounded Cholesky factor, and checks by (a) that $2^{160}Q^\tau-LL^{\mathsf T}\ge0$, where $Q^\tau$ now denotes the reduced matrix. No assumption about the accuracy of $L$ is needed. The other program eliminates one variable after the other by (c). After each elimination it divides all entries by the previous nonzero pivot, which is positive, and checks that these divisions leave no remainder. This is an exact $LDL^{\mathsf T}$ decomposition without fractions. For $N=8$ one program applies (d) repeatedly to $2^{80}Q^\tau$ with integers $s\gt 0$ and integer columns $y$, and the other applies (e) repeatedly to $2^{48}Q^\tau$. In both cases the size drops by one in each step until a $1\times1$ matrix remains, whose entry must be positive. The scaling reduces the relative size of the rounding losses. Whether it is sufficient need not be known in advance, because too large a loss can only cause a rejection. All matrices pass both tests.

### 8.5. From weighted models to colourings of complete graphs

An inequality for weighted models gives a bound for every finite $n$ with an explicit error. Recall that $N_t$ is the number of monochromatic $t$-cliques in a colouring.

**Lemma 8.6.** Let $t\ge2$ and suppose that $R_t+B_t\ge v$ for every finite weighted model. Then every two-colouring of the edges of $K_n$, $n\ge t$, satisfies

$$
\frac{N_t}{\binom nt}\enspace \ge\enspace v-\frac1n\binom t2 .
$$

In particular $c_t\ge v$.

*Proof.* Let $X$ be the vertex set of $K_n$ and $\mu$ the uniform measure. Put $W=1$ on red pairs and $W=0$ on blue pairs, and choose the diagonal arbitrarily. Let $q$ be the probability that $t$ independent labels are distinct. A given pair of labels coincides with probability $1/n$, so $1-q\le\binom t2/n$. If the labels are distinct, they form a uniformly random $t$-set, and the positions span a monochromatic clique exactly when this set does. Therefore

$$
v\le R_t+B_t\le q\thinspace \frac{N_t}{\binom nt}+(1-q)\le\frac{N_t}{\binom nt}+\frac1n\binom t2 .
$$

The last statement follows as $n\to\infty$. ∎

**Corollary 8.7 (Pinho).** Every two-colouring of the edges of $K_n$, $n\ge6$, satisfies

$$
\frac{N_6}{\binom n6}\enspace \ge\enspace \frac{33123925}{10^{12}}-\frac{15}n .
$$

Hence $c_6\ge33123925/10^{12}$.

*Proof.* Apply Lemma 8.6 with $t=6$ to the row $(a,b)=(6,6)$, $\lambda=1$ of Table 3. ∎

### 8.6. Source of the matrices

The bound for $c_6$ in Corollary 8.7 is due to Pinho [16], and we claim no improvement. The value listed in [14] is $8280981029/(250\cdot10^{12})$, which is smaller than ours by $221/(250\cdot10^{12})$. Pinho's documentation records a remaining slack of $112016854832021/(56\cdot10^{24})$ in his certificate, and the listed value plus this slack exceeds $3.31239261\cdot10^{-5}$. The additional digits in our bound are therefore already implicit in his work. His documentation describes the result as a candidate that has not been refereed and was prepared with AI agents. The proof above does not rely on his verification, since the matrices we use are checked from the beginning.

Our matrices for $R_6+B_6$ were obtained from Pinho's certificate. We formed Gram matrices from the factors for one colour, averaged them over the automorphisms of the types, added the matrices that correspond to each other under exchange of the colours, and rounded to integers. The matrices for the other values of $\lambda$ with $(a,b)=(6,6)$ were found by numerical optimization that started from these. The certificate files are public in the repository `rpinho/math-certificates`. We used the version of 3 November 2026. The repository has carried the MIT licence, with copyright 2026 by Ricardo Pinho, since 10 November 2026.

The matrices with $N=7$ were found by numerical semidefinite optimization, followed by symmetrization, rounding and a small shift of the diagonal. Flag algebra certificates on seven vertices are also the starting point of the working paper of Eriksson [8] on $K_7$ and $K_8$. The matrices for the last two rows of the table were found by optimization that started from those with $N=7$, after one additional root had been inserted. None of these numerical steps is part of the proof.

## 9. Seven vertices

Throughout this section we put

$$
T=\frac{2250}{10^{11}} . \tag{9.1}
$$

**Theorem 9.1.** Let a finite set carry a probability distribution and let $W$ be a symmetric matrix on it with entries in $[0,1]$. Then $R_7+B_7\ge T$. Consequently $c_7\ge 2250/10^{11}$, and for every symmetric measurable $W\colon[0,1]^2\to[0,1]$ the homomorphism densities of $K_7$ in $W$ and in $1-W$ have sum at least $T$.

### 9.1. Inputs and conventions

We work in the finite model. Labels are sampled independently from the given weights. Conditional on the labels, the edge between two positions is red with the probability given by $W$, independently for different pairs of positions. This includes pairs of positions with the same label, for which the diagonal entries of $W$ are used. All expectations ${\mathbb E}_x$, ${\mathbb E}_{x,y}$ are over independent labels with the given law.

The proof uses four inequalities from Theorem 8.1 and Table 3, the first one with a smaller constant. For every finite model,

$$
R_5+B_7\ge v_\ast ,\qquad \tfrac32R_6+B_6\ge v_{3/2},\qquad 2R_6+B_6\ge v_2,\qquad 3R_6+B_6\ge v_3, \tag{9.2}
$$

where the constants are

$$
10^{11}(v_\ast ,v_{3/2},v_2,v_3)=(1610000,\thinspace 3493000,\thinspace 3614000,\thinspace 3794000).
$$

Since $W$ is arbitrary, (9.2) also holds with the two colours exchanged, and for every other probability distribution on the same labels.

We say that a probability distribution on the labels is the law with *density proportional to* a function $f\ge0$ if it arises from the given one by multiplying the weights by $f$ and normalizing. If the total mass of $f$ is zero, the law is not defined. It then occurs only in terms that carry a power of this mass as a factor, and such terms are read as zero.

Several steps below have predecessors. The passage from six to seven vertices by counting how an additional vertex is joined to a clique, and the interpolation between inequalities with different weights on the two colours, build on Tiruviluamala [21]. The use of the mixed neighbourhood of an edge, that is, of the vertices joined in red to one end and in blue to the other, is related to Arifuddin [1]. The main further steps are the count of partial incidences in Lemmas 9.5 and 9.6, the reweighting by codegrees in Lemma 9.8 and the exchange in Lemma 9.9.

### 9.2. Optimal weights

We first bound a clique probability by the next smaller one.

**Lemma 9.2.** In every finite model $R_i\le R_{i-1}^{i/(i-1)}$ and $B_i\le B_{i-1}^{i/(i-1)}$ for $i\ge3$.

*Proof.* Take as independent coordinates the $i$ labels and one uniform variable for each pair of positions, which decides the colour of that edge. For $1\le j\le i$ let $f_j$ be the indicator that all positions other than $j$ span a red clique. Every edge lies in $i-2\ge1$ of these faces, so $\prod_jf_j$ is the indicator of a red clique on all $i$ positions. A label occurs in $i-1$ of the factors and an edge variable in $i-2$ of them. We integrate one coordinate after the other and use Hölder's inequality with exponent $i-1$ each time, where missing factors are replaced by $1$. This replaces every factor by its partial $L^{i-1}$ norm. At the end we obtain ${\mathbb E}\prod_jf_j\le\prod_j\lVert f_j\rVert_{i-1}=R_{i-1}^{i/(i-1)}$. The blue case is the same. ∎

Fix $W$. The function $R_7+B_7$ of the weights is continuous, so it attains its minimum on the probability simplex. It suffices to prove the first claim of Theorem 9.1 for minimizing weights. We remove all labels of weight zero and write $M=R_7+B_7$ for the minimum. Let $Q_R(x)$ and $Q_B(x)$ be the conditional probabilities that seven positions span a red, respectively blue, clique, given that the first label is $x$.

**Lemma 9.3.** For the minimizing weights, $Q_R(x)+Q_B(x)=M$ for every label $x$.

*Proof.* As a polynomial in the weights $w_x$, the function $R_7+B_7$ is homogeneous of degree seven, and by symmetry of the positions its partial derivative with respect to $w_x$ is $7(Q_R(x)+Q_B(x))$. All weights are positive, so weight can be moved in either direction between two labels, and at the minimum the derivative of such a move is zero. Hence $Q_R(x)+Q_B(x)$ does not depend on $x$. Its average is $R_7+B_7=M$. ∎

From now on we fix the minimizing weights and suppose for a contradiction that

$$
M\lt T . \tag{9.3}
$$

Since $(11/200)^6\gt 2.76\cdot10^{-8}\gt T$, this gives $M^{1/6}\lt 11/200$.

Let $d_x={\mathbb E}_zW_{xz}$ be the red degree of $x$ and put $m=m(x)=\max(d_x,1-d_x)\ge\frac12$. An *orientation* at $x$ is the choice of one of the two colours. The colour of larger degree gives the majority orientation and the other one the minority orientation, with ties broken arbitrarily. For an orientation we call the chosen colour red and the other one blue, so that $R_i$, $B_i$ and the word red refer to the chosen colour. Let $d$ be the probability of joining $x$ in the chosen colour, and let $H$ be the law of a label conditional on this event. We put

$$
(d,q)=(m,2m-1)\enspace \text{(majority)},\qquad (d,q)=(1-m,0)\enspace \text{(minority)}. \tag{9.4}
$$

A sum $\sum$ without an index is over the two orientations at $x$. The number $d^6R_6(H)$ is the one of $Q_R(x),Q_B(x)$ that belongs to the chosen colour. We write $Q_{\mathrm{opp}}(x)$ for the other one. It is computed in the original model, not in $H$.

The eight-cliques are bounded as follows. By Lemma 9.2 in $H$, and since the two numbers $d^6R_6(H)$ at $x$ are nonnegative with sum $M$ and so are at most $M$,

$$
R_8+B_8={\mathbb E}_x\sum d^7R_7(H)\le{\mathbb E}_x\sum\bigl(d^6R_6(H)\bigr)^{7/6}\le M^{1/6}M\le\tfrac{11}{200}M . \tag{9.5}
$$

### 9.3. Incidences with a clique at the root

We define two functions, where $a_+=\max(a,0)$:

$$
L(d)=\max\Bigl(\frac3{100},\frac6{25}-\frac7{10}\lvert 2d-1\rvert\Bigr)+\frac7{10}(1-2d)_+,\qquad \psi(m)=m+L(m). \tag{9.6}
$$

The function $L$ is at least $3/100$. It is nonincreasing on $[0,1]$: it equals $\frac3{100}+\frac7{10}(1-2d)$ for $d\le\frac7{20}$ and $\frac6{25}$ for $\frac7{20}\le d\le\frac12$, and for $d\ge\frac12$ only the first term remains. The maximum in (9.6) depends only on $\lvert 2d-1\rvert$, so $L(1-m)-L(m)=\frac7{10}(2m-1)$ for $m\ge\frac12$.

Let $D$ be the probability that seven positions span a monochromatic clique whose first position is joined to an eighth position in the other colour, that is,

$$
D={\mathbb E}_x\bigl[(1-d_x)Q_R(x)+d_xQ_B(x)\bigr]. \tag{9.7}
$$

**Lemma 9.4.** We have

$$
M\thinspace {\mathbb E}\psi(m)=D+{\mathbb E}_x\sum\Bigl[\frac3{10}\thinspace q\thinspace d^6R_6(H)+L(d)\thinspace Q_{\mathrm{opp}}(x)\Bigr].
$$

*Proof.* We expand the right side at one label $x$. The clique probability $Q$ of the majority colour has the coefficient $1-m$ from (9.7), the coefficient $\frac3{10}(2m-1)$ from the majority orientation, and $L(1-m)$ from the minority orientation, for which it is $Q_{\mathrm{opp}}$. The sum is $1-m+\frac3{10}(2m-1)+\frac7{10}(2m-1)+L(m)=m+L(m)$. The clique probability of the minority colour has the coefficient $m+L(m)$, because $q=0$ in the minority orientation. Hence the right side at $x$ is $\psi(m)(Q_R(x)+Q_B(x))$. This is $\psi(m)M$ by Lemma 9.3. ∎

In an orientation at $x$ and for a label $y$ sampled from $H$, let $s=s(y)$ be the red degree of $y$ in the model $H$. Let $U$ and $V$ be the laws of a label sampled from $H$ conditional on being joined to $y$ in red, respectively in blue. The colour names in $U$ and $V$ are those of the orientation at $x$. We also put

$$
\beta=\min\Bigl(\frac{7q}{25d},\frac2{25}\Bigr)\enspace \text{ if }d\gt 0,\qquad \beta=0\enspace \text{ if }d=0 . \tag{9.8}
$$

By definition $0\le\beta\le\frac2{25}$ and $\beta d\le\frac{7q}{25}$.

**Lemma 9.5.** We have

$$
\begin{gathered}D\ge\frac{M-R_8-B_8}7+{\mathbb E}_x\sum d^7\Bigl[\frac67B_7(H)+(5-5\beta)\thinspace {\mathbb E}_{y\in H}(1-s)^6R_6(V)\\ +\beta\thinspace {\mathbb E}_{y\in H}s^5(5-6s)R_5(U)\Bigr].\end{gathered}
$$

*Proof.* Consider seven positions that span a red clique and an extra position, and let $J$ be the number of red edges between them. By symmetry of the seven positions, the first term of (9.7) is the expectation of the indicator of the clique times $(7-J)/7$. For $0\le J\le7$ we split this factor as

$$
\frac{7-J}7=\frac17{\mathbf 1}_{J\lt 7}+\frac{(6-J)_+}7 .
$$

The first part contributes $(R_7-R_8)/7$, because $J=7$ means that all eight positions span a red clique.

In the second part consider $J=0$, where the factor is $\frac67$. The extra position is joined in blue to all seven clique positions. We take it as the root $x$, with blue as the chosen colour. The seven positions are then sampled from $H$ and span a clique in the colour that is not chosen. This gives $\frac67d^7B_7(H)$ in this orientation.

Now let $J\ge1$. We divide the factor $(6-J)_+/7$ equally among the $J$ clique positions that are joined in red to the extra position, and take such a position as the root $x$, with red as the chosen colour. By exchangeability we may fix the root to be the first position and multiply by seven. The other six clique positions and the extra position are all joined to $x$ in red, so they are seven samples from $H$, with the factor $d^7$. Let $j=J-1$ be the number of red edges between the extra position and the six remaining clique positions. The remaining factor is

$$
f(j)=7\cdot\frac1J\cdot\frac{(6-J)_+}7=\frac{(5-j)_+}{j+1}.
$$

We claim that

$$
f(j)\ge(5-5\beta){\mathbf 1}_{j=0}+\beta(5-j)\qquad(0\le j\le6).
$$

For $j=0$ both sides are $5$. For $1\le j\le4$ the claim is $\beta\le\frac1{j+1}$, which follows from $\beta\le\frac15$. For $j\ge5$ the right side is at most zero.

It remains to multiply the right side of the claim by the indicator that the six positions span a red clique and to take expectations in $H$. For the first term let $y$ be the extra position. All six clique positions are joined to it in blue, which gives ${\mathbb E}_{y\in H}(1-s)^6R_6(V)$. The indicator of the clique alone has expectation $R_6(H)={\mathbb E}_{y\in H}s^5R_5(U)$, where $y$ is the first clique position. The expectation of $j$ times this indicator is $6\thinspace {\mathbb E}_{y\in H}s^6R_5(U)$: here $y$ is a designated clique position that is joined in red to the extra position, and the five other clique positions are joined to $y$ in red as well. Together the second term gives $\beta\thinspace {\mathbb E}_{y\in H}s^5(5-6s)R_5(U)$.

The second term of (9.7) is treated in the same way with the colours exchanged. The sum of the two contributions is the stated bound. ∎

### 9.4. Incidences inside a neighbourhood

Conditioning on the first position of a clique gives the identities

$$
R_6(H)={\mathbb E}_{y\in H}s^5R_5(U),\qquad B_7(H)={\mathbb E}_{y\in H}(1-s)^6B_6(V). \tag{9.9}
$$

In the majority orientation we also use a second lower bound for $B_7(H)$. It depends on the optimality of the weights and on (9.3), and it does not hold for every finite model.

**Lemma 9.6.** In the majority orientation at any label,

$$
B_7(H)\ge\frac{49}{50}\thinspace {\mathbb E}_{y\in H}\Bigl[s^7B_7(U)+\frac76(1-s)^7B_6(V)\Bigr].
$$

*Proof.* Consider seven positions in $H$ that span a blue clique and an extra position in $H$. Now let $J$ be the number of blue edges between them. For $0\le J\le7$ we have

$$
1\ge{\mathbf 1}_{J=0}+\frac J7+\frac17{\mathbf 1}_{1\le J\le6}.
$$

We multiply by the indicator of the clique and take expectations. If $J=0$, we condition on the extra position $y$ and obtain ${\mathbb E}_{y\in H}s^7B_7(U)$. For the term $J/7$ we condition on a designated clique position $y$. The extra position and the six other clique positions are joined to $y$ in blue, which gives ${\mathbb E}_{y\in H}(1-s)^7B_6(V)$. The last indicator is $1-{\mathbf 1}_{J=0}-{\mathbf 1}_{J=7}$, and for $J=7$ all eight positions span a blue clique. After rearranging,

$$
\frac67B_7(H)\ge\frac67\thinspace {\mathbb E}_{y\in H}s^7B_7(U)+{\mathbb E}_{y\in H}(1-s)^7B_6(V)-\frac17B_8(H). \tag{9.10}
$$

We bound $B_8(H)$. For a label $y$, the number $(1-s)^6B_6(V)$ is the probability in $H$ of a blue seven-clique with first label $y$. If we write it as an expectation over the original weights, then each of the six other positions carries a factor equal to its probability of joining $x$ in the chosen colour, divided by $d$. These probabilities are at most one, so $(1-s)^6B_6(V)\le d^{-6}Q_{\mathrm{opp}}^{x}(y)$, where $Q_{\mathrm{opp}}^{x}(y)$ is the clique probability at $y$ in the original model in the colour not chosen at $x$. By Lemma 9.3 this is at most $M/d^6$. With Lemma 9.2 in $V$ and $d\ge\frac12$ we get

$$
B_8(H)={\mathbb E}_{y\in H}(1-s)^7B_7(V)\le{\mathbb E}_{y\in H}\bigl((1-s)^6B_6(V)\bigr)^{7/6}\le\frac{M^{1/6}}d\thinspace B_7(H)\le\frac{11}{100}B_7(H).
$$

We insert this into (9.10) and multiply by $\frac76$. The left side becomes $\bigl(1+\frac{11}{600}\bigr)B_7(H)$, and $\frac{600}{611}\ge\frac{49}{50}$. ∎

We now collect the terms. Let $b=b(m)\in[0,1]$ be a number that depends only on $m$. It will be chosen in Section 9.7. In the majority orientation we use Lemma 9.6 with weight $b$ and the second identity in (9.9) with weight $1-b$. In the minority orientation we put $b=0$ and use only the identity. We define

$$
\kappa=\frac{44}{25},\qquad \omega=\frac{49}{25}\enspace \text{(majority)},\qquad\omega=\frac{59}{25}\enspace \text{(minority)}, \tag{9.11}
$$

and the functions

$$
\begin{align}P(d,q,s,b)&=d^6s^5\thinspace v_\ast \min\Bigl(\frac3{10}q+\beta d(5-6s),\enspace \frac{21}{25}\thinspace b\thinspace d\thinspace s^2\Bigr), \tag{9.12}\\ Y(b,s)&=\frac67(1-b)+\frac{49}{50}\thinspace b(1-s), \tag{9.13}\\ \Psi_\omega(Y)&=\min\bigl\lbrace v_3Y,\enspace (3v_2-2v_3)Y+(v_3-v_2)\omega\bigr\rbrace . \tag{9.14}\end{align}
$$

**Lemma 9.7.** In each orientation with $d\gt 0$,

$$
\begin{gathered}\frac3{10}q\thinspace d^6R_6(H)+d^7\Bigl[\frac67B_7(H)+(5-5\beta)\thinspace {\mathbb E}_{y\in H}(1-s)^6R_6(V)+\beta\thinspace {\mathbb E}_{y\in H}s^5(5-6s)R_5(U)\Bigr]\\ \ge{\mathbb E}_{y\in H}\Bigl[P(d,q,s,b)+d^7(1-s)^6\Bigl(\Psi_\omega(Y(b,s))+\frac32\kappa R_6(V)\Bigr)\Bigr].\end{gathered}
$$

*Proof.* We insert the lower bound for $B_7(H)$ and use (9.9) for $R_6(H)$. The terms in $U$ are

$$
{\mathbb E}_{y\in H}d^6s^5\bigl[k_1R_5(U)+k_2B_7(U)\bigr],\qquad k_1=\frac3{10}q+\beta d(5-6s),\quad k_2=\frac67\cdot\frac{49}{50}\thinspace b\thinspace d\thinspace s^2=\frac{21}{25}\thinspace b\thinspace d\thinspace s^2 .
$$

Since $5-6s\ge-1$ and $\beta d\le\frac7{25}q\le\frac3{10}q$, the coefficient $k_1$ is nonnegative, and so is $k_2$. Hence $k_1R_5(U)+k_2B_7(U)\ge\min(k_1,k_2)(R_5(U)+B_7(U))\ge v_\ast \min(k_1,k_2)$ by (9.2), and this gives $P$.

The terms in $V$ are ${\mathbb E}_{y\in H}d^7(1-s)^6[(5-5\beta)R_6(V)+Y(b,s)B_6(V)]$. In the majority orientation $5-5\beta\ge\frac{23}5$, and in the minority orientation $\beta=0$. Since $\frac32\kappa=\frac{66}{25}$, in both cases $5-5\beta\ge\omega+\frac32\kappa$. It remains to show that $\omega R_6+YB_6\ge\Psi_\omega(Y)$ in the model $V$. We have $0\le Y\le\frac{49}{50}$, so $\omega\ge2Y$. If $\omega\ge3Y$, then $\omega R_6+YB_6\ge Y(3R_6+B_6)\ge v_3Y$. If $2Y\le\omega\le3Y$, then

$$
\omega R_6+YB_6=(3Y-\omega)(2R_6+B_6)+(\omega-2Y)(3R_6+B_6)\ge(3Y-\omega)v_2+(\omega-2Y)v_3 ,
$$

and the right side is the second entry in (9.14). In each case the bound is one of the two entries, hence at least their minimum. ∎

The term $\frac32\kappa R_6(V)$ is kept for a second application of a six-clique inequality, which we prepare next.

### 9.5. Reweighting a mixed neighbourhood by codegrees

In this subsection we fix one of the two colours globally, call it red, and let $W$ be its matrix. For labels $x,y$ let

$$
u_{xy}={\mathbb E}_zW_{xz}W_{yz},\qquad v_{xy}={\mathbb E}_zW_{xz}(1-W_{yz})=d_x-u_{xy} \tag{9.15}
$$

be the red codegree and the mass of the mixed neighbourhood. Let $V_{xy}$ be the law with density proportional to $z\mapsto W_{xz}(1-W_{yz})$. In the red orientation at $x$, for $y$ sampled from $H$, this is the law $V$ of the previous subsections, and $v_{xy}=d_x(1-s)$. Since $y$ has density $W_{xy}/d_x$ in $H$, we have for every bounded function $K$ the identity

$$
{\mathbb E}_xd_x^7\thinspace {\mathbb E}_{y\in H}(1-s)^6K(x,y)={\mathbb E}_{x,y}W_{xy}v_{xy}^6K(x,y). \tag{9.16}
$$

We reweight the mixed neighbourhood by

$$
\rho_y(z)=\min\Bigl(1,\Bigl(\frac{L(d_y)}{\kappa u_{yz}}\Bigr)^{1/6}\Bigr),\qquad \rho_y(z)=1\enspace \text{ if }u_{yz}=0 . \tag{9.17}
$$

Since $L\ge\frac3{100}$, we have $0\lt \rho_y(z)\le1$. Let $a_{xy}={\mathbb E}_zW_{xz}(1-W_{yz})\rho_y(z)$, and let $\widehat V_{xy}$ be the law with density proportional to $z\mapsto W_{xz}(1-W_{yz})\rho_y(z)$. Then $a_{xy}\le v_{xy}$, and $a_{xy}=0$ exactly when $v_{xy}=0$.

**Lemma 9.8.** For every label $y$,

$$
L(d_y)\thinspace Q_B(y)\ge\kappa\thinspace {\mathbb E}_xW_{xy}\thinspace a_{xy}^6\thinspace B_6(\widehat V_{xy}). \tag{9.18}
$$

Moreover,

$$
\frac32\kappa\thinspace {\mathbb E}_{x,y}W_{xy}v_{xy}^6R_6(V_{xy})+{\mathbb E}_yL(d_y)Q_B(y)\ge\kappa v_{3/2}\thinspace {\mathbb E}_{x,y}W_{xy}a_{xy}^6 . \tag{9.19}
$$

*Proof.* By definition of $\widehat V_{xy}$ we have

$$
a_{xy}^6B_6(\widehat V_{xy})={\mathbb E}_{z_1,\dots,z_6}\prod_{i=1}^6W_{xz_i}(1-W_{yz_i})\rho_y(z_i)\prod_{i\lt j}(1-W_{z_iz_j}).
$$

Fix $y,z_1,\dots,z_6$ and let $\sigma={\mathbb E}_xW_{xy}\prod_{i=1}^6W_{xz_i}$ be the mass of the labels joined in red to all of them. Then $\sigma\le u_{yz_i}$ for every $i$. We claim that

$$
\kappa\thinspace \sigma\prod_{i=1}^6\rho_y(z_i)\le L(d_y). \tag{9.20}
$$

This is clear if $\sigma=0$. If $\sigma\gt 0$, then all $u_{yz_i}$ are positive and $\rho_y(z_i)\le(L(d_y)/(\kappa\sigma))^{1/6}$ for each of the six indices. The product of these six bounds is $L(d_y)/(\kappa\sigma)$. We multiply (9.20) by $\prod_i(1-W_{yz_i})\prod_{i\lt j}(1-W_{z_iz_j})$ and average over $z_1,\dots,z_6$. The right side becomes $L(d_y)Q_B(y)$ and the left side becomes the right side of (9.18). Equal labels among the $z_i$ need no special treatment, since the factors belong to different pairs of positions.

For the second claim, the expansion of $a_{xy}^6R_6(\widehat V_{xy})$ analogous to the first display and $\rho_y\le1$ give $v_{xy}^6R_6(V_{xy})\ge a_{xy}^6R_6(\widehat V_{xy})$. We multiply this by $\frac32\kappa W_{xy}$, average over $x,y$, and add the average of (9.18) over $y$. The inequality $\frac32R_6+B_6\ge v_{3/2}$ for the law $\widehat V_{xy}$ gives (9.19). ∎

Each of the six positions $z_i$ contributes the bound by its own codegree $u_{yz_i}$, and (9.20) uses these six bounds at the same time.

We use (9.19) for both global choices of the colour called red. The coefficient $\frac32\kappa$ in Lemma 9.7 is the same for the majority and the minority orientation. Therefore the sum over the two orientations at each root can be rearranged as a sum over the two global choices, and by (9.16) the terms $\frac32\kappa R_6(V)$ of Lemma 9.7 give the first term of (9.19). The term $L(d_y)Q_B(y)$ is the summand $L(d)Q_{\mathrm{opp}}(y)$ of Lemma 9.4 for the orientation at $y$ whose chosen colour is the global one. Each of these summands is used exactly once.

### 9.6. Exchange of the two ends of an edge

The right side of (9.19) depends on the pair $x,y$. We now bound it by an average of a function of one orientation. Put

$$
\tau(d)=\frac{206}{1000}-\frac3{25}\Bigl(d-\frac12\Bigr)_+,\qquad \Phi(d,v)=\min\Bigl\lbrace d-v,\enspace \Bigl(\frac{L(d)\thinspace (d-v)_+^5}\kappa\Bigr)^{1/6}\Bigr\rbrace \tag{9.21}
$$

for $d\in[0,1]$ and real $v$. For $v\gt d$ this means $\Phi(d,v)=d-v\lt 0$. On $[0,1]$ both $\tau$ and $L$ are positive and nonincreasing. Finally we define

$$
J(d,s)=\kappa v_{3/2}\thinspace \tau(1-d)^5\bigl[6d\thinspace \Phi(1-d,d(1-s))-5(1-d)\thinspace \tau(1-d)\bigr]. \tag{9.22}
$$

**Lemma 9.9.** The sum over the two global choices of colour of the right side of (9.19) is at least ${\mathbb E}_x\sum{\mathbb E}_{y\in H}J(d,s)$. For $d=0$ the inner expectation denotes the constant $J(0,s)=-5\kappa v_{3/2}\tau(1)^6$.

*Proof.* Fix the global colour. The tangent of the convex function $a\mapsto a^6$ at the point $\tau(d_y)$ gives $a_{xy}^6\ge\tau(d_y)^5(6a_{xy}-5\tau(d_y))$. We multiply by $W_{xy}$ and integrate over $x$:

$$
{\mathbb E}_{x,y}W_{xy}a_{xy}^6\ge{\mathbb E}_y\Bigl[6\tau(d_y)^5\thinspace {\mathbb E}_xW_{xy}a_{xy}-5d_y\tau(d_y)^6\Bigr]. \tag{9.23}
$$

In $W_{xy}a_{xy}={\mathbb E}_zW_{xy}W_{xz}(1-W_{yz})\rho_y(z)$ only $W_{xy}W_{xz}$ depends on $x$, and its integral is $u_{yz}$. By (9.17), $u_{yz}\rho_y(z)=\min\lbrace u_{yz},(L(d_y)u_{yz}^5/\kappa)^{1/6}\rbrace$. With the notation

$$
\bar v_{zy}={\mathbb E}_x(1-W_{zx})W_{yx}=d_y-u_{yz}
$$

we therefore have

$$
{\mathbb E}_xW_{xy}a_{xy}={\mathbb E}_z(1-W_{yz})\thinspace u_{yz}\rho_y(z)={\mathbb E}_z(1-W_{yz})\thinspace \Phi(d_y,\bar v_{zy}). \tag{9.24}
$$

Next we show that $K(d,v)=\tau(d)^5\Phi(d,v)$ satisfies

$$
K(d,v)+K(d',v')\ge K(d,v')+K(d',v)\qquad\text{if }d\ge d'\text{ and }v\ge v'. \tag{9.25}
$$

For fixed $d$ the function $K$ is continuous and piecewise smooth in $v$. Its slope is $-\tau(d)^5$ if $d-v\lt L(d)/\kappa$, and

$$
-\frac56\thinspace \tau(d)^5\Bigl(\frac{L(d)}{\kappa(d-v)}\Bigr)^{1/6}
$$

if $d-v\gt L(d)/\kappa$. Fix $v$. Since $\tau$ and $L$ are positive and nonincreasing, both expressions are nondecreasing in $d$. Since $d-v-L(d)/\kappa$ is strictly increasing in $d$, the only transition as $d$ increases is from the first expression to the second, where the slope jumps from $-\tau(d)^5$ up to $-\frac56\tau(d)^5$. Hence the slope in $v$ is nondecreasing in $d$ wherever it is defined. Integration over $[v',v]$ gives (9.25).

We apply (9.25) to the pairs $(d_y,\bar v_{zy})$ and $(d_z,\bar v_{yz})$. Since $\bar v_{zy}-\bar v_{yz}=d_y-d_z$, they are ordered in the same way, so

$$
K(d_y,\bar v_{zy})+K(d_z,\bar v_{yz})\ge K(d_y,\bar v_{yz})+K(d_z,\bar v_{zy}).
$$

We multiply by the symmetric weight $1-W_{yz}$ and average over $y,z$. On each side the two terms are exchanged by renaming $y$ and $z$, so

$$
{\mathbb E}_{y,z}(1-W_{yz})\thinspace \tau(d_y)^5\Phi(d_y,\bar v_{zy})\ge{\mathbb E}_{y,z}(1-W_{yz})\thinspace \tau(d_y)^5\Phi(d_y,\bar v_{yz}). \tag{9.26}
$$

Finally we read the result in the orientation at the root $y$ whose chosen colour is the global blue. There $d=1-d_y$. If $d\gt 0$, let $H(y)$ be the corresponding law, with density $(1-W_{yz})/d$, and for $z$ in $H(y)$ let $s$ be the degree of $z$ in $H(y)$ in the new chosen colour. Then

$$
\bar v_{yz}={\mathbb E}_x(1-W_{yx})W_{zx}=d(1-s),\qquad {\mathbb E}_z(1-W_{yz})k(z)=d\thinspace {\mathbb E}_{z\in H(y)}k(z)
$$

for every function $k$. By (9.23), (9.24) and (9.26), the right side of (9.19) is at least

$$
\kappa v_{3/2}\thinspace {\mathbb E}_y\thinspace {\mathbb E}_{z\in H(y)}\Bigl[6d\thinspace \tau(1-d)^5\Phi(1-d,d(1-s))-5(1-d)\tau(1-d)^6\Bigr]={\mathbb E}_y\thinspace {\mathbb E}_{z\in H(y)}J(d,s).
$$

If $d=0$, the first term vanishes and the second is constant, as stated. The two global choices of colour give the two orientations at each root, once each. ∎

### 9.7. The scalar inequality

For an orientation with the parameters (9.4) we set

$$
G=P(d,q,s,b)+d^7(1-s)^6\thinspace \Psi_\omega(Y(b,s))+J(d,s). \tag{9.27}
$$

The numbers $b(m)$ are as follows. Divide $[\frac12,1]$ into $150$ closed panels $[\frac12+\frac i{300},\frac12+\frac{i+1}{300}]$ with $0\le i\le149$. In the majority orientation $b(m)=b_i$ on the $i\text{th}$ panel, with $b_i$ from Table 4. At a common endpoint of two panels either value may be taken. In the minority orientation $b=0$.

| $i_0$ | $+0$ | $+1$ | $+2$ | $+3$ | $+4$ | $+5$ | $+6$ | $+7$ | $+8$ | $+9$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 2 | 6 | 9 | 13 | 17 | 21 | 24 | 28 | 32 | 36 |
| 10 | 40 | 43 | 47 | 51 | 55 | 59 | 63 | 67 | 71 | 72 |
| 20 | 73 | 74 | 75 | 76 | 77 | 78 | 73 | 71 | 73 | 74 |
| 30 | 75 | 76 | 77 | 78 | 79 | 80 | 81 | 82 | 83 | 84 |
| 40 | 85 | 86 | 87 | 87 | 88 | 89 | 90 | 90 | 91 | 92 |
| 50 | 92 | 93 | 93 | 94 | 95 | 95 | 96 | 96 | 97 | 97 |
| 60 | 98 | 98 | 99 | 99 | 99 | 100 | 100 | 100 | 100 | 100 |

**Table 4.** The integers $100\thinspace b_i$. The entry in the row $i_0$ and the column $+k$ belongs to $i=i_0+k$. For $70\le i\le149$ all entries are $100$.

**Proposition 9.10.** Let $\eta=-1100/10^{11}$. For every $m\in[\frac12,1]$ and every admissible value $b(m)$,

$$
\sum\min_{0\le s\le1}\bigl\lbrace G+\eta d^2s\bigr\rbrace \enspace \ge\enspace T\Bigl[\psi(m)-\frac{135}{1000}\Bigr]+\eta\thinspace (1-3m+3m^2), \tag{9.28}
$$

where the sum is over the majority and the minority orientation.

This is an inequality between explicit functions of $m$ and $s$. It is proved by an exact computation, which we describe in Section 9.8. We first deduce the theorem.

*Proof of Theorem 9.1.* Assume (9.3). By (9.5), $\frac17(M-R_8-B_8)\ge\frac17\cdot\frac{189}{200}M=\frac{135}{1000}M$. We combine Lemmas 9.4, 9.5, 9.7, 9.8 and 9.9 and obtain

$$
M\thinspace {\mathbb E}\Bigl[\psi(m)-\frac{135}{1000}\Bigr]\ge{\mathbb E}_x\sum{\mathbb E}_{y\in H}G . \tag{9.29}
$$

If $d=0$, then $G=J(0,s)$ does not depend on $s$, and the inner average denotes this constant. The other terms of that orientation vanish, and so does $d^2\thinspace {\mathbb E}_{y\in H}s$ below.
Expanding the products in the triangle probabilities gives Goodman's identity [9] in the form

$$
{\mathbb E}_x\sum d^2\thinspace {\mathbb E}_{y\in H}s=R_3+B_3=1-3\thinspace {\mathbb E}_xd_x(1-d_x)={\mathbb E}(1-3m+3m^2).
$$

We add $\eta$ times this identity to (9.29), bound the average over $y$ from below by the minimum over $s$, and use (9.28). This gives

$$
M\thinspace {\mathbb E}\Bigl[\psi(m)-\frac{135}{1000}\Bigr]+\eta\thinspace {\mathbb E}(1-3m+3m^2)\ge T\thinspace {\mathbb E}\Bigl[\psi(m)-\frac{135}{1000}\Bigr]+\eta\thinspace {\mathbb E}(1-3m+3m^2).
$$

The terms with $\eta$ cancel. Since $\psi(m)\ge\frac12+\frac3{100}\gt \frac{135}{1000}$, we get $M\ge T$, which contradicts (9.3). This proves $R_7+B_7\ge T$ for every finite model.

Now let the edges of $K_n$ be coloured with two colours, where $n\ge7$. We take uniform weights on the vertices, let $W$ be the indicator of red, and colour the diagonal arbitrarily. Seven independent samples are not distinct with probability at most $\binom72/n=21/n$. Hence the proportion of monochromatic seven-sets is at least $T-21/n$, and $c_7\ge T$ follows as $n\to\infty$. Finally let $W\colon[0,1]^2\to[0,1]$ be symmetric and measurable. We sample $n$ independent uniform points and colour each pair red with the probability given by $W$, independently. The expected proportion of monochromatic seven-sets is the sum of the densities of $K_7$ in $W$ and in $1-W$. It is at least $T-21/n$ for every $n$, so it is at least $T$. ∎

### 9.8. What is verified by computer

The computer is used for Proposition 9.10 and for the inputs (9.2), which are treated in Section 8. Two programs prove (9.28) on all $150$ panels. They share the integers $T,\eta,v_\ast ,v_{3/2},v_2,v_3$ (in units of $10^{-11}$) and $100b_i$, and they use different methods. Both use only integer arithmetic. We describe the methods and why they are sufficient. Write $e=1-d$ and

$$
\varphi(z,\ell)=\min\bigl(z,(\ell z_+^5/\kappa)^{1/6}\bigr),\qquad\text{so that}\quad \Phi(e,d(1-s))=\varphi\bigl(e-d(1-s),L(e)\bigr). \tag{9.30}
$$

#### First method: Bernstein coefficients

The interval $0\le s\le1$ is divided into $60$ equal parts, so that (9.28) is examined on rectangles in $(m,s)$. The functions $L(m)$ and $L(1-m)$ are affine on $[\frac12,1]$ except at $m=\frac{13}{20}$, the function $\beta d$ except at $m=\frac7{12}$, and $\tau(m)$, $\tau(1-m)$ are affine there. Both exceptional points are panel endpoints, so all these functions are affine on every panel.

For $\ell\gt 0$ the function $\varphi$ is jointly concave in $(z,\ell)$. For $z\ge0$ the second entry is a constant times a weighted geometric mean, and a minimum of concave functions is concave. For $z\le\ell/\kappa$ the function equals $z$, so it is linear near $z=0$, and concavity holds across this line. For fixed $s$ the arguments in (9.30) are affine in $m$ on a panel, and for fixed $m$ they are affine in $s$. Hence $\Phi(e,d(1-s))$ is concave in each variable separately, and on every rectangle it is at least the bilinear interpolant of lower bounds for its four corner values. The program rounds the corner values down to multiples of $10^{-10}$. The sixth roots are integer roots of rounded-down integers. In $G$ the function $\Phi$ has the factor $6\kappa v_{3/2}\thinspace d\thinspace \tau(e)^5\ge0$, so it may be replaced by this interpolant.

After this replacement, and after choosing one of the two entries in each of the minima $P$ and $\Psi_\omega$, the expression $G+\eta d^2s$ is a polynomial of degree at most seven in $m$ and in $s$ on each rectangle. We write it in the Bernstein basis of degree seven in each variable. For a product of seven affine factors that take the values $\alpha_i$ and $\alpha_i'$ at the two ends of an interval, the coefficient with index $j$ is the coefficient of $X^j$ in $\prod_i(\alpha_i+\alpha_i'X)$ divided by $\binom7j$. The Bernstein polynomials are nonnegative and have sum one. Hence a lower bound for a minimum of two polynomials is obtained by taking the smaller coefficient at each index, and this is done separately for $P$ and $\Psi_\omega$. For each orientation and each index of the variable $m$, the program takes the minimum of the coefficients over all indices of $s$ and all $60$ parts, with all divisions rounded down. This gives a polynomial in $m$ of degree at most seven that bounds $\min_s\lbrace G+\eta d^2s\rbrace$ from below on the panel. The program adds the two polynomials for the two orientations and checks that each of the eight coefficients is at least the corresponding coefficient of the right side of (9.28).

#### Second method: monotone boxes

Every panel is divided into $24$ equal boxes, which gives $3600$ boxes in $m$. In a given orientation let $[a,t]$ be the range of $d$ on a box. The terms of $G+\eta d^2s$ are bounded below for all $d\in[a,t]$ as follows.

- (i) $P$ and $d^7(1-s)^6\Psi_\omega$ are replaced by their values at $d=a$. This is allowed because they are nondecreasing in $d$ for fixed $s$ and $b$. For the first entry in $P$ we write

  $$
  \frac3{10}q+\beta d(5-6s)=\Bigl(\frac3{10}q-\beta d\Bigr)+6\beta d(1-s).
  $$

  In the majority orientation $\frac3{10}q-\beta d=\max\bigl(\frac q{50},\frac3{10}q-\frac2{25}d\bigr)$ and $\beta d=\min(\frac7{25}q,\frac2{25}d)$, and both are nonnegative and nondecreasing in $d$. In the minority orientation $P=0$.

- (ii) $\eta d^2s$ is replaced by $\eta t^2s$, since $\eta\lt 0$.

- (iii) In $J$ the term $-5\kappa v_{3/2}\thinspace e\thinspace \tau(e)^6$ is at least $-5\kappa v_{3/2}(1-a)\thinspace \tau(1-t)^6$.

- (iv) The function $\varphi$ is nondecreasing in both arguments, so $\Phi(e,d(1-s))\ge\varphi(z_0,\ell_0)$ with $z_0=1-t-t(1-s)$ and $\ell_0=L(1-a)$. The factor $d\thinspace \tau(1-d)^5$ is nondecreasing in $d$. Therefore the product $d\thinspace \tau(1-d)^5\thinspace \Phi(e,d(1-s))$, which occurs in $J$ with the positive factor $6\kappa v_{3/2}$, is at least the smaller of $a\thinspace \tau(1-a)^5\varphi(z_0,\ell_0)$ and $t\thinspace \tau(1-t)^5\varphi(z_0,\ell_0)$, whatever the sign of $\varphi$.

The bound in (iv) is concave in $s$, as a minimum of two concave functions. The right side of (9.28) is bounded above by the larger of the two endpoint values of the convex function $\psi$ and, as $\eta\lt 0$, by the value of $1-3m+3m^2$ at the left endpoint.

The interval $0\le s\le1$ is divided into $96$ equal parts. On each part the concave bound in (iv) is replaced by its chord, with endpoint values rounded down. The remaining terms are combinations of powers of $s$ or of $1-s$. Every nonnegative multiple of a fifth, sixth or seventh power is replaced by its tangent at the midpoint, and the nonpositive multiple of $s^6$ in $P$ by its chord. Here one uses $3v_2-2v_3=3254000/10^{11}\gt 0$ and $v_3-v_2=180000/10^{11}\gt 0$, so that both entries of $\Psi_\omega$, multiplied by $(1-s)^6$, have nonnegative coefficients. What remains on each part is a sum of minima of affine functions, which is concave, so it suffices to check the two endpoints. The minimum over $s$ is taken separately in the two orientations, as (9.28) requires.

Both programs confirm all the inequalities described here, and this proves Proposition 9.10.

### 9.9. Comparison with another proof

The bound $c_7\ge2231/10^{11}$ was released by jamesal1 [13] on 17 December 2026, with a formalization in Lean that relies on native evaluation for the finite checks. We know of no independent review of it, and we have not rerun its verification. Our proof does not use it. The two arguments have several ingredients in common. That proof also minimizes over the vertex masses, uses a mixed red and blue neighbourhood of an edge, and counts the incidences of an additional vertex with a clique. Its final step is different: it compares three neighbourhood counts on the same clique by a certificate on eleven vertices. Our proof has no certificate on more than eight vertices. It uses the codegree weights (9.17) and the exchange (9.26) to reduce the problem to the inequality (9.28) in two real variables. The two values differ by less than one percent.

## 10. Weighted inequalities for larger cliques

We now derive inequalities for the orders eight, nine and ten from those for smaller cliques. All inequalities have the form

$$
R_p+gB_q\enspace \ge\enspace T ,\qquad g,T\gt 0, \tag{10.1}
$$

and they are proved for every finite weighted model in the sense of Section 8. The two orders $p,q$ and the weight $g$ vary from row to row. A recurrence of this kind over weighted neighbourhoods, without the incidence corrections used below, appears in a working paper of Eriksson [8]. We combine it with counts of the edges between a clique and one additional vertex, as in Section 9. Here the two clique orders may be different, and the share of the count that is set aside depends on the degree of one endpoint of an edge.

### 10.1. Notation

Fix a finite weighted model with vertex set $X$, weights $\mu$ and red probabilities $W$. For $a,b\in X$ we write $W_{ab}=W(a,b)$. The red degree of a label $a$ is $x_a=\sum_v\mu(v)W_{av}$, and its blue degree is $y_a=1-x_a$. Expectations are over independent labels with law $\mu$. In the expectation of an expression in $x$ and $y$ these are the degrees of one random label.

For a label $a$ with $x_a\gt 0$ let $N_R(a)$ be the model with the same function $W$ and with weights $\mu(v)W_{av}/x_a$. For $y_a\gt 0$ let $N_B(a)$ be the model with weights $\mu(v)(1-W_{av})/y_a$. We write $R_i(N)$ and $B_i(N)$ for the clique probabilities in a model $N$. A product of a power of a degree and a clique probability in the corresponding neighbourhood is read as $0$ when the degree is $0$. For fixed $p,q$ we put

$$
H_R(a)=x_a^{p-1}R_{p-1}(N_R(a)),\qquad H_B(a)=y_a^{q-1}B_{q-1}(N_B(a)).
$$

These are the probabilities that $a$ and $p-1$ (respectively $q-1$) independent samples span a red (blue) clique. In particular ${\mathbb E} H_R=R_p$ and ${\mathbb E} H_B=B_q$.

A *valid inequality* is a quadruple $(i,j,w,v)$ with $i,j\ge2$ and $w,v\gt 0$ such that $R_i+wB_j\ge v$ in every finite weighted model. Exchanging the colours shows that $(j,i,1/w,v/w)$ is then valid as well. Let $\mathcal L$ be a finite list of valid inequalities that is closed under this exchange. For $a,b\ge2$ we consider the region

$$
\lbrace (r,s):\enspace r,s\ge0,\enspace r+ws\ge v\enspace \text{ for all }(i,j,w,v)\in\mathcal L\text{ with }i\ge a,\enspace j\ge b\rbrace ,
$$

and we let $V_{a,b}=V_{a,b}(\mathcal L)$ be the set of its vertices. We only use pairs $(a,b)$ for which at least one inequality of $\mathcal L$ with $i\ge a$ and $j\ge b$ exists. Since $R_i\le R_a$ and $B_j\le B_b$ for $i\ge a$ and $j\ge b$, the point $(R_a,B_b)$ of every finite weighted model lies in the region. The region is a closed convex polyhedron contained in the quadrant $r,s\ge0$. A linear form with nonnegative coefficients is bounded below on it and hence attains its minimum at a vertex. This gives the rule that we use repeatedly: for $\rho,\sigma\ge0$,

$$
\rho R_a+\sigma B_b\enspace \ge\enspace \min_{(r,s)\in V_{a,b}}(\rho r+\sigma s)\qquad\text{in every finite weighted model.} \tag{10.2}
$$

### 10.2. The two kinds of rows

Let $3\le p\le q$ and $g,T\gt 0$, and put $u=p/q\le1$. Let $h,k\ge1$ be integers with

$$
T\thinspace h^{p-1}\le u,\qquad T\thinspace k^{q-1}\le g . \tag{10.3}
$$

*Ordinary rows.* Put $(\alpha,\beta)=(1,1)$ if $h=1$ and

$$
(\alpha,\beta)=\frac{(p,\thinspace p-1)}{p-1+1/h}\qquad\text{if }h\ge2 .
$$

Define $(\alpha',\beta')$ in the same way with $(q,k)$ in place of $(p,h)$. The condition for an ordinary row is that

$$
\alpha r x^p+g\beta' s x^q+\beta r'(1-x)^p+g\alpha' s'(1-x)^q\enspace \ge\enspace T \tag{10.4}
$$

for all $x\in[0,1]$, all $(r,s)\in V_{p-1,q}$ and all $(r',s')\in V_{p,q-1}$.

*Mixed rows.* Here $h=k\ge2$. Let $K\gt 0$ and $L\ge0$, and define

$$
\begin{gathered}d=\frac{1-1/h}p,\qquad e=\frac{1-1/h}q,\qquad m=\frac{K(1-d-e)}{1+K},\\ d'=d+(1-u)m,\qquad z=e+\frac mK .\end{gathered}
$$

Since $p,q\ge3$ we have $d+e\lt 2/3$, so $m\gt 0$ and $z\gt e$. A short calculation gives

$$
z=\frac{1-d'+uKe}{1+uK},\qquad 1-d'-z=um\gt 0 . \tag{10.5}
$$

Indeed, $K(1-d-e)=(1+K)m$ gives $1-d-e=m/K+m$, and therefore $1-d'-z=1-d-(1-u)m-e-m/K=um$. The first identity in (10.5) follows from this and $z-e=m/K$. Hence $e\lt z\lt 1-d'\lt 1$. Put

$$
c=1-\frac1p,\qquad f=1-\frac1q .
$$

Let $A,B,I_0,I_1$ be real functions on $[0,1]$ with $0\le A\le c$ and $0\le B\le f$, and put

$$
D(x)=Lx(1-x)+xI_1(x)+(1-x)I_0(x).
$$

The conditions for a mixed row are the following. For all $x,t\in[0,1]$ and all $(r,s)\in V_{p-1,q-1}$,

$$
\begin{align}(p-2)\thinspace r\thinspace t^{p-1}+gK\bigl(f-B(x)\bigr)s\thinspace t^{q-1}&\enspace \ge\enspace Lt+I_1(x), \tag{10.6}\\ \bigl(c-A(x)\bigr)r\thinspace t^{p-1}+gK(q-2)\thinspace s\thinspace t^{q-1}&\enspace \ge\enspace Lt+I_0(x). \tag{10.7}\end{align}
$$

For all $x\in[z,1]$ and all $(r,s)\in V_{p-1,q}$,

$$
D(x)+(1+uK)(x-z)x^{p-1}r+gK\thinspace B(x)\thinspace x^qs\enspace \ge\enspace TK(x-e). \tag{10.8}
$$

For all $x\in[0,z)$, with $y=1-x$, and all $(r,s)\in V_{p,q-1}$,

$$
D(x)+A(x)\thinspace y^pr+g\Bigl(\frac1u+K\Bigr)(z-x)y^{q-1}s\enspace \ge\enspace \frac{T(y-d')}u . \tag{10.9}
$$

**Proposition 10.1.** Let $\mathcal L$ be a finite list of valid inequalities that is closed under exchange of the colours, let $3\le p\le q$ and $g,T\gt 0$, and assume (10.3).

- (i) If the condition (10.4) for an ordinary row holds, then $R_p+gB_q\ge T$ in every finite weighted model.

- (ii) If $h=k\ge2$ and the conditions (10.6)–(10.9) for a mixed row hold, then $R_p+gB_q\ge T$ in every finite weighted model.

- (iii) The inequality $R_p+gB_q\ge T$ holds in every finite weighted model for each of the $124$ rows $(p,q,g,T)$ described in Section 10.6, and in particular for each row of Table 5. The same is true for $R_q+g^{-1}B_p\ge T/g$.

Parts (i) and (ii) are proved in Sections 10.3 to 10.5. Part (iii) follows by induction over the rows. The starting inequalities and the order of the rows are given in Section 10.6, and the verification of the conditions in Section 10.7.

| $g$ | $(7,8)$ | $(8,9)$ | $(9,10)$ |
| --- | --- | --- | --- |
| | $10^{11}\thinspace T$ | $10^{15}\thinspace T$ | $10^{20}\thinspace T$ |
| $1$ | 7.6173 | 2.4092 | 1.5056 |
| $5/4$ | 9.5041 | 3.0109 | 1.8820 |
| $3/2$ | 11.384 | 3.6122 | 2.2583 |
| $2$ | 15.119 | 4.8139 | 3.0105 |
| $3$ | 21.857 | 7.1872 | 4.5123 |
| $5$ | 33.172 | 11.830 | 7.5050 |
| $10$ | 51.864 | 22.788 | 14.920 |
| $32$ | 86.944 | 64.211 | 46.580 |
| $128$ | 103.90 | 128.39 | 161.75 |

| $(p,q)$ | $g$ | $T$ |
| --- | --- | --- |
| $(7,7)$ | $3$ | $2.3770\cdot10^{-8}$ |
| $(8,8)$ | $1$ | $2.5740\cdot10^{-12}$ |
| $(8,8)$ | $2$ | $3.0993\cdot10^{-12}$ |
| $(9,9)$ | $1$ | $6.6483\cdot10^{-17}$ |
| $(9,9)$ | $2$ | $7.9740\cdot10^{-17}$ |
| $(10,10)$ | $1$ | $3.2223\cdot10^{-22}$ |

**Table 5.** Rows $R_p+gB_q\ge T$ of Proposition 10.1. On the left the pair $(p,q)$ is given at the head of the column. The printed values of $T$ are rounded down. The exact values are integer multiples of $10^{-45}$ and are contained in the supplementary data file, together with the other rows. Section 11 uses the rows on the left and those with $p=q$ and $g\ge2$.

**Corollary 10.2.** We have $c_8\ge257/10^{14}$, $c_9\ge664/10^{19}$ and $c_{10}\ge322/10^{24}$.

*Proof.* Apply Lemma 8.6 to the rows $(8,8)$, $(9,9)$ and $(10,10)$ of Table 5 with $g=1$. ∎

Section 11 improves all three bounds. The next lemma passes from finite models to measurable functions, as required for Theorem 1.2.

**Lemma 10.3.** Let $t\ge2$ and suppose that $R_t+B_t\ge v$ in every finite weighted model. Then for every symmetric measurable $W\colon[0,1]^2\to[0,1]$ the sum of the homomorphism densities of $K_t$ in $W$ and in $1-W$ is at least $v$.

*Proof.* Let $n\ge t$. Choose $n$ independent uniform points $\xi_1,\dots,\xi_n$ of $[0,1]$ and colour the pair $ij$ red with probability $W(\xi_i,\xi_j)$ and blue otherwise, independently over the pairs given the points. In this random colouring of $K_n$ a fixed $t$-set spans a monochromatic clique with probability equal to the sum $S$ of the two homomorphism densities. The expected proportion of monochromatic $t$-sets is therefore $S$. By Lemma 8.6 this proportion is always at least $v-\binom t2/n$. Let $n\to\infty$. ∎

### 10.3. A minimizing weight

**Lemma 10.4.** In every finite weighted model $R_{j+1}\le R_j^{1+1/j}$ and $B_{j+1}\le B_j^{1+1/j}$ for all $j\ge2$.

*Proof.* We first prove a general inequality. Let $F_1,\dots,F_n\ge0$ be bounded functions of finitely many independent random variables such that every variable occurs in at most $j$ of the functions. Then

$$
{\mathbb E}\prod_{i=1}^nF_i\enspace \le\enspace \prod_{i=1}^n\bigl({\mathbb E} F_i^{\thinspace j}\bigr)^{1/j}. \tag{10.10}
$$

We use induction on the number of variables. Take the expectation over one variable $\omega$ first, with the others fixed. Hölder's inequality with exponent $j$, applied to the at most $j$ functions that depend on $\omega$ and padded with the constant function $1$, bounds the partial expectation of their product by the product of the numbers $({\mathbb E}_\omega F_i^{\thinspace j})^{1/j}$. We replace each of these $F_i$ by $({\mathbb E}_\omega F_i^{\thinspace j})^{1/j}$. The new functions do not depend on $\omega$, no other variable occurs in more functions than before, and the numbers ${\mathbb E} F_i^{\thinspace j}$ have not changed. This proves (10.10).

Consider $j+1$ positions. As independent variables we take the $j+1$ labels and one uniform variable on $[0,1]$ for each pair of positions. The pair is red when this variable is below $W$ at the two labels. For each $j$-subset of the positions let $F_i$ be the indicator that it spans a red clique. A label occurs in $j$ of these $j+1$ functions and a pair variable in $j-1$ of them. The product of the $F_i$ is the indicator of a red $(j+1)$-clique, because every pair lies in some $j$-subset. By (10.10) we get $R_{j+1}\le(R_j^{1/j})^{j+1}$. The blue case is the same. ∎

**Lemma 10.5.** Let $3\le p\le q$, $u=p/q$ and $g,T\gt 0$, and assume (10.3). Suppose that $R_p+gB_q\lt T$ in some finite weighted model. Then there is a finite weighted model in which all weights are positive, $M:=R_p+gB_q\lt T$, and

$$
uH_R(a)+gH_B(a)=M-(1-u)R_p\qquad\text{for every label }a . \tag{10.11}
$$

In this model

$$
R_{p+1}\le \frac{R_p}h,\qquad B_{q+1}\le\frac{B_q}k . \tag{10.12}
$$

*Proof.* Keep $X$ and $W$ from the given model and regard $R_p+gB_q$ as a function of the weights. It is a polynomial, so it attains its minimum $M\lt T$ on the compact simplex of probability weights. We take a minimizing weight and delete the points of weight zero. This does not change $R_p$ and $B_q$, and the remaining weights still minimize on the smaller simplex.

The partial derivative of $R_p+gB_q$ with respect to the weight of $a$ is $pH_R(a)+qgH_B(a)$. This holds because all $p$ (respectively $q$) positions play the same role, also when labels are repeated. Since all weights are positive, moving a small mass between two labels in either direction is allowed, so these derivatives are equal for all $a$. If there is only one label there is nothing to prove. Dividing by $q$, we see that $uH_R(a)+gH_B(a)$ does not depend on $a$. Its mean is $uR_p+gB_q=M-(1-u)R_p$.

All terms are nonnegative and $u\le1$, so (10.11) gives $uH_R(a)\le M\lt T$ and $gH_B(a)\le M\lt T$. With (10.3) we obtain $H_R(a)\le T/u\le h^{1-p}$ and $H_B(a)\le T/g\le k^{1-q}$. We condition on the label of one position of a red $(p+1)$-clique and apply Lemma 10.4 with $j=p-1$ in the red neighbourhood. This gives

$$
R_{p+1}={\mathbb E}\bigl[x^pR_p(N_R)\bigr]\le{\mathbb E}\bigl[x^pR_{p-1}(N_R)^{p/(p-1)}\bigr]={\mathbb E}\bigl[H_R^{\thinspace p/(p-1)}\bigr]\le\frac1h\thinspace {\mathbb E} H_R=\frac{R_p}h .
$$

The blue inequality follows in the same way with $j=q-1$. ∎

### 10.4. Proof for ordinary rows

Suppose that Proposition 10.1(i) fails for some model. We take the model of Lemma 10.5. Sample $p$ positions and one extra position. Let $\mathcal C$ be the event that the $p$ positions span a red clique, and let $J$ be the number of red pairs between the extra position and these $p$ positions. Conditioning on the label of the first position we get

$$
{\mathbb E}[J{\mathbf 1}_{\mathcal C}]=p\thinspace {\mathbb P}(\mathcal C,\enspace \text{the extra position is joined in red to the first})=p\thinspace {\mathbb E}[xH_R],
$$

because the extra position is independent of the rest given that label. Conditioning on the label of the extra position we get ${\mathbb P}(\mathcal C,J=0)={\mathbb E}[y^pR_p(N_B)]$.

If $J\lt p$, then $J/(p-1)+{\mathbf 1}_{\lbrace J=0\rbrace }\le1$. If $J=p$, the left-hand side is $1+1/(p-1)$. The event $\mathcal C\cap\lbrace J=p\rbrace$ is a red $(p+1)$-clique. Together with (10.12) this gives

$$
\frac p{p-1}{\mathbb E}[xH_R]+{\mathbb E}[y^pR_p(N_B)]\enspace \le\enspace R_p+\frac{R_{p+1}}{p-1}\enspace \le\enspace \frac{p-1+1/h}{p-1}\thinspace R_p .
$$

For $h=1$ we use $J/p+{\mathbf 1}_{\lbrace J=0\rbrace }\le1$ instead. In both cases

$$
R_p\enspace \ge\enspace {\mathbb E}\bigl[\alpha xH_R+\beta y^pR_p(N_B)\bigr],\qquad B_q\enspace \ge\enspace {\mathbb E}\bigl[\alpha' yH_B+\beta' x^qB_q(N_R)\bigr],
$$

where the second inequality is the same statement for blue cliques. Since $xH_R=x^pR_{p-1}(N_R)$ and $yH_B=y^qB_{q-1}(N_B)$, we conclude

$$
M\enspace \ge\enspace {\mathbb E}\bigl[\alpha x^pR_{p-1}(N_R)+g\beta'x^qB_q(N_R)\bigr]+{\mathbb E}\bigl[\beta y^pR_p(N_B)+g\alpha'y^qB_{q-1}(N_B)\bigr].
$$

For each label we apply (10.2) to the model $N_R$ with $(a,b)=(p-1,q)$ and to the model $N_B$ with $(a,b)=(p,q-1)$. If one of the degrees is zero, the corresponding terms vanish and any vertex may be used. By (10.4) the sum of the two integrands is at least $T$ for every label. Hence $M\ge T$, a contradiction. This proves Proposition 10.1(i).

### 10.5. Proof for mixed rows

Suppose that Proposition 10.1(ii) fails for some model, and take the model of Lemma 10.5 with $h=k\ge2$.

*A multiplier at the root.* For a label with red degree $x$ and $y=1-x$ put

$$
H=\max\Bigl\lbrace \frac{y-d'}u,\enspace K(x-e)\Bigr\rbrace ,\qquad Q_R=uH-(y-d'),\qquad Q_B=H-K(x-e).
$$

Then $Q_R,Q_B\ge0$. The first function in the maximum decreases in $x$ and the second increases. By (10.5) both are equal to $m$ at $x=z$. Hence $H\ge m\gt 0$ everywhere, and

$$
\begin{aligned} x\ge z:&\quad H=K(x-e),& Q_B&=0,& Q_R&=(1+uK)(x-z);\\ x\le z:&\quad H=(y-d')/u,& Q_R&=0,& Q_B&=(1/u+K)(z-x). \end{aligned} \tag{10.13}
$$

We multiply (10.11) by $H$ and take expectations. This gives

$$
M\thinspace {\mathbb E} H={\mathbb E}\bigl[uH\thinspace H_R+gH\thinspace H_B\bigr]+(1-u)R_p\thinspace {\mathbb E} H .
$$

Here $uH=y-d'+Q_R$ and $H=K(x-e)+Q_B$. Moreover $(1-u)R_p\thinspace {\mathbb E} H\ge(1-u)mR_p={\mathbb E}[(1-u)m\thinspace H_R]$, and $d'-(1-u)m=d$. Therefore

$$
M\thinspace {\mathbb E} H\enspace \ge\enspace {\mathbb E}\bigl[(y-d)H_R+gK(x-e)H_B+Q_RH_R+gQ_BH_B\bigr]. \tag{10.14}
$$

*Incidence counts.* Let $\mathcal C$ and $J$ be as in Section 10.4. Then ${\mathbb E}[yH_R]$ is the probability that $\mathcal C$ holds and the extra position is joined in blue to the first position, so ${\mathbb E}[yH_R]={\mathbb E}[{\mathbf 1}_{\mathcal C}(p-J)/p]$. For $J\lt p$ we split the weight as $(p-J)/p=1/p+(p-1-J)/p$. The parts $1/p$ add up to $(R_p-R_{p+1})/p\ge dR_p={\mathbb E}[dH_R]$ by (10.12). From the remaining nonnegative parts we keep only those with $J=0$ and $J=1$. This gives

$$
{\mathbb E}[(y-d)H_R]\enspace \ge\enspace c\thinspace {\mathbb P}(\mathcal C,J=0)+\frac{p-2}p\thinspace {\mathbb P}(\mathcal C,J=1).
$$

Let $\mathcal C'$ be the event that $q$ positions span a blue clique, and let $J'$ be the number of blue pairs between them and an extra position. In the same way, using $k=h$,

$$
{\mathbb E}[(x-e)H_B]\enspace \ge\enspace f\thinspace {\mathbb P}(\mathcal C',J'=0)+\frac{q-2}q\thinspace {\mathbb P}(\mathcal C',J'=1).
$$

We write these probabilities as expectations over two independent labels $a,b$. Let

$$
t=t_{ab}=\sum_v\mu(v)W_{av}(1-W_{bv}).
$$

If $t\gt 0$, let $U=U_{ab}$ be the model with weights $\mu(v)W_{av}(1-W_{bv})/t$ and put

$$
P=t^{p-1}R_{p-1}(U),\qquad S=t^{q-1}B_{q-1}(U).
$$

If $t=0$, put $P=S=0$. For the red clique we let $a$ be the label of one of its positions and $b$ the label of the extra position. The other $p-1$ positions must be joined to $a$ in red. In the event $J=0$ all pairs at the extra position are blue. In the event $J=1$ the unique red neighbour of the extra position is one of $p$ positions with equal probability, and we let $a$ be its label. For the blue clique we let $b$ be the label of one of its positions and $a$ the label of the extra position. This gives

$$
\begin{aligned}{\mathbb P}(\mathcal C,J=0)&={\mathbb E}[(1-W_{ab})P],&{\mathbb P}(\mathcal C,J=1)&=p\thinspace {\mathbb E}[W_{ab}P],\\ {\mathbb P}(\mathcal C',J'=0)&={\mathbb E}[W_{ab}S],&{\mathbb P}(\mathcal C',J'=1)&=q\thinspace {\mathbb E}[(1-W_{ab})S].\end{aligned}
$$

The factors $p$ and $q$ cancel the denominators in the two bounds above. Hence

$$
\begin{gathered} {\mathbb E}\bigl[(y-d)H_R+gK(x-e)H_B\bigr]\\ \ge\enspace {\mathbb E}\Bigl[W_{ab}\bigl((p-2)P+gKf\thinspace S\bigr)+(1-W_{ab})\bigl(c\thinspace P+gK(q-2)S\bigr)\Bigr].\end{gathered} \tag{10.15}
$$

*Shares that depend on the external endpoint.* In (10.15) we set aside the part $A(x_b)$ of the coefficient $c$ and the part $B(x_a)$ of the coefficient $f$. In both cases the argument is the degree of the extra position, which does not belong to the clique. We can therefore sum over the label in the clique with the extra position fixed. This gives the identity

$$
{\mathbb E}\bigl[(1-W_{ab})A(x_b)P+gK\thinspace W_{ab}B(x_a)S\bigr] ={\mathbb E}\bigl[A(x)\thinspace y^pR_p(N_B)+gK\thinspace B(x)\thinspace x^qB_q(N_R)\bigr].
$$

No independence between the degrees $x_a$ and $x_b$ and the edge $ab$ is assumed. What remains on the right of (10.15) is

$$
{\mathbb E}\Bigl[W_{ab}\bigl((p-2)P+gK(f-B(x_a))S\bigr)+(1-W_{ab})\bigl((c-A(x_b))P+gK(q-2)S\bigr)\Bigr].
$$

Suppose that $t\gt 0$. We apply (10.2) to the model $U$ with the orders $(p-1,q-1)$. By (10.6) at $x=x_a$ and (10.7) at $x=x_b$, the first bracket is at least $Lt+I_1(x_a)$ and the second at least $Lt+I_0(x_b)$. If $t=0$ the same holds, since $p-1,q-1\ge2$ and the two conditions at $t=0$ say that $I_1\le0$ and $I_0\le0$. The slope $L$ is the same in both brackets. The expectation above is therefore at least

$$
{\mathbb E}\bigl[Lt_{ab}+W_{ab}I_1(x_a)+(1-W_{ab})I_0(x_b)\bigr]={\mathbb E}\bigl[Lxy+xI_1(x)+yI_0(x)\bigr]={\mathbb E} D(x).
$$

Here we used ${\mathbb E} t_{ab}=\sum_v\mu(v)x_v(1-x_v)$, which follows by summing over $a$ and $b$ first.

*Conclusion.* Inserting these bounds in (10.14) we obtain

$$
M\thinspace {\mathbb E} H\enspace \ge\enspace {\mathbb E}\bigl[D(x)+A(x)y^pR_p(N_B)+gK\thinspace B(x)x^qB_q(N_R)+Q_RH_R+gQ_BH_B\bigr]. \tag{10.16}
$$

We bound the integrand from below for each label. Let $x\ge z$. We drop the nonnegative term with $R_p(N_B)$. By (10.13) the rest is

$$
D(x)+(1+uK)(x-z)x^{p-1}R_{p-1}(N_R)+gK\thinspace B(x)x^qB_q(N_R),
$$

and (10.2) for $N_R$ with the orders $(p-1,q)$ together with (10.8) shows that it is at least $TK(x-e)=TH$. Let $x\lt z$. We drop the term with $B_q(N_R)$. The rest is

$$
D(x)+A(x)y^pR_p(N_B)+g(1/u+K)(z-x)y^{q-1}B_{q-1}(N_B),
$$

and (10.2) for $N_B$ with the orders $(p,q-1)$ together with (10.9) shows that it is at least $T(y-d')/u=TH$. Hence $M\thinspace {\mathbb E} H\ge T\thinspace {\mathbb E} H$. Since ${\mathbb E} H\ge m\gt 0$ we may divide, and $M\ge T$. This contradicts $M\lt T$ and proves Proposition 10.1(ii). ∎

### 10.6. Starting inequalities and order of the rows

The induction starts with the list $\mathcal L_0$ that contains the following inequalities and the ones obtained by exchanging the colours. From Theorem 8.1 we take

$$
\begin{gathered} R_3+B_7\ge\frac{5868}{10^6},\qquad R_4+B_7\ge\frac{224}{10^6},\qquad R_5+B_7\ge\frac{1604}{10^8},\qquad R_5+2B_7\ge\frac{2620}{10^8},\\ R_6+B_6\ge\frac{331239}{10^{10}},\qquad R_6+\frac j2B_6\ge\frac{v_j}{10^7}\quad(3\le j\le8),\\ (v_3,\dots,v_8)=(349,361,371,379,386,389). \end{gathered} \tag{10.17}
$$

The bound for $R_5+2B_7$ is twice the row for $\lambda R_5+B_7$ with $\lambda=\frac12$. The bound for $R_5+B_7$ is weaker than the value $16235/10^9$ obtained on eight vertices, from which it follows. Table 3 also contains a smaller value obtained on seven vertices, which is not the one used here. The bounds for $R_6+\frac j2B_6$ follow from the rows for $\lambda R_6+B_6$ with $\lambda=j/2$ by exchanging the colours. The constants are rounded down for $3\le j\le7$, and for $j=8$ we use $389$ in place of $392$. The bound for $R_6+B_6$ is also rounded down. From Theorem 9.1, which holds in every finite weighted model, we take

$$
R_7+B_7\ge\frac{2150}{10^{11}} . \tag{10.18}
$$

This is less than what is proved there, but it is enough for the rows of this section. Finally we use the elementary inequalities

$$
\binom j2R_2+B_j\ge1\quad(3\le j\le10),\qquad R_3+B_3\ge\frac14 . \tag{10.19}
$$

The first is the union bound, since $j$ positions that do not span a blue clique contain a red pair. For the second, a triangle that is not monochromatic has exactly two positions at which the two colours are different. The expected number of such positions is $3\thinspace {\mathbb E}[2x(1-x)]\le3/2$, so a triangle is not monochromatic with probability at most $3/4$. This last inequality is included in the programs, but the rows can be proved without it.

The $124$ rows are ordered by $q$, then by $p$, and then by $g$. Table 6 lists them. Let $\mathcal L_n$ be the list obtained from $\mathcal L_0$ by adding the first $n$ rows and the inequalities obtained from them by exchanging the colours, which are the quadruples $(q,p,1/g,T/g)$. The conditions for row $n$ are checked with the sets $V_{a,b}(\mathcal L_{n-1})$. By Proposition 10.1(i) or (ii), row $n$ is then valid if all inequalities in $\mathcal L_{n-1}$ are valid. The list $\mathcal L_0$ is valid by the results quoted above, whose proofs do not use this section. Induction on $n$ shows that all rows are valid. No row uses itself or a later row. The argument for a row applies the inequalities in $\mathcal L_{n-1}$ to reweighted models. This is legitimate because they have already been proved for every finite weighted model, and it is the reason why we always prove them in this generality.

| $(p,q)$, in this order | kind | values of $g$, in this order | rows |
| --- | --- | --- | --- |
| $(6,7)$ | ordinary | $\frac14,\frac12,1,\frac32,\frac95,2,\frac52,3,4,6$ | 10 |
| $(7,7)$ | mixed | $2,3,4,6,10$ | 5 |
| $(3,8)$ | ordinary | $1,2,8$ | 3 |
| $(4,8),(5,8)$ | ordinary | $1,2,8,32,128$ | 10 |
| $(6,8)$ | mixed | $1,3,8,32,128$ | 5 |
| $(7,8)$ | mixed | $1,\frac54,\frac32,2,3,5,10,32,128$ | 9 |
| $(8,8)$ | mixed | $1,2,3,5,10,24$ | 6 |
| $(3,9)$ | ordinary | $1,2,8$ | 3 |
| $(4,9),(5,9)$ | ordinary | $1,2,8,32,128$ | 10 |
| $(6,9),(7,9)$ | mixed | $1,3,8,32,128$ | 10 |
| $(8,9)$ | mixed | $1,\frac54,\frac32,2,3,5,10,32,128$ | 9 |
| $(9,9)$ | mixed | $1,2,3,5,10,24$ | 6 |
| $(3,10)$ | ordinary | $1,2,8$ | 3 |
| $(4,10),(5,10)$ | ordinary | $1,2,8,32,128$ | 10 |
| $(6,10),(7,10),(8,10)$ | mixed | $1,3,8,32,128$ | 15 |
| $(9,10)$ | mixed | $1,\frac54,\frac32,2,3,5,10,32,128$ | 9 |
| $(10,10)$ | mixed | $1$ | 1 |

**Table 6.** The order of the $124$ rows. There are $49$ ordinary and $75$ mixed rows. If a line contains several pairs $(p,q)$, all values of $g$ are treated for the first pair, then for the second, and so on.

*Data.* The supplementary data file contains one list of integers for each row, in the order of Table 6. An ordinary row is the list $[p,q,100g,10^{45}T,h,k]$. A mixed row is the list

$$
[p,q,100g,10^{45}T,h,10^{12}K,10^{45}L,\text{left table},\text{right table}].
$$

The left table refers to the variable $y$ on $[1-z,1]$ and has entries $[n,10^{12}A,10^{45}I_0]$. The right table refers to the variable $x$ on $[z,1]$ and has entries $[n,10^{12}B,10^{45}I_1]$. The integers $n$ in each table satisfy $0\le n_1\le n_2\le\cdots$ and the last one is $5000$. An entry describes the closed interval from the end of the preceding interval, or from the left end of the range for the first entry, to the point that divides the range in the ratio $n:(5000-n)$. The two tables thus cover $[1-z,1]$ and $[z,1]$.

These tables define the functions in the conditions for a mixed row. For $x\ge z$ the pair $(B(x),I_1(x))$ is taken from an entry of the right table whose interval contains $x$, and $(A(x),I_0(x))$ is the first entry of the left table. For $x\lt z$ the pair $(A(x),I_0(x))$ is taken from an entry of the left table whose interval contains $y=1-x$, and $(B(x),I_1(x))$ is the first entry of the right table. A first entry with $n=0$ describes an interval of length zero and only supplies these constant values. Each label thus has one pair of each kind. Conditions (10.6) and (10.7) are checked for every entry of the tables, and so they hold for all labels $a$ and $b$, whatever their degrees are.

### 10.7. Polynomial inequalities on intervals

For each row we have to check the following finite list of conditions.

- (1) The numerical conditions $3\le p\le q\le10$, $g,T\gt 0$, the inequalities (10.3) with $h,k\ge1$, and for mixed rows $h=k\ge2$, $K\gt 0$, $L\ge0$, together with $0\le A\le1-1/p$, $0\le B\le1-1/q$ and the order of the integers $n$ in every table.

- (2) The sets $V_{a,b}$, which are computed exactly from the inequalities in $\mathcal L_{n-1}$ as intersections of lines in the plane.

- (3) For an ordinary row, the polynomial inequality (10.4) in $x$ on $[0,1]$ for every pair of vertices. For a mixed row, the inequalities (10.6) and (10.7) in $t$ on $[0,1]$ for every entry and every vertex, and the inequalities (10.8) and (10.9) on the interval of each entry of positive length, for every vertex.

In (3) all functions $A,B,I_0,I_1$ are constant on the interval considered. Each condition says that a polynomial in one variable with rational coefficients, of degree at most $10$, is nonnegative on an interval with rational endpoints. We use three ways to prove such a statement. All of them are carried out with integers or rational numbers.

*Bernstein form.* An affine substitution transforms the interval to $[0,1]$. A polynomial $Q(v)=\sum_{i=0}^nq_iv^i$ can be written as

$$
Q(v)=\sum_{i=0}^nb_i\binom niv^i(1-v)^{n-i},\qquad b_i=\sum_{l=0}^i\frac{\binom il}{\binom nl}\thinspace q_l .
$$

If all $b_i$ are nonnegative, then $Q\ge0$ on $[0,1]$. If some $b_i$ is negative, we divide the interval into two halves. The coefficients for the halves are obtained by repeated averaging. Put $b_i^{(0)}=b_i$ and $b_i^{(l+1)}=(b_i^{(l)}+b_{i+1}^{(l)})/2$ for $0\le i\lt n-l$. Then the polynomials $Q(v/2)$ and $Q((1+v)/2)$ have the Bernstein coefficients

$$
b_0^{(0)},b_0^{(1)},\dots,b_0^{(n)}\qquad\text{and}\qquad b_0^{(n)},b_1^{(n-1)},\dots,b_n^{(0)} .
$$

The test is applied to both halves again, up to a fixed depth. If this depth is exceeded, the row is rejected. Acceptance is a proof, since each accepted interval has nonnegative coefficients and the accepted intervals cover $[0,1]$. After multiplication by a common denominator and by powers of two, only integers occur.

*Tangents and chords.* Every polynomial in (3) is the sum of a function that is convex on the interval considered and a concave term $L\thinspace \theta(1-\theta)$, where $\theta$ is the variable. The concave term is present only in (10.8) and (10.9). In (10.4), (10.6) and (10.7) the convexity is clear, since we have sums of powers of $x$, $1-x$ or $t$ with nonnegative coefficients and an affine function. In (10.8) and (10.9) there is in addition a nonnegative multiple of $(\theta-\theta_0)\theta^l$ on a part of the range $\theta\ge\theta_0\ge0$. The expansion of this function in powers of $\theta-\theta_0$ has nonnegative coefficients, so it is convex there. The convex part lies above its tangent at the midpoint of the interval, and the concave part lies above its chord. The sum of the tangent and the chord is affine. If it is nonnegative at both endpoints, the inequality holds on the interval. Otherwise the interval is bisected.

One program for this section computes the sets $V_{a,b}$ by testing all intersections of pairs of lines and uses the Bernstein form. The second program constructs the lower boundary of each region, the graph of a maximum of affine functions, by adding the lines in the order of their slopes, and uses tangents and chords. Both programs accept all $124$ rows in the order of Table 6 and add each row to the list only after it has been accepted. This completes the proof of Proposition 10.1(iii).

## 11. Exchanging the ends of an edge

In this section we prove the bounds for eight, nine and ten vertices in Theorem 1.2.

**Theorem 11.1.** In every finite weighted model

$$
R_8+B_8\enspace \ge\enspace \frac{304}{10^{14}},\qquad R_9+B_9\enspace \ge\enspace \frac{775}{10^{19}},\qquad R_{10}+B_{10}\enspace \ge\enspace \frac{383}{10^{24}} .
$$

Consequently $c_8\ge304/10^{14}$, $c_9\ge775/10^{19}$ and $c_{10}\ge383/10^{24}$.

The proof extends the argument of Section 9 to a family of weighted inequalities. We take a model with minimizing weights and count the edges between a monochromatic clique and one additional vertex. Two different inequalities $\lambda R_p+B_p\ge C$ and $\xi R_p+B_p\ge D$ are then applied to two versions of the mixed neighbourhood of an edge, one of which is reweighted by codegrees. The second version produces a term that depends on the degree at the wrong end of the edge. An exchange of the two ends corrects this, and a condition on a single degree remains.

### 11.1. The criterion

Let $n\ge4$ and put

$$
p=n-1,\qquad f=\frac pn .
$$

We use the following data.

- (a) A target $T\gt 0$ and an integer $h\ge2$ with $Th^p\le1$. We put $\delta=(1-1/h)/n$.

- (b) Numbers $\lambda,\xi,C,D\gt 0$ such that $\lambda R_p+B_p\ge C$ and $\xi R_p+B_p\ge D$ in every finite weighted model, and such that

  $$
  \kappa:=\frac{n-2-\lambda f}\xi\gt 0 .
  $$

- (c) A finite nonempty list of pairs $(g,A_g)$ of positive numbers such that $R_p+gB_n\ge A_g$ in every finite weighted model. Let $\mathcal V$ be the set of vertices of the region $\lbrace (r,s):r,s\ge0,\enspace r+gs\ge A_g\text{ for all }g\rbrace$.

- (d) A number $\alpha\in[0,1]$ and a positive, continuous, piecewise affine function $m$ on $[\frac12,1]$ with all slopes in $[-2(1-\alpha),0]$. We define a function $L$ on $[0,1]$ by

  $$
  L(1-x)=m(x),\qquad L(x)=m(x)+(1-\alpha)(2x-1)\qquad(\tfrac12\le x\le1). \tag{11.1}
  $$

- (e) A function $\beta\colon[\frac12,1]\to[0,f)$ and numbers $c\gt 0$ and $\ell\le0$.

The two formulas in (11.1) agree at $x=\frac12$. On $[0,\frac12]$ the slopes of $L$ are the negatives of slopes of $m$, and on $[\frac12,1]$ they are slopes of $m$ plus $2(1-\alpha)$. In both cases they lie in $[0,2(1-\alpha)]$. Hence $L$ is continuous, positive and nondecreasing, and its slopes lie in $[0,2]$.

For real $u$ and for $V\ge0$ let

$$
\Theta(u,V)=\min\Bigl\lbrace u,\enspace \max(u,0)^{1-1/p}\Bigl(\frac V\kappa\Bigr)^{1/p}\Bigr\rbrace . \tag{11.2}
$$

Thus $\Theta(u,V)=u$ if $u\le V/\kappa$, in particular if $u\le0$, and the second entry is the minimum if $u\gt V/\kappa$. We define the constants

$$
S=\frac C{4^p},\qquad \Lambda=\frac{p\thinspace c^{p-1}\kappa D}S,\qquad K=\frac{(p-1)\thinspace c^p\kappa D}S \tag{11.3}
$$

and, for $d,z\in[0,1]$ and $0\le b\le f$, the function

$$
G(d,b,z)=4^p(f-b)\thinspace d^nz^p-\ell d^2z+\Lambda d\thinspace \Theta\bigl(1-d-dz,L(d)\bigr). \tag{11.4}
$$

**Proposition 11.2.** Suppose that the data satisfy (a) to (e) and that for every $x\in[\frac12,1]$

$$
\begin{gathered} \min_{0\le z\le1}G\bigl(x,\beta(x),z\bigr)+\min_{0\le z\le1}G(1-x,0,z)+\ell x(1-x)-K\\ +\min_{(r,s)\in\mathcal V}\frac{\alpha(2x-1)x^p\thinspace r+\beta(x)x^n\thinspace s}S\enspace \ge\enspace \frac TS\bigl(x+m(x)-\delta\bigr).\end{gathered} \tag{11.5}
$$

Then $R_n+B_n\ge T$ in every finite weighted model.

The proof occupies Sections 11.2 to 11.6. The data for Theorem 11.1 are given in Section 11.7, and the verification of (11.5) is described in Section 11.8.

### 11.2. The stationary model and the two orientations

Suppose that the conclusion of Proposition 11.2 fails. We apply Lemma 10.5 with both clique orders equal to $n$, with $g=1$ and with $k=h$. Its hypothesis (10.3) is $Th^{n-1}\le1$, which is part of (a). We obtain a model with positive weights and

$$
M:=R_n+B_n\lt T,\qquad R_{n+1}+B_{n+1}\le\frac Mh, \tag{11.6}
$$

in which the probabilities that a label $a$ and $n-1$ independent samples span a red clique, respectively a blue clique, have the same sum $M$ for every $a$. We fix this model. Expectations are over independent labels $a,b,v$ with its law.

An *orientation* is a choice of one of the two colours. The chosen colour is called red and the other one blue, so that all colour names below depend on the orientation. In a given orientation let $W_{ab}$ be the probability of red, let $d_a={\mathbb E}_vW_{av}$ be the red degree of $a$, and let $N_a$ be the red neighbourhood, that is, the model with weights proportional to $W_{av}$. Let

$$
H_R(a)=d_a^{\thinspace p}R_p(N_a)
$$

be the probability that $a$ and $p$ independent samples span a red clique, and let $H_B(a)$ be the corresponding probability for blue. For labels $a,b$ let

$$
t_{ab}={\mathbb E}_vW_{av}(1-W_{bv}),
$$

and let $U_{ab}$ be the model with weights proportional to $W_{av}(1-W_{bv})$. As before, a product of a positive power of a mass and a clique probability in the corresponding model is read as $0$ if the mass is $0$. A sum $\sum$ without an index is over the two orientations. If a formula contains quantities of both orientations, those of the opposite orientation carry a prime. Thus

$$
W'_{ab}=1-W_{ab},\qquad d'_a=1-d_a,\qquad H'_R=H_B .
$$

For a label $a$ let $x=x_a=\max(d_a,1-d_a)\ge\frac12$. This number is the same in both orientations. It is not the red degree, which was denoted by $x$ in Section 10. The orientation in which $d_a=x_a$ is the majority orientation at $a$, and the other one is the minority orientation. If $d_a=\frac12$ we choose one of the two as the majority orientation. Let $H_{\mathrm{maj}}(a)$ and $H_{\min}(a)$ be the values of $H_R(a)$ in these two orientations. The choice of the model gives

$$
H_{\mathrm{maj}}(a)+H_{\min}(a)=M\qquad\text{for every label }a. \tag{11.7}
$$

**Lemma 11.3.** We have

$$
\begin{gathered}M\thinspace {\mathbb E}(x-\delta)\enspace \ge\enspace {\mathbb E}\bigl[(2x-1)H_{\mathrm{maj}}\bigr]+\sum{\mathbb E}_a\thinspace f\thinspace d_a^{\thinspace n}B_n(N_a)\\ +\sum{\mathbb E}_{a,b}W_{ab}\thinspace (n-2)\thinspace t_{ab}^{\thinspace p}R_p(U_{ab}).\end{gathered}
$$

*Proof.* By (11.7),

$$
Mx=(2x-1)H_{\mathrm{maj}}+(1-x)H_{\mathrm{maj}}+xH_{\min}=(2x-1)H_{\mathrm{maj}}+\sum(1-d_a)H_R(a).
$$

Fix an orientation. Sample $n$ positions and one extra position, let $\mathcal C$ be the event that the $n$ positions span a red clique, and let $J$ be the number of red pairs between the extra position and these $n$ positions. By symmetry of the $n$ positions,

$$
{\mathbb E}_a(1-d_a)H_R(a)={\mathbb E}\Bigl[{\mathbf 1}_{\mathcal C}\thinspace \frac{n-J}n\Bigr].
$$

For $J\lt n$ we write $\frac{n-J}n=\frac1n+\frac{n-1-J}n$. The event $\mathcal C\cap\lbrace J=n\rbrace$ is a red $(n+1)$-clique, so the parts $\frac1n$ contribute $(R_n-R_{n+1})/n$. Over the two orientations this gives

$$
\frac{M-R_{n+1}-B_{n+1}}n\enspace \ge\enspace \frac1n\Bigl(1-\frac1h\Bigr)M=\delta M
$$

by (11.6). The remaining weights $\frac{n-1-J}n$ are nonnegative for $J\lt n$. We drop them for $J\ge2$.

If $J=0$, the weight is $\frac{n-1}n=f$. Let $a$ be the label of the extra position. All $n$ clique positions are joined to $a$ in blue. The contribution is therefore the expectation of $f\thinspace (d'_a)^nB'_n(N'_a)$, which belongs to the opposite orientation. After summation over the two orientations we obtain the second term of the lemma.

If $J=1$, the weight is $\frac{n-2}n$. There are $n$ choices for the unique clique position that is joined to the extra position in red. Let $a$ be the label of this clique position and $b$ the label of the extra position. The other $p$ clique positions are joined to $a$ in red and to $b$ in blue. The probability of $\mathcal C\cap\lbrace J=1\rbrace$ is thus $n\thinspace {\mathbb E}_{a,b}W_{ab}t_{ab}^{\thinspace p}R_p(U_{ab})$, and the factor $n$ cancels. This gives the third term. ∎

### 11.3. A share for each root

We add $M\thinspace {\mathbb E} m(x)$ to both sides of Lemma 11.3. By (11.7) and (11.1), for every label,

$$
\begin{aligned}(2x-1)H_{\mathrm{maj}}+m(x)M &=\alpha(2x-1)H_{\mathrm{maj}}+\bigl[m(x)+(1-\alpha)(2x-1)\bigr]H_{\mathrm{maj}}+m(x)H_{\min}\\ &=\alpha(2x-1)H_{\mathrm{maj}}+\sum L(d_a)H_R(a).\end{aligned}
$$

In the last sum we rename the two orientations, which replaces $L(d_a)H_R(a)$ by $L(1-d_a)H_B(a)$. Hence

$$
\begin{gathered} M\thinspace {\mathbb E}(x+m(x)-\delta)\enspace \ge\enspace {\mathbb E}\bigl[\alpha(2x-1)H_{\mathrm{maj}}\bigr]+\sum{\mathbb E}_bL(1-d_b)H_B(b)\\ +\sum{\mathbb E}_a\thinspace f\thinspace d_a^{\thinspace n}B_n(N_a)+\sum{\mathbb E}_{a,b}W_{ab}(n-2)\thinspace t_{ab}^{\thinspace p}R_p(U_{ab}).\end{gathered} \tag{11.8}
$$

The second term on the right will be bounded in terms of a reweighted mixed neighbourhood, as in Lemma 9.8. The function $L$ of the present section is nondecreasing. It plays the role that $d\mapsto L(1-d)$ has for the nonincreasing function $L$ of Section 9. In a fixed orientation let

$$
u_{bv}={\mathbb E}_aW_{ab}W_{av},\qquad \rho_b(v)=\min\Bigl\lbrace 1,\Bigl(\frac{L(1-d_b)}{\kappa u_{bv}}\Bigr)^{1/p}\Bigr\rbrace , \tag{11.9}
$$

with $\rho_b(v)=1$ if $u_{bv}=0$. Since $L\gt 0$ we have $0\lt \rho_b(v)\le1$. Let

$$
\widehat t_{ab}={\mathbb E}_vW_{av}(1-W_{bv})\rho_b(v),
$$

and let $\widehat U_{ab}$ be the model with weights proportional to $W_{av}(1-W_{bv})\rho_b(v)$. Then $\widehat t_{ab}=0$ exactly when $t_{ab}=0$.

**Lemma 11.4.** In each orientation and for every label $b$,

$$
L(1-d_b)H_B(b)\enspace \ge\enspace \kappa\thinspace {\mathbb E}_aW_{ab}\thinspace \widehat t_{ab}^{\thickspace p}\thinspace B_p(\widehat U_{ab}).
$$

Moreover $\widehat t_{ab}^{\thickspace p}R_p(\widehat U_{ab})\le t_{ab}^{\thinspace p}R_p(U_{ab})$ for all labels $a,b$.

*Proof.* Fix $b$ and labels $v_1,\dots,v_p$, and let $\sigma={\mathbb E}_aW_{ab}\prod_{i=1}^pW_{av_i}$ be the probability that one more independent position is joined to all of them in red. Omitting factors that are at most one we see that $\sigma\le u_{bv_i}$ for every $i$. We claim that

$$
\kappa\thinspace \sigma\prod_{i=1}^p\rho_b(v_i)\enspace \le\enspace L(1-d_b). \tag{11.10}
$$

This is clear if $\sigma=0$. If $\sigma\gt 0$, then $\rho_b(v_i)\le(L(1-d_b)/(\kappa u_{bv_i}))^{1/p}\le(L(1-d_b)/(\kappa\sigma))^{1/p}$ for each of the $p$ indices, and the product of these bounds is $L(1-d_b)/(\kappa\sigma)$. We multiply (11.10) by the probability $\prod_i(1-W_{bv_i})\prod_{i\lt j}(1-W_{v_iv_j})$ of a blue clique on $b,v_1,\dots,v_p$ and average over $v_1,\dots,v_p$. The right side becomes $L(1-d_b)H_B(b)$. The left side becomes $\kappa$ times

$$
{\mathbb E}_aW_{ab}\thinspace {\mathbb E}_{v_1,\dots,v_p}\prod_iW_{av_i}(1-W_{bv_i})\rho_b(v_i)\prod_{i\lt j}(1-W_{v_iv_j})={\mathbb E}_aW_{ab}\thinspace \widehat t_{ab}^{\thickspace p}\thinspace B_p(\widehat U_{ab}).
$$

This is the first claim. The second one follows from the same expansion with $W_{v_iv_j}$ in place of $1-W_{v_iv_j}$, because $\rho_b\le1$. ∎

### 11.4. Two inequalities on two neighbourhoods

In the majority orientation at $a$ put $\beta_a=\beta(x_a)$, and in the minority orientation put $\beta_a=0$.

**Lemma 11.5.** We have

$$
\begin{gathered}M\thinspace {\mathbb E}(x+m(x)-\delta)\enspace \ge\enspace {\mathbb E}\bigl[\alpha(2x-1)H_{\mathrm{maj}}\bigr]+\sum{\mathbb E}_a\beta_ad_a^{\thinspace n}B_n(N_a)\\ +\sum{\mathbb E}_{a,b}W_{ab}\bigl[C(f-\beta_a)t_{ab}^{\thinspace p}+\kappa D\thinspace \widehat t_{ab}^{\thickspace p}\bigr].\end{gathered}
$$

*Proof.* In the third term on the right of (11.8) we set aside the part with coefficient $\beta_a$. For the rest we distinguish the label $b$ of the first of the $n$ positions of the blue clique in $N_a$. The other $p$ positions are joined to $a$ in red and to $b$ in blue, so

$$
d_a^{\thinspace n}B_n(N_a)={\mathbb E}_bW_{ab}\thinspace t_{ab}^{\thinspace p}B_p(U_{ab}).
$$

The factor $f-\beta_a$ depends only on $a$, and the identity can be multiplied by it. By (11.8) and Lemma 11.4 it remains to show that for all labels $a,b$

$$
(n-2)\thinspace t_{ab}^{\thinspace p}R_p(U_{ab})+(f-\beta_a)\thinspace t_{ab}^{\thinspace p}B_p(U_{ab})+\kappa\thinspace \widehat t_{ab}^{\thickspace p}B_p(\widehat U_{ab})\enspace \ge\enspace C(f-\beta_a)t_{ab}^{\thinspace p}+\kappa D\thinspace \widehat t_{ab}^{\thickspace p}. \tag{11.11}
$$

If $t_{ab}=0$, both sides are $0$. Let $t_{ab}\gt 0$. We apply $\lambda R_p+B_p\ge C$ to $U_{ab}$ with the multiplier $(f-\beta_a)t_{ab}^{\thinspace p}$, and $\xi R_p+B_p\ge D$ to $\widehat U_{ab}$ with the multiplier $\kappa\thinspace \widehat t_{ab}^{\thickspace p}$, with the same names of the colours. The terms with $R_p$ that are needed for this are

$$
\lambda(f-\beta_a)\thinspace t_{ab}^{\thinspace p}R_p(U_{ab})+\xi\kappa\thinspace \widehat t_{ab}^{\thickspace p}R_p(\widehat U_{ab})\enspace \le\enspace \bigl(\lambda(f-\beta_a)+\xi\kappa\bigr)t_{ab}^{\thinspace p}R_p(U_{ab})\enspace \le\enspace (n-2)\thinspace t_{ab}^{\thinspace p}R_p(U_{ab}).
$$

Here we used Lemma 11.4 and $\lambda f+\xi\kappa=n-2$. This proves (11.11). ∎

### 11.5. The exchange

We now bound the average of $\widehat t_{ab}$ from below by an average of a function of $d_a$ and $t_{ab}$.

**Lemma 11.6.** We have

$$
\sum{\mathbb E}_{a,b}W_{ab}\thinspace \widehat t_{ab}\enspace \ge\enspace \sum{\mathbb E}_{a,b}W_{ab}\thinspace \Theta\bigl(1-d_a-t_{ab},\thinspace L(d_a)\bigr).
$$

*Proof.* Fix an orientation. By (11.9) and (11.2), $u_{bv}\rho_b(v)=\Theta(u_{bv},L(1-d_b))$. Integrating over $a$ first we get

$$
{\mathbb E}_{a,b}W_{ab}\widehat t_{ab}={\mathbb E}_{b,v}(1-W_{bv})\thinspace u_{bv}\thinspace \rho_b(v)={\mathbb E}_{b,v}(1-W_{bv})\thinspace \Theta\bigl(u_{bv},L(1-d_b)\bigr).
$$

We express this in the opposite orientation. There $1-W_{bv}=W'_{bv}$ and $1-d_b=d'_b$, and

$$
u_{bv}={\mathbb E}_a(1-W'_{ab})(1-W'_{av})=1-d'_b-{\mathbb E}_aW'_{va}(1-W'_{ba})=1-d'_b-t'_{vb}.
$$

Renaming $b,v$ as $a,b$ and summing over the two orientations we obtain

$$
\sum{\mathbb E}_{a,b}W_{ab}\thinspace \widehat t_{ab}=\sum{\mathbb E}_{a,b}W_{ab}\thinspace \Theta\bigl(1-d_a-t_{ba},\thinspace L(d_a)\bigr). \tag{11.12}
$$

It remains to replace $t_{ba}$ by $t_{ab}$. We do this in each orientation separately.

For fixed $V\gt 0$ the function $u\mapsto\Theta(u,V)$ is continuous and piecewise smooth. Its derivative is

$$
\Theta_u(u,V)=1\quad\Bigl(u\lt \frac V\kappa\Bigr),\qquad \Theta_u(u,V)=\Bigl(1-\frac1p\Bigr)\Bigl(\frac V{\kappa u}\Bigr)^{1/p}\quad\Bigl(u\gt \frac V\kappa\Bigr),
$$

where the first case includes all $u\le0$. In the second case the derivative is less than $1-\frac1p$. Therefore $\Theta_u$ is nonincreasing in $u$ and nondecreasing in $V$, wherever it is defined.

Let $a,b$ be labels with $d_a\ge d_b$. From the definition, $t_{ab}-t_{ba}=d_a-d_b\ge0$. For every real $\tau$ we have $1-d_a-\tau\le1-d_b-\tau$ and $L(d_a)\ge L(d_b)$, so

$$
\Theta_u\bigl(1-d_a-\tau,L(d_a)\bigr)\enspace \ge\enspace \Theta_u\bigl(1-d_b-\tau,L(d_b)\bigr)
$$

for all $\tau$ outside a finite set. We integrate this over $\tau\in[t_{ba},t_{ab}]$ and rearrange. This gives

$$
\begin{gathered} \Theta\bigl(1-d_a-t_{ba},L(d_a)\bigr)+\Theta\bigl(1-d_b-t_{ab},L(d_b)\bigr)\\ \ge\enspace \Theta\bigl(1-d_a-t_{ab},L(d_a)\bigr)+\Theta\bigl(1-d_b-t_{ba},L(d_b)\bigr).\end{gathered} \tag{11.13}
$$

The inequality is symmetric in $a$ and $b$, so it holds for all pairs of labels. Since $W_{ab}=W_{ba}$, the two orders of the labels have the same weight. We multiply (11.13) by $W_{ab}$ and average over $a,b$. On each side the two terms have the same average, and we obtain

$$
{\mathbb E}_{a,b}W_{ab}\thinspace \Theta\bigl(1-d_a-t_{ba},L(d_a)\bigr)\enspace \ge\enspace {\mathbb E}_{a,b}W_{ab}\thinspace \Theta\bigl(1-d_a-t_{ab},L(d_a)\bigr).
$$

Together with (11.12) this proves the lemma. ∎

On the right side of the lemma the first argument of $\Theta$ may be negative. This is why $\Theta$ is defined for all real $u$. Lemma 11.6 contains no clique probabilities. It uses only that $L$ is positive and nondecreasing.

### 11.6. Reduction to one degree

*Proof of Proposition 11.2.* By convexity, $t^p\ge c^{p-1}(pt-(p-1)c)$ for all $t\ge0$. We apply this with the same $c$ to all numbers $t=\widehat t_{ab}$. For every pair $a,b$ the two orientations have the weights $W_{ab}$ and $1-W_{ab}$, so $\sum{\mathbb E}_{a,b}W_{ab}=1$. With (11.3) and Lemma 11.6 we get

$$
\sum{\mathbb E}_{a,b}W_{ab}\thinspace \kappa D\thinspace \widehat t_{ab}^{\thickspace p}\enspace \ge\enspace S\Bigl[\Lambda\sum{\mathbb E}_{a,b}W_{ab}\thinspace \Theta\bigl(1-d_a-t_{ab},L(d_a)\bigr)-K\Bigr]. \tag{11.14}
$$

Next we introduce the slope $\ell$. We claim that

$$
\sum{\mathbb E}_{a,b}W_{ab}\thinspace t_{ab}={\mathbb E}\bigl[x(1-x)\bigr]. \tag{11.15}
$$

In one orientation the summand is ${\mathbb E}_{a,b,v}W_{ab}W_{av}(1-W_{bv})$. The summand for the other orientation, written with the same $W$, is ${\mathbb E}_{a,b,v}(1-W_{ab})(1-W_{av})W_{bv}$, and by exchanging the names $a$ and $b$ it becomes ${\mathbb E}_{a,b,v}(1-W_{ab})W_{av}(1-W_{bv})$. The sum is ${\mathbb E}_{a,b,v}W_{av}(1-W_{bv})={\mathbb E}_vd_v(1-d_v)$, which is the right side of (11.15). We may therefore subtract $\ell t_{ab}$ in the average over $a,b$ if we add $\ell x(1-x)$ at the root. By (11.14), (11.15) and $C=4^pS$,

$$
\begin{gathered} \sum{\mathbb E}_{a,b}W_{ab}\bigl[C(f-\beta_a)t_{ab}^{\thinspace p}+\kappa D\thinspace \widehat t_{ab}^{\thickspace p}\bigr]\enspace \ge\enspace S\thinspace {\mathbb E}\bigl[\ell x(1-x)-K\bigr]\\ +S\sum{\mathbb E}_{a,b}W_{ab}\Bigl[4^p(f-\beta_a)t_{ab}^{\thinspace p}-\ell t_{ab}+\Lambda\thinspace \Theta\bigl(1-d_a-t_{ab},L(d_a)\bigr)\Bigr].\end{gathered} \tag{11.16}
$$

Fix an orientation and a label $a$, and write $d=d_a$. If $d=0$, then $W_{ab}=0$ for all $b$, and also $G(0,\beta_a,z)=0$. If $d\gt 0$, we write $t_{ab}=dz$. Here $0\le z\le1$ because $0\le t_{ab}\le d_a$. By (11.4) the last bracket in (11.16) is $d^{-1}G(d,\beta_a,z)$, and ${\mathbb E}_bW_{ab}=d$. In both cases the average over $b$ of $W_{ab}$ times this bracket is at least $\min_{0\le z\le1}G(d_a,\beta_a,z)$. The sum over the two orientations is therefore at least

$$
\min_zG\bigl(x,\beta(x),z\bigr)+\min_zG(1-x,0,z),\qquad x=x_a .
$$

It remains to consider the first two terms on the right of Lemma 11.5. In the majority orientation at $a$ we have $d_a=x\ge\frac12$ and $H_{\mathrm{maj}}(a)=x^pR_p(N_a)$, and $\beta_a=0$ in the minority orientation. The two terms contribute

$$
\alpha(2x-1)x^p\thinspace R_p(N_a)+\beta(x)x^n\thinspace B_n(N_a).
$$

The inequalities in (c) hold in every finite weighted model and hence in $N_a$, with the names of the colours of this orientation. The point $(R_p(N_a),B_n(N_a))$ lies in the region that defines $\mathcal V$. Since both coefficients are nonnegative, the expression is at least its minimum over the vertices in $\mathcal V$.

We insert these estimates into Lemma 11.5. By (11.5), multiplied by $S$, the total for each label $a$ is at least $T(x+m(x)-\delta)$. Hence

$$
M\thinspace {\mathbb E}(x+m(x)-\delta)\enspace \ge\enspace T\thinspace {\mathbb E}(x+m(x)-\delta).
$$

Here $x+m(x)-\delta\gt \frac12-\frac1n\gt 0$, so $M\ge T$. This contradicts (11.6). ∎

The condition $\ell\le0$ was not used in this proof. It is needed for the convexity arguments in Section 11.8.

### 11.7. The data and the proof of the bounds

For $n=8,9,10$ we take the targets $T$ of Theorem 11.1 and the parameters in Table 7.

| $n$ | $h$ | $\lambda$ | $\xi$ | $\ell$ | $\alpha$ | $m_0$ | $\theta$ | $c$ | $m_\ast$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 8 | 42 | 3 | 1 | $-9.153800$ | 0.618284 | 0.316422 | 0.845818 | 0.197250 | 0.113635 |
| 9 | 95 | 2 | 2 | $-4.694494$ | 0.445732 | 0.287106 | 0.943093 | 0.193757 | 0.139203 |
| 10 | 230 | 2 | 2 | $-5.084967$ | 0.354341 | 0.218436 | 0.425157 | 0.190181 | 0.133120 |

**Table 7.** Parameters for Theorem 11.1. All decimals are exact. The numbers $m_0,\theta,m_\ast$ define the function $m$ by (11.17).

The constants $C$ and $D$ are as follows. For $n=8$ we use the row $(7,7)$ with $g=3$ of Proposition 10.1, which gives $3R_7+B_7\ge C$ after an exchange of the colours, and $D=2250/10^{11}$ from Theorem 9.1. For $n=9$ and $n=10$ we have $\lambda=\xi=2$, and $C=D$ is the constant of the row $(8,8)$, respectively $(9,9)$, with $g=2$, again after an exchange of the colours. The list in (c) consists of the nine rows of Table 5 with orders $(p,n)$. In each case the set $\mathcal V$ has ten elements. All rows are used with their exact values, which are integer multiples of $10^{-45}$. None of these inequalities depends on the present section.

The interval $[\frac12,1]$ is divided into closed segments whose right endpoints are listed in Table 8. There are $27$, $20$ and $19$ segments for $n=8,9,10$. On each segment $\beta$ is constant, with the value in the table. At a common endpoint of two segments either value may be taken. At $x=\frac12$ and at each right endpoint $x$ we put

$$
m(x)=\max\bigl\lbrace m_\ast ,\enspace m_0-\theta(1-\alpha)(2x-1)\bigr\rbrace , \tag{11.17}
$$

and we interpolate linearly between these points. The function (11.17) has slopes $0$ and $-2\theta(1-\alpha)$. A slope of the interpolated function is an average of these, and $0\le\theta\le1$, so it lies in $[-2(1-\alpha),0]$. Moreover $m\ge m_\ast \gt 0$.

| | $n=8$ | | $n=9$ | | $n=10$ | |
| --- | --- | --- | --- | --- | --- | --- |
| | $10^6x$ | $10^6\beta$ | $10^6x$ | $10^6\beta$ | $10^6x$ | $10^6\beta$ |
| 1 | 531250 | 139303 | 531250 | 0 | 531250 | 0 |
| 2 | 546875 | 452736 | 562500 | 477611 | 562500 | 434328 |
| 3 | 562500 | 504975 | 578125 | 552791 | 593750 | 577611 |
| 4 | 578125 | 548507 | 593750 | 601437 | 609375 | 635820 |
| 5 | 585937 | 570273 | 609375 | 641238 | 625000 | 676119 |
| 6 | 593749 | 587686 | 625000 | 667772 | 640625 | 707462 |
| 7 | 601561 | 618159 | 640625 | 663349 | 656250 | 702985 |
| 8 | 609373 | 635572 | 656250 | 663349 | 671875 | 702985 |
| 9 | 617185 | 648631 | 671875 | 698728 | 687500 | 734328 |
| 10 | 624997 | 661691 | 703125 | 725262 | 718750 | 761194 |
| 11 | 632809 | 644278 | 734375 | 769485 | 750000 | 801492 |
| 12 | 640621 | 635572 | 765625 | 804864 | 781250 | 832835 |
| 13 | 648433 | 644278 | 796875 | 826976 | 812500 | 850746 |
| 14 | 656245 | 652985 | 828125 | 840243 | 843750 | 864179 |
| 15 | 671870 | 666044 | 859375 | 853510 | 875000 | 873134 |
| 16 | 687495 | 696517 | 890625 | 862354 | 906250 | 882089 |
| 17 | 718745 | 718283 | 921875 | 866777 | 937500 | 886567 |
| 18 | 749995 | 753109 | 953125 | 871199 | 968750 | 891044 |
| 19 | 781245 | 787935 | 984375 | 875621 | 1000000 | 891044 |
| 20 | 812495 | 805348 | 1000000 | 880044 | | |
| 21 | 843745 | 822761 | | | | |
| 22 | 874995 | 831467 | | | | |
| 23 | 906245 | 840174 | | | | |
| 24 | 937495 | 848880 | | | | |
| 25 | 968745 | 853233 | | | | |
| 26 | 999995 | 857587 | | | | |
| 27 | 1000000 | 861940 | | | | |

**Table 8.** The right endpoints $x$ of the segments and the values of $\beta$.

**Lemma 11.7.** For $n=8,9,10$ these data satisfy the conditions (a) to (e) and the inequality (11.5) for every $x\in[\frac12,1]$ and every admissible value of $\beta(x)$.

The conditions (a) to (e) follow from the choices above and the following numbers. The values of $\kappa$ are $\frac{27}8,\frac{47}{18},\frac{31}{10}$, the products $Th^p$ are less than $0.701$, $0.515$ and $0.690$, and all values of $\beta$ in the table are less than $f=\frac78,\frac89,\frac9{10}$. The inequality (11.5) is proved by the exact computation of Section 11.8.

*Proof of Theorem 11.1.* The first statement follows from Proposition 11.2 and Lemma 11.7. The bounds for $c_8,c_9,c_{10}$ follow from Lemma 8.6. ∎

*Proof of Theorem 1.2.* For $t=7$ the statement is Theorem 9.1. For $t=8,9,10$ the constants in Theorem 11.1 are $3.04\cdot10^{-12}$, $7.75\cdot10^{-17}$ and $3.83\cdot10^{-22}$. The bounds for $c_t$ are contained in that theorem, and the statement for measurable $W$ follows from Lemma 10.3. ∎

### 11.8. What is verified by computer

The computer is used for (11.5), which is an inequality between explicit functions of $x$ and of the two inner variables $z$. The inequalities used as inputs are treated in Sections 8, 9 and 10. Two programs prove (11.5) on all segments. They share the data and use different estimates. We describe these estimates and show that they are sufficient.

**Lemma 11.8.** On ${\mathbb R}\times[0,\infty)$ the function $\Theta$ is jointly concave, positively homogeneous of degree one, and nondecreasing in each argument.

*Proof.* For $u,V\ge0$ let $P(u,V)=u^{1-1/p}(V/\kappa)^{1/p}$. This is a constant times a weighted geometric mean, so it is concave and homogeneous. For $u_0\gt V_0/\kappa\gt 0$ the tangent plane of $P$ at $(u_0,V_0)$ is a linear function $A_1u+A_2V$ with

$$
A_1=\Bigl(1-\frac1p\Bigr)\Bigl(\frac{V_0}{\kappa u_0}\Bigr)^{1/p}\in\Bigl(0,1-\frac1p\Bigr),\qquad A_2\gt 0,
$$

and it is at least $P$ on the quadrant $u,V\ge0$. We claim that $\Theta$ is the infimum of the linear function $u$ and of all these planes. This implies the lemma, because all coefficients are nonnegative.

If $u\le0$, every plane has a value of at least $A_1u\ge u$, so the infimum is $u=\Theta(u,V)$. If $0\lt u\le V/\kappa$, every plane is at least $P(u,V)\ge u$, and the infimum is again $u$. If $u\gt V/\kappa\gt 0$, all functions are at least $P(u,V)=\Theta(u,V)$, and the plane that touches at $(u,V)$ has this value. If $V=0\lt u$, the values are $u$ and $A_1u$, where $A_1$ takes arbitrarily small positive values, so the infimum is $0=\Theta(u,0)$. ∎

#### The variable $x$

Consider one segment, let $w$ be its length and $\bar x$ its midpoint. On the segment $\beta$ is constant and $m$ is affine, so the right side of (11.5) is affine in $x$. In each orientation let $d$ be $x$ or $1-x$. Then $d$ runs through an interval of length $w$ on which $L$ is affine. Fix the inner variable $z$ in each orientation and a vertex $(r,s)\in\mathcal V$. We bound every term on the left side from below by an affine function of $x$. The following functions are convex on the segment.

- (1) The function $d^n$. Its coefficient $4^p(f-b)z^p$ is nonnegative.

- (2) The function $d^2$. Its coefficient $-\ell z$ is nonnegative.

- (3) The function $\ell x(1-x)$, since $\ell\le0$.

- (4) The functions $(2x-1)x^p$ and $x^n$. The second derivative of the first one is $p\thinspace x^{p-2}\bigl(2(p+1)x-(p-1)\bigr)$, which is positive for $x\ge\frac12$. The coefficients $\alpha r/S$ and $\beta s/S$ are nonnegative.

Each of them is replaced by its tangent at the midpoint, with one exception. The tangent of $d^n$ at the midpoint $\bar d$ is negative at the lower end of the interval if $\bar d\lt nw/2$. In this case the program uses the tangent at the lower end, which is nonnegative on the whole interval. In this way the coefficient of $z^p$ stays nonnegative.

The term $\Lambda d\thinspace \Theta(1-d-dz,L(d))$ is treated differently in the two programs.

*First program.* For fixed $z$ the function $\vartheta(d)=\Theta(1-d-dz,L(d))$ is concave on the interval by Lemma 11.8, so it is at least its chord $\bar\vartheta$. The product $d\bar\vartheta(d)$ is a quadratic polynomial whose leading coefficient is the slope $\varsigma$ of the chord. It is at least its own chord minus $\max(\varsigma,0)w^2/4$. We show that $\varsigma\le2/(pm_\ast )$. The first argument of $\Theta$ decreases in $d$, and $\Theta$ is nondecreasing in this argument. The slope of $L$ is at most $2$. Where $\Theta$ depends on $V$ we have $u\gt V/\kappa$ and

$$
\Theta_V=\frac{\Theta}{pV}\le\frac1{pm_\ast },
$$

because $\Theta\le u\le1$ and $V=L(d)\ge m_\ast$. This proves the bound for $\varsigma$. The program therefore uses the values of $d\thinspace \Theta(1-d-dz,L(d))$ at the two ends of the interval and subtracts $\Lambda w^2/(pm_\ast )$ once, which is the total loss in the two orientations.

*Second program.* By homogeneity,

$$
d\thinspace \Theta\bigl(1-d-dz,L(d)\bigr)=\Theta\bigl(d(1-d-dz),\thinspace d\thinspace L(d)\bigr).
$$

The first argument is concave in $d$. The second one is a quadratic polynomial with leading coefficient equal to the slope of $L$, which is nonnegative. We replace it by its tangent at the midpoint. At both ends of the interval the tangent is smaller than $dL(d)$ by $w\lvert \Delta L\rvert/4$, where $\Delta L$ is the difference of the values of $L$ at the two ends. In the minority orientation of the last segment, where $d$ starts at $0$, the program uses instead the product of $d$ and the smaller endpoint value of $L$. On every other interval it checks that the values of the tangent at the two ends are nonnegative, so that $\Theta$ is applied inside its domain. After this replacement the function is concave in $d$, since $\Theta$ is concave and nondecreasing. It is therefore at least its chord.

After these replacements the difference of the two sides of (11.5) is, for fixed inner variables and a fixed vertex, bounded below by an affine function of $x$. It suffices to show that this function is nonnegative at the two ends of the segment. At an end the two inner variables and the vertex occur in separate terms, and the three minima can be taken separately.

#### The variable $z$

At each end we need a lower bound for the minimum over $0\le z\le1$ of a function

$$
A\thinspace z^p+A'z+A''\thinspace \Theta(u_0-u_1z,\thinspace V)\qquad\text{with }A,A''\ge0 .
$$

The last term is concave in $z$. On a subinterval $[z_0,z_1]$ it is at least its chord.

The first program divides $[0,1]$ into $480$ equal parts. It rounds the values of $\Theta$ at the ends down to multiples of $2^{-45}$, where the $p\text{th}$ roots are computed as integer roots. On $[z_0,z_1]$ the polynomial $z^p$ has the Bernstein coefficients $z_0^{p-i}z_1^{\thinspace i}$ of degree $p$, for $0\le i\le p$. The coefficients of an affine function are obtained by linear interpolation of its endpoint values. The program adds the coefficients and uses the smallest sum as a lower bound.

The second program divides $[0,1]$ into $352$ equal parts. It rounds the first argument of $\Theta$ and the quotient of the second argument by $\kappa$ down to multiples of $10^{-17}$ and rounds the power down to such a multiple by integer bisection. This is allowed because $\Theta$ is nondecreasing. The function $z^p$ is replaced by its tangent at the midpoint of the part. The result is affine, and the smaller endpoint value is a lower bound.

The two programs also determine the minimum over $\mathcal V$ in different ways. The first one lists the points on the axes and all feasible intersections of two lines. The second one constructs the lower boundary of the region by adding the lines in the order of their slopes. All other operations and all comparisons are carried out with integers or rational numbers. Both programs accept all $66$ segments, and this proves Lemma 11.7.

The targets $T$ are rounded down and are not the largest numbers that this method gives. We do not claim that the parameters are optimal.

## 12. Two extension sets

The score of Section 3 has one extension set $Y$, which shrinks at red steps only. In this section we study a score with two extension sets $Y_R$ and $Y_B$, one for each colour. We prove a local theorem: one fixed score allows a red or a blue step at every price from a convex set. We then show how this step would be used in a counting argument on the diagonal. That second result is conditional. It assumes a family of inequalities, one for each word of pivot colours, and Section 13 shows that these inequalities are restrictive. Nothing in this section is used in the proofs of Theorems 1.1 and 1.2.

Tanaka [19] uses a red and a blue common neighbourhood simultaneously to bound diagonal Ramsey numbers. Sukhatankar [18] assigns prices to the pivots of a descent, and Grenfell [10] pools such prices over different ratios of the two clique orders. These preprints concern Ramsey numbers. The score below is a variant with two extension sets of the score of Chen, Fan and Wang [4]. We make no claim of priority for the local method.

### 12.1. Admissible prices

A *triple* $(X,Y_R,Y_B)$ consists of three disjoint finite sets, a red/blue colouring of the pairs inside $X$, and a red/blue colouring of the pairs in $X\times Y_R$ and in $X\times Y_B$. A *subtriple* is given by subsets of the three sets with the induced colouring. For $v\in X$ let $N_R(v)$ and $N_B(v)$ be the sets of red and blue neighbours of $v$. No vertex is its own neighbour. The elements of $X$ are also called *rows*. The index $j$ always runs over the two colours $R,B$.

Fix $u_R,u_B\gt 0$ and thresholds $p_R,p_B\in(0,1)$, and put $\omega_j=(1-p_j)/p_j$. With $0\log0=0$ let

$$
K_p(z)=\bigl(p+z(1-p)\bigr)\log\Bigl(1+\frac{z(1-p)}p\Bigr)+(1-z)(1-p)\log(1-z) \qquad(0\lt p\le1,\enspace 0\le z\le1). \tag{12.1}
$$

If a set $N$ has probability $p$ and $f=1+z({\mathbf 1}_N/p-1)$, then $f$ has mean one and $K_p(z)$ is the mean of $f\log f$. By Jensen's inequality $K_p\ge0$. The function $s\log s$ is convex on $[0,\infty)$ and $f$ is affine in $z$, so $K_p$ is convex. Moreover $K_p(0)=0$ and $K_p(1)=\log(1/p)$, and hence $K_p\le\log(1/p)$.

For $0\le y,z\le1$ put

$$
\Psi(y,z)=\frac12\sqrt{u_R\thinspace \omega_R(1-y)^2+u_B\thinspace \omega_B(1-z)^2}.
$$

Let $\mathcal R$ be the set of all pairs $(a,b)$ of real numbers for which there are $y,z\in[0,1]$ and $\theta\in(0,1)$ with

$$
\begin{split} a&\gt u_R\log\frac1{p_R}+u_B\thinspace K_{p_B}(z)+\Psi(y,z)-\log\theta,\\ b&\gt u_B\log\frac1{p_B}+u_R\thinspace K_{p_R}(y)+\Psi(y,z)-\log(1-\theta). \end{split} \tag{12.2}
$$

Here $a$ is the price of a red step and $b$ is the price of a blue step. All terms on the right are nonnegative and the first is positive, so both prices are positive.

**Lemma 12.1.** The set $\mathcal R$ is open and convex. If $P\subset\mathcal R$ is finite and nonempty, then there is $\xi\gt 0$ such that for every $(a,b)$ in the convex hull of $P$ there are $y,z\in[0,1]$ and $\theta\in(0,1)$ for which (12.2) holds with $a-\xi$ and $b-\xi$ in place of $a$ and $b$.

*Proof.* It is clear that $\mathcal R$ is open. The function $\Psi$ is half the norm of a vector that is affine in $(y,z)$, so it is convex. The functions $K_p$, $-\log\theta$ and $-\log(1-\theta)$ are convex. Hence both right sides of (12.2) are convex functions of $(y,z,\theta)$. Choose $(y,z,\theta)$ for each point of $P$, and let $\xi$ be smaller than all differences between the left and right sides. For a convex combination of points of $P$ take the same convex combination of the chosen parameters. By convexity the inequalities with $\xi$ are preserved. This also proves that $\mathcal R$ is convex. ∎

### 12.2. The score

Let $0\lt \eta\le1$ and put $J_j=u_j+\eta$. Let $H\ge2\max(2,J_R,J_B)$ be an integer and put $\kappa_j=1-J_j/H$, so that $\frac12\le\kappa_j\lt 1$. For a triple with nonempty parts write $M_j=\lvert Y_j\rvert$. For $i\in X$ and $y\in Y_j$ let $A_{ijy}=1$ if the pair $iy$ has colour $j$, and $A_{ijy}=0$ otherwise. For probability vectors $\nu_R$ on $Y_R$ and $\nu_B$ on $Y_B$ let

$$
S_{ij}(\nu_j)=\sum_{y\in Y_j}\nu_j(y)^{\kappa_j}(A_{ijy}-p_j).
$$

The score is

$$
\Phi(X,Y_R,Y_B)=M_R^{-\eta}M_B^{-\eta}\max_{\nu_R,\nu_B}\enspace \sum_{i\in X}\enspace \prod_{j}\bigl(S_{ij}(\nu_j)\bigr)_+^H . \tag{12.3}
$$

The maximum exists by continuity and compactness. If one of the parts is empty, the score is zero.

**Lemma 12.2.**

- (a) We have $\Phi(X,Y_R,Y_B)\le\lvert X\rvert\thinspace \lvert Y_R\rvert^{u_R}\lvert Y_B\rvert^{u_B}$. More precisely, for all $\nu_R,\nu_B$ the term of each row $i$ in (12.3), multiplied by $M_R^{-\eta}M_B^{-\eta}$, is at most $M_R^{u_R}M_B^{u_B}$.

- (b) Let $\delta\gt 0$ and suppose that at least $G$ vertices $i\in X$ have at least $(p_j+\delta)M_j$ neighbours of colour $j$ in $Y_j$ for both $j$. Then $\Phi(X,Y_R,Y_B)\ge G\thinspace \delta^{2H}M_R^{u_R}M_B^{u_B}$.

*Proof.* By concavity of $s^{\kappa_j}$ we have $S_{ij}\le\sum_y\nu_j(y)^{\kappa_j}\le M_j^{1-\kappa_j}=M_j^{J_j/H}$. The $H\text{th}$ power is at most $M_j^{J_j}$, and $J_j-\eta=u_j$. This proves (a). For the uniform vectors and a vertex $i$ as in (b), $S_{ij}\ge M_j^{-\kappa_j}\delta M_j=\delta M_j^{J_j/H}$, and (b) follows in the same way. ∎

The next lemma produces a triple with a large score from a condition on the degrees.

**Lemma 12.3.** Let $c,\delta\gt 0$ and let the score be fixed. For all sufficiently large $n$ the following holds. Suppose that in a colouring of $K_n$ at least $cn$ vertices have red degree at least $(p_R+2\delta)(n-1)$ and blue degree at least $(p_B+2\delta)(n-1)$. Then there is a partition of the vertex set into three parts $X,Y_R,Y_B$ with sizes that differ by at most one, such that

$$
\Phi(X,Y_R,Y_B)\enspace \ge\enspace \frac{c\lvert X\rvert}2\thinspace \delta^{2H}\lvert Y_R\rvert^{u_R}\lvert Y_B\rvert^{u_B}\enspace \ge\enspace \frac c2\thinspace \delta^{2H}\Bigl(\frac n4\Bigr)^{1+u_R+u_B}.
$$

*Proof.* Let $n\ge8$, so that each part has at least $n/4$ vertices. Choose the partition uniformly at random. Call the vertices in the hypothesis good. A good vertex $v$ lies in $X$ with probability $\lvert X\rvert/n$. Given this, $Y_j$ is a uniformly random subset of size $M_j$ of the other $n-1$ vertices. The proportion of vertices of $Y_j$ that are joined to $v$ in colour $j$ has mean at least $p_j+2\delta$. In sampling without replacement the indicators have nonpositive covariances, so the variance of this proportion is at most $1/(4M_j)\le1/n$. By Chebyshev's inequality the proportion is less than $p_j+\delta$ with probability at most $1/(n\delta^2)$. For $n\ge4/\delta^2$ the sum of these probabilities for the two colours is at most $\frac12$. So the expected number of good vertices in $X$ with proportions at least $p_R+\delta$ and $p_B+\delta$ is at least $cn\cdot\frac{\lvert X\rvert}n\cdot\frac12=\frac{c\lvert X\rvert}2$. Some partition attains this mean, and Lemma 12.2(b) applies. ∎

Since $c$, $\delta$ and $H$ are fixed, the score in Lemma 12.3 exceeds $H^3\lvert Y_R\rvert^{u_R}\lvert Y_B\rvert^{u_B}$ for large $n$. The hypothesis is about single vertices. It does not follow from the global densities of the two colours alone. If $p_R=p_B=p\lt \frac12$, then every vertex that is not good has a proportion greater than $1-p-2\delta$ of its neighbours in some colour, so at least half of these vertices have it in the same colour. We do not pursue this case here.

By *reducing* a triple of positive score we mean the following. Pass to a subtriple whose score is the largest among all subtriples, choose a maximizing pair $(\nu_R,\nu_B)$ in (12.3), and delete from $X$ all rows whose term in the sum is zero. The deletion does not change the value of the sum. So the reduced triple still has the largest score among all its subtriples, and $(\nu_R,\nu_B)$ is still a maximizing pair. All its parts are nonempty, and $S_{ij}(\nu_j)\gt 0$ for all its rows $i$ and both $j$. Reducing does not lower the score and does not increase the size of any part. In particular, if the inequality $\Phi\ge H^3\lvert Y_R\rvert^{u_R}\lvert Y_B\rvert^{u_B}$ holds before reducing, it holds afterwards.

**Theorem 12.4.** Let $u_R,u_B\gt 0$ and $p_R,p_B\in(0,1)$, and let $P$ be a finite nonempty subset of $\mathcal R$. There is $\eta_0\gt 0$, and for every $\eta\in(0,\eta_0]$ there is $H_0$, depending only on $u_R,u_B,p_R,p_B,P$ and $\eta$, such that for every integer $H\ge H_0$ the score (12.3) has the following property. Let $(X,Y_R,Y_B)$ be a reduced triple with

$$
\Phi(X,Y_R,Y_B)\enspace \ge\enspace H^3\lvert Y_R\rvert^{u_R}\lvert Y_B\rvert^{u_B}.
$$

Then $\lvert X\rvert\ge\Phi(X,Y_R,Y_B)\thinspace \lvert Y_R\rvert^{-u_R}\lvert Y_B\rvert^{-u_B}$, and for every $(a,b)$ in the convex hull of $P$ and *every* $v\in X$ at least one of the following two inequalities holds:

$$
\begin{aligned}\Phi\bigl(X\cap N_R(v),\enspace Y_R\cap N_R(v),\enspace Y_B\bigr)&\enspace \ge\enspace e^{-a}\thinspace \Phi(X,Y_R,Y_B),\\ \Phi\bigl(X\cap N_B(v),\enspace Y_R,\enspace Y_B\cap N_B(v)\bigr)&\enspace \ge\enspace e^{-b}\thinspace \Phi(X,Y_R,Y_B).\end{aligned}
$$

The score is the same for all prices in the hull, so the price can change from step to step.

For example, let $u_R=u_B=1$ and $p_R=p_B=\frac{49}{100}$. Then $a=b=\frac{39}{20}$ belongs to $\mathcal R$. With $y=z=\theta=\frac12$ both right sides of (12.2) are equal to

$$
\log2+\log\frac{100}{49}+\frac{149}{200}\log\frac{149}{98}-\frac{51}{200}\log2+\sqrt{\frac{51}{392}}\enspace \lt \enspace 1.902581 .
$$

The lower bound for $\lvert X\rvert$ in the theorem follows from Lemma 12.2(a). The rest of the proof takes the next two subsections.

### 12.3. Variation of the optimal vectors

Let $(X,Y_R,Y_B)$ be a reduced triple with positive score $\Phi$ and maximizing pair $(\nu_R,\nu_B)$. Write $S_{ij}=S_{ij}(\nu_j)$. Let $\alpha$ be the probability distribution on $X$ for which $\alpha_i$ is proportional to $\prod_jS_{ij}^H$. We write ${\mathbb E}_\alpha$ for the mean over $i$ with respect to $\alpha$ and ${\mathbb E}_{\nu_j}$ for the mean over $Y_j$ with respect to $\nu_j$. By Lemma 12.2(a), under the hypothesis of Theorem 12.4,

$$
\alpha_i\le\frac{M_R^{u_R}M_B^{u_B}}{\Phi}\le H^{-3}\qquad(i\in X). \tag{12.4}
$$

For a real function $f$ on $Y_j$ put

$$
L_{ij}(f)=\frac1{S_{ij}}\sum_{y\in Y_j}\nu_j(y)^{\kappa_j}(A_{ijy}-p_j)f(y).
$$

This is linear in $f$, and $L_{ij}(1)=1$.

**Lemma 12.5.** Let $f_j\ge0$ be functions on $Y_j$ with ${\mathbb E}_{\nu_j}f_j\gt 0$. Let $C\subseteq X$, and let $Y_j'\subseteq Y_j$ contain all $y$ with $\nu_j(y)f_j(y)\gt 0$. Then

$$
\frac{\Phi(C,Y_R',Y_B')}{\Phi(X,Y_R,Y_B)}\enspace \ge\enspace \prod_j\Bigl(\frac{\lvert Y_j'\rvert}{M_j}\Bigr)^{-\eta}\cdot \frac{{\mathbb E}_\alpha\bigl[{\mathbf 1}_C(i)\prod_jL_{ij}(f_j)_+^H\bigr]}{\prod_j\bigl({\mathbb E}_{\nu_j}f_j^{1/\kappa_j}\bigr)^{\kappa_jH}} . \tag{12.5}
$$

The left side is at most one, and the first product on the right is at least one. In particular

$$
{\mathbb E}_\alpha\prod_jL_{ij}(f_j)_+^H\enspace \le\enspace \prod_j\bigl({\mathbb E}_{\nu_j}f_j^{1/\kappa_j}\bigr)^{\kappa_jH}. \tag{12.6}
$$

*Proof.* Let $\nu_j'=\nu_jf_j^{1/\kappa_j}/{\mathbb E}_{\nu_j}f_j^{1/\kappa_j}$. This is a probability vector on $Y_j$ that vanishes outside $Y_j'$, and

$$
S_{ij}(\nu_j')=S_{ij}\thinspace L_{ij}(f_j)\thinspace \bigl({\mathbb E}_{\nu_j}f_j^{1/\kappa_j}\bigr)^{-\kappa_j}.
$$

Use $\nu_R',\nu_B'$ as test vectors for the score of $(C,Y_R',Y_B')$, and divide by $\Phi(X,Y_R,Y_B)=M_R^{-\eta}M_B^{-\eta}\sum_i\prod_jS_{ij}^H$. This gives (12.5). The left side is at most one because the reduced triple has the largest score among its subtriples. For (12.6) take $C=X$ and $Y_j'=Y_j$. ∎

**Lemma 12.6.** For every real function $d$ on $Y_j$ we have

$$
{\mathbb E}_\alpha L_{ij}(d)={\mathbb E}_{\nu_j}d . \tag{12.7}
$$

Let $d_R,d_B$ be functions on $Y_R,Y_B$ with ${\mathbb E}_{\nu_j}d_j=0$, and put $Z_{ij}=H\thinspace L_{ij}(d_j)$. Then

$$
{\mathbb E}_\alpha(Z_{iR}+Z_{iB})^2-\frac1H\thinspace {\mathbb E}_\alpha\bigl(Z_{iR}^2+Z_{iB}^2\bigr)\enspace \le\enspace \sum_j\frac{J_j}{\kappa_j}\thinspace {\mathbb E}_{\nu_j}d_j^2 . \tag{12.8}
$$

*Proof.* Put $f_j=1+td_j$ in (12.6) with real $t$. There are finitely many rows and columns, so for small $\lvert t\rvert$ all $f_j$ and all $L_{ij}(f_j)=1+tL_{ij}(d_j)$ are positive. Both sides are then smooth functions of $t$, and they are equal to one at $t=0$. Since $t$ may have either sign, their first derivatives at $t=0$ agree. If the function for the other colour is zero, the derivative of the left side is $H\thinspace {\mathbb E}_\alpha L_{ij}(d_j)$ and that of the right side is $\kappa_jH\cdot\kappa_j^{-1}{\mathbb E}_{\nu_j}d_j$. This proves (12.7).

Now let both means be zero. Then both first derivatives vanish, and the second derivative of the left side at $t=0$ is at most that of the right side. With $L_j=L_{ij}(d_j)$ the left one is

$$
{\mathbb E}_\alpha\bigl[H(H-1)(L_R^2+L_B^2)+2H^2L_RL_B\bigr]={\mathbb E}_\alpha(Z_{iR}+Z_{iB})^2-\frac1H\thinspace {\mathbb E}_\alpha(Z_{iR}^2+Z_{iB}^2).
$$

The function ${\mathbb E}_{\nu_j}(1+td_j)^{1/\kappa_j}$ has value one, first derivative zero and second derivative $\kappa_j^{-1}(\kappa_j^{-1}-1){\mathbb E}_{\nu_j}d_j^2$ at $t=0$. Hence the second derivative of the right side is

$$
\sum_j\kappa_jH\cdot\frac1{\kappa_j}\Bigl(\frac1{\kappa_j}-1\Bigr){\mathbb E}_{\nu_j}d_j^2=\sum_j\frac{H(1-\kappa_j)}{\kappa_j}{\mathbb E}_{\nu_j}d_j^2=\sum_j\frac{J_j}{\kappa_j}{\mathbb E}_{\nu_j}d_j^2 .
$$

∎

If we replace one of the two functions by zero, (12.8) becomes

$$
\Bigl(1-\frac1H\Bigr){\mathbb E}_\alpha Z_{ij}^2\enspace \le\enspace \frac{J_j}{\kappa_j}\thinspace {\mathbb E}_{\nu_j}d_j^2 . \tag{12.9}
$$

The next lemma controls the vectors $\nu_j$ and gives the mass of the neighbourhood of a row.

**Lemma 12.7.** Put $\rho_j=\eta/J_j$ and $g_j(y)=M_j\nu_j(y)$ for $y\in Y_j$. Then $0\lt \rho_j\lt 1$, and the following holds.

- (a) $\nu_j(T)\le(\lvert T\rvert/M_j)^{\rho_j}$ for every nonempty $T\subseteq Y_j$.

- (b) $g_j(y)\ge\rho_j$ for all $y\in Y_j$.

- (c) ${\mathbb E}_{\nu_j}(\log g_j)_+\le(1-\rho_j)/\rho_j$.

- (d) For every $v\in X$ the number $m_j=\nu_j(Y_j\cap N_j(v))$ satisfies

  $$
  m_j\gt p_j-\frac{J_j}H\Bigl(\frac{1-\rho_j}{\rho_j}-\log\rho_j\Bigr).
  $$

*Proof.* We have $\rho_j=\eta/(u_j+\eta)\lt 1$ since $u_j\gt 0$. In (a) we may assume $\nu_j(T)\gt 0$. Apply (12.5) with $f_j={\mathbf 1}_T$, with the constant one for the other colour, with $C=X$, and with $T$ in place of $Y_j$. By Jensen's inequality for the convex function $s_+^H$ and by (12.7), the numerator is at least $\nu_j(T)^H$. The denominator is $\nu_j(T)^{\kappa_jH}=\nu_j(T)^{H-J_j}$. Hence $1\ge(\lvert T\rvert/M_j)^{-\eta}\nu_j(T)^{J_j}$, which is (a).

If $M_j=1$, then $g_j=1$. Otherwise apply (a) to $T=Y_j\setminus\lbrace y\rbrace$. This gives $1-\nu_j(y)\le(1-1/M_j)^{\rho_j}\le1-\rho_j/M_j$ and proves (b).

For $s\ge1$ let $T=\lbrace y:g_j(y)\ge s\rbrace$. Then $\nu_j(T)\ge s\lvert T\rvert/M_j$. If $T$ is not empty, (a) gives $\nu_j(T)\le(\nu_j(T)/s)^{\rho_j}$, that is, $\nu_j(T)\le s^{-\rho_j/(1-\rho_j)}$. Therefore

$$
{\mathbb E}_{\nu_j}(\log g_j)_+=\int_0^\infty\nu_j(g_j\ge e^t)\thinspace \mathrm d t\le\int_0^\infty e^{-t\rho_j/(1-\rho_j)}\thinspace \mathrm d t=\frac{1-\rho_j}{\rho_j}.
$$

For (d) let $\nu_j^\ast$ be the probability vector proportional to $\nu_j^{\kappa_j}$. Since $S_{vj}\gt 0$, we have $\nu_j^\ast (N_j(v))\gt p_j$. By (b) the function $F=(\rho_j/g_j)^{J_j/H}$ satisfies $0\lt F\le1$, and $\nu_j^{\kappa_j}$ is a constant multiple of $\nu_jF$. So $\nu_j^\ast =\nu_jF/{\mathbb E}_{\nu_j}F$. Since ${\mathbb E}_{\nu_j}F\le1$, we have $F/{\mathbb E}_{\nu_j}F\ge F$, and for every set $N$

$$
\nu_j^\ast (N)-\nu_j(N)\le{\mathbb E}_{\nu_j}\Bigl(1-\frac F{{\mathbb E}_{\nu_j}F}\Bigr)_+\le{\mathbb E}_{\nu_j}(1-F)\le\frac{J_j}H\thinspace {\mathbb E}_{\nu_j}\log\frac{g_j}{\rho_j}.
$$

In the first step we used that $\nu_j^\ast -\nu_j$ has total sum zero. By (c) the last mean is at most $(1-\rho_j)/\rho_j-\log\rho_j$. ∎

### 12.4. Proof of Theorem 12.4

Let $\xi$ be the number of Lemma 12.1 for the set $P$. In this proof $C_1,C_2,\dots$ denote positive constants that depend only on $u_R,u_B,p_R,p_B$. We write $O_\eta(\cdot)$ if the implied constant depends on these numbers and on $\eta$. All estimates are uniform in the triple, in $v\in X$, in $y,z\in[0,1]$ and $\theta\in(0,1)$, and in the point $(a,b)$ of the hull.

Let $(X,Y_R,Y_B)$ be as in the theorem, let $v\in X$, and let $(a,b)$ be in the hull of $P$. Let $y,z,\theta$ be given by Lemma 12.1. Suppose that both inequalities of the theorem fail. We derive a contradiction for a suitable choice of $\eta$ and $H$.

#### The test functions

By Lemma 12.7(d) we have $m_j\ge p_j-O_\eta(1/H)$. We take $H$ so large that $m_j\ge p_j/2$. Put

$$
d_j=\frac{{\mathbf 1}_{N_j(v)}}{m_j}-1\quad\text{on }Y_j,\qquad {\mathbb E}_{\nu_j}d_j=0,\qquad {\mathbb E}_{\nu_j}d_j^2=\frac{1-m_j}{m_j},
$$

and $Z_{ij}=H\thinspace L_{ij}(d_j)$. The case $m_j=1$ is allowed. Then $d_j=0$ and $K_1(t)=0$ for all $t$. By (12.7) we have ${\mathbb E}_\alpha Z_{ij}=0$. Since $\kappa_j\ge\frac12$, $\eta\le1$ and $H\ge2$, (12.9) gives

$$
{\mathbb E}_\alpha(Z_{iR}^2+Z_{iB}^2)\le C_1 . \tag{12.10}
$$

#### The upper bound

For the red step we use $f_R=1+d_R$ and $f_B=1+zd_B$. The function $f_R$ vanishes outside $N_R(v)$. So (12.5) applies with $C=X\cap N_R(v)$, $Y_R'=Y_R\cap N_R(v)$ and $Y_B'=Y_B$. The vector on $Y_B$ is changed, but the set $Y_B$ is kept. For the blue step we use $f_R=1+yd_R$, $f_B=1+d_B$, $C=X\cap N_B(v)$, $Y_R'=Y_R$ and $Y_B'=Y_B\cap N_B(v)$. The two numerators in (12.5) are

$$
\begin{aligned}\mathcal N_R&={\mathbb E}_\alpha\Bigl[{\mathbf 1}_{N_R(v)}(i)\Bigl(1+\frac{Z_{iR}}H\Bigr)_+^H\Bigl(1+\frac{zZ_{iB}}H\Bigr)_+^H\Bigr],\\ \mathcal N_B&={\mathbb E}_\alpha\Bigl[{\mathbf 1}_{N_B(v)}(i)\Bigl(1+\frac{yZ_{iR}}H\Bigr)_+^H\Bigl(1+\frac{Z_{iB}}H\Bigr)_+^H\Bigr].\end{aligned}
$$

We bound the denominators from above. Let $f=1+td_j$ with $0\le t\le1$. Then ${\mathbb E}_{\nu_j}f=1$, $0\le f\le1/m_j\le2/p_j$ and ${\mathbb E}_{\nu_j}f\log f=K_{m_j}(t)$. Put $s=1/\kappa_j-1=J_j/(H-J_j)$. Since $H\ge2J_j$, we have $0\lt s\le1$. The function $x^{1+s'}\log^2x$ is bounded for $0\le x\le2/p_j$ and $0\le s'\le1$. Taylor's formula in the exponent gives ${\mathbb E}_{\nu_j}f^{1+s}\le1+sK_{m_j}(t)+C_2s^2$. As $\kappa_jH=H-J_j$ and $\log(1+x)\le x$, it follows that

$$
\kappa_jH\log{\mathbb E}_{\nu_j}f^{1/\kappa_j}\le J_jK_{m_j}(t)+\frac{C_2J_j^2}{H-J_j}=J_jK_{m_j}(t)+O(1/H). \tag{12.11}
$$

Next we compare $K_{m_j}$ with $K_{p_j}$. For $0\lt m\le1$ and $0\le t\lt 1$ we have

$$
\frac{\partial K_m(t)}{\partial m}=(1-t)\log\Bigl(1+\frac t{m(1-t)}\Bigr)-\frac tm ,
$$

and the derivative of $K_m(1)=-\log m$ is $-1/m$. By $0\le\log(1+x)\le x$ this derivative lies between $-1/m$ and $0$. So $K_m(t)$ is nonincreasing in $m$, and $m_j\ge p_j-O_\eta(1/H)$ gives $K_{m_j}(t)\le K_{p_j}(t)+O_\eta(1/H)$. Since $K_{p_j}\le\log(1/p_j)$, replacing $J_j$ by $u_j$ costs at most $\eta\log(1/p_j)$.

The red step fails, so the left side of (12.5) is less than $e^{-a}$ for the red step. We use $K_{p_R}(1)=\log(1/p_R)$, the bounds above and (12.2) with the margin $\xi$. This gives

$$
\mathcal N_R\lt \exp\Bigl(-a+u_R\log\frac1{p_R}+u_BK_{p_B}(z)+C_3\eta+O_\eta(1/H)\Bigr) \le\theta\exp\bigl(-\Psi(y,z)-\xi+C_3\eta+O_\eta(1/H)\bigr).
$$

In the same way the failure of the blue step gives this bound for $\mathcal N_B$ with $1-\theta$ in place of $\theta$. Adding the two bounds we obtain

$$
\mathcal N_R+\mathcal N_B\lt \exp\bigl(-\Psi(y,z)-\xi+C_3\eta+O_\eta(1/H)\bigr). \tag{12.12}
$$

#### The mean of the smaller exponent

Put

$$
W_i=\min\bigl(Z_{iR}+zZ_{iB},\enspace yZ_{iR}+Z_{iB}\bigr).
$$

The minimum of two numbers is half of their sum minus half of the absolute value of their difference. The two linear forms have mean zero, and their difference is $(1-y)Z_{iR}-(1-z)Z_{iB}$. By the Cauchy–Schwarz inequality

$$
{\mathbb E}_\alpha W_i=-\frac12{\mathbb E}_\alpha\bigl|(1-y)Z_{iR}-(1-z)Z_{iB}\bigr|\ge-\frac12\Bigl({\mathbb E}_\alpha\bigl((1-y)Z_{iR}-(1-z)Z_{iB}\bigr)^2\Bigr)^{1/2}.
$$

Apply (12.8) to the functions $(1-y)d_R$ and $-(1-z)d_B$, and bound the term with the factor $1/H$ by (12.10). This shows that the last mean is at most

$$
\frac{J_R}{\kappa_R}(1-y)^2\frac{1-m_R}{m_R}+\frac{J_B}{\kappa_B}(1-z)^2\frac{1-m_B}{m_B}+\frac{C_1}H \le4\Psi(y,z)^2+C_4\eta+O_\eta(1/H).
$$

Here we used $J_j/\kappa_j=u_j+\eta+O(1/H)$ and $(1-m_j)/m_j\le\omega_j+O_\eta(1/H)$. Since $\sqrt{s+s'}\le\sqrt s+\sqrt{s'}$, we get

$$
{\mathbb E}_\alpha W_i\enspace \ge\enspace -\Psi(y,z)-C_5\sqrt\eta-O_\eta(H^{-1/2}). \tag{12.13}
$$

#### The lower bound

Let $Q\ge1$ and $H\gt 2Q$. Let $G$ be the set of rows $i\ne v$ with $\lvert Z_{iR}\rvert+\lvert Z_{iB}\rvert\le Q$, and let $\beta=\alpha(G)$. By (12.4), (12.10) and Chebyshev's inequality,

$$
1-\beta\le H^{-3}+\frac{2C_1}{Q^2}.
$$

Since $\lvert W_i\rvert\le\lvert Z_{iR}\rvert+\lvert Z_{iB}\rvert$, the Cauchy–Schwarz inequality gives

$$
{\mathbb E}_\alpha\bigl[\lvert W_i\rvert{\mathbf 1}_{i\notin G}\bigr]\le\sqrt{2C_1(1-\beta)}\le C_6\bigl(H^{-3/2}+Q^{-1}\bigr). \tag{12.14}
$$

Let $i\in G$. The pair $iv$ has exactly one colour, so $i$ contributes to exactly one of $\mathcal N_R$ and $\mathcal N_B$. The numbers $Z_{iR},Z_{iB},yZ_{iR},zZ_{iB}$ have absolute value at most $Q\lt H/2$. For $\lvert x\rvert\le\frac12$ we have $\log(1+x)\ge x-x^2$. Hence the product that belongs to the row $i$ is at least $\exp(W_i-Q^2/H)$ in both cases. The other rows contribute nonnegative amounts. By Jensen's inequality for the exponential function,

$$
\mathcal N_R+\mathcal N_B\enspace \ge\enspace \sum_{i\in G}\alpha_ie^{W_i-Q^2/H}\enspace \ge\enspace \beta\exp\Bigl(\frac1\beta\sum_{i\in G}\alpha_iW_i-\frac{Q^2}H\Bigr).
$$

By (12.13) and (12.14) the sum over $G$ is at least $-\Psi(y,z)-C_5\sqrt\eta-C_6/Q-O_\eta(H^{-1/2})$. The function $\Psi$ is bounded in terms of $u_R,u_B,p_R,p_B$. If $Q$ is sufficiently large in terms of $C_1$ and $H\ge2$, then $\beta\ge\frac12$, and $1/\beta-1$ and $\lvert \log\beta\rvert$ are at most $2(1-\beta)$. Therefore

$$
\mathcal N_R+\mathcal N_B\enspace \ge\enspace \exp\Bigl(-\Psi(y,z)-C_7\Bigl(\sqrt\eta+\frac1Q\Bigr)-O_\eta(H^{-1/2})-\frac{Q^2}H\Bigr). \tag{12.15}
$$

#### The choice of the constants

Choose $\eta_0\le1$ such that $C_3\eta+C_7\sqrt\eta\le\xi/4$ for $0\lt \eta\le\eta_0$. Then choose $Q$, depending on $u_R,u_B,p_R,p_B$ and $\xi$ only, so large that the condition on $Q$ above holds and $C_7/Q\le\xi/4$. For given $\eta\in(0,\eta_0]$ choose $H_0$ such that for $H\ge H_0$ all conditions on $H$ made above are satisfied and the remaining error terms in (12.12) and (12.15) add up to at most $\xi/4$. Then (12.12) and (12.15) contradict each other. So at least one of the two inequalities of the theorem holds. No choice depends on the triple, on $v$ or on the point of the hull.∎

### 12.5. A conditional count on the diagonal

We now describe how Theorem 12.4 would be used on the diagonal $k=\ell$. We write $U=u_R$ and $V=u_B$. Let $g,r$ be continuous on $[0,1]$, with $g$ nondecreasing, $r\ge0$ and $g(1)=r(1)=\gamma$. As in Section 5 with $x=1$ put

$$
\Delta(t)=\gamma-g(1-t)\quad(0\le t\le1),\qquad E(k,\ell)=\varepsilon(k+\ell)^2+B(k+\ell)
$$

with $\varepsilon\gt 0$ and $B\ge0$. Thus $\Delta(0)=0$ and $\Delta\ge0$. The numbers $D_R(i)$ and $D_B(i)$ of ordered red and blue $i$-cliques, divided by $n^i$, are defined as in Section 2. Let $r^\ast (0)=0$ and $r^\ast (x)=r(x)$ for $0\lt x\le1$. For a clique that is completed by pivots alone nothing has to be paid for further vertices, and this is the reason for the value $r^\ast (0)=0$.

The choices are made in this order. First fix $U,V\gt 0$, thresholds $p_R,p_B$ and a finite set $P\subset\mathcal R$. Then fix a score as in Theorem 12.4. A *price rule* assigns to every $k$ and every word of colours a point $(a,b)$ of the convex hull of $P$, which is the price of the next step. It depends only on $k$ and on the earlier colours. The *charge* $A(\sigma)$ of a word $\sigma$ is the sum of the prices $a$ of its red letters and the prices $b$ of its blue letters. If $\sigma$ has $m$ red and $j$ blue letters, its *loss* is

$$
\lambda(\sigma)=A(\sigma)-kU\Delta\Bigl(\frac mk\Bigr)-kV\Delta\Bigl(\frac jk\Bigr). \tag{12.16}
$$

The *loss at a position* of a word is the loss of the prefix before this position. The *word inequalities* are the following two families, where $(\delta_k)$ is a sequence with $\delta_k\to0$.

- (W1) For every $k$ and every word whose last letter is red, with $m$ red letters, $1\le m\le k$, and at most $k-1$ blue letters, the sum of the losses at the red positions is at most

  $$
  k^2\bigl[\gamma-r^\ast (1-T)-(1-T)\Delta(T)\bigr]+\delta_k\thinspace km,\qquad T=\frac mk .
  $$

- (W2) For every $k$ and every word whose last letter is blue, with $j$ blue letters, $1\le j\le k$, and at most $k-1$ red letters, the sum of the losses at the blue positions is at most

  $$
  k^2\bigl[\gamma-r^\ast (1-S)-(1-S)\Delta(S)\bigr]+\delta_k\thinspace kj,\qquad S=\frac jk .
  $$

These inequalities are required for all such words, whether or not the word occurs in some colouring. The error terms are proportional to $m$ and $j$, which matters when these numbers are small.

**Proposition 12.8.** Let $\mathcal C$ be a class of colourings of complete graphs. Assume the following.

- (i) There is $c\in(0,1]$ such that for every $k$ every colouring in $\mathcal C$ of a sufficiently large $K_n$ contains a triple of disjoint vertex sets with $\Phi(X,Y_R,Y_B)\ge c\thinspace n^{1+U+V}$.

- (ii) For $1\le\ell\lt k$ every colouring of a sufficiently large complete graph, in $\mathcal C$ or not, satisfies

  $$
  D_B(k)\ge e^{-k^2g(\ell/k)-E(k,\ell)}\qquad\text{or}\qquad D_R(\ell)\ge e^{-k^2r(\ell/k)-E(k,\ell)} .
  $$

- (iii) The word inequalities (W1) and (W2) hold.

Then there is $k_0$, depending on $\varepsilon$, $c$ and the sequence $(\delta_k)$ but not on $B$, with the following property. If $k\ge k_0$, then every colouring in $\mathcal C$ of a sufficiently large $K_n$ satisfies

$$
D_B(k)\ge e^{-\gamma k^2-E(k,k)}\qquad\text{or}\qquad D_R(k)\ge e^{-\gamma k^2-E(k,k)} .
$$

In (i) and (ii) the meaning of sufficiently large may depend on $k$, $\ell$, $B$ and $\varepsilon$. The number $c$ in (i) does not depend on $k$ or $n$. For the conclusion at a given $k$, assumption (ii) is used only for this $k$. By Lemma 12.3 assumption (i) holds for the colourings in which at least a fixed proportion of the vertices have a proportion of at least $p_R+2\delta$ red and at least $p_B+2\delta$ blue neighbours, for some fixed $\delta\gt 0$. We do not verify (iii) for any choice of $g$, $r$ and $P$.

*Proof.* Let $k\ge1$ and let $n$ be sufficiently large. Let $M_0$ be an upper bound for all prices in the hull of $P$. Prices are positive.

*The process.* Start with the triple of (i) and reduce it. Let $(X,Y_R,Y_B)$ be the current reduced triple, and let $m$ and $j$ be the numbers of red and blue steps so far. Stop if one of the following rules applies.

- (P1) $m=k$.

- (P2) $j=k$.

- (P3) $1\le m\lt k$ and $\lvert Y_R\rvert\ge n\thinspace e^{-k\Delta(m/k)}$.

- (P4) $1\le j\lt k$ and $\lvert Y_B\rvert\ge n\thinspace e^{-k\Delta(j/k)}$.

Otherwise choose $v\in X$ uniformly at random, make a step for $v$ that is possible by Theorem 12.4 at the current price, with red preferred if both are possible, and reduce the new triple. All choices in the reductions are made by fixed rules, as in Section 5.5. So the only random element is the choice of the pivots $v$.

There are at most $2k-1$ steps, and $A(\sigma)\le2kM_0$ for the word $\sigma$ of the colours so far. Since reductions do not lower the score,

$$
\Phi(X,Y_R,Y_B)\ge c\thinspace n^{1+U+V}e^{-A(\sigma)} . \tag{12.17}
$$

Suppose that the process does not stop at some time. Then $\lvert Y_R\rvert\le ne^{-k\Delta(m/k)}$. For $m\ge1$ this holds because (P3) fails, and for $m=0$ it is trivial. Similarly $\lvert Y_B\rvert\le ne^{-k\Delta(j/k)}$. We divide (12.17) by $\lvert Y_R\rvert^U\lvert Y_B\rvert^V$ and obtain

$$
\frac{\Phi(X,Y_R,Y_B)}{\lvert Y_R\rvert^U\lvert Y_B\rvert^V}\enspace \ge\enspace c\thinspace n\thinspace e^{-\lambda(\sigma)}\enspace \ge\enspace c\thinspace n\thinspace e^{-2kM_0}. \tag{12.18}
$$

For large $n$ the right side is at least $H^3$. So Theorem 12.4 applies, the step is possible, and there are at least $c\thinspace ne^{-\lambda(\sigma)}$ choices of $v$. Both extension sets contribute to this number.

By Lemma 12.2(a) and $\lvert X\rvert,\lvert Y_B\rvert\le n$, inequality (12.17) gives $\lvert Y_R\rvert\ge n(ce^{-A(\sigma)})^{1/U}$, and similarly $\lvert Y_B\rvert\ge n(ce^{-A(\sigma)})^{1/V}$. So for fixed $k$ both sets have size at least a positive constant times $n$ at every time, also when the process stops.

A red step keeps only red neighbours of its pivot in $X$ and in $Y_R$. Hence the red pivots are distinct, form a red clique and are joined in red to all vertices of the final set $Y_R$, which does not contain them. In the same way the blue pivots form a blue clique that is joined in blue to the final set $Y_B$.

If the process stops, then its last step is red in the cases (P1) and (P3), and blue in the other two cases. Indeed, no rule applies at the start. A blue step does not change $m$ and does not enlarge $Y_R$, so (P1) and (P3) cannot begin to hold after it. The same argument applies with the colours exchanged. So exactly one of the four rules applies when the process stops, and the order of the rules does not matter.

*Red output.* One of the two colours is the colour of the last step with probability at least $\frac12$. Suppose first that this colour is red. Consider a run that stops by (P3), and put $T=m/k$. For large $n$ we may apply (ii) with $\ell=k-m$ to the colouring inside $Y_R$, and here $\lvert Y_R\rvert\ge ne^{-k\Delta(T)}$. If the first alternative of (ii) holds there, then the number of ordered blue $k$-cliques is at least

$$
n^k\exp\bigl(-k^2[\Delta(T)+g(1-T)]-E(k,k-m)\bigr)\ge n^ke^{-\gamma k^2-E(k,k)},
$$

and the proposition is proved. So we may assume that the second alternative holds for all these runs. Then $Y_R$ contains at least

$$
n^{k-m}\exp\bigl(-k^2[r^\ast (1-T)+(1-T)\Delta(T)]-E(k,k-m)\bigr) \tag{12.19}
$$

ordered red $(k-m)$-cliques. For a run that stops by (P1) we have $m=k$ and $T=1$. We count the empty clique once, and (12.19) is at most one.

Some $m\in\lbrace 1,\dots,k\rbrace$ has the property that the process ends in red with exactly $m$ red steps with probability at least $1/(2k)$. Words that end in red with $m$ red and at most $k-1$ blue letters number at most $\binom{k+m-1}m\le(2k)^m$. So some such word $\sigma$ has probability at least $(2k)^{-m-1}$. Fix it. The loss depends on the colours only. By (12.18) the proof of Lemma 5.4 applies with $c\thinspace ne^{-\lambda}$ in place of $\varrho$. So the probability that the process stops with word $\sigma$ and with a prescribed $m$-tuple of red pivots is at most $(cn)^{-m}\exp(\sum\lambda)$, where the sum is over the losses at the red positions of $\sigma$. Hence at least

$$
(2k)^{-m-1}(cn)^m\exp\Bigl(-\sum\lambda\Bigr)
$$

different $m$-tuples of red pivots occur in runs with the word $\sigma$. For each of them keep one run, and append to the $m$-tuple all ordered red $(k-m)$-cliques in the final set $Y_R$ of this run. This gives ordered red $k$-cliques. Those that come from different $m$-tuples differ in their first $m$ entries, so all of them are different. By (12.19) and (W1),

$$
D_R(k)\ge\exp\Bigl(-\gamma k^2-E(k,k-m)-\delta_k\thinspace km-m\log\frac1c-2m\log(2k)\Bigr).
$$

Finally

$$
E(k,k)-E(k,k-m)=\varepsilon m(4k-m)+Bm\ge3\varepsilon km .
$$

Choose $k_0$ such that $3\varepsilon k\ge\delta_kk+\log(1/c)+2\log(2k)$ for all $k\ge k_0$. Then $D_R(k)\ge e^{-\gamma k^2-E(k,k)}$ for $k\ge k_0$.

*Blue output.* If the last step is blue with probability at least $\frac12$, we exchange the two colours in the argument. Assumption (ii) holds for all colourings, so we may apply it with $\ell=k-j$ to the colouring inside $Y_B$ in which red and blue are exchanged. The inequality (W2) replaces (W1). ∎

### 12.6. Comparison after the word is known

For the price rule we can take the multiplicative weights rule of Section 5.4. The rows are now the points $(a_i,b_i)$ of $P$, and row $i$ is charged $a_i$ at a red step and $b_i$ at a blue step. Then the word inequalities may be checked for other prices, which can be chosen after the word is known.

A *comparison path* for a word with $N'$ letters is a sequence of $N'$ points $(\bar a_i,\bar b_i)$ of the convex hull of $P$. Its variation is $\sum_{i\lt N'}(\lvert \bar a_{i+1}-\bar a_i\rvert+\lvert \bar b_{i+1}-\bar b_i\rvert)$. The path may depend on the whole word. In particular it may depend on the numbers of red and blue letters and, at each step, on both numbers of earlier letters.

**Lemma 12.9.** Let the prices be given by the multiplicative weights rule with blocks of $\lceil\sqrt k\thinspace \rceil$ steps. Suppose that for each $k$ and each word in (W1) and (W2) there is a comparison path such that all these paths have variation at most $V_0$, where $V_0$ depends neither on $k$ nor on the word. If the word inequalities hold when all charges are computed with the comparison paths, then they hold for the prices of the rule, with another sequence $\delta_k\to0$.

For a word with $m$ red letters let $m_i$ and $j_i$ be the numbers of red and blue letters before position $i$. The sum of the losses at the red positions, computed with the comparison path, is

$$
\sum_{i\text{ red}}\Bigl[(m-1-m_i)\bar a_i-kU\Delta\Bigl(\frac{m_i}k\Bigr)-kV\Delta\Bigl(\frac{j_i}k\Bigr)\Bigr]+\sum_{i\text{ blue}}(m-m_i)\bar b_i . \tag{12.20}
$$

*Proof.* The proof of Lemma 5.2 applies with two changes. The charge of a red step is $a$ in place of $L/w$, and the comparison path is indexed by the steps in place of the red time. Within one block we compare with the value of the path at the first step of the block. The change to the actual values costs at most $\lceil\sqrt k\thinspace \rceil$ times the variation of the path within the block. So on every prefix the charge of the rule exceeds the charge of the comparison path by at most $C k^{3/4}$, where $C$ depends only on $P$ and $V_0$. Summing over the $m$ red positions, or over the $j$ blue positions, we see that the sum of the losses for the rule exceeds the sum for the comparison path by at most $C\thinspace m\thinspace k^{3/4}=C k^{-1/4}\thinspace km$, or by the same expression with $j$ in place of $m$. This proves the first claim.

For the formula, a red letter at position $i$ is followed by $m-1-m_i$ red letters, and its price is contained in the loss at each of them. A blue letter at position $i$ is followed by $m-m_i$ red letters. ∎

For a word in (W2) with $j$ blue letters the corresponding sum is

$$
\sum_{i\text{ blue}}\Bigl[(j-1-j_i)\bar b_i-kU\Delta\Bigl(\frac{m_i}k\Bigr)-kV\Delta\Bigl(\frac{j_i}k\Bigr)\Bigr]+\sum_{i\text{ red}}(j-j_i)\bar a_i .
$$

The lemma requires a uniform bound for the variation. It gives nothing for comparison paths whose variation grows in proportion to $k$.

Proposition 12.8 alone gives no improvement of Theorem 1.1. The word inequalities contain the all-orders test and the extension test of Section 13. By Lemma 12.2 and Theorem 12.4 every price in the convex hull of $P$ is a universal price in the sense of Definition 13.2 for a score of type $(U,V;p_R,p_B)$. Suppose that $p_R,p_B\le\frac12$. Then Lemma 13.3 gives the inequality (13.2) for these prices. We also have $V\gt 0$ here. By Theorem 13.13 and the remarks after it, the word inequalities fail already for words with one red letter, both for the functions $g,r$ used in the proof of Theorem 1.1 and for all functions $g,r$ that satisfy the hypotheses stated there and $\gamma\lt \log2+g(0)$. A useful application would therefore need information about the words that can occur, or a different way of stopping.

## 13. What paying for every order costs

Section 12 describes a score with two extension sets, one for each colour. It is natural to run the counting argument of Section 5 with this score on the diagonal $k=\ell$. That argument assigns a cost to each word of pivot colours, and it does not know which word will occur. It therefore needs an inequality for every word. In this section we show that such a family of inequalities forces the constant to be large.

The theorems below concern a method of proof. They are statements about families of inequalities between real numbers. They give no upper bound for the number of monochromatic cliques in any colouring and no upper bound for $c_t$, and we do not claim that the words used in the proofs occur in some colouring.

In this section $g\colon[0,1]\to{\mathbb R}$ is an arbitrary continuous function unless we say otherwise, and $\gamma=g(1)$ and $\Delta(t)=\gamma-g(1-t)$ for $0\le t\le1$. This is the function $\Delta_x$ of Section 5 for $x=1$. When we speak of the present profile we mean the functions $g$ and $r$ of Proposition 6.1 and the value of $\gamma$ in Theorem 1.1.

### 13.1. Scores with two extension sets and their prices

A *triple* $(X,Y_R,Y_B)$ consists of three finite disjoint sets and a red/blue colouring of the pairs inside $X$, of the pairs in $X\times Y_R$ and of the pairs in $X\times Y_B$. A *subtriple* is given by subsets of the three sets with the induced colouring. For $v\in X$ we write $N_R(v)$ and $N_B(v)$ for the sets of red and blue neighbours of $v$. No vertex is its own neighbour. We fix exponents $U,V\ge0$ and thresholds $p_R,p_B\in(0,1)$. If $U=0$, then $\lvert Y_R\rvert^U$ is read as $1$, also for empty $Y_R$, and the set $Y_R$ may be absent. In that case conditions on $Y_R$ are dropped. The same convention applies to $V$ and $Y_B$. The elements of $X$ are also called *rows*.

**Definition 13.1.** A function $\Phi\ge0$ on triples is a *score of type* $(U,V;p_R,p_B)$ if the following two conditions hold.

- (i) $\Phi(X,Y_R,Y_B)\le\lvert X\rvert\thinspace \lvert Y_R\rvert^U\lvert Y_B\rvert^V$ for every triple.

- (ii) There are $\delta_0\gt 0$ and numbers $c(\delta)\gt 0$ for $0\lt \delta\le\delta_0$, depending only on $\Phi$, such that $\Phi(X,Y_R,Y_B)\ge c(\delta)\lvert X\rvert\thinspace \lvert Y_R\rvert^U\lvert Y_B\rvert^V$ whenever every $x\in X$ has at least $(p_R+\delta)\lvert Y_R\rvert$ red neighbours in $Y_R$ and at least $(p_B+\delta)\lvert Y_B\rvert$ blue neighbours in $Y_B$. The colouring inside $X$ is arbitrary.

**Definition 13.2.** A pair $(a,b)$ of real numbers is a *universal price* for $\Phi$ if there is $K_0\gt 0$, depending only on $\Phi,a,b$, such that every triple with

$$
\Phi(X,Y_R,Y_B)\ge K_0\lvert Y_R\rvert^U\lvert Y_B\rvert^V\gt 0
$$

has a subtriple $(X',Y_R',Y_B')$ and a vertex $v\in X'$ for which at least one of the following holds.

- Some subtriple of $(X'\cap N_R(v),\thinspace Y_R'\cap N_R(v),\thinspace Y_B')$ has score at least $e^{-a}\Phi(X,Y_R,Y_B)$.

- Some subtriple of $(X'\cap N_B(v),\thinspace Y_R',\thinspace Y_B'\cap N_B(v))$ has score at least $e^{-b}\Phi(X,Y_R,Y_B)$.

Thus $a$ is the cost of a red step and $b$ is the cost of a blue step, with the power of $\lvert X\rvert$ normalized to one. The letter $a$ has nothing to do with the function $a(x)=2g(x)-xh(x)$. The score of Theorem 12.4 is of this kind with two positive exponents. A score with one extension set, in which $\lvert X\rvert$ has the power $w$ and $\lvert Y\rvert$ the power one, gives the case $U=1/w$, $V=0$ after we take its power $1/w$.

**Lemma 13.3.** If $(a,b)$ is a universal price for a score of type $(U,V;p_R,p_B)$, then

$$
e^{-a}p_R^{-U}+e^{-b}p_B^{-V}\le1 . \tag{13.1}
$$

In particular, if $p_R,p_B\le\frac12$, then

$$
e^{-a}2^U+e^{-b}2^V\le1 . \tag{13.2}
$$

*Proof.* Suppose that (13.1) fails. By continuity there is $\varepsilon\gt 0$ such that $\pi_R=p_R+\varepsilon$ and $\pi_B=p_B+\varepsilon$ are less than $1$ and the numbers $\alpha=e^{-a}\pi_R^{-U}$ and $\alpha'=e^{-b}\pi_B^{-V}$ satisfy $\alpha+\alpha'\gt 1$. Since $\alpha,\alpha'\gt 0$, we have $\max(0,1-\alpha')\lt \min(1,\alpha)$. Choose $d$ strictly between these two numbers. Then $0\lt d\lt 1$ and

$$
\theta:=\max\bigl\lbrace e^a d\thinspace \pi_R^U,\enspace e^b(1-d)\thinspace \pi_B^V\bigr\rbrace \lt 1 . \tag{13.3}
$$

Put $\delta=\min(\delta_0,\varepsilon/2)$ and $c=c(\delta)$. These numbers do not depend on the quantities $L$, $\eta$ and $N$ that are chosen next.

Let $L\ge1$ be an integer and $\eta\gt 0$. Take three disjoint sets $X,Y_R,Y_B$ of size $N$. Colour all pairs independently. A pair inside $X$ is red with probability $d$, a pair in $X\times Y_R$ is red with probability $\pi_R$, and a pair in $X\times Y_B$ is blue with probability $\pi_B$. Consider at most $L$ distinct vertices of $X$, called pivots, and give each of them a colour. Let $m$ of them be red and $j$ blue. The following three sets are determined.

- The set of $x\in X$ that are joined to every red pivot in red and to every blue pivot in blue. It contains no pivot.

- The set of $y\in Y_R$ that are joined to every red pivot in red.

- The set of $y\in Y_B$ that are joined to every blue pivot in blue.

The size of each set is a sum of at most $N$ independent indicators. Each indicator has mean $\mu=d^m(1-d)^j$ for the first set, $\mu=\pi_R^m$ for the second and $\mu=\pi_B^j$ for the third. By Hoeffding's inequality a given size exceeds $(\mu+\eta)N$ with probability at most $e^{-2\eta^2N}$. In the same way, a given vertex of $X$ has fewer than $(\pi_R-\varepsilon/2)N$ red neighbours in $Y_R$, or fewer than $(\pi_B-\varepsilon/2)N$ blue neighbours in $Y_B$, with probability at most $2e^{-\varepsilon^2N/2}$. There are $O_L(N^L)$ choices of pivots and colours. Hence for all sufficiently large $N$ there is a colouring in which none of these events occurs. We fix such a colouring.

Every $x\in X$ has at least $(p_R+\delta)N$ red neighbours in $Y_R$ and at least $(p_B+\delta)N$ blue neighbours in $Y_B$. So the score of the whole triple is at least $cN^{1+U+V}$. We now make $L$ steps as in Definition 13.2, always with the same price $(a,b)$. Before each step the current score is at least $c\thinspace e^{-L\max(\lvert a\rvert,\lvert b\rvert)}N^{1+U+V}$. For $N$ sufficiently large this is more than $K_0N^{U+V}$. The score is positive, so condition (i) of Definition 13.1 gives $\lvert Y_R\rvert^U\lvert Y_B\rvert^V\gt 0$ for the current sets, and the step is available. After a step with pivot $v$ all later sets of rows are contained in a neighbourhood of $v$. Hence the pivots are distinct. By induction the current three sets are contained in the three sets listed above for the pivots used so far, whatever subsets were taken on the way.

Suppose that $m$ red and $j$ blue steps were made, so $m+j=L$. We compare the lower bound for the final score with condition (i) and divide by $N^{1+U+V}$. This gives

$$
c\thinspace e^{-am-bj}\le\bigl(d^m(1-d)^j+\eta\bigr)\bigl(\pi_R^m+\eta\bigr)^U\bigl(\pi_B^j+\eta\bigr)^V .
$$

Such a pair $(m,j)$ exists for every $\eta\gt 0$, and there are only $L+1$ pairs. So one pair occurs for a sequence of values $\eta\to0$. For this pair

$$
c\le\bigl(e^ad\thinspace \pi_R^U\bigr)^m\bigl(e^b(1-d)\pi_B^V\bigr)^j\le\theta^L .
$$

Here $L$ was arbitrary, and $c\gt 0$ and $\theta\lt 1$ do not depend on $L$. This is a contradiction, and (13.1) follows. If $p_R,p_B\le\frac12$, then $p_R^{-U}\ge2^U$ and $p_B^{-V}\ge2^V$, which gives (13.2). ∎

### 13.2. The all-orders test

A *word* is a finite sequence of the letters red and blue. A *price rule* is a function that assigns to every word $\sigma$ a pair $(a(\sigma),b(\sigma))$ of real numbers. The step after the word $\sigma$ is charged $a(\sigma)$ if it is red and $b(\sigma)$ if it is blue. So the price is fixed before the next colour is seen. The *charge* $A(\sigma)$ of a word is the sum of the charges of its letters. A rule may depend on $k$. It may also be designed for given final numbers of red and blue letters.

We recall where the test comes from. In a process with two extension sets and target order $k$ for both colours, one stops after $m\ge1$ red steps when $\lvert Y_R\rvert\ge ne^{-k\Delta(m/k)}$, and after $j\ge1$ blue steps when $\lvert Y_B\rvert\ge ne^{-k\Delta(j/k)}$. As long as the process continues, the sizes of both sets are at most these bounds. For $m=0$ or $j=0$ the bound is $n$ and is trivial. If the initial score is at least $c\thinspace n^{1+U+V}$, the number of available rows after a word $\sigma$ with $m$ red and $j$ blue letters is therefore at least $c\thinspace ne^{-\lambda(\sigma)}$, where

$$
\lambda(\sigma)=A(\sigma)-kU\Delta(m/k)-kV\Delta(j/k) \tag{13.4}
$$

is called the *loss* at $\sigma$. As in Section 5, a word that ends with the $k\text{th}$ red step and has probability $e^{-o(k^2)}$ yields at least $n^k\exp(-\sum\lambda-o(k^2))$ red cliques of order $k$, where the sum is over the prefixes that precede the red steps. For the target $e^{-\gamma k^2}$ one needs that this sum is at most $\gamma k^2+o(k^2)$. Such a word can have up to $k-1$ blue letters.

**Definition 13.4.** Let a price rule be given for each $k\ge1$. For a word with $k$ red and $k-1$ blue letters whose last letter is red, let $A_i$ be the charge of the prefix before the $i\text{th}$ red letter and let $j_i$ be the number of blue letters in this prefix. The *all-orders test* holds if there are numbers $\varepsilon_k\to0$ such that for every $k$ and every such word

$$
\sum_{i=1}^k\Bigl[A_i-kU\Delta\Bigl(\frac{i-1}k\Bigr)-kV\Delta\Bigl(\frac{j_i}k\Bigr)\Bigr]\le(\gamma+\varepsilon_k)k^2 . \tag{13.5}
$$

A complete argument would also have to treat other words. We only use these. Let $h_\ast \gt 0$ be the root of (7.4) and put

$$
\varphi(u)=\frac1{e^{h_\ast /u}-1}\quad(0\lt u\le1),\qquad \varphi(0)=0,\qquad s(t)=\int_0^t\varphi(1-v)\thinspace \mathrm d v . \tag{13.6}
$$

The function $\varphi$ is continuous and strictly increasing on $[0,1]$. Hence $s$ is continuously differentiable, $s'(t)=\varphi(1-t)$ is strictly decreasing and positive for $t\lt 1$, $s(0)=0$, and $s(1)=1$ by (7.4). Finally let

$$
\beta(v)=v\log2-\Delta(v),\qquad I_R=\int_0^1\beta(t)\thinspace \mathrm d t,\qquad I_B=\int_0^1\beta(s(t))\thinspace \mathrm d t . \tag{13.7}
$$

**Theorem 13.5.** Let $U,V\ge0$ and let $g$ be continuous on $[0,1]$, all independent of $k$. Suppose that for each $k$ a price rule is given whose values satisfy (13.2), and that the all-orders test holds. Then

$$
\gamma\enspace \ge\enspace \log{C_{\mathrm{Con}}}+U I_R+V I_B . \tag{13.8}
$$

By Lemma 13.3 the hypothesis on the values holds if each value $(a,b)$ is a universal price for some score of type $(U,V;p_R,p_B)$ with $p_R,p_B\le\frac12$. The score may be different for different values. The theorem also covers proofs that estimate the charge from above by comparison costs $C_i$ with $A_i\le C_i+o(k)$, uniformly in the word and in $i$, as in Lemma 5.2. If (13.5) holds with $C_i$ in place of $A_i$, then it holds for $A_i$ with other numbers $\varepsilon_k$.

### 13.3. An entropy maximization

The term $\log{C_{\mathrm{Con}}}$ is the maximum of an integral over the possible densities of blue steps in red time. For $z\ge0$ let

$$
\chi(z)=(1+z)\log(1+z)-z\log z,\qquad\chi(0)=0 .
$$

This function is continuous, strictly concave and increasing, since $\chi'(z)=\log(1+1/z)$ for $z\gt 0$. If $M'$ red and $zM'$ blue steps are arranged in arbitrary order, the logarithm of the number of orders is $\chi(z)M'$ up to a logarithmic error. Suppose that the blue steps have density $\varrho(t)$ at red time $t$. Then $k\int_0^t\chi(\varrho(v))\thinspace \mathrm d v$ is the leading term of the logarithm of the number of prefixes up to red time $t$, and the integral of this over $t$ is the left side of (13.9) below, multiplied by $k$.

**Proposition 13.6.** For every integrable $\varrho\colon[0,1]\to[0,\infty)$ with $\int_0^1\varrho(t)\thinspace \mathrm d t=1$ we have

$$
\int_0^1(1-t)\thinspace \chi(\varrho(t))\thinspace \mathrm d t\enspace \le\enspace \log{C_{\mathrm{Con}}} , \tag{13.9}
$$

with equality if and only if $\varrho=s'$ almost everywhere.

*Proof.* Let $0\le t\lt 1$ and $u=1-t$. Since $1+1/\varphi(u)=e^{h_\ast /u}$, we have $(1-t)\chi'(s'(t))=u\cdot h_\ast /u=h_\ast$. By concavity,

$$
(1-t)\chi(\varrho(t))\le(1-t)\chi(s'(t))+h_\ast \bigl(\varrho(t)-s'(t)\bigr),
$$

and the inequality is strict if $\varrho(t)\ne s'(t)$. Both $\varrho$ and $s'$ have integral one, so integration gives

$$
\int_0^1(1-t)\chi(\varrho(t))\thinspace \mathrm d t\le\int_0^1(1-t)\chi(s'(t))\thinspace \mathrm d t,
$$

with equality only if $\varrho=s'$ almost everywhere.

It remains to evaluate the right side. Put $\Lambda(u)=-\log(1-e^{-h_\ast /u})$ for $0\lt u\le1$. For $z=\varphi(u)$ we have $\log(1+z)=\Lambda(u)$ and $\log z=\Lambda(u)-h_\ast /u$. Hence $\chi(z)=\Lambda(u)+zh_\ast /u$, and

$$
\int_0^1u\thinspace \chi(\varphi(u))\thinspace \mathrm d u=\int_0^1u\Lambda(u)\thinspace \mathrm d u+h_\ast \int_0^1\varphi(u)\thinspace \mathrm d u=\int_0^1u\Lambda(u)\thinspace \mathrm d u+h_\ast .
$$

We have $\Lambda'(u)=h_\ast \varphi(u)/u^2$, and $u^2\Lambda(u)\to0$ as $u\to0$. Integration by parts gives

$$
\int_0^1u\Lambda(u)\thinspace \mathrm d u=\frac{\Lambda(1)}2-\frac12\int_0^1u^2\Lambda'(u)\thinspace \mathrm d u=\frac{\Lambda(1)}2-\frac{h_\ast }2 .
$$

The value is therefore $\frac12(h_\ast +\Lambda(1))=\frac12\bigl(h_\ast -\log(1-e^{-h_\ast })\bigr)$, which equals $\log{C_{\mathrm{Con}}}$ by Proposition 7.1. ∎

If all orders of $k$ red and $k-1$ blue steps are treated as equally likely, then $\varrho=1$, and the integral in (13.9) is only $\frac12\chi(1)=\log2$. In the extremal density the blue steps are concentrated at the beginning. The density starts at $s'(0)=1/(e^{h_\ast }-1)$, which is about $2.32$, and decreases to zero at the end. It is therefore not enough to look at alternating or uniformly random orders.

### 13.4. Proof of Theorem 13.5

**Lemma 13.7.** Let a price rule with values $(a',b')$ satisfy $e^{-a'}+e^{-b'}\le1$ for all words, and let $A'(\sigma)$ be the charge of $\sigma$. Then all prices are nonnegative, and for every $l\ge0$

$$
\sum_{\sigma}e^{-A'(\sigma)}\le1,
$$

where the sum is over all words of length $l$. Consequently, if $S$ is a set of $N\ge1$ words of the same length and $y\ge0$, then at most $Ne^{-y}$ words $\sigma\in S$ satisfy $A'(\sigma)\lt \log N-y$. At least one $\sigma\in S$ satisfies $A'(\sigma)\ge\log N$.

*Proof.* The first assertion is clear. For the second we use induction on $l$. The case $l=0$ is trivial. The two extensions of a word $\sigma$ of length $l$ contribute $e^{-A'(\sigma)}(e^{-a'(\sigma)}+e^{-b'(\sigma)})\le e^{-A'(\sigma)}$. If $q$ words of $S$ satisfy $A'(\sigma)\lt \log N-y$, then each of them contributes more than $e^y/N$ to the sum, so $q=0$ or $qe^y/N\lt 1$. For $y=0$ this gives $q\lt N$. ∎

*Proof of Theorem 13.5.* For the price rule of a given $k$ put $a'=a-U\log2$ and $b'=b-V\log2$, and let $A'$ be the corresponding charge. By (13.2) Lemma 13.7 applies to $A'$. For a word $\sigma$ with $m$ red and $j$ blue letters we have $A(\sigma)=A'(\sigma)+mU\log2+jV\log2$. By the definition of $\beta$ the loss (13.4) is

$$
\lambda(\sigma)=A'(\sigma)+kU\beta(m/k)+kV\beta(j/k) . \tag{13.10}
$$

*The words.* Fix an integer $M\ge2$ and put $t_i=i/M$ for $0\le i\le M$. Let

$$
\mu_i=\lfloor kt_i\rfloor,\qquad \nu_i=\lfloor(k-1)s(t_i)\rfloor .
$$

Then $\mu_M=k$ and $\nu_M=k-1$. Let $W$ be the set of all words that consist of $M$ consecutive blocks such that the $i\text{th}$ block has $r_i=\mu_i-\mu_{i-1}$ red and $l_i=\nu_i-\nu_{i-1}$ blue letters in any order, and such that the last letter of the word is red. For large $k$ all $r_i$ are positive, and $W$ is not empty. For $1\le i\le M-1$ the prefix that consists of the first $i$ blocks can be any of

$$
N_i=\prod_{i'\le i}\binom{r_{i'}+l_{i'}}{r_{i'}}
$$

words, and each of them occurs for the same number of words in $W$. By Lemma 13.7 with $y=\sqrt k$, the proportion of words in $W$ for which this prefix has $A'\lt \log N_i-\sqrt k$ is at most $e^{-\sqrt k}$. If $k$ is large, then $(M-1)e^{-\sqrt k}\lt 1$. So there is a word in $W$ for which, for every $i\le M-1$, the prefix $\sigma_i$ of the first $i$ blocks satisfies

$$
A'(\sigma_i)\ge\log N_i-\sqrt k . \tag{13.11}
$$

For the empty prefix $\sigma_0$ this holds with $N_0=1$. We fix such a word for each large $k$.

*The number of prefixes.* For integers $r\ge1$ and $l\ge0$ the largest term in the binomial expansion of $(r+l)^{r+l}$ is the one with $r^rl^l$. There are $r+l+1$ terms. Hence

$$
\log\binom{r+l}r\ge(r+l)\log(r+l)-r\log r-l\log l-\log(r+l+1)=r\thinspace \chi(l/r)-\log(r+l+1).
$$

For fixed $M$ and $k\to\infty$ we have $r_i/k\to1/M$, and $l_i/r_i$ tends to $M(s(t_i)-s(t_{i-1}))$, which is the mean value of $s'$ on $[t_{i-1},t_i]$. Since $\chi$ is continuous and concave, Jensen's inequality gives

$$
\log N_i\ge k\bigl(H(t_i)-o(1)\bigr),\qquad H(t)=\int_0^t\chi(s'(v))\thinspace \mathrm d v . \tag{13.12}
$$

*The losses.* Consider a red letter of the chosen word that lies in block $i+1$, where $0\le i\le M-1$. Let $m$ and $j$ be the numbers of earlier red and blue letters. Since the charges $a',b'$ are nonnegative, the charge $A'$ of the prefix before this letter is at least $A'(\sigma_i)$. We have $m/k\le t_{i+1}$, and $\chi(s')\le\chi(s'(0))$. By (13.11) and (13.12) the charge $A'$ of this prefix is at least

$$
k\Bigl(H(m/k)-\frac{\chi(s'(0))}M-o(1)\Bigr).
$$

We also have $\mu_i\le m\le\mu_{i+1}$ and $\nu_i\le j\le\nu_{i+1}$. Both $j/k$ and $s(m/k)$ differ by $O(1/k)$ at most from points of the interval $[s(t_i),s(t_{i+1})]$, whose length is at most $s'(0)/M$. So $\lvert j/k-s(m/k)\rvert\le2s'(0)/M$ for large $k$. Let $\omega$ be the modulus of continuity of $\beta$. By (13.10) the loss before this letter is at least

$$
k\Bigl(H(m/k)+U\beta(m/k)+V\beta(s(m/k))-\frac{\chi(s'(0))}M-V\omega\Bigl(\frac{2s'(0)}M\Bigr)-o(1)\Bigr),
$$

where $o(1)$ is uniform over the red letters for fixed $M$. We sum over the red letters, that is, over $m=0,\dots,k-1$, and divide by $k^2$. By (13.5) the result is at most $\gamma+\varepsilon_k$. The sums over $m$ are Riemann sums of continuous functions. Letting $k\to\infty$ with $M$ fixed, we get

$$
\gamma\ge\int_0^1H(t)\thinspace \mathrm d t+U I_R+V I_B-\frac{\chi(s'(0))}M-V\omega\Bigl(\frac{2s'(0)}M\Bigr).
$$

Now let $M\to\infty$. By Fubini's theorem and Proposition 13.6,

$$
\int_0^1H(t)\thinspace \mathrm d t=\int_0^1(1-t)\chi(s'(t))\thinspace \mathrm d t=\log{C_{\mathrm{Con}}} .
$$

This proves (13.8). ∎

We do not claim that (13.8) is sharp. Proposition 13.6 gives the exact maximum of the entropy integral, not the exact value of the best price rule.

### 13.5. Consequences

**Corollary 13.8.** In the situation of Theorem 13.5 suppose in addition that $g(x)\ge\gamma x$ on $[0,1]$. This holds for instance if $g$ is concave and $g(0)\ge0$. Put $\sigma_\ast =\int_0^1s(t)\thinspace \mathrm d t$. Then

$$
\gamma\enspace \ge\enspace \frac{\log{C_{\mathrm{Con}}}+(U/2+\sigma_\ast V)\log2}{1+U/2+\sigma_\ast V}\enspace \gt \enspace \log2 .
$$

*Proof.* We have $\beta(v)=v\log2-\gamma+g(1-v)\ge v(\log2-\gamma)$. Hence $I_R\ge\frac12(\log2-\gamma)$ and $I_B\ge\sigma_\ast (\log2-\gamma)$. We insert this in (13.8) and solve for $\gamma$. The last inequality holds because ${C_{\mathrm{Con}}}\gt 2$. ∎

So for such $g$ the test cannot give a base $e^\gamma\le2$. The lower bound for $\gamma$ in the corollary tends to $\log2$ when $U$ or $V$ tends to infinity, so the corollary gives no margin that is uniform in $U$ and $V$. If $g(x)\ge\gamma x$ and $\gamma\le\log2$, then $\beta\ge0$, and $I_R$ and $I_B$ are nonnegative. In general their signs depend on $g$.

The present profile has $\gamma\gt \log2$, and here the integrals have to be computed. The following inequalities are proved by an exact computation, listed in Section 14.

**Proposition 13.9.** For the present profile we have $0.07\lt \gamma-\log2\lt 0.071$ and $g(x)\ge\gamma x$ on $[0,1]$. Moreover $s'(0)\lt 2.34$, and

$$
\beta(1/2)\gt \frac3{25},\qquad I_R\gt \frac1{25},\qquad I_B\gt \frac1{25}.
$$

The function $\beta$ is not positive everywhere, since $\beta(1)=\log2-\gamma+g(0)$ is negative. Numerically $\beta(1/2)=0.1241\ldots$, $I_R=0.0850\ldots$ and $I_B=0.0506\ldots$. The inequality $g(x)\ge\gamma x$ is checked on each interval between consecutive knots, where $g(x)-\gamma x$ is a quadratic polynomial. For the integrals we use the bracket $0.357772\lt h_\ast \lt 0.357775$ of Proposition 7.1. Since $\varphi$ is increasing in $u$ and decreasing in $h_\ast$, rectangle sums give rational lower and upper bounds for $s$ at the points of an equidistant mesh. Since $g$ is increasing, $\beta(v)\ge v_0\log2-\gamma+g(1-v_1)$ for $v_0\le v\le v_1$. Averaging these lower bounds over the mesh gives the two integrals. The first program uses $256$ panels and integrates from $t=0$. The second uses $512$ panels and bounds $1-s$ from the other end.

**Corollary 13.10.** Let $U,V\ge0$. For the present profile no family of price rules with (13.2) passes the all-orders test. The same is true for every continuous function $g_1$ on $[0,1]$ with $g_1(1)\le g(1)$ and $g_1(1)-g_1(1-t)\le\Delta(t)$ for $0\le t\le1$.

*Proof.* For $g$ the test would give $\gamma\ge\log{C_{\mathrm{Con}}}+(U+V)/25\ge\log{C_{\mathrm{Con}}}$. But $\gamma\lt \log2.146355\lt \log{C_{\mathrm{Con}}}$. For $g_1$ the function $\beta$ does not decrease at any point, so the integrals do not decrease either. The test would give $g_1(1)\ge\log{C_{\mathrm{Con}}}\gt \gamma$, which is a contradiction. ∎

This does not contradict Theorem 1.1. The proof of that theorem uses one extension set and the path conditions only for ratios $\ell/k$ in $[\frac3{10},\frac{169}{200}]$. On the diagonal it makes a single step to a neighbourhood and never needs (13.5).

**Remark 13.11.** One can try to discard words on the ground that they cannot occur. If the loss $\lambda(\sigma)$ is less than $-\kappa k$ for some fixed $\kappa\gt 0$, then for large $k$ the guaranteed number of rows after $\sigma$ exceeds $n$, so $\sigma$ does not occur. This simple criterion does not exclude the words used above. If $\beta\ge0$, then (13.10) shows that all losses are nonnegative. For the present profile the same holds up to $o(k)$ if $U+2.34V\le10$. To see this, note that $\beta(v)\ge-0.071v$, that $s(t)\le2.34t$, and that $\chi(s'(v))$ is decreasing in $v$, so $H(t)\ge tH(1)\ge t\log{C_{\mathrm{Con}}}\ge0.71t$. For a prefix that ends in block $i+1$, the loss is therefore at least

$$
k\bigl(0.71t_i-0.071(U+2.34V)t_{i+1}-o(1)\bigr)\ge-k\Bigl(\frac{0.71}M+o(1)\Bigr)
$$

for fixed $M$. We may let $M=M(k)$ tend to infinity sufficiently slowly. The resulting words have all losses at least $-o(k)$ and still give (13.8). This says nothing about criteria that use the actual sizes of the extension sets.

### 13.6. Short red words after many blue steps

Theorem 13.5 uses only words that complete a red clique. The process can also stop earlier, after $m\lt k$ red steps, and complete the clique inside $Y_R$ by induction. We now look at the inequalities that belong to these stops when $m$ is small compared with $k$.

In this subsection we assume that $g$ is continuously differentiable with derivative $h$, that $r$ is continuous on $[0,1]$ and piecewise continuously differentiable, that $r(1)=g(1)=\gamma$, and that for $x\lt 1$ close to $1$, with finitely many exceptions,

$$
0\le q(x)\le\frac{2r(x)}x-2g(x),\qquad q(x)=r'(x)-xh(x). \tag{13.13}
$$

The functions $g,r$ of Section 2 have these properties if they satisfy conditions (0) and (1). In particular (13.13) is a rearrangement of condition (1), because $a=2g-xh$. Suppose that the process stops with $m$ red steps because $\lvert Y_R\rvert\ge ne^{-k\Delta(T)}$, where $T=m/k\lt 1$. By the computation in Section 5 with $x=1$, the red cliques found inside $Y_R$ suffice if the sum of the losses before the $m$ red steps is at most $k^2\Gamma(T)$ plus an error term, where

$$
\Gamma(T)=\gamma-r(1-T)-(1-T)\Delta(T). \tag{13.14}
$$

The error has to be paid by the difference $E(k,k)-E(k,k-m)=\varepsilon m(4k-m)+Bm$ of the terms (2.1), where $\varepsilon\gt 0$ is arbitrary and $B=B(\varepsilon)$ does not depend on $k$. This is at most $5\varepsilon km$ for large $k$. We therefore say that a word with $m$ red letters whose last letter is red *passes the extension test with error* $\varepsilon$ if

$$
\sum\lambda\le k^2\Gamma(m/k)+\varepsilon km , \tag{13.15}
$$

where the sum is over the $m$ prefixes that precede the red letters. The functions $g,r$ and the exponents $U,V$ do not depend on $\varepsilon$.

**Lemma 13.12.** There are $K\gt 0$ and $T_1\in(0,1)$ such that $\lvert \Gamma(T)\rvert\le KT^2$ for $0\le T\le T_1$.

*Proof.* We have $\Delta'(T)=h(1-T)$, and hence $\Gamma'(T)=r'(1-T)+\Delta(T)-(1-T)h(1-T)=q(1-T)+\Delta(T)$ with finitely many exceptions. Since $\Gamma(0)=0$ and $\Gamma$ is continuous,

$$
\Gamma(T)=\int_{1-T}^1q(y)\thinspace \mathrm d y+\int_0^T\Delta(v)\thinspace \mathrm d v .
$$

By (13.13) the function $q$ is bounded near $1$, so $r$ is Lipschitz there. The function $2r(x)/x-2g(x)$ is then Lipschitz near $1$, and it vanishes at $1$. Hence $0\le q(x)\le K_1(1-x)$ near $1$ for some $K_1$. Moreover $\lvert \Delta(v)\rvert\le v\max\lvert h\rvert$. Both integrals are therefore $O(T^2)$. ∎

The point of the lemma is that $\Gamma(T)$ has no linear term at $T=0$.

**Theorem 13.13.** Let $U\ge0$ and $V\gt 0$ be fixed, and let price rules with (13.2) be given for all $k$. Suppose that for all $s_0\in(0,1)$ and $\varepsilon\gt 0$ and all sufficiently large $k$ the word consisting of $\lfloor s_0k\rfloor$ blue letters followed by one red letter passes the extension test with error $\varepsilon$. Then

$$
\Delta(v)\ge v\log2\qquad(0\le v\le1), \tag{13.16}
$$

and in particular

$$
\gamma\ge\log2+g(0).
$$

If all blue prices are at least $V\log2+\rho$ for a fixed $\rho\gt 0$, then $\log2$ can be replaced by $\log2+\rho/V$ in both inequalities.

*Proof.* Let $\rho\ge0$ be such that all blue prices are at least $V\log2+\rho$. By (13.2) this is always true for $\rho=0$. Let $j=\lfloor s_0k\rfloor$. The word has one red letter, and the prefix before it has $j$ blue and no red letters. Since $\Delta(0)=0$, its loss is at least $j(V\log2+\rho)-kV\Delta(j/k)$. By (13.15) with $m=1$ and Lemma 13.12 the loss is at most $K+\varepsilon k$ for large $k$. We divide by $k$ and let $k\to\infty$. This gives

$$
V\bigl(s_0\log2-\Delta(s_0)\bigr)+s_0\rho\le\varepsilon .
$$

Letting $\varepsilon\to0$ and dividing by $V$ we obtain $\Delta(s_0)\ge s_0(\log2+\rho/V)$ for $0\lt s_0\lt 1$. By continuity this holds for $0\le s_0\le1$, and for $s_0=1$ it reads $\gamma-g(0)\ge\log2+\rho/V$. ∎

If the thresholds $p_R,p_B\in(0,1)$ are not both at most $\frac12$, the same proof with (13.1) gives $\log(1/p_B)$ in place of $\log2$. If $V=0$ and all blue prices are at least a fixed $b_0\gt 0$, the same word shows that the extension test fails for every $\varepsilon\lt b_0s_0$ and all large $k$, because the loss is at least $b_0\lfloor s_0k\rfloor$.

No condition such as $g(x)\ge\gamma x$ is needed in Theorem 13.13. For $g(0)\ge0$ it excludes $e^\gamma\lt 2$. The present profile satisfies $\gamma\gt \log2+g(0)$, but it violates (13.16) at $v=\frac12$, because $\beta(1/2)\gt 3/25$. So for this profile and every fixed $V\gt 0$ the extension test fails when $\varepsilon$ is small, for instance when $\varepsilon\le3V/25$. The theorem does not apply to schemes in which $V$ tends to zero with $\varepsilon$.

### 13.7. One extension set near the diagonal

We keep the assumptions on $g$ and $r$ from the previous subsection. With one extension set the blue price has no fixed lower bound such as $V\log2$, and a rule could try to make blue steps cheap. The next theorem shows that this does not help near the diagonal. It allows arbitrarily large red prices and assumes only that the gain from the size of the extension set is at most proportional to the number of red steps. For $x\in(0,1]$ and $0\le T\le x$ put

$$
\Gamma_x(T)=r(x)-r(x-T)-(x-T)\bigl(g(x)-g(x-T)\bigr).
$$

This is the quantity that corresponds to (13.14) for the ratio $\ell/k=x$, and $\Gamma_1=\Gamma$.

**Theorem 13.14.** Let $C\ge0$. For each $k$ let a price rule with $e^{-a}+e^{-b}\le1$ be given, and let $G_k(\sigma)$ be real numbers with

$$
G_k(\sigma)\le C\thinspace m(\sigma)+\delta_kk,\qquad\delta_k\to0,
$$

for all words $\sigma$, where $m(\sigma)$ is the number of red letters. Define the loss at $\sigma$ as $A(\sigma)-G_k(\sigma)$. Then there are $T\in(0,1)$, $\varepsilon\gt 0$ and $x_0\in(T,1)$, depending only on $g$, $r$ and $C$, with the following property. For all sufficiently large $k$ there is a word with $m=2\lfloor Tk/2\rfloor$ red and $\lfloor k/2\rfloor$ blue letters, ending in red, such that for every $x\in[x_0,1]$ the sum of the losses before its red letters is greater than

$$
k^2\Gamma_x(m/k)+\varepsilon km .
$$

The price rule may depend on the numbers of red and blue letters in this word, since the proof uses only one such pair for each $k$.

*Proof.* Let $K,T_1$ be as in Lemma 13.12. Choose $T\in(0,T_1]$ so small that $\frac14\log(1/T)\ge K+\frac C2+1$, and put $\varepsilon=T/4$. Let $l=\lfloor Tk/2\rfloor$, $m=2l$ and $j=\lfloor k/2\rfloor$. There are $\binom{j+l}l$ words with $l$ red and $j$ blue letters. By Lemma 13.7 one of them has charge at least

$$
\log\binom{j+l}l=\sum_{i=1}^l\log\frac{j+i}i\ge l\log\frac jl .
$$

Append $l$ red letters to this word. All prices are nonnegative. So the charge before each of the last $l$ red letters is at least $l\log(j/l)$, and the charge before each of the first $l$ red letters is at least zero. The sum of $G_k$ over the $m$ prefixes in question is at most $C\sum_{i\lt m}i+\delta_kkm\le\frac12Cm^2+\delta_kkm$. Hence the sum of the losses is at least

$$
l^2\log\frac jl-\frac{Cm^2}2-\delta_kkm .
$$

Divided by $k^2$, this tends to $\frac14T^2\log(1/T)-\frac12CT^2\ge(K+1)T^2$ as $k\to\infty$.

The function $\Gamma_x(T')$ is continuous in $(x,T')$, and $\Gamma_1(T)\le KT^2$. So there are $x_0\in(T,1)$ and $k_1$ such that $\Gamma_x(m/k)\le(K+\frac14)T^2$ for $x\in[x_0,1]$ and $k\ge k_1$. The term $\varepsilon km/k^2$ is at most $\varepsilon T=\frac14T^2$. The bound in the theorem, divided by $k^2$, is therefore at most $(K+\frac12)T^2$, which is smaller than the limit above. ∎

The hypotheses hold for the scores with one extension set that we have considered. If the exponent $U$ of the extension set is fixed, then the gain is $kU\Delta(m/k)\le U\max\lvert h\rvert\thinspace m$, and the prices satisfy $e^{-a}+e^{-b}\le1$ by (13.1) for every threshold in $(0,1)$. The conclusion is that, with a fixed bound $C$, the argument of Section 5 cannot be extended to ratios $\ell/k$ arbitrarily close to $1$ in the form in which it pays for all words. It does not identify the largest possible ratio, and it does not explain the particular endpoint $\frac{169}{200}$ in Section 6.

For one finite menu with positive prices this can be seen directly from the path conditions. Let $b_{\min}\gt 0$ be the smallest blue price of the menu. Condition (5.3) at $t=0$ gives $C_T\ge b_T(0)\ge b_{\min}$. The part of the integral in (5.4) that contains $g$ is $O(T^2)$. Dividing (5.4) by $T$ and letting $T\to0$, we find that the limit of $q$ at $x$ from the left is at least $b_{\min}$. By (13.13) this is false for all $x$ sufficiently close to $1$.

### 13.8. What is not excluded

The results of this section apply to arguments that pay for every order of the pivot colours, that use only the upper bounds $ne^{-k\Delta}$ for the sizes of the extension sets, and that stop at the thresholds given by the same function $g$. They leave open arguments that prove that certain orders do not occur, that use the actual sizes of the sets, that have additional stopping rules, or that use a function $g$ of a different shape. They also do not say that a better constant than ${C_{\mathrm{Con}}}$ is out of reach for two extension sets. By Theorem 13.5 the all-orders test on the diagonal, with prices that satisfy (13.2), can improve on ${C_{\mathrm{Con}}}$ only if $U I_R+V I_B\lt 0$.

## 14. Programs and data

The programs and the certificate data are distributed together with this paper. They need only Python 3.10 or later and its standard library. The command `python verify_all.py` first compares every file with a list of SHA-256 hashes and then runs the short checks, which take a few minutes. The command `python verify_all.py full` runs all checks. Every decision in a program is a comparison of integers or of rational numbers. Floating-point numbers occur only in printed output and in the choice of a value that is printed. All certificate data are integers. They were found by numerical searches, and nothing about these searches is trusted, because every condition is tested on the data as they stand.

| statement | folder | programs |
| --- | --- | --- |
| Proposition 6.1, (i)–(iv) | `asymptotic` | `verify_profile`, `recount_profile` |
| Proposition 6.1, (v) | `asymptotic` | `verify_blue`, `recount_blue` |
| Proposition 6.1, (vi) | `asymptotic` | `verify_red`, `recount_red` |
| Proposition 6.1, (i)–(vi) | `asymptotic` | `third_checker` |
| Proposition 7.1 | `comparison` | `verify_conlon`, `recount_conlon`, |
| | | `third_conlon` |
| Proposition 8.4, $N=7$ | `finite/flags` | `verify7`, `recount7` |
| Proposition 8.4, $N=8$ | `finite/flags` | `verify8`, `recount8` |
| Proposition 9.10 | `finite/seven` | `verify_seven`, `recount_seven` |
| Proposition 10.1(iii) | `finite/weighted` | `verify_weighted`, `recount_weighted` |
| Lemma 11.7 | `finite/exchange` | `verify_exchange`, `recount_exchange` |
| Proposition 13.9 | `obstruction` | `verify_obstruction`, |
| | | `recount_obstruction` |
| Theorem A.1, enclosure of $\kappa_\ast$ | `sphere` | `verify_kappa`, `recount_kappa` |

**Table 9.** The programs for each computational statement. The folders are inside the folder `verification`, and the names of the programs end in `.py`.

Table 9 lists the programs. The programs for one statement share the mathematical statement and the data file, if there is one, but no code, and they use different methods where this was possible.

*Large orders.* The two groups of programs for Proposition 6.1 differ in the direction of integration, in the enclosure of logarithms, in the treatment of the blue maximum, which is bounded by a trapezoidal sum in one group and integrated exactly in the other, and in the computation of the constants of the red condition. The program `third_checker` was written separately. It tests parts (i)–(vi) again, and it also proves the margins in Table 2. The program `verify_red` reports $1{,}496{,}250$ tests. These are the $1{,}495{,}775$ inequalities of the text and one more trivial test in each of the $475$ cells. Part (vii) is proved in the text.

*Flag algebras.* For $N=7$ the first program tabulates all $2^{21}$ labelled graphs, and the second one works with the orbits of the symmetric group and eliminates without fractions. For $N=8$ the first program reads a list of the $12346$ isomorphism classes and proves that it is complete from canonical forms and orbit sizes. The second one generates the classes itself. The four programs also compare the smallest surplus in each row with the last column of Table 3. The proofs use only that it is positive.

*Scalar inequalities.* In Sections 9, 10 and 11 the first program of each pair writes the polynomials in Bernstein form, and the second one uses tangents and chords. The constants that one stage takes from an earlier one are typed into the programs or stored in the data. A table in the documentation of the programs compares each of them with the proved value. The programs for Section 11 read the rows of Proposition 10.1 without proving them, so the two stages have to be run together.

*Remaining statements.* The programs in the folder `obstruction` also test the enclosure $0.357772\lt h_\ast \lt 0.357775$ with their own code. They confirm in addition a numerical example for Theorem 12.4, which is not used in a proof. The programs do not check the arguments that reduce the theorems to these finite statements. Those are in the text.

Another program, `controls`, changes a few integers in copies of the data and runs the unmodified checking programs on them. It confirms that they stop with an error at the intended test. There is one exception. The second program for $N=8$ does not read the list of graphs, so it accepts a copy in which a graph in this list is repeated, as it should, while the first program rejects this copy. The controls show only that these particular changes are detected.

### Data from other work

The eight-vertex certificates for the pair $(6,6)$ are derived from the certificate of Pinho [16], as explained in Section 8.6. The licence of his repository is reproduced in the distributed files. No other certificate or program from another author is included.

## 15. Use of AI tools

The constructions, the proofs, the search for the certificates, the programs and the text of this paper were developed with substantial assistance from AI systems, under the direction and review of the author. The systems were GPT-6.3 Astra Pro (OpenAI), Claude Opus 5.6 (Anthropic) and Gemini through the Antigravity tool (Google). The author takes responsibility for the content.

The arguments and certificates were first produced in long sessions with GPT-6.3 Astra Pro. Separate sessions with Claude Opus 5.6 then examined every theorem and every computational statement of this paper for errors. In these sessions the checking programs were run again from a clean copy, further programs were written from the statements alone, and the errors that were found in the notes were corrected. Finally the text was written from the examined notes with the help of the same system, and each section was compared with these notes in a further session. This examination was done by AI systems. It does not replace refereeing by mathematicians, and no part of the paper has been formally verified in a proof assistant.

## Appendix A. Threshold colourings of points on a sphere

This appendix concerns one family of colourings. It shows that these colourings do not have asymptotically fewer monochromatic cliques than a random colouring. It is not used in the rest of the paper.

### A.1. Statement

Let $t\ge2$ be the order of the clique, put $M=\binom t2$, and let $U_1,\dots,U_t$ be independent uniform points of the unit sphere $S^{d-1}\subset{\mathbb R}^d$. For measurable $f\colon{\mathbb R}\to[0,1]$ put

$$
P(f)={\mathbb E}\prod_{1\le i\lt j\le t}f\bigl(\sqrt d\thinspace \langle U_i,U_j\rangle\bigr),\qquad \rho(f)=2^{M-1}\bigl(P(f)+P(1-f)\bigr).
$$

If a pair is coloured red with probability $f(\sqrt d\thinspace \langle U_i,U_j\rangle)$, independently for different pairs once the points are given, then $P(f)+P(1-f)$ is the expected proportion of monochromatic $t$-sets among independent uniform points. The number $\rho(f)$ is the ratio of this proportion to the value $2^{1-M}$ of the random colouring. For a real number $b$ let $f_b(x)={\mathbf 1}_{\lbrace \lvert x\rvert\le b\rbrace }$. This is the colouring in which a pair is red if the absolute value of $\sqrt d$ times the inner product is at most $b$. We call it a band.

Let $Z$ be a standard normal variable, let $b_\ast =0.67448\ldots$ be defined by ${\mathbb P}(\lvert Z\rvert\le b_\ast )=\frac12$, and put

$$
a_\ast ={\mathbb E}\bigl[Z^2-1\bigm|\lvert Z\rvert\le b_\ast \bigr]=-0.8573\ldots,\qquad \kappa_\ast =a_\ast ^4\Bigl(\frac1{16}+\frac{a_\ast ^2}{72}\Bigr),\quad 0.0392840\lt \kappa_\ast \lt 0.0392842 .
$$

**Theorem A.1.** Let $d=d(t)\ge1$ be integers.

- (i) For every choice of $d(t)$ and of real numbers $b(t)$ we have $\liminf_{t\to\infty}\rho(f_{b})\ge1$. In other words, the expected proportion of monochromatic $t$-sets is at least $(1-o(1))2^{1-\binom t2}$.

- (ii) If $d=o(t^2)$, then $\log\rho(f_b)=(\log2+o(1))\binom t2$ uniformly in $b\in{\mathbb R}$.

- (iii) If $ct^2\le d\le Ct^2$ for all large $t$ with constants $0\lt c\le C$, then for every choice of $b(t)$

  $$
  \liminf_{t\to\infty}\log\rho(f_b)\enspace \ge\enspace \frac{\kappa_\ast }{C^2}\enspace \gt \enspace \frac{0.039}{C^2}.
  $$

- (iv) Let $d\ge ct^2$ with a constant $c\gt 0$, and let $f=f_t\colon{\mathbb R}\to[0,1]$ be even and measurable, where $f$ may depend on $t$. Then $\liminf_{t\to\infty}\rho(f)\ge1$. Moreover, put $p={\mathbb E} f(Z)$ and, if $p\gt 0$, $a={\mathbb E}[(Z^2-1)f(Z)]/p$. Along every subsequence on which $\rho(f)$ is bounded we have $p=\frac12+O(1/t)$ and

  $$
  \log\rho(f)\enspace \ge\enspace \Bigl(\frac{t^2}d\Bigr)^2a^4\Bigl(\frac1{16}+\frac{a^2}{72}\Bigr)+o(1),
  $$

  where the error terms depend only on $c$ and on the bound for $\rho(f)$.

The theorem is asymptotic. It gives no inequality for a fixed $t$, and it gives no rate. It does not treat one-sided thresholds ${\mathbf 1}_{\lbrace x\ge b\rbrace }$, and for $d=o(t^2)$ it does not treat even kernels other than bands. It says nothing about general graphons, and it is not a lower bound for $c_t$.

The constant $1$ in (i) and (iv) cannot be increased. For fixed $t$ and $d\to\infty$ the numbers $\sqrt d\thinspace \langle U_i,U_j\rangle$, $i\lt j$, converge jointly to independent standard normal variables, by the central limit theorem applied to the inner products of independent Gaussian vectors, whose norms divided by $\sqrt d$ tend to one. The boundary of the band is a null set, so $\rho(f_{b_\ast })\to2^{M-1}(2^{-M}+2^{-M})=1$. Choosing $d(t)$ large enough for each $t$ gives a sequence with $\rho(f_{b_\ast })\to1$.

### A.2. Deduction of the theorem from its parts (ii) and (iv)

Since $1-f_b$ may be exchanged with $f_b$ in $\rho$, both colours play the same role.

For (iii), pass to a subsequence along which $\log\rho(f_b)$ tends to its lower limit. If this limit is infinite there is nothing to prove. Otherwise $\rho(f_b)$ is bounded, and (iv) gives ${\mathbb P}(\lvert Z\rvert\le b)=p\to\frac12$. Hence $b\to b_\ast$, and $a\to a_\ast$ by continuity. Since $t^2/d\ge1/C$, the inequality in (iv) gives (iii). It remains to prove the enclosure of $\kappa_\ast$. Integration by parts gives $a_\ast =-4b_\ast (2\pi)^{-1/2}e^{-b_\ast ^2/2}$, so $a_\ast ^2=\frac8\pi b_\ast ^2e^{-b_\ast ^2}$, and the function $b^2e^{-b^2}$ is increasing on $(0,1)$. The partial sums of the alternating series for $\int_0^be^{-u^2/2}\thinspace \mathrm d u$ and for $e^{-b^2}$, evaluated in rational arithmetic, give $0.6744895\lt b_\ast \lt 0.674490$ and then $0.735045\lt a_\ast ^2\lt 0.7350465$. The enclosure of $\kappa_\ast$ follows, since $\kappa_\ast$ is an increasing function of $a_\ast ^2$. A second program confirms these inequalities by quadrature; see Section 14.

For (i), every sequence of values of $t$ has a subsequence on which either $d/t^2\to0$ or $d\ge ct^2$ for some $c\gt 0$. In the first case $\rho(f_b)\to\infty$ by (ii). In the second case we use (iv).

### A.3. Low dimensions

We prove (ii). For $t\ge2$ the events that $U_1,\dots,U_t$ span a red clique and that they span a blue clique are disjoint. Hence $P(f_b)+P(1-f_b)\le1$ and $\rho(f_b)\le2^{M-1}$. It remains to prove

$$
P(f_b)+P(1-f_b)\enspace \ge\enspace e^{-o(t^2)}\qquad\text{uniformly in }b . \tag{A.1}
$$

If $b\lt 0$, if $b\ge\sqrt d$ or if $d=1$, then all pairs have the same colour almost surely and the left side is $1$. So let $d\ge2$ and $0\le b\lt \sqrt d$. It suffices to prove (A.1) on a subsequence of any given sequence. We may therefore assume that $d=o(t)$, or that $d\ge c_0t$ for a constant $c_0\gt 0$ and $d=o(t^2)$. We call a pair a tail pair if $\sqrt d\thinspace \lvert \langle U_i,U_j\rangle\rvert\gt b$.

*Proof of (A.1) for $d=o(t)$.* Let $q$ be the probability that a given pair is a tail pair. If $q\le t^{-2}$, then by the union bound all pairs lie in the band with probability at least $1-M/t^2\gt \frac12$.

Let $q\gt t^{-2}$ and let $r\in(0,\pi/2]$ be the angle with $\cos r=b/\sqrt d$. Let $\sigma(\varphi)=K\int_0^\varphi\sin^{d-2}u\thinspace \mathrm d u$ be the normalized measure of a cap of angular radius $\varphi$. Then $q=2\sigma(r)$. We substitute $u=w/2$ and use $\sin(w/2)\ge\frac12\sin w$ for $0\le w\le\pi/2$. This gives

$$
\sigma(r/2)=\frac K2\int_0^r\sin^{d-2}(w/2)\thinspace \mathrm d w\enspace \ge\enspace 2^{-(d-1)}\sigma(r)=2^{-d}q .
$$

Fix a cap of angular radius $r/2$. All $t$ points lie in it with probability at least

$$
(2^{-d}q)^t\enspace \ge\enspace \exp(-td\log2-2t\log t)=e^{-o(t^2)} .
$$

Any two points of the cap are at angle at most $r$, so their scaled inner product is at least $b$. Equality has probability zero. Hence all pairs are tail pairs almost surely on this event. ∎

*Proof of (A.1) for $c_0t\le d=o(t^2)$.* Put

$$
L=\min\bigl\lbrace (t/\sqrt d)^{1/2},\thinspace d^{1/4}\bigr\rbrace .
$$

Then $L\to\infty$. Also $L\sqrt d\le t(\sqrt d/t)^{1/2}=o(t)$ and $L/\sqrt d\le d^{-1/4}\to0$.

*Small inner products.* Let $D\in\lbrace d-1,d\rbrace$ and let $W_1,\dots,W_t$ be independent uniform points of $S^{D-1}$. We claim that

$$
{\mathbb P}\bigl(\lvert \langle W_i,W_j\rangle\rvert\le L/\sqrt d\enspace \text{ for all }i\lt j\bigr)\enspace \ge\enspace e^{-o(t^2)} . \tag{A.2}
$$

Write the next point as $W=G/\lVert G\rVert$ with a standard Gaussian vector $G$ in ${\mathbb R}^D$. The projections of $G$ on the earlier points are centred jointly Gaussian variables with variance one. By the inequality of Šidák [22] for centred Gaussian vectors and symmetric intervals, all of them have absolute value at most $L/3$ with probability at least

$$
{\mathbb P}(\lvert Z\rvert\le L/3)^t=e^{-o(t)} .
$$

The covariance matrix may be singular. This case follows by adding a small independent noise and passing to the limit, because the boundaries of the intervals are null sets. By Chernoff's bound ${\mathbb P}(\lVert G\rVert\lt \sqrt d/3)\le e^{-0.6D}$ for $D\ge8$, because then $d/(9D)\le\frac18$ and $\frac12(\frac18-1+\log8)\gt 0.6$. Since $D\ge c_0t-1$, this is exponentially small in $t$. So with probability at least $e^{-o(t)}$, uniformly in the earlier points, all projections of $G$ are at most $L/3$ in absolute value and $\lVert G\rVert\ge\sqrt d/3$. On this event $\lvert \langle W,W_i\rangle\rvert\le L/\sqrt d$ for all earlier $i$. Multiplying over the $t$ steps proves (A.2).

*The case $b\ge L$.* We apply (A.2) with $D=d$. On this event all pairs lie in the band.

*The case $b\lt L$.* Put $s^2=3L/\sqrt d$. Then $s\to0$, and we take $t$ so large that $4s^2\le\frac12$ and $d\ge3$. The first coordinate $x$ of a uniform point of $S^{d-1}$ has density $K_d(1-x^2)^{(d-3)/2}$ on $[-1,1]$. Here $K_3=\frac12$, $K_4=\frac2\pi$ and $K_{d+2}/K_d=d/(d-1)\gt 1$, so $K_d\ge\frac12$. Since $1-y\ge e^{-2y}$ for $0\le y\le\frac12$,

$$
{\mathbb P}(s\le x\le2s)\enspace \ge\enspace \frac s2(1-4s^2)^{(d-3)/2}\enspace \ge\enspace \frac s2e^{-4s^2d}=\frac s2e^{-12L\sqrt d}.
$$

Hence all $t$ first coordinates lie in $[s,2s]$ with probability at least $\exp\bigl(-O(t(L\sqrt d+\log d))\bigr)=e^{-o(t^2)}$. Write $U_i=(x_i,\sqrt{1-x_i^2}\thinspace W_i)$. The $W_i$ are independent uniform points of $S^{d-2}$ and are independent of the $x_i$. So we may also require the event in (A.2) with $D=d-1$, and the probability of both events is still at least $e^{-o(t^2)}$. On both events

$$
\langle U_i,U_j\rangle\enspace \ge\enspace s^2-\frac L{\sqrt d}=\frac{2L}{\sqrt d},
$$

so the scaled inner product is at least $2L\gt b$, and all pairs are tail pairs. ∎

All estimates are uniform in $b$. This proves (A.1) and part (ii).

### A.4. The high-dimensional estimate and the proof of (iv)

From now on $d\ge ct^2$ with a fixed $c\gt 0$, and $t$ is so large that $d\ge t+1$. Let $f$ be even and measurable with $0\le f\le1$, and let $p={\mathbb E} f(Z)\gt 0$. Let $v$ and $m$ be the second and fourth moments of the probability law with density $f/p$ relative to the standard normal law, and put

$$
a=v-1,\qquad k=m-v^2 .
$$

**Proposition A.2.** Let $c_1\gt 0$. Uniformly over $d\ge ct^2$ and over even measurable $f\colon{\mathbb R}\to[0,1]$ with $p\ge c_1$,

$$
\begin{split} \log\bigl(2^MP(f)\bigr)\enspace \ge\enspace {}&M\log(2p) +\frac{t(t-1)}d\Bigl[\frac{3a}4-\frac{m-3}8+\frac{(t-2)a^3}{12}\Bigr]\\ &+\frac{t^4}{d^2}\thinspace a^4\Bigl[\frac{k-1}{16}+\frac{a^2}{24}\Bigr]+o(1). \end{split} \tag{A.3}
$$

The $o(1)$ term depends only on $c$ and $c_1$.

We first deduce (iv). Put $\theta=t^2/d\le1/c$.

*Proof of Theorem A.1(iv) from Proposition A.2.* If $\rho(f)\to\infty$ along a subsequence, then nothing has to be proved there. So we consider a subsequence on which $\rho(f)$ is bounded. The $O$ and $o$ terms below depend only on $c$ and on this bound. Put $X=2^MP(f)$ and $X'=2^MP(1-f)$. Then $\rho(f)=(X+X')/2$ with $X,X'\ge0$, so

$$
\log X\le\log(2\rho(f))=O(1),\qquad \log X'\le O(1). \tag{A.4}
$$

One of the two colours has density at least $\frac12$. By symmetry let it be $f$. In (A.3) all terms after the first are $O(t)$, so $M\log(2p)\le O(t)$ and $p=\frac12+O(1/t)$. Hence (A.3) applies to both colours, with $c_1=\frac14$ for large $t$. Let $a',m',k'$ belong to $1-f$. Because ${\mathbb E}(Z^2-1)=0$ and ${\mathbb E}(Z^4-3)=0$,

$$
a'=-\frac{p}{1-p}\thinspace a,\qquad m'-3=-\frac p{1-p}\thinspace (m-3).
$$

Put $s=t(p-\frac12)=O(1)$. Then $p/(1-p)=1+4s/t+O(t^{-2})$ and

$$
M\log(2p)=ts-s-s^2+o(1),\qquad M\log(2(1-p))=-ts+s-s^2+o(1).
$$

The terms of order $t$ in (A.3) for the two colours are therefore

$$
\log X\ge t\Bigl(s+\frac{\theta a^3}{12}\Bigr)+O(1),\qquad \log X'\ge-t\Bigl(s+\frac{\theta a^3}{12}\Bigr)+O(1).
$$

By (A.4) both right sides are bounded above. Hence

$$
s=-\frac{\theta a^3}{12}+O(1/t). \tag{A.5}
$$

By the inequality of the arithmetic and geometric means, $\log\rho(f)\ge\frac12(\log X+\log X')$. We average (A.3) over the two colours. The first terms give $-s^2+o(1)$. In the second terms the contributions of $a+a'$ and of $(m-3)+(m'-3)$ are $O(1/t)$, and

$$
a^3+a'^3=-\frac{12s}t\thinspace a^3+O(t^{-2}),
$$

so these terms give $-\frac12\theta sa^3+o(1)$. For the third terms, $v'=1+a'=1-a+O(1/t)$ and $m+m'=6+O(1/t)$, so

$$
\frac{k+k'}2=\frac{6-(1+a)^2-(1-a)^2}2+O(1/t)=2-a^2+O(1/t),
$$

and these terms give $\theta^2a^4\bigl[\frac{1-a^2}{16}+\frac{a^2}{24}\bigr]+o(1)=\theta^2a^4\bigl[\frac1{16}-\frac{a^2}{48}\bigr]+o(1)$. With (A.5) we obtain

$$
\log\rho(f)\enspace \ge\enspace \theta^2\Bigl[\frac{a^4}{16}+a^6\Bigl(-\frac1{144}+\frac1{24}-\frac1{48}\Bigr)\Bigr]+o(1) =\theta^2a^4\Bigl(\frac1{16}+\frac{a^2}{72}\Bigr)+o(1).
$$

The right side is at least $o(1)$. This proves (iv). ∎

The rest of the appendix proves Proposition A.2.

### A.5. The Gram integral

Write $\varepsilon=d^{-1/2}$, so that $\varepsilon\le c^{-1/2}/t$. Let $A$ be the symmetric $t\times t$ matrix with zero diagonal and entries $x_{ij}=\sqrt d\thinspace \langle U_i,U_j\rangle$. We write $x_e$ for the entry at the edge $e=\lbrace i,j\rbrace$, and we write $S\gt 0$ if the symmetric matrix $S$ is positive definite.

**Lemma A.3.** For $d\ge t+1$ and every measurable $f\colon{\mathbb R}\to[0,1]$,

$$
P(f)=e^{C}\thinspace {\mathbb E}\Bigl[{\mathbf 1}_{\lbrace I+\varepsilon A\gt 0\rbrace }\thinspace e^{F(A)}\prod_ef(x_e)\Bigr],\qquad F=\frac{d-t-1}2\log\det(I+\varepsilon A)+\frac14\mathop{\mathrm{tr}}\nolimits A^2,
$$

where on the right the $x_e$ are independent standard normal variables and

$$
C=\sum_{j=1}^{t-1}\Bigl[\log\Gamma\Bigl(\frac d2\Bigr)-\log\Gamma\Bigl(\frac{d-j}2\Bigr)-\frac j2\log\frac d2\Bigr] =-\frac{t(t-1)(2t+5)}{24d}-\frac{t^4}{48d^2}+o(1).
$$

*Proof.* Let $B_j$ be the Gram matrix of $U_1,\dots,U_j$, which is almost surely positive definite. Given these points, the orthogonal projection of $U_{j+1}$ to their span has density

$$
\frac{\Gamma(d/2)}{\pi^{j/2}\thinspace \Gamma((d-j)/2)}\thinspace (1-\lVert y\rVert^2)^{(d-j-2)/2}
$$

on the unit ball of ${\mathbb R}^j$, by integration in polar coordinates. Let $z$ be the vector of the inner products of $U_{j+1}$ with $U_1,\dots,U_j$. The change of variables from $y$ to $z$ contributes the factor $(\det B_j)^{-1/2}$, and $1-\lVert y\rVert^2=1-z^{\mathsf T}B_j^{-1}z=\det B_{j+1}/\det B_j$ by the Schur complement. We multiply the conditional densities for $j=1,\dots,t-1$. The exponents of $\det B_j$ for $j\lt t$ cancel, and the density of the off-diagonal entries of $B_t$ is

$$
\prod_{j=1}^{t-1}\frac{\Gamma(d/2)}{\pi^{j/2}\thinspace \Gamma((d-j)/2)}\enspace (\det B_t)^{(d-t-1)/2}
$$

on the set where $B_t$ is positive definite. Now we scale by $\sqrt d$ and divide by the density of $M=\sum_{j\lt t}j$ independent standard normal variables. Since $\sum_ex_e^2=\frac12\mathop{\mathrm{tr}}\nolimits A^2$, this gives the first formula with the stated sum $C$. By Stirling's formula the $j$-th summand of $C$ is

$$
-\frac1d\Bigl(\frac{j^2}4+\frac j2\Bigr)-\frac{j^3}{12d^2}+O\Bigl(\frac{(j+1)^2}{d^2}+\frac{(j+1)^4}{d^3}\Bigr),
$$

and summation over $j$ gives the second formula with an error $O(1/t)$. ∎

Put $\ell=\log t$. We restrict the integral to $\lvert x_e\rvert\le\ell$ for all $e$. Let $\mu$ be the probability law on $[-\ell,\ell]$ whose density relative to the standard normal law is proportional to $f$, and let $p,v,m,k$ from now on belong to this truncated law. By the Gaussian tail bound they change by less than every fixed power of $1/t$, so it suffices to prove (A.3) for the new values. All moments of $\mu$ of a fixed order are bounded in terms of $c_1$, and all odd moments vanish since $f$ is even. Let ${\mathbb P}_0$ be the law under which the $x_e$ are independent with law $\mu$, and let ${\mathbb E}_0$ be its expectation. Then

$$
P(f)\enspace \ge\enspace p^M\thinspace e^{C}\thinspace {\mathbb E}_0\bigl[{\mathbf 1}_{\lbrace I+\varepsilon A\gt 0\rbrace }e^{F}\bigr]. \tag{A.6}
$$

We write $O_\ast (t^\beta)$ for a quantity that is at most $K(\log t)^{K}t^\beta$ with a constant $K$ that depends only on $c$ and $c_1$ and may differ at each occurrence. Put

$$
T=\tfrac16\mathop{\mathrm{tr}}\nolimits A^3=\sum_{i\lt j\lt l}x_{ij}x_{jl}x_{il}.
$$

Suppose that $\lVert A\rVert=O_\ast (\sqrt t)$ in the operator norm. Then $\lVert \varepsilon A\rVert=O_\ast (t^{-1/2})$, and the Taylor expansion of the logarithm gives

$$
F=\varepsilon T+\varepsilon^2F_2+\varepsilon^3F_3+\varepsilon^4F_4+o(1) \tag{A.7}
$$

with

$$
F_2=\frac{t+1}4\mathop{\mathrm{tr}}\nolimits A^2-\frac18\mathop{\mathrm{tr}}\nolimits A^4,\quad F_3=-(t+1)T+\frac1{10}\mathop{\mathrm{tr}}\nolimits A^5,\quad F_4=\frac{t+1}8\mathop{\mathrm{tr}}\nolimits A^4-\frac1{12}\mathop{\mathrm{tr}}\nolimits A^6 .
$$

Here we used $\lvert \mathop{\mathrm{tr}}\nolimits A^r\rvert\le t\lVert A\rVert^r$, which bounds the omitted terms by $O_\ast (t^{-1/2})$.

### A.6. Sums over walks with order restrictions

We often have to bound sums over walks whose labels satisfy inequalities, for example $r\lt i\lt j$. The following lemma shows that such restrictions cost only logarithmic factors.

**Lemma A.4.** Let $A_1,\dots,A_r$ be $t\times t$ matrices with $r$ bounded, and let $\chi(i_0,\dots,i_r)$ be a function that depends only on the relative order, with ties, of the labels $i_0,\dots,i_r$ and of a bounded number of fixed labels. Then the matrix $N$ with entries

$$
N(i_0,i_r)=\sum_{i_1,\dots,i_{r-1}}\chi(i_0,\dots,i_r)\prod_{l=1}^rA_l(i_{l-1},i_l)
$$

is a linear combination of products $D_0A_1D_1A_2\cdots A_rD_r$ with diagonal matrices $D_l$ of norm at most one, and the sum of the absolute values of the coefficients is $O((\log t)^{K})$ with $K$ depending only on $r$, the number of fixed labels and the bound for $\chi$. In particular $\lVert N\rVert=O_\ast (1)\prod_l\lVert A_l\rVert$.

*Proof.* The function $\chi$ is a polynomial in the indicators of $i\lt j$ and $i=j$ for pairs of labels. A comparison with a fixed label is a diagonal matrix with entries $0$ and $1$. The indicator of $i\lt j$ is a function of $i-j$ modulo $2t+1$. Its Fourier coefficients on the cyclic group of order $2t+1$ have absolute sum $O(\log t)$, since the sum of a geometric progression over an interval is $O(1/\lvert \alpha\rvert)$ at the frequency $\alpha$ modulo $1$. For the indicator of $i=j$ the absolute sum is $1$. Each term of the Fourier expansion is a product of a function of $i$ and a function of $j$, both of absolute value one. Such factors are diagonal unitary matrices inserted into the product. ∎

We use the lemma in the following ways. A closed walk sum of length $r$ in a matrix $A$, with order restrictions, is at most $O_\ast (t\lVert A\rVert^r)$. An open walk sum of length $r$ with free end labels is a matrix of norm $O_\ast (\lVert A\rVert^r)$. A closed walk sum with a fixed starting label is a diagonal entry of such a matrix and is $O_\ast (\lVert A\rVert^r)$. Conditions that labels are distinct are allowed. A power of an entry is written as a repeated step along the same edge. The order of two edges in a list is a function of the relative order of their labels. A label that occurs in the order restrictions but in no matrix factor costs a factor of at most $t$. If a sum splits into two closed walks, the expansion separates the two traces.

### A.7. A sequential change of law

We list the edges $\lbrace i,j\rbrace$, $i\lt j$, in the order of increasing $j$, and for equal $j$ in the order of increasing $i$. The edges with larger label $j$ form column $j$. For a polynomial $H$ in the $x_e$ let $\Delta_eH$ be the conditional expectation of $H$ given the edges up to and including $e$, minus the conditional expectation given the edges before $e$. Both are taken under ${\mathbb P}_0$. Then $\sum_e\Delta_eH=H-{\mathbb E}_0H$.

A triangle contributes to $\Delta_eT$ only if $e$ is its last edge. Hence for $e=\lbrace i,j\rbrace$, $i\lt j$,

$$
\Delta_eT=x_eh_e,\qquad h_{ij}=\sum_{r\lt i}x_{ri}x_{rj}.
$$

Put

$$
V=\frac v2\sum_eh_e^2,\qquad B=F_2+V .
$$

By counting closed walks of length four we have

$$
F_2=\frac{t+1}2\sum_ex_e^2-\frac14\sum_ex_e^4-\frac12\sum_{\lbrace e,e'\rbrace \text{ adjacent}}x_e^2x_{e'}^2-\sum_{\text{4-cycles}}x_{e_1}x_{e_2}x_{e_3}x_{e_4}. \tag{A.8}
$$

The polynomial $V$ consists of four-cycles $r,i,s,j$ with $r,s\lt i\lt j$, and of products $x_{ri}^2x_{rj}^2$ with $r\lt i\lt j$. Therefore

$$
\Delta_eB=x_eg_e+b_e(x_e^2-v)+c_e(x_e^4-m),
$$

where the coefficients depend only on the earlier edges and have the following form. The number $c_e$ is $-\frac14$. The number $b_e$ is a sum of a constant of size $O(t)$ and of a weighted sum of $x_{e'}^2$ over earlier edges $e'$ adjacent to $e$. The number $g_e$ is a weighted sum over paths of length three that join the ends of $e$ and use only earlier edges. All weights are bounded and depend only on the relative order of the labels. The constant part of $b_e$ is a combination of $t+1$ and of numbers of third labels in given positions relative to $i$ and $j$. It comes from squares of later edges, which are replaced by $v$.

A two-edge path or a three-edge path that joins the ends of $\lbrace i,j\rbrace$, $i\lt j$, and uses only earlier edges contains exactly one edge of column $j$, namely $\lbrace b,j\rbrace$ with $b\lt i$, and its other edges lie in earlier columns. So for fixed earlier columns $h_{ij}$ and $g_{ij}$ are linear functions of the entries $x_{bj}$ with $b\lt i$.

We define a law $Q$ on the same truncated space. Given the edges before $e$, the entry $x_e$ has under $Q$ the density

$$
\exp\bigl(\varepsilon x_eh_e+\varepsilon^2\Delta_eB-\kappa_e\bigr)
$$

relative to $\mu$, where $\kappa_e$ is the logarithm of the normalizing factor and depends only on the earlier edges. All exponents are bounded by fixed powers of $\ell$, since $\lvert h_e\rvert\le t\ell^2$ and $\Delta_eB=O_\ast (t^2)$ always. Hence $Q$ is well defined, and $\kappa_e=O_\ast (1)$ always.

We say that an event is *negligible* if its probability is smaller than every fixed power of $1/t$, uniformly in $d$ and $f$.

**Lemma A.5.** Let $Y$ be the matrix $A$ under the law $Q$. Outside a negligible event,

$$
\lVert Y\rVert=O_\ast (\sqrt t),\qquad \max_e\lvert h_e\rvert=O_\ast (\sqrt t),\qquad \max_e\lvert g_e\rvert=O_\ast (t). \tag{A.9}
$$

Moreover $Y$ can be coupled with a matrix $X$ of law ${\mathbb P}_0$ such that ${\mathbb E}\lVert Y-X\rVert_F=O_\ast (t^{3/4})$, where $\lVert \cdot\rVert_F$ is the Frobenius norm, and (A.9) also holds for $X$ outside a negligible event.

*Proof.* Let $K$ be a large constant. We follow the entries in the given order up to the first violation of one of the following conditions. When column $j$ starts, the principal submatrix $Y^{(j-1)}$ on the labels below $j$ satisfies $\lVert Y^{(j-1)}\rVert\le\sqrt t\thinspace \ell^3$. Inside a column, $\lvert h_e\rvert\le\sqrt t\thinspace \ell^K$ and $\lvert g_e\rvert\le t\thinspace \ell^K$. We stop only the estimates and never the sampling.

*Inside a column.* Fix the columns before $j$ and suppose that the norm condition holds. Let $y=(Y_{ij})_{i\lt j}$ be the new column, and let $H_j,G_j$ be the matrices with $h_{ij}=(H_jy)_i$ and $g_{ij}=(G_jy)_i$. They are determined by the earlier columns and are strictly lower triangular. By Lemma A.4, for walks of length one and two,

$$
\lVert H_j\rVert=O_\ast (\sqrt t),\qquad\lVert G_j\rVert=O_\ast (t), \tag{A.10}
$$

and the powers of the logarithm in these bounds do not depend on $K$. We choose $K$ larger than these powers by at least ten. Put $\Lambda_j=\varepsilon H_j+\varepsilon^2G_j$. Then $\lVert \Lambda_j\rVert=O_\ast (t^{-1/2})$.

Let $\xi_e=Y_e-{\mathbb E}_Q[Y_e\mid\text{earlier edges}]$. These are martingale differences with $\lvert \xi_e\rvert\le2\ell$. Before the first violation the part of the exponent that is odd in $x_e$ is $x_e(\varepsilon h_e+\varepsilon^2g_e)=O_\ast (t^{-1/2})$, and the even part is $O_\ast (t^{-1})$. Since $\mu$ is symmetric, a Taylor expansion of the density gives

$$
{\mathbb E}_Q[Y_{ij}\mid\text{earlier edges}]=v(\Lambda_jy)_i+O_\ast (t^{-3/2}).
$$

Hence on every initial segment of the column before a violation

$$
y=(I-v\Lambda_j)^{-1}(\xi+\eta),\qquad\lVert \eta\rVert_\infty=O_\ast (t^{-3/2}), \tag{A.11}
$$

where $\xi$ is the vector of the $\xi_{ij}$ and all matrices are restricted to the segment. This is possible because $\Lambda_j$ is strictly lower triangular. For large $t$ the inverse has norm at most $2$. By (A.10) each row of $H_j(I-v\Lambda_j)^{-1}$ has Euclidean norm $O_\ast (\sqrt t)$, each row of $G_j(I-v\Lambda_j)^{-1}$ has Euclidean norm $O_\ast (t)$, and the $i$-th row involves only entries $\xi_{bj}$ with $b\lt i$. These rows are known before the column starts. By the inequality of Azuma and Hoeffding, a row with Euclidean norm $w$ applied to $\xi$ is at most $w\ell^3$ in absolute value outside an event of probability $2e^{-\ell^4/8}$. The contribution of $\eta$ is $O_\ast (t^{-1/2})$ to $h$ and $O_\ast (1)$ to $g$. The powers of the logarithm in these two bounds may depend on $K$, but both bounds are smaller than the permitted sizes $\sqrt t\thinspace \ell^K$ and $t\thinspace \ell^K$ by a power of $t$. By the choice of $K$ no violation inside the column occurs, outside a negligible event. There are fewer than $t^2$ entries, so the union of these events is negligible.

*Completed columns.* Let $\Xi$ be the symmetric matrix with entries $\xi_e$ and zero diagonal. For a unit vector $u$ we have $u^{\mathsf T}\Xi u=\sum_{i\lt j}2u_iu_j\xi_{ij}$ and $\sum_{i\lt j}(2u_iu_j)^2\le2$. We apply the inequality of Azuma and Hoeffding for each $u$ in a $\frac14$-net of the unit sphere with at most $9^t$ points. This gives $\lVert \Xi\rVert=O(\sqrt t\thinspace \ell)$ outside an event of probability $e^{-t}$. The same bound holds for all principal submatrices. Next let $E$ be the symmetric matrix whose columns above the diagonal are $\Psi_j\xi$ with $\Psi_j=(I-v\Lambda_j)^{-1}-I$, where $\Psi_j$ is replaced by zero if the norm condition fails at the start of column $j$. Then $\lVert \Psi_j\rVert=O_\ast (t^{-1/2})$ always, and $\Psi_j$ is known before column $j$ starts. The coefficients of the $\xi_e$ in $u^{\mathsf T}Eu$ have square sum at most $\sum_j4u_j^2\lVert \Psi_j\rVert^2=O_\ast (t^{-1})$. The same net argument gives $\lVert E\rVert=O_\ast (1)$ outside a negligible event, also for all principal submatrices. Finally, the terms $(I-v\Lambda_j)^{-1}\eta$ have total Frobenius norm $O_\ast (t^{-1/2})$. By (A.11) a principal submatrix of $Y$ whose columns contain no violation has norm $O(\sqrt t\thinspace \ell)+O_\ast (1)\lt \sqrt t\thinspace \ell^3$ for large $t$. So the norm condition is not violated for the first time at the next column either, outside a negligible event. This proves (A.9) for $Y$. The same argument with zero exponents proves it for a matrix with law ${\mathbb P}_0$.

*Coupling.* We construct $Y$ and $X$ edge by edge. Given both histories we couple the conditional law of $Y_e$ with a new variable $X_e$ of law $\mu$ so that $Y_e=X_e$ with the largest possible probability. The entries of $X$ are then independent with law $\mu$. As long as no violation has occurred, the logarithm of the density is $O_\ast (t^{-1/2})$, so $Y_e\ne X_e$ with conditional probability $O_\ast (t^{-1/2})$. Since the entries are at most $\ell$ in absolute value,

$$
{\mathbb E}\lVert Y-X\rVert_F^2\le2M\cdot4\ell^2\cdot O_\ast (t^{-1/2})+o(1)=O_\ast (t^{3/2}).
$$

The last claim follows by the Cauchy–Schwarz inequality. ∎

Let $\mathcal G$ be the event (A.9), with suitable fixed constants in $O_\ast$. All polynomials that occur below are bounded by fixed powers of $t$ on the whole truncated space. So negligible events change their expectations by $o(1)$, and we discard such events without further mention.

### A.8. The lower estimate

Let ${\mathbb E}_e$ denote the expectation over $x_e$ with law $\mu$ when the earlier edges are fixed. We expand $\kappa_e$ in cumulants of $\varepsilon x_eh_e+\varepsilon^2\Delta_eB$. By symmetry of $\mu$,

$$
\kappa_e=\varepsilon^2\frac v2h_e^2+\varepsilon^3v\thinspace h_eg_e+\varepsilon^4J_e+O_\ast (t^{-5/2})\quad\text{on }\mathcal G,
$$

$$
J_e=\tfrac12{\mathbb E}_e\bigl[(\Delta_eB)^2\bigr]+\tfrac12h_e^2\thinspace {\mathbb E}_e\bigl[x_e^2\thinspace \Delta_eB\bigr]+\tfrac1{24}(m-3v^2)h_e^4 .
$$

The error term is correct because on $\mathcal G$ the two parts $\varepsilon x_eh_e$ and $\varepsilon^2\Delta_eB$ of the exponent are $O_\ast (t^{-1/2})$ and $O_\ast (t^{-1})$. The sum of the errors over all edges is $o(1)$. Since

$$
\log\frac{\mathrm dQ}{\mathrm d{\mathbb P}_0}=\varepsilon T+\varepsilon^2(B-{\mathbb E}_0B)-\sum_e\kappa_e,
$$

the expansion (A.7) and $B=F_2+V$ give, on $\mathcal G$,

$$
F-\log\frac{\mathrm dQ}{\mathrm d{\mathbb P}_0}=\varepsilon^2{\mathbb E}_0B+\varepsilon^3D_3+\varepsilon^4D_4+o(1), \tag{A.12}
$$

$$
D_3=F_3+v\sum_eh_eg_e,\qquad D_4=F_4+\sum_eJ_e .
$$

For large $t$ we have $I+\varepsilon A\gt 0$ on $\mathcal G$. We restrict the integral to $\mathcal G$, change the law, and apply Jensen's inequality to the conditional law $Q(\thinspace \cdot\mid\mathcal G)$. This gives

$$
\log{\mathbb E}_0\bigl[{\mathbf 1}_{\lbrace I+\varepsilon A\gt 0\rbrace }e^F\bigr]\enspace \ge\enspace \log Q(\mathcal G)+{\mathbb E}_Q\Bigl[F-\log\frac{\mathrm dQ}{\mathrm d{\mathbb P}_0}\Bigm|\mathcal G\Bigr].
$$

Here $\log Q(\mathcal G)=o(1)$. By (A.12) and since the polynomials are polynomially bounded,

$$
\log{\mathbb E}_0\bigl[{\mathbf 1}_{\lbrace I+\varepsilon A\gt 0\rbrace }e^F\bigr]\enspace \ge\enspace \varepsilon^2{\mathbb E}_0B+\varepsilon^3{\mathbb E}_QD_3+\varepsilon^4{\mathbb E}_QD_4+o(1). \tag{A.13}
$$

We do not claim that the Taylor expansion is valid on the whole domain where $I+\varepsilon A\gt 0$.

**Lemma A.6.** We have

$$
{\mathbb E}_QD_4={\mathbb E}_0D_4+o(t^4),\qquad {\mathbb E}_QD_3=\varepsilon\thinspace {\mathbb E}_0[D_3T]+o(t^3).
$$

*Proof.* *A general bound.* Let $S(A)$ be a closed walk sum of bounded length $r\ge2$ with order restrictions. We replace $Y$ by $X$ in one factor at a time. By Lemma A.4 and the Cauchy–Schwarz inequality each replacement changes the sum by at most $O_\ast (1)\lVert Y-X\rVert_F$ times the Frobenius norm of a product of $r-1$ factors with norm $O_\ast (\sqrt t)$. This Frobenius norm is at most $\sqrt t$ times the operator norm. Hence, on the event that $\mathcal G$ holds for both matrices,

$$
\lvert S(Y)-S(X)\rvert=O_\ast (t^{r/2})\lVert Y-X\rVert_F,\qquad\text{and so}\qquad {\mathbb E}_QS-{\mathbb E}_0S=O_\ast (t^{r/2+3/4}). \tag{A.14}
$$

*The polynomial $D_4$.* The two terms of $F_4$ are $t+1$ times a sum of length four, and a sum of length six. By (A.14) their expectations change by $O_\ast (t^{15/4})$. In $\sum_eJ_e$ all terms that contain $c_e$ are $O_\ast (t^3)$ in total on $\mathcal G$, because $c_e$ is bounded, $b_e=O_\ast (t)$ and $h_e^2=O_\ast (t)$. Since odd moments vanish, the remaining terms are fixed multiples of

$$
\sum_eg_e^2,\qquad\sum_eb_e^2,\qquad\sum_eh_e^2b_e,\qquad\sum_eh_e^4 .
$$

Two paths of length three with the same ends form a closed walk of length six, so $\sum g_e^2$ changes by $O_\ast (t^{15/4})$. In $\sum b_e^2$ there are four kinds of terms. Two squares that share a label form a closed walk of length four, with at most one additional free label. Two disjoint squares give a product of two closed walk sums of length two, possibly with order restrictions that link them. After the Fourier expansion we change one of the two traces at a time. The other one is $O_\ast (t^2)$, and the change is $O_\ast (t^{7/4})$. A square times the constant part of $b_e$ is a closed walk of length two with at most two additional factors $t$. The product of two constants does not change. All these changes are $O_\ast (t^{15/4})$. In $\sum h_e^2b_e$ the factor $h_e^2$ gives a closed walk of length four. The factor $b_e$ adds either a step to a neighbour and back at one end of $e$, which gives length six, or a factor $t$. The change is again $O_\ast (t^{15/4})$. For the last sum, on $\mathcal G$ the matrix $(h_e)$ has Frobenius norm $O_\ast (t^{3/2})$ and entries $O_\ast (\sqrt t)$, so the matrix of the numbers $\lvert h_e\rvert^3$ has Frobenius norm $O_\ast (t^{5/2})$. As $(h_e)$ is a walk sum of length two, its expected change in the Frobenius norm is $O_\ast (\sqrt t)\cdot O_\ast (t^{3/4})=O_\ast (t^{5/4})$. We factor the difference of the fourth powers and use the Cauchy–Schwarz inequality. The change is $O_\ast (t^{15/4})$. This proves the first claim.

*The shape of $\Delta_eD_3$.* The polynomial $D_3$ has only monomials of odd degree, so ${\mathbb E}_0D_3=0$. A closed walk of length five without loops traverses a five-cycle, or a triangle and one further step back and forth along an edge that meets the triangle or belongs to it. The union of a path of length two and a path of length three with the same ends is of the same kind. Hence the monomials of $D_3$ are five-cycles, triangles times the square of an edge with exactly one end in the triangle, triangles with one edge cubed, and, from $-(t+1)T$, triangles multiplied by $t+1$. A later edge contributes to a conditional expectation under ${\mathbb P}_0$ only through an even power. We conclude that

$$
\Delta_eD_3=x_eL_e+(x_e^2-v)N_e+x_e^3S_e,
$$

where the coefficients depend on the earlier edges only. The number $L_e$ is a sum over walks of length four between the ends of $e$, where labels may be repeated, plus a sum over paths of length two with a factor $O(t)$. This factor is $t+1$ or a number of labels in a given position. The number $N_e$ is a sum over triangles that contain a given end of $e$, and $S_e$ is a sum over paths of length two. All sums have only order restrictions. By Lemma A.4, on $\mathcal G$,

$$
\lVert L\rVert_F=O_\ast (t^{5/2}),\qquad\max_e\lvert N_e\rvert=O_\ast (t^{3/2}),\qquad\max_e\lvert S_e\rvert=O_\ast (t). \tag{A.15}
$$

*The expectation of $D_3$.* Before the first violation, a Taylor expansion of the density shows that the conditional expectations under $Q$ of $x_e$, $x_e^2-v$ and $x_e^3$ are

$$
\varepsilon vh_e+O_\ast (t^{-1}),\qquad O_\ast (t^{-1}),\qquad O_\ast (t^{-1/2}).
$$

We take the expectation of $D_3=\sum_e\Delta_eD_3$ under $Q$, condition on the earlier edges in each term, and then use (A.15) for the sampled matrix. By the Cauchy–Schwarz inequality $\sum_e\lvert L_e\rvert\le t\lVert L\rVert_F$. Each of the three error sums is therefore $O_\ast (t^{5/2})$, and

$$
{\mathbb E}_QD_3=\varepsilon v\thinspace {\mathbb E}_Q\sum_eL_eh_e+O_\ast (t^{5/2}).
$$

The sum $\sum_eL_eh_e$ consists of closed walks of length six, and of closed walks of length four with a factor $O(t)$. By (A.14) its expectation changes by $O_\ast (t^{15/4})$ if $Q$ is replaced by ${\mathbb P}_0$. After multiplication by $\varepsilon$ this is $o(t^3)$. Finally, martingale differences for different edges are orthogonal under ${\mathbb P}_0$, so

$$
{\mathbb E}_0[D_3T]=\sum_e{\mathbb E}_0[\Delta_eD_3\thinspace \Delta_eT]=\sum_e{\mathbb E}_0\bigl[(vL_e+mS_e)h_e\bigr].
$$

The sum $\sum_eS_eh_e$ is a closed walk sum of length four and is $O_\ast (t^3)$ on $\mathcal G$. Multiplied by $\varepsilon$ it is $o(t^3)$. This proves the second claim. ∎

By (A.13) and Lemma A.6,

$$
\log{\mathbb E}_0\bigl[{\mathbf 1}_{\lbrace I+\varepsilon A\gt 0\rbrace }e^F\bigr]\enspace \ge\enspace \varepsilon^2\thinspace {\mathbb E}_0B+\varepsilon^4\bigl({\mathbb E}_0D_4+{\mathbb E}_0[D_3T]\bigr)+o(1). \tag{A.16}
$$

### A.9. The coefficients

Put

$$
\begin{aligned}A_2&={\mathbb E}_0F_2+\tfrac12{\mathbb E}_0T^2,\\ A_4&={\mathbb E}_0F_4+{\mathbb E}_0[TF_3]+\tfrac12\mathop{\mathrm{Var}}\nolimits _0(F_2)+\tfrac12\mathop{\mathrm{Cov}}\nolimits _0(T^2,F_2)+\tfrac1{24}\bigl({\mathbb E}_0T^4-3({\mathbb E}_0T^2)^2\bigr).\end{aligned}
$$

**Lemma A.7.** We have ${\mathbb E}_0B=A_2$ and ${\mathbb E}_0D_4+{\mathbb E}_0[D_3T]=A_4$.

*Proof.* By orthogonality ${\mathbb E}_0T^2=\sum_e{\mathbb E}_0(x_eh_e)^2=v\sum_e{\mathbb E}_0h_e^2=2{\mathbb E}_0V$. This is the first claim. For the second claim fix $t$ and the law $\mu$, and regard $\varepsilon$ as a free small parameter in the definition of $Q$. All entries are bounded. The function

$$
\Phi(\varepsilon)=\log{\mathbb E}_0\exp(\varepsilon T+\varepsilon^2F_2+\varepsilon^3F_3+\varepsilon^4F_4)
$$

is analytic near $0$. Since ${\mathbb E}_0T=0$, its coefficient at $\varepsilon^4$ is $A_4$ by the formula for cumulants. On the other hand, the cumulant expansion of $\kappa_e$ holds with an error $O(\varepsilon^5)$ for fixed $t$. The change of law therefore gives

$$
\Phi(\varepsilon)=\varepsilon^2{\mathbb E}_0B+\log{\mathbb E}_Q\exp\bigl(\varepsilon^3D_3+\varepsilon^4D_4+O(\varepsilon^5)\bigr)=\varepsilon^2{\mathbb E}_0B+\varepsilon^3{\mathbb E}_QD_3+\varepsilon^4{\mathbb E}_QD_4+O(\varepsilon^5).
$$

The density of $Q$ relative to ${\mathbb P}_0$ is $1+\varepsilon T+O(\varepsilon^2)$ and ${\mathbb E}_0D_3=0$, so ${\mathbb E}_QD_3=\varepsilon{\mathbb E}_0[D_3T]+O(\varepsilon^2)$. The coefficient of $\Phi$ at $\varepsilon^4$ is thus ${\mathbb E}_0D_4+{\mathbb E}_0[D_3T]$. This comparison only identifies the coefficients. The uniform estimate is (A.16). ∎

**Lemma A.8.** We have

$$
A_2=t(t-1)\Bigl[\frac{3v}4-\frac m8+(t-2)\Bigl(\frac v4-\frac{v^2}4+\frac{v^3}{12}\Bigr)\Bigr],
$$

$$
A_4=t^4\Bigl[\frac1{48}+a^4\Bigl(\frac{k-1}{16}+\frac{a^2}{24}\Bigr)\Bigr]+O(t^3),
$$

where the constant in $O(t^3)$ depends only on $c_1$.

*Proof.* We have ${\mathbb E}_0\mathop{\mathrm{tr}}\nolimits A^2=t(t-1)v$, ${\mathbb E}_0\mathop{\mathrm{tr}}\nolimits A^4=t(t-1)m+2t(t-1)(t-2)v^2$ and ${\mathbb E}_0T^2=\binom t3v^3$. This gives $A_2$.

For $A_4$ only monomials in which every edge has even total multiplicity contribute. Factors without a common edge are independent and cancel in the covariances and in the fourth cumulant. Every remaining configuration has at most four labels, if each factor $t+1$ is counted as one label. We check this for the five terms.

For $F_4$ it holds because a closed walk of length $2r$ that uses every edge an even number of times visits at most $r+1$ labels. In ${\mathbb E}_0[TF_3]$ the term with $(t+1)T$ has three labels and one factor $t+1$. In the other term the triangle and the closed walk of length five use at most four different edges. These form a connected graph that contains a triangle, so it has at most four vertices. In $\mathop{\mathrm{Var}}\nolimits _0(F_2)$ two factors $\mathop{\mathrm{tr}}\nolimits A^2$ with a common edge have two labels and two factors $t+1$, and $\mathop{\mathrm{tr}}\nolimits A^2$ and $\mathop{\mathrm{tr}}\nolimits A^4$ have at most three labels and one factor $t+1$. Two closed walks of length four with a common edge use at most four different edges. If they had five labels, these edges would form a tree and each would be used exactly twice in total. But a closed walk uses every edge of a tree an even number of times, so the common edge would be used at least four times. In $\mathop{\mathrm{Cov}}\nolimits _0(T^2,F_2)$ suppose first that the two triangles of $T^2$ are equal. Then $\mathop{\mathrm{tr}}\nolimits A^2$ adds one factor $t+1$ and no label, and a closed walk of length four that shares an edge with the triangle and uses every edge an even number of times adds at most one label. If the two triangles are different, they must have a common edge and the closed walk must be the four-cycle formed by their other edges, which gives four labels. The fourth cumulant is treated with the fifth row below.

So each of the five terms of $A_4$ is a polynomial in $t$ of degree at most four, with coefficients that are polynomials in the moments of $\mu$. It suffices to find the coefficients of $t^4$. They are as follows.

| term | coefficient of $t^4$ |
| --- | --- |
| ${\mathbb E}_0F_4$ | $\frac{v^2}4-\frac{5v^3}{12}$ |
| ${\mathbb E}_0[TF_3]$ | $-\frac{v^3}6+\frac{v^4}2$ |
| $\frac12\mathop{\mathrm{Var}}\nolimits _0(F_2)$ | $\frac k4\bigl(\frac12-v\bigr)^2+\frac{v^4}{16}$ |
| $\frac12\mathop{\mathrm{Cov}}\nolimits _0(T^2,F_2)$ | $\frac{kv^2}4\bigl(\frac12-v\bigr)-\frac{v^5}4$ |
| $\frac1{24}\bigl({\mathbb E}_0T^4-3({\mathbb E}_0T^2)^2\bigr)$ | $\frac{kv^4}{16}+\frac{v^6}{24}$ |

*First row.* The closed walks of length four and six that visit the largest number of labels run around a tree and use each edge twice. There are $2$ and $5$ shapes, so ${\mathbb E}_0\mathop{\mathrm{tr}}\nolimits A^4=2t^3v^2+O(t^2)$ and ${\mathbb E}_0\mathop{\mathrm{tr}}\nolimits A^6=5t^4v^3+O(t^3)$.

*Second row.* The first term is $-(t+1){\mathbb E}_0T^2$. For the second term a closed walk of length five has to traverse a given triangle once and make a step to a fourth label and back at one of its three corners. There are ten choices of starting point and direction. This gives $\frac1{10}\binom t3\cdot3(t-3)\cdot10\thinspace v^4$.

*Third row.* We use (A.8). The $3\binom t4$ four-cycles have coefficient $-1$ and contribute $\frac12\cdot\frac{t^4}8v^4$ to leading order. The coefficient of $x_e^2-v$ in the orthogonal expansion of $F_2$ is $\frac{t+1}2-(t-2)v$, up to the bounded contribution of $x_e^4$. This gives $\frac12\cdot\frac{t^2}2\cdot t^2(\frac12-v)^2k$ to leading order. The components with two different edges have total variance $O(t^3)$.

*Fourth row.* The coefficient of $x_e^2-v$ in the orthogonal expansion of $T^2$ is $(t-2)v^2$, and with the third row this gives $\frac12\cdot\frac{t^2}2\cdot tv^2\cdot t(\frac12-v)k$. Two different triangles contribute together with a four-cycle only if they share an edge and the four-cycle is their symmetric difference. Each four-cycle has two diagonals, and the triangles can be ordered in two ways. This gives $-\frac12\cdot3\binom t4\cdot4v^5$. The components with two different edges and the terms $x_e^4$ contribute $O(t^3)$.

*Fifth row.* First let two different triangles occur twice each. If they have no common edge, the contribution cancels. There are $\binom t2\binom{t-2}2$ unordered pairs of triangles with a common edge and six orderings, and each contributes $v^4(m-v^2)=kv^4$. Next let the four triangles be different. The three edges of one triangle must each occur in another triangle, and these three triangles are different. By parity their edges to the additional labels must be paired, so the three additional labels coincide. The four triangles are the faces of a tetrahedron. This gives $24\binom t4v^6$. If one triangle occurs exactly twice and the other two are different, or if one triangle occurs exactly three times, then some edge has odd multiplicity. A single triangle taken four times contributes $O(t^3)$.

It remains to add the coefficients. The terms with $k$ add up to

$$
\frac k{16}\bigl[(1-2v)^2+2v^2(1-2v)+v^4\bigr]=\frac k{16}(1-v)^4=\frac{ka^4}{16}.
$$

The other terms add up to

$$
\frac{v^2}4-\frac{7v^3}{12}+\frac{9v^4}{16}-\frac{v^5}4+\frac{v^6}{24}=\frac1{48}-\frac{(v-1)^4}{16}+\frac{(v-1)^6}{24},
$$

as one sees by expanding the right side. ∎

*Proof of Proposition A.2.* By (A.6), (A.16) and Lemma A.7,

$$
\log\bigl(2^MP(f)\bigr)\enspace \ge\enspace M\log(2p)+C+\frac{A_2}d+\frac{A_4}{d^2}+o(1).
$$

We insert $C$ from Lemma A.3 and use

$$
\frac{2t+5}{24}=\frac{t-2}{12}+\frac38,\qquad \frac v4-\frac{v^2}4+\frac{v^3}{12}-\frac1{12}=\frac{a^3}{12},\qquad \frac{3v}4-\frac m8-\frac38=\frac{3a}4-\frac{m-3}8 .
$$

The terms of order $1/d$ then give the second term of (A.3). The term $\frac{t^4}{48d^2}$ of $A_4/d^2$ cancels with the last term of $C$, and the rest gives the third term of (A.3). The error $O(t^3)/d^2$ is $O(1/t)$. All errors were bounded by means of $\varepsilon\le c^{-1/2}/t$ only, so they are uniform in $d\ge ct^2$ and in $f$ with $p\ge c_1$. ∎

## References

1. Ahraz Arifuddin, *A lower bound for the Ramsey multiplicity of $K_7$*, 2026, Proof and verifier, commit ebc6ae8, 19 December 2026, <https://github.com/Foundation-0/math0>, folder `studies/extremal-optimization-records-wave2`, submitted as <https://github.com/teorth/optimizationproblems/pull/1307>, accessed 23 December 2026. Candidate, unrefereed.
2. Sanjeev Arora, Elad Hazan, and Satyen Kale, *The multiplicative weights update method: a meta-algorithm and applications*, Theory of Computing **8** (2012), 121–164.
3. Marcelo Campos, Simon Griffiths, Robert Morris, and Julian Sahasrabudhe, *An exponential improvement for diagonal Ramsey*, Ann. of Math. (2) **203** (2026), no. 3, 869–932.
4. Guantao Chen, Qiong Fan, and Chunxiang Wang, *A new upper bound for diagonal Ramsey numbers $R(n,n)$*, 2026, Preprint, arXiv:2612.04894, version 1, 3 December 2026.
5. David Conlon, *On the Ramsey multiplicity of complete graphs*, Combinatorica **32** (2012), no. 2, 171–186.
6. Paul Erdős and George Szekeres, *A combinatorial problem in geometry*, Compositio Math. **2** (1935), 463–470.
7. Paul Erdős, *On the number of complete subgraphs contained in certain graphs*, Magyar Tud. Akad. Mat. Kutató Int. Közl. **7** (1962), no. 3, 459–464.
8. Lluis Eriksson, *Sharp $N=7$ flag-algebra certificates and an exponent-preserving neighborhood cascade for the Ramsey multiplicities of $K_7$ and $K_8$*, 2026, Working paper ARR-2026-7K0R56KZ3T9EZ94R, version 1, 11 December 2026, <https://airr.science/papers/ARR-2026-7K0R56KZ3T9EZ94R/>, accessed 23 December 2026.
9. A. W. Goodman, *On sets of acquaintances and strangers at any party*, Amer. Math. Monthly **66** (1959), no. 9, 778–783.
10. Mack Grenfell, *Pooling prices in the diagonal Ramsey descent*, 2026, Preprint, hexagonmath.org 2612.04268, version 3, 19 December 2026, <https://hexagonmath.org/abs/2612.04268>, accessed 23 December 2026.
11. Qiyuan Gu, *Upper and lower bounds for diagonal Ramsey numbers*, 2026, Preprint, Zenodo, 15 December 2026, <https://doi.org/10.5281/zenodo.25225793>, accessed 23 December 2026.
12. Manan Gupta, *Pinho's six-clique input in the [Tir2026-89d-v2] cascade*, 2026, Title as listed in the online table for constant 89d. Certificate and verifier, commit 79f84d8, 18 December 2026, <https://github.com/mnn31/ramsey-89d>, submitted as <https://github.com/teorth/optimizationproblems/pull/1248>, accessed 23 December 2026. Unrefereed.
13. jamesal1, *A lower bound for the Ramsey multiplicity of seven-cliques*, 2026, Proof, certificate and Lean 4 formalization, 17 December 2026, commit beed935, <https://github.com/jamesal1/ramsey_proofs>, folder `c89d`, accessed 23 December 2026. Unrefereed.
14. Optimization Constants, *Ramsey multiplicity constant of $K_6$, constant 89c*, 2026, Online table, repository `teorth/optimizationproblems`, page last changed 19 December 2026 (commit 3dd929b), <https://teorth.github.io/optimizationproblems/constants/89c.html>, accessed 23 December 2026.
15. ———, *Ramsey multiplicity constant of $K_7$, constant 89d*, 2026, Online table, repository `teorth/optimizationproblems`, page last changed 19 December 2026 (commit dc9ae20), <https://teorth.github.io/optimizationproblems/constants/89d.html>, accessed 23 December 2026.
16. Ricardo Pinho, *Conditional-square certificates for Ramsey multiplicity*, 2026, Certificate for $K_6$, proof and checkers, commit 603b40c, 3 November 2026, <https://github.com/rpinho/math-certificates>, folder `c89c/round3`, accessed 23 December 2026. Unrefereed.
17. Alexander A. Razborov, *Flag algebras*, J. Symbolic Logic **72** (2007), no. 4, 1239–1282.
18. Sohum Sukhatankar, *Diagonal Ramsey numbers below three*, 2026, Swarm Math, Lean 4 development and draft paper, commit f1ae579, 15 December 2026, <https://github.com/wamlat/swarm-math>, folder `diagonal-ramsey-2.9921`, accessed 23 December 2026.
19. Toru Tanaka, *Two simultaneous neighbourhoods and a machine-checked upper bound of $3.115^k$ for diagonal Ramsey numbers*, 2026, Preprint, hexagonmath.org 2612.02856, version 1, 16 December 2026, <https://hexagonmath.org/abs/2612.02856>, accessed 23 December 2026.
20. Andrew Thomason, *A disproof of a conjecture of Erdős in Ramsey theory*, J. London Math. Soc. (2) **39** (1989), no. 2, 246–255.
21. Nakul Tiruviluamala, *Exact rational/integer certificate for $C_{89d}$*, 2026, Certificate and proof, commit 0591637, 18 December 2026, <https://github.com/theslyprofessor/opt-certs-2026-12>, folder `C_89d_v2`, submitted as <https://github.com/teorth/optimizationproblems/pull/1191>, accessed 23 December 2026. Unrefereed.
22. Zbyněk Šidák, *Rectangular confidence regions for the means of multivariate normal distributions*, J. Amer. Statist. Assoc. **62** (1967), 626–633.
