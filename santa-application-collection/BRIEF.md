---
message: "Santa's gift-tracker has a problem; he takes a trusted base from SUSE Application Collection."   # DRAFT
destination: ""   # TO CONFIRM: LinkedIn feed / booth screen / website
aspect: "16:9"
length: 50          # seconds, first cut
voiceover: no      # silent; talking-head bubbles are typed, as in the other Santa film
---

# Santa builds on a trusted base (SUSE Application Collection)

Episode of the December series "Santa getting ready for the big night" (see `../santa-suse-observability/BRIEF.md`). Series rules agreed with the requester (2026-12-03): **no countdown or dates on screen** (a missed deadline would force a re-do), no "Happy holidays" before the last films, Santa as a headshot on the left with typed speech bubbles, no Liz in this film, no Admission Controller (that belongs to the Security film), **no mention of Europe** (Santa delivers in the USA too).

## Source material

- Requester (2026-12-03): the film covers SUSE Application Collection. Santa's sleigh parts are not in the Collection themselves: they are *applications built on* either a **base container** or a **single-container app such as nginx** from the Collection. Show a sleigh with its parts, not a topology.
- Claims about the Collection, carried over from the first Application Collection film (requester-supplied or from the docs, not independently verified): the verify panel (scene 9 of that film) is reused as is: SLSA Level 3 provenance built by SUSE, SPDX and CycloneDX SBOMs, CVE and antivirus scans, OpenVEX with a CISA KEV check, signed with sigstore. The "rebuilt when upstream updates / scanned daily" lines are no longer on screen in this film.
- Not claimed here: built in Europe, hardened, signed, SLSA, SBOM, Common Criteria, any count or percentage.
- Everything on screen is fictional (`gift-tracker`, `telemetry`, `autopilot`, `route-planner`, `weather-feed`). Node.js is named in text only (third-party technology, not presented as a SUSE product). Node.js appears on the public apps.rancher.io catalog and SUSE's base-image FAQ lists a Node.js language stack (read 2026-12-03); requester to confirm the Collection's wording.
- **Node2Shell** (requester's choice, 2026-12-03): the public name for CVE-2026-111497, a memory-safety flaw in the Brotli decoder bundled with Node.js, fixed upstream on 2026-10-21 (sources: Aikido, Semgrep, eSecurityPlanet; the Node.js advisory itself was not opened). On screen: the name only, no CVE number, versions or severity. The film does not say whether the Collection's Node.js was affected or how quickly SUSE fixed anything; the only product claims are the three lines above. Requester to approve naming a real, recent vulnerability. Fallback: a fictional name ("Giftleak").

## Storyline (v6, 51 s)

Stakes: if `gift-tracker` fails, Santa does not know where to drop the gifts, or someone else finds them. A vulnerability in a part with an unknown source is the problem; SUSE Application Collection is shown as the source he takes it from.

| Time | Scene | On screen |
|---|---|---|
| 0-4.6 | Intro | Dimmed snowy landscape. Header "Getting the sleigh ready..." Santa: "Pre-flight check." |
| 4.8-7.6 | The sleigh | A flat sleigh (sack, seat, dashboard, antenna, curled runners) with five parts around it, each on its base and tied to the sleigh by a dashed line (straight: `gift-tracker` to the sack, `autopilot` to the seat; diagonal: `telemetry` to the runner, `route-planner` to the dashboard, `weather-feed` to the antenna). `gift-tracker` runs on Node.js, the others on a "base container". |
| 7.6-17.6 | The problem | A check sweeps over the sleigh; `gift-tracker` turns persimmon with a "Node2Shell" label, its line and the sack too; "source unknown" under its Node.js. Santa: "gift-tracker has the Node2Shell vulnerability." / "No tracker, no idea where the gifts go." / "Or worse: someone else finds them." |
| 18.2-22 | The source | Header "Build on a trusted base with **SUSE Application Collection**". A shelf with that name slides in with a Node.js and a base container. Santa: "Take Node.js from a source I trust." A dashed line runs from the shelf to `gift-tracker`; a Node.js copy travels up and replaces the old base. The persimmon clears. |
| 22.6-31.2 | The checkmark report | Everything else dims behind the "verify: SUSE Application Collection" panel from the first film (scene 9): a progress bar, then four rows with green checks (Provenance: SLSA Level 3 · built by SUSE; SBOM: SPDX · CycloneDX; Scans: CVE · antivirus; OpenVEX with a CISA KEV pill: which findings matter) and a green strip "Signed with sigstore: unchanged since signing". Santa: "I only trust" / "what I can verify." |
| 31.7-38.4 | Check again | A second sweep; the sleigh, tiles and lines turn green. Santa: "Check again." / "All clear. Ready for the big night." |
| 38.8-51 | End card | "Ready for the big night." Subline "Build on a trusted base." Mono "SUSE Application Collection". Santa headshot. The lighted tree from the Liz films stands on the right: it fades in, then its lights come on one by one and the star glows. No link or QR yet. |

## Look and feel

Same as `../santa-suse-observability/` and `../CLAUDE.md`: dark pine, SUSE and SUSE Mono, typewriter header and bubbles, snow flurry, SUSE logo top right. The sleigh and parts are flat inline SVG in the palette. Generator: `concepts/build/build_santa.py` writes `index.html` (do not hand-edit).

## Open questions

1. Wording: is "base container" the right on-screen term, and "Node.js" the right name in the Collection? (Picked for now, to iterate.)
1b. Naming Node2Shell (real, recent): requester approval needed; fallback "Giftleak" (fictional).
2. End-card subline "Build on a trusted base." (picked for now.) Link and QR code for the end card: none yet.
3. Does the VEX line need softer wording on a small screen? (It is the longest line.)
4. Music: none (silent until a brand-library track is supplied; never commit it). Voiceover: no.
5. UI-like text (base and shelf labels 26 px) is under the 28 px type floor; may matter on phones.

## Notes

### Version log
- v1 (2026-12-03): first cut built. `mise run check` passes (0 errors, contrast 199/199; warnings: structure, film_silent, type floor for the 26 px labels). HD render requested.
- v2 (2026-12-03): requester asked for more of Santa's sleigh with the parts on different sides, joined by straight and diagonal dashed lines (was: a row of parts under the sleigh). Sleigh redrawn (sack with a tie, scrolled back, curled runners); stacks placed around it; the properties card is centred and everything else dims behind it. Previous layout kept in the scratchpad as `build_santa_ac_v1.py`. Check passes; render requested.
- v3 (2026-12-03): story rethought: it was unclear where the bases come from. Now Santa has a problem: `gift-tracker` (on Node.js) shows "Node2Shell" in a pre-flight check, its source is unknown, and he takes a Node.js from a SUSE Application Collection shelf (drawn as the visible source) instead; a second check turns everything green. nginx dropped. `telemetry` moved to the lower right, the shelf is bottom left. 47.5 s. Check passes (0 errors, contrast 291/291). Previous layouts kept in the scratchpad (`build_santa_ac_v1.py`, `build_santa_ac_v2.py`).
- v4 (2026-12-03): Santa's line at the problem is now "gift-tracker has the Node2Shell vulnerability." (was "Wait. gift-tracker has a Node2Shell.").
- v5 (2026-12-03): the Node2Shell line now wraps over two lines ("gift-tracker has the / Node2Shell vulnerability."): explicit line break, 36 px, bubble 468 px wide so it stays clear of the parts at x 590.
- v6 (2026-12-03): the three-line card (rebuilt, scanned daily, VEX) is replaced by the "checkmark report" from the first film (scene 9 verify panel, copied verbatim, shifted 100 px left) and Santa says "I only trust / what I can verify." Everything after moves 3.5 s later; film is 51 s (end card holds 12.2 s). Check passes (contrast 295/295).
- v7 (2026-12-03): the lighted tree (same tree, mint and white string lights and star as the Liz films, ids prefixed `x`) added on the right of the end card; lights come on from 1.2 s after the card starts, 0.22 s apart, then twinkle; the star glows after the last light. No gifts (only the tree was asked for). Check passes.
- v8 (2026-12-03): the three gifts from the Liz films (same positions and colours) arrive under the tree once the lights are on (4.8 s, 5.2 s, 5.6 s after the end card starts). Check passes.
- v9 (2026-12-03): a snowy floor (white at 9% opacity, a gentle drift across the full width, top edge about y 1008) fades in under the tree and gifts so they stand on something. The Liz films have no floor; this one is new and uses the same white-on-pine treatment as the intro landscape. Check passes.
- v10 (2026-12-03): no change to the film. The generator now takes Santa, sleigh, verify panel, tree, gifts and floor from `shared/lib/svg/*.svg` and snow and landscape from `shared/lib/suse_parts`. Snapshots at 8 times match the previous build (at most 1 colour level of anti-aliasing difference). Star ids are now `xstar` / `xstar-glow`.
- v11 (2026-12-04): new story, v1 (sleigh, gift-tracker, Node2Shell) frozen in `concepts/v1-sleigh-gift-tracker/`. Mrs. Santa is baking cookies and finds an unlabeled "secret spice" jar (persimmon, "source unknown"); Santa (left column) and Mrs. Santa (at the counter) speak in bubbles; the spice comes from the SUSE Application Collection pantry; the checkmark report becomes an "ingredient label" in plain language (Who made it? Built by SUSE · SLSA Level 3 / What's in it? Ingredient list · SPDX · CycloneDX / Anything nasty? Scanned: CVE · antivirus / Does it matter? Only real risks · OpenVEX · CISA KEV / Not tampered with: signed with sigstore; same requester-supplied claims, not independently verified); "Check again." turns all jars green; end card with tree, lights, gifts, floor, a plate of cookies and both characters. 50 s (story 36.9, end card 12.7). No Node2Shell, no CVE, no dates, no Europe. New shared art: mrs-santa, jar, counter, plate.
- v12 (2026-12-04): the plate of cookies is removed from the end card; the end card is shorter (10.5 s, was 12.7 s) and the story is spaced out by 2.6 s (longer pauses between beats, same copy and typing speed). Film length unchanged (50 s).
- v13 (2026-12-16): background music added: `assets/531_full_cinnamon-chocolate_0124.wav` (supplied by the requester; 125 s, mean -13.5 dB, peak 0 dB), played from its start for the 50 s film at volume 0.6, 1.5 s fade in, 4 s fade out. Silent otherwise (no voiceover yet). Git-ignored (brand-library music is not committed).
- v14 (2026-12-16): the one-line "Check again." bubble (Mrs. Santa) is re-aligned: its tail sat at the bottom edge; the bubble now sits 24 px lower and the tail is vertically centred, pointing at her head like the two-line bubble.
