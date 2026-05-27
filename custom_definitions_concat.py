# Auto-generated (do not hand-edit)
# 1) New top-level defs/classes in manim/manimlib vs manim2/manimlib
# 2) Module-level helper defs in video scripts (outside Scene classes)

"""
This file is an extraction artifact for publishing your custom helpers.

It concatenates:
- Only newly-added top-level defs/classes in your Manim fork (relative to the baseline copy)
- All module-level function definitions in your video scripts (helper functions outside Scene classes)

Ordering is deterministic: by file path, then by line number.
"""

# =========================================
# Part 1: Manim fork additions
# =========================================


# ===== manimlib/animation/creation.py =====
class UnDrawBorderThenFadeFill(Animation):
    def __init__(
        self,
        vmobject: VMobject,
        run_time: float = 1.0,
        rate_func=double_smooth,
        stroke_width: float = 2.0,
        stroke_color: ManimColor = None,
        **kwargs
    ):
        assert isinstance(vmobject, VMobject)
        self.stroke_width = stroke_width
        self.stroke_color = stroke_color
        self.sm_to_index = {hash(sm): 0 for sm in vmobject.get_family()}
        super().__init__(
            vmobject,
            run_time=run_time,
            rate_func=rate_func,
            **kwargs
        )
        self.mobject = vmobject

    def begin(self):
        self.mobject.set_animating_status(True)
        self.starting = self.mobject.copy()
        self.outline = self.get_outline()
        super().begin()

    def finish(self):
        super().finish()
        self.mobject.set_opacity(0)

    def get_outline(self):
        outline = self.mobject.copy()
        outline.set_fill(opacity=0)
        for sm in outline.family_members_with_points():
            sm.set_stroke(
                color=self.stroke_color or sm.get_stroke_color(),
                width=self.stroke_width,
                behind=self.mobject.stroke_behind,
            )
        return outline

    def get_all_mobjects(self):
        return [*super().get_all_mobjects(), self.outline]

    def interpolate_submobject(self, submob, start, outline, alpha):
        index, subalpha = integer_interpolate(0, 2, alpha)
        num_points = len(submob.get_points())

        if num_points == 0:
            return

        if index == 0:
            # Phase 1: Fade out fill
            submob.set_fill(
                color=start.get_fill_color(),
                opacity=(1 - subalpha) * start.get_fill_opacity()
            )
            submob.set_stroke(
                color=outline.get_stroke_color(),
                width=self.stroke_width,
                opacity=1.0
            )

        elif index == 1:
            # Phase 2: Un-draw stroke (border)
            if self.sm_to_index[hash(submob)] == 0:
                submob.set_data(outline.data)
                self.sm_to_index[hash(submob)] = 1

            submob.set_fill(opacity=0)
            submob.pointwise_become_partial(outline, subalpha, 1)
class FadeInByLetter(Animation):
    def __init__(
        self,
        group: Mobject,
        lag_ratio: float = 0.1,
        rate_func: Callable[[float], float] = smooth,
        **kwargs
    ):
        self.all_submobs = list(group.submobjects)
        super().__init__(
            group,
            lag_ratio=lag_ratio,
            rate_func=rate_func,
            **kwargs
        )
        for submob in self.all_submobs:
            submob.set_opacity(0)

    def interpolate_mobject(self, alpha: float) -> None:
        n = len(self.all_submobs)
        if n == 0:
            return

        # Each submob’s fade starts at i * lag and lasts duration = 1.0
        # The last fade should finish at alpha = 1.0
        total_duration = 1.0 + (n - 1) * self.lag_ratio

        for i, submob in enumerate(self.all_submobs):
            # Start and end time (normalized to 0–1 range of alpha)
            start_time = (i * self.lag_ratio) / total_duration
            end_time = (i * self.lag_ratio + 1.0) / total_duration

            local_alpha = np.clip((alpha - start_time) / (end_time - start_time), 0, 1)
            submob.set_opacity(self.rate_func(local_alpha))
class FadeOutByLetter(Animation):
    def __init__(
        self,
        group: Mobject,
        lag_ratio: float = 0.1,
        rate_func: Callable[[float], float] = smooth,
        **kwargs
    ):
        self.all_submobs = list(group.submobjects)
        super().__init__(
            group,
            lag_ratio=lag_ratio,
            rate_func=rate_func,
            **kwargs
        )
        # Ensure all start fully visible
        for submob in self.all_submobs:
            submob.set_opacity(1)

    def interpolate_mobject(self, alpha: float) -> None:
        n = len(self.all_submobs)
        if n == 0:
            return

        total_duration = 1.0 + (n - 1) * self.lag_ratio

        for i, submob in enumerate(self.all_submobs):
            start_time = (i * self.lag_ratio) / total_duration
            end_time = (i * self.lag_ratio + 1.0) / total_duration

            local_alpha = np.clip((alpha - start_time) / (end_time - start_time), 0, 1)
            submob.set_opacity(1 - self.rate_func(local_alpha))
class RefocusFlash(Animation):
    def __init__(
        self,
        mobject: Mobject,
        lag_ratio: float = 0.07,  # Slightly faster
        fade_width: float = 0.8,  # How much of the symbol's duration is spent fading
        rate_func: Callable[[float], float] = smooth,
        **kwargs
    ):
        self.all_submobs = list(mobject.submobjects)
        self.fade_width = fade_width
        super().__init__(
            mobject,
            lag_ratio=lag_ratio,
            rate_func=rate_func,
            **kwargs
        )
        # Ensure all are fully visible at the start
        for submob in self.all_submobs:
            submob.set_opacity(1)

    def interpolate_mobject(self, alpha: float) -> None:
        n = len(self.all_submobs)
        if n == 0:
            return

        # Better full span calculation so last symbol finishes fully
        full_span = (n - 1) * self.lag_ratio + 1

        for i, submob in enumerate(self.all_submobs):
            # Start time for this submob
            start = i * self.lag_ratio / full_span
            # Shorter fade window
            end = start + self.fade_width / full_span

            local_alpha = np.clip((alpha - start) / (end - start), 0, 1)

            # Smooth fade-out then fade-in
            if local_alpha < 0.5:
                opacity = 1 - 2 * local_alpha
            else:
                opacity = 2 * (local_alpha - 0.5)

            submob.set_opacity(self.rate_func(opacity))
class ColorInByLetter(Animation):
    def __init__(
        self,
        mobject: Mobject,
        target_color: str | np.ndarray = YELLOW,
        target_indices: list[int] | None = None,
        lag_ratio: float = 0.1,
        rate_func: Callable[[float], float] = smooth,
        **kwargs
    ):
        self.all_submobs = list(mobject.submobjects)
        self.target_color = target_color
        self.lag_ratio = lag_ratio
        self.rate_func = rate_func

        # Limit animation to selected indices if given
        if target_indices is not None:
            self.target_indices = target_indices
        else:
            self.target_indices = list(range(len(self.all_submobs)))

        # Record original colors
        self.original_colors = [submob.get_color() for submob in self.all_submobs]

        super().__init__(
            mobject,
            lag_ratio=lag_ratio,
            rate_func=rate_func,
            **kwargs
        )

    def interpolate_mobject(self, alpha: float) -> None:
        n = len(self.target_indices)
        if n == 0:
            return

        # Adjust full span so the last letter finishes exactly at alpha=1
        full_span = (n - 1) * self.lag_ratio + 1

        for j, idx in enumerate(self.target_indices):
            if idx >= len(self.all_submobs):
                continue
            submob = self.all_submobs[idx]
            start = j * self.lag_ratio / full_span
            end = start + 1 / full_span

            local_alpha = np.clip((alpha - start) / (end - start), 0, 1)
            color_alpha = self.rate_func(local_alpha)

            submob.set_color(interpolate_color(
                self.original_colors[idx],
                self.target_color,
                color_alpha
            ))
class GlitchIn(Animation):
    def __init__(
        self,
        vmobject: VMobject,
        scene=None,
        glitch_duration: float = 0.25,
        n_slices: int = 10,
        max_shift: float = 0.05,
        flicker: bool = True,
        **kwargs
    ):
        self.n_slices = n_slices
        self.max_shift = max_shift
        self.flicker = flicker
        self.original_color = vmobject.get_color()
        self.scene = scene
        super().__init__(vmobject, run_time=glitch_duration, **kwargs)

    def begin(self):
        if self.scene is None:
            raise Exception("Scene is not set. Please pass `scene=...` when creating GlitchIn.")
        self.original = self.mobject.copy()
        self.starting_mobject = self.mobject.copy()
        self.slices = self.create_slices(self.original)
        self.added_mobs = VGroup(*self.slices)
        self.mobject.set_opacity(0)
        self.scene.add(self.added_mobs)

    def create_slices(self, vmobject):
        slices = []
        for _ in range(self.n_slices):
            sl = vmobject.copy()
            sl.scale(1 + 0.01 * (np.random.rand() - 0.5), about_edge=ORIGIN)
            sl.shift(UP * (np.random.rand() - 0.5) * 0.05)
            slices.append(sl)
        return slices

    def interpolate(self, alpha):
        color_choices = [BLUE_E, TEAL_D, PURPLE_D, PINK, LIGHT_PINK, RED_D, GREEN_E]

        for sl in self.slices:
            if alpha < 0.8:
                shift = self.max_shift * (np.random.rand() - 0.5)
                sl.shift(RIGHT * shift)

                if self.flicker:
                    sl.set_opacity(0.4 + 0.4 * np.random.rand())
                else:
                    sl.set_opacity(1 - alpha)

                sl.set_color(np.random.choice(color_choices))
            else:
                # Fade out glitch slices completely to avoid visual clash
                sl.set_opacity(0)
                # Optional: reset position
                sl.move_to(self.original.get_center())
                # No need to recolor slices here anymore — they’re invisible

        # Ensure mobject starts appearing at the end
        if alpha > 0.8:
            self.mobject.set_opacity((alpha - 0.8) / 0.2)
            self.mobject.set_color(self.original_color)

    def finish(self):
        self.scene.remove(self.added_mobs)
        self.mobject.set_opacity(1)
        self.mobject.set_color(self.original_color)  # Final hard reset
        super().finish()
class GlitchOut(Animation):
    def __init__(
        self,
        vmobject: VMobject,
        scene=None,
        glitch_duration: float = 0.25,
        n_slices: int = 10,
        max_shift: float = 0.05,
        flicker: bool = True,
        **kwargs
    ):
        self.n_slices = n_slices
        self.max_shift = max_shift
        self.flicker = flicker
        self.original_color = vmobject.get_color()
        self.scene = scene
        super().__init__(vmobject, run_time=glitch_duration, **kwargs)

    def begin(self):
        if self.scene is None:
            raise Exception("Scene is not set. Please pass `scene=...` when creating GlitchOut.")
        
        self.original = self.mobject.copy()
        self.starting_mobject = self.mobject.copy()

        self.slices = self.create_slices(self.original)
        self.added_mobs = VGroup(*self.slices)

        # Hide original and add slices
        self.mobject.set_opacity(0)
        self.scene.add(self.added_mobs)

    def create_slices(self, vmobject):
        slices = []
        for _ in range(self.n_slices):
            sl = vmobject.copy()
            sl.scale(1 + 0.01 * (np.random.rand() - 0.5), about_edge=ORIGIN)
            sl.shift(UP * (np.random.rand() - 0.5) * 0.05)
            slices.append(sl)
        return slices

    def interpolate(self, alpha):
        color_choices = [BLUE_E, TEAL_D, PURPLE_D, PINK, LIGHT_PINK, RED_D, GREEN_E]
        for sl in self.slices:
            shift = self.max_shift * (np.random.rand() - 0.5)
            sl.shift(RIGHT * shift)

            if self.flicker:
                sl.set_opacity(1 - alpha * (0.4 + 0.4 * np.random.rand()))
            else:
                sl.set_opacity(1 - alpha)

            sl.set_color(np.random.choice(color_choices))

    def finish(self):
        self.scene.remove(self.added_mobs)
        self.mobject.set_opacity(0)  # Remain hidden
        super().finish()


# ===== manimlib/animation/indication.py =====
def create_haze_around_mobject(
    mobject: Mobject,
    haze_color: ManimColor = YELLOW,
    haze_radius: float = 0.5,
    num_layers: int = 20,
    max_opacity: float = 0.3,
    center: np.ndarray | None = None
) -> Group:
    """
    Create a haze/glow effect around the edges of any mobject.
    Creates concentric outlines that extend outward from the mobject's boundary.
    
    Parameters:
    -----------
    mobject : Mobject
        The mobject to create haze around
    haze_color : ManimColor, default=YELLOW
        Color of the haze
    haze_radius : float, default=0.5
        Distance the haze extends outward from the mobject (in Manim units)
    num_layers : int, default=20
        Number of layers in the haze (more = smoother but slower)
    max_opacity : float, default=0.3
        Maximum opacity of the haze (0-1)
    center : np.ndarray, optional
        Center point for the haze. If None, uses mobject.get_center()
    
    Returns:
    --------
    Group
        A group of haze layers that can be added to the scene
    """
    if center is None:
        center = mobject.get_center()
    
    # Get mobject dimensions
    width = mobject.get_width()
    height = mobject.get_height()
    max_dim = max(width, height, 0.1)  # Avoid division by zero
    
    # Calculate scale factors for haze layers
    # Each layer extends outward by a fraction of haze_radius
    base_scale = 1.0
    max_scale = 1.0 + (2 * haze_radius / max_dim)
    
    # Use Group instead of VGroup to support Groups containing ImageMobjects
    haze_layers = Group()
    
    # Check if mobject is a VMobject (has stroke/fill capabilities)
    is_vmobject = isinstance(mobject, VMobject)
    
    for i in range(num_layers):
        t = i / (num_layers - 1) if num_layers > 1 else 0  # 0 to 1
        
        # Scale factor: increases from base_scale to max_scale
        scale_factor = base_scale + t * (max_scale - base_scale)
        
        # Opacity: starts at max_opacity near the mobject, fades to 0 at outer edge
        # Use exponential decay for smooth fade
        opacity = max_opacity * (1 - t) ** 2  # Quadratic decay
        
        if is_vmobject:
            # For VMobjects: create stroke-only outline
            haze_layer = mobject.copy()
            haze_layer.scale(scale_factor, about_point=center)
            # Make it stroke-only (no fill)
            haze_layer.set_fill(opacity=0, recurse=True)
            haze_layer.set_stroke(
                color=haze_color,
                width=2.0,  # Thick stroke for visibility
                opacity=opacity,
                recurse=True
            )
        else:
            # For Groups/Images: create a Rectangle outline around bounding box
            # Get bounding box corners
            corners = mobject.get_corner(UL), mobject.get_corner(UR), \
                     mobject.get_corner(DL), mobject.get_corner(DR)
            # Calculate expanded bounding box
            expanded_width = width * scale_factor
            expanded_height = height * scale_factor
            haze_layer = Rectangle(
                width=expanded_width,
                height=expanded_height,
                stroke_color=haze_color,
                stroke_width=2.0,
                stroke_opacity=opacity,
                fill_opacity=0
            )
            haze_layer.move_to(center)
        
        # Ensure it's behind the original mobject
        original_z = mobject.z_index if hasattr(mobject, 'z_index') else 0
        haze_layer.set_z_index(original_z - 1 - i)
        
        # Preserve fix_in_frame if original has it
        if hasattr(mobject, 'is_fixed_in_frame') and mobject.is_fixed_in_frame:
            haze_layer.fix_in_frame()
        
        haze_layers.add(haze_layer)
    
    return haze_layers
class HazeAround(Succession):
    """
    Animation that fades in a yellow haze around a mobject, then fades it out.
    Similar to FlashAround but uses a haze/glow effect instead of a flash.
    
    Parameters:
    -----------
    mobject : Mobject
        The mobject to create haze around
    haze_color : ManimColor, default=YELLOW
        Color of the haze
    haze_radius : float, default=0.5
        Distance the haze extends outward from the mobject (in Manim units)
    num_layers : int, default=20
        Number of layers in the haze (more = smoother but slower)
    max_opacity : float, default=0.3
        Maximum opacity of the haze (0-1)
    run_time : float, default=1.0
        Total duration of the animation (fade in + fade out)
    fade_in_ratio : float, default=0.5
        Ratio of run_time spent fading in (0-1). Rest is spent fading out.
    remover : bool, default=True
        Whether to remove the haze from the scene after animation
    **kwargs
        Additional arguments passed to Succession
    """
    def __init__(
        self,
        mobject: Mobject,
        haze_color: ManimColor = YELLOW,
        haze_radius: float = 0.5,
        num_layers: int = 20,
        max_opacity: float = 0.3,
        run_time: float = 1.0,
        fade_in_ratio: float = 0.5,
        remover: bool = True,
        **kwargs
    ):
        # Create the haze layers
        self.haze = create_haze_around_mobject(
            mobject,
            haze_color=haze_color,
            haze_radius=haze_radius,
            num_layers=num_layers,
            max_opacity=max_opacity
        )
        
        # Calculate individual animation times
        fade_in_time = run_time * fade_in_ratio
        fade_out_time = run_time * (1 - fade_in_ratio)
        
        # Create the succession of fade in then fade out
        super().__init__(
            FadeIn(self.haze, run_time=fade_in_time),
            FadeOut(self.haze, run_time=fade_out_time),
            remover=remover,
            **kwargs
        )


