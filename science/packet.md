# Compact translating packets and exact endpoint control

[Model and result](README.md) · [Learning map](../learning/README.md)

Choose a nonnegative $`C^{1,1}`$ density $`\rho`$ supported on $`[0,1]`$, positive
inside, proportional to $`u^4`$ near zero and symmetric about one half. One explicit
choice on the left half, before normalization, is

```math
\rho(u)=\begin{cases}
u^4 & 0\le u\le1/4,\\
1/256+(u-1/4)/16-(u-1/4)^2/8 & 1/4\le u\le1/2.
\end{cases}
```

With integer width $`w`$ put $`f(x)=\rho(x/w)/w`$ normalized to integrate to one. On each
unit cell take the amplitude to be the positive square root of the mass of the
translating density $`f(x-vt)`$ on that cell. The required rightward current at a
boundary with moving coordinate $`x`$ is $`v f(x)`$. Choose the hopping from left to
right to be imaginary, $`i h`$, with real magnitude

```math
h=\frac{v f(x)}
{2\sqrt{\displaystyle\int_{x-1}^{x}f(z)\,dz\ \displaystyle\int_x^{x+1}f(z)\,dz}}.
```

Set it to zero when the denominator vanishes. On occupied cells the continuity equation
divided by twice the amplitude is exactly Schrödinger's equation for these hoppings. At
front entry and exit a cell amplitude scales as the distance to the edge to power
$`5/2`$, so the derivative vanishes and the zero-cell equation holds as well.

For boundaries in the interior, the two integrals divided by $`f(x)`$ equal
$`1\pm f'(x)/(2f(x))+O(w^{-2})`$ when $`x/w\in[1/8,7/8]`$, by the Lipschitz derivative
and a positive lower bound on the rescaled density. Their geometric mean is
$`1+O(w^{-2})`$ in these units. Near either edge the geometric mean is at least the
center value. For the left edge this amounts to

```math
[(x+1)^5-x^5][x^5-(x-1)_+^5]\ge25x^8.
```

For $`x\ge1`$ the difference is $`10x^4-5x^2+1>0`$. For $`0\lt x\lt 1`$ it is
$`x^5[5x^2(1-x)(2-x)+5x+1]`$. The quartic formula is valid over both adjacent cells near
the edge for all sufficiently large widths. Thus a speed $`v=2(1-C_0/w^2)`$ with a
sufficiently large absolute $`C_0`$ keeps every hopping at most one. A fixed change of
site phases can make these couplings real.

## Protocol

Split the desired probability into $`K`$ portions at most $`p`$. For each portion, a
single adjacent rotation moves its amplitude from the sender to the first internal cell.
The receiver is isolated. Sequential adjacent rotations spread this amplitude over the
first $`w`$ internal cells with the required profile in time $`O(w)`$. Translate the
compact packet to the last $`w`$ internal cells, keeping both endpoints isolated. Undo a
local preparation there, then rotate the last internal amplitude into the receiver,
monotonically reducing the population in the chain. Existing receiver amplitude is
preserved in the norm of the combined pair. Choose phases so each endpoint split or
combination is a real planar rotation through an angle at most $`\pi/2`$.

The channel is now empty and the next portion can start. Between endpoint rotations the
entire interior probability equals the current portion. Each traversal costs
$`n/2+O(w+n/w^2)`$. Taking $`w=\lceil n^{1/3}\rceil`$ proves the upper bound including at
the exact thresholds. This is a coherent protocol with prescribed angles and no
observations.

---

Previous · [Why a fractional last portion costs a full crossing](cone.md)

Next · [Earlier work and sources](../references/README.md)
