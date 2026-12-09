
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

df = pd.read_csv("results/sdf_memory_results.csv")

summary = (
    df.groupby(["category", "model"])["memory_increase_mb"]
    .mean()
    .reset_index()
)

summary = (
    summary.groupby("category")["memory_increase_mb"]
    .agg(["mean", "std"])
    .reindex(["low_poly", "medium_poly", "high_poly"])
)

plt.figure(figsize=(9, 5))

plt.bar(
    ["Low-poly", "Medium-poly", "High-poly"],
    summary["mean"],
    yerr=summary["std"],
    capsize=6
)

plt.xlabel("Mesh Complexity")
plt.ylabel("Observed RSS Increase (MB)")
plt.title("SDF Memory Increase by Mesh Complexity")
plt.tight_layout()

output = Path("results/sdf_memory_comparison.png")
plt.savefig(output, dpi=300)
plt.show()

print(summary.round(4))
print("Graph saved:", output)
