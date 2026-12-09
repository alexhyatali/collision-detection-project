
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load BVH experiment results
df = pd.read_csv("results/bvh_all_models.csv")

# Calculate average time per model and scenario
summary = df.groupby(
    ["model", "category", "triangle_faces", "scenario"]
)["execution_time"].mean().reset_index()

# Calculate average time per complexity category
category_summary = df.groupby(
    ["category", "scenario"]
)["execution_time"].mean().reset_index()

print("\nAVERAGE EXECUTION TIME BY CATEGORY")
print(category_summary.to_string(index=False))

# Graph 1: Triangle count vs execution time
for scenario in ["overlap", "separate"]:
    subset = summary[summary["scenario"] == scenario]

    plt.figure()
    plt.scatter(
        subset["triangle_faces"],
        subset["execution_time"]
    )
    plt.xlabel("Triangle Faces")
    plt.ylabel("Average Execution Time (seconds)")
    plt.title(f"BVH: Triangle Count vs Execution Time ({scenario})")
    plt.savefig(f"results/bvh_{scenario}_complexity.png")
    plt.close()

# Graph 2: Category comparison
for scenario in ["overlap", "separate"]:
    subset = category_summary[
        category_summary["scenario"] == scenario
    ]

    plt.figure()
    plt.bar(subset["category"], subset["execution_time"])
    plt.xlabel("Geometry Complexity")
    plt.ylabel("Average Execution Time (seconds)")
    plt.title(f"BVH Performance by Category ({scenario})")
    plt.savefig(f"results/bvh_{scenario}_categories.png")
    plt.close()

print("\nGraphs saved in results/")
