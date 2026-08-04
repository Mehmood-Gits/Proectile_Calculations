"""
Trajectory Visualization Module

Generates a high-quality trajectory plot for projectile motion
and can export it without running the interactive CLI.
"""

import math
from pathlib import Path

try:
    import matplotlib.pyplot as plt
except ImportError as exc:
    raise ImportError("matplotlib is required for visualization. Install it with: pip install matplotlib") from exc

from projectile_calculations import (
    G,
    deg_to_rad,
    proj_height,
    proj_range,
    proj_time_flight,
    x_component_velocity,
    y_component_velocity_initial,
    vertical_distance,
    trajectory_points,
)


def plot_trajectory(
    v_i: float,
    angle_deg: float,
    save_path: str = "visuals/trajectory_plot.png",
    show_plot: bool = True,
    num_points: int = 300,
    figsize: tuple = (10, 6),
) -> str:
    """
    Generate and optionally display/save a trajectory plot.

    Args:
        v_i: Initial velocity (m/s)
        angle_deg: Launch angle (degrees)
        save_path: File path to save the image.
        show_plot: Whether to display the plot interactively.
        num_points: Number of points along the arc.
        figsize: Figure size in inches.

    Returns:
        Absolute path to the saved image.
    """
    save_path = Path(save_path)
    save_path.parent.mkdir(parents=True, exist_ok=True)

    xs, ys = trajectory_points(v_i, angle_deg, num_points=num_points)
    max_height = max(ys)
    total_range = proj_range(v_i, angle_deg)
    total_time = proj_time_flight(v_i, angle_deg)

    fig, ax = plt.subplots(figsize=figsize)

    # Main trajectory
    ax.plot(
        xs, ys,
        color="#0055a5",
        linewidth=3,
        label="Trajectory",
        zorder=3,
    )

    # Launch point
    ax.scatter(
        [0], [0],
        color="#00aa44",
        s=120,
        zorder=5,
        edgecolors="black",
        linewidth=1.2,
        label="Launch Point",
    )

    # Peak point
    peak_idx = ys.index(max(ys))
    ax.scatter(
        [xs[peak_idx]], [ys[peak_idx]],
        color="#ffaa00",
        s=120,
        zorder=5,
        edgecolors="black",
        linewidth=1.2,
        label=f"Peak ({max_height:.2f} m)",
    )

    # Landing point (where y returns to ~0; approximate end)
    landing_idx = next((i for i in reversed(range(len(ys))) if ys[i] <= 0.01), len(ys) - 1)
    ax.scatter(
        [xs[landing_idx]], [0],
        color="#cc2233",
        s=120,
        zorder=5,
        edgecolors="black",
        linewidth=1.2,
        label=f"Landing ({xs[landing_idx]:.2f} m)",
    )

    # Reference axes
    ax.axhline(0, color="#333333", linewidth=1.5, linestyle="-")
    ax.axvline(0, color="#333333", linewidth=1.5, linestyle="-", alpha=0.3)

    # Annotations
    info_text = (
        f"Initial Velocity: {v_i:.2f} m/s\n"
        f"Launch Angle: {angle_deg:.2f}°\n"
        f"Range: {total_range:.2f} m\n"
        f"Max Height: {max_height:.2f} m\n"
        f"Time of Flight: {total_time:.2f} s"
    )
    props = dict(boxstyle="round,pad=0.6", facecolor="wheat", alpha=0.9, edgecolor="gray")
    ax.text(
        0.02, 0.98,
        info_text,
        transform=ax.transAxes,
        fontsize=10,
        verticalalignment="top",
        bbox=props,
        family="monospace",
    )

    ax.set_title(
        "Projectile Motion Trajectory",
        fontsize=16,
        fontweight="bold",
        pad=15,
    )
    ax.set_xlabel("Horizontal Distance (m)", fontsize=12)
    ax.set_ylabel("Vertical Distance (m)", fontsize=12)
    ax.grid(True, linestyle="--", alpha=0.5, color="#bbbbbb")
    ax.set_axisbelow(True)
    ax.legend(loc="lower right", fontsize=10)

    # Adjust y-axis to show some headroom
    ax.set_ylim(bottom=min(ys) - 2, top=max(ys) + max_height * 0.1)
    ax.set_xlim(left=-2, right=xs[-1] + total_range * 0.05)

    fig.tight_layout()
    fig.savefig(str(save_path), dpi=200, bbox_inches="tight", facecolor="white")
    print(f"Plot saved to: {save_path.resolve()}")

    if show_plot:
        plt.show()

    plt.close(fig)
    return str(save_path.resolve())


if __name__ == "__main__":
    # Example usage: plot a standard trajectory
    plot_trajectory(30.0, 45.0)
