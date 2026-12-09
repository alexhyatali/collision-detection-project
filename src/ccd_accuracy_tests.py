
import pandas as pd
from pathlib import Path
from ccd import check_ccd_collision

scenarios = {
    "miss": {
        "start": [-5, 3, 0],
        "end": [5, 3, 0],
        "expected": False
    },
    "pass_through": {
        "start": [-5, 0, 0],
        "end": [5, 0, 0],
        "expected": True
    },
    "starts_touching": {
        "start": [-2, 0, 0],
        "end": [5, 0, 0],
        "expected": True
    }
}

results = []

for name, scenario in scenarios.items():

    result = check_ccd_collision(
        moving_start=scenario["start"],
        moving_end=scenario["end"],
        moving_radius=1,
        stationary_center=[0, 0, 0],
        stationary_radius=1
    )

    expected = scenario["expected"]
    actual = result["collision_detected"]

    correct = actual == expected

    results.append({
        "scenario": name,
        "expected_collision": expected,
        "actual_collision": actual,
        "correct": correct,
        "collision_time": result["collision_time"],
        "execution_time": result["execution_time"]
    })

    print(
        f"{name}: Expected={expected}, "
        f"Actual={actual}, Correct={correct}"
    )

output = Path("results/collision_accuracy_ccd.csv")
pd.DataFrame(results).to_csv(output, index=False)

print("\nCCD accuracy tests complete!")
print("Correct predictions:", sum(r["correct"] for r in results))
print("Results saved:", output)
