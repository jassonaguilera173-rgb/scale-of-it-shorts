# Daily run

One run makes one 3D Short and schedules it for the next free 7 PM Eastern slot. The render alone takes about 2 hours, so a week of
videos does not fit in one run. The person chose weekly posting with no approval step on 2026-12-31.
It works from `config.json` and stops early when something is not ready. It never posts a video that fails `check.py`.

## Before making anything

1. Read `config.json`. If `live` is false, say in one line what is still missing and stop.
2. `python3 youtube.py whoami` must name the right channel. If the sign-in has ended, tell the person to sign in again and stop.
3. `python3 youtube.py scheduled > scheduled.json`. If a recent video has a `problem`, or YouTube removed one, stop and tell the person.
4. `python3 ledger.py sync` refreshes views and prints the ranking.

## Make the videos

5. Follow the format document in `config.json`. If a checked video waits in `/mnt/project-files/pipeline/ready/`, copy that folder to `out/`
   and go to step 10. Otherwise pick one topic, using what the ranking shows. Ready scripts are in `/mnt/project-files/scripts/`. A winner earns
   more of its category with a new character, setting and ending, never a remake.
   Before writing any script, run `python3 premise.py out/<slug> "<premise>"` for each idea and read what it lists. Drop the idea
   if near-identical videos already did well, even when the wording differs. Each call uses one of roughly 90 to 100 searches a day that the
   whole project shares, so allow at most 10 per run. If the allowance is used up, do not script unchecked ideas.
6. Write `out/<slug>/episode.json` (fields below). Look up every fact on the web and save the page that supports it. Cut what has no source.
   Every script opens on a short clip of the climax, jumps back to how it started, tells the story, then ends on a closing line and a
   spoken follow and subscribe. Word the jump back and the closing line differently each time; the check compares 30 days of videos.
7. Run `python3 voice_budget.py`, then narrate with `tools/clone-narrate.py`, which refuses to go over the budget. A script costs about
   930 credits, so one a day is about 28,000 of the plan's 30,000 a month. Finish the wording before narrating. To fix a line, record only
   that line and cut it in; never re-record a whole script. Do not buy credits or use any paid tool the person has not approved.
   Save it as `out/<slug>/voice/` (`raw.mp3` and `align.json`). `tools/draft-voice.py` makes a free test voice in the same format.
8. Make the pictures. Every story gets its own sets and animation: write `blender/<scene>.py` and `blender/episodes/<scene>/` (`episode.py`
   for timings, sounds and the counter, `lines.json` for the words), using the characters and helpers in `blender/kit.py`. `hole` is the
   finished example. A new story must not reuse its yard, girl or kitten.
   - `bash pipeline/setup3d.sh` installs Blender once per machine.
   - Try single frames of each shot first: `~/.venv3d/bin/python -W ignore blender/<scene>.py SHOT /tmp/try 0 40 20 --draft`. Look at them and
     fix them before the full render.
   - `python3 pipeline/render.py out/<slug>` renders everything to `video.mp4`. Run it in the background, then repeat
     `python3 pipeline/render.py out/<slug> --wait` until it says done. If it stops, start it again: finished frames are kept.
     After changing a shot, add `--redo SHOT`. Do not end the turn while it is running, or it will be stopped.
9. Look at frames from every video (`ffmpeg -i video.mp4 -vf "fps=1/3,scale=216:-1,tile=8x3" -frames:v 1 sheet.png`) for
   overlapping text, broken models and pictures that do not match the words. Only then fill in `review`, honestly.

## Check and schedule

10. `python3 check.py out/<slug>`. Fix a failure at its cause and render again, at most twice per video, then drop that video.
    Never loosen a limit in `config.json` to make a video pass. If nothing passes, post nothing that day.
11. `python3 plan.py scheduled.json out/<slug>` writes `upload.json` for every video that passed.
12. For each: `python3 youtube.py upload <dir>/upload.json`, then at once `python3 ledger.py add <dir> <video id> <time>`, so a rerun
    cannot post it twice. If an upload stops midway, look at `youtube.py scheduled` before trying again.
13. `python3 youtube.py scheduled` again: every new video must be scheduled at its time, with no problem reported.
14. Copy the folder without `frames/` to `/mnt/project-files/pipeline/posted/<slug>/` and remove it from `ready/` if it came from there. Send the person one short message: what is scheduled and when,
    the best recent video, and anything dropped.

The AI-content label is off, as the person asked. YouTube does not require it for clearly unrealistic animation or a clone of one's own voice
(https://support.google.com/youtube/answer/14328491). It does for realistic altered or AI-made scenes, people or events. If a video has any,
set `needs_ai_label` to true: the check then fails. Hold that video and ask the person; never post it unlabelled.

If the person says pause, set `live` to false. To pull a video, the person deletes it in YouTube Studio: the sign-in can upload and view, not delete.

## episode.json

```json
{
  "slug": "house-doubles",
  "scene": "house_doubles",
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
    "needs_ai_label": false,
    "distress_or_shock_bait": false,
    "medical_legal_financial_advice": false,
    "third_party_footage_or_music": false,
    "whats_new": "What this video adds that earlier ones did not"
  }
}
```
