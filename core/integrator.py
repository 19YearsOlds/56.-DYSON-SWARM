"""
High-performance symplectic integrator
"""
import numpy as np
from numba import njit, float64
from typing import Callable, Tuple
from utils.constants import G

@njit
def leapfrog_step(
    pos: np.ndarray,
    vel: np.ndarray,
    accel_func: Callable,
    dt: float
) -> Tuple[np.ndarray, np.ndarray]:
    """
    Leapfrog (Verlet) iintegrator step
    Numerically stable for orbital mechanics
    """

    vel_half = vel + 0.5 * accel_func(pos) * dt

    new_pos = pos + vel_half * dt

    new_vel = vel_half + 0.5 * accel_func(new_pos) * dt

    return new_pos, new_vel

class LeapfrogIntegrator:
    """Symplectic integrator wrapper"""

    def __init__(self, acceleration_func: Callable):
        self.accel_func = acceleration_func

    def step(self, pos: np.ndarray, vel: np.ndarray, dt: float) ->Tuple[np.ndarray, np.ndarray]:
        """Single integration step"""
        return leapfrog_step(pos, vel, self.accel_func, dt)