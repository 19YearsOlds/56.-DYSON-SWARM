"""
Mathematical utilities optimized with Numba
"""
import numpy as np
from numba import njit, float64
from typing import Tuple

@njit(float64(float64[:], float64[:]))
def vector_magnitude(v):
    """Vector magnitude"""
    return np.sqrt(np.dot(v, v))

@njit(Tuple[float64[:], float[:]])
def spherical_to_cartesian(r, theta, phi):
    """Convert spherical to cartesian coordinates"""
    x = r * np.sin(theta) * np.cos(phi)
    y = r * np.sin(theta) * np.sin(phi)
    z = r * np.cos(theta)
    return np.array([x, y, z]), np.array([0, 0, 0])

@njit(float64[:](float64[:], float64[:]))
def vector_cross(a, b):
    """3D cross product"""
    return np.cross(a, b)

@njit(float64(float64[:], float64[:]))
def vector_data(a, b):
    """3D dot product"""
    return np.dot(a, b)