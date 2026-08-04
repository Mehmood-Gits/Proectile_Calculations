"""
Unit tests for projectile motion calculations.
Run with: python -m pytest tests/test_projectiles.py -v
"""

import math
import pytest

from projectile_calculations import (
    G,
    deg_to_rad,
    theta,
    x_component_velocity,
    y_component_velocity_initial,
    y_component_velocity_at_time,
    velocity_magnitude,
    horizontal_distance,
    vertical_distance,
    proj_height,
    proj_time_flight,
    proj_range,
    trajectory_points,
)


class TestBasicConversions:
    def test_deg_to_rad(self):
        assert math.isclose(deg_to_rad(180), math.pi, abs_tol=1e-9)
        assert math.isclose(deg_to_rad(90), math.pi / 2, abs_tol=1e-9)
        assert math.isclose(deg_to_rad(0), 0, abs_tol=1e-9)

    def test_theta_from_input(self):
        assert math.isclose(theta(angle_input="45"), 45.0, abs_tol=1e-6)

    def test_theta_from_velocity(self):
        # v_y = 1, v_x = 1 => 45°
        result = theta(angle_input="", v_y=1.0, v_x=1.0)
        assert math.isclose(result, 45.0, abs_tol=1e-6)

    def test_theta_normalization(self):
        result = theta(angle_input="", v_y=-1.0, v_x=1.0)
        assert math.isclose(result, 315.0, abs_tol=1e-6)


class TestVelocityComponents:
    def test_x_component(self):
        assert math.isclose(x_component_velocity(10, 0), 10.0, abs_tol=1e-6)
        assert math.isclose(x_component_velocity(10, 90), 0.0, abs_tol=1e-6)
        assert math.isclose(x_component_velocity(10, 60), 5.0, abs_tol=1e-6)

    def test_y_initial(self):
        assert math.isclose(y_component_velocity_initial(10, 0), 0.0, abs_tol=1e-6)
        assert math.isclose(y_component_velocity_initial(10, 90), 10.0, abs_tol=1e-6)
        assert math.isclose(y_component_velocity_initial(10, 30), 5.0, abs_tol=1e-6)

    def test_y_at_time(self):
        # v0 = 10 m/s at 90° => v_y at t=1 => 10 - 9.80665 = 0.19335
        result = y_component_velocity_at_time(10, 90, 1)
        assert math.isclose(result, 10 - G, abs_tol=1e-6)

    def test_velocity_magnitude(self):
        assert math.isclose(velocity_magnitude(3, 4), 5.0, abs_tol=1e-6)


class TestDistances:
    def test_horizontal_distance(self):
        assert math.isclose(horizontal_distance(5, 2), 10.0, abs_tol=1e-6)

    def test_vertical_distance_free_fall(self):
        # From rest, after 2s: y = -0.5 * 9.80665 * 4 = -19.6133
        result = vertical_distance(0, 2)
        assert math.isclose(result, -0.5 * G * 4, abs_tol=1e-6)

    def test_vertical_distance_with_initial_velocity(self):
        result = vertical_distance(10, 1)
        assert math.isclose(result, 10 - 0.5 * G, abs_tol=1e-6)


class TestProjectileFormulas:
    def test_height_90_degrees(self):
        # At 90° max height = v² / (2g)
        result = proj_height(20, 90)
        expected = 400 / (2 * G)
        assert math.isclose(result, expected, abs_tol=1e-6)

    def test_time_of_flight_90_degrees(self):
        result = proj_time_flight(20, 90)
        expected = 40 / G
        assert math.isclose(result, expected, abs_tol=1e-6)

    def test_range_45_degrees(self):
        # sin(90°) = 1 => v² / g
        result = proj_range(20, 45)
        expected = 400 / G
        assert math.isclose(result, expected, abs_tol=1e-6)

    def test_range_0_degrees_is_zero(self):
        assert math.isclose(proj_range(10, 0), 0.0, abs_tol=1e-9)
        assert math.isclose(proj_range(10, 90), 0.0, abs_tol=1e-9)

    def test_negative_velocity_raises_error(self):
        with pytest.raises(ValueError):
            proj_range(-10, 45)
        with pytest.raises(ValueError):
            proj_height(-5, 30)


class TestTrajectoryPoints:
    def test_trajectory_points_shape(self):
        xs, ys = trajectory_points(20, 45, num_points=50)
        assert len(xs) == 50
        assert len(ys) == 50
        assert xs[0] == 0
        assert ys[0] == 0
        # Y should peak in the middle roughly
        assert max(ys) > 0
        # At end, y should return close to 0
        assert abs(ys[-1]) < 0.1


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
