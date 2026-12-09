
import trimesh
import pandas as pd
from pathlib import Path
from sdf import create_sdf

data_folder = Path("data/sdf_synthetic")
results = []
repetitions = 20

for category in ["low_poly", "medium_poly", "high_poly"]:
    for model_path in sorted((data_folder / category).glob("*.ply")):
        mesh = trimesh.load(model_path)

        print(f"Testing {model_path.name}...")

        for run in range(1, repetitions + 1):
            result = create_sdf(mesh, resolution=32)

            results.append({
                "model": model_path.name,
                "category": category,
                "faces": len(mesh.faces),
                "run": run,
                "creation_time": result["creation_time"],
                "watertight": mesh.is_watertight
            })

output = Path("results/sdf_repeated_results.csv")
pd.DataFrame(results).to_csv(output, index=False)

print("\nRepeated SDF experiments complete!")
print("Models tested:", 15)
print("Repetitions per model:", repetitions)
print("Total measurements:", len(results))
print("Results saved:", output)
