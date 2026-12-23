"""Enclosure of the constant kappa_* of Theorem thm:sphere, second program.

The function exp(-u^2/2) is concave on [0,1]. So on each panel the trapezoidal rule gives a lower bound and the midpoint
rule an upper bound for its integral. Exponentials are computed as reciprocals of exp(x) = exp(x/16)^16 with a positive
series and an explicit tail. pi comes from pi/4 = arctan(1/2) + arctan(1/3), where arctan is enclosed by Euler's series
with positive terms. All numbers are integers in units of 10^-24, rounded outwards.
"""
ONE = 10 ** 24


def need(ok, what):
    if not ok:
        raise SystemExit("FAIL " + what)


def up(a, b):
    return -((-a) // b)


def exp_minus(num, den):
    """Bounds for exp(-num/den), 0 <= num/den <= 1, in units of 1/ONE."""
    need(0 <= num <= den, "range of the exponential")
    lo = hi = tlo = thi = ONE
    d = 16 * den
    for k in range(1, 15):
        tlo, thi = tlo * num // (d * k), up(thi * num, d * k)
        lo, hi = lo + tlo, hi + thi
    hi += thi + 1                       # the tail is at most the last term, because x/16 < 1/16
    for _ in range(4):
        lo, hi = lo * lo // ONE, up(hi * hi, ONE)
    return ONE * ONE // hi, up(ONE * ONE, lo)


def arctan_inverse(n):
    """arctan(1/n) = sum over k of 4^k (k!)^2/(2k+1)! * n/(n^2+1)^(k+1)."""
    q = n * n + 1
    lo, hi = ONE * n // q, up(ONE * n, q)
    slo, shi = lo, hi
    for k in range(1, 90):
        lo, hi = lo * 2 * k // ((2 * k + 1) * q), up(hi * 2 * k, (2 * k + 1) * q)
        slo, shi = slo + lo, shi + hi
    return slo, shi + hi                # the ratio of consecutive terms is below 1/2


x, y = arctan_inverse(2), arctan_inverse(3)
pi_lo, pi_hi = 4 * (x[0] + y[0]), 4 * (x[1] + y[1])
need(31415926 * ONE < pi_lo * 10 ** 7 and pi_hi * 10 ** 7 < 31415927 * ONE, "pi")

PANELS = 1024


def integral(b):
    """Bounds for the integral of exp(-u^2/2) over 0 < u < b/10^7, in units of 1/ONE."""
    den = 2 * (2 * PANELS * 10 ** 7) ** 2
    value = [exp_minus((b * j) ** 2, den) for j in range(2 * PANELS + 1)]
    trapezoid = value[0][0] + value[-1][0] + 2 * sum(v[0] for v in value[2:-1:2])
    midpoint = sum(v[1] for v in value[1::2])
    return trapezoid * b // (2 * PANELS * 10 ** 7), up(midpoint * b, PANELS * 10 ** 7)


B_LO, B_HI = 6744895, 6744900
need(8 * integral(B_LO)[1] ** 2 < pi_lo * ONE, "b_* > 0.6744895")
need(8 * integral(B_HI)[0] ** 2 > pi_hi * ONE, "b_* < 0.674490")

e_lo, e_hi = exp_minus(B_LO ** 2, 10 ** 14)[0], exp_minus(B_HI ** 2, 10 ** 14)[1]
s_lo = 8 * B_LO ** 2 * e_lo * ONE // (pi_hi * 10 ** 14)
s_hi = up(8 * B_HI ** 2 * e_hi * ONE, pi_lo * 10 ** 14)
need(735045 * ONE < s_lo * 10 ** 6 and s_hi * 10 ** 7 < 7350465 * ONE, "a_*^2")
# kappa = s^2 (9 + 2 s)/144
need(s_lo ** 2 * (9 * ONE + 2 * s_lo) * 10 ** 7 > 144 * 392840 * ONE ** 3, "lower bound for kappa_*")
need(s_hi ** 2 * (9 * ONE + 2 * s_hi) * 10 ** 7 < 144 * 392842 * ONE ** 3, "upper bound for kappa_*")
print("PASS 0.6744895 < b_* < 0.674490 and 0.0392840 < kappa_* < 0.0392842, quadrature")
