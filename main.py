
import objaverse
import trimesh
import shutil
from pathlib import Path

uid = "6be9de75c7724f28b68d43871e37d6e5"

print("Downloading Bus model...")

objects = objaverse.load_objects(
    uids=[uid],
    download_processes=1
)

model_path = objects.get(uid)

if not model_path:
    print("Download failed. Model not counted.")
    raise SystemExit

mesh = trimesh.load(model_path, force="mesh")

faces = len(mesh.faces)
vertices = len(mesh.vertices)

print("\nMODEL ANALYSIS")
print("Name: VEHICLE - Bus LowPoly")
print("Vertices:", vertices)
print("Triangle faces:", faces)

if not 5001 <= faces <= 25000:
    raise ValueError("Outside medium-poly range.")

destination = Path("data/medium_poly") / f"{uid}.glb"
destination.parent.mkdir(parents=True, exist_ok=True)
shutil.copy2(model_path, destination)

print("Category: Medium-poly")
print("Saved to:", destination)
