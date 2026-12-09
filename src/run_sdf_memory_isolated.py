
import os
import sys
import json
import gc
import subprocess
import resource
import psutil
import trimesh
import pandas as pd

from pathlib import Path
from sdf import create_sdf


def run_worker(model_path):
    process = psutil.Process(os.getpid())

    mesh = trimesh.load(model_path)
    gc.collect()

    # Record memory high-water mark before SDF creation.
    baseline_peak = (
        resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024
    )
    baseline_rss = process.memory_info().rss

    result = create_sdf(mesh, resolution=32)

    # Record peak memory after SDF creation.
    peak_after = (
        resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024
    )

    print(json.dumps({
        "baseline_rss_mb": baseline_rss / (1024 * 1024),
        "peak_rss_mb": peak_after / (1024 * 1024),
        "peak_increase_mb": max(
            0, peak_after - baseline_peak
        ) / (1024 * 1024),
        "faces": len(mesh.faces),
        "watertight": mesh.is_watertight
    }))


if __name__ == "__main__":

    if len(sys.argv) == 3 and sys.argv[1] == "--worker":
        run_worker(sys.argv[2])
        sys.exit(0)

    results = []
    data_folder = Path("data/sdf_synthetic")

    for category in ["low_poly", "medium_poly", "high_poly"]:
        for model_path in sorted(
            (data_folder / category).glob("*.ply")
        ):
            print("Measuring:", model_path.name)

            completed = subprocess.run(
                [sys.executable, __file__, "--worker", str(model_path)],
                capture_output=True,
                text=True,
                check=True
            )

            measurements = json.loads(
                completed.stdout.strip().splitlines()[-1]
            )

            results.append({
                "model": model_path.name,
                "category": category,
                **measurements
            })

            print(
                "Peak increase:",
                round(measurements["peak_increase_mb"], 4),
                "MB"
            )

    output = Path("results/sdf_memory_isolated.csv")
    pd.DataFrame(results).to_csv(output, index=False)

    print("\nIsolated memory experiments complete!")
    print("Models tested:", len(results))
    print("Results saved:", output)
