
import fcl
import trimesh
import numpy as np
import time


def create_bvh(mesh):
    """
    Build a BVH collision model from a triangular mesh.
    """

    vertices = np.asarray(mesh.vertices, dtype=np.float64)
    triangles = np.asarray(mesh.faces, dtype=np.int32)

    model = fcl.BVHModel()
    model.beginModel(len(triangles), len(vertices))
    model.addSubModel(vertices, triangles)
    model.endModel()

    return model


def check_collision(mesh1, mesh2):
    """
    Check whether two 3D meshes collide using BVH.
    """

    bvh1 = create_bvh(mesh1)
    bvh2 = create_bvh(mesh2)

    object1 = fcl.CollisionObject(bvh1)
    object2 = fcl.CollisionObject(bvh2)

    request = fcl.CollisionRequest()
    result = fcl.CollisionResult()

    start_time = time.perf_counter()

    fcl.collide(object1, object2, request, result)

    end_time = time.perf_counter()

    return {
        "collision": result.is_collision,
        "execution_time": end_time - start_time
    }
