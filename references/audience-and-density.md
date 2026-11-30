# Audience and density: how much may be on screen at once

Path: graphics
Owner: how dense a film may be, by audience and purpose

A film can pass every technical gate and still be rejected for being **unwatchable**, and the verdict arrives in
audience words: *too busy*, *exhausting*, *something keeps sliding and I cannot look away*, *every scene repeats the
same thing*, *I do not understand it*. Those words mean the density budget was never set, so the film defaulted to
maximum.

**Density is decided at brief time, from the audience — before the palette, before the storyboard.** A film for people
already fluent in the subject and one for children are not the same film with different words; they are different
regimes, and they need opposite motion targets.

## 1. Two regimes — decide which one this film is

| | **Showcase regime** | **Comprehension regime** |
|---|---|---|
| audience | already fluent, there to be impressed or updated | learning the idea for the first time — children, general public, trainees |
| test of success | *that looked incredible* | *I can explain that to someone else* |
| motion target | keep the frame alive throughout | **stillness is the deliverable** |
| stillness | a failure to fix | **a designed state, ≥ 40 % of runtime** |
| elements moving at once | many, layered | **≤ 3, typically 1–2** |
| text on screen | type as visual, dense labels | **none required to follow the film** |
| vocabulary | domain terms are the point | **≤ 4 new terms for a whole 8 minutes** |
| failure verdict | *boring* | *too busy, does not land* |

Write the regime into the brief in one line (`DENSITY: comprehension, audience ages 6–12`) and let it govern every
gate below. A film cannot be both: the gates contradict each other.

## 2. The comprehension budget, as checkable numbers

Each row is testable on a still, a script or a measurement — none is a matter of taste.

| dimension | target | how to check |
|---|---|---|
| ideas per shot | **1** | one-sentence test: what single thing should be remembered from this shot? |
| elements moving simultaneously | **≤ 3** (target 1–2) | count in the shot's timeline, not its markup |
| distinct foreground objects | **≤ 10** | count in the frame; a group moving as one unit counts as one |
| shot length | 8–18 s typical, 5–22 s bounds | shot table |
| words per sentence | 6–12, hard cap 15 | script |
| reading grade | FK ≤ 4 for an English script | script checker |
| speech rate | 110–130 wpm | measured narration duration ÷ word count |
| narration-free time | **15–25 % of runtime** | `silencedetect` plus the gaps between beats |
| new technical terms | **≤ 4 per 8 minutes**, 0,5/min | script, counted |
| on-screen text | **zero required for meaning**, ≤ 4 words at once | hide the audio: is the film still followable? |
| **settled visual holds** | **≥ 40 % of runtime with 0 moving elements** | same instrument as the motion-share gate, inverting it |

**Stillness is inspection time, not dead air.** The pattern inside a shot is *animate an action (1–3 s) → hold
completely still while the viewer inspects (3–8 s) → clean transition (≈0,5 s)*. Motion must stop **before** a question is
asked, **during** a count or a comparison, and **immediately after** a cause-and-effect finishes — otherwise the eye
follows the motion instead of landing on the answer.

**Continuous motion is allowed only when a physical process *is* the subject** — rain falling to explain a wet year, one
ring expanding outward as the tree grows — and then for **≤ 4–6 s**. It is never allowed on chrome: progress bars, scan
lines, ticking counters, ambient loops during an explanation, or anything that recurs as shot furniture.

## 3. The gates that invert, and why

The motion-share gate in `references/motion-library.md` §0 exists to stop a slideshow: it demands ≥ 60 % of intervals
animating and no still longer than 0,6 s. **That is a showcase gate.** Applied to a comprehension film it manufactures
exactly the defect the audience complains about, because the cheapest way to pass it is to leave a scan bar or a
spinning counter running through every shot — which is one recurring element the viewer cannot switch off, in every
scene, saying nothing.

So before running any motion gate, state the regime:

