
import trimesh
import csv
from pathlib import Path

from src.collision_tests import run_collision_experiment

categories = ["low_poly", "medium_poly", "high_poly"]

all_results = []

for category in categories:

    folder = Path("data") / category
    model_files = sorted(folder.glob("*.glb"))

    for model_path in model_files:

        print("\nTesting:", model_path.name)

        mesh = trimesh.load(model_path, force="mesh")

        faces = len(mesh.faces)

        print("Category:", category)
        print("Triangle faces:", faces)

        for scenario in ["overlap", "separate"]:

            results = run_collision_experiment(
                mesh,
                scenario,
                repetitions=20
            )

            for result in results:
                result["model"] = model_path.stem
                result["category"] = category
                result["triangle_faces"] = faces

            all_results.extend(results)

            collisions = sum(
                r["collision_detected"] for r in results
            )

            average_time = sum(
                r["execution_time"] for r in results
            ) / len(results)

            print(
                scenario,
                "| collisions:", collisions,
                "| average time:", average_time
            )

output = Path("results/bvh_all_models.csv")
output.parent.mkdir(parents=True, exist_ok=True)

with output.open("w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=all_results[0].keys()
    )
    writer.writeheader()
    writer.writerows(all_results)

print("\n---------------------------")
print("BVH EXPERIMENT COMPLETE")
print("Models tested:", len(all_results) // 40)
print("Total measurements:", len(all_results))
print("Saved to:", output)
