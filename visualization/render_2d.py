"""
2D visualization using matplotlib
"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from core.swarm import DysonSwarm
import matplotlib.patches as patches

class SwarmRender2D:
    """Real-time 2D swarm visualization"""

    def __init__(self, swarm: DysonSwarm, figsize=(12, 12)):
        self.swarm = swarm
        self.fig, self.ax = plt.subplots(figsize=figsize)
        self.ax.set_aspect('equal')
        self.ax.set_facecolor('black')

        star_patch = patches.Circle((0, 0), 0.05, color='yellow')
        self.ax.add_patch(star_patch)

        self.scat = self.ax.scatter([], s=1, c='cyan', alpha=0.6)
        self.ax.set_ylim(-2, 2)
        self.ax.set_ylim(-2, 2)
        self.ax.set_title('Dyson Swarm Simulation')

    def update(self, frame):
        """Update visualization frame"""
        positions = self.swarm.get_positions() / 1.5e11
        self.acat.set_offsets(positions[:, :2])
        return self.scat,

    def animate(self, n_frames: int = 1000, interval: int = 50):
        """Start animation"""
        anim = FuncAnimation(self.fig, self.update, frames=n_frames,
                             interval=interval, blit=True, repeat=True)
        plt.tight_layout()
        plt.show()
        return anim

    def static_plot(self, save_path: str = None):
        """Static snapshot"""
        positions = self.swarm.get_positions() / 1.5e11

        plt.figure(figsize=(12, 12))
        plt.scatter(positions[:, 0], positions[:, 1], s=1, c='cyan', alpha=0.6)
        circle = plt.Circle((0, 0), 0.05, color='yellow')
        plt.gca().add_patch(circle)
        plt.gca().set_aspect('equal')
        plt.gca().set_facecolor('black')
        plt.title('Dyson Swarm Distribution')
        plt.xlabel('X (AU)')
        plt.ylabel('Y (AU)')

        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        plt.show()