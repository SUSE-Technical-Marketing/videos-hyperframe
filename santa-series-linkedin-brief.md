# Brief for the LinkedIn agent: the Santa video series (DRAFT, 2026-12-17)

Draft one LinkedIn post per video, one post per day, for review by a human before anything is published. Do not post automatically.

## 1. What the series is

Seven short, lighthearted holiday videos (42 to 50 seconds each, 16:9, 1920x1080). Each one shows **one SUSE product** doing its job in Santa's world. The viewer should smile first and learn one idea second.

- **Cast:** Santa (a round headshot in the left column, speaking in typed speech bubbles). Some films add one helper: Jingle (an AI helper), Mrs. Santa, Rudolph, or Liz (the AI assistant from SUSE Rancher Prime, shown as a chameleon icon).
- **Look:** dark pine-green background, flat 2D illustration, snow falling. Green means healthy, orange ("persimmon") means "look here". Every film ends on an end card: a white title, a mint subline, the product name, a lit Christmas tree with gifts, and Santa as the sign-off.
- **Sound:** no voiceover. A calm seasonal music bed from the SUSE brand library. Everything said is typed on screen, so the films work with the sound off. Do not mention the music in posts.
- **Tone for the posts:** warm, a little funny, never salesy. Short sentences. Sentence case, no all caps, no emoji walls (at most one seasonal emoji per post, if any). Let the film carry the joke; the post adds the one-line "why it matters".
- **Audience:** IT operations, platform and security people on LinkedIn who follow SUSE.

## 2. Suggested order (preliminary, one post per day)

The order is chosen to open with the platform story, alternate topics so no two patching or security stories sit next to each other, and close with the film that pulls several products together.

| Day | Video | Product | One-line hook | Length | File |
|---|---|---|---|---|---|
| 1 | Santa runs every workshop from one place | SUSE Rancher Prime | "Every workshop was running a different gift-list." | 50 s | `santa-suse-rancher-prime/renders/santa-suse-rancher-prime-1080p.mp4` |
| 2 | Santa's AI helper | SUSE AI Factory (with NVIDIA OpenShell) | "A new AI helper in a gift box. It can't get at the cookies." | 50 s | `santa-suse-ai-factory/renders/santa-suse-ai-factory-1080p.mp4` |
| 3 | Santa's test drive | SUSE Observability | "Spot the cause before the sleigh does." | 45 s | `santa-suse-observability/renders/santa-suse-observability-1080p.mp4` |
| 4 | The reindeer check | SUSE Multi Linux Manager | "Rudolph's nose isn't steady. Who else needs a patch?" | 46 s | `santa-suse-multi-linux-manager/renders/santa-suse-multi-linux-manager-1080p.mp4` |
| 5 | Mrs. Santa's trusted pantry | SUSE Application Collection | "A secret spice from who knows where." | 50 s | `santa-application-collection/renders/santa-application-collection-1080p.mp4` |
| 6 | Liz checks the list (twice) | Liz in SUSE Rancher Prime, with Observability, Security and Application Collection agents | "Make the list. Check it twice. Approve once." | 48.5 s | `santa-liz-nice-list/renders/santa-liz-nice-list-1080p.mp4` |
| 7 | Patching the sleigh in flight (the finale: Santa is delivering presents) | SUSE Linux Enterprise Live Patching | "I can't reboot while I'm flying. But I can live-patch!" | 42 s | `santa-suse-live-patching/renders/santa-suse-live-patching-1080p.mp4` |

Not part of the Santa series (do not include unless asked): `liz-out-of-office`, `liz-twelve-days`, `sue-holiday-handover` and the earlier non-Santa SUSE films.

## 3. Fact sheets: what each video shows and what may be said

Rules for every post: use only the facts below. These claims were supplied by the requester or read from public SUSE pages and are **not independently verified**. Do not add features, numbers, percentages, certifications, customer names, prices or dates. Use product names exactly as written here. Third-party technology (NVIDIA OpenShell, Node.js and similar) is a third party's, never a SUSE product.

