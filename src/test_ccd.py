
from ccd import check_ccd_collision

# A sphere moves from left to right,
# passing directly through a stationary sphere.

result = check_ccd_collision(
    moving_start=[-5, 0, 0],
    moving_end=[5, 0, 0],
    moving_radius=1,
    stationary_center=[0, 0, 0],
    stationary_radius=1
)

print("CCD TEST")
print("--------")
print("Collision detected:", result["collision_detected"])
print("Collision time:", result["collision_time"])
print("Execution time:", result["execution_time"])