- **Showcase:** ≥ 60 % of intervals animating, no hold over 0,6 s. Thin movers still do not count — see the area ×
amplitude rule, a hairline moving is 0,02–0,3 % of a frame and reads as still.
- **Comprehension:** the same measurement, **read the other way**. Report the share of runtime that is completely still
  and hold it to **≥ 40 %**; report the maximum number of elements moving at once and hold it to **≤ 3**; report the
  longest continuous motion run and hold it to **≤ 6 s**; report every element that appears in more than half the
  shots and treat each one as a defect unless it is the anchor object of the story.

A comprehension film that scores 98 % moving has failed, not passed. Say so in the delivery report in the audience's
own terms: how much stillness, which single idea each shot carries, how many new words were introduced.

## 4. Repetition: reuse an object, never reuse chrome

Children orient by a recurring **concrete thing** — the same tree cross-section, the same wooden ruler, the same diary.
They do not orient by recurring **interface furniture**: the same header position, the same chart frame, the same
counter, the same label style in all 37 shots. The second kind produces *visual sameness without narrative continuity*:
the viewer cannot tell shot 8 from shot 24 and loses the sense of progress.

- **One anchor object**, introduced in the first 30 s, returning in every act, carrying the story.
- **No chapter numbering for a young or general audience.** `01/`, `02/` … `37/` reads as a lecture countdown and forces
text decoding on every cut. Number chapters only when the audience is professional and expects a document.
- **No recurring label block, counter or scan line.** If a shot needs a heading, the narration is not doing its job.

## 5. Visual grammar has to match the audience's mind

Abstract statistical graphics — line charts, axis scales, normalised indices, multi-series plots — require a stage of
abstract reasoning that young children have not reached. A subject that is physical and tactile (wood, bark, rain,
sunlight, fire, a beam in a house) must be **shown physically**, with photographs and drawn objects, not translated into
bars. Six real specimen photographs explained more than 1.500 abstract vector shapes did; the shapes were not detail,
they were noise.

**Concept before label, always.** Demonstrate and name the concrete phenomenon completely, then give it its scientific
name, and only if the term will be reused. Several terms are not simplifiable but simply **out of scope** for the
audience — dropping them is correct, and translating them is not a compromise.

**One declared anchor metaphor** beats three good ones. Choose the metaphor that survives the whole film, not the one
that is most charming: a *layer cake* explains stacking and fails on time and history; a *fingerprint* explains matching
and fails on growth; a *diary with one page per year* carries counting, wide and thin years, wounds, and matching
overlapping chapters across older diaries. Write it into the brief and return to it in every act.

## 6. Spend the budget in this order, or pay for it twice

A rejected comprehension film is usually not fixable by editing the picture: the density was baked into a script that
crams a curriculum, and into a storyboard that gives every beat its own chart. Rebuild in this order and stop at the
first gate that fails.

1. **Script**, with the comprehension budget above, and the anchor metaphor named.
2. **Static animatic** — rough frames, real pauses, no animation at all — and check it lands in the runtime with
   15–25 % narration-free.
3. **Audience smoke test.** Show the animatic to 2–3 people from the actual audience, individually, and ask
   comprehension questions without hints. Fix confusion **here**, where it costs an afternoon.
4. **Pilot one act** (60–90 s) at full craft, and look at it before building the rest.
5. Build the remaining acts, then the full film.

Never build eight minutes to discover the metaphor did not work. The pilot exists because the expensive failures in
this class are all *story* failures wearing a technical costume.

## 7. When the verdict is comprehension, do not tune the pixels

If the feedback is *I do not understand it*, *too busy*, *too much going on*, the axis is density and language, and no
amount of easing, palette or render polish moves it. Re-read the verdict for what it names, then check the regime, the
budget table and the repetition rule in that order. A second rejection on the same axis means the **script and the
storyboard** are wrong, not the animation — rebuild from step 1 above instead of shipping a thinner version of the
same film.
