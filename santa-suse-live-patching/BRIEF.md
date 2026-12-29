---
message: "Santa's sleigh gets a critical kernel fix in flight, without a reboot: SUSE Linux Enterprise Live Patching."
destination: "Santa series (LinkedIn feed and internal), standalone short in the series"
aspect: "16:9"
length: 42          # seconds
voiceover: no      # not yet; Santa's lines are typed speech bubbles
---

# santa-suse-live-patching

## Source material
Public SUSE pages, read 2026-12-16 (requester asked to double-check the docs):
- https://www.suse.com/products/live-patching/ ("no reboots, no restarts", "zero-downtime operations", "ensure the kernel never stops", "Apply critical updates to every kernel and key userspace libraries at runtime", signed RPMs for tools like zypper, 13 months of support per patch chain)
- https://www.suse.com/products/live-patching/features/ ("without interrupting your running applications")
- https://documentation.suse.com/sles/15-SP7/html/SLES-all/cha-klp.html (Kernel Live Patching: "without rebooting"; scope "level 7+ vulnerabilities and bug fixes related to system stability or data corruption"; some fixes still need a restart; regular kernel updates need a reboot)

The film claims only: a critical kernel fix is applied without a reboot and without interrupting the running system. It does not mention CVSS levels, the 13-month support period, user-space libraries, architectures, or whether Live Patching is included in or sold separately from SUSE Linux Enterprise Server (the product page and the SLES guide disagree on that: open point for the requester). "We can't land now" and the flying sleigh are the film's metaphor; the pages do not mention flight. Not independently verified beyond reading those pages.

## Series rules
Santa only (no Liz, no Mrs. Santa), Santa headshot with typed speech bubbles in the left column, no countdown or dates, no regions or place names. Colour: green means healthy, persimmon means attention; only "SUSE Linux Enterprise" is persimmon in the header (not "Live Patching"; requester's choice).

## Story (approved with changes 2026-12-16)
1. Header "The big night, high above the clouds...". The sleigh (pulled by Rudolph, Santa on board) flies over the passing snowy landscape (the same backdrop as the Observability film). Santa: "Smooth flight tonight." A panel shows Kernel and Sleigh.
2. The Kernel row turns persimmon, "critical fix available" (requester's wording). Santa: "A critical kernel fix. And we can't land now."
3. Header "Fix the kernel while it runs with SUSE Linux Enterprise Live Patching" (SUSE Linux Enterprise in persimmon). Santa: "A reboot? Not in the middle of the night."
4. A patch packet flies from the panel to the sleigh; the Kernel row turns green, "patched"; the sleigh keeps flying (the Sleigh row stays "flying") and gives a small happy wobble. Santa: "Patched. And we're still flying."
5. Santa: "All set. On to the next chimney." End card: "Fixed without a reboot." / "Critical kernel fixes, no reboot." / SUSE Linux Enterprise Live Patching, with tree, gifts, snowy ground and Santa.

## Notes
Generator: `concepts/build/build_santa.py` (writes `index.html`; never hand-edit it). Silent for now; music to be added by the requester (git-ignore it).

## Version log
- v0 (2026-12-16): project created; first full build (42 s, silent) from the approved scene list with the requested changes: snowy landscape backdrop, "critical fix available", only "SUSE Linux Enterprise" in persimmon. End card with Santa only (Rudolph is in the sleigh scene). Check passes; HD render made.
- v1 (2026-12-17): the side view of the sleigh looked wonky, so the film is now a first-person cockpit view: the snowy landscape slides past beneath the windshield (three times faster than before, with a gentle sway) and the dashboard sits in front: a route map with a moving sleigh marker, a "sleigh status" display (Kernel and Sleigh rows, a progress bar while the fix applies), a master lamp, a gauge, two knobs (one turns when the patch lands), indicator lamps, switches, buttons, a slider and a string of twinkling lights along the lip. The sleigh, Rudolph and the packet are gone; Santa's lines, the header and the end card are unchanged. The fix is shown as a progress bar filling on the Kernel row, then "patched" (the sleigh keeps flying: the Sleigh row and the map marker never stop). The old version is kept in the session scratchpad only, not in the repo.
- v2 (2026-12-17): fancier dashboard (cockpit frame, candy-cane lip, star hood ornament with glow, holly, three-zone gauge, screws and glare on the displays, map landmarks, stitching). Santa's lines rewritten: "Smooth flight tonight. Cocoa in hand." / "A critical kernel fix? Now? Mid-flight?" / "I can't reboot while I'm flying. But I can live-patch!" / "Patched. And I didn't spill a drop of cocoa." / "On to the next chimney."
- v3 (2026-12-17): now the last film of the series (the night of delivery). The dashboard slider is replaced by a "presents on board" counter that counts down from 12,000,000 to about 3.4 million over the flight and never pauses, also not while the patch applies. The number is decoration, not a claim.
- v4 (2026-12-17): background music `544_full_christmas-presents_0150.wav` (volume 0.46, fade in 1.5 s, fade out 4 s; git-ignored). The presents counter now starts at 2,400,000,000 and ends near 670 million (decoration, not a claim).
- v5 (2026-12-17): end card title changed from "Fixed without a reboot." to "Production fixes. / Applied in-flight." (requester's wording); the subline "Critical kernel fixes, no reboot." stays so the no-reboot claim is still on screen.
- v6 (2026-12-17): end card title is now "Fixed in-flight / No landing required" (requester's choice); subline "Critical kernel fixes, no reboot." unchanged.
