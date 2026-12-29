---
message: "Spot the cause before the sleigh does: Santa's test drive in SUSE Observability."   # DRAFT
destination: ""   # TO CONFIRM: LinkedIn feed / booth screen / website
aspect: "16:9"
length: 45         # seconds, first cut
voiceover: no      # silent; talking-head bubbles are typed, as in the Sue films
---

# Santa's test drive (SUSE Observability)

Episode 4 of the December countdown series (see `../liz-out-of-office/BRIEF.md` for the Liz episodes). No "Happy holidays" yet: that belongs to the last two films (Sue out-of-office, Liz nice list).

## Source material

- Requester (2026-12-03): "Santa getting ready for the big haul and he's getting his platform in working order using SUSE." Observability as one product in a countdown series; full-screen mock of the topology view with the topology "going persimmon"; no chat or typing unless Liz is in the picture, otherwise talking heads.
- SUSE Observability documentation (public), used only for what the screen *looks like* and does:
  - Topology perspective: components as squares with a label, dashed relations with arrowheads, health shown as a coloured outline (propagated) or fill plus count badge (own violation), root-cause buttons (hide / root cause only / full root cause tree), time bar with Health and Events timelines, time travel.
  - Component detail: health pill, Monitors list with a timeline each (pod ready state, restarts for containers, OOM killed, pod waiting state), Events, Logs, Resource usage (memory).
  - https://documentation.suse.com/cloudnative/suse-observability/latest/en/use/views/k8s-topology-perspective.html
  - https://documentation.suse.com/cloudnative/suse-observability/latest/en/use/views/k8s-views.html
  - https://documentation.suse.com/cloudnative/suse-observability/latest/en/use/alerting/kubernetes-monitors.html
- Everything in the film is fictional (cluster `north-pole`, namespace `sleigh-ops`; services: `sleigh`, `autopilot`, `route-planner`, `reindeer`, `weather-feed`, `compass-gps` and their `telemetry`, `forecast-db`, `gps-relay`, `route-cache` being the cause; the config key `eviction: lru` is invented). No real names, tags or numbers. No claims about the product beyond the behaviour shown above. Third-party technology (Kubernetes) is not named on screen.

## Storyline (v3, 45 s)

| Time | Scene | On screen |
|---|---|---|
| 0-8 | Santa asks | Header "Getting ready for the big night...". Santa (left column, outside the UI) with a bubble: "Time to test-drive the sleigh." / "Are all systems operational?" The Observability window fades in on the right at 5 s. |
| 8.4-17.4 | All green, then the outage | Header "From symptom to cause in **SUSE Observability**". Santa: "All green so far." The dashboard clock runs (marker moves right). A white "Config change" bar lands on the Events row, then at 13.4 the outage shows at the top (`sleigh`) and percolates down (`autopilot`, `route-planner`) to the cause `route-cache`. Health turns persimmon from the outage start; persimmon event bars appear. Santa: "Wait. The sleigh has a problem." |
| 17.8-25 | Root cause | Santa: "Show me the cause." The cursor clicks the root-cause button; everything off the chain dims. "It all leads to one cache." |
| 25-35 | What changed | Detail card for `route-cache`: Critical, Pod ready state / Restarts for containers / Pod waiting state unhealthy, OOM killed green. Santa: "What changed?" The cursor clicks "Show last change": a two-line diff (`- eviction: lru` / `+ eviction: lur`). Santa: "A typo in the config." / "Roll it back." The line is restored ("Rolled back"), the monitors clear, the pill reads Clear, the chain returns to green from the cause upwards, Health turns green again. Santa: "Green again. Good." |
| 35.6-45 | End card | White title "Ready for the big night.", mint subline "Spot the cause before the sleigh does.", mono "SUSE Observability", Santa headshot. |

## Look and feel

House style (see `../CLAUDE.md`): 1920x1080, dark pine, SUSE and SUSE Mono, snow flurry from the Liz films. The Observability UI is **redrawn**, not screenshotted: window with the mail-card chrome, tabs, filter chips, topology, time bar. Persimmon marks only the failing chain (outline for propagated health, fill and badge for the cause); there is no second warm colour for "critical". Santa is a headshot in the Sue construction (jungle hat with white band and pompom, white beard); the Santa-at-the-desk figure and the cabin intro stay dropped.

## Open questions

1. Product wording: exact name and one or two supported sentences for SUSE Observability from the requester (the film only shows behaviour from the public docs).
2. (Resolved v12) No countdown in the series: deadlines may slip.
3. Destination, links and QR codes for the end card (none now). Music: none (silent until a brand-library track is supplied; never commit it).
4. Fix beat: Santa rolls the config back himself (no Liz, no approval step). Keep, or add a short approval?

## Notes

