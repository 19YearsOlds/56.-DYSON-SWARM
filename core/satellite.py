"""
Dyson swarm satelite model
"""

import numpy as np
from typing import Dict, Any, Tuple
from utils.constants import COLLISION_RADIUS

class Satellite:
    """Individual Dyson swarm satellite"""

    def __init__(
            self,
            position: np.ndarray,
            velocity: np.ndarray,
            mass: float = 1e6,
            radius: float = 100.0,
            efficiency: float = 0.3
    ):
        self.position = np.array(position, dtype=np.float64)
        self.velocity = np.array(velocity, dtype=np.float64)
        self.mass = mass
        self.radius= radius
        self.area = np.pi * radius**2
        self.efficiency = efficiency
        self.energy_harvested = 0.0
        self.id = None

    def update_energy(self, flux: float, dt: float):
        """Update energy harvested from star"""
        power = flux * self.area * self.efficiency
        self.energy_harvested += power * dt

    def get_collision_radius(self) -> float:
        """Collision detection radius"""
        return self.radius + COLLISION_RADIUS
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'id': self.id,
            'position': self.position.tolist(),
            'velocity': self.velocity.tolist(),
            'mass': self.mass,
            'radius': self.radius,
            'energy_harvested': self.energy_harvested
        }
    
    @classmethod
    def random_satellite(cls, orbital_radius: float, sat_mass: float = 1e6) -> 'Satellite':
        """Generate random satellite in circular orbit"""
        theta = np.random.uniform(0, 2*np.pi)
        phi = np.random.uniform(0, np.pi)

        pos = np.array([
            orbital_radius * np.sin(theta) * np.cos(phi),
            orbital_radius * np.sin(theta) * np.sin(phi),
            orbital_radius * np.cos(theta)
        ]) * 1.496e11

        v_mag = np.sqrt(1.327e20 / orbital_radius * 1.496e11)
        vel = np.array([0, 0, v_mag])

        return cls(pos, vel, sat_mass)