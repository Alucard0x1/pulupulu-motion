# A film for six-to-twelve year olds

Owner: pulupulu-motion · Path: motion-graphics

A build that passed every gate in this skill — 98 % of intervals animating, −16,1 LUFS, zero dead air, a motion map with no
dead runs — was rejected by its audience of children as **"too busy, hard to understand, and there is something sliding in
every scene"**. Nothing was technically wrong. The gates had optimised for the wrong viewer.

This page is the second attempt, and what it cost to get right.

## The rules that change

| dimension | adult explainer | children 6–12 |
|---|---|---|
| ideas per shot | several is fine | **exactly one** |
| simultaneous movers | up to ~6 | **1–2, never more than 3** |
| foreground objects | dense is fine | **≤ 10** |
| on-screen text | captions expected | **zero reading required**; subtitles may carry the words, never a diagram |
| new technical terms | ~2/minute | **≤ 4 for the whole film** |
| speaking pace | 150–170 wpm reads as brisk | **110–130 wpm** |
| narration-free air | keep it tight | **15–25 % of runtime**, 1–2,5 s after every reveal |
| continuous motion | texture | only ≤ 4–6 s, and only when the process *is* the subject |
| held frames | a defect | **the point**: animate 1–3 s, then hold 3–8 s so the child can inspect |
| visual grammar | charts and counters | **the physical world**: stumps, sun, rain, fire scars, logs |

**A scan bar in every shot is what "something is always sliding" means.** Filler motion added to satisfy a motion-share
gate is the single most damaging thing this skill ever recommended for young audiences. Stillness is inspection time.

## Do not let a gate drive the art

Every gate here is a proxy for a human judgement. When a gate and the audience disagree, **the audience wins and the gate
gets rewritten**. A film that passes every check and cannot be watched is a gate problem, not an audience problem.

## Engine: Manim Community Edition

MIT, headless, no GPU, per-scene and per-animation partial caching. Installed in its own virtualenv because the system
numpy belongs to the audit scripts:

```bash
apt-get install -y python3-venv libcairo2-dev libpango1.0-dev pkg-config python3-dev
python3 -m venv /opt/manim-venv && /opt/manim-venv/bin/pip install manim
```

`self.play(...)` then `self.wait(...)` makes stillness a first-class primitive: you cannot accidentally leave something
moving without attaching an updater, and an updater is easy to ban.

**Measured on a 16 vCPU EPYC / 31 GB box:** a 9,75 s scene at 1920×1080 30 fps rendered in **6,7 s** (1,45× realtime); a
five-act 414 s film cost about **18 minutes of wall clock across five scenes**, most of it in the heavier scenes, and a
single act re-renders in **3–4 minutes** because unaffected animations come from the partial cache.

**Manim's default look is a maths diagram.** Concentric `Circle`s with clean strokes read as a geometry lesson, not a
storybook. The warmth has to be drawn: irregular outlines, paper ground, earth palette, hand lettering. That is the work.

## Gotchas that cost render cycles

- **`stroke_color="none"` raises `ValueError: Color none not found`.** Kill a stroke with `stroke_width=0`.
- **`VRectangle` does not exist** in 0.22.x. Use `Rectangle`.
- **`run_time` passed to `Scene.play` is ignored**, and setting `animation.set_run_time()` had no measurable effect in
  0.22.1 — animation lengths stayed at their defaults across three attempts. Design the timing *around* short moves
  (more beats, or accept holds) instead of expecting to stretch one move across a long beat.
- **Partial-movie caching is keyed on the animation, not on `run_time`**, so a re-render after a timing change can
  silently reuse the old clip. Delete `media/videos/<file>/<quality>/partial_movie_files/<Scene>/` when testing a timing
  change, or the measurement will lie to you.
- **Each `Scene` starts its clock at zero**, so a scene authored against a global timeline carries its start offset as
  leading blank. Trim by the offset, and fill any shortfall with `tpad=stop_mode=clone` — the last subtitle is still on
  screen, so the hold is reading time rather than dead air.

## Pacing the voice for children

DeepSeek TTS has no speed control and the voice reads **163 wpm**, far too fast for this audience. Stretch it with
`atempo` (pitch preserved) and give the timeline the same factor:

```bash
ffmpeg -i voice.wav -filter:a atempo=0.80 -ar 48000 -ac 1 voice_paced.wav   # 163 -> 131 wpm
```

Then **splice** extra silence in at the act boundaries rather than rebuilding the track beat by beat: slicing per beat
throws away the original breathing gaps and leaves the timeline disagreeing with the audio. Assert afterwards that the
last beat's end time is within a couple of seconds of the file duration, or the pictures will drift against the voice.

## Comic subtitles that are not stiff

