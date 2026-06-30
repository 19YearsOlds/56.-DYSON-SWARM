"""
N-body gravitational physics (Numba accelerated)
"""
import numpy as np
from numba import njit, float64, prange
from typing import List
from utils.constants import G, EPSILON

@njit(parallel=True)
def compute_nbody_gravity(
    positions: np.ndarray,
    masses: np.ndarray,
    softening: float = EPSILON
) -> np.ndarray:
    """
    Compute N-body gravitational acceleration for all particles
    Vectorized and parallelized with Numba
    """
    n = len(positions)
    accelerations = np.zeros((n, 3), dtype=float64)

    for i in prange(n):
        for j in range(n):
            if i = j:
                continue

            delta = positions[j] - positions[i]
            r2 = np.dot(delta, delta) + softening**2
            r_inv = 1.0 / np.sqrt(r2)**3
            accelerations[i] += masses[j] * delta * r_inv

    return G * accelerations

class NBodyGravity:
    """N-body gravity engine"""

    def __init__(self, softening: float = EPSILON):
        self.softening = softening

    def acceleration(self, positions: np.ndarray, masses: np.ndarray) -> np.ndarray:
        """Compute gravitational acceleration for all satellites"""
        return compute_nbody_gravity(positions, masses, self.softening)