### Version log
- v1 (2026-12-03): first cut built. `concepts/build/build_santa.py` generates `index.html` (do not hand-edit). `mise run check` passes (contrast 244/244; only structure and connector-heuristic warnings), rendered HD 45.0 s.
- v2 (2026-12-03): topology re-themed (sleigh, autopilot, reindeer, weather-feed, route-planner, compass-gps, gift-lookup, route-cache as cause). The outage starts at the top and percolates down. The time marker moves right during the film (clock chip follows); Health grows persimmon from the outage start and green after the fix; persimmon event bars at the outage start, a green one at the fix. Note: in the product, health propagates *up* from the cause; the top-down reveal is a storytelling choice (the symptom shows at the sleigh first, the trace then leads to the cause).
- v3 (2026-12-03): new scenario: a typo in a config edit makes `route-cache` crash-loop (the memory/OOM scenario read as a leak and was dropped). Santa and his speech moved to a left column outside the window; UI simplified (4 tabs, one filter chip, 3 root-cause buttons, no Pause); one dependency fewer (`gift-lookup` removed, tree narrower); "Show last change" diff and roll-back; a white config-change bar precedes the outage on the Events row. The dashboard shows the product's `Pod ready state`, `Restarts for containers`, `Pod waiting state`, `OOM killed` monitors and the "Show last change" button from the public docs screenshots. mise check passes; type floor warning (UI mock text 22-26 px) accepted.
- v4 (2026-12-03): the config change is now a white pill "Config change 14:20" with a pointer to a white bar on the Events row (it appears at 14:20 on the dashboard clock, before the 14:22 outage start, and sits clear of the Health line and tick labels). The "Last change" panel in the card carries the same timestamp ("config edited, 14:20"). Pod waiting state stays persimmon (crash-loop back-off).
- v5 (2026-12-03): the "Config change 14:20" pill and white bar now appear only when "Show last change" is clicked (28.2 s). The pill moved into the Events row, left of the bar with an arrow pointing at it (it covers some quiet event bars, nothing else), with clear space above it. The dashboard clock starts rolling as the UI fades in (5.0 s, 14:13), so the marker moves from the first frame; the outage starts at 14:22, the fix lands at about 14:40.
- v6 (2026-12-03): Santa's line at the outage is now "Wait. The sleigh has a problem." (what the topology actually shows: the sleigh turns persimmon; "slow" cannot be seen from it).
- v7 (2026-12-03): "dry run" becomes "test drive" (Santa: "Time to test-drive the sleigh."; header "Test drive in SUSE Observability"). The film opens on a dimmed snowy landscape (three parallax hill layers with pines, scrolling left) that we travel over; it fades out as the header changes (7.6-8.8 s). The project folder is still called `santa-suse-observability`.
- v8 (2026-12-03): Santa's second opening line is "Are all systems operational?" (was "Is the platform ready?").
- v9 (2026-12-03): the two opening lines no longer wrap: the intro bubble is wider (660 px) and leaves before the window appears (bubble out at 5.3 s, dashboard in at 5.8 s, clock rolling from 5.8 s). "All green so far." moved to 7.0 s.
- v10 (2026-12-03): chapter header after the intro is "From symptom to cause in SUSE Observability" (the value shown: the sleigh turns persimmon, the topology leads to one cache, the last change explains it). "Test drive" stays in Santa's opening line.
- v11 (2026-12-03): project renamed from `santa-dry-run` to `santa-suse-observability` (the film is no longer a dry run); generator is `concepts/build/build_santa.py`; the HD render is `renders/santa-suse-observability-1080p.mp4`.
- v12 (2026-12-03): header changed from "10 days to go..." to "Getting ready for the big night..." (series has no countdowns). index.html regenerated; not re-rendered (requester will re-render).
- v13 (2026-12-16): background music added: `assets/57_full_an-xmas-spirit_0162.wav` (supplied by the requester; 162 s, mean -12.7 dB, peak 0 dB), played from its start for the 45 s film at volume 0.55, 1.5 s fade in, 4 s fade out. Silent otherwise (no voiceover). Added to the project `.gitignore` (brand-library music is not committed).
- v14 (2026-12-16): end card gets the tree with lights, the star and three gifts (shared art `tree`, `gifts`, `floor`, as in the other Santa films); the lights switch on from 1.2 s into the end card, gifts appear from 4.8 s.
- v15 (2026-12-16): background music replaced by `assets/175_full_expect-the-unexpected_0154.wav` (supplied by the requester; 155 s). The film uses the fragment 0:14 to 0:59 of the track (`data-media-start="14"`), so the 45 s film ends at about 0:59 in the audio; volume 0.7 (segment mean -15 dB), 1.5 s fade in, 4 s fade out. The previous track (`57_full_an-xmas-spirit_0162.wav`) is no longer used. Both wavs are git-ignored.
