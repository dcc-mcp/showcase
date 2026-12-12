"""Build independent GLBs, reopen the editable master and render the hero."""
from importlib import import_module
from math import pi, sin, cos
from pathlib import Path
import json
import sys

import bpy
from mathutils import Vector

ROOT = Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "recipe"))
import cast
from shapes import paint
from theatre import theatre

OUT = ROOT / "build"
ASSETS = ROOT / "native" / "cast"
USE_ADAPTER = "--adapter" in sys.argv
SCENE = bpy.context.scene
SCENE.render.fps = 24
SCENE.frame_start, SCENE.frame_end = 0, 48
SCENE.unit_settings.system = "METRIC"
bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete()
bpy.data.orphans_purge(do_recursive=True)
OUT.mkdir(exist_ok=True)
ASSETS.mkdir(parents=True, exist_ok=True)
calls = []


def adapter(skill, command, **params):
    tool = import_module(f"dcc_mcp_blender.skills.blender-{skill}.scripts.{command}")
    response = tool.main(**params)
    if not response.get("success") or response["context"].get("warnings"):
        raise RuntimeError(response)
    calls.append(command)
    print("Adapter OK", command)


def export(name, objects):
    path = str(ASSETS / (name + ".glb"))
    options = dict(export_format="GLB", export_animations=len(objects)>1,
                   export_animation_mode="ACTIVE_ACTIONS", export_frame_range=True,
                   export_force_sampling=True, export_yup=True, export_texcoords=False)
    if USE_ADAPTER:
        adapter("interchange", "export_gltf", path=path,
                object_names=[obj.name for obj in objects], options=options)
    else:
        bpy.ops.object.select_all(action="DESELECT")
        for obj in objects:
            obj.select_set(True)
        bpy.ops.export_scene.gltf(filepath=path, use_selection=True, **options)


def animate(rig, name, phase):
    for frame in range(0, 49, 3):
        t = frame*pi/24 + phase
        for b in rig.pose.bones:
            b.rotation_mode = "XYZ"
            if b.name == "body":
                lift = {"classic": .109, "crane": .082}.get(name, .018)
                b.location.z = lift*(1+sin(t))
                b.rotation_euler = (.029*cos(t), .058*sin(t), .112*cos(t))
            elif b.name.startswith(("paw", "wing")):
                sign = 1 if b.name.endswith("L") else -1
                if name == "crane":
                    b.rotation_euler.x = sign*.428*sin(2*t)
                else:
                    b.rotation_euler.y = sign*(.34*sin(2*t+sign)-.156)
                    b.rotation_euler.x = -.196*cos(t+sign)
            elif b.name.startswith("headset."):
                # A shared forward opening and mirrored, short-range compliance.
                side = 1 if b.name.endswith(".L") else -1
                b.rotation_euler = (.024*cos(2*t), -.020*side*cos(2*t), 0)
            elif b.name == "head":
                b.rotation_euler = (.088*cos(2*t), .102*sin(t), -.155*cos(t))
            else:
                b.rotation_euler.y = .145*cos(2*t)
                if b.name == "crown":
                    b.location.z = .042*sin(2*t)
                    b.rotation_euler.z = .213*sin(t)
            b.keyframe_insert("rotation_euler", frame=frame)
            b.keyframe_insert("location", frame=frame)
    if name == "chick":
        # Preserve the original head/wing timing and rock about the lowest toe.
        # A foot must always touch the plinth, without sinking through it.
        mesh = rig.children[0]
        toe_ids = {i for p in mesh.data.polygons
                   if mesh.material_slots[p.material_index].name == "bill"
                   for i in p.vertices if mesh.data.vertices[i].co.z < .3}
        b = rig.pose.bones["body"]
        pivot = b.bone.head_local.copy()
        toes = [mesh.data.vertices[i].co-pivot for i in toe_ids]
        for frame in range(49):
            SCENE.frame_set(frame)
            rot = b.rotation_euler.to_matrix()
            b.location.z = -pivot.z - min((rot @ v).z for v in toes)
            b.keyframe_insert("location", index=2, frame=frame)
    rig.animation_data.action.name = name + "_loop"
    SCENE.frame_set(0)


def actor(builder, location, yaw, phase, *, cut=None, solo=False):
    name = builder.__name__
    form, pivots = builder(cut) if cut else builder()
    mesh = form.bake(name, skin=True)
    data = bpy.data.armatures.new(name)
    rig = bpy.data.objects.new(name + "_rig", data)
    bpy.context.collection.objects.link(rig)
    bpy.context.view_layer.objects.active = rig
    bpy.ops.object.mode_set(mode="EDIT")
    for key, pos in pivots.items():
        bone = data.edit_bones.new(key)
        bone.head, bone.tail = pos, Vector(pos)+Vector((0, .15, 0))
        if key != "body":
            bone.parent = data.edit_bones["head" if key.startswith("headset.") else "body"]
    bpy.ops.object.mode_set(mode="OBJECT")
    mesh.parent = rig
    mesh.modifiers.new("Skin", "ARMATURE").object = rig
    animate(rig, name, phase)
    if cut:
        rig["character_id"], rig["body_cut"], rig["gender"] = "voxy.c", cut, "male"
    if not solo or cut == "fit":
        export("chick-fit" if cut == "fit" else name, [rig, mesh])
    rig.location, rig.rotation_euler.z = location, yaw


