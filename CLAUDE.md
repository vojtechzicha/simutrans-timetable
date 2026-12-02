# Simutrans timetables — start here

This repo is the home of the owner's Simutrans timetable work: a web app that shows every sheet with its sources, sync method and
dates, and a knowledge base (`kb/`) holding every rule and lesson from the sessions that built them (Sep–Oct 2026).

@AGENTS.md

## Before doing anything
- `git pull` (the site commits `data/built.json` when the owner ticks lines), then read `kb/README.md`, then `kb/workflow.md`. For any sheet work read the matching `kb/rules/*.md` and skim `kb/lessons.md`.
- The pipelines and their 1.1 GB of raw data live in the **working folder**
  `~/Documents/personal/transport fun/Simutrans-Timetable/` (OneDrive). The Mac is the only machine since 2 Dec 2026 (the
  Windows PC is gone); old `C:/` and `D:/` paths in pipelines and notes are from it (`kb/related-projects.md`).
  Run pipelines there, never from `mirror/` (it has no data). Then `pnpm sync` here.
- Per-sheet facts (sources, data day, pipeline, build command, status) are in `data/catalog.json`; generated
  `data/sheets.json` adds file hashes and publish history.

## Layout
- `app/` — Next.js 16 App Router site, static except `app/api/built` + `app/api/owner` (owner sign-in, saving built lines). `lib/` — data loaders. Read `node_modules/next/dist/docs/` before changing
  Next-specific code (this Next version differs from older training data).
- `public/sheets/<slug>.html` — sheet copies, served untouched in an iframe (each keeps its own design).
- `mirror/pipeline/` — pipeline code + READMEs copied from the working folder (no `data/`). Read-only here.
- `data/` — `catalog.json` (hand-written), `provenance.json` (mined), `sheets.json` (generated, with each sheet's line index),
  `built.json` (lines built in the game; written by the site's `app/api/built`).
- `kb/` — rules, sources, workflow, lessons, related projects, and `notes/` (original memory notes verbatim).
- `tools/sync.mjs`, `tools/mine_transcripts.py`.

## Commands
- `pnpm dev`, `pnpm build`, `pnpm lint`
- `pnpm sync` (`-- --dry` to preview) — working folder → repo, rebuild `data/sheets.json`
- `pnpm built [sheet] [--changed]` — lines built in the save (`data/built.json`, ticked by the owner on the site at `/owner`)
- `python -I tools/mine_transcripts.py` — refresh `data/provenance.json` from `~/.claude/projects` transcripts
- Deploy = push `main`; Vercel builds it.

## Hard rules
- The repo is public: no raw downloads, transcripts, user messages, credentials or the owner's email in commits.
- Never edit `public/sheets/` or `mirror/` by hand — change the pipeline in the working folder, rebuild, sync.
- Before changing a sheet, run `pnpm built <sheet>` (`kb/rules/in-game.md`). Built lines: fewest moves, then the in-game change list
  (old → new values, vehicles in/out). Not built on a recorded sheet: free to redesign. Not recorded: treat every line as built.
- Engine repo `simutrans-122.0`: hands off, ask an engine session. Pak objects: ask the fleet desk session. Save renames: the engine's
  rename service only. Find live sessions with ListAgents.
- A sheet's own text follows `kb/rules/sheet-wording.md`: short and plain, no working notes (owner, 2 Dec 2026).
- When a rule changes, update `kb/rules/*` and append to `kb/lessons.md` in the same commit.
- No claude.ai artifacts (owner, 23 Nov 2026): publishing = `pnpm sync`, commit, push, done without asking. The site links no
  artifact; `pnpm sync` rewrites old artifact links in sheets to `/sheet/<slug>`.