# ===== manimlib/animation/three_d.py =====
class DrawMeshThenFill3D(Animation):
    """Draw mesh border progressively, then fade in filled surface."""
    def __init__(
        self,
        surface: Union[Surface, Group],
        run_time: float = 2.0,
        grid_resolution: Tuple[int, int] = (8, 8),
        grid_color: str = GREY_A,
        grid_stroke_width: float = 1.0,
        border_ratio: float = 0.5,
        **kwargs
    ):
        # Handle Prism/Cube/SGroup - these are Groups of surfaces
        if isinstance(surface, (Prism, Cube, SGroup)):
            # Extract all Surface objects from the group
            all_mobs = surface.get_family()
            self.surfaces = [mob for mob in all_mobs if isinstance(mob, Surface) and not isinstance(mob, (SGroup, Cube, Prism))]
            if len(self.surfaces) == 0:
                # Fallback: use the container itself if it's a Surface
                if isinstance(surface, Surface):
                    self.surfaces = [surface]
                else:
                    raise ValueError(f"{type(surface)} must contain at least one Surface object")
            self.container = surface
        elif isinstance(surface, Surface):
            self.surfaces = [surface]
            self.container = surface
        elif isinstance(surface, Group):
            all_mobs = surface.get_family()
            self.surfaces = [mob for mob in all_mobs if isinstance(mob, Surface) and not isinstance(mob, (SGroup, Cube, Prism))]
            if len(self.surfaces) == 0:
                raise ValueError("Group must contain at least one Surface object")
            self.container = surface
        else:
            raise TypeError(f"Expected Surface or Group, got {type(surface)}")
        
        self.grid_resolution = grid_resolution
        self.grid_color = grid_color
        self.grid_stroke_width = grid_stroke_width
        self.border_ratio = border_ratio
        
        # Create mesh grids
        self.mesh_grids = []
        for surf in self.surfaces:
            try:
                mesh_grid = add_surface_grid(
                    surf,
                    grid_resolution=grid_resolution,
                    grid_color=grid_color,
                    grid_opacity=1.0,
                    grid_stroke_width=grid_stroke_width,
                    normal_nudge=2e-2
                )
                self.mesh_grids.append(mesh_grid)
            except Exception as e:
                print(f"Warning: Could not create mesh for surface {surf}: {e}")
                continue
        
        if len(self.mesh_grids) == 1:
            self.mesh_grid = self.mesh_grids[0]
        else:
            self.mesh_grid = Group(*self.mesh_grids)
        
        combined = Group(self.container, self.mesh_grid)
        super().__init__(combined, run_time=run_time, **kwargs)
    
    def begin(self) -> None:
        # Get initial opacities safely - handle cases where get_opacity might fail
        self.surface_initial_opacities = []
        for surf in self.surfaces:
            try:
                opacity = surf.get_opacity()
                self.surface_initial_opacities.append(opacity)
            except (IndexError, AttributeError, KeyError):
                # If get_opacity fails, assume opacity is 1.0
                self.surface_initial_opacities.append(1.0)
        
        # Hide surfaces initially
        for surf in self.surfaces:
            try:
                surf.set_opacity(0)
            except:
                pass  # If set_opacity fails, continue
        try:
            self.container.set_opacity(0)
        except:
            pass  # If container opacity setting fails, continue
        
        # Collect mesh paths
        self.path_starts = []
        mesh_grids_to_process = [self.mesh_grid] if len(self.mesh_grids) == 1 else self.mesh_grids
        
        for mesh_grid in mesh_grids_to_process:
            all_paths = mesh_grid.get_family()
            for path in all_paths:
                if isinstance(path, VMobject) and not isinstance(path, (SurfaceMesh, Group, VGroup)):
                    if not any(p[0] is path for p in self.path_starts):
                        full_path = path.copy()
                        self.path_starts.append((path, full_path))
                        path.set_opacity(0)
                        try:
                            path.pointwise_become_partial(full_path, 0, 0)
                        except:
                            pass
        
        super().begin()
    
    def interpolate(self, alpha: float) -> None:
        alpha = self.rate_func(alpha)
        
        # CRITICAL: Always ensure surfaces are hidden and mesh paths have no fill
        for surf in self.surfaces:
            surf.set_opacity(0)
            if hasattr(surf, 'data') and 'rgba' in surf.data.dtype.names:
                surf.data['rgba'][:, 3] = 0
        self.container.set_opacity(0)
        if hasattr(self.container, 'data') and 'rgba' in self.container.data.dtype.names:
            self.container.data['rgba'][:, 3] = 0
        
        if alpha <= self.border_ratio:
            # Phase 1: Draw mesh border (like MeshTransform3D phase 1)
            border_alpha = alpha / self.border_ratio
            
            for path, full_path in self.path_starts:
                if isinstance(path, VMobject) and full_path is not None:
                    # CRITICAL: Ensure fill is always transparent
                    path.set_fill(opacity=0)
                    if hasattr(path, 'data') and 'fill_rgba' in path.data.dtype.names:
                        path.data['fill_rgba'][:, 3] = 0
                    
                    try:
                        path.pointwise_become_partial(full_path, 0, border_alpha)
                        path.set_opacity(1.0)
                    except:
                        path.set_opacity(border_alpha)
                else:
                    path.set_opacity(border_alpha)
        else:
            # Phase 2: Fade in surfaces with artistic easing, fade out mesh
            fill_alpha = (alpha - self.border_ratio) / (1.0 - self.border_ratio)
            
            # Artistic easing function: combines smooth acceleration with exponential curve
            # Creates a more dramatic, organic fade-in that feels more natural
            def artistic_ease(t: float) -> float:
                """Custom easing: starts gentle, accelerates smoothly, then eases out with slight overshoot."""
                # Use a combination: smooth for organic feel, with slight exponential boost
                # This creates a more dramatic reveal that feels more "alive"
                smooth_t = smooth(t)
                # Add a subtle exponential curve for more dramatic entrance
                exp_component = 1.0 - np.exp(-3.5 * t)  # Exponential that reaches ~0.97 at t=1
                # Blend: 70% smooth (organic), 30% exponential (dramatic)
                return 0.7 * smooth_t + 0.3 * exp_component
            
            artistic_alpha = artistic_ease(fill_alpha)
            
            # Fade in surfaces with artistic easing
            for surf, initial_opacity in zip(self.surfaces, self.surface_initial_opacities):
                surf.set_opacity(initial_opacity * artistic_alpha)
            
            # Fade out mesh - ensure no fill during fade
            mesh_fade = 1.0 - artistic_alpha
            for path, full_path in self.path_starts:
                # CRITICAL: Ensure fill is always transparent
                if isinstance(path, VMobject):
                    path.set_fill(opacity=0)
                    if hasattr(path, 'data') and 'fill_rgba' in path.data.dtype.names:
                        path.data['fill_rgba'][:, 3] = 0
                    # Keep path at full length while fading
                    if full_path is not None:
                        try:
                            path.pointwise_become_partial(full_path, 0, 1.0)
                        except:
                            pass
                path.set_opacity(mesh_fade)
    
    def clean_up_from_scene(self, scene: Scene) -> None:
        super().clean_up_from_scene(scene)
        try:
            scene.remove(self.mesh_grid)
        except:
            pass
class FadeMeshThenUnDraw3D(Animation):
    """Fade out filled surface, then progressively undraw mesh border. Exact reverse of DrawMeshThenFill3D."""
    def __init__(
        self,
        surface: Union[Surface, Group],
        run_time: float = 2.0,
        grid_resolution: Tuple[int, int] = (8, 8),
        grid_color: str = GREY_A,
        grid_stroke_width: float = 1.0,
        fade_ratio: float = 0.5,
        **kwargs
    ):
        # Handle Prism/Cube/SGroup - these are Groups of surfaces
        if isinstance(surface, (Prism, Cube, SGroup)):
            # Extract all Surface objects from the group
            all_mobs = surface.get_family()
            self.surfaces = [mob for mob in all_mobs if isinstance(mob, Surface) and not isinstance(mob, (SGroup, Cube, Prism))]
            if len(self.surfaces) == 0:
                # Fallback: use the container itself if it's a Surface
                if isinstance(surface, Surface):
                    self.surfaces = [surface]
                else:
                    raise ValueError(f"{type(surface)} must contain at least one Surface object")
            self.container = surface
        elif isinstance(surface, Surface):
            self.surfaces = [surface]
            self.container = surface
        elif isinstance(surface, Group):
            all_mobs = surface.get_family()
            self.surfaces = [mob for mob in all_mobs if isinstance(mob, Surface) and not isinstance(mob, (SGroup, Cube, Prism))]
            if len(self.surfaces) == 0:
                raise ValueError("Group must contain at least one Surface object")
            self.container = surface
        else:
            raise TypeError(f"Expected Surface or Group, got {type(surface)}")
        
        self.grid_resolution = grid_resolution
        self.grid_color = grid_color
        self.grid_stroke_width = grid_stroke_width
        self.fade_ratio = fade_ratio
        if 'remover' not in kwargs:
            kwargs['remover'] = True
        
        # Create mesh grids
        self.mesh_grids = []
        for surf in self.surfaces:
            try:
                mesh_grid = add_surface_grid(
                    surf,
                    grid_resolution=grid_resolution,
                    grid_color=grid_color,
                    grid_opacity=1.0,
                    grid_stroke_width=grid_stroke_width,
                    normal_nudge=2e-2
                )
                self.mesh_grids.append(mesh_grid)
            except Exception as e:
                print(f"Warning: Could not create mesh for surface {surf}: {e}")
                continue
        
        if len(self.mesh_grids) == 1:
            self.mesh_grid = self.mesh_grids[0]
        else:
            self.mesh_grid = Group(*self.mesh_grids)
        
        combined = Group(self.container, self.mesh_grid)
        super().__init__(combined, run_time=run_time, **kwargs)
    
    def begin(self) -> None:
        # Get initial opacities safely - handle cases where get_opacity might fail
        self.surface_initial_opacities = []
        for surf in self.surfaces:
            try:
                opacity = surf.get_opacity()
                self.surface_initial_opacities.append(opacity)
            except (IndexError, AttributeError, KeyError):
                # If get_opacity fails, assume opacity is 1.0
                self.surface_initial_opacities.append(1.0)
        
        # Surfaces start visible (will fade out), mesh starts invisible (will fade in then undraw)
        # Collect mesh paths
        self.path_starts = []
        mesh_grids_to_process = [self.mesh_grid] if len(self.mesh_grids) == 1 else self.mesh_grids
        
        for mesh_grid in mesh_grids_to_process:
            all_paths = mesh_grid.get_family()
            for path in all_paths:
                if isinstance(path, VMobject) and not isinstance(path, (SurfaceMesh, Group, VGroup)):
                    if not any(p[0] is path for p in self.path_starts):
                        full_path = path.copy()
                        self.path_starts.append((path, full_path))
                        path.set_opacity(0)
                        try:
                            path.pointwise_become_partial(full_path, 0, 0)
                        except:
                            pass
        
        super().begin()
    
    def interpolate(self, alpha: float) -> None:
        alpha = self.rate_func(alpha)
        
        if alpha <= self.fade_ratio:
            # Phase 1: Fade out surfaces, fade in mesh (reverse of DrawMeshThenFill3D phase 2)
            fade_alpha = alpha / self.fade_ratio
            # Use smooth function for more aesthetically pleasing fade
            smooth_fade_alpha = smooth(fade_alpha)
            
            # Fade out surfaces with smooth easing
            for surf, initial_opacity in zip(self.surfaces, self.surface_initial_opacities):
                surf.set_opacity(initial_opacity * (1.0 - smooth_fade_alpha))
            
            # Fade in mesh - ensure no fill during fade
            for path, full_path in self.path_starts:
                # CRITICAL: Ensure fill is always transparent
                if isinstance(path, VMobject):
                    path.set_fill(opacity=0)
                    if hasattr(path, 'data') and 'fill_rgba' in path.data.dtype.names:
                        path.data['fill_rgba'][:, 3] = 0
                    # Keep path at full length while fading
                    if full_path is not None:
                        try:
                            path.pointwise_become_partial(full_path, 0, 1.0)
                        except:
                            pass
                path.set_opacity(smooth_fade_alpha)
        else:
            # Phase 2: Undraw mesh (reverse of DrawMeshThenFill3D phase 1)
            undraw_alpha = (alpha - self.fade_ratio) / (1.0 - self.fade_ratio)
            border_alpha = 1.0 - undraw_alpha  # Goes from 1.0 to 0.0
            
            # Keep surfaces hidden
            for surf in self.surfaces:
                surf.set_opacity(0)
                if hasattr(surf, 'data') and 'rgba' in surf.data.dtype.names:
                    surf.data['rgba'][:, 3] = 0
            
            # Undraw mesh progressively
            for path, full_path in self.path_starts:
                if isinstance(path, VMobject) and full_path is not None:
                    # CRITICAL: Ensure fill is always transparent
                    path.set_fill(opacity=0)
                    if hasattr(path, 'data') and 'fill_rgba' in path.data.dtype.names:
                        path.data['fill_rgba'][:, 3] = 0
                    
                    try:
                        path.pointwise_become_partial(full_path, 0, border_alpha)
                        path.set_opacity(1.0)
                    except:
                        path.set_opacity(border_alpha)
                else:
                    path.set_opacity(border_alpha)
    
    def clean_up_from_scene(self, scene: Scene) -> None:
        super().clean_up_from_scene(scene)
        try:
            scene.remove(self.mesh_grid)
        except:
            pass
