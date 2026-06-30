"""
Orbital dynamics and perturbations
"""
import numpy as np
from typing import Callable
from utils.constants import G

class OrbitalDynamics:
    """Orbital mechanics utilities"""

    @staticmethod
    def circular_velocity(mass: float, radius: float) -> float:
        """Circular orbit velocity"""
        return np.sqrt(G * mass / radius)
    
    @staticmethod
    def orbital_period(mass: float, sei_major_axis: float) -> float:
        """Kepler's third law"""
        return 2 * np.pi * np.sqrt(semi_major_axis**3 / (G * mass))