
import numpy as np
import trimesh
import pandas as pd

from pathlib import Path
from scipy.ndimage import distance_transform_edt, map_coordinates


def create_test_sdf(mesh, resolution=64):
    pitch = mesh.extents.max() / resolution

    voxel_grid = mesh.voxelized(pitch=pitch).fill()
    occupancy = voxel_grid.matrix.astype(bool)

    occupancy = np.pad(
        occupancy, 2, constant_values=False
    )

    inside = distance_transform_edt(occupancy)
    outside = distance_transform_edt(~occupancy)

    sdf = (outside - inside) * pitch

    inverse_transform = np.linalg.inv(voxel_grid.transform)

    return sdf, inverse_transform, pitch


def sample_surface(mesh):
    # Sample vertices and triangle face centers.
    vertices = np.asarray(mesh.vertices)

    triangles = mesh.triangles
    face_centers = triangles.mean(axis=1)

    return np.vstack([vertices, face_centers])


def query_sdf(points, sdf, inverse_transform):
    homogeneous = np.column_stack([
        points,
        np.ones(len(points))
    ])

    voxel_coordinates = (
        inverse_transform @ homogeneous.T
    ).T[:, :3]

    # Account for the two padding voxels.
    voxel_coordinates += 2

    coordinates = voxel_coordinates.T

    return map_coordinates(
        sdf,
        coordinates,
        order=1,
        mode="constant",
        cval=np.inf
    )


def check_sdf_collision(mesh1, mesh2, resolution=64):
    sdf1, inverse1, pitch1 = create_test_sdf(
        mesh1, resolution
    )

    sdf2, inverse2, pitch2 = create_test_sdf(
        mesh2, resolution
    )

    points1 = sample_surface(mesh1)
    points2 = sample_surface(mesh2)

    distances1 = query_sdf(points1, sdf2, inverse2)
    distances2 = query_sdf(points2, sdf1, inverse1)

    tolerance = max(pitch1, pitch2) * 0.75

    collision = (
        np.any(distances1 <= tolerance)
        or np.any(distances2 <= tolerance)
    )

    return collision


box1 = trimesh.creation.box(
    extents=[2, 2, 2]
)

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

    actual = check_sdf_collision(box1, box2)

    expected = scenario["expected"]

    correct = actual == expected

    results.append({
        "scenario": name,
        "expected_collision": expected,
        "actual_collision": actual,
        "correct": correct
    })

    print(
        f"{name}: Expected={expected}, "
        f"Actual={actual}, Correct={correct}"
    )


output = Path("results/collision_accuracy_sdf.csv")
output.parent.mkdir(parents=True, exist_ok=True)

pd.DataFrame(results).to_csv(output, index=False)

print("\nSDF accuracy tests complete!")
print("Correct predictions:", sum(r["correct"] for r in results))
print("Results saved:", output)
