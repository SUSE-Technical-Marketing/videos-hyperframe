---
message: "Santa's new AI helper can do its job and still stay where it belongs: SUSE AI Factory builds it from checked parts and NVIDIA OpenShell guards where it can go."   # DRAFT, wording to confirm
destination: ""   # TO CONFIRM: LinkedIn feed / booth screen / website
aspect: "16:9"
length: 50          # seconds, maximum (requester, 2026-12-15)
voiceover: no      # silent; typed bubbles, as in the other Santa films
---

# Santa's AI helper and the "totally legit shortcut" (SUSE AI Factory, NVIDIA OpenShell)

Episode of the December series "Santa getting ready for the big night" (see `../santa-application-collection/BRIEF.md`, `../santa-suse-rancher-prime/BRIEF.md`). Series rules: **no countdown or dates on screen**, Santa as a headshot with typed speech bubbles in a left column, no Liz, **no mention of Europe**, no regions or place names. Tone: **lighthearted**, like the other Santa shorts (requester, 2026-12-15). Maximum 50 s. No need to repeat the exact AI Factory product lines.

## Source material

- Requester (2026-12-15): a film around SUSE AI Factory and Santa, built around **NVIDIA OpenShell, "which is part of SUSE AI Factory"**. Requester-supplied, not independently verified.
- **To confirm (conflict with the workspace rule):** `../CLAUDE.md` says third-party technology, including NVIDIA OpenShell, is never presented as a SUSE product, and the AI Factory film only claims that "SUSE Linux Enterprise Server 16 supports OpenShell and Landlock". The requester now says OpenShell is part of SUSE AI Factory. Until the exact wording is confirmed, the film names it as **"NVIDIA OpenShell"** (third-party name, with the logo the requester supplied in `../suse-ai-factory/assets/openshell-logo.png`) and says it guards the helper **in SUSE AI Factory**; it does not say "SUSE OpenShell" or that SUSE built it. NVIDIA is named in text only.
- From the AI Factory film (requester-supplied, reused only as a picture, not as copy): an agent runs in its own sandbox, and OpenShell guards the single way out: approved addresses are let through, unknown ones bounce.
- Kata Containers, gVisor and Landlock are not named. Everything on screen is fictional (the helper, its name, the "shortcut" address). No counts, no certifications, no percentages.

## Storyline (v0, 50 s, copy in words; no picture work until approved)

The helper is a small robot elf (working name "Jingle", to confirm). Santa's bubbles are the usual jungle-green cards in the left column; the helper's bubbles are a lighter shade so it is clear who speaks.

| Time | Beat | On screen | Santa / helper |
|---|---|---|---|
| 0-10 | The gift | Header "Getting ready for the big night..." A gift-wrapped box drops in for Santa; the lid and bow lift off and the helper pops out and waves. | Santa: "A gift for me?" then "A new AI helper!" Helper: "Hi Santa! I'm Jingle, your route planner!" |
| 10-15 | Where from | A traditional gift tag (clipped top corner) hangs from the box: "Made in / SUSE AI Factory" (product name highlighted in persimmon); Jingle answers Santa: "I was built with trusted parts only. No mystery bolts!" | Santa: "Where did you come from?" |
| 17-25 | The snow globe | Header "Let your AI helper out safely with **SUSE AI Factory**". A snow globe closes over the helper: it can look and talk, not leave. | Santa: "Stay in your snow globe." Helper: "I can still see everything!" |
| 25-37 | The guard | A gate (the NVIDIA OpenShell logo) stands at the globe's door. "Weather, please?" goes through (green). "all-the-cookies-now" bounces (persimmon). | Helper: "Weather for the route, please?" ... "And all-the-cookies-now?" Santa: "Nice try. Those are mine." |
| 37-39.5 | All set | The helper plans the route. | Helper: "Clear skies tonight! Route's ready." Santa: "All set. Ready for the big night." |
| 39.5-50 | End card | "Ready for the big night." Subline "Let your AI helper work, safely." Mono "SUSE AI Factory". Santa and the helper as headshots, lighted tree, gifts, snowy floor. No link or QR yet. | none |

## Look and feel

Same as the other Santa films and `../CLAUDE.md`: dark pine, SUSE and SUSE Mono, typewriter header and bubbles, snow flurry, SUSE logo top right (or the stacked AI Factory logo once the product is introduced, never both). Reuse from `../shared/lib` (Santa, tree, gifts, floor, snow); new reusable art goes there: `helper.svg` (the robot elf headshot), `box.svg`, `conveyor.svg`, `snowglobe.svg`, `gate.svg`. Persimmon only for the bounced request. Generator: `concepts/build/build_santa.py` (do not hand-edit `index.html`).

## Open questions

1. **OpenShell wording:** may the film say it guards the helper "in SUSE AI Factory", and is "NVIDIA OpenShell" the right on-screen name? Is the supplied logo fine to use? If OpenShell is now officially part of AI Factory, `../CLAUDE.md` should be updated too.
2. The helper's name ("Jingle") and look (small robot elf)?
3. End-card subline "Let your AI helper work, safely." (picked for now.) Link and QR code: none yet.
4. Voiceover: no for now (the Santa lines can be voiced later, as in the Rancher Prime film). Music: none until a brand-library track is supplied (never commit it).

