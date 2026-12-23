# Certificate for the large-order bound

These programs check Proposition `prop:certificate`, which is the computational input of Theorem `thm:asym`:
`c_t >= 2.146355^(-t^2)` for all sufficiently large `t`. They need only the Python standard library and a few seconds each.

| program | part of the proposition | method |
|---|---|---|
| `verify_profile.py` | (i)-(iv) | forward integration, logarithms by a series with 19 terms |
| `recount_profile.py` | (i)-(iv) | backward integration, logarithms by sixteenth roots |
| `verify_blue.py` | (v) | trapezoidal upper bound with 80 steps |
| `recount_blue.py` | (v) | exact upper envelope of lines |
| `verify_red.py` | (vi) | recursion for K in the price, sums that run backwards |
| `recount_red.py` | (vi) | K in the reciprocal price, prefix sums |
| `third_checker.py` | (i)-(vi) | separately written, also tests the margins in Table `tab:cert` |

Part (vii) of the proposition is proved in the paper and needs no computation. The three `verify` programs belong together, and
so do the three `recount` programs: the blue and red programs rely on the profile program of their group for the domains,
the signs and the bound on the slope. The groups and the third program share the data file and the statement, but no code.

## Data

`witness.json` holds integers only.

* `g0` and `knots` (rows `[X, H]`) and `q`: the number g(0), the 1267 knots, and the 1266 values of q, in units of 10^-12.
* `cells`: 475 rows `[P, w, blue, red, index]`, one for each interval between knots in [3/10, 169/200]. `P` and `w` are in units
  of 10^-10. `blue` has 61 rows and `red` has 80 rows `[b, L, v, U]` in units of 10^-10. `index` gives for each earlier
  interval, and for the cell itself, a row of the red menu.

The data were found by a numerical search. Nothing about the search is trusted, since every condition is tested on the data as
they stand. `verify_red.py` prints 1496250 tests, which are the 1495775 inequalities of the paper and one more trivial test
(T=0) in each cell.

What the programs do not check: the reduction of the conditions on intervals to finitely many inequalities, and the counting
argument that uses the certificate. Both are proved in the paper.
