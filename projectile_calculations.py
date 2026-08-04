"""
Projectile Motion Calculator

A clean, validated physics calculator for projectile motion with
interactive CLI, visualization support, and robust error handling.

Formulas (level ground, no air resistance, g = 9.80665 m/s²):
- Max Height:     H = (v₀² sin²θ) / (2g)
- Time of Flight: T = (2 v₀ sinθ) / g
- Range:          R = (v₀² sin(2θ)) / g
- v_x (constant): v_x = v₀ cosθ
- v_y (at t):     v_y = v₀ sinθ - g·t
- Horizontal X:   x = v_x · t
- Vertical Y:     y = v₀y·t - ½g·t²   (with initial vertical velocity)
- Angle from v:  θ = atan2(v_y, v_x)
- Velocity mag:   |v| = √(v_x² + v_y²)
"""

import math
from typing import Optional, Tuple

G = 9.80665  # Standard gravity (m/s²)


def deg_to_rad(deg: float) -> float:
    return math.radians(deg)


def rad_to_deg(rad: float) -> float:
    return math.degrees(rad)


def theta(
    angle_input: Optional[str] = None,
    v_y: Optional[float] = None,
    v_x: Optional[float] = None,
) -> float:
    """Calculate launch angle in degrees.

    Args:
        angle_input: Manual angle string (use empty/None to compute from velocity).
        v_y: Vertical velocity component (required if angle_input is blank).
        v_x: Horizontal velocity component (required if angle_input is blank).

    Returns:
        Angle in degrees [0, 360).
    """
    if angle_input is not None and str(angle_input).strip() != "":
        try:
            val = float(str(angle_input).strip())
            if not 0 <= val <= 360:
                raise ValueError("Angle must be between 0 and 360 degrees.")
            return val
        except ValueError as exc:
            raise ValueError(f"Invalid angle input: '{angle_input}'. Must be a number.") from exc

    if v_y is None or v_x is None:
        raise ValueError("Must provide either an angle, or both v_y and v_x to compute it.")

    try:
        v_y_f = float(v_y)
        v_x_f = float(v_x)
    except (TypeError, ValueError) as exc:
        raise ValueError("Velocity components must be numeric.") from exc

    if v_x_f == 0 and v_y_f == 0:
        raise ValueError("Velocity components cannot both be zero when computing angle.")

    angle_rad = math.atan2(v_y_f, v_x_f)
    angle_deg = rad_to_deg(angle_rad)
    # Normalize to [0, 360)
    if angle_deg < 0:
        angle_deg += 360.0
    return angle_deg


def x_component_velocity(v_i: float, angle_deg: float) -> float:
    """Calculate horizontal (x) velocity component."""
    v_i_f = float(v_i)
    angle_f = float(angle_deg)
    return v_i_f * math.cos(deg_to_rad(angle_f))


def y_component_velocity_initial(v_i: float, angle_deg: float) -> float:
    """Calculate initial vertical (y) velocity component."""
    return float(v_i) * math.sin(deg_to_rad(float(angle_deg)))


def y_component_velocity_at_time(
    v_i: float, angle_deg: float, t: float
) -> float:
    """Calculate vertical velocity at time t (with gravity)."""
    return float(v_i) * math.sin(deg_to_rad(float(angle_deg))) - G * float(t)


def velocity_magnitude(v_x: float, v_y: float) -> float:
    """Calculate velocity magnitude from x and y components."""
    return math.sqrt(float(v_x) ** 2 + float(v_y) ** 2)


def horizontal_distance(v_x: float, t: float) -> float:
    """Calculate horizontal distance given constant v_x and time."""
    return float(v_x) * float(t)


def vertical_distance(
    v_y_initial: float = 0.0, t: float = 0.0, g: float = G
) -> float:
    """Calculate vertical displacement given initial vertical velocity and time."""
    return float(v_y_initial) * float(t) - 0.5 * float(g) * (float(t) ** 2)


