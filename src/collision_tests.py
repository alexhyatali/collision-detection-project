
import numpy as np
import trimesh

from src.bvh import check_collision


def run_collision_experiment(mesh, scenario, repetitions=20):
    """
    Run repeated BVH collision tests.

    Scenarios:
    - overlap: Two identical meshes in the same position.
    - separate: Two identical meshes far apart.
    """

    mesh1 = mesh.copy()
    mesh2 = mesh.copy()

    if scenario == "overlap":
        mesh2.apply_translation([0, 0, 0])

    elif scenario == "separate":
        mesh2.apply_translation([1000, 1000, 1000])

    else:
        raise ValueError("Unknown collision scenario")

    results = []

    for run in range(repetitions):

        result = check_collision(mesh1, mesh2)

        results.append({
            "scenario": scenario,
            "run": run + 1,
            "collision_detected": result["collision"],
            "execution_time": result["execution_time"]
        })

    return results
