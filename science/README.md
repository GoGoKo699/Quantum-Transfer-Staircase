# An integer staircase in the speed of quantum transfer

How fast can a single excitation cross a channel that can hold only a fraction of its
population? In a long controlled chain, shrinking that fraction through a reciprocal
integer costs another full traversal.

## The model and result

Use the basis $`|0\rangle,\ldots,|n\rangle`$ for a single excitation on an open chain of
$`n`$ links. Let the time-dependent Hamiltonian be any Hermitian tridiagonal matrix with
hopping magnitudes at most one. Diagonal controls are arbitrary real locally integrable
functions. Set $`\hbar=1`$. The state starts at site zero. At every time require

```math
\sum_{j=1}^{n-1}|\psi_j(t)|^2\le p.
```

For fixed $`0\lt p,q\le1`$, let $`T_n(p,q)`$ be the infimum time to reach receiver
probability at least $`q`$. Then

```math
T_n(p,q)=\left\lceil\frac{q}{p}\right\rceil\frac n2
+O_{p,q}(n^{1/3}).
```

This includes exact transfer when $`q=1`$. For example $`p=0.50`$ allows two traversals,
while $`p=0.49`$ costs three. The error estimate is for fixed parameters. It does not
specify the rounding of each step for a cap approaching a threshold with $`n`$. Only
coherent, time-dependent nearest-neighbor control is used.

## A worked example

Suppose a channel can hold 40% of the excitation. To transfer it perfectly, put 40% into
a compact packet, translate it and store it at the receiver. A second pass brings the
receiver to 80%. The last 20% must still cross the whole medium. The lower bound explains
why starting the next packet early or exploiting coherent interference cannot remove this
final crossing at leading order.

## Proof route

- [Why a fractional last portion costs a full crossing](cone.md)
- [Compact translating packets and exact endpoint control](packet.md)

For a passive directed chain, [the first arrival](directed.md) has a different
speed and a square-root time window. Compare the role of the same interior cap.

See [how to reproduce the example checks](../verification/README.md), the
[learning map](../learning/README.md) and [related work](../references/README.md).

[Project overview](../README.md)
