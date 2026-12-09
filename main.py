
import objaverse
import trimesh
import shutil
from pathlib import Path

# Our first Objaverse model
uid = "8476c4170df24cf5bbe6967222d1a42d"

print("Downloading first 3D model...")

# Download only one model
objects = objaverse.load_objects(
    uids=[uid],
    download_processes=1
)

model_path = objects.get(uid)

if not model_path:
    raise RuntimeError("Model download failed.")

# Retrieve metadata for this model only
metadata = objaverse.load_annotations(uids=[uid])[uid]

print("\nMODEL INFORMATION")
print("-----------------")
print("Name:", metadata["name"])
print("License:", metadata["license"])
print("Published face count:", metadata["faceCount"])

# Load the downloaded GLB model
mesh = trimesh.load(model_path, force="mesh")

# Measure actual geometry
face_count = len(mesh.faces)
vertex_count = len(mesh.vertices)

print("\nACTUAL GEOMETRY")
print("-----------------")
print("Vertices:", vertex_count)
print("Triangle faces:", face_count)

# Classify using our research thresholds
if face_count <= 5000:
    category = "Low-poly"
elif face_count <= 25000:
    category = "Medium-poly"
else:
    category = "High-poly"

print("Category:", category)

# Save the model in the appropriate dataset folder
folder = Path("data") / category.lower().replace("-", "_")
folder.mkdir(parents=True, exist_ok=True)

destination = folder / f"{uid}.glb"
shutil.copy2(model_path, destination)

print("\nSaved to:", destination)
