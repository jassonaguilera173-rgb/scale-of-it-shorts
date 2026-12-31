# Weekly run

One run makes and schedules a week of Shorts with no approval step. The person chose this on 2026-12-31.
It works from `config.json` and stops early when something is not ready. It never posts a video that fails `check.py`.

## Before making anything

1. Read `config.json`. If `live` is false, say in one line what is still missing and stop.
2. `python3 youtube.py whoami` must name the right channel. If the sign-in has ended, tell the person to sign in again and stop.
3. `python3 youtube.py scheduled > scheduled.json`. If a recent video has a `problem`, or YouTube removed one, stop and tell the person.
4. `python3 ledger.py sync` refreshes views and prints the ranking.

## Make the videos

5. Follow the format document in `config.json`. Pick `episodes_per_run` topics, using what the ranking shows. A winner earns
   more of its category with a new character, setting and ending, never a remake.
   Before writing any script, run `python3 premise.py out/<week>/<slug> "<premise>"` for each idea and read what it lists. Drop the idea
   if near-identical videos already did well, even when the wording differs. Each call uses one of roughly 90 to 100 searches a day that the
   whole project shares, so allow at most 20 per run. If the allowance is used up, do not script unchecked ideas.
6. Write `out/<week>/<slug>/episode.json` (fields below). Look up every fact on the web and save the page that supports it. Cut what has no source.
   Every script opens on a short clip of the climax, jumps back to how it started, tells the story, then ends on a closing line and a
   spoken follow and subscribe. Word the jump back and the closing line differently each time; the check compares 30 days of videos.
7. Run `python3 voice_budget.py`, then narrate with `tools/clone-narrate.py`, which refuses to go over the budget. A script costs about
   930 credits, so one a day is about 28,000 of the plan's 30,000 a month. Finish the wording before narrating. To fix a line, record only
   that line and cut it in; never re-record a whole script. Do not buy credits or use any paid tool the person has not approved.
8. Render with `render_command`, 1080x1920 with sound, to `video.mp4` in the same folder.
9. Look at frames from every video (`ffmpeg -i video.mp4 -vf "fps=1/3,scale=216:-1,tile=8x3" -frames:v 1 sheet.png`) for
   overlapping text, broken models and pictures that do not match the words. Only then fill in `review`, honestly.

## Check and schedule

10. `python3 check.py out/<week>/*`. Fix a failure at its cause and render again, at most twice per video, then drop that video.
    Never loosen a limit in `config.json` to make a video pass.
11. `python3 plan.py scheduled.json out/<week>/*` writes `upload.json` for every video that passed.
12. For each: `python3 youtube.py upload <dir>/upload.json`, then at once `python3 ledger.py add <dir> <video id> <time>`, so a rerun
    cannot post it twice. If an upload stops midway, look at `youtube.py scheduled` before trying again.
13. `python3 youtube.py scheduled` again: every new video must be scheduled at its time, with no problem reported.
14. Copy the videos to `/mnt/project-files/pipeline/<week>/`. Send the person one short message: what is scheduled and when,
    last week's best video, and anything dropped.

If the person says pause, set `live` to false. To pull a video, the person deletes it in YouTube Studio: the sign-in can upload and view, not delete.

## episode.json

```json
{
  "slug": "house-doubles",
  "title": "10 to 100 characters",
  "description": "At least 60 characters. Sources are added automatically.",
  "category": "escalation | become | build | wild",
  "lines": ["Spoken line 1", "Spoken line 2"],
  "story": {
    "character": "who it happens to",
    "setting": "where",
    "ending": "the twist, in one sentence",
    "mechanism": "the what-if itself, such as: doubles in size every night"
  },
  "structure": {
    "cold_open": "the first spoken line, exactly as in lines",
    "rewind_line": "the line that jumps back to the start, exactly as in lines",
    "closing_line": "the last line of the story, before the follow and subscribe"
  },
  "sources": [{"url": "https://...", "supports": "the claim it backs"}],
  "review": {
    "no_popular_copy_exists": true,
    "facts_checked_against_sources": true,
    "watched_frames": true,
    "own_angle": true,
    "realistic_real_person": false,
    "distress_or_shock_bait": false,
    "medical_legal_financial_advice": false,
    "third_party_footage_or_music": false,
    "whats_new": "What this video adds that earlier ones did not"
  }
}
```
