# The Scale of It — Shorts pipeline

Data-visualization Shorts built with [Remotion](https://www.remotion.dev).

- `remotion/` — video project. `cd remotion && npm install && npx remotion studio` to preview, `npx remotion render src/index.ts LightRace out/light-race.mp4` to render.
- `brand/` — banner (2560×1440), profile picture options (800×800) and their HTML sources.
- `pipeline/` — the weekly automatic run: quality and duplicate checks, scheduling, ledger. Start with `pipeline/RUNBOOK.md`.
- `samples/` — rendered sample Shorts.

Every video: a new fact, a cited source, narrated in the owner's cloned voice, and passed by the automatic checks before posting.
