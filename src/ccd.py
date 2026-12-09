
import numpy as np
import time


def check_ccd_collision(
    moving_start,
    moving_end,
    moving_radius,
    stationary_center,
    stationary_radius
):
    start_time = time.perf_counter()

    start = np.array(moving_start, dtype=float)
    end = np.array(moving_end, dtype=float)
    stationary = np.array(stationary_center, dtype=float)

    # Relative movement
    position = start - stationary
    velocity = end - start

    # Combined sphere radius
    radius = moving_radius + stationary_radius

    a = np.dot(velocity, velocity)
    b = 2 * np.dot(position, velocity)
    c = np.dot(position, position) - radius**2

    collision_detected = False
    collision_time = None

    if c <= 0:
        collision_detected = True
        collision_time = 0.0

    elif a > 0:
        discriminant = b**2 - 4 * a * c

        if discriminant >= 0:
            t1 = (-b - np.sqrt(discriminant)) / (2 * a)
            t2 = (-b + np.sqrt(discriminant)) / (2 * a)

            valid_times = [
                t for t in (t1, t2)
                if 0 <= t <= 1
            ]

            if valid_times:
                collision_detected = True
                collision_time = min(valid_times)

    execution_time = time.perf_counter() - start_time

    return {
        "collision_detected": collision_detected,
        "collision_time": collision_time,
        "execution_time": execution_time
    }
