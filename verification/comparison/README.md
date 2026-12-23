# The constant of Conlon

These programs check the numerical part of Proposition `prop:conlon`. The function
`X(h) = integral over 0<u<1 of du/(exp(h/u)-1)` is decreasing, and they prove `X(0.357772) > 1 > X(0.357775)`. So its root satisfies
`0.357772 < h_* < 0.357775`, and `C = (exp(-h_*)(1-exp(-h_*)))^(-1/2)` satisfies `2.18058 < C < 2.18059`.

| program | method |
|---|---|
| `verify_conlon.py` | the integral in v = h/u over six dyadic intervals and a tail, Taylor sums of degree 96 |
| `recount_conlon.py` | the integral over 0<u<1 with 2048 panels, alternating Taylor sums and interval squaring |
| `third_conlon.py` | X(h) as a sum of exponential integrals, bracketed by continued fraction convergents |

The first two read the endpoints from `conlon.json` and stop if they are not the stated ones. The third contains them as
literals. The programs share the formula for X and no code. That X describes the constant defined by the differential
equation is proved in the paper. In all three programs the integrals and series are enclosed with outward rounding of integers.
`third_conlon.py` prints a few decimals for display. No decision uses them.
