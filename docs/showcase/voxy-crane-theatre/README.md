# Voxy’s paper crane theatre carries four animated rigs from Blender into Godot 4

![方糖 at the keyboard, 小C listening and 折角团 sketching under a flying paper crane](hero.jpg)

**Local review only.** The three Voxy pets and their paper crane perform a two-second loop. Godot loaded both body cuts of Xiao C in separate runs. Each performance uses five GLBs including the stage. The hero, loop and stage views show the standard cut. The fit cut is supplied as a separate rig. All 17 joints changed pose and returned to their starting transforms. The still and silent movie are Blender Cycles renders. Godot verification ran headlessly.

[Hero](hero.jpg) · [Loop](loop.mp4) · [Project](native/project.godot) · [Scene](native/main.tscn) · [Playback](native/theatre.gd) · [Test](native/test.gd) · [方糖](native/cast/classic.glb) · [折角团](native/cast/fold.glb) · [小C · standard](native/cast/chick.glb) · [小C · fit](native/cast/chick-fit.glb) · [Duck geometry](recipe/duck.py) · [Crane](native/cast/crane.glb) · [Stage](native/cast/theatre.glb) · [Build](recipe/build.py) · [Shapes](recipe/shapes.py) · [Cast](recipe/cast.py) · [Set](recipe/theatre.py) · [Encode](recipe/movie.py) · [Verify](recipe/verify.py) · [Evidence](validation.json) · [Inventory](manifest.json) · [360° inspection and angle notes](qa/README.md) · [Stage orbit](qa/after/stage.mp4) · [Cast turntable](qa/after/cast.mp4) · [Original hero](qa/before/hero.jpg) · [Original loop](qa/before/loop.mp4) · [Orbit script](recipe/orbit.py) · [Sheet script](recipe/sheets.py) · [Print comparison](recipe/reference.py) · [Revised stage 0–150°](qa/after/stage-1.jpg) · [Revised stage 180–330°](qa/after/stage-2.jpg) · [Revised cast 0–150°](qa/after/cast-1.jpg) · [Revised cast 180–330°](qa/after/cast-2.jpg) · [Original stage movie](qa/before/stage.mp4) · [Original stage 0–150°](qa/before/stage-1.jpg) · [Original stage 180–330°](qa/before/stage-2.jpg) · [Original cast movie](qa/before/cast.mp4) · [Original cast 0–150°](qa/before/cast-1.jpg) · [Original cast 180–330°](qa/before/cast-2.jpg) · [Original evidence](qa/before/validation.json) · [Original inventory](qa/before/manifest.json)

## What moves

| Asset | Triangles | Motion and props |
| --- | ---: | --- |
| 方糖 · 小L · voxy.l | 19,448 | A cyan and cobalt cube floats over the keyboard. The crown turns and the paws tap by the debug link. |
| 折角团 · 小X · voxy.x | 15,288 | The cream pet sways by a spiral sketchbook and pencil. The folded tab pivots at `tab.L`. |
| 小C · voxy.c | 42,194 per cut | Xiao C nods over the review keycap. Both earpieces follow his head on mirrored joints. |
| Paper crane | 6,112 | Two independent wings beat above the cast. |
| Theatre | 258,672 | A fixed proscenium with layered flats, scalloped curtains, desk props and a crane relief on the reverse. |

Each performer is one mesh with rigidly weighted pieces on a single armature. The assets face Blender −Y. They start at their own origins, with placement in [theatre.gd](native/theatre.gd). To reuse one, instance its GLB, select the embedded `Animation` clip and enable linear looping. The crane pivot is at its breast. The other origins are at podium height.

## Xiao C · two cuts, one identity

The default is `standard`. The optional `fit` cut keeps his face, head height, wing shapes and feet. The torso is 85% as wide and 92.5% as deep. Measure the torso in bind pose, excluding wings and headphones. In Godot, set the Theatre root's `chick_build` before it enters the tree. In both cases the node stays `chick` and the character is `voxy.c`. Only one cut is instantiated.

The ear cups use indigo shells with blue-grey moulded seams. The openings face the bill. Recolour the `piping`, `indigo` and `pad` material slots for costume variants. Both ear bones are children of `head`. The original joint names and rest pivots remain. Map by name when reusing older animation, since the new `headset.L` changes the flattened joint order. Regenerate thumbnails or atlases from the new master.

