
import trimesh
from pathlib import Path

output_folder = Path("data/sdf_synthetic")

categories = {
    "low_poly": 3,
    "medium_poly": 4,
    "high_poly": 6
}

# Different proportions create five variations per category.
shapes = [
    (1.0, 1.0, 1.0),
    (1.5, 1.0, 1.0),
    (1.0, 1.5, 1.0),
    (1.0, 1.0, 1.5),
    (1.5, 1.2, 0.8)
]

for category, subdivision in categories.items():
    folder = output_folder / category
    folder.mkdir(parents=True, exist_ok=True)

    for index, scale in enumerate(shapes, start=1):
        mesh = trimesh.creation.icosphere(
            subdivisions=subdivision,
            radius=1.0
        )

        mesh.apply_scale(scale)

        filename = folder / f"{category}_{index}.ply"
        mesh.export(filename)

        print(
            f"{filename}: "
            f"{len(mesh.faces)} faces | "
            f"Watertight: {mesh.is_watertight} | "
            f"Valid volume: {mesh.is_volume}"
        )

print("\nSynthetic SDF dataset generation complete!")