class MeshTransform3D(Animation):
    """
    Clean 3D transform with three phases:
    1. Phase 1: Fade out start surfaces, fade in start mesh
    2. Phase 2: Cross-fade meshes
    3. Phase 3: Fade out end mesh, fade in end surfaces
    """
    def __init__(
        self,
        start_mob: Mobject,
        end_mob: Mobject,
        run_time: float = 6.0,
        grid_resolution: Tuple[int, int] = (8, 8),
        grid_color: str = GREY_A,
        grid_stroke_width: float = 1.0,
        fade_out_ratio: float = 0.25,
        transform_ratio: float = 0.50,
        fade_in_ratio: float = 0.25,
        **kwargs
    ):
        self.start_mob = start_mob
        self.end_mob = end_mob.copy()
        self.grid_resolution = grid_resolution
        self.grid_color = grid_color
        self.grid_stroke_width = grid_stroke_width
        
        # Normalize ratios
        total_ratio = fade_out_ratio + transform_ratio + fade_in_ratio
        self.phase1_end = fade_out_ratio / total_ratio
        self.phase2_end = (fade_out_ratio + transform_ratio) / total_ratio
        
        # Extract surfaces
        if isinstance(start_mob, Surface):
            self.start_surfaces = [start_mob]
        elif isinstance(start_mob, Group):
            self.start_surfaces = [mob for mob in start_mob.get_family() if isinstance(mob, Surface)]
        else:
            self.start_surfaces = []
        
        if isinstance(end_mob, Surface):
            self.end_surfaces = [end_mob]
        elif isinstance(end_mob, Group):
            self.end_surfaces = [mob for mob in end_mob.get_family() if isinstance(mob, Surface)]
        else:
            self.end_surfaces = []
        
        # Create meshes
        self.start_mesh_grids = []
        for surf in self.start_surfaces:
            try:
                mesh_grid = add_surface_grid(surf, grid_resolution, grid_color, 1.0, grid_stroke_width, 2e-2)
                self.start_mesh_grids.append(mesh_grid)
            except Exception as e:
                print(f"Warning: Could not create mesh for start surface: {e}")
        
        self.end_mesh_grids = []
        for surf in self.end_surfaces:
            try:
                mesh_grid = add_surface_grid(surf, grid_resolution, grid_color, 1.0, grid_stroke_width, 2e-2)
                self.end_mesh_grids.append(mesh_grid)
            except Exception as e:
                print(f"Warning: Could not create mesh for end surface: {e}")
        
        # Group meshes
        self.start_mesh = self.start_mesh_grids[0] if len(self.start_mesh_grids) == 1 else Group(*self.start_mesh_grids) if self.start_mesh_grids else Group()
        self.end_mesh = self.end_mesh_grids[0] if len(self.end_mesh_grids) == 1 else Group(*self.end_mesh_grids) if self.end_mesh_grids else Group()
        
        # Position end_mob at start_mob position
        self.end_mob.move_to(start_mob.get_center())
        
        combined = Group(start_mob, self.end_mob, self.start_mesh, self.end_mesh)
        super().__init__(combined, run_time=run_time, **kwargs)
    
    def _hide_mob(self, mob: Mobject) -> None:
        """Helper to hide a mobject completely."""
        mob.set_opacity(0)
        if hasattr(mob, 'data') and 'rgba' in mob.data.dtype.names:
            mob.data['rgba'][:, 3] = 0
        if hasattr(mob, 'get_family'):
            for nested in mob.get_family():
                nested.set_opacity(0)
                if hasattr(nested, 'data') and 'rgba' in nested.data.dtype.names:
                    nested.data['rgba'][:, 3] = 0
    
    def begin(self) -> None:
        # Store initial opacities
        self.start_surface_opacities = [surf.get_opacity() for surf in self.start_surfaces]
        self.end_surface_opacities = [surf.get_opacity() for surf in self.end_surfaces]
        
        # Hide start mob and end surfaces initially
        self._hide_mob(self.start_mob)
        for surf in self.end_surfaces:
            surf.set_opacity(0)
        
        # Collect mesh paths
        def collect_paths(mesh_grids, mesh_group):
            paths = []
            grids = [mesh_group] if len(mesh_grids) == 1 else mesh_grids
            for grid in grids:
                for path in grid.get_family():
                    if isinstance(path, VMobject) and not isinstance(path, (SurfaceMesh, Group, VGroup)):
                        if not any(p[0] is path for p in paths):
                            full_path = path.copy()
                            path.set_fill(opacity=0)
                            if hasattr(path, 'data') and 'fill_rgba' in path.data.dtype.names:
                                path.data['fill_rgba'][:, 3] = 0
                            paths.append((path, full_path))
            return paths
        
        self.start_paths = collect_paths(self.start_mesh_grids, self.start_mesh)
        self.end_paths = collect_paths(self.end_mesh_grids, self.end_mesh)
        
        # Initialize paths as invisible
        for path, full_path in self.start_paths:
            path.set_opacity(0)
            try:
                path.pointwise_become_partial(full_path, 0, 1.0)
            except:
                pass
        
        for path, full_path in self.end_paths:
            path.set_opacity(0)
            try:
                path.pointwise_become_partial(full_path, 0, 1.0)
            except:
                pass
        
        super().begin()
    
    def interpolate(self, alpha: float) -> None:
        alpha = self.rate_func(alpha)
        
        # Always keep start mob hidden
        self._hide_mob(self.start_mob)
        
        if alpha <= self.phase1_end:
            # Phase 1: Fade out start surfaces, fade in start mesh
            phase1_alpha = alpha / self.phase1_end
            smooth_phase1 = smooth(phase1_alpha)
            
            # Fade out start surfaces
            for surf, initial_opacity in zip(self.start_surfaces, self.start_surface_opacities):
                surf.set_opacity(initial_opacity * (1.0 - smooth_phase1))
            
            # Fade in start mesh
            for path, full_path in self.start_paths:
                if isinstance(path, VMobject) and full_path is not None:
                    path.set_fill(opacity=0)
                    if hasattr(path, 'data') and 'fill_rgba' in path.data.dtype.names:
                        path.data['fill_rgba'][:, 3] = 0
                    try:
                        path.pointwise_become_partial(full_path, 0, 1.0)
                    except:
                        pass
                path.set_opacity(smooth_phase1)
            
            # Keep end invisible
            for surf in self.end_surfaces:
                surf.set_opacity(0)
            for path, _ in self.end_paths:
                path.set_opacity(0)
        
        elif alpha <= self.phase2_end:
            # Phase 2: Cross-fade meshes
            phase2_alpha = (alpha - self.phase1_end) / (self.phase2_end - self.phase1_end)
            smooth_phase2 = smooth(phase2_alpha)
            
            # Keep surfaces hidden
            for surf in self.start_surfaces:
                surf.set_opacity(0)
            for surf in self.end_surfaces:
                surf.set_opacity(0)
            
            # Cross-fade meshes
            max_paths = max(len(self.start_paths), len(self.end_paths))
            for i in range(max_paths):
                start_path_data = self.start_paths[i] if i < len(self.start_paths) else None
                end_path_data = self.end_paths[i] if i < len(self.end_paths) else None
                
                if start_path_data:
                    start_path, start_full = start_path_data
                    if isinstance(start_path, VMobject) and start_full is not None:
                        start_path.set_fill(opacity=0)
                        if hasattr(start_path, 'data') and 'fill_rgba' in start_path.data.dtype.names:
                            start_path.data['fill_rgba'][:, 3] = 0
                        try:
                            start_path.pointwise_become_partial(start_full, 0, 1.0)
                        except:
                            pass
                    start_path.set_opacity(1.0 - smooth_phase2)
                
                if end_path_data:
                    end_path, end_full = end_path_data
                    if isinstance(end_path, VMobject) and end_full is not None:
                        end_path.set_fill(opacity=0)
                        if hasattr(end_path, 'data') and 'fill_rgba' in end_path.data.dtype.names:
                            end_path.data['fill_rgba'][:, 3] = 0
                        try:
                            end_path.pointwise_become_partial(end_full, 0, 1.0)
                        except:
                            pass
                    end_path.set_opacity(smooth_phase2)
        
        else:
            # Phase 3: Fade out end mesh, fade in end surfaces
            phase3_alpha = (alpha - self.phase2_end) / (1.0 - self.phase2_end)
            smooth_phase3 = smooth(phase3_alpha)
            
            # Keep start invisible
            for path, _ in self.start_paths:
                path.set_opacity(0)
            
            # Fade out end mesh
            end_mesh_opacity = 1.0 - smooth_phase3
            for path, full_path in self.end_paths:
                if isinstance(path, VMobject) and full_path is not None:
                    path.set_fill(opacity=0)
                    if hasattr(path, 'data') and 'fill_rgba' in path.data.dtype.names:
                        path.data['fill_rgba'][:, 3] = 0
                    try:
                        path.pointwise_become_partial(full_path, 0, 1.0)
                    except:
                        pass
                path.set_opacity(end_mesh_opacity)
            
            # Fade in end surfaces
            for surf, initial_opacity in zip(self.end_surfaces, self.end_surface_opacities):
                surf.set_opacity(initial_opacity * smooth_phase3)
    
    def clean_up_from_scene(self, scene: Scene) -> None:
        self._hide_mob(self.start_mob)
        super().clean_up_from_scene(scene)
        try:
            scene.remove(self.start_mob)
            scene.remove(self.start_mesh)
        except:
            pass
def draw_mesh_then_fill_3d(
    scene: "InteractiveScene",
    surface: Union[Surface, Group],
    run_time: float = 2.0,
    grid_resolution: Tuple[int, int] = (8, 8),
    grid_color: str = GREY_A,
    grid_stroke_width: float = 1.0,
    border_ratio: float = 0.5,
    **kwargs
) -> None:
    """
    Convenience function to animate a 3D surface with mesh border then fill.
    
    Args:
        scene: The InteractiveScene instance
        surface: The Surface object or Group to animate
        run_time: Total animation time
        grid_resolution: Resolution of the mesh grid (u_lines, v_lines)
        grid_color: Color of the grid lines
        grid_stroke_width: Width of the grid lines
        border_ratio: Fraction of time (0-1) spent drawing border (default 0.5)
        **kwargs: Additional arguments passed to DrawMeshThenFill3D
    """
    scene.play(
        DrawMeshThenFill3D(
            surface,
            run_time=run_time,
            grid_resolution=grid_resolution,
            grid_color=grid_color,
            grid_stroke_width=grid_stroke_width,
            border_ratio=border_ratio,
            **kwargs
        )
    )
def fade_mesh_then_undraw_3d(
    scene: "InteractiveScene",
    surface: Union[Surface, Group],
    run_time: float = 2.0,
    grid_resolution: Tuple[int, int] = (8, 8),
    grid_color: str = GREY_A,
    grid_stroke_width: float = 1.0,
    fade_ratio: float = 0.5,
    remover: bool = True,
    **kwargs
) -> None:
    """
    Convenience function to animate a 3D surface fading out with mesh border then undraw.
    Reverse of draw_mesh_then_fill_3d.
    
    Args:
        scene: The InteractiveScene instance
        surface: The Surface object or Group to animate
        run_time: Total animation time
        grid_resolution: Resolution of the mesh grid (u_lines, v_lines)
        grid_color: Color of the grid lines
        grid_stroke_width: Width of the grid lines
        fade_ratio: Fraction of time (0-1) spent fading out surface (default 0.5)
        remover: Whether to remove the surface from scene after animation (default True)
        **kwargs: Additional arguments passed to FadeMeshThenUnDraw3D
    """
    scene.play(
        FadeMeshThenUnDraw3D(
            surface,
            run_time=run_time,
            grid_resolution=grid_resolution,
            grid_color=grid_color,
            grid_stroke_width=grid_stroke_width,
            fade_ratio=fade_ratio,
            remover=remover,
            **kwargs
        )
    )
def mesh_transform_3d(
    scene: "InteractiveScene",
    start_mob: Mobject,
    end_mob: Mobject,
    run_time: float = 6.0,
    grid_resolution: Tuple[int, int] = (8, 8),
    grid_color: str = GREY_A,
    grid_stroke_width: float = 1.0,
    fade_out_ratio: float = 0.25,
    transform_ratio: float = 0.50,
    fade_in_ratio: float = 0.25,
    **kwargs
) -> None:
    """
    Transform one 3D object into another using a mesh-based transformation.
    
    The transformation has three phases:
    1. Fade out filled surfaces of start_mob to show only its mesh
    2. Cross-fade between the meshes of start_mob and end_mob
    3. Fade in filled surfaces of end_mob
    
    Args:
        scene: The InteractiveScene instance
        start_mob: Starting 3D mobject/Group to transform from
        end_mob: Target 3D mobject/Group to transform to
        run_time: Total animation time
        grid_resolution: Resolution of the mesh grid (u_lines, v_lines)
        grid_color: Color of the grid lines
        grid_stroke_width: Width of the grid lines
        fade_out_ratio: Fraction of time (0-1) for phase 1 (default 0.25)
        transform_ratio: Fraction of time (0-1) for phase 2 (default 0.50)
        fade_in_ratio: Fraction of time (0-1) for phase 3 (default 0.25)
        **kwargs: Additional arguments passed to MeshTransform3D
    """
    scene.play(
        MeshTransform3D(
            start_mob,
            end_mob,
            run_time=run_time,
            grid_resolution=grid_resolution,
            grid_color=grid_color,
            grid_stroke_width=grid_stroke_width,
            fade_out_ratio=fade_out_ratio,
            transform_ratio=transform_ratio,
            fade_in_ratio=fade_in_ratio,
            **kwargs
        )
    )


# ===== manimlib/helper.py =====
def chunks(lst: list, n: int):
    """Yield successive n-sized chunks from lst."""
    for i in range(0, len(lst), n):
        yield lst[i : i + n]
def remove_bookmarks(input: str) -> str:
    return re.sub("<bookmark\s*mark\s*=['\"]\w*[\"']\s*/>", "", input)
def wav2mp3(wav_path, mp3_path=None, remove_wav=True, bitrate="312k"):
    """Convert wav file to mp3 file"""

    if mp3_path is None:
        mp3_path = Path(wav_path).with_suffix(".mp3")

    # Convert to mp3
    AudioSegment.from_wav(wav_path).export(mp3_path, format="mp3", bitrate=bitrate)

    if remove_wav:
        # Remove the .wav file
        os.remove(wav_path)
    logger.info(f"Saved {mp3_path}")
    return
def msg_box(msg, indent=1, width=None, title=None):
    """Print message-box with optional title."""
    # Wrap lines that are longer than 80 characters
    if width is None and len(msg) > 80:
        width = 80
        lines = []
        for line in msg.splitlines():
            if len(line) > width:
                line = line[:width] + " " + line[width:]
            lines.extend(textwrap.wrap(line, width))
        msg = "\n".join(lines)

    lines = msg.split("\n")
    space = " " * indent
    if not width:
        width = max(map(len, lines))
    box = f'╔{"═" * (width + indent * 2)}╗\n'  # upper_border
    if title:
        box += f"║{space}{title:<{width}}{space}║\n"  # title
        box += f'║{space}{"-" * len(title):<{width}}{space}║\n'  # underscore
    box += "".join([f"║{space}{line:<{width}}{space}║\n" for line in lines])
    box += f'╚{"═" * (width + indent * 2)}╝'  # lower_border
    return box
def detect_leading_silence(sound, silence_threshold=-20.0, chunk_size=10):
    """
    sound is a pydub.AudioSegment
    silence_threshold in dB
    chunk_size in ms

    iterate over chunks until you find the first one with sound
    """
    trim_ms = 0  # ms

    assert chunk_size > 0  # to avoid infinite loop
    while sound[
        trim_ms : trim_ms + chunk_size
    ].dBFS < silence_threshold and trim_ms < len(sound):
        trim_ms += chunk_size

    return trim_ms
def trim_silence(
    sound: AudioSegment,
    silence_threshold=-40.0,
    chunk_size=5,
    buffer_start=200,
    buffer_end=200,
) -> AudioSegment:
    start_trim = detect_leading_silence(sound, silence_threshold, chunk_size)
    end_trim = detect_leading_silence(sound.reverse(), silence_threshold, chunk_size)

    # Remove buffer_len milliseconds from start_trim and end_trim
    start_trim = max(0, start_trim - buffer_start)
    end_trim = max(0, end_trim - buffer_end)

    duration = len(sound)
    trimmed_sound = sound[start_trim : duration - end_trim]
    return trimmed_sound
def append_to_json_file(json_file: str, data: dict):
    """Append data to json file"""
    if not os.path.exists(json_file):
        with open(json_file, "w") as f:
            json.dump([data], f, indent=2)
        return

    with open(json_file, "r") as f:
        json_data = json.load(f)

    if not isinstance(json_data, list):
        raise ValueError("JSON file should be a list")

    json_data.append(data)
    with open(json_file, "w") as f:
        json.dump(json_data, f, indent=2)
    return
def prompt_ask_missing_package(target_module: str, package_name: str):
    try:
        importlib.import_module(target_module)
        return
    except ImportError:
        pass
    logger.info(
        f"The package {package_name} is not installed. "
        f"Shall I install it for you? [Y/n]"
    )
    answer = input()
    if answer.lower() == "n":
        raise ImportError(
            f"{package_name} is not installed. Install it by running `pip install {package_name}`"
        )
    else:
        logger.info(f"Installing {package_name}...")
        pip.main(["install", package_name])
        logger.info("Installed missing packages. Please run Manim again.")
        sys.exit(0)
def prompt_ask_missing_extras(
    target_module: Union[str, list],
    extras: str,
    dependent_item: str,
):
    if isinstance(target_module, str):
        target_modules = [target_module]
    elif isinstance(target_module, list):
        target_modules = target_module
    else:
        raise TypeError("target_module must be a string or a list of strings")

    try:
        for target_module in target_modules:
            importlib.import_module(target_module)
        # Successfully imported all modules, we can return
        return
    except (ImportError, ModuleNotFoundError) as e:
        pass

    # If we reach here, it means that at least one of the modules is not installed
    logger.info(
        f"The extra packages required by {dependent_item} are not installed. "
        f"Shall I install them for you? [Y/n]"
    )
    answer = input()
    if answer.lower() == "n":
        raise ImportError(
            f'{extras} extras are not installed. Install them by running `pip install "manim-voiceover[{extras}]"`'
        )
    else:
        logger.info(f"Installing {extras}...")
        pip.main(["install", f"manim-voiceover[{extras}]"])
        logger.info("Installed missing extras. Please run Manim again.")
        sys.exit(0)
def create_dotenv_file(required_variable_names: list, dotenv=".env"):
    """Create a .env file with the required variables"""
    if os.path.exists(dotenv):
        logger.info(
            f"File {dotenv} already exists. Would you like to overwrite it? [Y/n]"
        )
        answer = input()
        if answer.lower() == "n":
            logger.info("Skipping .env file creation...")
            return False

    logger.info("Creating .env file...")
    with open(dotenv, "w") as f:
        for var_name in required_variable_names:
            logger.info(f"Enter value for {var_name}:")
            value = input()
            f.write(f"{var_name}={value}\n")

    return True


# ===== manimlib/mobject/geometry.py =====
class MeasureLine(VMobject):
    def __init__(
        self,
        start: Vect3 | Mobject = LEFT,
        end: Vect3 | Mobject = RIGHT,
        tick_height: float = 0.2,
        buff: float = 0.0,
        color=WHITE,
        **kwargs
    ):
        super().__init__(**kwargs)
        self.start = self.pointify(start)
        self.end = self.pointify(end)
        self.buff = buff
        self.tick_height = tick_height

        self.direction = normalize(self.end - self.start)
        self.length = np.linalg.norm(self.end - self.start)

        # Apply buffer
        self.start = self.start + self.direction * buff
        self.end = self.end - self.direction * buff

        self.line = Line(self.start, self.end, color=color)
        self.left_tick = self.create_tick(self.start)
        self.right_tick = self.create_tick(self.end)

        self.add(self.line, self.left_tick, self.right_tick)

    def create_tick(self, position: Vect3) -> Line:
        # Vector perpendicular to direction in 2D
        perp = rotate_vector(self.direction, PI / 2)
        return Line(
            position - 0.5 * self.tick_height * perp,
            position + 0.5 * self.tick_height * perp,
        ).set_color(self.line.get_color())

    def pointify(self, mob_or_point: Mobject | Vect3) -> Vect3:
        if isinstance(mob_or_point, Mobject):
            return mob_or_point.get_center()
        else:
            return np.array(mob_or_point, dtype=float)

    def put_start_and_end_on(self, new_start: Vect3, new_end: Vect3):
        color = self.line.get_color()
        self.clear()
        self.__init__(
            start=new_start,
            end=new_end,
            tick_height=self.tick_height,
            buff=self.buff,
            color=color,
        )
        return self


# ===== manimlib/mobject/three_dimensions.py =====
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
class Cone(Group):
    def __init__(
        self,
        u_range: Tuple[float, float] = (0, TAU),
        v_range: Tuple[float, float] = (0, 1),
        height: float = 1.0,
        base_radius: float = 1.0,
        resolution: Tuple[int, int] = (32, 16),
        color: ManimColor = GREY_A,
        **kwargs,
    ):
        self.height = height
        self.base_radius = base_radius
        
        # Create the cone surface
        self.cone_surface = ConeSurface(
            u_range=u_range,
            v_range=v_range,
            height=height,
            base_radius=base_radius,
            resolution=resolution,
            color=color,
            **kwargs
        )
        
        # Create the circular base cap
        self.base_cap = Circle(
            radius=base_radius,
            color=color,
            fill_opacity=1.0,
            stroke_width=0,
        )
        # Position the base cap at z=0 (base of cone)
        self.base_cap.shift(np.array([0, 0, 0]))
        
        # Initialize the group
        super().__init__(**kwargs)
        
        # Add components to group
        self.add(self.cone_surface, self.base_cap)
