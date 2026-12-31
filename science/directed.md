# How a population cap changes the first arrival

In the [reciprocal chain](README.md) a fixed cap determines how many traversals
are needed. A directed chain with vacuum loss has a different propagation
law. The same instantaneous cap now determines how much of the first arriving
pulse can be collected.

## The setting

Use the [one-way model and uncapped front](https://github.com/GoGoKo699/Directed-Quantum-Transfer-Front/blob/829b4349f2af6d5f8dd4dd0f0fe97e863140f3a3/science/result.md).
Start with a single excitation on site zero of an $`n`$-link chain. Its amplitude
vector follows $`\dot u=Gu`$ with a prescribed lower bidiagonal drift,
$`G+G^\dagger\preceq0`$ and amplitude decay rates in $`[0,1]`$. Jumps leave
vacuum, so $`|u_j|^2`$ is the unconditional occupation. No extra modes, gain
or feedback are available.

Keep $`\sum_{j=1}^{n-1}|u_j(t)|^2\le p`$ at every instant. For fixed
$`p\in[0,1]`$ and real $`x`$, the limiting optimum at $`T=n+x\sqrt n`$ is

```math
\lim_{n\to\infty}\sup_G |u_n(T)|^2=p\,e^{-\min(x,0)^2}.
```

The [complete theorem and sender controls](https://github.com/GoGoKo699/Directed-Quantum-Transfer-Front/blob/main/science/capped-front.md)
are in Directed-Quantum-Transfer-Front. Here is another way to see why the
cap multiplies the probability even if different parts of the signal interfere.

## Weigh the interior at one instant

As in the [interval bound](cone.md), separate what is already in transit
from the two endpoints. In the one-way model, the weighted mass

```math
M_v(t)=e^{-2(v-1)t}\sum_{j=0}^n v^{2j}|u_j(t)|^2
```

is nonincreasing for any $`v\ge1`$. Indeed, in a rotating frame let
$`-D`$ denote the real diagonal of $`G`$. Conjugating by weights $`v^j`$
and subtracting $`(v-1)I`$ gives $`vG-(v-1)(I-D)`$, a dissipative drift.

Take $`t=n^{2/3}`$, $`v=1+c/\sqrt n`$ for fixed $`c\gt0`$. The sender
contributes at most $`e^{-2(v-1)t}=o(1)`$ to $`M_v(t)`$. The receiver
contributes at most $`e^{2(2-v)t}(v/2)^{2n}=o(1)`$ by $`M_2(t)\le1`$.

To handle the interior, take $`r=n^{1/8}`$. Hölder's inequality between
its unweighted mass and its mass at weight $`v^r`$ gives

```math
\begin{aligned}
\sum_{j=1}^{n-1}v^{2j}|u_j|^2
&\le p^{1-1/r}
\left(\sum_{j=1}^{n-1}v^{2rj}|u_j|^2\right)^{1/r}\\
&\le p^{1-1/r}\exp\!\left(2t\frac{v^r-1}{r}\right).
\end{aligned}
```

After compensation the residual exponent is $`O(tr/n)=o(1)`$, by expanding
$`v^r`$ with $`r(v-1)\to0`$. Thus $`M_v(T)\le M_v(t)\le p+o(1)`$.
Undoing the weighting at site $`n`$ yields

```math
\limsup_{n\to\infty}\sup_G |u_n(T)|^2
\le p\,e^{2cx+c^2}.
```

All estimates were uniform over schedules. Minimize over fixed positive
$`c`$, taking $`c\downarrow0`$ after the limit when $`x\ge0`$. Choosing
zero from the outset would leave the sender in the bound.

## Where the reserve stays

For the uncapped optimal pulse sequence, multiply every downstream amplitude
by $`\sqrt p`$. In the real-diagonal frame the sender amplitude $`u_0`$ is
positive. Replace it by $`z_0=\sqrt{1-p+p u_0^2}`$. Multiplying both the
sender row and the sender column of the original drift by $`\sqrt p\,u_0/z_0`$
implements this change while preserving passivity. The sender retains the
reserve and the interior has population at most $`p`$, giving the matching
lower limit.

At $`p=1/2`$ and $`x=-\sqrt{\ln 2}`$ the answer is one quarter. This
first-arrival result leaves the later crossings of a directed chain open.
Its time scale differs from the speed-two reciprocal pulse.

[Check the weighted bound](../verification/README.md) · [Learning map](../learning/README.md) · [Overview](../README.md)
