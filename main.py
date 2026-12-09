
import objaverse
import trimesh
import shutil
from pathlib import Path

uid = "9382585b9e5c47999f83ed9658f82dcb"

print("Downloading Gee Bee...")

objects = objaverse.load_objects(
    uids=[uid],
    download_processes=1
)

model_path = objects.get(uid)

if not model_path:
    raise RuntimeError("Download failed.")

# Load and inspect the actual model
mesh = trimesh.load(model_path, force="mesh")

faces = len(mesh.faces)
vertices = len(mesh.vertices)

print("\nMODEL ANALYSIS")
print("----------------")
print("Model: Gee Bee")
print("Vertices:", vertices)
print("Triangle faces:", faces)

if 5001 <= faces <= 25000:
    print("Category: Medium-poly")
    destination = Path("data/medium_poly") / f"{uid}.glb"
else:
    print("Outside our medium-poly range.")
    raise ValueError("Unexpected face count.")

destination.parent.mkdir(parents=True, exist_ok=True)
shutil.copy2(model_path, destination)

print("\nSaved to:", destination)
