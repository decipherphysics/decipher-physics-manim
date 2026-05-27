# decipher-physics-manim

Public source for [Decipher Physics](https://www.youtube.com/@DecipherPhysics) Manim animations:

1. **`custom_definitions_concat.py`** — custom Manim helpers and classes (from your `manimlib` fork vs a baseline copy, plus module-level helpers from the video scripts).
2. **`decipher_physics/`** — scene scripts for three lecture series: Electricity, AC Fundamentals, Thermodynamics.

This repo does **not** include ManimGL. Install [3b1b/manim](https://github.com/3b1b/manim) or your own fork separately, then use the helpers in `custom_definitions_concat.py` as reference.

## Layout

```
decipher-physics-manim/
├── custom_definitions_concat.py
├── decipher_physics/
│   ├── Electricity/
│   ├── AC_Fundamentals/
│   └── Thermodynamics/
├── README.md
├── LICENSE
└── .gitignore
```

## Running a scene

```bash
cd decipher_physics/Thermodynamics/L2_temp
manimgl temperature.py Temperature1
```

Search each `.py` file for `class ...Scene` or `InteractiveScene`. Use `-w` for interactive preview.

## License

[MIT](LICENSE). Portions of `custom_definitions_concat.py` derive from [3b1b/manim](https://github.com/3b1b/manim) (MIT).
