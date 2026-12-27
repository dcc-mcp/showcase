---
name: dcc-showcase-production
description: Create, revise, or accept a DCC-MCP showcase with real host output, reproducible assets, media and interaction review, and evidence-backed publication boundaries. Use for showcase production and case acceptance, not generic adapter development or site-only styling.
compatibility: "Agent-host guidance; no MCP tools or host runtime are installed by this Skill; for cases that use DCC-MCP, use a dcc-mcp-core version compatible with the target host adapter"
metadata:
  version: 1.1.0
---

# DCC showcase production

Produce a case another person can inspect and reproduce. A render, successful
MCP envelope, model name, or passing structure check alone is not acceptance.
This is the showcase workflow; use the existing `dcc-mcp` Skill for live tool
discovery and execution, and `dcc-mcp-skills-creator` only for a reusable tool
package. Do not build another runtime, installer, or marketplace.

## Product visuals and host evidence

Use [Artwork 0.2.0-rc.1](https://github.com/dcc-mcp/artwork/tree/93d5f7b55ddb6877c1e3857d3e64252e6b17d667).
Resolve the paths below from that revision’s repository root, even when the
skill is installed separately. Verify the source bytes against the
[bundled SHA-256 list](references/artwork.lock.json).

Before designing or changing a DCC-MCP interface or visual, read `README.md`,
`studio/system.json`, `studio/ui/README.md`, `studio/ui/tokens.css` and
`studio/brand/README.md` in **dcc-mcp/artwork**. Reuse shared components and
semantic tokens across desktop, mobile, web and embedded DCC panels. Adapt the
layout to actual space, DPI and input method. Pin the source version and file
SHA-256 values downstream.

For an embedded panel, use the native controls and live theme first.
Resolve `studio/ui/hosts/profiles.json` by `hosts[].id`, `aliasIds` or a
verified `aliases` match. Use that host's `defaultTheme` and explicit
light or dark defaults only for missing values. Match native color, hover,
focus, selection, density and DPI. Respect `reserve` and `submitMode` in
their keyboard scope. Restore `focus` on exit. Require a documented profile
and native comparison before claiming support for another host.

Use **DCC Buddy** for product names in UI, docs, service labels and package
captions. Use `dcc-buddy`, `DCC_BUDDY` or `DccBuddy` for new product identifiers.
Preserve existing CLI, IPC, package, repository, schema and environment names.
Keep DCC-MCP for the protocol and organization. Pair the Studio companion mark
with original workflow art and a plain host name. Omit vendor marks by default.
Use Buddy Ink Display for covered short titles, system fonts for controls and
body text, and semantic theme colors with visible labels.

Keep ordinary conversation portraits human. Only show a pet during an
explicit, active MCP or CUA dispatch. Retain real role attribution.

For application UI use scoped project dcc-cua through the DCC-MCP
`ui-control` route. Report `provider=dcc-cua runtime=<version> pid=<PID> hwnd=<HWND>`
for the authorized target before the first observation or input. If the route
or any binding is missing, stop UI work and report the gap. Never switch to a
generic browser or desktop controller. Record real demonstrations with
StageCut on the same target. Keep raw footage, timestamps and matching
readback separate from illustrative overlays or replay.

For every 3D asset and complete scene, follow the [movie-first orbit
review](references/acceptance.md#model-and-scene-review) before refinement.

## Start with the right scope

- Locate the showcase checkout and read `docs/showcase/CONTRACT.md`. Keep that
  contract, `collection.json`, the existing manifests, localization and build
  guards authoritative for publication. This Skill is maintained only here.
- For **new work or a material revision**, read [Production](references/production.md):
  current visual research, original concept, official/free-first reuse, real
  host work, and reproducibility. Apply Core's existing production-reuse gate.
- For **review or delivery**, read [Acceptance](references/acceptance.md).
  Inspect actual output and run applicable tests; do not rerun production merely
  to fill a report. Missing access is a blocker, not proof of failure or success.
- For **Godot native menus, HUDs or responsive UI**, read
  [Native UI](references/godot-native-ui.md) before authoring or accepting layout.
  Reuse installed scene/node/Theme tools; separate stored properties, settled
  runtime geometry, visual review and real input evidence.
- For **evidence recording or legacy audit**, read [Evidence](references/evidence.md).
  Keep creation and review attribution separate and unknown where unsupported.
- For **another agent or installation**, read [Discovery](references/discovery.md).

## Working loop

1. Agree the proposition and bounded native/media/interaction outcome. Inspect
   current coverage and open drafts before creating a new case or branch.
2. Research and select the visual idea and reusable capabilities before authoring.
   Record versions, rights, actual MCP calls, seeds/settings and source hashes.
3. Make the native work, save/reopen, export/reopen, and reproduce from its recipe.
   Capture intermediate and final output, including a real video for still work.
4. Review pixels, motion, sound and interaction separately. Record each applicable
   stage as `passed`, `failed`, `not-tested`, or `blocked`, with dated evidence.
   Fix failures and rerun the affected real-host path, not just unit tests.
5. Package only cleared public assets; use the existing site checks and review
   every supported locale. Report remaining gaps before any delivery decision.

From the showcase root, use
`python skills/dcc-showcase-production/scripts/check_showcase.py --repo . --case <slug>`
for a read-only
inventory and optional evidence validation. Add `--decode-video` to decode local
video bytes (single-threaded by default). The checker does not score aesthetics, listen, play the browser,
verify attribution, grant rights, or certify production. No script output is a
replacement for those reviews.

## Authority boundaries

A Skill is guidance, not standing permission to install, buy, log in, upload,
publish, contact others, open PRs, merge, or deploy. Follow the current task's
permissions. Stop the affected action on cancellation, denial, or paused-host
instructions; never change routes to bypass them. An authorized contribution
uses a deduplicated Draft PR on the original organization repository's branch;
review and subsequent authorization precede merge/release/deployment. Keep
private benchmarks and internal Unreal projects out of public evidence.
