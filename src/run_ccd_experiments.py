
import pandas as pd
from pathlib import Path
from ccd import check_ccd_collision

scenarios = {
    "slow": [-2, 0, 0],
    "medium": [-5, 0, 0],
    "fast": [-10, 0, 0]
}

results = []

for speed, start in scenarios.items():
    for run in range(100):
        result = check_ccd_collision(
            moving_start=start,
            moving_end=[10, 0, 0],
            moving_radius=1,
            stationary_center=[0, 0, 0],
            stationary_radius=1
        )

        results.append({
            "speed": speed,
            "run": run + 1,
            "collision_detected": result["collision_detected"],
            "collision_time": result["collision_time"],
            "execution_time": result["execution_time"]
        })

output = Path("results/ccd_results.csv")
pd.DataFrame(results).to_csv(output, index=False)

print("CCD experiments complete!")
print("Total measurements:", len(results))
print("Results saved:", output)
