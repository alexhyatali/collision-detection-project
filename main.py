
import objaverse
import trimesh
import shutil
from pathlib import Path

uid = "aa1cd41249774e5e8105f5b74b0e0769"

print("Downloading Campervan...")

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
print("Name: Campervan")
print("Vertices:", vertices)
print("Triangle faces:", faces)

if not 5001 <= faces <= 25000:
    raise ValueError("Model is outside medium-poly range.")

destination = Path("data/medium_poly") / f"{uid}.glb"
destination.parent.mkdir(parents=True, exist_ok=True)
shutil.copy2(model_path, destination)

print("Category: Medium-poly")
print("Saved to:", destination)
