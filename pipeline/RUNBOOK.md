# Weekly run

One run makes and schedules a week of Shorts with no approval step. The person chose this on 2026-12-31.
It works from `config.json` and stops early when something is not ready. It never posts a video that fails `check.py`.

## Before making anything

1. Read `config.json`. If `live` is false, say in one line what is still missing and stop.
2. Buffer: `get_account`, `list_channels`. The YouTube channel must be there and connected. If not, tell the person and stop.
3. Buffer: `list_posts` for that channel with status scheduled, sending, error, and sent in the last 2 days. Save it as `posts.json`.
   If a post failed, fix the cause first. If YouTube removed a video or gave a warning, stop and tell the person.
4. `python3 ledger.py sync` refreshes views and prints the ranking.

## Make the videos

5. Follow the format document in `config.json`. Pick `episodes_per_run` topics, using what the ranking shows. A winner earns
   more of its category with a new character, setting and ending, never a remake.
6. Write `out/<week>/<slug>/episode.json` (fields below). Look up every fact on the web and save the page that supports it. Cut what has no source.
7. Narrate with `tools/clone-narrate.py`. Keep the week under 5,500 characters: the ElevenLabs plan is about 30,000 credits a month.
   Do not buy credits or use any paid tool the person has not approved.
8. Render with `render_command`, 1080x1920 with sound, to `video.mp4` in the same folder.
9. Look at frames from every video (`ffmpeg -i video.mp4 -vf "fps=1/3,scale=216:-1,tile=8x3" -frames:v 1 sheet.png`) for
   overlapping text, broken models and pictures that do not match the words. Only then fill in `review`, honestly.

## Check and schedule

10. `python3 check.py out/<week>/*`. Fix a failure at its cause and render again, at most twice per video, then drop that video.
    Never loosen a limit in `config.json` to make a video pass.
11. `python3 plan.py posts.json <channel id> out/<week>/*` prints one Buffer post per video that passed.
12. For each: `upload_asset` with the file name and size, `curl --fail-with-body -X PUT --data-binary @file "<upload url>"`, wait for `list_assets`
    to say ready, put the asset id in the post, `create_post`. Then at once `python3 ledger.py add <dir> <post id> <dueAt>`,
    so a rerun cannot post it twice.
13. `list_posts` again and confirm every post is scheduled at the right time, with the AI label on.
14. Copy the videos to `/mnt/project-files/pipeline/<week>/`. Send the person one short message: what is scheduled and when,
    last week's best video, and anything dropped.

If the person says pause, set `live` to false. If they say to pull a video, delete its Buffer post.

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
  "sources": [{"url": "https://...", "supports": "the claim it backs"}],
  "review": {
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
