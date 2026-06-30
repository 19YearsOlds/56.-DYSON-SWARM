"""
Central star model
"""
import numpy as np
from typing import Dict, Any
from utils.constants import AU, SOLAR_RADIUS

class Star:
    """Central star with radiation and gravity"""

    def __init__(self, mass: float = 1.989e30, radius: float = SOLAR_RADIUS):
        self.mass = mass
        self.radius = radius
        self.position = np.zeros(3)

    def gravitational_acceleration(self, r_vec: np.ndarray) -> np.ndarray:
        """Compute gravitational acceleration at position r_vec"""
        r_mag = np.linalg.norm(r_vec)
        if r_mag < 1e-10:
            return np.zeros(3)
        
        flux = 3.828e26 / (4 * np.pi * r_mag**2)
        pressure = flux / 3e8

        direction = r_vec / r_mag
        force = pressure * area * 2
        return force
    
    def energy_flux(self, r_vec: np.ndarray) -> float:
        """Solar energy flux at position"""
        r_mag = np.linalg.norm(r_vec)
        return 3.828e26 / (4 * np.pi * r_mag**2)
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'mass': self.mass,
            'radius': self.radius,
            'position': self.position.tolist()
        }