def proj_height(v_i: float, angle_deg: float) -> float:
    """Maximum projectile height (landing at same elevation)."""
    v_i_f = float(v_i)
    angle_f = float(angle_deg)
    if v_i_f < 0:
        raise ValueError("Initial velocity cannot be negative.")
    return (v_i_f ** 2) * (math.sin(deg_to_rad(angle_f)) ** 2) / (2 * G)


def proj_time_flight(v_i: float, angle_deg: float) -> float:
    """Total time of flight (launch and landing at same elevation)."""
    v_i_f = float(v_i)
    angle_f = float(angle_deg)
    if v_i_f < 0:
        raise ValueError("Initial velocity cannot be negative.")
    return (2 * v_i_f * math.sin(deg_to_rad(angle_f))) / G


def proj_range(v_i: float, angle_deg: float) -> float:
    """Horizontal range (launch and landing at same elevation)."""
    v_i_f = float(v_i)
    angle_f = float(angle_deg)
    if v_i_f < 0:
        raise ValueError("Initial velocity cannot be negative.")
    return (math.sin(2 * deg_to_rad(angle_f)) * (v_i_f ** 2)) / G


def trajectory_points(
    v_i: float, angle_deg: float, num_points: int = 200
) -> Tuple[list, list]:
    """Generate (x, y) trajectory points for plotting."""
    v_i_f = float(v_i)
    angle_f = float(angle_deg)
    t_flight = proj_time_flight(v_i_f, angle_f)
    times = [t_flight * i / (num_points - 1) for i in range(num_points)]
    v_x_f = x_component_velocity(v_i_f, angle_f)
    v_y0 = y_component_velocity_initial(v_i_f, angle_f)
    xs = [horizontal_distance(v_x_f, t) for t in times]
    ys = [vertical_distance(v_y0, t) for t in times]
    return xs, ys


def interactive_menu() -> None:
    print("=" * 60)
    print("      PROJECTILE MOTION CALCULATOR")
    print("=" * 60)
    print("  1) Max Height")
    print("  2) Time of Flight")
    print("  3) Range")
    print("  4) X-Component Velocity")
    print("  5) Y-Component Velocity (initial)")
    print("  6) Y-Component Velocity (at time t)")
    print("  7) Velocity Magnitude")
    print("  8) Horizontal Distance")
    print("  9) Vertical Distance")
    print(" 10) Launch Angle (calculate or input)")
    print(" 11) Plot Trajectory (requires matplotlib)")
    print("  0) Exit")
    print("=" * 60)


