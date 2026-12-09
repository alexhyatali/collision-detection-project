
import pandas as pd
from pathlib import Path

all_results = []

def add_result(method, metric, group, count, mean, std=None):
    all_results.append({
        "method": method,
        "metric": metric,
        "category_or_scenario": group,
        "sample_count": count,
        "mean": mean,
        "standard_deviation": std
    })


# =========================
# BVH PERFORMANCE
# =========================

bvh = pd.read_csv("results/bvh_all_models.csv")

for (category, scenario), group in bvh.groupby(
    ["category", "scenario"]
):
    add_result(
        "BVH",
        f"execution_time_{scenario}",
        category,
        len(group),
        group["execution_time"].mean(),
        group["execution_time"].std()
    )


# =========================
# SDF CREATION TIME
# =========================

sdf = pd.read_csv("results/sdf_repeated_results.csv")

model_means = (
    sdf.groupby(["category", "model"])["creation_time"]
    .mean()
    .reset_index()
)

for category, group in model_means.groupby("category"):
    add_result(
        "SDF",
        "creation_time",
        category,
        len(group),
        group["creation_time"].mean(),
        group["creation_time"].std()
    )


# =========================
# SDF MEMORY
# =========================

memory = pd.read_csv("results/sdf_memory_isolated.csv")

for category, group in memory.groupby("category"):
    add_result(
        "SDF",
        "additional_peak_RSS_MB",
        category,
        len(group),
        group["peak_increase_mb"].mean(),
        group["peak_increase_mb"].std()
    )


# =========================
# CCD PERFORMANCE
# =========================

ccd = pd.read_csv("results/ccd_results.csv")

for speed, group in ccd.groupby("speed"):
    add_result(
        "CCD",
        "execution_time",
        speed,
        len(group),
        group["execution_time"].mean(),
        group["execution_time"].std()
    )


# =========================
# ACCURACY RESULTS
# =========================

accuracy_files = {
    "BVH": "results/collision_accuracy_bvh.csv",
    "SDF": "results/collision_accuracy_sdf.csv",
    "CCD": "results/collision_accuracy_ccd.csv"
}

for method, filename in accuracy_files.items():
    df = pd.read_csv(filename)

    correct = int(df["correct"].sum())
    total = len(df)

    add_result(
        method,
        "controlled_test_accuracy",
        "3_test_scenarios",
        total,
        correct / total,
        None
    )


# =========================
# SAVE MASTER RESULTS
# =========================

output = Path("results/consolidated_results.csv")
output.parent.mkdir(parents=True, exist_ok=True)

final_df = pd.DataFrame(all_results)
final_df.to_csv(output, index=False)

print("\nCONSOLIDATED RESULTS")
print("====================")
print(final_df.to_string(index=False))

print("\nTotal summary rows:", len(final_df))
print("Saved to:", output)
