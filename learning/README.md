# Learning map

What happens when a channel can hold only part of an excitation?

Ten background questions connect amplitudes to local probability flow. The next 20 trace
the lower bound and the compact pulse construction through to the exact endpoint
protocol.

## Guided reading

Sougato Bose,
[Quantum Communication Through Spin Chain Dynamics: An Introductory Overview](https://arxiv.org/pdf/0802.1224v1#page=5)
(2008), Sections II.B–C, pp. 5–6.

Sections II.B–C describe the sender, receiver and the transition amplitude of a single
spin flip. Replace the sender and receiver labels by 0 and n. The squared magnitude of
the transition amplitude is the arrival probability q. The controls here can vary along
the chain and in time. The new requirement constrains the intermediate sites at every
instant. Its effect appears only after bounding receiver gain on successive short
intervals.

[Read the model and example](../science/README.md) ·
[Find the sources](../references/README.md)

### From a spin flip to an excitation that may be lost

For the [one-way comparison](../science/directed.md), read M. B. Plenio and
P. L. Knight, [*The Quantum Jump Approach to Dissipative Dynamics in Quantum Optics*](https://arxiv.org/pdf/quant-ph/9702007v1#page=27),
§IV.A, equations (66)–(67). The squared norm of the unnormalized vector
accounts for survival. Since any jump empties this chain, the sum of its
interior squared amplitudes already gives the occupation charged in M04.
Renormalizing after a loss-free interval would change the constraint.

## Background

### M01 · What moves along the chain?

Interpret the single spin flip as a normalized vector over sites with sender and receiver
distinguished.

Start here · [Model and result](../science/README.md)

### M02 · How does a hopping matrix act?

Identify a nearest-neighbor matrix element with the coherent exchange rate on one link.

Builds on M01 · [Model and result](../science/README.md)

### M03 · Which probability records success?

Square the receiver amplitude and separate it from a phase-sensitive channel fidelity.

Builds on M01, M02 · [Model and result](../science/README.md)

### M04 · What does the occupation cap charge?

Sum the interior probabilities at one instant and distinguish this peak constraint from a
time integral.

Builds on M03 · [Model and result](../science/README.md)

### M05 · How is probability transferred across a link?

Differentiate a site population to expose the two adjacent currents.

Builds on M02 ·
[Compact translating packets and exact endpoint control](../science/packet.md)

### M06 · What current can a bounded hopping supply?

Bound the flux by twice the geometric mean of the two populations and identify the
saturating phase.

Builds on M05 ·
[Compact translating packets and exact endpoint control](../science/packet.md)

### M07 · How does an isolated two-site rotation split a packet?

Track the rotating amplitudes while keeping their combined norm constant.

Builds on M06 ·
[Compact translating packets and exact endpoint control](../science/packet.md)

### M08 · What can interfere at the receiver?

Decompose the initial state into its sender component and the remaining orthogonal
component.

Builds on M02, M03 ·
[Why a fractional last portion costs a full crossing](../science/cone.md)

### M09 · Why is an endpoint estimate useful on a subinterval?

Interpret the propagator between arbitrary times as another allowed transfer operator.

Builds on M08 · [Why a fractional last portion costs a full crossing](../science/cone.md)

### M10 · What makes an integral current estimate insufficient?

Reconcile continuous flux with the need to move a final positive fraction over the
complete distance.

Builds on M04, M06, M09 · [Model and result](../science/README.md)

## Developing the result

### M11 · What is gained by tilting amplitudes in space?

Weight the distant endpoint exponentially and move the time dependence into a conjugated
generator.

Builds on M09 · [Why a fractional last portion costs a full crossing](../science/cone.md)

### M12 · Why do diagonal controls disappear from the growth bound?

Inspect the Hermitian part of the tilted generator and use its bounded off-diagonal row
sums.

Builds on M11 · [Why a fractional last portion costs a full crossing](../science/cone.md)

### M13 · Which speed does the exponential estimate identify?

Balance the distance term with the first-order term in the small tilt to recover speed
two.

Builds on M12 · [Why a fractional last portion costs a full crossing](../science/cone.md)

### M14 · Why does the one-third power appear?

Balance the cubic correction in the hyperbolic sine against a shorter interval.

Builds on M13 · [Why a fractional last portion costs a full crossing](../science/cone.md)

### M15 · How large can preexisting nonsender amplitude become?

Use unitarity to bound its contribution by the initial receiver and interior norm
together. For a passive chain, check how a weighted contraction bounds the
[part already in flight](../science/directed.md).

Builds on M08, M14 ·
[Why a fractional last portion costs a full crossing](../science/cone.md)

### M16 · How much can the receiver gain in one short interval?

Bound the cross term with the small direct sender contribution while permitting arbitrary
phases.

Builds on M15 · [Why a fractional last portion costs a full crossing](../science/cone.md)

### M17 · What is special about the first interval?

Use the initial empty channel and receiver to remove the first possible occupation
increment.

Builds on M16 · [Why a fractional last portion costs a full crossing](../science/cone.md)

### M18 · Why is the integer ceiling unavoidable?

Leave a positive gap after one fewer allowed increments and choose the cone error below
it.

Builds on M16, M17 ·
[Why a fractional last portion costs a full crossing](../science/cone.md)

### M19 · Which parameters affect the correction constant?

Isolate the remaining positive probability gap when the requested fraction is near a
jump.

Builds on M18 · [Why a fractional last portion costs a full crossing](../science/cone.md)

### M20 · How can a moving density specify a state?

Integrate a compact continuous profile over unit cells and take nonnegative square roots.

Builds on M05, M06 ·
[Compact translating packets and exact endpoint control](../science/packet.md)

### M21 · Which controls generate this state?

Solve the current equality for each imaginary hopping and check the amplitude equation on
occupied sites.

Builds on M20 ·
[Compact translating packets and exact endpoint control](../science/packet.md)

### M22 · What must happen when a site first fills?

Track the edge mass and its square root to make the derivative vanish at entry and exit.

Builds on M21 ·
[Compact translating packets and exact endpoint control](../science/packet.md)

### M23 · Why does the interior allow speeds near two?

Compare the two adjacent integrals and cancel the first-order derivative terms in their
product.

Builds on M20, M21 ·
[Compact translating packets and exact endpoint control](../science/packet.md)

### M24 · Why choose quartic edges?

Verify the cell inequality both on the first partially occupied cell and away from the
cutoff.

Builds on M22, M23 ·
[Compact translating packets and exact endpoint control](../science/packet.md)

### M25 · What speed is safe at finite width?

Retain an inverse-square width correction to satisfy the hopping cap everywhere.

Builds on M23, M24 ·
[Compact translating packets and exact endpoint control](../science/packet.md)

### M26 · How is the moving profile prepared?

Build the required packet by successive rotations using only interior sites after the
initial split.

Builds on M07, M20 ·
[Compact translating packets and exact endpoint control](../science/packet.md)

### M27 · How can several portions enter a single receiver?

Rotate each arrival into the already occupied endpoint without increasing the interior
mass.

Builds on M07, M26 ·
[Compact translating packets and exact endpoint control](../science/packet.md)

### M28 · Which width balances preparation and travel?

Match the linear preparation time to the distance times the speed deficit.

Builds on M25, M26 ·
[Compact translating packets and exact endpoint control](../science/packet.md)

### M29 · Why do exact reciprocal caps work?

Send exactly equal portions at a reciprocal cap while keeping the interior closed between
passes.

Builds on M18, M27, M28 ·
[Compact translating packets and exact endpoint control](../science/packet.md)

### M30 · What is the final time law?

Join the interval obstruction and compact construction for fixed positive cap and desired
receiver probability. Explain why the directed comparison gives a first-arrival
probability instead of an integer number of coherent traversals.

Builds on M19, M29 · [Model and result](../science/README.md)

[Reproduce the checks](../verification/README.md) · [Project overview](../README.md)
