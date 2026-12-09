
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

df = pd.read_csv("results/sdf_repeated_results.csv")

# Average the 20 repetitions for each model.
model_summary = (
    df.groupby(["category", "model"])["creation_time"]
    .mean()
    .reset_index()
)

# Calculate category averages and variation across models.
summary = (
    model_summary.groupby("category")["creation_time"]
    .agg(["mean", "std"])
    .reindex(["low_poly", "medium_poly", "high_poly"])
)

labels = ["Low-poly", "Medium-poly", "High-poly"]

plt.figure(figsize=(9, 5))

plt.bar(
    labels,
    summary["mean"],
    yerr=summary["std"],
    capsize=6
)

plt.xlabel("Mesh Complexity")
plt.ylabel("Average SDF Creation Time (seconds)")
plt.title("SDF Creation Time by Mesh Complexity")
plt.tight_layout()

output = Path("results/sdf_creation_time_repeated.png")
plt.savefig(output, dpi=300)
plt.show()

print(summary.round(6))
print("\nGraph saved to:", output)
