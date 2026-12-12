"""CPU turntables. Run on the reopened master with Blender background mode."""
import math
import sys
from pathlib import Path
from mathutils import Vector
import bpy

ROOT = Path(__file__).resolve().parents[1]
revision, take = sys.argv[sys.argv.index("--")+1:]
assert revision in {"before", "after"} and take in {"stage", "cast"}
out = ROOT / "build" / revision / take
out.mkdir(exist_ok=True, parents=True)
scene = bpy.context.scene
scene.frame_set(0)
scene.cycles.device = 'CPU'
scene.cycles.samples = 3
scene.cycles.max_bounces = 2
scene.cycles.use_denoising = True
scene.render.use_persistent_data = True
scene.render.image_settings.file_format = 'JPEG'
scene.render.image_settings.quality = 95
scene.world.use_nodes = False
scene.world.color = (.113, .161, .248)
camera = scene.camera
for obj in list(scene.objects):
    if obj.type == 'LIGHT':
        bpy.data.objects.remove(obj, do_unlink=True)


def softbox(name, offset, power, radius, color):
    data = bpy.data.lights.new(name, 'AREA')
    data.energy, data.size, data.color = power, radius, color
    obj = bpy.data.objects.new(name, data)
    bpy.context.collection.objects.link(obj)
    return obj, Vector(offset)


def point(obj, target):
    obj.rotation_euler = (target-obj.location).to_track_quat('-Z', 'Y').to_euler()


if take == "stage":
    # Derive a single uncropped framing from the full set, including its backing.
    mesh = scene.objects["theatre"]
    assert not mesh.hide_render and all(not o.hide_render for o in scene.objects if o.type == "MESH")
    points = [mesh.matrix_world @ v.co for v in mesh.data.vertices]
    center = sum((Vector(c) for c in mesh.bound_box), Vector()) / 8
    elevation = math.radians(14)
    radial = [math.hypot(p.x-center.x, p.y-center.y) for p in points]
    top = max(abs(p.z-center.z)*math.cos(elevation)+r*math.sin(elevation)
              for p, r in zip(points, radial))
    camera.data.ortho_scale = 2.06*max(max(radial), top*16/9)
    scale = 1.65
else:
    # A separate four-up inspection scene in bind pose, without the set.
    bpy.data.objects.remove(scene.objects["theatre"], do_unlink=True)
    center = Vector((0, 0, 0))
    elevation = math.radians(8)
    camera.data.ortho_scale = 7.8
    scale = .93
    for key, x, z, pivot in [("classic", -1.62, 1.09, 1.03), ("fold", 1.62, 1.09, .80),
                              ("chick", -1.62, -1.06, .89), ("crane", 1.62, -1.06, .19)]:
        rig = scene.objects[key+"_rig"]
        rig.data.pose_position = 'REST'
        rig.location = (x, 0, z-pivot)

lamps = [softbox("Key", (-3.6, -5, 6), 760*scale**2, 4.5*scale, (1, .86, .74)),
         softbox("Fill", (4, -3.2, 3), 485*scale**2, 4*scale, (.69, .85, 1)),
         softbox("Rim", (0, 3, 5), 610*scale**2, 3*scale, (1, .84, .6))]
for i in range(72):
    angle = math.tau*i/72
    theta = angle if take == "stage" else 0
    forward = Vector((math.sin(theta), -math.cos(theta), 0))
    right = Vector((math.cos(theta), math.sin(theta), 0))
    up = Vector((0, 0, 1))
    camera.location = center + 24*(forward*math.cos(elevation) + up*math.sin(elevation))
    point(camera, center)
    for lamp, delta in lamps:
        lamp.location = center+scale*(right*delta.x-forward*delta.y+up*delta.z)
        point(lamp, center)
    if take == "cast":
        for obj in scene.objects:
            if obj.type == 'ARMATURE':
                obj.rotation_euler.z = -angle
    scene.render.filepath = str(out / f"{i:03d}.jpg")
    bpy.ops.render.render(write_still=True)
