# Why a fractional last portion costs a full crossing

[Model and result](README.md) · [Learning map](../learning/README.md)

For any intervening propagator over time $`t`$ and any $`a>0`$, the endpoint amplitude
satisfies

```math
|U_{n0}|\le \exp(-an+2t\sinh a).
```

Conjugate the generator $`-iH`$ by the diagonal matrix with entries $`e^{aj}`$. Its
Hermitian part has zero diagonal and adjacent off-diagonal magnitudes at most
$`\sinh a`$, hence largest eigenvalue at most $`2\sinh a`$. The norm differential
inequality proves the bound on every time interval. This estimate is also the lossless
form of the weighted-current method in
[Reciprocal Lossy Quantum Transfer](https://github.com/GoGoKo699/Reciprocal-Lossy-Quantum-Transfer/blob/ac710b02ed2c2f1721aebf5a5fc0ab6e85ac9ad5/science/linear-time.md).

Take $`a=n^{-1/3}`$. On each interval of length at most $`n/2-Cn^{1/3}`$ the bound is
$`\epsilon=\exp(1/6-2C+o(1))`$. For a state initially holding probability $`r`$ at the
receiver, its component orthogonal to the sender has norm at most $`\sqrt{r+p}`$. The
receiver probability at the end of that interval is therefore at most
$`r+p+2\epsilon+\epsilon^2`$, by bounding the preexisting nonsender norm separately by
one in the cross term. In the first interval the stronger bound $`\epsilon^2`$ holds.
After $`K=\lceil q/p\rceil`$ intervals the result is at most

```math
(K-1)p+2(K-1)\epsilon+K\epsilon^2.
```

Choose $`C`$ large enough that this is below $`q`$, using $`q>(K-1)p`$. Partitioning any
shorter time into $`K`$ equal intervals proves the lower bound. The iteration counts
probability already at the receiver and permits arbitrary interference.

---

Previous · [Model and result](README.md)

Next · [Compact translating packets and exact endpoint control](packet.md)
