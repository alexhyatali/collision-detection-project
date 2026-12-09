
import numpy as np
import trimesh
import time

from scipy.ndimage import distance_transform_edt


def create_sdf(mesh, resolution=32):
    """
    Create an approximate voxel-based signed distance field.

    Negative = inside
    Zero = surface (approximately)
    Positive = outside
    """

    start_time = time.perf_counter()

    pitch = mesh.extents.max() / resolution

    voxel_grid = mesh.voxelized(pitch=pitch).fill()

    # Get occupied voxels
    occupancy = voxel_grid.matrix.astype(bool)

    # Add padding so outside distances can be calculated
    occupancy = np.pad(occupancy, 2, constant_values=False)

    # Calculate approximate signed distances
    inside_distance = distance_transform_edt(occupancy)
    outside_distance = distance_transform_edt(~occupancy)

    sdf = (outside_distance - inside_distance) * pitch

    creation_time = time.perf_counter() - start_time

    return {
        "sdf": sdf,
        "pitch": pitch,
        "creation_time": creation_time,
        "resolution": resolution,
        "watertight": mesh.is_watertight
    }
