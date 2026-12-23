# The constant of the appendix

These programs prove `0.0392840 < kappa_* < 0.0392842` in Theorem `thm:sphere`, by way of `0.6744895 < b_* < 0.674490` and
`0.735045 < a_*^2 < 0.7350465`. The formulas for `a_*` and `kappa_*` and the rest of the theorem are proved in the paper.

| program | method |
|---|---|
| `verify_kappa.py` | alternating series in rational arithmetic, pi by Machin's formula |
| `recount_kappa.py` | trapezoidal and midpoint sums for the concave integrand, pi by Euler's arctangent series, outward rounding of integers |

The programs share the formulas and the stated endpoints, but no code. There is no data file.
