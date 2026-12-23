"""Enclosure of the constant kappa_* of Theorem thm:sphere, first program.

b_* is the median of |Z| for a standard normal variable Z, a_*^2 = (8/pi) b_*^2 exp(-b_*^2) and
kappa_* = a_*^4 (1/16 + a_*^2/72). All series below are alternating with decreasing terms on the ranges used, so two
consecutive partial sums enclose the value. pi is enclosed by Machin's formula. Only rational numbers are used.
"""
from fractions import Fraction as F
from math import factorial


def need(ok, what):
    if not ok:
        raise SystemExit("FAIL " + what)


def alternating(terms):
    """Bounds for t0 - t1 + t2 - ..., terms positive and decreasing (tested on the terms used)."""
    need(all(a > b > 0 for a, b in zip(terms, terms[1:])), "terms are not decreasing")
    s = sum(t if k % 2 == 0 else -t for k, t in enumerate(terms[:-1]))
    e = s + (terms[-1] if len(terms) % 2 else -terms[-1])
    return min(s, e), max(s, e)


def arctan_inverse(n, m):
    return alternating([F(1, (2 * k + 1) * n ** (2 * k + 1)) for k in range(m)])


a5, a239 = arctan_inverse(5, 14), arctan_inverse(239, 5)
pi_lo, pi_hi = 16 * a5[0] - 4 * a239[1], 16 * a5[1] - 4 * a239[0]
need(F(31415926, 10 ** 7) < pi_lo < pi_hi < F(31415927, 10 ** 7), "pi")


def integral(b):
    """integral of exp(-u^2/2) over 0 < u < b"""
    return alternating([b ** (2 * k + 1) / F(2 ** k * factorial(k) * (2 * k + 1)) for k in range(14)])


def exp_minus(x):
    return alternating([x ** k / F(factorial(k)) for k in range(16)])


# P(|Z| <= b) = sqrt(2/pi) integral(b), so b < b_* exactly if integral(b)^2 < pi/8
b_lo, b_hi = F(6744895, 10 ** 7), F(674490, 10 ** 6)
need(integral(b_lo)[1] ** 2 < pi_lo / 8, "b_* > 0.6744895")
need(integral(b_hi)[0] ** 2 > pi_hi / 8, "b_* < 0.674490")

# b^2 exp(-b^2) is increasing for 0 < b < 1
s_lo = 8 / pi_hi * b_lo ** 2 * exp_minus(b_lo ** 2)[0]
s_hi = 8 / pi_lo * b_hi ** 2 * exp_minus(b_hi ** 2)[1]
need(F(735045, 10 ** 6) < s_lo < s_hi < F(7350465, 10 ** 7), "a_*^2")


def kappa(s):
    return s * s * (F(1, 16) + s / 72)


need(kappa(F(735045, 10 ** 6)) > F(392840, 10 ** 7), "lower bound for kappa_*")
need(kappa(F(7350465, 10 ** 7)) < F(392842, 10 ** 7), "upper bound for kappa_*")
print("PASS 0.6744895 < b_* < 0.674490 and 0.0392840 < kappa_* < 0.0392842, alternating series")
