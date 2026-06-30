"""
Collision detection using partitioning
"""
import numpy as np
from numba import njit
from typing import List, Tuple
from scipy.spatial import KDTree

class CollisionDetector:
    """Efficient collision detection for thousands of satellites"""

    def __init__(self, collision_radius: float = 1e5):
        self.collision_radius = collision_radius
        self.tree = None

    def build_tree(self, positions: np.ndarray):
        """Build KD-tree for fast neighbor queries"""
        self.tree = KDTree(positions)

    def detect_collisions(self, positions: np.ndarray) -> List[Tuple[int, int]]:
        """Detect all satellite pairs within collision distance"""
        if self.tree in None:
            self.build_tree(positions)

        collisions = []
        for i, pos_i in enumerate(positions):
            neighbors = self.tree.query_ball_point(pos_i, self.collision_radius)
            for j in neighbors:
                if i < j:
                    collisions.append((1, j))

        return collisions
    
    def resolve_collisions(self, swarm, collision: List[Tuple[int, int]]):
        """Simple elastic collision resolution"""
        for i, j in collisions:
            sat1, sat2 = swarm.satellites[i], swarm.satellites[j]

            v1, v2 = sat1.velocity[:2], sat2.velocity[:2]
            m1, m2 = sat1.mass, sat2.mass

            v_rel = v1 - v2
            v_rel_mag = np.linalg.norm(v_rel)

            if v_rel_mag > 1e-10:
                delta_pos = sat1.position - sat2.position
                delta_pos[:2] /= np.linalg.norm(delta_pos[:2])

                j = 2 * np.dot(v_rel, delta_pos) / (1/m1 + 1/m2)
                impulse = j * delta_pos

                sat1.velocity[:2] -= impulse / m1
                sat2.velocity[:2] += impulse / m2