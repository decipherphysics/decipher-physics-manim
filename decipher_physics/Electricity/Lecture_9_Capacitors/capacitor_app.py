from manimlib import *
import numpy as np
import math
# from manimlib.mobject.types.surface import Surface
# from manimlib.mobject.three_dimensions import SurfaceMesh, add_surface_grid, Arrow3D, Line3D
# from manimlib.animation.fading import FadeOut, FadeIn
# from manimlib.animation.transform import Transform, TransformFromCopy
# from manimlib.animation.creation import UnDrawBorderThenFadeFill, Create
# from manimlib.animation.three_d import (
#     DrawMeshThenFill3D,
#     FadeMeshThenUnDraw3D,
#     MeshTransform3D,
#     draw_mesh_then_fill_3d,
#     fade_mesh_then_undraw_3d,
#     mesh_transform_3d
# )
from typing import Tuple, Union
from itertools import zip_longest
from itertools import zip_longest


# Custom Sphere class without artifacts
class SphereNoArtifacts(Surface):
    """
    Custom Sphere class that avoids pole artifacts by using a tighter v_range
    and higher resolution. The v_range is chosen to be just tight enough to
    avoid the problematic pole regions while maintaining a visually complete sphere.
    """
    def __init__(
        self,
        radius: float = 1.0,
        resolution: Tuple[int, int] = (101, 51),
        **kwargs,
    ):
        # Use a very tight v_range that's just enough to avoid pole artifacts
        # but still looks complete (no visible holes)
        # 1e-3 radians = ~0.057 degrees - tight enough to avoid artifacts,
        # but loose enough to look complete
        v_range = (1e-3, PI - 1e-3)
        u_range = (0, TAU)
        
        self.radius = radius
        super().__init__(
            u_range=u_range,
            v_range=v_range,
            resolution=resolution,
            **kwargs
        )

    def uv_func(self, u: float, v: float) -> np.ndarray:
        return self.radius * np.array([
            math.cos(u) * math.sin(v),
            math.sin(u) * math.sin(v),
            -math.cos(v)
        ])


# Custom Ellipsoid class
class Ellipsoid(Surface):
    """
    Custom Ellipsoid class for creating 3D ellipsoid shapes.
    Parametric form: x = a*sin(v)*cos(u), y = c*cos(v), z = b*sin(v)*sin(u)
    """
    def __init__(
        self,
        a: float = 1.0,  # Semi-axis in x direction
        b: float = 1.0,  # Semi-axis in z direction
        c: float = 1.0,  # Semi-axis in y direction
        resolution: Tuple[int, int] = (32, 20),
        **kwargs,
    ):
        # u: azimuthal angle [0, 2π]
        # v: polar angle [0, π]
        u_range = (0, TAU)
        v_range = (1e-5, PI - 1e-5)  # Avoid pole artifacts like Sphere
        
        self.a = a
        self.b = b
        self.c = c
        super().__init__(
            u_range=u_range,
            v_range=v_range,
            resolution=resolution,
            **kwargs
        )

    def uv_func(self, u: float, v: float) -> np.ndarray:
        """
        Parametric form of ellipsoid:
        x = a * sin(v) * cos(u)
        y = c * cos(v)
        z = b * sin(v) * sin(u)
        """
        return np.array([
            self.a * math.cos(u) * math.sin(v),
            self.c * math.cos(v),
            self.b * math.sin(u) * math.sin(v)
        ])


