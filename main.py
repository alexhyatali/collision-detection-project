
import objaverse
import trimesh
import shutil
from pathlib import Path

uid = "75d95d639f9d41e3adef6f74a6f45305"

print("Downloading Ford F150-FBI...")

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
print("Name: Ford F150-FBI")
print("Vertices:", vertices)
print("Triangle faces:", faces)

if not 25001 <= faces <= 100000:
    raise ValueError("Outside high-poly range.")

destination = Path("data/high_poly") / f"{uid}.glb"
destination.parent.mkdir(parents=True, exist_ok=True)
shutil.copy2(model_path, destination)

print("Category: High-poly")
print("Saved to:", destination)