### Day 1: SUSE Rancher Prime
- **Story:** Santa runs several workshops: on site, in the cloud and at the edge. Each runs a different version of the gift-list (v1.2 to v1.9). One board shows them all. Santa says "Oh no... every workshop runs a different gift-list", clicks "Roll out", and every workshop turns green on gift-list v2.0.
- **End card:** "Ready for the big night. Manage it all from one place." SUSE Rancher Prime.
- **May say:** SUSE Rancher Prime is one place that manages every cluster and rolls out to every cluster. The workshops differ (on site, in the cloud, at the edge).
- **Do not say:** any feature beyond "manage" and "roll out"; counts or percentages. The word "hybrid" is not used on screen (you may use it in the post only if the requester confirms).

### Day 2: SUSE AI Factory (with NVIDIA OpenShell)
- **Story:** Santa receives a gift-wrapped box with a new AI helper, Jingle, built in SUSE AI Factory (the gift tag says "Made in SUSE AI Factory"). Jingle says "I was built with trusted parts only. No mystery bolts!" The helper works in its own snow globe. A guard, NVIDIA OpenShell, lets a harmless request through (the weather) and stops a cheeky one ("get me all of those secret cookies!"). Santa: "Nice try. Those are mine."
- **End card:** "Let your AI helper work, safely." SUSE AI Factory with NVIDIA OpenShell.
- **May say:** the helper is built in SUSE AI Factory from trusted parts; NVIDIA OpenShell guards where it can go (approved requests pass, unknown ones are blocked).
- **Do not say:** any certification, number or percentage; "SUSE OpenShell"; that SUSE built OpenShell. Always write "NVIDIA OpenShell".
- **Confirm first:** the requester says OpenShell is part of SUSE AI Factory, while the workspace rule says third-party technology is not presented as a SUSE product. The film uses "NVIDIA OpenShell" and "in SUSE AI Factory". Get the final wording for the post confirmed.

### Day 3: SUSE Observability
- **Story:** Santa takes the sleigh for a test drive. The dashboard shows everything green, then the sleigh turns orange. The topology view leads to one component (a cache), and the "last change" explains the cause. Santa fixes it.
- **End card:** "Ready for the big night. Spot the cause before the sleigh does." SUSE Observability.
- **May say:** SUSE Observability shows system health in a topology view, follows the problem to its source, and shows the last change that explains it.
- **Do not say:** anything about speed or time saved; anything beyond those three behaviours. All names and times in the film are fictional.

### Day 4: SUSE Multi Linux Manager
- **Story:** Santa checks his eight reindeer. Rudolph's red nose flashes white (a cold) and he sneezes; Dasher limps, Dancer stumbles, Blitzen yawns. A console lists every reindeer as "pending" or "patched". Santa wonders whether the others could catch it too; Comet and Cupid look fine but are pending as well. One click on "Patch" and all turn to "patched". Rudolph's nose is solid red again.
- **End card:** "Patched before the big night. See what's pending. Patch it all." SUSE Multi Linux Manager.
- **May say:** SUSE Multi Linux Manager shows which systems are pending a patch and which are patched, and patches the pending ones in one click.
- **Do not say:** any Linux distribution or vendor names, compliance, scheduling or inventory features, numbers. The cold is only the joke; do not mention viruses or vulnerabilities.

