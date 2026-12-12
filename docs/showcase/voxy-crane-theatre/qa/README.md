# Paper crane theatre · 360° inspection

| Capture | Movie | 0° through 150° | 180° through 330° |
| --- | --- | --- | --- |
| Original stage | [Orbit](before/stage.mp4) | [Front half](before/stage-1.jpg) | [Rear half](before/stage-2.jpg) |
| Revised stage | [Orbit](after/stage.mp4) | [Front half](after/stage-1.jpg) | [Rear half](after/stage-2.jpg) |
| Original cast | [Turntable](before/cast.mp4) | [Front half](before/cast-1.jpg) | [Rear half](before/cast-2.jpg) |
| Revised cast | [Turntable](after/cast.mp4) | [Front half](after/cast-1.jpg) | [Rear half](after/cast-2.jpg) |

Read each sheet from left to right and top to bottom. The camera starts on Blender −Y and moves toward +X. Each sample advances by 30°. On the model turntable, 方糖 and 折角团 occupy the top row, 小C and the crane the bottom row.

The original [hero](before/hero.jpg), [performance](before/loop.mp4), [measurements](before/validation.json) and [historical inventory](before/manifest.json) belong to `904aeb7`. Its inventory paths refer to that revision’s case root. The [revised hero](../hero.jpg) and [performance](../loop.mp4) retain the camera composition. The [current inventory](../manifest.json) covers both sets of evidence.

## Angle review

I compared each pair of sheets with the same azimuths rendered from F01, F02 and F03 in a separate clay scene. The prints guide silhouette only. The portrait and cover guide color, crown clearance, hem, ribbon and paper folds. The duck sheet also shows the back of the headphones and a three-lobed tail. The new rear housing is an original interpretation of the crane motif.

| Angle | Stage, original → revised | Cast and reference comparison |
| --- | --- | --- |
| 0° | Oversize rectangle and underfloor arc → framed proscenium and continuous apron. | F01’s lower rim now follows the coral cover hem. A gold band gives the floating crown depth. The folded wings overlap in projection. |
| 30° | Exposed curtain ends → tracks meet the canopy and right pillar. | The F02 stud stays on the turquoise strip. The duck eyes sit farther into the head, reducing the side bulge. |
| 60° | Empty corner behind the curtain → capped side cabinet with gold trim. | The solid clip now has a visible opening and two dark ends. The duck’s rear strap reaches the near earcup. |
| 90° | Floor and scenery crossed the wall → flush rear deck with a visible relief edge. | The F01 edge now continues around the side. The paper wings formerly rose at different angles and now form a balanced V. |
| 120° | Bare sheet and protruding disc → rail and recessed back panel. | The F02 loop shows its hollow underside. The duck’s former round tail now divides into feathers. |
| 150° | Blank rear and half platform → complete crane medal and paired star rails. | The blue shell keeps the plain F01 back with a low rim. The crane’s far face now has a bill accent and rivet. |
| 180° | Empty wall → centered crane in a ring of lamps. No stray circle below the base. | The duck matches the rear study’s three feathers and cross-band. The clip clears the cream dome. Both little feet peek out. |
| 210° | Large white shelf → shallow lip behind the left pier. | The rear strap stays connected. The duck feet are occluded at this azimuth, as in the rounded print profile. |
| 240° | Unsupported rear slab → return panel joins the side molding. | The ribbon opening appears above the F02 outline. The crane has a visible ridge where the flat card used to end. |
| 270° | Exposed layers below the floor → enclosed side. The cast overlaps here. | The crown’s base is wider than the printed slab. Both wings are visible edge-on. The gold clip remains on the far side. |
| 300° | Left curtain floated past the platform → return sits inside the base. | The duck’s near cheek and bill remain distinct. The F02 tag curves over the blue return without obscuring the eye. |
| 330° | Excess wall margin → canopy and apron frame the same three faces. | The folded tag, gold pin and coral hem read together. The near wing still casts a dark wedge across the crane body. |

## How the proof was made

[orbit.py](../recipe/orbit.py) renders the saved master in Cycles on CPU. The entire stage stays visible to the camera, including its solid backing. A fixed-radius camera orbits the stationary frame-zero pose at 14° elevation. Each revision uses a constant orthographic scale derived from its own bounds, so the tighter fit reflects the smaller housing. The separate turntable removes the stage only in its temporary inspection scene, holds the camera at 8° elevation and rotates each armature in rest pose. Lights follow the viewing direction. The rig performance has its own separate loop.

Each silent orbit contains 72 frames at 12 fps, advancing 5° per frame. Frame 71 is 355° and the next loop starts at 0°. [sheets.py](../recipe/sheets.py) finishes encoding, counts decoded frames, then samples frames 0, 6, …, 66 from the MP4. FFmpeg scales and tiles the samples without changing their order. The byte comparison uses the production FFmpeg build.

From the case directory, after the [main build](../README.md), run the following on a scratch copy. To reproduce the originals, use the baseline master with these same inspection scripts and change the output label to `before`.

```sh
blender -b --factory-startup build/theatre.blend --python-exit-code 1 -P recipe/orbit.py -- after stage
python -B recipe/sheets.py after stage
blender -b --factory-startup build/theatre.blend --python-exit-code 1 -P recipe/orbit.py -- after cast
python -B recipe/sheets.py after cast
python -B recipe/sheets.py --check
```

For local print comparison, [reference.py](../recipe/reference.py) accepts the directory containing the supplied STL files. The resulting clay views stay under the ignored build folder.

```sh
blender -b --factory-startup --python-exit-code 1 -P recipe/reference.py -- "$PRINT_DIR"
```

## Remaining limits

The wall occludes the performers through the rear arc. Near the side views the actors overlap, and the top rail catches a broad reflection. The separate turntable makes the hidden profiles inspectable. The crane still narrows dramatically when seen down its neck. The 30° samples do not certify continuous collision clearance or weight deformation in every pose. No Godot pixels, Unreal import, UI interaction or independent art approval were tested.
