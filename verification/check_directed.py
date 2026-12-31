"""Evaluate the finite weighted-population bound, without simulating a long chain."""
from decimal import Decimal as D, localcontext


def exp_upper(y):
    return 1 / (1 - y) if y < -100 else y.exp()


def bound(k):
    # n=2**(24*k) makes all fractional powers here integers.
    n, root, t, r = [D(2) ** (j * k) for j in (24, 12, 16, 3)]
    p = D(1) / 2
    c = D(2).ln().sqrt()
    v, deadline = 1 + c / root, n - c * root
    sender = exp_upper(-2 * (v - 1) * t)
    receiver = exp_upper(2 * (2 - v) * t + 2 * n * (v / 2).ln())
    interior = p ** (1 - 1 / r) * (2 * t * ((v ** r - 1) / r - (v - 1))).exp()
    factor = (2 * (v - 1) * deadline - 2 * n * v.ln()).exp()
    return (sender + receiver + interior) * factor


if __name__ == "__main__":
    with localcontext() as ctx:
        ctx.prec = 85
        # Avoid underflow in tiny endpoint terms by bounding exp(y) by
        # 1/(1-y) when y is very negative.
        for k in (1, 2, 4):
            x = bound(k)
            print(f"{24*k} binary exponent, upper estimate {x:.10f}")
        assert D("0.25") < x < D("0.251")
