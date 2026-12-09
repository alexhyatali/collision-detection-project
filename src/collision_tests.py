
import fcl
import numpy as np


def run_collision_experiment(mesh, scenario, repetitions=20):

    mesh1 = mesh.copy()
    mesh2 = mesh.copy()

    if scenario == "overlap":
        mesh2.apply_translation([0, 0, 0])

    elif scenario == "separate":
        mesh2.apply_translation([1000, 1000, 1000])

    else:
        raise ValueError("Unknown collision scenario")

    # Build BVH models once
    def create_bvh(mesh):
        vertices = np.asarray(mesh.vertices, dtype=np.float64)
        triangles = np.asarray(mesh.faces, dtype=np.int32)

        model = fcl.BVHModel()
        model.beginModel(len(triangles), len(vertices))
        model.addSubModel(vertices, triangles)
        model.endModel()

        return model

    bvh1 = create_bvh(mesh1)
    bvh2 = create_bvh(mesh2)

    object1 = fcl.CollisionObject(bvh1)
    object2 = fcl.CollisionObject(bvh2)

    results = []

    for run in range(repetitions):

        request = fcl.CollisionRequest()
        result = fcl.CollisionResult()

        start = __import__("time").perf_counter()

        fcl.collide(object1, object2, request, result)

        end = __import__("time").perf_counter()

        results.append({
            "scenario": scenario,
            "run": run + 1,
            "collision_detected": result.is_collision,
            "execution_time": end - start
        })

    return results
