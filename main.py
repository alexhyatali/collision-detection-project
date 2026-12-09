
import objaverse
import trimesh
import shutil
from pathlib import Path

uid = "85716cca8e644c3a9b7c7772923f5b5f"

print("Downloading Thomas...")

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
print("Name: Thomas")
print("Vertices:", vertices)
print("Triangle faces:", faces)

if not 25001 <= faces <= 100000:
    raise ValueError("Outside high-poly range.")

destination = Path("data/high_poly") / f"{uid}.glb"
destination.parent.mkdir(parents=True, exist_ok=True)
shutil.copy2(model_path, destination)

print("Category: High-poly")
print("Saved to:", destination)
