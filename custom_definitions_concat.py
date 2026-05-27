# This file contains a list of custom manim functions I built. Simply paste these in your script.py file to use them.

# =========================================
# Part 1: Manim fork additions
# =========================================


# ===== manimlib/animation/creation.py =====

# Inverse of DrawBorderThenFill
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


# Fades in tex mobjects letter by letter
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

# Inverse of FadeInByLetter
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


# Draws users attention back to a tex/textext mobject. A bit like fadeinbyletter/fadeoutbyletter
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

# Old function, obsolete with t2c within tex/textext mobjects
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

# Glitch in animation, briefly used in videos. Applies to any mobject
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

# Inverse of GlitchIn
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



# Needed for HazeAround animation below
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

#Creates a neat haze around any mobject (can be buggy for more complicatedly shaped mobjects, however)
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

# Aesthetic animation for animating in 3D mobjects. Draws a mesh resembling the outline then fades in the surface.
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


# Inverse of DrawMeshThenFill3D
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


# Unused, attempted to make 3D mobjects transform into one another in an aesthetic way. Buggy, but an idea...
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


# ===== manimlib/mobject/geometry.py =====

# I think this was in 3b1b's original repo, but including here in case it wasn't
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

# Obsolete, attempt to make 3D spheres have less artifacts.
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


# Generates a surface grid for a 3D (or 2D?) mobject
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




# Aligns tex/textext equations to one another horizontally, by a tex symbol. Most convenient for aligning equations by "="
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

