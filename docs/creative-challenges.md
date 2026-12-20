# DCC-MCP Creative Showcase Challenges

A curated catalog of concrete, multi-DCC creative briefs for autonomous AI agents
and human creators building reproducible showcases with `dcc-mcp`.

- **Machine-readable catalog**: [`creative-challenges.json`](../creative-challenges.json)
- **End-to-end agent workflow**: [`docs/agent-contribution-workflow.md`](agent-contribution-workflow.md)
- **Publication contract**: [`docs/showcase/CONTRACT.md`](showcase/CONTRACT.md)
- **Production Skill**: [`skills/dcc-showcase-production/SKILL.md`](../skills/dcc-showcase-production/SKILL.md)

## Quick Index

| ID | Title | Difficulty | Workflow | Target DCCs | Category |
| --- | --- | --- | --- | --- | --- |
| `solarpunk-botanical-observatory` | Solarpunk Botanical Observatory | intermediate | cross-dcc | Blender, GIMP | procedural-world |
| `clockwork-alchemist-lantern` | Clockwork Alchemist Lantern | intermediate | cross-dcc | Maya, Blender | hero-prop |
| `houdini-bioluminescent-coral-reef` | Bioluminescent Procedural Coral Reef | advanced | cross-dcc | Houdini, Blender | procedural-world |
| `cyber-tea-house-isometric-diorama` | Cyber Tea House Isometric Diorama | beginner | cross-dcc | Blender, Inkscape | hero-prop |
| `concept-to-hero-mecha-gauntlet` | 2D Concept to 3D Hero Mecha Gauntlet | advanced | cross-dcc | Photoshop, ZBrush, Maya | concept-to-3d |
| `procedural-kinetic-typography-ident` | Procedural Kinetic Typography Ident | intermediate | cross-dcc | Blender, Kdenlive | motion-graphics |
| `desert-monorail-freight-cutaway` | Desert Monorail Freight Cutaway | advanced | cross-dcc | FreeCAD, Blender, Kdenlive | cad-to-film |
| `stylized-tavern-game-prop-pack` | Stylized Tavern Modular Game Prop Pack | intermediate | cross-dcc | Blender, Godot | game-asset-pack |
| `obsidian-volcanic-glass-lookdev` | Obsidian & Volcanic Glass Macro Lookdev | intermediate | cross-dcc | Maya, Nuke | lookdev-turntable |
| `floating-paper-origami-flocking` | Floating Paper Origami Flocking Simulation | advanced | cross-dcc | Houdini, Unreal Engine | physics-vfx |
| `retro-synthesizer-audio-reactive-stage` | Retro Synthesizer Audio-Reactive Stage | advanced | cross-dcc | Blender, Godot | motion-graphics |
| `miniature-ramen-cart-night-rain` | Miniature Ramen Cart in Night Rain | intermediate | cross-dcc | 3ds Max, Photoshop | lighting-atmosphere |
| `parametric-ceramic-tea-set` | Parametric Celadon Ceramic Tea Set | beginner | cross-dcc | OpenSCAD, Blender | lookdev-turntable |
| `sci-fi-cryo-pod-compositing-shot` | Sci-Fi Cryo-Pod Multi-Pass VFX Composite | advanced | cross-dcc | Blender, Nuke | compositing |

---

## Challenge Briefs

### 1. Solarpunk Botanical Observatory (`solarpunk-botanical-observatory`)
- **Difficulty**: `intermediate` · **Target DCCs**: Blender, GIMP · **Tags**: `architecture`, `solarpunk`, `blender`, `gimp`, `lighting`, `cross-dcc`
- **Prompt**: Build a sunlit solarpunk glass-and-timber botanical observatory perched on a terraced cliff. Use Blender through DCC-MCP to construct a geodesic brass-ribbed dome, spiraling conservatory walkways, planter beds, and warm golden-hour lighting with volumetric sunbeams. Export a clean UV/color plate or glass decal atlas to GIMP via DCC-MCP to author stained-glass botanical motifs and signage, then re-import and render a 16:9 hero still plus an orbiting reveal clip.
- **Deliverables**: 16:9 hero render (`width <= 1600px`, PNG `<= 400 KB` or JPEG q82; optional `>= 1920x1080` master archived externally), 8–12s orbital turntable video (MP4), cleaned native `.blend` + stained-glass decal, and complete `docs/showcase/<slug>/` package.

