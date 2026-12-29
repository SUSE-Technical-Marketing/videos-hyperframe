---
message: "Santa runs every workshop from one place: SUSE Rancher Prime manages every cluster and rolls out to all of them."   # DRAFT
destination: ""   # TO CONFIRM: LinkedIn feed / booth screen / website
aspect: "16:9"
length: 50          # seconds, first cut
voiceover: yes     # PLANNED (requester, 2026-12-04), not yet recorded; the film is still silent. Direction below.
---

# Santa runs every workshop from one place (SUSE Rancher Prime)

Episode of the December series "Santa getting ready for the big night" (see `../santa-suse-observability/BRIEF.md` and `../santa-application-collection/BRIEF.md`). Series rules agreed with the requester: **no countdown or dates on screen**, no "Happy holidays" before the last films, Santa as a headshot on the left with typed speech bubbles, no Liz, **no mention of Europe**, no regions or place names. **Santa is the only character in this film** (requester, 2026-12-04: no Mrs. Santa).

## Source material

- Requester (2026-12-04): the film covers SUSE Rancher Prime; Santa only.
- Claim, carried over from the first Application Collection film (requester-supplied, not independently verified): SUSE Rancher Prime is one place that manages every cluster and rolls out to every cluster. Nothing else is claimed: no features beyond manage and roll out, no counts, no percentages, no regions.
- Requester (2026-12-04): Rancher Prime manages a **hybrid estate**, so the workshops differ from each other (on-site, cloud, edge). The film shows this only through the drawings; the word "hybrid" is not on screen. Requester-supplied, not independently verified.
- Everything on screen is fictional (depots, packing lists, the app name `gift-list` and its versions v1.2 to v2.0). A depot stands for a cluster; the word "cluster" may appear only in the mono caption if the requester confirms it.

## Storyline (v0, 50 s, copy in words; no picture work until approved)

| Beat | What happens | Santa's bubble (typed) |
|---|---|---|
| 1 | Header "Getting ready for the big night..." Many small depots, each with its own packing list; they do not match. | "So many workshops. Are they all ready?" |
| 2 | One depot is out of date, another is missing a step (persimmon). | "Each one is doing it its own way." |
| 3 | Santa opens one board showing every depot. Header "Manage every workshop from one place with **SUSE Rancher Prime**". | "One place. All my workshops." |
| 4 | He sends one updated packing list from the board; it rolls out to every depot; the lights turn green one by one. | "Send it to every workshop." |
| 5 | All depots green. | "All set. Ready for the big night." |
| End card | "Ready for the big night." Subline "Manage it all from one place." Mono "SUSE Rancher Prime". Santa headshot with caption, lighted tree, gifts, snowy floor. No link or QR yet. | none |

Timing target: story about 39 s, end card about 11 s (same as the Application Collection film).

## Voice direction (requester, 2026-12-04)
Santa speaks the bubble lines. He is **slightly stressed about the mismatch and the older versions** ("Every workshop runs a different gift-list."): a little faster, a little higher, concerned, not panicked. He relaxes with "Send gift-list v2.0 to every workshop." and sounds relieved on "All set. Ready for the big night." Everything else is warm and curious. Per `../CLAUDE.md` the voice leads and the picture is re-timed to it (WARP map); the typed bubbles stay as the on-screen text. Not recorded or generated yet: waiting for the requester's choice of who records it.

## Look and feel

Same as the other Santa films and `../CLAUDE.md`: dark pine, SUSE and SUSE Mono, typewriter header and bubbles, snow flurry, SUSE logo top right. Reuse from `../shared/lib` (Santa, tree, gifts, floor, snow); new reusable art goes there too: `depot.svg` (small workshop whose state is driven by ids) and `board.svg` (the control board). Generator: `concepts/build/build_santa.py` writes `index.html` (do not hand-edit). Persimmon only for mismatched depots.

## Open questions

