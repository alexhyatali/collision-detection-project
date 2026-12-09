
import trimesh

from src.geometry import get_mesh_info, classify_complexity

# Create a simple 3D cube for testing
mesh = trimesh.creation.box()

# Analyze the cube
info = get_mesh_info(mesh)

print("3D MODEL ANALYSIS")
print("-----------------")
print("Vertices:", info["vertices"])
print("Faces:", info["faces"])
print("Complexity:", classify_complexity(info["faces"]))