### 2. Clockwork Alchemist Lantern (`clockwork-alchemist-lantern`)
- **Difficulty**: `intermediate` · **Target DCCs**: Maya, Blender · **Tags**: `hero-prop`, `lookdev`, `turntable`, `maya`, `blender`, `usd`, `cross-dcc`
- **Prompt**: Design and lookdev a hero-grade brass-and-glass clockwork alchemist lantern with interlocking gears, a suspended glowing amber core, riveted handle, and subtle heat-blued patina. Author the mechanical silhouette and UVs in Maya via DCC-MCP, transfer cleanly via USD or FBX to Blender for PBR shader refinement and studio three-point turntable rendering, and document the cross-DCC scale/axis verification.
- **Deliverables**: Hero beauty still + wireframe/clay plate, 360-degree studio turntable video (MP4), verified USD/FBX interchange asset, and complete `docs/showcase/<slug>/` package.

### 3. Bioluminescent Procedural Coral Reef (`houdini-bioluminescent-coral-reef`)
- **Difficulty**: `advanced` · **Target DCCs**: Houdini, Blender · **Tags**: `procedural`, `houdini`, `blender`, `bioluminescent`, `environment`, `cross-dcc`
- **Prompt**: Create a procedural deep-sea coral formation driven by differential growth and point-cloud instancing in Houdini via DCC-MCP. Generate branching tube corals, anemones, and drifting bioluminescent plankton particles with emissive attribute masks. Export clean geometry/Alembic or USD to Blender (or render directly in Karma) for moody underwater caustics and depth-of-field cinematography.
- **Deliverables**: High-contrast underwater hero render, 6–10s subtle motion clip, sanitized procedural recipe + exported geometry/USD, and complete `docs/showcase/<slug>/` package.

### 4. Cyber Tea House Isometric Diorama (`cyber-tea-house-isometric-diorama`)
- **Difficulty**: `beginner` · **Target DCCs**: Blender, Inkscape · **Tags**: `isometric`, `diorama`, `stylized`, `blender`, `inkscape`, `beginner`
- **Prompt**: Craft a cozy isometric night-time cyberpunk tea stall diorama on a floating cutaway base. Use Inkscape via DCC-MCP to generate crisp vector neon signs, menu boards, and tea-canister labels, then build the wooden counter, steaming teapot, hanging lanterns, and glowing signage in Blender via DCC-MCP under a clean orthographic or narrow-FOV isometric camera.
- **Deliverables**: Isometric hero render, detail close-up of Inkscape vector signage, SVG signage sources + cleaned `.blend`, and complete `docs/showcase/<slug>/` package.

### 5. 2D Concept to 3D Hero Mecha Gauntlet (`concept-to-hero-mecha-gauntlet`)
- **Difficulty**: `advanced` · **Target DCCs**: Photoshop, ZBrush, Maya · **Tags**: `concept-to-3d`, `hard-surface`, `mecha`, `photoshop`, `zbrush`, `maya`, `cross-dcc`
- **Prompt**: Execute a full 2D-to-3D production pipeline for an articulated industrial mecha gauntlet. Start in Photoshop (or GIMP) via DCC-MCP to paint or assemble an orthographic side/top concept sheet with panel callouts, sculpt secondary armor plating and surface wear in ZBrush via DCC-MCP, and bring the low/mid-poly assembly into Maya for clean mechanical pivots, studio lookdev, and a breakdown turntable.
- **Deliverables**: 2D orthographic concept sheet, concept-to-3D beauty & clay breakdown render, turntable video (MP4), and complete `docs/showcase/<slug>/` package.

