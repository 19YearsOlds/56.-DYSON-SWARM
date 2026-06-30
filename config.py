### `config.py`
```python
"""
Configuration for Dyson Swarm simulation
"""

impot numpy as np
from typing import NamedTuple

class SimulationConfig(NamedTuple):
    """Main simulation parameters"""
    dt: float = 86400.0
    n_steps: int = 365 * 10
    n_stars: int = 5000
    star_mass: float = 1.989e30
    sat_mass: float = 1e6
    sat_radius: float = 100.0
    orbital_radius_min: float = 1.0
    orbital_radius_max: float = 1.5

    gravity: bool = True
    radiation_pressure: bool = True
    collisions: bool = True


    optimize_interval: int = 100
    ga_population: int = 50
    pso_particles: int = 50

    render_2d: bool = True
    render_3d: bool = False
    save_data: bool = True

CONFIG = SimulationConfig()