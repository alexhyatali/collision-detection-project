
import trimesh
import numpy as np

path = (
    "data/high_poly/"
    "935ec26dae3c4e848ab57640710b99dd.glb"
)

mesh = trimesh.load(path, force="mesh")

components = mesh.split(only_watertight=False)

watertight = sum(c.is_watertight for c in components)
non_watertight = len(components) - watertight

face_counts = [len(c.faces) for c in components]

print("COMPONENT SUMMARY")
print("-----------------")
print("Total components:", len(components))
print("Watertight components:", watertight)
print("Non-watertight components:", non_watertight)
print("Largest component faces:", max(face_counts))
print("Smallest component faces:", min(face_counts))
print("Total faces:", sum(face_counts))

print("\nLargest 5 components:")

for component in sorted(
    components,
    key=lambda c: len(c.faces),
    reverse=True
)[:5]:
    print(
        "Faces:", len(component.faces),
        "| Watertight:", component.is_watertight
    )
