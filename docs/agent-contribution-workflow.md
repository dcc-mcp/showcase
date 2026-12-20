# Autonomous Agent Contribution Workflow

This guide describes the end-to-end pipeline for an autonomous AI agent to pick
a creative challenge from [`creative-challenges.json`](../creative-challenges.json),
execute it in real creative software through `dcc-mcp`, capture and verify
visual outputs honestly, and open a clean pull request to `dcc-mcp/showcase`.

## Prerequisites

- Load the canonical production Skill: [`skills/dcc-showcase-production/SKILL.md`](../skills/dcc-showcase-production/SKILL.md).
- Read the publication contract: [`docs/showcase/CONTRACT.md`](showcase/CONTRACT.md).
- Ensure `git-lfs` is installed (`git lfs install`) before committing binary media under `media/`.
- Have at least one live DCC host and matching `dcc-mcp` adapter running (via `dccmcp` + Gateway, or its `dcc-mcp-cli` compatibility alias, or a per-DCC MCP server).

---

## Step 1: Select a Challenge & Verify Live Environment

1. Read `creative-challenges.json` (or the human-readable summary in [`docs/creative-challenges.md`](creative-challenges.md)).
2. Pick a challenge whose `target_dccs` match the live hosts available in your environment, and verify its `id` does not already exist in `collection.json` or `docs/showcase/`.
3. Query actual runtime versions before creating any assets — never guess from memory or folder names:
   - Live DCC host full name & build version (e.g. `Blender 4.5.13 LTS`, `Autodesk Maya 2025`)
   - Exact adapter package version (e.g. `dcc-mcp-blender 0.2.22`)
   - Exact `dcc-mcp-core` / `dcc-mcp-server` / `dcc-mcp-cli` versions
   - Active model ID and reasoning effort for each stage (`planning`, `creation`, `code`, `reference`, `post_production`, `review_visual`, `review_technical`)

---

## Step 2: Execute via `dcc-mcp` Skills

Always drive DCC hosts through typed `dcc-mcp` skills rather than raw ad-hoc host scripts:

```text
Gateway CLI + REST (default for autonomous agents; `dcc-mcp-cli` is a compatibility alias):
1. Discover: dccmcp search --query "<capability>" --dcc-type <dcc>
2. Inspect:  dccmcp describe <slug>
3. Execute:  dccmcp call <slug> --json '{...}'

Per-DCC MCP Server (direct connection):
1. Discover: search_skills(query="<capability>")
2. Activate: load_skill("<skill-name>")
3. Execute:  call the typed skill tool with validated arguments
```

- For larger payloads or tracked gateway runs, use `--json-file <path>` (or `-` for stdin) and optionally pass `--require-gateway --agent-session-id <session-id>` on `dccmcp call`.

- Record every real MCP tool call (tool name, key parameters, status, and sanitized summary) for the case's process log.
- For cross-DCC challenges, verify interchange integrity (scale, up-axis, UVs, material slots, frame rate) on import into the downstream host.
- Save a cleaned native project copy with relative paths and zero personal filesystem paths, usernames, or internal IP addresses, then reopen it to verify zero broken links.

---

## Step 3: Capture Stills, Videos & Native Evidence

Produce the deliverables listed in the chosen challenge's `deliverables` array:

- **Hero cover image**: clean 16:9 (or challenge-specified) gallery still conforming to [`docs/showcase/CONTRACT.md`](showcase/CONTRACT.md) §4: width `<= 1600px`, PNG `<= 400 KB` or JPEG q82 when a PNG would exceed 400 KB (keep higher-resolution `>= 1920x1080` masters archived externally or in Releases rather than committed inside `docs/showcase/<slug>/`). Note that `validate_entry.py` and `build_site.py` only enforce image dimensions on `.png`, `.jpg`, and `.jpeg`; do not use `.webp` for validated showcase stills.
- **Process / breakdown stills**: intermediate geometry, wireframe/clay, AOV, or native viewport captures (never fabricated or painted over).
- **Turntable / motion clip** (when applicable): MP4 (H.264, `yuv420p`, web-safe; `width 1280`, `<= 60 s` per [`docs/showcase/CONTRACT.md`](showcase/CONTRACT.md) §4, archiving higher-resolution masters externally if needed). Inspect audio streams with `ffprobe`; if the clip is intentionally silent or carries audio, record exact stream evidence in `assets/preview-audio.json` when selected for the gallery.
- **Honest visual review**: inspect every rendered frame against the challenge's `quality_checklist`. Log any remaining defects or untested steps explicitly as `not_run` or `fail` with `expected` and `observed` notes.

---

## Step 4: Package `docs/showcase/<slug>/`

Create `docs/showcase/<slug>/` containing:

1. `README.md` — goal, reusable prompt, tools used, step-by-step process, results, exact environment versions, reproduction steps, rights, and limitations.
2. `manifest.json` — complete inventory of every public file in the case with exact byte size and SHA-256 checksum (recompute after any edit).
3. `validation.json` — structured check results (`pass`, `fail`, or `not_run` with explicit reason).
4. `LICENSES.md` — authorship, case asset license/exclusions, and any third-party CC0/OFL asset notices.

---

## Step 5: Record Explicit Publication Decision

Every complete case must choose **exactly one** publication state:

- **Select for the gallery**:
  - Add the case entry to `collection.json` (`cases` array) with accurate `environment`, `model_attribution`, `revision_notes`, `cover`, `results`, `checks`, `limitations`, and `resources`.
  - Add the localization file matching the source prose language (following [`docs/LOCALIZATION.md`](LOCALIZATION.md)):
    - **English-source cases** (including all 14 challenges in `creative-challenges.json`): add Simplified Chinese translations to `locales/zh/collection.json` (or `locales/zh/cases/<slug>.json`), otherwise `build_site.py` blocks publication.
    - **Chinese-source cases**: add English presentation translations to `locales/en/cases/<slug>.json` (target values must not contain Chinese characters).
- **Archive without publishing to the homepage**:
  - Register `<slug>` in `unlisted-cases.json` with status `"review"` or `"unlisted"` and an explicit reason.

---

## Step 6: Validate Locally Before Opening a PR

Run the repository's validation and build checks from the repo root (Python 3.12+):

```sh
python scripts/validate_creative_challenges.py
python scripts/validate_entry.py docs/showcase/<slug>
python scripts/test_publication_intent.py
python scripts/publication_intent.py
python scripts/test_validate_collection.py
python scripts/validate_collection.py
python scripts/test_localization.py
python scripts/test_playable.py
python scripts/test_build_site.py
python scripts/godot_web/materialize_runtime.py
python scripts/build_site.py
```

Preview `_site/` locally (`python -m http.server 8765 --bind 127.0.0.1 --directory _site`) and verify both English (`/`) and Simplified Chinese (`/zh/`) routes, filters, cover images, videos, and resource links.

---

## Step 7: Submit a Clean Pull Request

- Use a concise English Conventional Commit (e.g., `feat(showcase): add solarpunk-botanical-observatory case`).
- Do **not** append AI-attribution footers to commits or PR bodies.
- In the PR body, state:
  - Challenge `id` and case `slug`
  - Publication decision (`homepage` or `unlisted`)
  - Exact host, adapter, and core versions
  - Stage-specific model attribution summary
  - Commands run, checks passed, and any remaining limitations or unverified items
