"""Check the packaged bytes and compare actual GLB measurements with Godot."""
import hashlib
import json
import re
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "native" / "cast"


def glb(path):
    blob = path.read_bytes()
    magic, version, length, size, kind = struct.unpack_from("<4sIII4s", blob)
    assert (magic, version, length, kind) == (b"glTF", 2, len(blob), b"JSON")
    doc = json.loads(blob[20:20+size])
    assert not doc.get("images") and "uri" not in doc["buffers"][0]
    assert len(doc["meshes"]) == 1
    parts = doc["meshes"][0]["primitives"]
    acc = doc["accessors"]
    coords = [acc[p["attributes"]["POSITION"]] for p in parts]
    result = dict(nodes=len(doc["nodes"]), materials=len(doc["materials"]),
                  mesh_objects=sum("mesh" in node for node in doc["nodes"]),
                  images=len(doc.get("images", [])),
                  triangles=sum(acc[p["indices"]]["count"]//3 for p in parts),
                  bounds_m=[max(c["max"][i] for c in coords)-min(c["min"][i] for c in coords)
                            for i in range(3)])
    for part in parts:
        assert part.get("mode", 4) == 4 and part["material"] < result["materials"]
        assert "NORMAL" in part["attributes"]
    if path.stem == "theatre":
        assert not doc.get("skins") and not doc.get("animations")
        return result
    assert len(doc["skins"]) == len(doc["animations"]) == 1
    assert all({"JOINTS_0", "WEIGHTS_0"} <= p["attributes"].keys() for p in parts)
    skin = doc["skins"][0]
    clip = doc["animations"][0]
    assert {c["target"]["node"] for c in clip["channels"]} == set(skin["joints"])
    assert acc[skin["inverseBindMatrices"]]["count"] == len(skin["joints"])
    if path.stem in ("chick", "chick-fit"):
        names = {doc["nodes"][i]["name"]: i for i in skin["joints"]}
        assert set(names) == {"body", "head", "headset.R", "headset.L", "wing.R", "wing.L"}
        assert set(doc["nodes"][names["head"]]["children"]) == {names["headset.R"], names["headset.L"]}
        assert {"pad", "indigo", "piping", "chestnut", "espresso"} <= {m["name"] for m in doc["materials"]}
    for s in clip["samplers"]:
        time = acc[s["input"]]
        assert time["min"] == [0] and time["max"] == [2]
    result.update(joints=[doc["nodes"][i]["name"] for i in skin["joints"]],
                  clip=clip["name"], seconds=2)
    return result


def compare(runtime):
    files = {p.stem: glb(p) for p in ASSETS.glob("*.glb")}
    assert set(files) == set(runtime) == {"classic", "fold", "chick", "chick-fit", "crane", "theatre"}
    assert files["chick-fit"]["bounds_m"][0] < files["chick"]["bounds_m"][0]
    assert files["chick-fit"]["bounds_m"][1] == files["chick"]["bounds_m"][1]
    for key, asset in files.items():
        actual = runtime[key]
        for field in ("triangles", "materials", "seconds", "clip"):
            assert asset.get(field) == actual.get(field), (key, field)
        assert set(asset.get("joints", [])) == set(actual.get("joints", [])), key
        bounds = actual["bounds_m"]
        assert isinstance(bounds, list) and len(bounds) == 3, key
        assert all(abs(a - b) < .0001 for a, b in zip(asset["bounds_m"], bounds)), key
    return files


def check_artifact_row(inventory):
    readme = (ROOT / "README.md").read_text(encoding="utf8")
    row = next(line for line in readme.splitlines() if "](manifest.json)" in line)
    links = set(re.findall(r"(?<!!)\[[^\]]+\]\(([^)]+)\)", row))
    artifacts = {entry["path"] for entry in inventory["files"]}
    artifacts.difference_update({"README.md", ".gitattributes", ".gitignore"})
    assert links == artifacts | {"manifest.json"}, links ^ (artifacts | {"manifest.json"})


def check_counts(data):
    meshes = data["blender"]["meshes"]
    counts = data["blender"]["supplemental_counts"]
    assert counts["objects"] == sum(counts["objects_by_type"].values())
    assert counts["objects_by_type"]["MESH"] == len(meshes)
    for field in ("vertices", "faces"):
        assert counts[field] == sum(mesh[field] for mesh in meshes.values())
    assert counts["images"] == len(counts["viewer_images"]) + counts["other_images"]
    for field, total in data["supplemental_glb_totals"].items():
        assert total == sum(asset[field] for asset in data["glb"].values()), field


def verify():
    data = json.loads((ROOT / "validation.json").read_text(encoding="utf8"))
    seen_reports = set()
    for arg in sys.argv[1:]:
        lines = Path(arg).read_text(encoding="utf-8-sig").splitlines()
        reports = [line for line in lines if line.startswith(("VOXY_OK ", "VOXY_FIT_OK "))]
        assert reports, "Missing Godot test output"
        for line in reports:
            prefix, payload = line.split(" ", 1)
            observed = json.loads(payload)
            assert set(observed) == {"classic", "fold", "chick", "crane", "theatre"}
            if prefix == "VOXY_FIT_OK":
                observed["chick-fit"] = observed.pop("chick")
            compare({**data["godot"], **observed})
            seen_reports.add(prefix)
    if sys.argv[1:]:
        missing = {"VOXY_OK", "VOXY_FIT_OK"} - seen_reports
        assert not missing, f"Missing Godot reports: {sorted(missing)}"
    assert compare(data["godot"]) == data["glb"]
    inventory = json.loads((ROOT / "manifest.json").read_text(encoding="utf8"))
    check_counts(data)
    for rel, digest in data["chick_revision"]["sources"].items():
        assert hashlib.sha256((ROOT / rel).read_bytes()).hexdigest() == digest, rel
    check_artifact_row(inventory)
    for entry in inventory["files"]:
        payload = (ROOT / entry["path"]).read_bytes()
        assert hashlib.sha256(payload).hexdigest() == entry["sha256"], entry["path"]
        assert len(payload) == entry["bytes"]
        assert not re.search(rb"(?i)[a-z]:[\\/](?:users|codex|pycharmprojects)[\\/]", payload)
    print("PASS: artifact hashes, local paths, GLB skins, clips and Godot conservation")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Validation requires Python assertions")
    verify()
