
import trimesh
from src.bvh import check_collision

airplane = trimesh.load(
    "data/high_poly/935ec26dae3c4e848ab57640710b99dd.glb",
    force="mesh"
)

airplane_copy = airplane.copy()

# Move the second airplane far away
airplane_copy.apply_translation([1000, 1000, 1000])

result = check_collision(airplane, airplane_copy)

print("\nBVH NON-COLLISION TEST")
print("----------------------")
print("Collision detected:", result["collision"])
print("Execution time:", result["execution_time"], "seconds")
