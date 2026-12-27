# DCC-MCP Showcase

A bilingual gallery of artwork, short films and playable demos made with
DCC-MCP in real creative software. Explore cross-software agent workflows
through recorded MCP evidence, reusable prompts, available native files and
reproduction resources.

[Browse the gallery](https://dcc-mcp.github.io/showcase/) ·
[中文作品合集](https://dcc-mcp.github.io/showcase/zh/) ·
[Brand gallery](https://dcc-mcp.github.io/showcase/brands/) ·
[中文品牌画廊](https://dcc-mcp.github.io/showcase/zh/brands/)

中英双语作品画廊，收录通过 DCC-MCP 在真实创作软件中完成的图像、短片与可交互案例。
从作品进入跨软件制作过程，查看实际 MCP 记录、可复用提示词、已公开原生文件与复现资源。
每个案例单独说明已验证的范围、缺失证据和使用许可。

The canonical public site is **https://dcc-mcp.github.io/showcase/**.
English pages use the root routes; Simplified Chinese pages use `zh/`.
Deployment is produced from `main` by the repository's existing Pages workflow.
Draft pull requests are previews of proposed changes and do not update the live site.

The collection is part of [the DCC-MCP project](https://dcc-mcp.github.io/).
Start with [installation and agent setup](https://dcc-mcp.github.io/agents)
([中文入门](https://dcc-mcp.github.io/zh/agents)), or explore
[Core / Gateway / CLI](https://github.com/dcc-mcp/dcc-mcp-core).
Each case links its software adapters. The official site's broader
[examples](https://dcc-mcp.github.io/examples) remain a separate entry point.

## Install the official CLI

The `dccmcp` command and its `dcc-mcp-cli` compatibility alias come from the
dedicated [DCCMCP CLI](https://github.com/dcc-mcp/dcc-mcp-cli) repository.
Use this CLI as the standard installation and enablement path for every
shell-capable agent. The gallery itself is a published website and a case
repository; it does not install a DCC adapter by itself.

When the CLI is missing, ask the user before installing the official release.
Download and review the installer before running it:

```powershell
# Linux/macOS
curl -fL https://raw.githubusercontent.com/dcc-mcp/dcc-mcp-cli/main/scripts/install-cli.sh -o install-cli.sh
cat install-cli.sh
sh ./install-cli.sh

# Windows PowerShell
Invoke-WebRequest https://raw.githubusercontent.com/dcc-mcp/dcc-mcp-cli/main/scripts/install-cli.ps1 -OutFile .\install-cli.ps1
Get-Content -Raw .\install-cli.ps1
& .\install-cli.ps1
```

The Unix installer writes `dccmcp` and creates `dcc-mcp-cli` as a compatibility
alias in `~/.local/bin` by default without modifying `PATH`. If the installer
reports that this directory is not on `PATH`, run
`export PATH="$HOME/.local/bin:$PATH"` to use `dccmcp` in the current shell; to
persist it across new shells, add that line to your shell startup file (such as
`~/.bashrc` or `~/.zshrc`). Keep the build current through the CLI release manifest:

```bash
dccmcp update check
dccmcp update apply
```

Discover installed adapters and plan a host installation through the official
CLI. Review the returned JSON plan before executing it:

```bash
dccmcp dcc-types
dccmcp list
dccmcp search --query "<task>" --dcc-type <host>
dccmcp describe <tool-slug>
dccmcp call <tool-slug> --json '{"key":"value"}'
dccmcp install --dcc-type <host> --json
dccmcp install --dcc-type <host> --execute --json
```

See the organization's
[adapter install runbook](https://dcc-mcp.github.io/dcc-mcp-core/guide/adapter-install-sop)
for verification, upgrade and removal. The hosted adapters must provide a
compatible `dcc-mcp-core` runtime for the target host adapter. This static gallery has no
Python package manifest and does not add one; its checked-in site checks use
Python 3.12 with the standard library.

## Start with a work

- Animation and denoising: [Brass Pendulum](docs/showcase/brass-pendulum-denoise/README.md)
  compares a low-sample original Blender animation with actual temporal
  denoising, preserving matched previews, a path-cleaned editable scene and
  explicit quality limits.

- Films: [Crystal Freight](https://dcc-mcp.github.io/showcase/cases/crystal-freight-native-film/)
  and [Brass Relay](https://dcc-mcp.github.io/showcase/cases/brass-relay/)
  combine editable CAD, Blender scenes and Kdenlive timelines, with the published
  film, source availability and evidence boundaries explained on each page.
- Interactive works: [Sonic Loom](https://dcc-mcp.github.io/showcase/cases/sonic-loom/)
  and [Prism Tide](https://dcc-mcp.github.io/showcase/cases/prism-tide/)
  offer opt-in Godot Web demos alongside their recorded videos and source files.
  Demo controls are bilingual; the native artwork and in-game labels remain English.
- Materials and modeling: [the Houdini vessel](https://dcc-mcp.github.io/showcase/cases/houdini-procedural-study/)
  and [weathered crate](https://dcc-mcp.github.io/showcase/cases/crate-lookdev/)
  document the native workflow, process images and available reproduction resources.

For agents, [`collection.json`](collection.json) is the structured publication
inventory: goals, reusable prompts, software versions, actual tools, process,
checks, resources, credits and stage-specific model attribution. Use each case's
source records and [entry contract](docs/showcase/CONTRACT.md) to understand the
available evidence before reproducing it. Source availability, reproduction
checks and rights are case-specific; the gallery does not grant blanket reuse
or model-training permission.

Contributors: follow [AGENTS.md](AGENTS.md) for required model and exact
host/adapter version records, explicit gallery selection, checks and deployment
readback. Every complete case is selected or deliberately listed with a reason
in [unlisted-cases.json](unlisted-cases.json); missing decisions fail the build.

## Collection and evidence

The current selection and counts come from `collection.json` and the generated
gallery. Each page separates original production from later
visual/technical review. Historical exact models and reasoning effort remain
unknown where production records did not capture them; a later review
does not establish the attribution of earlier artwork. The existing review
reports name a model themselves, but their accepted configuration receipts have
not been verified, so those review model and effort fields also remain unknown.

Model attribution is recorded by stage in `collection.json`, with both model
name and reasoning effort, evidence basis and scope. Version notes distinguish
documentation/review updates from changed artwork. The 2026-10-07 attribution
update preserves all existing media and native project bytes and does not add
cases. A task configuration record is not an independent backend model identity
attestation.
The Houdini study records actual modeling, materials, lighting, rendering,
saved-project reopening and OBJ export/reimport. Its public records explain
trace coverage and the observed Mantra resolution issue. The native HIP is
retained privately because automatic saved-file metadata contains personal
machine information; the public reproduction resources do not include it.
The public package supplies the verified OBJ and an ordered typed MCP replay
for editable reconstruction. This is not a native HIP download. The current
official save APIs were investigated without finding a validated complete
metadata sanitizer. PNG author metadata is removed through the adapter's
MCP automation tool; compressed image data and decoded pixels remain identical.

## Languages

Every collection and brand page is available in English at the existing root
routes and Simplified Chinese under `zh/`, matching the official website. Use
the language links to stay on the same case or gallery. Source files, original
artwork and evidence retain their original language and bytes. See the
[localization contract](docs/LOCALIZATION.md) for translation and browser checks.

## Browse and reproduce

The wall supports software and capability filters and a text search. The Games
shelf is derived only from the verified `play/manifest.json` allowlist. Start game
opens a dedicated bilingual `games/<case-slug>/` stage; an ordinary direct visit
does not load Godot. A one-use, short-lived session intent carries an explicit
Start click across navigation. Reset, exit, fullscreen and game-appropriate sound
controls sit beside the stage, with more games and the original case record.

Video previews start muted. A visible sound button enables sound only for the
current preview; leaving, filtering, switching cards or hiding the page stops it
and resets mute. `assets/preview-audio.json` records actual ffprobe audio streams
bound to each preview's SHA-256. Missing evidence is labeled unverified rather
than silent. Reinspect and update this evidence when changing a preview file.
Run `python scripts/test_games.py`, `node scripts/test_preview_controls.js` and
`python scripts/games_browser_smoke.py --site _site --output <evidence-dir>` for
these interactions. Browser checks verify state, not subjective listening. Each
static detail page provides the goal, prompt, process, intermediate and final
images, tools and version records, measured checks, source links and attribution.
Source files remain in their original repositories; web images are optimized
derivatives whose provenance and hashes are recorded beside each entry.

`collection.json` is the publication inventory. Only its selected cases and
their explicit public references enter the Pages artifact. Older experimental
reports remain available in this repository but are outside the collection:
some used direct host scripting and do not establish an end-to-end MCP run.

## Build and check

Python 3.12 or later; no build dependencies.

```powershell
python scripts/validate_entry.py docs/showcase
python scripts/test_validate_collection.py
python scripts/validate_collection.py
python scripts/test_validate_brand_gallery.py
python scripts/validate_brand_gallery.py
python scripts/test_brand_manifest.py
python scripts/test_brand_build.py
python scripts/test_build_site.py
python scripts/build_site.py
python -m http.server 8765 --bind 127.0.0.1 --directory _site
```

Open the local address in the user's own browser. Before publishing, check the
wall and details on desktop and mobile, filters/search, media, back navigation,
resource links, keyboard access and the empty state. Build/contract checks do
not substitute for browser acceptance.

## Brand gallery

The [brand gallery](https://dcc-mcp.github.io/showcase/brands/) separately
selects resources independently of the selected case collection. The first core
release contains eight verified files. Incremental batches add Maya,
3ds Max, Blender, Houdini, ZBrush, Photoshop, MotionBuilder, Nuke and OpenUSD
families with 16 files each, plus three actual core currentColor SVGs:
ten actual families and 155 files out of 37 planned families. All artwork
is authored and exported through DCC-MCP in Inkscape; family names identify
referenced workflows, not the software used for these production calls.
Other Core variants, nine software-family currentColor outlined SVGs and the remaining 27
families are pending. Plans have no placeholder download links.

`brand-gallery.json` points to the producer's authoritative
`docs/brands/brand-family-v2/manifest.json` public snapshot. The builder derives
page data at runtime; it does not keep a second hand-maintained asset inventory.
Original SVG/PNG bytes remain unchanged. The snapshot preserves the original
manifest hash and documents removal of private routing, paths and process IDs.
155 real successful gateway requests/responses (49 builds and 106 exports),
per-file family QA and the geometric/raster review are published with explicit
evidence coverage. This site integration
did not rerun Inkscape production. The installed development adapter and its
public draft source are distinct from a released integration. Actual per-output
revisions remain recorded: 118 outputs use the historical `7657bafe` source,
37 use the repaired `fd5a71d4` source. Its source tree differs from the older
implementation; old outputs are not represented as new-version reruns.

Live-text native SVGs retain editable Montserrat text; editing that text
requires the corresponding font. Outlined native and release SVGs edit glyphs
as paths and display independently of that installation. Project-owned
geometry is MIT, font inputs retain SIL OFL notices, and brand/trademark rights
remain reserved. The old reference image is not redistributed in this batch.
The corrected core has a partial native GUI observation; the complete canvas
and the software families and new core currentColor files have not passed full
GUI acceptance. Final design approval
is still awaiting user feedback. C1's checks establish G1 within rounding and
do not establish G2 or uniform thickness.

For local layout review only:

```powershell
python scripts/build_site.py --preview-brands --out _site-brand-preview
python -m http.server 8766 --bind 127.0.0.1 --directory _site-brand-preview
```

This explicitly marked development preview uses pending text, with no asset
images or download links, and is excluded from the normal Pages workflow.
The preview flag refuses the production output directory. See the
[brand contract](docs/brands/CONTRACT.md) for the asset handoff and publication
checks. In production each mark includes background previews, verified SVG
and PNG downloads, file hashes, source provenance, rights, software versions,
actual MCP tools and evidence boundaries. A missing or disabled brand catalog
adds zero brand files to production. The site code's MIT license does not
relicense software vendors' trademarks or source artwork.

## Add a case

Agents should start with the [showcase production Skill](skills/dcc-showcase-production/SKILL.md)
for research, native production, audiovisual/interaction acceptance and honest
evidence. Its [discovery guide](skills/dcc-showcase-production/references/discovery.md)
explains direct use and existing agent-host installation routes.


Follow [the entry contract](docs/showcase/CONTRACT.md). Record actual DCC-MCP
tools and host versions, preserve intermediate and final artifacts, and state
precisely what was measured. Mark unknown versions and missing evidence as
unrecorded. A successful build confirms structure and file integrity, not a
new host run or the truth of every historical measurement.

Retain authorship and asset licenses. Check images and text for credentials,
private paths, internal addresses and unrelated content before selecting a
case. New DCC work must use DCC-MCP; do not present direct host scripts or
external software automation as an MCP run.

Submitted media is stored through Git LFS, so contributors need `git-lfs`
installed and initialized (`git lfs install`) before adding artifacts under
`media/`. Without it, media files are committed as plain blobs and grow the
git history permanently.

## Native projects and reproduction packages

Case pages link to native scene and material files when available. Keep large
engineering packages in a release of this repository rather than preloading
them with the gallery. Each package should include its original authorship,
asset-specific license, software and plugin requirements, reproduction steps,
actual MCP call records, a file inventory and SHA-256 checksums. Verify archive
extraction and references; report whether opening the saved project was tested.
Do not redistribute commercial libraries merely because a scene references
them. Keep private execution logs outside the public package and describe any
redactions in its public evidence record.

## Crystal Freight

Crystal Freight adds an OpenSCAD → Blender → Kdenlive miniature with native
CAD/scene files, a corrected editable timeline, and bounded native editor
qualification. The compact source download is included with the case; the full
media companion has its own availability and SHA-256 record. Case artwork and
source assets are excluded from the site-code MIT license; see the case
[rights and provenance](docs/showcase/crystal-freight-native-film/LICENSES.md).

## Brass Relay

Brass Relay adds a FreeCAD → Blender → Kdenlive four-bar study with 13
editable CAD parts, three native scenes and a corrected 432-frame timeline.
The compact native source package requires the full companion media for its
editor timeline. Case artwork and source assets are excluded from the site-code
MIT license; see the case
[rights and provenance](docs/showcase/brass-relay/LICENSES.md).

## Seismic Lens

ParaView → GIMP synthetic science exhibition plate with editable native views,
layered XCF, actual MCP call evidence and an exact-source reproduction package.
Case artwork, native/source assets and production recipes are excluded from
the site-code MIT license; see the case
[rights and provenance](docs/showcase/seismic-lens/LICENSES.md).
The compact download includes the analytic input, five native states, grouped
image master, native preview and versioned recipes; no large media companion is
required.

## Orbit Post Office revision

The current GIMP → Godot → Kdenlive case publishes the station/worlds artwork, separate eight-letter gameplay evidence and the seven-second first-delivery film. Current game/art/film native projects are not publicly downloadable. The unchanged v1 ZIP is explicitly the historical icon prototype. Its earlier failure records remain available; recovery checks and recorded native runs are kept separate.

## Browser acceptance in CI

The Browser preview workflow builds the exact pull-request head on a
GitHub-hosted Ubuntu runner. It uses hash-locked Python3.12 Linux dependencies
and the official Playwright Chromium revision. Its token is read-only and
checkout does not retain credentials. Browser page requests stay within the
locally served public build; no private project files or user sessions enter
the screenshots.

The smoke test checks gallery search/reset, every case's model/effort rows, the
`#models` navigation link, and horizontal overflow at desktop and mobile sizes.
A seven-day artifact contains the actual screenshots and head/tree/browser
identity report. Screenshots still require human visual inspection before a
release; a green check is not artistic approval. This workflow does not deploy.

## Optional browser demos

`play/manifest.json`, when present, is an explicit allowlist of published Web
exports. Every file records its repository-relative `play/` path, bytes and
SHA-256; only inventoried files are copied. Demos must refer to selected cases,
use single-thread Godot Compatibility exports, and supply English/Chinese shell
controls and notes. Native artwork language is recorded separately.

The case page creates an iframe only after **Open interactive demo**. The demo
shell also requires Start before downloading/running the engine. Exit removes
the iframe, releasing that session; unsaved state is lost. A standalone link
works without the collection's JavaScript. No manifest means no demo assets or
player script are added to the build. Run `python scripts/test_playable.py` when
changing this contract.

## Model preview and benchmark pilot (draft infrastructure)

Case details now expose an honest evaluation-record empty state and a machine
index, with a proposed task/run schema in `benchmark/`. This is not a benchmark
release: no scores, accepted runs, frozen task IDs or evaluation-use grants are
invented from historical production records. See `benchmark/PROTOCOL.md`.

The reusable GLB viewer uses locally vendored model-viewer 4.4.0 and opt-in
loading, orbit/zoom/reset controls and static case-image fallback. Its production
allowlist remains empty. Activation requires the complete case ecosystem gate
(PR #46), public inventory hash binding, scoped display permission, and a
self-contained GLB within the 8-MiB budget. Single-asset reconstruction does not
certify an entire case or authorize release.

For local UI development, `scripts/model_preview_pilot.py` accepts an explicit
asset, SHA-256 and license path and writes only `_model-preview-pilot/`.
`python scripts/model_preview_browser_smoke.py --test-fixture --output <qa-dir>`
tests a clearly synthetic software fixture in Chromium, separately from genuine
DCC production/visual acceptance. Nothing from that harness enters `_site/`.
Run `python scripts/test_model_previews.py` with the ordinary site checks.

## License

Site code is [MIT](LICENSE). Case-specific exclusions and upstream third-party
asset notices are recorded in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)
and each case's `LICENSES.md`; the site license does not relicense third-party
inputs.
