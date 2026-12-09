
import objaverse
import trimesh
import shutil
from pathlib import Path

uid = "ee9ce6c896664ab6a86a0c3f9d52f276"

print("Downloading Truck Mercedes...")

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
print("Name: Truck Mercedes")
print("Vertices:", vertices)
print("Triangle faces:", faces)

if not 25001 <= faces <= 100000:
    raise ValueError("Outside high-poly range.")

destination = Path("data/high_poly") / f"{uid}.glb"
destination.parent.mkdir(parents=True, exist_ok=True)
shutil.copy2(model_path, destination)

print("Category: High-poly")
print("Saved to:", destination)
