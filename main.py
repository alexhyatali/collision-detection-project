
import trimesh
import csv
from pathlib import Path

from src.collision_tests import run_collision_experiment

# Load our first high-poly model
model_path = (
    "data/high_poly/"
    "935ec26dae3c4e848ab57640710b99dd.glb"
)

mesh = trimesh.load(model_path, force="mesh")

print("BVH EXPERIMENT")
print("----------------------")
print("Model: Aerobatic Airplane")
print("Triangle faces:", len(mesh.faces))

all_results = []

# Run both scenarios 20 times
for scenario in ["overlap", "separate"]:

    print("\nRunning scenario:", scenario)

    results = run_collision_experiment(
        mesh,
        scenario,
        repetitions=20
    )

    all_results.extend(results)

    collisions = sum(
        result["collision_detected"]
        for result in results
    )

    average_time = sum(
        result["execution_time"]
        for result in results
    ) / len(results)

    print("Runs:", len(results))
    print("Collisions detected:", collisions)
    print("Average execution time:", average_time)

# Save results to CSV
output = Path("results/bvh_results.csv")
output.parent.mkdir(parents=True, exist_ok=True)

with output.open("w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=all_results[0].keys()
    )
    writer.writeheader()
    writer.writerows(all_results)

print("\nResults saved to:", output)
print("Total experiments:", len(all_results))