def interactive_projectiles() -> None:
    while True:
        interactive_menu()
        choice_raw = input("Select option (0-11): ").strip()
        try:
            choice = int(choice_raw)
        except ValueError:
            print("Invalid input. Please enter a number.\n")
            continue

        if choice == 0:
            print("Goodbye!")
            break

        elif choice == 1:  # Max Height
            try:
                v_i = float(input("Initial velocity (m/s): ").strip())
                ang_str = input("Launch angle (deg) [blank to compute from v-y/v-x]: ").strip()
                if ang_str == "":
                    v_y = float(input("Vertical velocity component (m/s): ").strip())
                    v_x = float(input("Horizontal velocity component (m/s): ").strip())
                    ang = theta(angle_input="", v_y=v_y, v_x=v_x)
                else:
                    ang = float(ang_str)
                result = proj_height(v_i, ang)
                print(f"Max Height = {result:.4f} m")
            except ValueError as exc:
                print(f"Error: {exc}\n")

        elif choice == 2:  # Time of Flight
            try:
                v_i = float(input("Initial velocity (m/s): ").strip())
                ang_str = input("Launch angle (deg) [blank to compute from v-y/v-x]: ").strip()
                if ang_str == "":
                    v_y = float(input("Vertical velocity component (m/s): ").strip())
                    v_x = float(input("Horizontal velocity component (m/s): ").strip())
                    ang = theta(angle_input="", v_y=v_y, v_x=v_x)
                else:
                    ang = float(ang_str)
                result = proj_time_flight(v_i, ang)
                print(f"Time of Flight = {result:.4f} s")
            except ValueError as exc:
                print(f"Error: {exc}\n")

        elif choice == 3:  # Range
            try:
                v_i = float(input("Initial velocity (m/s): ").strip())
                ang_str = input("Launch angle (deg) [blank to compute from v-y/v-x]: ").strip()
                if ang_str == "":
                    v_y = float(input("Vertical velocity component (m/s): ").strip())
                    v_x = float(input("Horizontal velocity component (m/s): ").strip())
                    ang = theta(angle_input="", v_y=v_y, v_x=v_x)
                else:
                    ang = float(ang_str)
                result = proj_range(v_i, ang)
                print(f"Range = {result:.4f} m")
            except ValueError as exc:
                print(f"Error: {exc}\n")

        elif choice == 4:  # X-Component Velocity
            try:
                v_i = float(input("Initial velocity (m/s): ").strip())
                ang_str = input("Launch angle (deg) [blank to compute from v-y/v-x]: ").strip()
                if ang_str == "":
                    v_y = float(input("Vertical velocity component (m/s): ").strip())
                    v_x = float(input("Horizontal velocity component (m/s): ").strip())
                    ang = theta(angle_input="", v_y=v_y, v_x=v_x)
                else:
                    ang = float(ang_str)
                result = x_component_velocity(v_i, ang)
                print(f"X-Component Velocity = {result:.4f} m/s")
            except ValueError as exc:
                print(f"Error: {exc}\n")

        elif choice == 5:  # Y Initial
            try:
                v_i = float(input("Initial velocity (m/s): ").strip())
                ang_str = input("Launch angle (deg) [blank to compute from v-y/v-x]: ").strip()
                if ang_str == "":
                    v_y = float(input("Vertical velocity component (m/s): ").strip())
                    v_x = float(input("Horizontal velocity component (m/s): ").strip())
                    ang = theta(angle_input="", v_y=v_y, v_x=v_x)
                else:
                    ang = float(ang_str)
                result = y_component_velocity_initial(v_i, ang)
                print(f"Y-Component Velocity (initial) = {result:.4f} m/s")
            except ValueError as exc:
                print(f"Error: {exc}\n")

        elif choice == 6:  # Y at time t
            try:
                v_i = float(input("Initial velocity (m/s): ").strip())
                ang_str = input("Launch angle (deg) [blank to compute from v-y/v-x]: ").strip()
                if ang_str == "":
                    v_y = float(input("Vertical velocity component (m/s): ").strip())
                    v_x = float(input("Horizontal velocity component (m/s): ").strip())
                    ang = theta(angle_input="", v_y=v_y, v_x=v_x)
                else:
                    ang = float(ang_str)
                t = float(input("Time (s): ").strip())
                result = y_component_velocity_at_time(v_i, ang, t)
                print(f"Y-Component Velocity at t={t}s = {result:.4f} m/s")
            except ValueError as exc:
                print(f"Error: {exc}\n")

        elif choice == 7:  # Velocity Magnitude
            try:
                v_fx_input = input("Horizontal component v_x [blank to compute]: ").strip()
                if v_fx_input == "":
                    v_i = float(input("Initial velocity (m/s): ").strip())
                    ang_str = input("Launch angle (deg) [blank to compute from v-y/v-x]: ").strip()
                    if ang_str == "":
                        v_y = float(input("Vertical velocity component (m/s): ").strip())
                        v_x_c = float(input("Horizontal velocity component (m/s): ").strip())
                        ang = theta(angle_input="", v_y=v_y, v_x=v_x_c)
                    else:
                        ang = float(ang_str)
                    v_x = x_component_velocity(v_i, ang)
                else:
                    v_x = float(v_fx_input)

                v_fy_input = input("Vertical component v_y [blank to compute]: ").strip()
                if v_fy_input == "":
                    v_i = float(input("Initial velocity (m/s): ").strip())
                    ang_str = input("Launch angle (deg) [blank to compute from v-y/v-x]: ").strip()
                    if ang_str == "":
                        v_y_c = float(input("Vertical velocity component (m/s): ").strip())
                        v_x_c = float(input("Horizontal velocity component (m/s): ").strip())
                        ang = theta(angle_input="", v_y=v_y_c, v_x=v_x_c)
                    else:
                        ang = float(ang_str)
                    v_y = y_component_velocity_initial(v_i, ang)
                else:
                    v_y = float(v_fy_input)

                result = velocity_magnitude(v_x, v_y)
                print(f"Velocity Magnitude = {result:.4f} m/s")
            except ValueError as exc:
                print(f"Error: {exc}\n")

        elif choice == 8:  # Horizontal Distance
            try:
                v_x = float(input("Horizontal velocity (m/s): ").strip())
                t = float(input("Time (s): ").strip())
                result = horizontal_distance(v_x, t)
                print(f"Horizontal Distance = {result:.4f} m")
            except ValueError as exc:
                print(f"Error: {exc}\n")

        elif choice == 9:  # Vertical Distance
            try:
                v_y0_str = input("Initial vertical velocity (m/s) [default 0]: ").strip()
                v_y0 = float(v_y0_str) if v_y0_str != "" else 0.0
                t = float(input("Time (s): ").strip())
                result = vertical_distance(v_y0, t)
                print(f"Vertical Distance = {result:.4f} m")
            except ValueError as exc:
                print(f"Error: {exc}\n")

        elif choice == 10:  # Angle
            try:
                ang_str = input("Launch angle (deg) [blank to compute from v-y/v-x]: ").strip()
                if ang_str == "":
                    v_y = float(input("Vertical velocity component (m/s): ").strip())
                    v_x = float(input("Horizontal velocity component (m/s): ").strip())
                else:
                    v_y = None
                    v_x = None
                result = theta(angle_input=ang_str if ang_str != "" else None, v_y=v_y, v_x=v_x)
                print(f"Launch Angle = {result:.4f}°")
            except ValueError as exc:
                print(f"Error: {exc}\n")

        elif choice == 11:  # Plot Trajectory
            try:
                import matplotlib.pyplot as plt
                v_i = float(input("Initial velocity (m/s): ").strip())
                ang_str = input("Launch angle (deg) [blank to compute from v-y/v-x]: ").strip()
                if ang_str == "":
                    v_y = float(input("Vertical velocity component (m/s): ").strip())
                    v_x = float(input("Horizontal velocity component (m/s): ").strip())
                    ang = theta(angle_input="", v_y=v_y, v_x=v_x)
                else:
                    ang = float(ang_str)
                xs, ys = trajectory_points(v_i, ang)
                plt.figure(figsize=(10, 6))
                plt.plot(xs, ys, label="Trajectory", color="#1f77b4", linewidth=2.5)
                plt.scatter([0], [0], color="#2ca02c", zorder=5, label="Launch")
                plt.scatter([xs[-1] if xs[-1] >= 0 else 0], [0], color="#d62728", zorder=5, label="Landing")
                plt.axhline(0, color="black", linewidth=0.5)
                plt.title(f"Projectile Trajectory\n$v_0$ = {v_i} m/s  |  θ = {ang:.2f}°  |  R = {proj_range(v_i, ang):.2f} m")
                plt.xlabel("Horizontal Distance (m)")
                plt.ylabel("Vertical Distance (m)")
                plt.grid(True, linestyle="--", alpha=0.7)
                plt.legend()
                plt.tight_layout()
                plot_path = "visuals/trajectory.png"
                plt.savefig(plot_path, dpi=150)
                plt.show()
                print(f"Trajectory plot saved to: {plot_path}")
            except ImportError:
                print("Error: matplotlib is not installed. Install it to use visualization.")
            except ValueError as exc:
                print(f"Error: {exc}\n")

        else:
            print("Invalid option. Please select 0-11.\n")


if __name__ == "__main__":
    interactive_projectiles()
