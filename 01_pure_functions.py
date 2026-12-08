import math
from typing import Final

GRAVITY: Final[float] = 9.81


def calculate_max_height(velocity: float, angle: float, gravity: float = GRAVITY) -> float:
    """Calculate the maximum projectile height in meters."""
    theta = math.radians(angle)
    return (velocity**2 * math.sin(theta)**2) / (2 * gravity)


def calculate_range(velocity: float, angle: float, gravity: float = GRAVITY) -> float:
    """Calculate the horizontal range in meters."""
    theta = math.radians(angle)
    return (velocity**2 * math.sin(2 * theta)) / gravity


def calculate_flight_time(velocity: float, angle: float, gravity: float = GRAVITY) -> float:
    """Calculate the total flight time in seconds."""
    theta = math.radians(angle)
    return (2 * velocity * math.sin(theta)) / gravity


def calculate_horizontal_velocity(velocity: float, angle: float) -> float:
    """Calculate the horizontal velocity in m/s."""
    return velocity * math.cos(math.radians(angle))


def calculate_vertical_velocity(velocity: float, angle: float) -> float:
    """Calculate the initial vertical velocity in m/s."""
    return velocity * math.sin(math.radians(angle))


if __name__ == "__main__":
    velocity: float = 30.0
    angle: float = 45.0

    print(f"Maximum height: {calculate_max_height(velocity, angle):.2f} m")
    print(f"Horizontal range: {calculate_range(velocity, angle):.2f} m")
    print(f"Flight time: {calculate_flight_time(velocity, angle):.2f} s")
    print(f"Horizontal velocity: {calculate_horizontal_velocity(velocity, angle):.2f} m/s")
    print(f"Vertical velocity: {calculate_vertical_velocity(velocity, angle):.2f} m/s")
