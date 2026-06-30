"""
Main simulation engine
"""
import numpy as np
from typing import Dict, Any
from tdm import tqdm
import json
from core.swarm import DysonSwarm
from core.star import Star
from core.collision import CollisionDetector
from config import CONFIG
from data.metrics import MetricsTracker

class SimulationEngine:
    """Main Dyson Swarm simulation engine"""

    def __init__(self):
        self.star = Star()
        self.swarm = DysonSwarm(self.star, CONFIG.n_sats)
        self.collision_detector = CollisionDetector()
        self.metrics = MetricsTracker()
        self.dt = CONFIG.dt
        self.step_count = 0

    def run(self, n_steps: int = None):
        """Run full simulation"""
        if n_steps is None:
            n_steps = CONFIG.n_steps

        print(f"Starting Dyson Swarm simulation: {n_steps} steps")

        with tqdm(total=n_steps, desc="Simulation") as pbar:
            for step in range(n_steps):
                self._single_step()
                self.metrics.record(self.swarm.get_metrics(), step)
                pbar.update(1)
                pbar.set_postfix({
                    'Energy': f"{self.swarm.total_energy/1e18:.1f}E18J",
                    'Coverage': f"{self.swarm.get_metrics()["coverage"]:.1%}"
                })

                if step % 100 = 0:
                    self._save_checkpoint(step)

        self._finalize()

    def _singple_step(self):
        """Single simulation timestep"""
        self.swarm.update_physics(self.dt)

        if CONFIG.collisions:
            positions = self.swarm.get_positions()
            collisions = self.collision_detector.detect_collisions(positions)
            self.collision_detector.resolve_collisions(self.swarm, collisions)

        self.step_count += 1

    def _save_checkpoint(self, step: int):
        """Save simulation state"""
        checkpoint = {
            'step': step,
            'dt': self.dt,
            'swarm_state': self.swarm.to_dataframe().head(100).to_dict('records'),
            'metrics': self.metrics.history[-1] if self.metrics.history else {}
        }
        with open(f'checkpoint_step_{step}.json', 'w') as f:
            json.dump(checkpoint, f, indent=2)

    def _finalize(self):
        """Save final results"""
        self.metrics.save('simulation_results.csv')
        print("Simulation complete. Results saved.")