class ConeSurface(Surface):
    def __init__(
        self,
        u_range: Tuple[float, float] = (0, TAU),
        v_range: Tuple[float, float] = (0, 1),
        height: float = 1.0,
        base_radius: float = 1.0,
        resolution: Tuple[int, int] = (32, 16),
        color: ManimColor = GREY_A,
        **kwargs,
    ):
        self.height = height
        self.base_radius = base_radius
        super().__init__(
            u_range=u_range,
            v_range=v_range,
            resolution=resolution,
            color=color,
            **kwargs
        )

    def uv_func(self, u: float, v: float) -> np.ndarray:
        # v goes from 0 (tip) to 1 (base)
        # At v=0: radius=0, z=height
        # At v=1: radius=base_radius, z=0
        radius = self.base_radius * v
        x = radius * np.cos(u)
        y = radius * np.sin(u)
        z = self.height * (1 - v)
        return np.array([x, y, z])
class Arrow3D(Group):
    """A 3D arrow made of a cylindrical line and a conical tip.
    
    Parameters
    ----------
    start : np.ndarray
        The start position of the arrow.
    end : np.ndarray  
        The end position of the arrow.
    thickness : float
        The thickness of the cylindrical shaft.
    height : float
        The height of the conical tip.
    base_radius : float
        The base radius of the conical tip.
    color : ManimColor
        The color of the arrow.
    resolution : int or tuple
        The resolution for rendering.
    """
    
    def __init__(
        self,
        start: np.ndarray = ORIGIN,
        end: np.ndarray = RIGHT,
        thickness: float = 0.02,
        height: float = 0.3,
        base_radius: float = 0.08,
        color: ManimColor = GREY_A,
        resolution: int = 32,
        **kwargs,
    ):
        # Store parameters first
        self.start_point = np.array(start)
        self.end_point = np.array(end)
        self.thickness = thickness
        self.height = height
        self.base_radius = base_radius
        self.arrow_color = color
        
        # Calculate direction and length
        self.vect = self.end_point - self.start_point
        self.length = np.linalg.norm(self.vect)
        
        if self.length < 1e-8:
            self.direction = RIGHT
        else:
            self.direction = self.vect / self.length
        
        # Adjust shaft end to account for cone height
        shaft_end = self.end_point - self.height * self.direction
        
        # Create cylindrical shaft
        # Line3D expects resolution as tuple (int, int)
        if isinstance(resolution, int):
            shaft_resolution = (resolution, max(8, resolution // 2))
        else:
            shaft_resolution = resolution
            
        self.shaft = Line3D(
            start=self.start_point,
            end=shaft_end,
            width=thickness,
            color=color,
            resolution=shaft_resolution,
        )
        
        # Create conical tip
        # Ensure cone resolution is also a tuple
        if isinstance(resolution, int):
            cone_resolution = (resolution, max(8, resolution // 4))
        else:
            cone_resolution = (resolution[0], max(8, resolution[0] // 4))
            
        self.cone = Cone(
            height=self.height,
            base_radius=self.base_radius,
            color=color,
            resolution=cone_resolution,
        )
        
        # Position and orient the cone
        self._position_cone()
        
        # Initialize the group after creating components
        super().__init__(**kwargs)
        
        # Add components to group
        self.add(self.shaft, self.cone)
        
    def _position_cone(self):
        """Position and orient the cone at the arrow tip."""
        # Default cone points up (positive z), we want it to point along direction
        z_axis = np.array([0, 0, 1])
        
        # First, position the cone so its base center is at the correct location
        # The cone base should be at (end_point - height * direction)
        cone_base_center = self.end_point - self.height * self.direction
        
        # Move cone so its base (originally at origin) is at the correct position
        self.cone.shift(cone_base_center)
        
        # Calculate rotation needed to align z_axis with direction
        if np.allclose(self.direction, z_axis):
            # Already aligned
            pass
        elif np.allclose(self.direction, -z_axis):
            # Opposite direction, rotate 180 degrees around x-axis
            self.cone.rotate(PI, axis=RIGHT, about_point=cone_base_center)
        else:
            # General case: rotate around the cross product
            rot_axis = np.cross(z_axis, self.direction)
            if np.linalg.norm(rot_axis) > 1e-8:  # Check for valid cross product
                rot_axis = rot_axis / np.linalg.norm(rot_axis)
                
                # Calculate angle
                cos_angle = np.dot(z_axis, self.direction)
                angle = np.arccos(np.clip(cos_angle, -1, 1))
                
                self.cone.rotate(angle, axis=rot_axis, about_point=cone_base_center)
        
    def get_start(self) -> np.ndarray:
        """Get the start point of the arrow."""
        return self.start_point.copy()
        
    def get_end(self) -> np.ndarray:
        """Get the end point of the arrow."""
        return self.end_point.copy()
        
    def get_direction(self) -> np.ndarray:
        """Get the direction vector of the arrow."""
        return self.direction.copy()
        
    def get_length(self) -> float:
        """Get the length of the arrow."""
        return self.length
        
    def put_start_and_end_on(self, start: np.ndarray, end: np.ndarray):
        """Reposition the arrow to new start and end points."""
        # Update parameters
        self.start_point = np.array(start)
        self.end_point = np.array(end) 
        self.vect = self.end_point - self.start_point
        self.length = np.linalg.norm(self.vect)
        
        if self.length < 1e-8:
            self.direction = RIGHT
        else:
            self.direction = self.vect / self.length
            
        # Update shaft
        shaft_end = self.end_point - self.height * self.direction
        self.shaft.put_start_and_end_on(self.start_point, shaft_end)
        
        # Recreate and reposition cone
        self.remove(self.cone)
        
        # Get current resolution, defaulting to reasonable values
        if hasattr(self.cone, 'resolution'):
            cone_res = self.cone.resolution
        else:
            cone_res = (32, 8)
            
        self.cone = Cone(
            height=self.height,
            base_radius=self.base_radius,
            color=self.arrow_color,
            resolution=cone_res,
        )
        self._position_cone()
        self.add(self.cone)
        
        return self
        
    def set_color(self, color: ManimColor, opacity=None):
        """Set the color of the entire arrow."""
        self.arrow_color = color
        
        # Check if components exist (they might not during initialization)
        if hasattr(self, 'shaft') and self.shaft is not None:
            if opacity is not None:
                self.shaft.set_color(color, opacity)
            else:
                self.shaft.set_color(color)
        
        if hasattr(self, 'cone') and self.cone is not None:
            if opacity is not None:
                self.cone.set_color(color, opacity)
            else:
                self.cone.set_color(color)
        
        return self
        
    def scale(self, scale_factor: float, **kwargs):
        """Scale the arrow while maintaining proportions."""
        # Scale positions
        center = self.get_center()
        self.start_point = center + scale_factor * (self.start_point - center)
        self.end_point = center + scale_factor * (self.end_point - center)
        
        # Scale dimensions
        self.thickness *= scale_factor
        self.height *= scale_factor
        self.base_radius *= scale_factor
        
        # Apply scaling
        super().scale(scale_factor, **kwargs)
        return self
def add_surface_grid(
    surface: Surface, 
    grid_resolution: Tuple[int, int] = (8, 8), 
    grid_color: ManimColor = GREY_A, 
    grid_opacity: float = 0.8, 
    grid_stroke_width: float = 0.8, 
    normal_nudge: float = 1e-2
) -> SurfaceMesh:
    """
    Add an aesthetic grid overlay to a 3D surface for visual appeal.
    Mesh paths are lines-only (no fill) to prevent black space artifacts.
    
    Args:
        surface: The Surface object to add grid to
        grid_resolution: Resolution of the grid (u_lines, v_lines)
        grid_color: Color of the grid lines
        grid_opacity: Opacity of the grid lines (0-1)
        grid_stroke_width: Width of the grid lines
        normal_nudge: Distance to nudge mesh outward from surface (default 1e-2)
        
    Returns:
        SurfaceMesh: The grid overlay that can be added to the scene
    """
    mesh = SurfaceMesh(
        uv_surface=surface,
        resolution=grid_resolution,
        stroke_color=grid_color,
        stroke_width=grid_stroke_width,
        depth_test=True,
        normal_nudge=normal_nudge
    )
    # Ensure ALL paths in mesh have fill_opacity=0 and fill_rgba[3]=0
    # Use get_family() to get all nested paths, not just direct submobjects
    all_paths = mesh.get_family()
    for path in all_paths:
        if isinstance(path, VMobject) and not isinstance(path, (SurfaceMesh, Group, VGroup)):
            path.set_stroke(grid_color, width=grid_stroke_width, opacity=grid_opacity)
            # CRITICAL: Ensure fill is completely transparent - prevent black space
            path.set_fill(opacity=0)
            # Also directly set fill_rgba alpha to 0 in data array
            if hasattr(path, 'data') and 'fill_rgba' in path.data.dtype.names:
                path.data['fill_rgba'][:, 3] = 0
    return mesh


# ===== manimlib/modify_audio.py =====
def adjust_speed(input_path: str, output_path: str, tempo: float) -> None:
    same_destination = False
    if input_path == output_path:
        same_destination = True
        path_, ext = os.path.splitext(input_path)
        output_path = path_ + str(uuid.uuid1()) + ext

    tfm = sox.Transformer()
    tfm.tempo(tempo)
    tfm.build(input_filepath=input_path, output_filepath=output_path)
    if same_destination:
        os.rename(output_path, input_path)
def get_duration(path: str) -> float:
    audio = MP3(path)
    return audio.info.length


# ===== manimlib/scene/voiceover_scene.py =====
class VoiceoverScene(Scene):
    """A scene class that can be used to add voiceover to a scene."""

    speech_service: SpeechService
    current_tracker: Optional[VoiceoverTracker]
    create_subcaption: bool
    create_script: bool

    def set_speech_service(
        self,
        speech_service: SpeechService,
        create_subcaption: bool = True,
    ) -> None:
        """Sets the speech service to be used for the voiceover. This method
        should be called before adding any voiceover to the scene.

        Args:
            speech_service (SpeechService): The speech service to be used.
            create_subcaption (bool, optional): Whether to create subcaptions for the scene. Defaults to True. If `config.save_last_frame` is True, the argument is
            ignored and no subcaptions will be created.
        """
        self.speech_service = speech_service
        self.current_tracker = None
        if config.save_last_frame:
            self.create_subcaption = False
        else:
            self.create_subcaption = create_subcaption

    def add_voiceover_text(
        self,
        text: str,
        subcaption: Optional[str] = None,
        max_subcaption_len: int = 70,
        subcaption_buff: float = 0.1,
        **kwargs,
    ) -> VoiceoverTracker:
        """Adds voiceover to the scene.

        Args:
            text (str): The text to be spoken.
            subcaption (Optional[str], optional): Alternative subcaption text. If not specified, `text` is chosen as the subcaption. Defaults to None.
            max_subcaption_len (int, optional): Maximum number of characters for a subcaption. Subcaptions that are longer are split into chunks that are smaller than `max_subcaption_len`. Defaults to 70.
            subcaption_buff (float, optional): The duration between split subcaption chunks in seconds. Defaults to 0.1.

        Returns:
            VoiceoverTracker: The tracker object for the voiceover.
        """
        if not hasattr(self, "speech_service"):
            raise Exception(
                "You need to call init_voiceover() before adding a voiceover."
            )

        dict_ = self.speech_service._wrap_generate_from_text(text, **kwargs)
        tracker = VoiceoverTracker(self, dict_, self.speech_service.cache_dir)
        self.renderer.skip_animations = self.renderer._original_skipping_status
        self.add_sound(str(Path(self.speech_service.cache_dir) / dict_["final_audio"]))
        self.current_tracker = tracker

        # if self.create_script:
        #     self.save_to_script_file(text)

        if self.create_subcaption:
            if subcaption is None:
                subcaption = remove_bookmarks(text)

            self.add_wrapped_subcaption(
                subcaption,
                tracker.duration,
                subcaption_buff=subcaption_buff,
                max_subcaption_len=max_subcaption_len,
            )

        return tracker

    def add_wrapped_subcaption(
        self,
        subcaption: str,
        duration: float,
        subcaption_buff: float = 0.1,
        max_subcaption_len: int = 70,
    ) -> None:
        """Adds a subcaption to the scene. If the subcaption is longer than `max_subcaption_len`, it is split into chunks that are smaller than `max_subcaption_len`.

        Args:
            subcaption (str): The subcaption text.
            duration (float): The duration of the subcaption in seconds.
            max_subcaption_len (int, optional): Maximum number of characters for a subcaption. Subcaptions that are longer are split into chunks that are smaller than `max_subcaption_len`. Defaults to 70.
            subcaption_buff (float, optional): The duration between split subcaption chunks in seconds. Defaults to 0.1.
        """
        subcaption = " ".join(subcaption.split())
        n_chunk = ceil(len(subcaption) / max_subcaption_len)
        tokens = subcaption.split(" ")
        chunk_len = ceil(len(tokens) / n_chunk)
        chunks_ = list(chunks(tokens, chunk_len))
        try:
            assert len(chunks_) == n_chunk or len(chunks_) == n_chunk - 1
        except AssertionError:
            import ipdb

            ipdb.set_trace()

        subcaptions = [" ".join(i) for i in chunks_]
        subcaption_weights = [
            len(subcaption) / len("".join(subcaptions)) for subcaption in subcaptions
        ]

        current_offset = 0
        for idx, subcaption in enumerate(subcaptions):
            chunk_duration = duration * subcaption_weights[idx]
            self.add_subcaption(
                subcaption,
                duration=max(chunk_duration - subcaption_buff, 0),
                offset=current_offset,
            )
            current_offset += chunk_duration

    def add_voiceover_ssml(self, ssml: str, **kwargs) -> None:
        raise NotImplementedError("SSML input not implemented yet.")

    # def save_to_script_file(self, text: str) -> None:
    #     text = " ".join(text.split())
    #     # script_file_path = Path(config.get_dir("output_file")).with_suffix(".script.srt")
    #     with open(SCRIPT_FILE_PATH, "a") as f:
    #         f.write(text)
    #         f.write("\n\n")

    def wait_for_voiceover(self) -> None:
        """Waits for the voiceover to finish."""
        if not hasattr(self, "current_tracker"):
            return
        if self.current_tracker is None:
            return

        self.safe_wait(self.current_tracker.get_remaining_duration())

    def safe_wait(self, duration: float) -> None:
        """Waits for a given duration. If the duration is less than one frame, it waits for one frame.

        Args:
            duration (float): The duration to wait for in seconds.
        """
        if duration > 1 / config["frame_rate"]:
            self.wait(duration)

    def wait_until_bookmark(self, mark: str) -> None:
        """Waits until a bookmark is reached.

        Args:
            mark (str): The `mark` attribute of the bookmark to wait for.
        """
        self.safe_wait(self.current_tracker.time_until_bookmark(mark))

    @contextmanager
    def voiceover(
        self, text: t.Optional[str] = None, ssml: t.Optional[str] = None, **kwargs
    ) -> Generator[VoiceoverTracker, None, None]:
        """The main function to be used for adding voiceover to a scene.

        Args:
            text (str, optional): The text to be spoken. Defaults to None.
            ssml (str, optional): The SSML to be spoken. Defaults to None.

        Yields:
            Generator[VoiceoverTracker, None, None]: The voiceover tracker object.
        """
        if text is None and ssml is None:
            raise ValueError("Please specify either a voiceover text or SSML string.")

        try:
            if text is not None:
                yield self.add_voiceover_text(text, **kwargs)
            elif ssml is not None:
                yield self.add_voiceover_ssml(ssml, **kwargs)
        finally:
            self.wait_for_voiceover()


# ===== manimlib/services/base.py =====
def timestamps_to_word_boundaries(segments):
    word_boundaries = []
    current_text_offset = 0
    for segment in segments:
        for dict_ in segment["words"]:
            word = dict_["word"]
            word_boundaries.append(
                {
                    "audio_offset": int(dict_["start"] * AUDIO_OFFSET_RESOLUTION),
                    # "duration_milliseconds": 0,
                    "text_offset": current_text_offset,
                    "word_length": len(word),
                    "text": word,
                    "boundary_type": "Word",
                }
            )
            current_text_offset += len(word)
            # If word is not punctuation, add a space
            # if word not in [".", ",", "!", "?", ";", ":", "(", ")"]:
            # current_text_offset += 1

    return word_boundaries
class SpeechService(ABC):
    """Abstract base class for a speech service."""

    def __init__(
        self,
        global_speed: float = 1.00,
        cache_dir: t.Optional[str] = None,
        transcription_model: t.Optional[str] = None,
        transcription_kwargs: dict = {},
        **kwargs,
    ):
        """
        Args:
            global_speed (float, optional): The speed at which to play the audio.
                Defaults to 1.00.
            cache_dir (str, optional): The directory to save the audio
                files to. Defaults to ``voiceovers/``.
            transcription_model (str, optional): The
                `OpenAI Whisper model <https://github.com/openai/whisper#available-models-and-languages>`_
                to use for transcription. Defaults to None.
            transcription_kwargs (dict, optional): Keyword arguments to
                pass to the transcribe() function. Defaults to {}.
        """
        self.global_speed = global_speed

        if cache_dir is not None:
            self.cache_dir = cache_dir
        else:
            self.cache_dir = Path(config.media_dir) / DEFAULT_VOICEOVER_CACHE_DIR

        if not os.path.exists(self.cache_dir):
            os.makedirs(self.cache_dir)

        self.transcription_model = None
        self._whisper_model = None
        self.set_transcription(model=transcription_model, kwargs=transcription_kwargs)

        self.additional_kwargs = kwargs

    def _wrap_generate_from_text(self, text: str, path: str = None, **kwargs) -> dict:
        # Replace newlines with lines, reduce multiple consecutive spaces to single
        text = " ".join(text.split())

        dict_ = self.generate_from_text(text, cache_dir=None, path=path, **kwargs)
        original_audio = dict_["original_audio"]

        # Check whether word boundaries exist and if not run stt
        if "word_boundaries" not in dict_ and self._whisper_model is not None:
            transcription_result = self._whisper_model.transcribe(
                str(Path(self.cache_dir) / original_audio), **self.transcription_kwargs
            )
            logger.info("Transcription: " + transcription_result.text)
            word_boundaries = timestamps_to_word_boundaries(
                transcription_result.segments_to_dicts()
            )
            dict_["word_boundaries"] = word_boundaries
            dict_["transcribed_text"] = transcription_result.text

        # Audio callback
        self.audio_callback(original_audio, dict_, **kwargs)

        if self.global_speed != 1:
            split_path = os.path.splitext(original_audio)
            adjusted_path = split_path[0] + "_adjusted" + split_path[1]

            adjust_speed(
                str(Path(self.cache_dir) / dict_["original_audio"]),
                str(Path(self.cache_dir) / adjusted_path),
                self.global_speed,
            )
            dict_["final_audio"] = adjusted_path
            if "word_boundaries" in dict_:
                for word_boundary in dict_["word_boundaries"]:
                    word_boundary["audio_offset"] = int(
                        word_boundary["audio_offset"] / self.global_speed
                    )
        else:
            dict_["final_audio"] = dict_["original_audio"]

        append_to_json_file(
            Path(self.cache_dir) / DEFAULT_VOICEOVER_CACHE_JSON_FILENAME, dict_
        )
        return dict_

    def set_transcription(self, model: str = None, kwargs: dict = {}):
        """Set the transcription model and keyword arguments to be passed
        to the transcribe() function.

        Args:
            model (str, optional): The Whisper model to use for transcription. Defaults to None.
            kwargs (dict, optional): Keyword arguments to pass to the transcribe() function. Defaults to {}.
        """
        if model != self.transcription_model:
            if model is not None:
                try:
                    import whisper as __tmp
                    import stable_whisper as whisper
                except ImportError:
                    logger.error(
                        'Missing packages. Run `pip install "manim-voiceover[transcribe]"` to be able to transcribe voiceovers.'
                    )

                prompt_ask_missing_extras(
                    ["whisper", "stable_whisper"],
                    "transcribe",
                    "SpeechService.set_transcription()",
                )
                self._whisper_model = whisper.load_model(model)
            else:
                self._whisper_model = None

        self.transcription_kwargs = kwargs

    def get_audio_basename(self, data: dict) -> str:
        dumped_data = json.dumps(data)
        data_hash = hashlib.sha256(dumped_data.encode("utf-8")).hexdigest()
        suffix = data_hash[:8]
        input_text = data["input_text"]
        input_text = remove_bookmarks(input_text)
        slug = slugify(input_text, max_length=50, word_boundary=True, save_order=True)
        ret = f"{slug}-{suffix}"
        return ret

    @abstractmethod
    def generate_from_text(
        self, text: str, cache_dir: str = None, path: str = None
    ) -> dict:
        """Implement this method for each speech service. Refer to `AzureService` for an example.

        Args:
            text (str): The text to synthesize speech from.
            cache_dir (str, optional): The output directory to save the audio file and data to. Defaults to None.
            path (str, optional): The path to save the audio file to. Defaults to None.

        Returns:
            dict: Output data dictionary. TODO: Define the format.
        """
        raise NotImplementedError

    def get_cached_result(self, input_data, cache_dir):
        json_path = os.path.join(cache_dir / DEFAULT_VOICEOVER_CACHE_JSON_FILENAME)
        if os.path.exists(json_path):
            json_data = json.load(open(json_path, "r"))
            for entry in json_data:
                if entry["input_data"] == input_data:
                    return entry
        return None

    def audio_callback(self, audio_path: str, data: dict, **kwargs):
        """Callback function for when the audio file is ready.
        Override this method to do something with the audio file, e.g. noise reduction.

        Args:
            audio_path (str): The path to the audio file.
            data (dict): The data dictionary.
        """
        pass


# ===== manimlib/tracker.py =====
class TimeInterpolator:
    def __init__(self, word_boundaries: List[dict]):
        self.x = []
        self.y = []
        for wb in word_boundaries:
            self.x.append(wb["text_offset"])
            self.y.append(wb["audio_offset"] / AUDIO_OFFSET_RESOLUTION)

        self.f = interp1d(self.x, self.y)

    def interpolate(self, distance: int) -> np.ndarray:
        try:
            return self.f(distance)
        except:
            logger.warning(
                "TimeInterpolator received weird input, there may be something wrong with the word boundaries."
            )
            return self.y[-1]
class VoiceoverTracker:
    """Class to track the progress of a voiceover in a scene."""

    def __init__(self, scene: scene, data: dict, cache_dir: str):
        """Initializes a VoiceoverTracker object.

        Args:
            scene (Scene): The scene to which the voiceover belongs.
            path (str): The path to the JSON file containing the voiceover data.
        """
        self.scene = scene
        self.data = data
        self.cache_dir = cache_dir
        self.duration = get_duration(Path(cache_dir) / self.data["final_audio"])
        # last_t = scene.last_t
        last_t = scene.renderer.time
        if last_t is None:
            last_t = 0
        self.start_t = last_t
        self.end_t = last_t + self.duration

        if "word_boundaries" in self.data:
            self._process_bookmarks()

    def _get_fallback_word_boundaries(self):
        """
        Returns dummy word boundaries assuming a linear mapping between
        text and audio. Used when word boundaries are not available.
        """
        input_text = remove_bookmarks(self.data["input_text"])
        return [
            {
                "audio_offset": 0,
                "text_offset": 0,
                "word_length": len(input_text),
                "text": self.data["input_text"],
                "boundary_type": "Word",
            },
            {
                "audio_offset": self.duration * AUDIO_OFFSET_RESOLUTION,
                "text_offset": len(input_text),
                "word_length": 1,
                "text": ".",
                "boundary_type": "Word",
            },
        ]

    def _process_bookmarks(self) -> None:
        self.bookmark_times = {}
        self.bookmark_distances = {}

        word_boundaries = self.data["word_boundaries"]
        if not word_boundaries or len(word_boundaries) < 2:
            logger.warning(
                f"Word boundaries for voiceover {self.data['input_text']} are not "
                "available or are insufficient. Using fallback word boundaries."
            )
            word_boundaries = self._get_fallback_word_boundaries()

        self.time_interpolator = TimeInterpolator(word_boundaries)

        net_text_len = len(remove_bookmarks(self.data["input_text"]))
        if "transcribed_text" in self.data:
            transcribed_text_len = len(self.data["transcribed_text"].strip())
        else:
            transcribed_text_len = net_text_len

        self.input_text = self.data["input_text"]
        self.content = ""

        # Mark bookmark distances
        # parts = re.split("(<bookmark .*/>)", self.input_text)
        parts = re.split(r"(<bookmark\s*mark\s*=[\'\"]\w*[\"\']\s*/>)", self.input_text)
        for p in parts:
            matched = re.match(r"<bookmark\s*mark\s*=[\'\"](.*)[\"\']\s*/>", p)
            if matched:
                self.bookmark_distances[matched.group(1)] = len(self.content)
            else:
                self.content += p

        for mark, dist in self.bookmark_distances.items():
            # Normalize text offset
            elapsed = self.time_interpolator.interpolate(
                dist * transcribed_text_len / net_text_len
            )
            self.bookmark_times[mark] = self.start_t + elapsed

    def get_remaining_duration(self, buff: float = 0.0) -> float:
        """Returns the remaining duration of the voiceover.

        Args:
            buff (float, optional): A buffer to add to the remaining duration. Defaults to 0.

        Returns:
            int: The remaining duration of the voiceover in seconds.
        """
        # result= max(self.end_t - self.scene.last_t, 0)
        result = max(self.end_t - self.scene.renderer.time + buff, 0)
        # print(result)
        return result

    def _check_bookmarks(self):
        if not hasattr(self, "bookmark_times"):
            raise Exception(
                "Word boundaries are required for timing with bookmarks. "
                "Manim Voiceover currently supports auto-transcription using OpenAI Whisper, "
                "but this is not enabled for each speech service by default. "
                "You can enable it by setting transcription_model='base' in your speech service initialization. "
                "If the performance of the base model is not satisfactory, you can use one of the larger models. "
                "See https://github.com/openai/whisper for a list of all the available models."
            )

    def time_until_bookmark(
        self, mark: str, buff: int = 0, limit: Optional[int] = None
    ) -> int:
        """Returns the time until a bookmark.

        Args:
            mark (str): The `mark` attribute of the bookmark to count up to.
            buff (int, optional): A buffer to add to the remaining duration, in seconds. Defaults to 0.
            limit (Optional[int], optional): A maximum value to return. Defaults to None.

        Returns:
            int:
        """
        self._check_bookmarks()
        if not mark in self.bookmark_times:
            raise Exception("There is no <bookmark mark='%s' />" % mark)
        result = max(self.bookmark_times[mark] - self.scene.renderer.time + buff, 0)
        if limit is not None:
            result = min(limit, result)
        return result


# =========================================
# Part 2: Video script helper definitions
# =========================================


# ===== video/AC_Fundamentals/Lecture_1_ACContext/ACContext1_Modified.py =====
def create_haze_around_mobject(
    mobject,
    haze_color=YELLOW,
    haze_radius=0.5,
    num_layers=20,
    max_opacity=0.3,
    center=None
):
    """
    Create a haze/glow effect around the edges of any mobject.
    Creates concentric outlines that extend outward from the mobject's boundary.
    
    Parameters:
    -----------
    mobject : Mobject
        The mobject to create haze around
    haze_color : ManimColor, default=YELLOW
        Color of the haze
    haze_radius : float, default=0.5
        Distance the haze extends outward from the mobject (in Manim units)
    num_layers : int, default=20
        Number of layers in the haze (more = smoother but slower)
    max_opacity : float, default=0.3
        Maximum opacity of the haze (0-1)
    center : Vect3, optional
        Center point for the haze. If None, uses mobject.get_center()
    
    Returns:
    --------
    Group
        A group of haze layers that can be added to the scene
    """
    if center is None:
        center = mobject.get_center()
    
    # Get mobject dimensions
    width = mobject.get_width()
    height = mobject.get_height()
    max_dim = max(width, height, 0.1)  # Avoid division by zero
    
    # Calculate scale factors for haze layers
    # Each layer extends outward by a fraction of haze_radius
    base_scale = 1.0
    max_scale = 1.0 + (2 * haze_radius / max_dim)
    
    # Use Group instead of VGroup to support Groups containing ImageMobjects
    haze_layers = Group()
    
    # Check if mobject is a VMobject (has stroke/fill capabilities)
    from manimlib.mobject.types.vectorized_mobject import VMobject
    is_vmobject = isinstance(mobject, VMobject)
    
    for i in range(num_layers):
        t = i / (num_layers - 1) if num_layers > 1 else 0  # 0 to 1
        
        # Scale factor: increases from base_scale to max_scale
        scale_factor = base_scale + t * (max_scale - base_scale)
        
        # Opacity: starts at max_opacity near the mobject, fades to 0 at outer edge
        # Use exponential decay for smooth fade
        opacity = max_opacity * (1 - t) ** 2  # Quadratic decay
        
        if is_vmobject:
            # For VMobjects: create stroke-only outline
            haze_layer = mobject.copy()
            haze_layer.scale(scale_factor, about_point=center)
            # Make it stroke-only (no fill)
            haze_layer.set_fill(opacity=0, recurse=True)
            haze_layer.set_stroke(
                color=haze_color,
                width=2.0,  # Thick stroke for visibility
                opacity=opacity,
                recurse=True
            )
        else:
            # For Groups/Images: create a Rectangle outline around bounding box
            # Get bounding box corners
            corners = mobject.get_corner(UL), mobject.get_corner(UR), \
                     mobject.get_corner(DL), mobject.get_corner(DR)
            # Calculate expanded bounding box
            expanded_width = width * scale_factor
            expanded_height = height * scale_factor
            haze_layer = Rectangle(
                width=expanded_width,
                height=expanded_height,
                stroke_color=haze_color,
                stroke_width=2.0,
                stroke_opacity=opacity,
                fill_opacity=0
            )
            haze_layer.move_to(center)
        
        # Ensure it's behind the original mobject
        original_z = mobject.z_index if hasattr(mobject, 'z_index') else 0
        haze_layer.set_z_index(original_z - 1 - i)
        
        # Preserve fix_in_frame if original has it
        if hasattr(mobject, 'is_fixed_in_frame') and mobject.is_fixed_in_frame:
            haze_layer.fix_in_frame()
        
        haze_layers.add(haze_layer)
    
    return haze_layers


# ===== video/AC_Fundamentals/Lecture_1_ACContext/ACContext3_New.py =====
def create_3d_wire_highlight(wire_tubes_group, highlight_color=YELLOW, glow_radius=0.12, num_layers=4, max_opacity=0.5):
    """
    Create a 3D highlight that follows the wire path by creating glow layers around each wire segment.
    
    Parameters:
    -----------
    wire_tubes_group : Group
        Group of Cylinder objects representing the wire
    highlight_color : ManimColor, default=YELLOW
        Color of the highlight
    glow_radius : float, default=0.12
        Additional radius of the glow around each wire segment
    num_layers : int, default=4
        Number of glow layers (more = smoother but slower)
    max_opacity : float, default=0.5
        Maximum opacity of the highlight (0-1)
    
    Returns:
    --------
    Group
        A group of glow layers that can be animated
    """
    highlight_group = Group()
    
    # For each wire segment (Cylinder) in the group
    for wire_segment in wire_tubes_group.submobjects:
        if not isinstance(wire_segment, Cylinder):
            continue
        
        # Get the wire segment's properties
        wire_center = wire_segment.get_center()
        wire_radius = wire_segment.radius
        wire_height = wire_segment.height
        
        # Get the axis/direction of the cylinder
        # Try to get axis from the cylinder, or infer from position
        wire_axis = OUT  # Default
        if hasattr(wire_segment, 'axis'):
            wire_axis = wire_segment.axis
        else:
            # Try to infer from the cylinder's orientation
            # Get two points along the cylinder to determine direction
            try:
                # Use the cylinder's points to determine axis
                points = wire_segment.get_points()
                if len(points) > 1:
                    # Find the direction by looking at the cylinder's structure
                    # Cylinders are typically oriented along their height
                    # We can use the first and last points or center + height direction
                    direction = normalize(points[-1] - points[0])
                    if get_norm(direction) > 0.1:
                        wire_axis = direction
            except:
                pass
        
        # Create multiple glow layers around this segment
        for layer_idx in range(num_layers):
            # Calculate opacity for this layer (fades from center outward)
            t = layer_idx / (num_layers - 1) if num_layers > 1 else 0
            layer_opacity = max_opacity * (1.0 - t * 0.7)  # Fade outward but not completely
            
            # Calculate radius for this layer (increases outward)
            layer_radius = wire_radius + glow_radius * t
            
            # Create a slightly larger cylinder for the glow with same orientation
            glow_cylinder = Cylinder(
                radius=layer_radius,
                height=wire_height,
                axis=wire_axis,
                color=highlight_color,
                resolution=(8, 4)  # Lower resolution for performance
            )
            
            # Position it at the same location as the wire segment
            glow_cylinder.move_to(wire_center)
            
            # Copy the wire segment's rotation matrix to match orientation exactly
            try:
                # Get the rotation matrix from the original
                if hasattr(wire_segment, 'get_rotation_matrix'):
                    rot_matrix = wire_segment.get_rotation_matrix()
                    glow_cylinder.apply_matrix(rot_matrix)
                elif hasattr(wire_segment, 'rotation_matrix'):
                    glow_cylinder.apply_matrix(wire_segment.rotation_matrix)
            except:
                # If we can't copy rotation, the axis parameter should be enough
                pass
            
            glow_cylinder.set_opacity(layer_opacity)
            glow_cylinder.apply_depth_test()
            highlight_group.add(glow_cylinder)
    
    return highlight_group
def create_3d_field_arrow_highlight(field_arrows_group, highlight_color=YELLOW, glow_radius=0.08, num_layers=3, max_opacity=0.4):
    """
    Create a 3D highlight around each magnetic field arrow.
    
    Parameters:
    -----------
    field_arrows_group : Group
        Group of SimpleFieldArrow3D objects
    highlight_color : ManimColor, default=YELLOW
        Color of the highlight
    glow_radius : float, default=0.08
        Additional radius for the glow around arrowheads
    num_layers : int, default=3
        Number of glow layers (more = smoother but slower)
    max_opacity : float, default=0.4
        Maximum opacity of the highlight (0-1)
    
    Returns:
    --------
    Group
        A group of glow layers that can be animated
    """
    highlight_group = Group()
    
    # For each field arrow in the group
    for field_arrow in field_arrows_group.submobjects:
        if not isinstance(field_arrow, SimpleFieldArrow3D):
            continue
        
        # Get arrow properties
        arrow_start = field_arrow.start
        arrow_end = field_arrow.end
        arrow_direction = normalize(arrow_end - arrow_start)
        arrow_length = get_norm(arrow_end - arrow_start)
        
        if arrow_length < 0.001:
            continue
        
        # Highlight the arrowhead (3D cone)
        if hasattr(field_arrow, 'arrowhead_group') and len(field_arrow.arrowhead_group.submobjects) > 0:
            arrowhead_cone = field_arrow.arrowhead_group.submobjects[0] if len(field_arrow.arrowhead_group.submobjects) > 0 else None
            
            if arrowhead_cone is not None:
                # Create glow layers around the arrowhead
                arrow_tip_radius = field_arrow.arrow_tip_radius
                
                for layer_idx in range(num_layers):
                    t = layer_idx / (num_layers - 1) if num_layers > 1 else 0
                    layer_opacity = max_opacity * (1.0 - t * 0.7)
                    layer_radius = arrow_tip_radius + glow_radius * t
                    
                    # Create a slightly larger cone for the glow
                    glow_cone = Arrow3D(
                        start=arrow_end - arrow_direction * field_arrow.arrow_tip_height * 0.5,
                        end=arrow_end,
                        thickness=0.02,
                        height=field_arrow.arrow_tip_height,
                        base_radius=layer_radius,
                        color=highlight_color,
                        resolution=12
                    ).cone
                    
                    glow_cone.move_to(arrow_end)
                    glow_cone.set_opacity(layer_opacity)
                    glow_cone.apply_depth_test()
                    highlight_group.add(glow_cone)
        
        # Highlight the tail (create glow cylinders along the tail path)
        if hasattr(field_arrow, 'tail_segments') and len(field_arrow.tail_segments.submobjects) > 0:
            # Get tail start and end positions
            tail_start = arrow_start
            tail_end = arrow_end - arrow_direction * field_arrow.arrow_tip_height
            
            tail_length = get_norm(tail_end - tail_start)
            if tail_length > 0.001:
                # Create glow cylinders along the tail
                num_tail_glow_segments = 8
                for i in range(num_tail_glow_segments):
                    t_start = i / num_tail_glow_segments
                    t_end = (i + 1) / num_tail_glow_segments
                    
                    segment_start = tail_start + arrow_direction * (tail_length * t_start)
                    segment_end = tail_start + arrow_direction * (tail_length * t_end)
                    segment_center = (segment_start + segment_end) / 2
                    segment_length = get_norm(segment_end - segment_start)
                    
                    # Opacity fades along the tail
                    opacity = max_opacity * (1.0 - t_start * 0.5)
                    
                    # Create a thin glow cylinder for this tail segment
                    glow_cylinder = Cylinder(
                        radius=glow_radius * 0.5,
                        height=segment_length,
                        axis=arrow_direction,
                        color=highlight_color,
                        resolution=(6, 3)
                    )
                    glow_cylinder.move_to(segment_center)
                    glow_cylinder.set_opacity(opacity)
                    glow_cylinder.apply_depth_test()
                    highlight_group.add(glow_cylinder)
    
    return highlight_group


# ===== video/AC_Fundamentals/Lecture_2_Generation/ACGeneration.py =====
def create_3d_wire_highlight(wire_tubes_group, highlight_color=YELLOW, glow_radius=0.12, num_layers=4, max_opacity=0.5):
    """
    Create a 3D highlight that follows the wire path by creating glow layers around each wire segment.
    
    Parameters:
    -----------
    wire_tubes_group : Group
        Group of Cylinder objects representing the wire
    highlight_color : ManimColor, default=YELLOW
        Color of the highlight
    glow_radius : float, default=0.12
        Additional radius of the glow around each wire segment
    num_layers : int, default=4
        Number of glow layers (more = smoother but slower)
    max_opacity : float, default=0.5
        Maximum opacity of the highlight (0-1)
    
    Returns:
    --------
    Group
        A group of glow layers that can be animated
    """
    highlight_group = Group()
    
    # For each wire segment (Cylinder) in the group
    for wire_segment in wire_tubes_group.submobjects:
        if not isinstance(wire_segment, Cylinder):
            continue
        
        # Get the wire segment's properties
        wire_center = wire_segment.get_center()
        wire_radius = wire_segment.radius
        wire_height = wire_segment.height
        
        # Get the axis/direction of the cylinder
        # Try to get axis from the cylinder, or infer from position
        wire_axis = OUT  # Default
        if hasattr(wire_segment, 'axis'):
            wire_axis = wire_segment.axis
        else:
            # Try to infer from the cylinder's orientation
            # Get two points along the cylinder to determine direction
            try:
                # Use the cylinder's points to determine axis
                points = wire_segment.get_points()
                if len(points) > 1:
                    # Find the direction by looking at the cylinder's structure
                    # Cylinders are typically oriented along their height
                    # We can use the first and last points or center + height direction
                    direction = normalize(points[-1] - points[0])
                    if get_norm(direction) > 0.1:
                        wire_axis = direction
            except:
                pass
        
        # Create multiple glow layers around this segment
        for layer_idx in range(num_layers):
            # Calculate opacity for this layer (fades from center outward)
            t = layer_idx / (num_layers - 1) if num_layers > 1 else 0
            layer_opacity = max_opacity * (1.0 - t * 0.7)  # Fade outward but not completely
            
            # Calculate radius for this layer (increases outward)
            layer_radius = wire_radius + glow_radius * t
            
            # Create a slightly larger cylinder for the glow with same orientation
            glow_cylinder = Cylinder(
                radius=layer_radius,
                height=wire_height,
                axis=wire_axis,
                color=highlight_color,
                resolution=(8, 4)  # Lower resolution for performance
            )
            
            # Position it at the same location as the wire segment
            glow_cylinder.move_to(wire_center)
            
            # Copy the wire segment's rotation matrix to match orientation exactly
            try:
                # Get the rotation matrix from the original
                if hasattr(wire_segment, 'get_rotation_matrix'):
                    rot_matrix = wire_segment.get_rotation_matrix()
                    glow_cylinder.apply_matrix(rot_matrix)
                elif hasattr(wire_segment, 'rotation_matrix'):
                    glow_cylinder.apply_matrix(wire_segment.rotation_matrix)
            except:
                # If we can't copy rotation, the axis parameter should be enough
                pass
            
            glow_cylinder.set_opacity(layer_opacity)
            glow_cylinder.apply_depth_test()
            highlight_group.add(glow_cylinder)
    
    return highlight_group


# ===== video/AC_Fundamentals/Lecture_4_Phasors1/phas1.py =====
def DrawBorderThenFillVGroup(mob, run_time=1.0, **kwargs):
    """Apply DrawBorderThenFill to a single VMobject or to each VMobject in a Group/VGroup."""
    def get_vmobject_leaves(m):
        if not isinstance(m, VMobject):
            return [leaf for sm in m.submobjects for leaf in get_vmobject_leaves(sm)]
        children = [s for s in m.submobjects if isinstance(s, VMobject)]
        if not children:
            return [m]
        return [leaf for c in children for leaf in get_vmobject_leaves(c)]

    leaves = get_vmobject_leaves(mob)
    if not leaves:
        raise ValueError("No VMobject leaves in mobject")
    if len(leaves) == 1:
        return DrawBorderThenFill(leaves[0], run_time=run_time, **kwargs)
    return AnimationGroup(
        *[DrawBorderThenFill(leaf, run_time=run_time, **kwargs) for leaf in leaves],
        lag_ratio=0
    )


# ===== video/AC_Fundamentals/Lecture_5_Impedance/impedance.py =====
def DrawBorderThenFillVGroup(mob, run_time=1.0, **kwargs):
    """Apply DrawBorderThenFill to a single VMobject or to each VMobject in a Group/VGroup."""
    def get_vmobject_leaves(m):
        if not isinstance(m, VMobject):
            return [leaf for sm in m.submobjects for leaf in get_vmobject_leaves(sm)]
        children = [s for s in m.submobjects if isinstance(s, VMobject)]
        if not children:
            return [m]
        return [leaf for c in children for leaf in get_vmobject_leaves(c)]

    leaves = get_vmobject_leaves(mob)
    if not leaves:
        raise ValueError("No VMobject leaves in mobject")
    if len(leaves) == 1:
        return DrawBorderThenFill(leaves[0], run_time=run_time, **kwargs)
    return AnimationGroup(
        *[DrawBorderThenFill(leaf, run_time=run_time, **kwargs) for leaf in leaves],
        lag_ratio=0
    )


# ===== video/AC_Fundamentals/Lecture_6_Power/power.py =====
def align_by_tex(mob, reference_mob, tex_substring="="):
    """
    Shift mob horizontally so that its part matching tex_substring (e.g. "=")
    has the same x-coordinate as that part in reference_mob.
    Useful for stacking equations with aligned equals signs.
    Returns mob (for chaining).
    """
    if not hasattr(reference_mob, "get_part_by_tex") or not hasattr(mob, "get_part_by_tex"):
        return mob
    try:
        ref_part = reference_mob.get_part_by_tex(tex_substring)
        mob_part = mob.get_part_by_tex(tex_substring)
    except (IndexError, KeyError, TypeError):
        return mob
    if ref_part is None or mob_part is None:
        return mob
    dx = ref_part.get_center()[0] - mob_part.get_center()[0]
    mob.shift(RIGHT * dx)
    return mob
def DrawBorderThenFillVGroup(mob, run_time=1.0, **kwargs):
    """Apply DrawBorderThenFill to a single VMobject or to each VMobject in a Group/VGroup."""
    def get_vmobject_leaves(m):
        if not isinstance(m, VMobject):
            return [leaf for sm in m.submobjects for leaf in get_vmobject_leaves(sm)]
        children = [s for s in m.submobjects if isinstance(s, VMobject)]
        if not children:
            return [m]
        return [leaf for c in children for leaf in get_vmobject_leaves(c)]

    leaves = get_vmobject_leaves(mob)
    if not leaves:
        raise ValueError("No VMobject leaves in mobject")
    if len(leaves) == 1:
        return DrawBorderThenFill(leaves[0], run_time=run_time, **kwargs)
    return AnimationGroup(
        *[DrawBorderThenFill(leaf, run_time=run_time, **kwargs) for leaf in leaves],
        lag_ratio=0
    )
def UnDrawBorderThenFadeFillVGroup(mob, run_time=1.0, **kwargs):
    """Apply UnDrawBorderThenFadeFill to each VMobject leaf in a Group/VGroup (reverse of DrawBorderThenFillVGroup)."""
    def get_vmobject_leaves(m):
        if not isinstance(m, VMobject):
            return [leaf for sm in m.submobjects for leaf in get_vmobject_leaves(sm)]
        children = [s for s in m.submobjects if isinstance(s, VMobject)]
        if not children:
            return [m]
        return [leaf for c in children for leaf in get_vmobject_leaves(c)]

    leaves = get_vmobject_leaves(mob)
    if not leaves:
        return AnimationGroup()
    return AnimationGroup(
        *[UnDrawBorderThenFadeFill(leaf, run_time=run_time, **kwargs) for leaf in leaves],
        lag_ratio=0
    )


# ===== video/AC_Fundamentals/Lecture_6_Power/power_thumbnail.py =====
def align_by_tex(mob, reference_mob, tex_substring="="):
    """
    Shift mob horizontally so that its part matching tex_substring (e.g. "=")
    has the same x-coordinate as that part in reference_mob.
    Useful for stacking equations with aligned equals signs.
    Returns mob (for chaining).
    """
    if not hasattr(reference_mob, "get_part_by_tex") or not hasattr(mob, "get_part_by_tex"):
        return mob
    try:
        ref_part = reference_mob.get_part_by_tex(tex_substring)
        mob_part = mob.get_part_by_tex(tex_substring)
    except (IndexError, KeyError, TypeError):
        return mob
    if ref_part is None or mob_part is None:
        return mob
    dx = ref_part.get_center()[0] - mob_part.get_center()[0]
    mob.shift(RIGHT * dx)
    return mob


# ===== video/AC_Fundamentals/Lecture_7_Resonance/resonance.py =====
def align_by_tex(mob, reference_mob, tex_substring="="):
    """Shift mob so its part matching tex_substring aligns with that in reference_mob (e.g. '=')."""
    if not hasattr(reference_mob, "get_part_by_tex") or not hasattr(mob, "get_part_by_tex"):
        return mob
    try:
        ref_part = reference_mob.get_part_by_tex(tex_substring)
        mob_part = mob.get_part_by_tex(tex_substring)
    except (IndexError, KeyError, TypeError):
        return mob
    if ref_part is None or mob_part is None:
        return mob
    dx = ref_part.get_center()[0] - mob_part.get_center()[0]
    mob.shift(RIGHT * dx)
    return mob
def set_arrow3d_opacity(arrow, opacity):
    """Set opacity on every part of an Arrow3D (avoids 3D bug)."""
    arrow.set_opacity(opacity)
    if hasattr(arrow, "shaft") and arrow.shaft is not None:
        arrow.shaft.set_opacity(opacity)
    if hasattr(arrow, "cone") and arrow.cone is not None:
        arrow.cone.set_opacity(opacity)
        if hasattr(arrow.cone, "cone_surface"):
            arrow.cone.cone_surface.set_opacity(opacity)
        if hasattr(arrow.cone, "base_cap"):
            arrow.cone.base_cap.set_opacity(opacity)
def DrawBorderThenFillVGroup(mob, run_time=1.0, **kwargs):
    """Apply DrawBorderThenFill to a single VMobject or to each VMobject in a Group/VGroup."""
    def get_vmobject_leaves(m):
        if not isinstance(m, VMobject):
            return [leaf for sm in m.submobjects for leaf in get_vmobject_leaves(sm)]
        children = [s for s in m.submobjects if isinstance(s, VMobject)]
        if not children:
            return [m]
        return [leaf for c in children for leaf in get_vmobject_leaves(c)]

    leaves = get_vmobject_leaves(mob)
    if not leaves:
        raise ValueError("No VMobject leaves in mobject")
    if len(leaves) == 1:
        return DrawBorderThenFill(leaves[0], run_time=run_time, **kwargs)
    return AnimationGroup(
        *[DrawBorderThenFill(leaf, run_time=run_time, **kwargs) for leaf in leaves],
        lag_ratio=0
    )
def UnDrawBorderThenFadeFillVGroup(mob, run_time=1.0, **kwargs):
    """Apply UnDrawBorderThenFadeFill to each VMobject leaf in a Group/VGroup (reverse of DrawBorderThenFillVGroup)."""
    def get_vmobject_leaves(m):
        if not isinstance(m, VMobject):
            return [leaf for sm in m.submobjects for leaf in get_vmobject_leaves(sm)]
        children = [s for s in m.submobjects if isinstance(s, VMobject)]
        if not children:
            return [m]
        return [leaf for c in children for leaf in get_vmobject_leaves(c)]

    leaves = get_vmobject_leaves(mob)
    if not leaves:
        return AnimationGroup()
    return AnimationGroup(
        *[UnDrawBorderThenFadeFill(leaf, run_time=run_time, **kwargs) for leaf in leaves],
        lag_ratio=0
    )
def create_plate_box(width, height, thickness, plate_color):
    """Create a 3D box for a capacitor plate (Impedance2 style)."""
    box = Group()

    def front_face(u, v):
        return np.array([u, -thickness / 2, v])

    def back_face(u, v):
        return np.array([u, thickness / 2, v])

    def top_face(u, v):
        return np.array([u, v, height / 2])

    def bottom_face(u, v):
        return np.array([u, v, -height / 2])

    def left_face(u, v):
        return np.array([-width / 2, u, v])

    def right_face(u, v):
        return np.array([width / 2, u, v])

    for uv_func, u_r, v_r in [
        (front_face, (-width / 2, width / 2), (-height / 2, height / 2)),
        (back_face, (-width / 2, width / 2), (-height / 2, height / 2)),
        (top_face, (-width / 2, width / 2), (-thickness / 2, thickness / 2)),
        (bottom_face, (-width / 2, width / 2), (-thickness / 2, thickness / 2)),
        (left_face, (-thickness / 2, thickness / 2), (-height / 2, height / 2)),
        (right_face, (-thickness / 2, thickness / 2), (-height / 2, height / 2)),
    ]:
        face = ParametricSurface(
            uv_func=uv_func, u_range=u_r, v_range=v_r,
            resolution=(12, 12), color=plate_color
        )
        face.set_shading(reflectiveness=0.9, gloss=0.8, shadow=0.3)
        box.add(face)
    return box
def build_rlc_circuit(circuit_center):
    """Build series RLC circuit diagram (same as Resonance1/2). Returns a Group."""
    PI = np.pi
    wire_length_rlc = 4.2
    wire_spacing_rlc = 2.5
    wire_y_top_rlc = circuit_center[1] + wire_spacing_rlc / 2
    wire_y_bottom_rlc = circuit_center[1] - wire_spacing_rlc / 2
    wire_x_left_rlc = circuit_center[0] - wire_length_rlc / 2
    wire_x_right_rlc = circuit_center[0] + wire_length_rlc / 2
    ac_pos_rlc = np.array([wire_x_left_rlc, circuit_center[1], 0])
    resistor_pos_rlc = np.array([wire_x_right_rlc, circuit_center[1], 0])
    ac_radius_rlc = 0.35
    res_w_rlc = 0.35
    res_h_rlc = 0.7
    ac_circle_rlc = Circle(
        radius=ac_radius_rlc,
        stroke_color=WHITE,
        stroke_width=3,
        fill_opacity=0,
    ).move_to(ac_pos_rlc)
    wave_pts_rlc = []
    for i in range(40):
        t = i / 39
        wave_pts_rlc.append([
            (t - 0.5) * ac_radius_rlc * 1.6,
            0.5 * ac_radius_rlc * np.sin(2 * PI * t),
            0,
        ])
    ac_wave_rlc = VMobject().set_points_as_corners(wave_pts_rlc).set_stroke(
        color=TEAL, width=3
    ).move_to(ac_pos_rlc)
    ac_source_rlc = VGroup(ac_circle_rlc, ac_wave_rlc)
    for m in ac_source_rlc:
        m.fix_in_frame()
    right_conn_top_rlc = Line(
        np.array([wire_x_right_rlc, wire_y_top_rlc, 0]),
        np.array([wire_x_right_rlc, resistor_pos_rlc[1] + res_h_rlc / 2, 0]),
        stroke_color=WHITE, stroke_width=3,
    )
    right_conn_bot_rlc = Line(
        np.array([wire_x_right_rlc, resistor_pos_rlc[1] - res_h_rlc / 2, 0]),
        np.array([wire_x_right_rlc, wire_y_bottom_rlc, 0]),
        stroke_color=WHITE, stroke_width=3,
    )
    left_conn_top_rlc = Line(
        np.array([wire_x_left_rlc, wire_y_top_rlc, 0]),
        np.array([wire_x_left_rlc, ac_pos_rlc[1] + ac_radius_rlc, 0]),
        stroke_color=WHITE, stroke_width=3,
    )
    left_conn_bot_rlc = Line(
        np.array([wire_x_left_rlc, ac_pos_rlc[1] - ac_radius_rlc, 0]),
        np.array([wire_x_left_rlc, wire_y_bottom_rlc, 0]),
        stroke_color=WHITE, stroke_width=3,
    )
    resistor_rlc = VGroup(
        Line(np.array([-res_w_rlc / 2, -res_h_rlc / 2, 0]), np.array([res_w_rlc / 2, -res_h_rlc / 2, 0]), stroke_color=WHITE, stroke_width=2),
        Line(np.array([-res_w_rlc / 2, res_h_rlc / 2, 0]), np.array([res_w_rlc / 2, res_h_rlc / 2, 0]), stroke_color=WHITE, stroke_width=2),
        Line(np.array([-res_w_rlc / 2, -res_h_rlc / 2, 0]), np.array([-res_w_rlc / 2, res_h_rlc / 2, 0]), stroke_color=WHITE, stroke_width=2),
        Line(np.array([res_w_rlc / 2, -res_h_rlc / 2, 0]), np.array([res_w_rlc / 2, res_h_rlc / 2, 0]), stroke_color=WHITE, stroke_width=2),
    )
    resistor_rlc.move_to(resistor_pos_rlc)
    cap_center_x_rlc = circuit_center[0]
    ind_center_x_rlc = circuit_center[0]
    cap_gap_rlc = 0.28
    ind_gap_rlc = 0.85
    plate_h_rlc = 0.45
    top_wire_left_rlc = Line(
        np.array([wire_x_left_rlc, wire_y_top_rlc, 0]),
        np.array([cap_center_x_rlc - cap_gap_rlc / 2, wire_y_top_rlc, 0]),
        stroke_color=WHITE, stroke_width=3,
    )
    top_wire_right_rlc = Line(
        np.array([cap_center_x_rlc + cap_gap_rlc / 2, wire_y_top_rlc, 0]),
        np.array([wire_x_right_rlc, wire_y_top_rlc, 0]),
        stroke_color=WHITE, stroke_width=3,
    )
    cap_line1_rlc = Line(
        np.array([cap_center_x_rlc - cap_gap_rlc / 2, wire_y_top_rlc - plate_h_rlc / 2, 0]),
        np.array([cap_center_x_rlc - cap_gap_rlc / 2, wire_y_top_rlc + plate_h_rlc / 2, 0]),
        stroke_color=WHITE, stroke_width=3,
    )
    cap_line2_rlc = Line(
        np.array([cap_center_x_rlc + cap_gap_rlc / 2, wire_y_top_rlc - plate_h_rlc / 2, 0]),
        np.array([cap_center_x_rlc + cap_gap_rlc / 2, wire_y_top_rlc + plate_h_rlc / 2, 0]),
        stroke_color=WHITE, stroke_width=3,
    )
    capacitor_rlc = VGroup(cap_line1_rlc, cap_line2_rlc)
    ind_r_rlc = ind_gap_rlc / 6
    bottom_wire_left_rlc = Line(
        np.array([wire_x_left_rlc, wire_y_bottom_rlc, 0]),
        np.array([ind_center_x_rlc - ind_gap_rlc / 2, wire_y_bottom_rlc, 0]),
        stroke_color=WHITE, stroke_width=3,
    )
    bottom_wire_right_rlc = Line(
        np.array([ind_center_x_rlc + ind_gap_rlc / 2, wire_y_bottom_rlc, 0]),
        np.array([wire_x_right_rlc, wire_y_bottom_rlc, 0]),
        stroke_color=WHITE, stroke_width=3,
    )
    arc_cents_rlc = [
        np.array([ind_center_x_rlc - ind_gap_rlc / 2 + ind_r_rlc, wire_y_bottom_rlc, 0]),
        np.array([ind_center_x_rlc, wire_y_bottom_rlc, 0]),
        np.array([ind_center_x_rlc + ind_gap_rlc / 2 - ind_r_rlc, wire_y_bottom_rlc, 0]),
    ]
    arcs_rlc = [
        Arc(start_angle=0, angle=PI, radius=ind_r_rlc, n_components=12, arc_center=ac).set_stroke(WHITE, width=3)
        for ac in arc_cents_rlc
    ]
    inductor_rlc = Group(*arcs_rlc)
    for mob in [
        top_wire_left_rlc, top_wire_right_rlc, cap_line1_rlc, cap_line2_rlc,
        bottom_wire_left_rlc, bottom_wire_right_rlc,
        right_conn_top_rlc, right_conn_bot_rlc,
        left_conn_top_rlc, left_conn_bot_rlc,
        resistor_rlc,
    ] + arcs_rlc:
        mob.fix_in_frame()
    return Group(
        ac_source_rlc,
        left_conn_top_rlc, left_conn_bot_rlc,
        top_wire_left_rlc, top_wire_right_rlc,
        capacitor_rlc,
        right_conn_top_rlc, right_conn_bot_rlc,
        resistor_rlc,
        bottom_wire_left_rlc, bottom_wire_right_rlc,
        inductor_rlc,
    )


# ===== video/AC_Fundamentals/Lecture_7_Resonance/resonance0.py =====
def DrawBorderThenFillVGroup(mob, run_time=1.0, **kwargs):
    def get_vmobject_leaves(m):
        if not isinstance(m, VMobject):
            return [leaf for sm in m.submobjects for leaf in get_vmobject_leaves(sm)]
        children = [s for s in m.submobjects if isinstance(s, VMobject)]
        if not children:
            return [m]
        return [leaf for c in children for leaf in get_vmobject_leaves(c)]
    leaves = get_vmobject_leaves(mob)
    if not leaves:
        raise ValueError("No VMobject leaves in mobject")
    if len(leaves) == 1:
        return DrawBorderThenFill(leaves[0], run_time=run_time, **kwargs)
    return AnimationGroup(
        *[DrawBorderThenFill(leaf, run_time=run_time, **kwargs) for leaf in leaves],
        lag_ratio=0
    )
def build_rlc_circuit(circuit_center):
    """Series RLC circuit diagram (same as Resonance1 / resonance3)."""
    PI = np.pi
    wire_length_rlc = 4.2
    wire_spacing_rlc = 2.5
    wire_y_top_rlc = circuit_center[1] + wire_spacing_rlc / 2
    wire_y_bottom_rlc = circuit_center[1] - wire_spacing_rlc / 2
    wire_x_left_rlc = circuit_center[0] - wire_length_rlc / 2
    wire_x_right_rlc = circuit_center[0] + wire_length_rlc / 2
    ac_pos_rlc = np.array([wire_x_left_rlc, circuit_center[1], 0])
    resistor_pos_rlc = np.array([wire_x_right_rlc, circuit_center[1], 0])
    ac_radius_rlc = 0.35
    res_w_rlc = 0.35
    res_h_rlc = 0.7
    ac_circle_rlc = Circle(radius=ac_radius_rlc, stroke_color=WHITE, stroke_width=3, fill_opacity=0).move_to(ac_pos_rlc)
    wave_pts_rlc = []
    for i in range(40):
        t = i / 39
        wave_pts_rlc.append([(t - 0.5) * ac_radius_rlc * 1.6, 0.5 * ac_radius_rlc * np.sin(2 * PI * t), 0])
    ac_wave_rlc = VMobject().set_points_as_corners(wave_pts_rlc).set_stroke(color=TEAL, width=3).move_to(ac_pos_rlc)
    ac_source_rlc = VGroup(ac_circle_rlc, ac_wave_rlc)
    for m in ac_source_rlc:
        m.fix_in_frame()
    right_conn_top_rlc = Line(
        np.array([wire_x_right_rlc, wire_y_top_rlc, 0]),
        np.array([wire_x_right_rlc, resistor_pos_rlc[1] + res_h_rlc / 2, 0]),
        stroke_color=WHITE, stroke_width=3,
    )
    right_conn_bot_rlc = Line(
        np.array([wire_x_right_rlc, resistor_pos_rlc[1] - res_h_rlc / 2, 0]),
        np.array([wire_x_right_rlc, wire_y_bottom_rlc, 0]),
        stroke_color=WHITE, stroke_width=3,
    )
    left_conn_top_rlc = Line(
        np.array([wire_x_left_rlc, wire_y_top_rlc, 0]),
        np.array([wire_x_left_rlc, ac_pos_rlc[1] + ac_radius_rlc, 0]),
        stroke_color=WHITE, stroke_width=3,
    )
    left_conn_bot_rlc = Line(
        np.array([wire_x_left_rlc, ac_pos_rlc[1] - ac_radius_rlc, 0]),
        np.array([wire_x_left_rlc, wire_y_bottom_rlc, 0]),
        stroke_color=WHITE, stroke_width=3,
    )
    resistor_rlc = VGroup(
        Line(np.array([-res_w_rlc / 2, -res_h_rlc / 2, 0]), np.array([res_w_rlc / 2, -res_h_rlc / 2, 0]), stroke_color=WHITE, stroke_width=2),
        Line(np.array([-res_w_rlc / 2, res_h_rlc / 2, 0]), np.array([res_w_rlc / 2, res_h_rlc / 2, 0]), stroke_color=WHITE, stroke_width=2),
        Line(np.array([-res_w_rlc / 2, -res_h_rlc / 2, 0]), np.array([-res_w_rlc / 2, res_h_rlc / 2, 0]), stroke_color=WHITE, stroke_width=2),
        Line(np.array([res_w_rlc / 2, -res_h_rlc / 2, 0]), np.array([res_w_rlc / 2, res_h_rlc / 2, 0]), stroke_color=WHITE, stroke_width=2),
    )
    resistor_rlc.move_to(resistor_pos_rlc)
    cap_center_x_rlc = circuit_center[0]
    ind_center_x_rlc = circuit_center[0]
    cap_gap_rlc = 0.28
    ind_gap_rlc = 0.85
    plate_h_rlc = 0.45
    top_wire_left_rlc = Line(
        np.array([wire_x_left_rlc, wire_y_top_rlc, 0]),
        np.array([cap_center_x_rlc - cap_gap_rlc / 2, wire_y_top_rlc, 0]),
        stroke_color=WHITE, stroke_width=3,
    )
    top_wire_right_rlc = Line(
        np.array([cap_center_x_rlc + cap_gap_rlc / 2, wire_y_top_rlc, 0]),
        np.array([wire_x_right_rlc, wire_y_top_rlc, 0]),
        stroke_color=WHITE, stroke_width=3,
    )
    cap_line1_rlc = Line(
        np.array([cap_center_x_rlc - cap_gap_rlc / 2, wire_y_top_rlc - plate_h_rlc / 2, 0]),
        np.array([cap_center_x_rlc - cap_gap_rlc / 2, wire_y_top_rlc + plate_h_rlc / 2, 0]),
        stroke_color=WHITE, stroke_width=3,
    )
    cap_line2_rlc = Line(
        np.array([cap_center_x_rlc + cap_gap_rlc / 2, wire_y_top_rlc - plate_h_rlc / 2, 0]),
        np.array([cap_center_x_rlc + cap_gap_rlc / 2, wire_y_top_rlc + plate_h_rlc / 2, 0]),
        stroke_color=WHITE, stroke_width=3,
    )
    capacitor_rlc = VGroup(cap_line1_rlc, cap_line2_rlc)
    ind_r_rlc = ind_gap_rlc / 6
    bottom_wire_left_rlc = Line(
        np.array([wire_x_left_rlc, wire_y_bottom_rlc, 0]),
        np.array([ind_center_x_rlc - ind_gap_rlc / 2, wire_y_bottom_rlc, 0]),
        stroke_color=WHITE, stroke_width=3,
    )
    bottom_wire_right_rlc = Line(
        np.array([ind_center_x_rlc + ind_gap_rlc / 2, wire_y_bottom_rlc, 0]),
        np.array([wire_x_right_rlc, wire_y_bottom_rlc, 0]),
        stroke_color=WHITE, stroke_width=3,
    )
    arc_cents_rlc = [
        np.array([ind_center_x_rlc - ind_gap_rlc / 2 + ind_r_rlc, wire_y_bottom_rlc, 0]),
        np.array([ind_center_x_rlc, wire_y_bottom_rlc, 0]),
        np.array([ind_center_x_rlc + ind_gap_rlc / 2 - ind_r_rlc, wire_y_bottom_rlc, 0]),
    ]
    arcs_rlc = [
        Arc(start_angle=0, angle=PI, radius=ind_r_rlc, n_components=12, arc_center=ac).set_stroke(WHITE, width=3)
        for ac in arc_cents_rlc
    ]
    inductor_rlc = Group(*arcs_rlc)
    for mob in [
        top_wire_left_rlc, top_wire_right_rlc, cap_line1_rlc, cap_line2_rlc,
        bottom_wire_left_rlc, bottom_wire_right_rlc,
        right_conn_top_rlc, right_conn_bot_rlc, left_conn_top_rlc, left_conn_bot_rlc,
        resistor_rlc,
    ] + arcs_rlc:
        mob.fix_in_frame()
    return Group(
        ac_source_rlc, left_conn_top_rlc, left_conn_bot_rlc,
        top_wire_left_rlc, top_wire_right_rlc, capacitor_rlc,
        right_conn_top_rlc, right_conn_bot_rlc, resistor_rlc,
        bottom_wire_left_rlc, bottom_wire_right_rlc, inductor_rlc,
    )


# ===== video/AC_Fundamentals/Lecture_7_Resonance/resonance2.py =====
def align_by_tex(mob, reference_mob, tex_substring="="):
    """Shift mob so its part matching tex_substring aligns with that in reference_mob."""
    if not hasattr(reference_mob, "get_part_by_tex") or not hasattr(mob, "get_part_by_tex"):
        return mob
    try:
        ref_part = reference_mob.get_part_by_tex(tex_substring)
        mob_part = mob.get_part_by_tex(tex_substring)
    except (IndexError, KeyError, TypeError):
        return mob
    if ref_part is None or mob_part is None:
        return mob
    dx = ref_part.get_center()[0] - mob_part.get_center()[0]
    mob.shift(RIGHT * dx)
    return mob


# ===== video/AC_Fundamentals/Lecture_7_Resonance/resonance3.py =====
def align_by_tex(mob, reference_mob, tex_substring="="):
    """Shift mob so its part matching tex_substring aligns with that in reference_mob."""
    if not hasattr(reference_mob, "get_part_by_tex") or not hasattr(mob, "get_part_by_tex"):
        return mob
    try:
        ref_part = reference_mob.get_part_by_tex(tex_substring)
        mob_part = mob.get_part_by_tex(tex_substring)
    except (IndexError, KeyError, TypeError):
        return mob
    if ref_part is None or mob_part is None:
        return mob
    dx = ref_part.get_center()[0] - mob_part.get_center()[0]
    mob.shift(RIGHT * dx)
    return mob
def DrawBorderThenFillVGroup(mob, run_time=1.0, **kwargs):
    """Apply DrawBorderThenFill to each VMobject leaf in a Group/VGroup."""
    def get_vmobject_leaves(m):
        if not isinstance(m, VMobject):
            return [leaf for sm in m.submobjects for leaf in get_vmobject_leaves(sm)]
        children = [s for s in m.submobjects if isinstance(s, VMobject)]
        if not children:
            return [m]
        return [leaf for c in children for leaf in get_vmobject_leaves(c)]
    leaves = get_vmobject_leaves(mob)
    if not leaves:
        raise ValueError("No VMobject leaves in mobject")
    if len(leaves) == 1:
        return DrawBorderThenFill(leaves[0], run_time=run_time, **kwargs)
    return AnimationGroup(
        *[DrawBorderThenFill(leaf, run_time=run_time, **kwargs) for leaf in leaves],
        lag_ratio=0
    )
def build_rlc_circuit(circuit_center):
    """Build series RLC circuit diagram (same as Resonance1/2). Returns a Group."""
    PI = np.pi
    wire_length_rlc = 4.2
    wire_spacing_rlc = 2.5
    wire_y_top_rlc = circuit_center[1] + wire_spacing_rlc / 2
    wire_y_bottom_rlc = circuit_center[1] - wire_spacing_rlc / 2
    wire_x_left_rlc = circuit_center[0] - wire_length_rlc / 2
    wire_x_right_rlc = circuit_center[0] + wire_length_rlc / 2
    ac_pos_rlc = np.array([wire_x_left_rlc, circuit_center[1], 0])
    resistor_pos_rlc = np.array([wire_x_right_rlc, circuit_center[1], 0])
    ac_radius_rlc = 0.35
    res_w_rlc = 0.35
    res_h_rlc = 0.7
    ac_circle_rlc = Circle(
        radius=ac_radius_rlc,
        stroke_color=WHITE,
        stroke_width=3,
        fill_opacity=0,
    ).move_to(ac_pos_rlc)
    wave_pts_rlc = []
    for i in range(40):
        t = i / 39
        wave_pts_rlc.append([
            (t - 0.5) * ac_radius_rlc * 1.6,
            0.5 * ac_radius_rlc * np.sin(2 * PI * t),
            0,
        ])
    ac_wave_rlc = VMobject().set_points_as_corners(wave_pts_rlc).set_stroke(
        color=TEAL, width=3
    ).move_to(ac_pos_rlc)
    ac_source_rlc = VGroup(ac_circle_rlc, ac_wave_rlc)
    for m in ac_source_rlc:
        m.fix_in_frame()
    right_conn_top_rlc = Line(
        np.array([wire_x_right_rlc, wire_y_top_rlc, 0]),
        np.array([wire_x_right_rlc, resistor_pos_rlc[1] + res_h_rlc / 2, 0]),
        stroke_color=WHITE, stroke_width=3,
    )
    right_conn_bot_rlc = Line(
        np.array([wire_x_right_rlc, resistor_pos_rlc[1] - res_h_rlc / 2, 0]),
        np.array([wire_x_right_rlc, wire_y_bottom_rlc, 0]),
        stroke_color=WHITE, stroke_width=3,
    )
    left_conn_top_rlc = Line(
        np.array([wire_x_left_rlc, wire_y_top_rlc, 0]),
        np.array([wire_x_left_rlc, ac_pos_rlc[1] + ac_radius_rlc, 0]),
        stroke_color=WHITE, stroke_width=3,
    )
    left_conn_bot_rlc = Line(
        np.array([wire_x_left_rlc, ac_pos_rlc[1] - ac_radius_rlc, 0]),
        np.array([wire_x_left_rlc, wire_y_bottom_rlc, 0]),
        stroke_color=WHITE, stroke_width=3,
    )
    resistor_rlc = VGroup(
        Line(np.array([-res_w_rlc / 2, -res_h_rlc / 2, 0]), np.array([res_w_rlc / 2, -res_h_rlc / 2, 0]), stroke_color=WHITE, stroke_width=2),
        Line(np.array([-res_w_rlc / 2, res_h_rlc / 2, 0]), np.array([res_w_rlc / 2, res_h_rlc / 2, 0]), stroke_color=WHITE, stroke_width=2),
        Line(np.array([-res_w_rlc / 2, -res_h_rlc / 2, 0]), np.array([-res_w_rlc / 2, res_h_rlc / 2, 0]), stroke_color=WHITE, stroke_width=2),
        Line(np.array([res_w_rlc / 2, -res_h_rlc / 2, 0]), np.array([res_w_rlc / 2, res_h_rlc / 2, 0]), stroke_color=WHITE, stroke_width=2),
    )
    resistor_rlc.move_to(resistor_pos_rlc)
    cap_center_x_rlc = circuit_center[0]
    ind_center_x_rlc = circuit_center[0]
    cap_gap_rlc = 0.28
    ind_gap_rlc = 0.85
    plate_h_rlc = 0.45
    top_wire_left_rlc = Line(
        np.array([wire_x_left_rlc, wire_y_top_rlc, 0]),
        np.array([cap_center_x_rlc - cap_gap_rlc / 2, wire_y_top_rlc, 0]),
        stroke_color=WHITE, stroke_width=3,
    )
    top_wire_right_rlc = Line(
        np.array([cap_center_x_rlc + cap_gap_rlc / 2, wire_y_top_rlc, 0]),
        np.array([wire_x_right_rlc, wire_y_top_rlc, 0]),
        stroke_color=WHITE, stroke_width=3,
    )
    cap_line1_rlc = Line(
        np.array([cap_center_x_rlc - cap_gap_rlc / 2, wire_y_top_rlc - plate_h_rlc / 2, 0]),
        np.array([cap_center_x_rlc - cap_gap_rlc / 2, wire_y_top_rlc + plate_h_rlc / 2, 0]),
        stroke_color=WHITE, stroke_width=3,
    )
    cap_line2_rlc = Line(
        np.array([cap_center_x_rlc + cap_gap_rlc / 2, wire_y_top_rlc - plate_h_rlc / 2, 0]),
        np.array([cap_center_x_rlc + cap_gap_rlc / 2, wire_y_top_rlc + plate_h_rlc / 2, 0]),
        stroke_color=WHITE, stroke_width=3,
    )
    capacitor_rlc = VGroup(cap_line1_rlc, cap_line2_rlc)
    ind_r_rlc = ind_gap_rlc / 6
    bottom_wire_left_rlc = Line(
        np.array([wire_x_left_rlc, wire_y_bottom_rlc, 0]),
        np.array([ind_center_x_rlc - ind_gap_rlc / 2, wire_y_bottom_rlc, 0]),
        stroke_color=WHITE, stroke_width=3,
    )
    bottom_wire_right_rlc = Line(
        np.array([ind_center_x_rlc + ind_gap_rlc / 2, wire_y_bottom_rlc, 0]),
        np.array([wire_x_right_rlc, wire_y_bottom_rlc, 0]),
        stroke_color=WHITE, stroke_width=3,
    )
    arc_cents_rlc = [
        np.array([ind_center_x_rlc - ind_gap_rlc / 2 + ind_r_rlc, wire_y_bottom_rlc, 0]),
        np.array([ind_center_x_rlc, wire_y_bottom_rlc, 0]),
        np.array([ind_center_x_rlc + ind_gap_rlc / 2 - ind_r_rlc, wire_y_bottom_rlc, 0]),
    ]
    arcs_rlc = [
        Arc(start_angle=0, angle=PI, radius=ind_r_rlc, n_components=12, arc_center=ac).set_stroke(WHITE, width=3)
        for ac in arc_cents_rlc
    ]
    inductor_rlc = Group(*arcs_rlc)
    for mob in [
        top_wire_left_rlc, top_wire_right_rlc, cap_line1_rlc, cap_line2_rlc,
        bottom_wire_left_rlc, bottom_wire_right_rlc,
        right_conn_top_rlc, right_conn_bot_rlc,
        left_conn_top_rlc, left_conn_bot_rlc,
        resistor_rlc,
    ] + arcs_rlc:
        mob.fix_in_frame()
    return Group(
        ac_source_rlc,
        left_conn_top_rlc, left_conn_bot_rlc,
        top_wire_left_rlc, top_wire_right_rlc,
        capacitor_rlc,
        right_conn_top_rlc, right_conn_bot_rlc,
        resistor_rlc,
        bottom_wire_left_rlc, bottom_wire_right_rlc,
        inductor_rlc,
    )


# ===== video/AC_Fundamentals/Lecture_7_Resonance/resonance_thumbnail.py =====
def align_by_tex(mob, reference_mob, tex_substring="="):
    """Shift mob so its part matching tex_substring aligns with that in reference_mob (e.g. '=')."""
    if not hasattr(reference_mob, "get_part_by_tex") or not hasattr(mob, "get_part_by_tex"):
        return mob
    try:
        ref_part = reference_mob.get_part_by_tex(tex_substring)
        mob_part = mob.get_part_by_tex(tex_substring)
    except (IndexError, KeyError, TypeError):
        return mob
    if ref_part is None or mob_part is None:
        return mob
    dx = ref_part.get_center()[0] - mob_part.get_center()[0]
    mob.shift(RIGHT * dx)
    return mob
def curve_with_glow(axes, func, x_range, color, stroke_width=4, glow_width=10, glow_opacity=0.35):
    """Return VGroup(glow_curve, main_curve) for a graph with subtle glow."""
    glow = axes.get_graph(func, x_range=x_range, color=color, stroke_width=glow_width)
    glow.set_stroke(opacity=glow_opacity)
    glow.fix_in_frame()
    main = axes.get_graph(func, x_range=x_range, color=color, stroke_width=stroke_width)
    main.fix_in_frame()
    return VGroup(glow, main)


# ===== video/APP_visuals/capacitor_basics/capacitor_basics_visuals.py =====
def make_charged_sphere(radius=0.8, color=RED):
    """Red charged sphere with + label."""
    sphere = Circle(radius=radius, fill_color=color, fill_opacity=0.9, stroke_color=color, stroke_width=3)
    label = Tex(r"+", font_size=100, color=WHITE)
    label.move_to(sphere.get_center())
    return VGroup(sphere, label)
def make_radial_field_lines(center, sphere_radius, line_length=2.5, num_lines=12, color=WHITE, stroke_width=2):
    """Radial field lines outward from a positive sphere (2D)."""
    group = VGroup()
    for i in range(num_lines):
        angle = 2 * np.pi * i / num_lines
        direction = np.array([np.cos(angle), np.sin(angle), 0])
        start = center + sphere_radius * direction
        end = center + line_length * direction
        line = Line(start, end, color=color, stroke_width=stroke_width)
        # Arrow tip at outer end
        arrow_tip = Arrow(
            end - 0.25 * direction, end,
            buff=0, stroke_width=stroke_width, fill_color=color
        )
        group.add(VGroup(line, arrow_tip))
    return group


# ===== video/Electricity/Lecture_11_RC/color_tex_helper.py =====
def create_colored_tex(tex_string, color_map: dict, **tex_kwargs):
    """
    Create a Tex object with patterns properly isolated and colored.
    
    This is the CORRECT way to color Tex objects - by isolating patterns during creation.
    
    Parameters:
    -----------
    tex_string : str
        The LaTeX string
    color_map : dict
        Dictionary mapping patterns to colors. Patterns will be added to isolate list.
        Patterns can be strings or regex patterns.
    **tex_kwargs
        Additional arguments to pass to Tex constructor (font_size, etc.)
    
    Returns:
    --------
    Tex object with all patterns correctly colored
    
    Examples:
    ---------
    >>> eq = create_colored_tex(
    ...     r"V(t) = V_0 (1 - e^{-t/RC})",
    ...     {
    ...         "V(t)": TEAL,
    ...         "V_0": TEAL,
    ...         "t": PURPLE_A,
    ...         "RC": GREEN
    ...     },
    ...     font_size=36
    ... )
    """
    # Extract isolate list from kwargs if present
    isolate = list(tex_kwargs.pop('isolate', []))
    if isinstance(isolate, (str, re.Pattern, tuple)):
        isolate = [isolate]
    
    # Add all patterns from color_map to isolate list
    for pattern in color_map.keys():
        if isinstance(pattern, (str, re.Pattern)):
            if pattern not in isolate:
                isolate.append(pattern)
    
    # Create Tex object with patterns isolated
    tex_obj = Tex(tex_string, isolate=isolate, **tex_kwargs)
    
    # Now color using the color_map
    # Since patterns are isolated, set_color_by_tex will work correctly
    for pattern, color in color_map.items():
        try:
            tex_obj.set_color_by_tex(pattern, color)
        except Exception:
            pass  # Skip if coloring fails
    
    return tex_obj
def color_tex_consistently(mobject, color_map: dict):
    """
    Color all instances of specific patterns in an EXISTING Tex or TexText object.
    
    This function works by:
    1. Finding all string spans that match each pattern
    2. Using the mobject's labelled_spans to map spans to submobject indices
    3. Directly coloring the correct submobjects
    
    This approach is more reliable than set_color_by_tex when patterns aren't isolated.
    
    Parameters:
    -----------
    mobject : Tex or TexText
        The mobject to color
    color_map : dict
        Dictionary mapping patterns to colors. Patterns can be:
        - Strings (will be escaped)
        - Regex patterns (as re.Pattern objects)
    
    Returns:
    --------
    The mobject (modified in place)
    """
    tex_string = mobject.get_string()
    
    # Process each pattern
    for pattern, color in color_map.items():
        # Convert pattern to regex if it's a string
        if isinstance(pattern, str):
            # For simple strings, escape them
            regex_pattern = re.compile(re.escape(pattern))
        elif isinstance(pattern, re.Pattern):
            regex_pattern = pattern
        else:
            continue
        
        # Find all matches in the string
        matches = list(regex_pattern.finditer(tex_string))
        
        if not matches:
            continue
        
        # For each match, find the corresponding submobjects
        for match in matches:
            match_span = match.span()
            match_start, match_end = match_span
            
            # Find submobject indices that correspond to this span
            # Use the mobject's internal method to get indices
            try:
                # Get indices using the span
                indices_list = mobject.get_submob_indices_list_by_span(match_span)
                
                # Color all submobjects in this list
                for idx in indices_list:
                    if 0 <= idx < len(mobject.submobjects):
                        mobject.submobjects[idx].set_color(color)
            except AttributeError:
                # Fallback: try using set_color_by_tex
                try:
                    mobject.set_color_by_tex(pattern, color)
                except:
                    pass
    
    return mobject
def color_tex_by_function(mobject, function_colors: dict, variable_colors: dict = None):
    """
    Convenience function specifically for coloring physics equations with functions and variables.
    
    Parameters:
    -----------
    mobject : Tex or TexText
        The mobject to color
    function_colors : dict
        Dictionary mapping function names to colors.
        Keys should be like "V", "Q", "I", "U" (without parentheses)
        Example: {"V": TEAL, "Q": vibrant_red}
    variable_colors : dict, optional
        Dictionary mapping variable names to colors.
        Example: {"t": PURPLE_A, "RC": GREEN}
    
    Examples:
    ---------
    >>> eq = Tex(r"V(t) = V_0 (1 - e^{-t/RC})")
    >>> color_tex_by_function(eq, 
    ...     function_colors={"V": TEAL, "Q": vibrant_red},
    ...     variable_colors={"t": PURPLE_A, "RC": GREEN}
    ... )
    """
    color_map = {}
    
    # Add function colors (V, Q, I, U)
    for func_name, color in function_colors.items():
        # Color the function name when followed by parenthesis: V(t), Q(t), etc.
        color_map[f"{func_name}("] = color
        # Also color the subscripted version: V_0, Q_0, etc.
        color_map[f"{func_name}_0"] = color
    
    # Add variable colors
    if variable_colors:
        color_map.update(variable_colors)
    
    return color_tex_consistently(mobject, color_map)


# ===== video/Electricity/Lecture_1_electric_charge_and_conservation/electric_charge_and_conservation.py =====
def add_voiceover(scene, text, language="en", audio_filename="temp.mp3"):
    """
    Adds a voiceover to a Manim scene using gTTS.

    Args:
        scene: The Manim scene to which the voiceover should be added.
        text (str): The text to be spoken in the voiceover.
        language (str, optional): Language code for the voiceover. Defaults to "en".
        audio_path (str, optional): Path to save the generated audio file. Defaults to "temp.mp3".

    Returns:
        None
    """
    tts = gTTS(text=text, lang=language, slow=False)
    tts.save(audio_filename)
    scene.add_sound(audio_filename)

    return audio_filename
def sync_animation_with_audio(scene, audio_path, total_anim_time):
    """
    Synchronizes the duration of a Manim animation with an audio clip.

    If the audio clip is longer than the specified animation duration, the scene will wait for the extra time.

    Args:
        scene: The Manim scene where the animation is being played.
        audio_path (str): Path to the audio file.
        total_anim_time (float): Total duration of the animation in seconds.

    Returns:
        None
    """
    # Measure the duration of the audio file in seconds
    duration = len(AudioSegment.from_file(audio_path)) / 1000
    
    # Calculate the time difference between the audio and animation
    diff = duration - total_anim_time
    
    # Add a wait in the scene if the audio is longer than the animation
    if diff > 0:
        scene.wait(diff)


# ===== video/Thermodynamics/L2_temp/temperature.py =====
def warmth_cooling_hermite(t, t_eq, w_eq, w_start=1.0, d_w_ds0=-1.58):
    """
    C^1 join to a constant tail: equals w_start at t=0, w_eq at t=t_eq with zero slope there,
    then w_eq for t > t_eq. d_w_ds0 is d(w)/ds at s=0 with s = t / t_eq in [0, 1].
    """
    if t >= t_eq:
        return float(w_eq)
    s = float(t) / float(t_eq)
    p0, p1 = float(w_start), float(w_eq)
    m0, m1 = float(d_w_ds0), 0.0
    s2 = s * s
    s3 = s2 * s
    return (
        (2 * s3 - 3 * s2 + 1) * p0
        + (s3 - 2 * s2 + s) * m0
        + (-2 * s3 + 3 * s2) * p1
        + (s3 - s2) * m1
    )


# ===== video/episode_1_charge_coulomb.py =====
def add_voiceover(scene, text, language="en", audio_filename="temp.mp3"):
    """
    Adds a voiceover to a Manim scene using gTTS.

    Args:
        scene: The Manim scene to which the voiceover should be added.
        text (str): The text to be spoken in the voiceover.
        language (str, optional): Language code for the voiceover. Defaults to "en".
        audio_path (str, optional): Path to save the generated audio file. Defaults to "temp.mp3".

    Returns:
        None
    """
    tts = gTTS(text=text, lang=language, slow=False)
    tts.save(audio_filename)
    scene.add_sound(audio_filename)

    return audio_filename
def sync_animation_with_audio(scene, audio_path, total_anim_time):
    """
    Synchronizes the duration of a Manim animation with an audio clip.

    If the audio clip is longer than the specified animation duration, the scene will wait for the extra time.

    Args:
        scene: The Manim scene where the animation is being played.
        audio_path (str): Path to the audio file.
        total_anim_time (float): Total duration of the animation in seconds.

    Returns:
        None
    """
    # Measure the duration of the audio file in seconds
    duration = len(AudioSegment.from_file(audio_path)) / 1000
    
    # Calculate the time difference between the audio and animation
    diff = duration - total_anim_time
    
    # Add a wait in the scene if the audio is longer than the animation
    if diff > 0:
        scene.wait(diff)
