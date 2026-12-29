---
message: "Santa checks his reindeer before the big night: SUSE Multi Linux Manager shows what is pending and patches it all."
destination: "Santa series (LinkedIn feed and internal), standalone short in the series"
aspect: "16:9"
length: 46          # seconds
voiceover: no      # not yet; Santa's lines are typed speech bubbles
---

# santa-suse-multi-linux-manager

## Source material
Requester's direction only (no product documentation supplied yet). The film claims only: SUSE Multi Linux Manager shows which systems are pending a patch and which are patched, in one place, and patches the pending ones with one click. Nothing else is claimed: no distributions or vendors named, no compliance, scheduling or inventory features, no numbers. Requester-supplied direction, not independently verified.

## Series rules
Santa only (no Liz, no Mrs. Santa), Santa headshot with typed speech bubbles in the left column, no countdown or dates on screen, no regions or place names, bullets none. The reindeer are headshots in the same style as Santa (`shared/lib/svg/reindeer.svg`, new). Green means healthy, persimmon means attention.

## Story (approved 2026-12-16)
1. Santa: "Reindeer check before the big night." Eight reindeer appear (Rudolph, Dasher, Dancer, Blitzen, Comet, Cupid, Prancer, Vixen).
2. Something is off: Rudolph's nose flickers persimmon instead of glowing green; Dasher's head dips as if limping; Dancer stumbles; Blitzen yawns. Santa: "Wait. Rudolph's nose is the wrong colour." / "Who else needs a patch?"
3. Header "See and patch every system with SUSE Multi Linux Manager". A console lists every reindeer as pending (persimmon) or patched (green): six pending, two patched; Comet and Cupid look fine but are pending too. Santa: "Some are pending, even the ones that look fine."
4. Santa: "Patch them all." A pointer clicks "Patch"; the pending rows turn to patched one by one, and Rudolph's nose, Dasher, Dancer and Blitzen recover as their row is patched. The counter changes from "6 pending" to "all patched".
5. Santa: "All patched. Ready for the big night." End card: "Patched before the big night." / "See what's pending. Patch it all." / SUSE Multi Linux Manager, with tree, gifts and snowy ground.

## Notes
Generator: `concepts/build/build_santa.py` (writes `index.html`; never hand-edit it). Silent for now; music to be added by the requester, as in the other films (git-ignore it).

## Version log
- v0 (2026-12-16): project created; first full build (46 s, silent): story above, new shared art `reindeer.svg`, end card with the shared snowy floor, tree and gifts. Check passes; HD render made.
- v1 (2026-12-16): Rudolph (healthy, green nose) added as the second sign-off next to Santa on the end card (Santa first, Rudolph 0.6 s later).
- v2 (2026-12-16): background music added: `assets/531_full_twinkling-angels_0145.wav` (supplied by the requester, who named it full_twinkling-angels; 145 s, mean -12.7 dB, peak -0.1 dB), played from its start for the 46 s film at volume 0.62, 1.5 s fade in, 4 s fade out. Git-ignored (brand-library music is not committed).
- v3 (2026-12-16): colleague's feedback on Rudolph, brainstormed and approved (option A + sneeze): Rudolph's healthy nose is the classic solid red (persimmon); with a cold it flashes icy white (no yellow or blue in the palette) and he sneezes now and then (head leans back and snaps forward, a small puff of mint sparkles); once patched the nose is solid red again (also on the end card). The other reindeer have plain small dark noses. Santa's lines follow the cold story: "Wait. Rudolph's nose isn't steady." / "Is it a cold? Could the others catch it too?" / "Comet and Cupid look fine, but they're pending too." / "Patch them all." / "There's the red nose! All patched." The cold is only the joke: the film still claims only pending and patched (no mention of viruses or vulnerabilities).
