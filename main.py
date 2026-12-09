
import trimesh
import csv
from pathlib import Path

categories = {
    "low_poly": (100, 5000),
    "medium_poly": (5001, 25000),
    "high_poly": (25001, 100000)
}

rows = []

for category, limits in categories.items():
    folder = Path("data") / category

    for file in folder.glob("*.glb"):
        mesh = trimesh.load(file, force="mesh")

        faces = len(mesh.faces)
        vertices = len(mesh.vertices)

        rows.append({
            "model": file.stem,
            "category": category,
            "vertices": vertices,
            "triangle_faces": faces,
            "file": str(file),
            "within_range": limits[0] <= faces <= limits[1]
        })

output = Path("data/dataset_inventory.csv")

with output.open("w", newline="") as csvfile:
    writer = csv.DictWriter(
        csvfile,
        fieldnames=rows[0].keys()
    )
    writer.writeheader()
    writer.writerows(rows)

print("\nDATASET INVENTORY")
print("-----------------")

for category in categories:
    count = sum(r["category"] == category for r in rows)
    print(category, ":", count, "models")

print("\nTotal models:", len(rows))
print("All models within range:", all(r["within_range"] for r in rows))
print("Inventory saved to:", output)