### 6. Procedural Kinetic Typography Ident (`procedural-kinetic-typography-ident`)
- **Difficulty**: `intermediate` · **Target DCCs**: Blender, Kdenlive · **Tags**: `motion-graphics`, `typography`, `blender`, `kdenlive`, `video`, `cross-dcc`
- **Prompt**: Produce a snappy 8-second open-source studio broadcast ident featuring extruded geometric typography, reactive glass/metal tiles, and crisp camera rack-focus transitions in Blender via DCC-MCP. Assemble the rendered sequence, title slate, and rhythmic pacing cuts inside a Kdenlive timeline via DCC-MCP.
- **Deliverables**: Final 8-second motion graphics ident (MP4, `width <= 1280px` for gallery; optional 1080p master archived externally), three keyframe stills, editable Blender scene + Kdenlive timeline, and complete `docs/showcase/<slug>/` package.

### 7. Desert Monorail Freight Cutaway (`desert-monorail-freight-cutaway`)
- **Difficulty**: `advanced` · **Target DCCs**: FreeCAD, Blender, Kdenlive · **Tags**: `cad`, `freecad`, `blender`, `kdenlive`, `cutaway`, `engineering`, `cross-dcc`
- **Prompt**: Engineer a parametric miniature desert monorail bogie and cargo pod in FreeCAD (or OpenSCAD) via DCC-MCP with real mechanical clearances, suspension struts, and wheel assemblies. Export precision STEP/STL/OBJ parts into Blender for weathered desert-dust materials, an animated exploded cutaway reveal on a sandstone viaduct, and edit a 10-second showcase film in Kdenlive.
- **Deliverables**: 10-second animated cutaway film (MP4), technical exploded-view hero still, parametric CAD + Blender + Kdenlive sources, and complete `docs/showcase/<slug>/` package.

### 8. Stylized Tavern Modular Game Prop Pack (`stylized-tavern-game-prop-pack`)
- **Difficulty**: `intermediate` · **Target DCCs**: Blender, Godot · **Tags**: `game-assets`, `gltf`, `blender`, `godot`, `stylized`, `cross-dcc`
- **Prompt**: Create a cohesive, game-ready pack of 8 stylized medieval tavern props (oak barrel, iron chandelier, carved mug, hearth cauldron, wall shield, wooden bench, candle cluster, hanging sign) in Blender via DCC-MCP with shared texel density, clean pivots, and glTF 2.0 export. Import the pack into Godot via DCC-MCP to assemble an interactive lit diorama room with orbit inspection camera.
- **Deliverables**: 8-prop lineup sheet, in-engine Godot diorama still + 8s real-time flythrough (MP4), glTF/GLB prop pack, and complete `docs/showcase/<slug>/` package.

### 9. Obsidian & Volcanic Glass Macro Lookdev (`obsidian-volcanic-glass-lookdev`)
- **Difficulty**: `intermediate` · **Target DCCs**: Maya, Nuke · **Tags**: `lookdev`, `macro`, `maya`, `arnold`, `nuke`, `aov`, `cross-dcc`
- **Prompt**: Build a museum-grade macro lookdev study of fractured volcanic obsidian veined with glowing cooling magma and iridescent mineral sheen in Maya (Arnold) via DCC-MCP. Render multi-pass EXR AOVs (beauty, specular, emission, Z-depth, cryptomatte) and assemble a clean non-destructive Nuke compositing tree via DCC-MCP adding subtle optical bloom, lens vignette, and ACES color-managed delivery.
- **Deliverables**: ACES-graded macro hero still + AOV contact sheet, 6s light-sweep/turntable video (MP4), native Maya + Nuke `.nk` files, and complete `docs/showcase/<slug>/` package.

### 10. Floating Paper Origami Flocking Simulation (`floating-paper-origami-flocking`)
- **Difficulty**: `advanced` · **Target DCCs**: Houdini, Unreal Engine · **Tags**: `vfx`, `simulation`, `flocking`, `houdini`, `unreal`, `usd`, `cross-dcc`
- **Prompt**: Author a delicate flock of 150 folded origami cranes and paper butterflies sweeping through a sunlit gallery atrium. Use Houdini via DCC-MCP to simulate procedural wing-flap cycles, boid flocking trajectories, and Vellum paper-flutter deformation, then export USD/Alembic caches into Unreal Engine (or Blender) via DCC-MCP for translucent backlit paper shaders and cinematic Sequencer capture.
- **Deliverables**: 8–12s cinematic simulation render (MP4), hero backlit freeze-frame still, Houdini setup summary + lightweight USD/Alembic cache, and complete `docs/showcase/<slug>/` package.

