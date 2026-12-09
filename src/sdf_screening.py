
import trimesh
import csv
import objaverse
from pathlib import Path


def screen_model(model_path):
    try:
        mesh = trimesh.load(model_path, force="mesh")
        faces = len(mesh.faces)

        valid_mesh = mesh.is_winding_consistent
        watertight = mesh.is_watertight
        valid_volume = (
            watertight and mesh.is_volume and mesh.volume > 0
        )

        low = 100 <= faces <= 5000
        medium = 5001 <= faces <= 25000
        high = 25001 <= faces <= 100000

        return {
            "file": Path(model_path).name,
            "faces": faces,
            "valid_mesh": valid_mesh,
            "watertight": watertight,
            "valid_volume": valid_volume,
            "low_poly": low,
            "medium_poly": medium,
            "high_poly": high,
            "accepted": (
                valid_mesh and watertight and valid_volume
                and (low or medium or high)
            )
        }

    except Exception as error:
        return {
            "file": Path(model_path).name,
            "faces": 0,
            "valid_mesh": False,
            "watertight": False,
            "valid_volume": False,
            "low_poly": False,
            "medium_poly": False,
            "high_poly": False,
            "accepted": False
        }


if __name__ == "__main__":
    uid_file = Path("data/sdf_candidates/geometry_low_candidates.txt")
    uids = uid_file.read_text().splitlines()[:15]

    print("Loading the first 10 candidates...")
    objects = objaverse.load_objects(
        uids=uids,
        download_processes=1
    )

    results = []

    for uid, model_path in objects.items():
        print("Screening:", uid)
        result = screen_model(model_path)
        result["uid"] = uid
        results.append(result)

    output = Path("data/sdf_candidates/geometry_low_screening_results.csv")
    fields = [
        "uid", "file", "faces", "valid_mesh", "watertight",
        "valid_volume", "low_poly", "medium_poly",
        "high_poly", "accepted"
    ]

    with output.open("w", newline="") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fields)
        writer.writeheader()
        writer.writerows(results)

    print("\nScreening complete!")
    print("Accepted:", sum(r["accepted"] for r in results))
    print("Rejected:", sum(not r["accepted"] for r in results))
    print("Results saved to:", output)