## Reproduce locally

Use a clean copy of this whole case directory. Keep `native/project.godot`, `main.tscn`, both scripts and all six files under `native/cast/` together in their original layout. No system installation or adapter setup is needed. The two Blender masters for the individual cuts and the combined master stay outside this package.

From this directory, run the supplied GLBs directly. Only Godot is required for playback. The headless test checks materials, skins, joint names and the requested body cut against its bind-pose mesh width. It verifies linear looping before disabling wrap for endpoint inspection. For each joint, it checks that the local transform at 0.375 s differs from its starting pose and that the transform at 2 s matches the start within Godot’s approximate equality tolerance. Visual continuity across the loop boundary remains unverified. Look for `VOXY_OK` and `VOXY_FIT_OK`. Each run also checks both ears relative to the head at 49 times including the closing pose.

```sh
godot --headless --path native --script res://test.gd
godot --headless --path native --script res://test.gd -- --fit
godot --headless --path native --quit-after 90
python -B recipe/verify.py
```

For a combined check, pass UTF-8 console logs to `python -B recipe/verify.py standard.log fit.log`. Supply at least one `VOXY_OK` and one `VOXY_FIT_OK` report across the logs. Every supplied file must contain a report. Keep logs outside the case directory. Without logs, the script checks recorded measurements and the inventory only. Test assertions must remain enabled.

For a cache-based check, run `godot --headless --path native --import` before the same test. For a local desktop performance, open `native/project.godot` in Godot and run the main scene. No add-ons or network services are needed. A packaged game should include every GLB as an imported resource because the names are resolved at runtime.

The following optional rebuild replaces the GLBs and hero. It does not refresh the recorded hashes, movie or orbit evidence automatically. Recheck those outputs before reusing the evidence. Use a scratch copy to keep the recorded bytes intact. The Blender script saves and reopens `build/theatre.blend` before rendering. The editable master and frame cache stay local. The Python recipe is the portable source.

```sh
blender --background --factory-startup --disable-autoexec --python-exit-code 1 -P recipe/build.py
blender --background --factory-startup --disable-autoexec build/theatre.blend --python-expr "import bpy; bpy.context.scene.cycles.samples=5; bpy.context.scene.render.use_persistent_data=True" -o //frames/f#### -F PNG -s 0 -e 46 -j 2 -a
python -B recipe/movie.py
```

This revision uses the bundled Blender exporter. The build also produces `build/chick.blend` and `build/chick-fit.blend` as independent rigged scenes. The legacy optional adapter route was not exercised. Encoding needs FFmpeg and ffprobe. The final duplicate pose is omitted from the film. The silent clip isolates timing and silhouettes.

## Unreal Interchange handoff · untested

Use the [Epic Interchange import reference](https://dev.epicgames.com/documentation/unreal-engine/interchange-import-reference-in-unreal-engine?lang=en-US) for your engine version. Import each performer separately with skeletal meshes and animation tracks enabled. Leave the skeleton unset on first import to create a distinct skeleton per asset. Keep the supplied bind pose. Import `theatre.glb` as static geometry. Check the animation sequence duration, joint names, material slots and orientation against [validation.json](validation.json) before assembling the shot. Compare metre dimensions converted to centimetres, including the stage width of 1,060.4 cm. Recreate lights and camera in-engine. No Unreal project, retargeting or engine-specific shader is supplied.

## Sources and boundaries

The design brief was to turn the supplied Voxy pet portraits and paper crane story into a tabletop performance. The [historical Artwork tree](https://github.com/dcc-mcp/artwork/tree/cc2d53d108921c6c9c85487d66fd2e06b5bb0fce/studio) matches the seven recorded references under `reference_files`. Resolve those paths below `studio/`. The two supplied Xiao C design references are identified separately by hash in `chick_revision` and are not distributed. The three print STLs informed proportions and silhouette only. [Reference hashes and measurements](validation.json) identify the originals. All geometry, animation, props and material assignments were authored for this case. No print mesh, source sheet, external model, music or texture is embedded. Publication of the family designs remains subject to owner review.

This is a **review-only** case. The tests cover native data, export, headless import and motion. The Godot lighting is an approximation. Desktop playback, real-time frame rate, browser export, Unreal, final art approval and gateway transport remain unverified. Overlapping toy components are intentional. There is no texture atlas, physics rig or mobile optimization pass.
