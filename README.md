# Projectile Motion Calculator

A robust, validated physics calculator for 2-D projectile motion with interactive CLI, visualization, and comprehensive testing.

## Features

- **Interactive CLI** for calculating height, range, time of flight, velocity components, angle, and distances
- **Trajectory Visualization** using `matplotlib` — export beautiful trajectory plots with annotations
- **Bug-fixed & validated** formulas with proper input validation and error handling
- **Unit Tests** covering conversions, velocity components, distances, projectile formulas, and trajectory generation
- **Clean module design** with type hints and docstrings

## Physics

Assumptions: no air resistance, level ground (`y = 0` at launch/landing), standard gravity `g = 9.80665 m/s²`.

| Formula | Description |
|---|---|
| `H = v₀² sin²θ / (2g)` | Maximum height |
| `T = 2 v₀ sinθ / g` | Time of flight |
| `R = v₀² sin(2θ) / g` | Horizontal range |
| `vₓ = v₀ cosθ` | Horizontal velocity (constant) |
| `v_y(t) = v₀ sinθ - g·t` | Vertical velocity at time `t` |
| `x = vₓ · t` | Horizontal distance |
| `y = v_y₀ · t - ½ g·t²` | Vertical distance (with initial `v_y`) |

## Quick Start

### 1. Set up the environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install matplotlib numpy pytest
```

### 2. Run interactive calculator

```bash
python projectile_calculations.py
```

### 3. Generate a trajectory plot

```bash
python visualize_trajectory.py
```

Or from Python:

```python
from visualize_trajectory import plot_trajectory
plot_trajectory(v_i=25, angle_deg=45, save_path="visuals/my_plot.png")
```

### 4. Run tests

```bash
python -m pytest tests/test_projectiles.py -v
```

## Project Structure

```
Projectile_Calculations/
├── projectile_calculations.py   # Main interactive calculator + physics functions
├── visualize_trajectory.py     # High-quality trajectory plotting
├── tests/
│   └── test_projectiles.py      # 17 unit tests (all passing)
├── visuals/
│   ├── sample_trajectory.png
│   └── trajectory_plot.png      # Generated plots
└── README.md
```

## Key Improvements Over Original

- Fixed `v_magitude` spelling and logic
- Added initial vertical velocity support to vertical distance (`vertical_distance`)
- Added input validation (negative velocities, non-numeric inputs, zero-velocity angles)
- Separated physics functions from CLI loop
- Added `trajectory_points()` for smooth curves
- Added visualization module with annotations (launch, peak, landing, info box)
- Added complete pytest suite
- Added docstrings and type hints throughout

## Example CLI Usage

```
Select option (0-11): 11
Initial velocity (m/s): 25
Launch angle (deg): 45
Trajectory plot saved to: visuals/trajectory_plot.png
```

## Requirements

- Python 3.9+
- `matplotlib` (for plots)
- `numpy` (optional, used by matplotlib)
- `pytest` (for testing)

---
Built with physics precision in mind.
