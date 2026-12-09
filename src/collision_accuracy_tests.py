
import trimesh
import pandas as pd
from pathlib import Path
from bvh import check_collision

# Create two identical unit boxes.
box1 = trimesh.creation.box(extents=[2, 2, 2])

scenarios = {
    "separated": {
        "translation": [5, 0, 0],
        "expected": False
    },
    "overlapping": {
        "translation": [1, 0, 0],
        "expected": True
    },
    "touching": {
        "translation": [2, 0, 0],
        "expected": True
    }
}

results = []

for name, scenario in scenarios.items():
    box2 = box1.copy()
    box2.apply_translation(scenario["translation"])

    result = check_collision(box1, box2)

    actual = result["collision"]

    results.append({
        "scenario": name,
        "expected_collision": scenario["expected"],
        "actual_collision": actual,
        "correct": actual == scenario["expected"],
        "execution_time": result["execution_time"]
    })

    print(
        f"{name}: Expected={scenario['expected']}, "
        f"Actual={actual}, Correct={actual == scenario['expected']}"
    )

output = Path("results/collision_accuracy_bvh.csv")
pd.DataFrame(results).to_csv(output, index=False)

print("\nBVH accuracy tests complete!")
print("Results saved:", output)
