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
    for s in clip["samplers"]:
        time = acc[s["input"]]
        assert time["min"] == [0] and time["max"] == [2]
    result.update(joints=[doc["nodes"][i]["name"] for i in skin["joints"]],
                  clip=clip["name"], seconds=2)
    return result


def compare(runtime):
    files = {p.stem: glb(p) for p in ASSETS.glob("*.glb")}
    assert set(files) == set(runtime) == {"classic", "fold", "chick", "crane", "theatre"}
    for key, asset in files.items():
        actual = runtime[key]
        for field in ("triangles", "materials", "seconds", "clip"):
            assert asset.get(field) == actual.get(field), (key, field)
        assert set(asset.get("joints", [])) == set(actual.get("joints", [])), key
        assert all(abs(a-b)<.0001 for a, b in zip(asset["bounds_m"], actual["bounds_m"])), key
    return files


def verify():
    data = json.loads((ROOT / "validation.json").read_text(encoding="utf8"))
    if len(sys.argv) > 1:
        log = Path(sys.argv[1]).read_text(encoding="utf8")
        compare(json.loads(next(line[8:] for line in log.splitlines() if line.startswith("VOXY_OK "))))
    assert compare(data["godot"]) == data["glb"]
    inventory = json.loads((ROOT / "manifest.json").read_text(encoding="utf8"))
    for entry in inventory["files"]:
        payload = (ROOT / entry["path"]).read_bytes()
        assert hashlib.sha256(payload).hexdigest() == entry["sha256"], entry["path"]
        assert len(payload) == entry["bytes"]
        assert not re.search(rb"(?i)[a-z]:[\\/](?:users|codex|pycharmprojects)[\\/]", payload)
    print("PASS: artifact hashes, local paths, GLB skins, clips and Godot conservation")


if __name__ == "__main__":
    verify()
