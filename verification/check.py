"""Integrate a wave packet from the prescribed hopping controls."""
import numpy as np
from scipy.integrate import solve_ivp

WIDTH = 12
CELLS = 36


def density(z):
    z = min(z, 1 - z)
    if z < 0:
        return 0.0
    if z < 0.25:
        return z**4
    return 0.25**4 + (z - 0.25) / 16 - (z - 0.25)**2 / 8


def mass(z):
    """Unnormalized integral from the left edge to z."""
    if z <= 0:
        return 0.0
    if z > 0.5:
        return 2 * mass(0.5) - mass(1 - z)
    if z <= 0.25:
        return z**5 / 5
    t = z - 0.25
    return 0.25**5 / 5 + t * 0.25**4 + t**2 / 32 - t**3 / 24


def interval(a, b):
    # Near the right edge use symmetry to avoid subtracting nearly equal totals.
    return mass(b) - mass(a) if a < 0.5 else mass(1 - a) - mass(1 - b)


def translated(t, speed):
    x = (np.arange(CELLS + 1) - speed * t) / WIDTH
    p = np.array([interval(a, b) for a, b in zip(x, x[1:])])
    amplitude = np.sqrt(np.maximum(p, 0) / mass(1))
    flux = np.array([density(z) for z in x[1:-1]]) * speed / (WIDTH * mass(1))
    denominator = 2 * amplitude[:-1] * amplitude[1:]
    hopping = np.divide(
        flux, denominator, out=np.zeros_like(flux), where=denominator > 1e-30
    )
    return amplitude, hopping


def integrate(speed):
    duration = (CELLS - WIDTH) / speed

    def derivative(t, state):
        _, h = translated(t, speed)
        return np.r_[0, h * state[:-1]] - np.r_[h * state[1:], 0]

    initial = translated(0, speed)[0]
    solution = solve_ivp(
        derivative, (0, duration), initial, rtol=1e-9, atol=1e-11, max_step=0.04
    )
    assert solution.success
    # Endpoint reference obtained by translating the initial state.
    expected = np.roll(initial, CELLS - WIDTH)
    error = np.linalg.norm(solution.y[:, -1] - expected)
    peak = max(
        np.max(translated(t, speed)[1]) for t in np.linspace(0, duration, 401)
    )
    print(f"Speed {speed}, peak {peak:.8f}, final error {error:.3g}")
    assert error < 1e-5
    return peak


if __name__ == "__main__":
    assert integrate(1.7) < 1
    assert integrate(2.0) > 1.11