def light(name, pos, energy, size, color):
    data = bpy.data.lights.new(name, "AREA")
    data.energy, data.shape, data.size, data.color = energy, "DISK", size, color
    obj = bpy.data.objects.new(name, data)
    bpy.context.collection.objects.link(obj)
    obj.location = pos
    obj.rotation_euler = (Vector((0, 0, .86))-obj.location).to_track_quat("-Z", "Y").to_euler()


def inventory():
    return {o.name: dict(vertices=len(o.data.vertices), faces=len(o.data.polygons),
                         materials=[m.name for m in o.data.materials],
                         dims_m=[round(d, 5) for d in o.dimensions])
            for o in bpy.context.scene.objects if o.type == "MESH"}


actor(cast.classic, (-1.939, .015, .088), .31, .38)
actor(cast.fold, (1.939, .015, .088), -.27, 3.5)
actor(cast.chick, (0, -.396, .088), .18, 1.8, cut="standard")
actor(cast.crane, (0, .025, 2.23), -.24, .51)
export("theatre", [theatre().bake("theatre")])
light("Apricot", (-3, -4.4, 6), 583, 4, (1, .816, .644))
light("Skylight", (4.2, -2.4, 3.7), 347, 4, (.642, .823, 1))
light("Footlight", (0, -4, 1.7), 86, 3.4, (1, .836, .764))
light("Rim", (.48, 1.39, 4), 425, 2.7, (1, .665, .361))
bpy.ops.object.camera_add(location=(0, -12, 4.057))
cam = SCENE.camera = bpy.context.object
cam.rotation_euler = (Vector((0, 0, 1.411))-cam.location).to_track_quat("-Z", "Y").to_euler()
cam.data.type, cam.data.ortho_scale = "ORTHO", 7.137
SCENE.render.engine = "CYCLES"
SCENE.world.color = (.1, .11, .19)
SCENE.view_settings.exposure = -.32
SCENE.cycles.samples, SCENE.cycles.max_bounces = 12, 4
SCENE.cycles.use_denoising = True
SCENE.cycles.seed = 12
SCENE.view_settings.view_transform = "AgX"
SCENE.view_settings.look = "AgX - Medium High Contrast"
SCENE.render.resolution_x, SCENE.render.resolution_y = 1280, 720
SCENE.render.resolution_percentage = 100
SCENE.render.image_settings.file_format = "JPEG"
SCENE.render.image_settings.quality = 92
# JPEG comments otherwise expose the absolute master path, even without an overlay.
SCENE.render.use_stamp_filename = False
SCENE.render.use_stamp_date = False
SCENE.render.use_stamp_render_time = False
SCENE.render.filepath = "//hero.jpg"
SCENE.frame_set(0)
bpy.context.preferences.filepaths.save_version = 0
before = inventory()
master = str(OUT / "theatre.blend")
if USE_ADAPTER:
    adapter("scene", "save_scene", filepath=master)
else:
    bpy.ops.wm.save_as_mainfile(filepath=master, compress=False)
bpy.ops.wm.open_mainfile(filepath=master)
assert before == inventory() and not bpy.data.libraries
assert len([o for o in bpy.context.scene.objects if o.type == "ARMATURE"]) == 4
hero = str(ROOT / "hero.jpg")
if USE_ADAPTER:
    adapter("render", "render_scene", output_path=hero)
else:
    bpy.context.scene.render.filepath = hero
    if "--no-hero" not in sys.argv:
        bpy.ops.render.render(write_still=True)
(OUT / "blender.json").write_text(json.dumps(dict(meshes=before, adapter_calls=calls,
    reopen=True, blender=bpy.app.version_string), indent=2), encoding="utf8")

# Rebuild from the same geometry, with no LibraryWeakReference to a scratch file.
for file_id, cut in (("chick", "standard"), ("chick-fit", "fit")):
    paint.cache_clear()
    bpy.ops.wm.read_factory_settings(use_empty=True)
    SCENE = bpy.context.scene
    SCENE.render.fps = 24
    SCENE.frame_start, SCENE.frame_end = 0, 48
    SCENE.unit_settings.system = "METRIC"
    actor(cast.chick, (0, 0, 0), 0, 1.8, cut=cut, solo=True)
    SCENE.frame_set(0)
    bpy.context.view_layer.objects.active = SCENE.objects["chick_rig"]
    bpy.context.preferences.filepaths.save_version = 0
    path = str(OUT / (file_id + ".blend"))
    bpy.ops.wm.save_as_mainfile(filepath=path, compress=False)
    bpy.ops.wm.open_mainfile(filepath=path)
    assert len(bpy.context.scene.objects) == 2 and not bpy.data.libraries
    assert not bpy.utils.blend_paths()
bpy.ops.wm.open_mainfile(filepath=master)