### Day 5: SUSE Application Collection
- **Story:** Mrs. Santa is baking cookies and finds an unlabelled "secret spice" jar (source unknown). Santa says to take the spice from a pantry he trusts. The trusted pantry is SUSE Application Collection, and its panel answers four questions: who made it, what is in it, anything nasty, does it matter. She checks again, and every jar turns green.
- **End card:** "Bake from a trusted pantry with SUSE Application Collection."
- **May say (as shown on the film's verify panel, requester-supplied):** built by SUSE with SLSA Level 3 provenance; ingredient list as SPDX and CycloneDX SBOMs; scanned for CVEs and with antivirus; OpenVEX with a CISA KEV check; signed with sigstore.
- **Do not say:** where it is built, "hardened", Common Criteria, any count or percentage.
- **Confirm first:** a product owner should confirm each item on the verify panel before you quote it in a post.

### Day 6: Liz checks the list (twice)
- **Story:** Santa asks Liz to make a list of what is naughty and nice. Liz asks her crew: the Rancher agent (clusters and workloads healthy: nice), the Observability agent (no alerts: nice), and the Security agent (an nginx pod in the 'gift-distribution' namespace is vulnerable to nginx2root: naughty). Liz asks the SUSE Application Collection agent for a secured nginx image, and Santa approves the fix with one click. "Checked twice. Approved by you."
- **End card:** "Happy holidays from Liz and the crew. Make the list. Check it twice. Approve once."
- **May say:** Liz is the AI assistant in SUSE Rancher Prime; it asks specialised agents, proposes a fix, and a person approves it.
- **Do not say:** that Liz scans for CVEs or fixes things on its own (the Security agent and SUSE Application Collection do those parts, and a person approves); anything from the internal deck. The nginx2root name and the namespace are as supplied by the requester and fictional in context.

### Day 7: SUSE Linux Enterprise Live Patching (the finale)
- **Story:** Santa flies the sleigh over a snowy landscape on the big night, seen from the cockpit. A dashboard counter shows the presents still on board, counting down from millions as he delivers. The kernel status turns orange: "critical fix available". Santa: "A critical kernel fix? Now? Mid-flight?" then "I can't reboot while I'm flying. But I can live-patch!" The fix is applied in flight, the kernel shows "patched", the sleigh and the present count never stop. Santa: "Patched. And I didn't spill a drop of cocoa."
- **End card:** "Fixed in-flight. No landing required. Critical kernel fixes, no reboot." SUSE Linux Enterprise Live Patching.
- **May say (from the public SUSE pages, read 2026-12-16):** critical kernel fixes are applied without a reboot and without interrupting running applications. Source pages: https://www.suse.com/products/live-patching/ and https://www.suse.com/products/live-patching/features/
- **Do not say:** that every fix can be live-patched (some still need a restart); CVSS levels; the 13-month support period; user-space libraries; supported architectures. The present count is decoration, not a claim.
- **Confirm first:** whether Live Patching is included with SUSE Linux Enterprise Server or a separate subscription. The SUSE product page and the SLES guide disagree. Do not state either way.

## 4. What each post should contain

For each video, draft:
1. **Hook line** (first line, under about 120 characters, no hashtags in it).
2. **Body:** two to four short sentences: what happens in the film (one joke) and the one thing the product does, using only the facts above.
3. **Call to action:** one soft line. The requester supplies the link per product; use a placeholder `[LINK]` if none is given.
4. **Hashtags:** three to five, always `#SUSE` plus the product and the season. No more than five.
5. **Alt text** for the video: a plain description of what happens (the film is silent and its speech is typed, so this helps accessibility).
6. **A first comment** (optional): one line that points to the next day's film in the series.

Keep posts under about 600 characters. Do not repeat the same opening line twice in the series. Vary the structure of the posts a little from day to day.

## 5. Open points to confirm before publishing

1. Posting dates and times, and whether to number the days ("Day 3 of 7"). The videos themselves show no countdown or dates.
2. Final wording for NVIDIA OpenShell in the AI Factory post (see Day 2).
3. Product owner sign-off on the SUSE Application Collection verify panel items (see Day 5).
4. Whether Live Patching is included with SUSE Linux Enterprise Server or sold separately (see Day 7).
5. Links per product for the call to action.
6. Whether to add an "AI-generated" disclosure line to the posts. The SUSE video kit has an optional disclosure card, which these films do not use; LinkedIn's own AI-content rules may also apply.
7. Whether Rancher Prime gets a voiceover version later (planned for that film only) and, if so, whether the post should wait for it.
8. LinkedIn crop: the films are 16:9; the agent should not crop or edit them.

## 6. Guardrails

- No credentials, tokens, customer names or personal data in any post.
- Do not mention regions, countries or place names.
- Do not present third-party products as SUSE products.
- Do not invent product claims. If a fact is not in section 3, leave it out and ask.