## Notes

### Version log
- v0 (2026-12-15): project scaffolded with `mise run new`; brief and copy drafted from the chat (idea 1, "the helper and the totally legit shortcut"). Nothing built yet. Waiting for the OpenShell wording and approval of the copy.
- v1 (2026-12-15): first cut built (50 s, story 39.5 s, end card 10.5 s). Requester confirmed: header wording "SUSE AI Factory with NVIDIA OpenShell", helper name "Jingle" (small robot elf), end-card subline "Let your AI helper work, safely." Beats as in the table; the gate carries the NVIDIA OpenShell logo (supplied earlier by the requester). New shared art: `helper.svg`, `box.svg`, `conveyor.svg`, `snowglobe.svg`, `gate.svg` (CATALOG, gallery). `../CLAUDE.md` rule on OpenShell not changed (waiting for the requester). Check passes.
- v2 (2026-12-15): the bounced request is now `secret-cookies` (requester wanted something funnier than "all-the-cookies-now"): a cookie jar stands on the right (shared `jar.svg`, labelled "cookies", a twist on browser cookies) and turns persimmon when the guard bounces the request. Jingle: "And now get me all of those secret cookies!" Santa: "Nice try. Those are mine." Brief table and copy updated accordingly. Check passes.
- v3 (2026-12-15): the gate is now a guard: a nutcracker soldier (`guard.svg`, holding the unchanged NVIDIA OpenShell logo on his chest) and a candy-cane barrier post (`barrier.svg`) on the lane between the snow globe and the targets. Approved weather request: he nods, the barrier lifts, the request goes on. The cookie request: he puts up a palm and shakes his head, the request bounces back, the jar turns persimmon. Guard 1.3x, barrier 1.3x. `gate.svg` is superseded and can be removed once accepted. Check passes.
- v4 (2026-12-15): (1) when the guard raises his arm the resting arm now hides (`armR` group), so only the raised arm shows; (2) the conveyor belt is removed (it added little); (3) Jingle now comes out of a gift-wrapped box (green paper, white ribbon and bow) that drops in for Santa: "A gift for me?" then "A new AI helper!"; the box has a soft shadow and a gift tag "built from checked parts". `conveyor.svg` stays in the library, unused. Check passes.
- v5 (2026-12-15): the "Jingle" caption had been lost in the v4 rewrite of scene 1; it now appears again when Jingle is in the snow globe (17.8 s) and stays until the end of the story.
- v6 (2026-12-15): "Route planned!" was unclear, so Jingle's job is now said up front and paid off: "Hi Santa! I'm Jingle, your route planner!" / "Weather for the route, please?" (approved: the weather-feed) / "Clear skies tonight! Route's ready." The blocked cookie request is unchanged ("And now get me all of those secret cookies!", bounced by the guard). Check passes.
- v7 (2026-12-15): the "built from checked parts" tag felt lost. Now Jingle answers Santa's question out loud ("From SUSE AI Factory, built with trusted parts!") and a gift tag tied to the ribbon shows the same two lines; wording is "trusted" (requester), no longer "checked". Check passes.
- v8 (2026-12-15): the gift tag now hangs from the box's right edge on a short string (slightly tilted, hole at the top), clear of Jingle; before it looked attached to Jingle. Check passes.
- v9 (2026-12-15): the gift tag now appears at 9.2 s (was 12.0 s), before Santa asks "Where did you come from?" and before Jingle answers, and stays until 15.1 s (about 5.9 s on screen, was 2.9 s). Check passes.
- v10 (2026-12-16): background music added: `assets/116_full_jolly-christmas_0125.wav` (supplied by the requester; the requester wrote "1167_full_jolly_christmas_0125.wav", the file in assets is `116_full_jolly-christmas_0125.wav`), 126 s long, used from its start for the 50 s film at volume 0.6 (the track's mean is -14.2 dB; target mean about -18 dB), 1.5 s fade in, 4 s fade out. Added to this project's `.gitignore` so the track is never committed (brand-library asset rule). The Santa lines are still typed, so there is no voice to duck under. Check passes.
- v11 (2026-12-16): Jingle no longer repeats the tag. Tag: traditional gift tag with a clipped top-left corner and a hole, two lines "Made in" / "SUSE AI Factory" (product name in persimmon, tag dark with a mint outline so the persimmon passes contrast). Jingle: "I was built with trusted parts only. No mystery bolts!" (callback to the mystery spice in the Application Collection film). Check passes.
- v12 (2026-12-16): gift tag reshaped: both left corners clipped (classic tag point) with the hole vertically centred on it; the two lines are vertically centred on the tag; the string is tied to the box's ribbon with a knot (two short tails) instead of starting at the box edge. Check passes.
- v13 (2026-12-16): the blocked request is now "And now get me all of those secret cookies!" (a wink at browser cookies and secrets); the jar's address label is `secret-cookies` to match. Santa: "Nice try. Those are mine." unchanged. Check passes.
