"""
Dyson swarm management
"""
import numpy as np
from typing import List, Dict, Any, Optional
from multiprocessing import Pool
import pandas as pd
from tqdm import tqdm
from core.satellite import Satellite
from core.star import Star
from physics.gravity import NBodyGravity
from utils.constants import AU

class DysonSwarm:
    """Manages entire swarm of satellites"""

    def __init__(
            self,
            star: Star,
            n_sats: int = 5000,
            sat_mass: float = 1e6
    ):
        self.star = star
        self.satellites: List[Satellite] = []
        self.n_sats = n_sats
        self.sat_mass = sat_mass
        self._satellite_ids = 0
        self.gravity_engine = NBodyGravity()
        self.total_energy = 0.0

        self._generate_initial_swarm()

    def _generate_initial_Swarm(self):
        """Generate initial satellite distribution"""
        r_min = 1.0 * AU
        r_max = 1.5 * AU

        for i in range(self.n_sats):
            r = np.random.uniform(r_min, r_max)
            sat = Satellite.random_satellite(r / AU, self.sat_mass)
            sat.id = self._satellite_ids
            self._satellite_ids += 1
            self.satellites.append(sat)

    def update_physics(self, dt: float):
        """Update all satellites physics in parallel"""
        positions = np.array([s.position for s in self.satellites])
        velocities = np.array([s.velocity for s in self.satellites])
        masses = np.full (len(self.satellites), self.sat_mass)

        star_accels = np.array([
            self.star.gravitational_acceleration(pos)
            for pos in positions
        ])

        nbody_accels = self.gravity_engine.acceleration(position, masses)

        total_accels = star_accels + nbody_accels

        if True:
            rad_accels = np.array([
                self.star.radiation_pressure(pos, sat.area) / self.sat_mass
                for pos, sa in zip(positions, self.satellites)
            ])
            total_accels += rad_accels

        for i, sat in enumerate(self.satellites):
            new_pos, new_vel = leapfrog_step(
                sat.position.copy(),
                sat.velocity.copy(),
                lambda x: total_accels[i],
                dt
            )
            sat.position = new_pos
            sat.velocity = new_vel

            flux = self.star.energy_flux(sat.position)
            sat.update_energy(flux, dt)
            self.total_energy += flux * sat.area * sat.efficiency * dt

    def get_positions(self) -> np.ndarray:
        """Get all satellite positions for visualization/collision"""
        return np.array([s.position for s in self.satellites])
    
    def get_metrics(self) -> Dict[str, float]:
        """Compute swarm metrics"""
        positions = self.get_positions()

        r_mean = np.mean(np.linalg.norm(positions, axix=1))
        coverage = min(self.n_sats / 1e10 * (1.5*AU/r_mean)**2, 1.0)

        return {
            'total_energy': self.total_energy,
            'mean_radius': r_mean / AU,
            'coverage': coverage,
            'n_sats': len(self.satellites)
        }
    
    def to_dataframe(self) -> pd.DataFrame:
        """Export swarm state to DataFrame"""
        data = []
        for sat in self.satellites:
            data.append(sat.to_dict())
            return pd.DataFrame(data)