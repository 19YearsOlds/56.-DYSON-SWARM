"""
Radiation pressure and energy collection
"""
import numpy as np
from core.star import Star

class RadiationModel:
    """Radiation pressure and energy model"""

    def __init__(self, star: Star):
        self.star = star

    def pressure_force(self, position: np.ndarray, area: float) -> np.ndarray:
        """Radiation pressure force on satellite"""
        return self.star.radiation_pressure(position, area)
    
    def energy_flux(self, position: np.ndarray) -> float:
        """Energy flux at position"""
        return self.star.energy_flux(position)