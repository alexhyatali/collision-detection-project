
import trimesh


def load_mesh(file_path):
    """Load a 3D model from a file."""
    mesh = trimesh.load(file_path, force="mesh")

    if mesh.is_empty:
        raise ValueError("The 3D model is empty.")

    return mesh


def get_mesh_info(mesh):
    """Return basic information about a 3D model."""
    return {
        "vertices": len(mesh.vertices),
        "faces": len(mesh.faces),
        "bounds": mesh.bounds
    }


def classify_complexity(face_count):
    """Classify a model based on its number of faces."""
    if face_count <= 5000:
        return "Low-poly"
    elif face_count <= 25000:
        return "Medium-poly"
    else:
        return "High-poly"
