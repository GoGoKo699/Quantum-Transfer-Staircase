# Reproducing the checks

Integrate a controlled wave packet and check the hopping cap and final shape.

## Run locally

From the project root in a Python 3.12 environment, install the
[tested dependencies](requirements.txt) and run [the program](check.py). The calculations
need no data files.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/check.py
```

## Comparison

A direct integration of the single-excitation equation moves a packet of width 12 through
36 cells at speed 1.7. The code computes the controls from integrated cell masses. It
independently solves the time-dependent linear evolution and compares its endpoint to the
translated profile.

## What to expect

The largest sampled coupling is about 0.95182 and the endpoint norm discrepancy is below
10⁻⁵. At nominal speed two the sampled peak exceeds 1.11 for this width. This comparison
illustrates the finite-width correction. The analytic proof bounds the coupling at every
time.

## Directed comparison

Run `python3 verification/check_directed.py` with Python 3.12 to evaluate
the [weighted bound](../science/directed.md) at half occupation and a
deadline shorter by √(n ln 2). The program uses 85-digit arithmetic to
resolve cancellation. For lengths 2²⁴, 2⁴⁸ and 2⁹⁶ the upper estimates
are about 0.27782, 0.25406 and 0.25005. These are evaluations of the
inequality with conservative bounds on small endpoint terms. They are
neither measured transmissions nor a certified rounding analysis.

The [proof](../science/README.md) gives the full validity conditions.

[Project overview](../README.md) · [Learning map](../learning/README.md)
