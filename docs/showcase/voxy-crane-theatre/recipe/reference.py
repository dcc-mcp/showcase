"""Optional local clay reference. The prints never enter the master or the GLBs."""
from math import radians
from pathlib import Path
import sys
import bpy
from mathutils import Vector

folder = Path(sys.argv[sys.argv.index("--") + 1])
out = Path(__file__).resolve().parents[1] / "build" / "reference"
out.mkdir(exist_ok=True, parents=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.cycles.device = "CPU"
scene.cycles.samples = 3
scene.cycles.use_denoising = True
scene.render.resolution_x, scene.render.resolution_y = 864, 336
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = 'PNG'
scene.render.use_stamp_filename = False
scene.world = bpy.data.worlds.new("Clay")
scene.world.color = (.125, .15, .215)
for pos, power in [((-3, -5, 6), 650), ((4, -2, 3), 380), ((0, 4, 2), 465)]:
    bpy.ops.object.light_add(type="AREA", location=pos)
    lamp = bpy.context.object
    lamp.data.energy, lamp.data.size = power, 3.6
    lamp.rotation_euler = (Vector((0, 0, .8))-lamp.location).to_track_quat("-Z", "Y").to_euler()
bpy.ops.object.camera_add(location=(0, -10, 2.32))
cam = scene.camera = bpy.context.object
cam.rotation_euler = (Vector((0, 0, .92))-cam.location).to_track_quat("-Z", "Y").to_euler()
cam.data.type, cam.data.ortho_scale = "ORTHO", 5.65
for i, key in enumerate(("classic", "fold", "chick")):
    bpy.ops.wm.stl_import(filepath=str(folder / f"F0{i+1}-{key}.stl"), global_scale=.031)
    bpy.context.object.location.x = 1.86*(i-1)
for i in range(12):
    for obj in scene.objects:
        if obj.type == 'MESH':
            obj.rotation_euler.z = radians(-30*i)
    scene.render.filepath = str(out / f"{i:02d}.png")
    bpy.ops.render.render(write_still=True)
