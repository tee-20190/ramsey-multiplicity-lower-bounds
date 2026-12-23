# Orders six to ten

These programs do the finite computations behind Theorem `thm:finite`. They need only the Python standard library and compare
only integers and rational numbers. The stages build on each other in this order.

| folder | statement in the paper | programs |
|---|---|---|
| `flags` | Theorem `thm:flags`, through Proposition `prop:flags:check` | `verify7.py`, `recount7.py` (seven vertices), `verify8.py`, `recount8.py` (eight vertices) |
| `seven` | Theorem `thm:seven`, through Proposition `prop:seven:scalar` | `verify_seven.py`, `recount_seven.py` |
| `weighted` | Proposition `prop:weighted` (iii), the 124 rows | `verify_weighted.py`, `recount_weighted.py`, `table.py` |
| `exchange` | Proposition `prop:exchange` applied in Theorem `thm:reversal:bounds`, through Lemma `lem:reversal:scalar` | `verify_exchange.py`, `recount_exchange.py` |
| `controls` | none | `controls.py` runs the programs on damaged data |

The two programs of a pair share the data file and the statement, but no code.

| pair | first program | second program |
|---|---|---|
| seven vertices | full table on 2^21 labelled graphs, rounded Cholesky factor with a dominant remainder | orbits from two generators, fraction-free elimination |
| eight vertices | reads the list of graphs and proves it complete by canonical forms and orbit sizes, adds the eleven rows as digits of one integer | generates all 12346 classes itself, interval Schur complements |
| seven-cliques | Bernstein coefficients on 150 panels | monotone bounds, tangents and chords on 3600 boxes |
| weighted rows | Bernstein coefficients with bisection | midpoint tangents and chords with bisection |
| exchange | Bernstein coefficients on 480 parts | homogeneous form, tangents and chords on 352 parts |

The flag programs also compare the minimum of each row with the last column of Table `tab:flags`. The proof uses only that this
minimum is positive.

## Data

All data files contain integers only. They were found by numerical optimization, and nothing about the search is trusted.

* `flags/flags7.json`: `graphs` has one graph from each of the 1044 classes, as 21 bits in lexicographic order of the pairs, with 1
  for red. Each of the four entries of `claims` has the denominator `den`, the list `target` in the order of `graphs`, and 39 blocks
  `[k, s, Q]` with k roots, root graph s and matrix Q. The names 57, 572, 47, 37 stand for R_5+B_7, R_5+2B_7, R_4+B_7, R_3+B_7.
* `flags/flags8.json`: here the pair i<j has the bit number j(j-1)/2+i. `rows` lists `[p, q, a, b, t]` for a R_p + b B_q >= t/10^12.
  `target` repeats the first t. `blocks` has 169 entries `[k, s, values]` with one list of matrix entries for each row. The entries
  belong to the orbits of pairs of flags under the automorphisms of s, in increasing order of their smallest codes. `den` is 10^19.
* `seven/seven.json`: `target` T, multiplier `eta`, the flag constants `A`, `C`, `E`, `F` for R_5+B_7 and for l R_6+B_6 with
  l = 2, 3/2, 3, all in units of 10^-11, and the 150 numbers 100b.
* `weighted/weights.json`: 124 rows, in the order of the induction, in the format described in Section `sec:weighted:induction`.
* `weighted/weights.csv`, `weighted/segments.csv`: the same data for reading, one line for each row and one line for each table
  entry. `table.py` checks that they agree with `weights.json`. No proof uses them.
* `exchange/exchange.json`: for n = 8, 9, 10 the list `[n, h, lambda, xi, l, alpha, m_0, theta, c, m_*, segments]`. The numbers from
  l on are in units of 10^-6. A segment is `[right end, beta]`.

### Data derived from work of Ricardo Pinho

The file `flags/flags8.json` contains integer matrices derived from the factors in
`c89c/round3/certificates/c6_ordered_type8.cert.xz` of the repository `rpinho/math-certificates`. This concerns the nine rows with
p = q = 6, which are the first nine lists in each entry of `blocks`. The matrices of the row R_6+B_6 were formed from these factors by
averaging over symmetries and rounding. The other eight rows were found by optimization that started from them. The licence is in
`THIRD_PARTY_NOTICES.md`. The last two rows and the other data files do not come from these factors. The original file is not included.

## What is taken from one stage to the next

These constants are typed into the programs or stored in the data. Each is at most the value proved in the earlier stage.

| used in | constant | proved value |
|---|---|---|
| `seven` | R_5+B_7 >= 1610000/10^11 | 16235000/10^12, `flags8.json` |
| `seven` | l R_6+B_6 >= 3493000, 3614000, 3794000 (/10^11) for l = 3/2, 2, 3 | the same values, `flags8.json` |
| `weighted` | R_3+B_7 >= 5868/10^6, R_4+B_7 >= 224/10^6, R_5+2B_7 >= 2620/10^8 | the same values, `flags7.json` |
| `weighted` | R_5+B_7 >= 1604/10^8 | 16235000/10^12, `flags8.json` |
| `weighted` | R_6+B_6 >= 331239/10^10 and R_6+(j/2)B_6 >= 349, 361, 371, 379, 386, 389 (/10^7) for j = 3,...,8 | `flags8.json`, rounded down, colours exchanged |
| `weighted` | R_7+B_7 >= 2150/10^11 | 2250/10^11, `seven` |
| `exchange` | R_7+B_7 >= 2250/10^11 | the same value, `seven` |
| `exchange` | rows of `weights.json` | the same rows, `weighted` |

No program compares the first seven lines of this table with the earlier stage. The programs in `exchange` read `weights.json` without
proving its rows, so they prove the final bounds only together with the programs in `weighted`. The weighted programs also use
C(j,2)R_2+B_j >= 1 and R_3+B_3 >= 1/4, which are proved in the paper.

The programs do not check the arguments that reduce the theorems to these finite statements. Those are in the paper.
The targets are rounded down. Some slightly larger targets also pass with the same data, and the two programs of a pair can differ
on them because they subdivide differently.

## Controls

`controls.py GROUP` changes a few integers in a temporary copy of a data file and runs the unchanged programs on it. A rejection
counts only if the error output names the intended test.

* `scalar`: two changes in `seven`, four in `weighted`, three in `exchange`.
* `asymptotic`: three changes in `../asymptotic/witness.json`, for the profile, blue and red programs in that folder.
* `flags7`: six changes. One of them leaves a valid certificate with smallest gap 0, which is refused only because the minimum
  differs from the stated one.
* `flags8`: three changes. `recount8.py` does not read the list of graphs, so it is expected to accept a list with a repeated class,
  while `verify8.py` has to reject it.

The controls test these changes and nothing else.
