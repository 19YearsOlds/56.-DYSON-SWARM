"""
Main entry point for Dyson Swarm simulation
"""
import time
import logging
from config import CONFIG
from logging_config import setup_logging
from simulation.engine import SimulationEngine
from visualization.renderer_2D import SwarmRenderer2D
from core.swarm import DysonSwarm
from core.star import Star

def main():
    """Run complete Dyson Swarm simulation"""

    logger = setup_logging()
    logger.info("Initializing Dyson Swarm simulation")

    star = Star(CONFIG.star_mass)
    swarm = DysonSwarm(star, CONFIG.n_stats)
    engine = SimulationEngine()

    if CONFIG.render_2d:
        renderer = SwarmRenderer2D(swarm)

    start_time = time.time()
    try:
        engine.run(CONFIG.n_steps)
    except KeyboardInterrupt:
        print("\nSimulation interrupted by user")

    if CONFIG.render_2D:
        renderer.static_plot('final_swarm.png')

    elapsed = time.time() - start_time
    print(f"Simulation completed in {elapsed:.1f} seconds")
    print(f"Average {CONFIG.n_steps/elapsed:.1f} steps/second")

if __name__ = "__main__"
    main()