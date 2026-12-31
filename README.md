# Quantum transfer staircase

**What happens when a channel can hold only part of an excitation?**

**The transfer time jumps by whole traversal times.** A chain of $`n`$ links can deliver
probability $`q`$ while keeping the total interior probability at most $`p`$ at every
instant. The least time is

```math
T_n(p,q)=\left\lceil\frac q p\right\rceil\frac n2+O_{p,q}(n^{1/3}).
```

At perfect transfer, a cap of one half costs two traversals. A cap of 0.49 costs three.
The constants are for fixed positive $`p,q\le1`$. The theorem leaves the finite-size
transition for a varying cap open.

The Hamiltonian can vary in time. Its nearest-neighbor hopping magnitudes are at most
one. The single excitation evolves coherently, without measurements, and the cap applies
to the sum over the entire interior.

## Why does the last fraction cost a full crossing?

In any interval just shorter than one traversal the sender can have an arbitrarily small
influence on the receiver. The receiver can gain at most the mass already in the channel,
up to this small error. Compact pulses with smooth edges attain the resulting integer
bound.

## What if the chain is one-way and lossy?

[Directed-Quantum-Transfer-Front](https://github.com/GoGoKo699/Directed-Quantum-Transfer-Front)
gives the arrival profile of a passive directed chain. Applying the interior
cap at an intermediate time shows that the cap multiplies that entire first
profile. At a deadline where one half could arrive without the cap, a cap of one
half reduces the optimal arrival probability to one quarter in the long-chain limit.

[The directed model and weighted proof](science/directed.md)

## Read the argument

- [Model, main result and example](science/README.md)
- [Why a fractional last portion costs a full crossing](science/cone.md)
- [Compact translating packets and exact endpoint control](science/packet.md)
- [Learning map and guided reading](learning/README.md)
- [Related results and bibliography](references/README.md)
- [Question index](llms.txt)

## Reproduce the checks

Integrate a controlled wave packet and check the hopping cap and final shape. Run these
commands from the project root with Python 3.12.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/check.py
```

See the [verification guide](verification/README.md) for the comparison and its limits.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
