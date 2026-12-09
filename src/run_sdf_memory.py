
import trimesh
import pandas as pd
import psutil
import os
import gc
from pathlib import Path
from sdf import create_sdf

process = psutil.Process(os.getpid())
data_folder = Path("data/sdf_synthetic")
results = []

for category in ["low_poly", "medium_poly", "high_poly"]:
    for model_path in sorted((data_folder / category).glob("*.ply")):
        gc.collect()

        mesh = trimesh.load(model_path)
        memory_before = process.memory_info().rss / (1024 * 1024)

        sdf_result = create_sdf(mesh, resolution=32)

        memory_after = process.memory_info().rss / (1024 * 1024)
        memory_used = max(0, memory_after - memory_before)

        results.append({
            "model": model_path.name,
            "category": category,
            "faces": len(mesh.faces),
            "memory_before_mb": memory_before,
            "memory_after_mb": memory_after,
            "memory_increase_mb": memory_used,
            "watertight": mesh.is_watertight
        })

        print(
            f"{model_path.name}: "
            f"Memory increase = {memory_used:.4f} MB"
        )

        del sdf_result, mesh

output = Path("results/sdf_memory_results.csv")
pd.DataFrame(results).to_csv(output, index=False)

print("\nMemory experiments complete!")
print("Models tested:", len(results))
print("Results saved:", output)
