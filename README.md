# decipher-physics-manim

The scene code behind the animated lectures on my YouTube channel,
[Decipher Physics](https://www.youtube.com/@DecipherPhysics): electricity, AC circuits and thermodynamics.

- `decipher_physics/`: one folder per lecture, with the scenes for each video.
- `custom_definitions_concat.py`: the animations, classes and helper functions I added to ManimGL for these videos,
  collected in one file.

The scenes run on [ManimGL](https://github.com/3b1b/manim), 3Blue1Brown's version of manim (not the Community
edition), which is not included here.

## Running a scene

```bash
cd decipher_physics/Thermodynamics/L2_temp
manimgl temperature.py Temperature1
```

This plays the scene in a window; add `-w` to render it to a video file. Each lecture's `.py` files hold several
scenes, one per class.

## Licence

MIT (see `LICENSE`). Parts of `custom_definitions_concat.py` come from ManimGL, copyright 3Blue1Brown LLC, also under
the MIT licence; its notice is in `LICENSE-3b1b-manim.md`.
