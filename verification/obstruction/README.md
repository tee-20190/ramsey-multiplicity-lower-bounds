# Numbers for the all-orders obstruction

These programs check Proposition `prop:obstruction:numbers`. For the profile g of the certificate, with `gamma = g(1)`, they prove

    0.07 < gamma - log 2 < 0.071,    g(x) >= gamma x on [0,1],    s'(0) < 2.34,
    beta(1/2) > 3/25,    I_R > 1/25,    I_B > 1/25.

With Theorem `thm:orders` and Proposition `prop:conlon` this gives Corollary `cor:obstruction:present`. Theorem `thm:orders` itself is
proved in the paper without computation.

They also check one example for the local step with two extension sets (Theorem `thm:product`): with both exponents 1, both thresholds
49/100 and tilt 1/2, both right sides of the price condition are below 1.902581, so the price 39/20 may be used for both
colours. It is an example and is not used in a proof of a bound.

| program | method |
|---|---|
| `verify_obstruction.py` | forward integration of s with 256 panels, exact values of g, minimum of a quadratic on each interval |
| `recount_obstruction.py` | bounds for 1-s from the other end with 512 panels, values of g at knots, Bernstein coefficients |

Both programs test what they need: that the knots increase from 0 to 1, that h > 0, and that `0.357772 < h_* < 0.357775`. For the
last bracket the first program integrates over 0<u<1 and the second in the variable v = h/u, as described in `../comparison`, with
their own code. They share the data files, the formulas, the convexity of the integrands and the endpoints of the bracket.

`witness.json` holds the parameters of the example, the number 256 of panels and the stated bounds. The profile is read from
`../asymptotic/witness.json`.
