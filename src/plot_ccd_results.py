
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

df = pd.read_csv("results/ccd_results.csv")

summary = (
    df.groupby("speed")["execution_time"]
    .agg(["mean", "std"])
    .reindex(["slow", "medium", "fast"])
)

plt.figure(figsize=(9, 5))

plt.bar(
    ["Short path", "Medium path", "Long path"],
    summary["mean"],
    yerr=summary["std"],
    capsize=6
)

plt.xlabel("Movement Path")
plt.ylabel("Average Execution Time (seconds)")
plt.title("CCD Execution Time by Movement Path")
plt.tight_layout()

output = Path("results/ccd_execution_time.png")
plt.savefig(output, dpi=300)
plt.show()

print(summary.round(8))
print("Graph saved:", output)