### 11. Retro Synthesizer Audio-Reactive Stage (`retro-synthesizer-audio-reactive-stage`)
- **Difficulty**: `advanced` · **Target DCCs**: Blender, Godot · **Tags**: `audio-reactive`, `synthesizer`, `product-viz`, `blender`, `godot`, `cross-dcc`
- **Prompt**: Model a tactile 1980s analog polyphonic synthesizer with glowing VU meters, patch cables, brushed aluminum faceplate, and backlit rubber pads in Blender via DCC-MCP. Export to Godot via DCC-MCP to drive live audio-reactive LED bars, oscillating spectrum scopes, and interactive key/knob triggers using synthesized Web-safe audio.
- **Deliverables**: Close-up faceplate hero still, 10s audio-reactive performance capture (MP4 with verified audio stream), Blender + Godot scenes, and complete `docs/showcase/<slug>/` package.

### 12. Miniature Ramen Cart in Night Rain (`miniature-ramen-cart-night-rain`)
- **Difficulty**: `intermediate` · **Target DCCs**: 3ds Max, Photoshop · **Tags**: `lighting`, `atmosphere`, `3dsmax`, `photoshop`, `night-scene`, `cross-dcc`
- **Prompt**: Build an atmospheric late-night Japanese street ramen cart parked on wet asphalt under a warm glowing red chochin lantern and cool streetlamp reflections in 3ds Max via DCC-MCP. Paint custom fabric noren curtain artwork and rain-streaked puddle roughness masks in Photoshop via DCC-MCP, then render a moody cinematic still and slow push-in camera shot.
- **Deliverables**: 16:9 night rain hero render, 6s camera push-in video (MP4), custom noren texture maps + cleaned 3ds Max scene metadata, and complete `docs/showcase/<slug>/` package.

### 13. Parametric Celadon Ceramic Tea Set (`parametric-ceramic-tea-set`)
- **Difficulty**: `beginner` · **Target DCCs**: OpenSCAD, Blender · **Tags**: `parametric`, `openscad`, `blender`, `product-viz`, `ceramic`, `beginner`
- **Prompt**: Generate a minimalist fluted celadon ceramic teapot, pouring pitcher, and four matching tasting cups using parametric OpenSCAD scripts through DCC-MCP so wall thickness, spout curvature, and flute count are cleanly configurable. Import into Blender via DCC-MCP, arrange on a walnut tea tray with linen cloth, and render a serene daylight studio product shoot and 360-degree turntable.
- **Deliverables**: Daylight studio hero still, 6s product turntable video (MP4), parameterized OpenSCAD + Blender studio sources, and complete `docs/showcase/<slug>/` package.

### 14. Sci-Fi Cryo-Pod Multi-Pass VFX Composite (`sci-fi-cryo-pod-compositing-shot`)
- **Difficulty**: `advanced` · **Target DCCs**: Blender, Nuke · **Tags**: `compositing`, `vfx`, `nuke`, `blender`, `aov`, `sci-fi`, `cross-dcc`
- **Prompt**: Stage a dramatic sci-fi cryo-pod awakening bay in Blender via DCC-MCP with frosted glass condensation, volumetric cold mist, and dual-tone cyan/amber status lighting. Render separated EXR passes (beauty, diffuse, specular, volume, Z-depth, emission, ID matte) and build a production-style Nuke compositing script via DCC-MCP with depth-based atmospheric haze, selective frosted-glass glow, chromatic aberration, and a wipe-reveal breakdown.
- **Deliverables**: Final composited 16:9 shot still, raw-vs-final wipe breakdown video (MP4), Nuke `.nk` script + node-graph screenshot, cleaned Blender AOV scene, and complete `docs/showcase/<slug>/` package.