Hard-burn them; a separate track is ignored by half the places a children's film gets shown.

- font: **Patrick Hand** (SIL OFL) via `Text(..., font="Patrick Hand")`, installed into `/usr/share/fonts` and `fc-cache -f`
- a cream plate with a **soft** outline behind the words, not a hard band
- **tilt each line 1–1,6°** and vary the direction per line: a perfectly level caption reads as a machine, a slightly
  crooked one reads as lettering in a panel
- pop in over ~0,25 s with a small scale, out over ~0,2 s; never stretch the subtitle tween with the scene's motion factor
- wrap at ~46 characters and keep the whole line under about 15 words so it can be read in one glance
- the last subtitle should stay on screen during the trailing hold — it is the child's time to finish reading

## Deliver and check

The numbers worth reporting for this kind of film, in one table: duration against the beat count, **held-frame share**
(expect 60–80 % here, and say so rather than apologising for it), loudness and true peak, silence count, decode
cleanliness, and the frame at the last second to confirm the credit and the closing words.

A 414 s children's film came out at **78 % held frames, −16,0 LUFS, peak −1,5 dBFS, zero decode errors** — and that is the
design working, not a defect to be fixed in the next pass.

## Lay everything on a grid, and stop computing boundaries

The expensive mistake was deriving a "safe bottom" for the subtitles and then re-checking every shape against it. Each
change of a shape's size meant recomputing where it ended, and the act with the largest stump silently pushed 1,6 units
into the text — invisible in code review, obvious in one frame.

**Treat the frame as a fixed grid instead.** 12 columns and 6 rows over the 14,222 × 8,0 unit frame:

| band | rows | y range | owner |
|---|---|---|---|
| stage | 0–3 | +4,0 … −1,333 | everything drawn |
| subtitles | 4–5 | −1,333 … −4,0 | burned-in text only |

Then `STAGE_BOTTOM` is a **row boundary**, not a measurement, and placement is a cell:

```python
def gx(col, span=1):  return -FRAME_W / 2 + (col + span / 2) * COL_W
def gy(row, span=1):  return  FRAME_H / 2 - (row + span / 2) * ROW_H
def cell(row, col, rowspan=1, colspan=1):  return np.array([gx(col, colspan), gy(row, rowspan), 0.0])
```

`cell(1, 0, rowspan=3, colspan=12)` is "the whole stage, below the top margin". A subject sized to its cell cannot
collide with the text, because the text is not in that row.

**Assert it anyway, once per scene.** The grid makes violations unlikely, not impossible — a wobble of 5 % on a radius
is enough to cross the line. `check_band()` walks the scene's mobjects at the end and prints one line per scene:

```
band ok: ActTwoCam
BAND VIOLATION ActThreeCam: 3 below -1.333 | worst VMobject@-1.62 | ...
```

Skip Manim's own `ScreenRectangle` (the full-frame background) or every scene fails. Print the offender's class and
value on the same line as the verdict: a two-line report gets lost behind a `grep` in a render log, which is exactly
what happened the first time.

**If you must derive the band from the font, derive it from the font.** For a two-line 52 px subtitle with `MarginV 62`
in a 1080 px frame, the text occupies y −3,54…−2,65, not the −1,35 that was assumed. That wrong assumption shrank every
subject by a third for two render cycles and produced exactly the "small subject in a sea of cream" look the review had
criticised. The grid sidesteps the arithmetic entirely.

## A camera grammar that reads as motion, not drift

Measured against two independent reviews and then applied:

| move | magnitude | duration | then |
|---|---|---|---|
| push-in | frame width × 0,80–0,88 | 2,0–2,6 s | hold 2–3 s |
| macro push (used 1–2 per act) | × 0,40–0,62 | 2,0–2,4 s | hold 1,5–3 s |
| pull-back | × 1,30–1,60 (2,3–2,6 at act ends) | 2,4–3,2 s | hold 2–3 s |
| pan | 25–35 % of frame width | 2,2–2,8 s | hold 1,5–2,5 s |
| tilt | one per film, 9° | 1,2 s | return to level later |

- **Every move ends in a settle.** A move that never stops is the drift this skill bans; a move with a destination is a
  point of view.
- **Anchors are grid cells**, so a push-in lands on a subject rather than on the frame centre.
- **Reframe the long holds.** Measuring the ten longest frozen stretches first and filling each with a slow 5–7 % push
  took stillness from 80 % to 72 % and the longest hold from 13,9 s to 10 s **without touching the narration or the
  runtime** — the cheapest quality gain in the whole rebuild.
- **Act-end pads should move too.** Trimming a scene's leading blank and cloning its last frame is fine, but the clone is
  frozen; author the act to run to the next act's start with a slow pull instead and the pad disappears into the motion.