1. ~~Claim wording~~ Confirmed 2026-12-04: "manage and roll out to every cluster" is enough.
2. ~~Continuity~~ Confirmed: stand-alone within the series.
3. End-card subline confirmed: "Manage it all from one place." Link and QR code: none yet.
4. Length 50 s (picked for now). Music: none until a brand-library track is supplied (never commit it). Voiceover: no.

## Notes

### Version log
- v0 (2026-12-04): project scaffolded with `mise run new`; brief and copy drafted from the chat. Nothing built yet. 
- v0.1 (2026-12-04): requester confirmed the claim wording, stand-alone, and the subline "Manage it all from one place." (header on beat 3 now "Manage every workshop from one place with SUSE Rancher Prime"). Copy approved; build starts.
- v1 (2026-12-04): first cut built (50 s, story 39.5 s, end card 10.5 s). Eight depots with different packing lists; two flagged (out of date, missing step); the board ("SUSE Rancher Prime", one status light per depot, "Roll out" button) appears; one packet per depot rolls out the new list and each depot, lamp and status light turns green. Santa only, end card with Santa, tree, gifts, floor. New shared art: `shared/lib/svg/depot.svg` and `board.svg` (in CATALOG and gallery). `mise run check` passes (0 errors, contrast 231/231; warning: film is silent). Generator: `concepts/build/build_santa.py`.
- v2 (2026-12-04): requester found "what is out of date" unclear and wanted fewer, roomier workshops that differ from each other. Now six workshops (3 x 2), three kinds (house, house on a cloud, cabin with antenna), each labelled `gift-list` with its own version (v1.2, v1.8, v1.4, v1.9, v1.5, v1.7), all flagged persimmon because they differ. The "out of date" / "missing step" flags are gone. Santa: "Every workshop runs a different gift-list." then "Send gift-list v2.0 to every workshop."; after the rollout every label reads `gift-list v2.0` in green. Board has six status lights; new shared art `depot-cloud.svg`, `depot-edge.svg`. Check passes.
- v3 (2026-12-04): requester found the workshops "off" (detached antennae, cloud looked like a house on a cloud) and asked for really different shapes and a better way to show a hybrid estate. Three new shared parts with one set of ids: `workshop-site.svg` (factory hall, sawtooth roof, two chimneys), `workshop-cloud.svg` (the cloud is the workshop, no building), `workshop-edge.svg` (hut on skids, dish fixed to the roof). The grid is now three zone panels with mono tabs "on site", "in the cloud", "at the edge" (my wording, to confirm), two workshops each, still with different gift-list versions. Depots drawn at 0.9 scale. The older `depot*.svg` stay in the library until this is accepted. Check passes (contrast 265/265).
- v4 (2026-12-04): requester asked to swap the "every workshop runs a different gift-list" and "unified view" beats. Now the board comes first: Santa "A unified view of all my workshops." (header changes, board and lights appear in neutral grey), then "Every workshop runs a different gift-list." (workshops, labels and board lights all turn persimmon together), then "Send gift-list v2.0 to every workshop." and the rollout. Timings after 21 s unchanged. Check passes.
- v5 (2026-12-04): a mouse pointer moves in from the right edge and clicks the "Roll out" button (arrives 23.0 s, click 23.2 s with a small ripple, fades 24.4 s); the packets still leave at 23.6 s. Voice direction recorded (Santa slightly stressed at the mismatch); voiceover is planned, not produced.
- v6 (2026-12-04): Santa's mismatch line now starts "Oh no..." (stress cue until the voiceover exists): "Oh no... Every workshop runs a different gift-list."
- v7 (2026-12-16): background music added: `assets/263_full_a-holiday-they-ll-remember_0153.wav` (supplied by the requester; 153 s, mean -15.1 dB, peak -0.4 dB), played from its start for the 50 s film at volume 0.75, 1.5 s fade in, 4 s fade out. Silent otherwise (no voiceover yet). Git-ignored (brand-library music is not committed).
