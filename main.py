
import objaverse
import trimesh
import shutil
from pathlib import Path

uid = "d6c314a387b94f31bc7cb8665877dc53"

print("Downloading low-poly model...")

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
print("Name: LP")
print("Vertices:", vertices)
print("Triangle faces:", faces)

if not 100 <= faces <= 5000:
    raise ValueError("Outside low-poly range.")

destination = Path("data/low_poly") / f"{uid}.glb"
destination.parent.mkdir(parents=True, exist_ok=True)
shutil.copy2(model_path, destination)

print("Category: Low-poly")
print("Saved to:", destination)
