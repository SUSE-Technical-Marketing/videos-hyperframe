---
message: "I built a sovereign platform out of SUSE products, and every layer can be verified: who built it, where it runs, what it is made of."   # DRAFT, first person (Sue)
destination: ""   # TO CONFIRM: LinkedIn feed / booth screen / keynote / SUSE website
aspect: "16:9"
length: 180        # seconds, DRAFT (architecture walk-through, hook + layers + recap + end card)
voiceover: no      # TO CONFIRM. Silent first, voiceover later, same method as the Application Collection film (see ../CLAUDE.md)
---

# Sue's sovereign architecture (follow-up to "SUSE Application Collection")

Type: **explainer / architecture walk-through**. Same house style, same persona, same silent-first workflow as `../suse-application-collection/`. No marketing numbers.

## Why this video

The first film ("Truly sovereign delivery") ends with Sue closing her day: she trusts the *supply* of containers and Helm charts. This film answers the next question her CISO will ask: **"What does the whole platform look like, and is it all sovereign?"** Sue shows the architecture she built, layer by layer, with SUSE products.

Open questions for the requester are in the last section. Nothing below is a claim until the requester has confirmed it.

## Source material

### Requester-supplied (2026-12-01). Requester-supplied, not independently verified.
1. Follow-up to the Application Collection film; Sue explains "the whole sovereign architecture she created using SUSE products"; same style.

### Carried over from the first film (already agreed, same wording)
- Persona: **Sue, platform engineer at a large European insurer** (fictional; the insurer is never named). First person. Bookends: she walks into the office on Monday morning and out again at 17:30 (the first film's circle).
- Framing: **"Truly sovereign delivery"**. "Sovereign" is the requester's framing: show what it is made of (who, where, what, how); do not define it legally.
- Application Collection claims (requester-supplied): rebuilt when upstream or a Linux library updates; daily vulnerability scans; VEX statements for unexploitable CVEs; trusted, hardened containers with full pipeline transparency; built in Europe, on European servers, by a European team; built on SUSE Linux Enterprise.
- SUSE Security Admission Controller wording (from the first film): "Checks every pod at the door", "Privileged and hostPath pods are rejected before they ever run", "Install and manage policies from SUSE Rancher Prime". It can reject unsigned images (do not say it comes preconfigured to trust the Collection).
- Common Criteria: only as "built with the tools of our Common Criteria EAL4+ certified OS"; the certification belongs to the operating system, never to containers or charts.

### Proposed architecture, one layer per scene (DRAFT, needs requester confirmation)
Product names are written exactly as in `../CLAUDE.md`. Each layer says only what the first film or public SUSE material already supports; anything beyond that is an open question.

| # | Layer (Sue's words) | SUSE product | What the scene shows | Status |
|---|---|---|---|---|
| 1 | Where my software comes from | SUSE Application Collection | Recap of film 1 in one beat: signed, scanned, rebuilt images and charts | Supported (film 1) |
| 2 | What it runs on | SUSE Linux Enterprise | The operating system under every node, the same base as the images | Supported (film 1) |
| 3 | How I run many clusters | SUSE Rancher Prime | One place that manages and rolls out to every cluster | Supported (film 1: "rolls it out to every cluster") |
| 4 | What gets in | SUSE Security Admission Controller | The gate: signed, non-privileged pods pass, the rest are rejected | Supported (film 1) |
| 5 | What I watch while it runs | SUSE Security Runtime Enforcer, SUSE Security Vulnerability Scanner | The workload is observed and enforced at run time; scanned for known CVEs | TO CONFIRM wording with requester |
| 6 | Where the AI runs | SUSE AI Factory | Optional: the same sovereign base for AI workloads | TO CONFIRM that it belongs in this film |

Third-party technology (Kubernetes, sigstore, cosign, Kubewarden, containerd and so on) is named in text only and never presented as a SUSE product.

## Storyline (DRAFT, words first; no picture work until the copy is approved)

1. **Hook, Monday again (0-12 s).** Sue's office, a new Monday. The CISO's answer: "Good. Now show me the whole picture." Header, one line: "Now the whole picture".
2. **The picture, empty (12-24 s).** A blank diagram: the sovereign stack as horizontal layers, built up scene by scene. Sue draws the first block.
3. **Layers 1 to 4 (24-96 s, about 18 s each).** One idea per scene (table above). Each layer lands on the diagram and stays; the diagram is the persistent visual, so the viewer ends up with the whole architecture on screen.
4. **Layer 5 (96-114 s).** Run time: watch and enforce (only if confirmed).
5. **The whole picture (114-140 s).** Camera pulls back; every layer lit; one question per layer answered by the same four words as film 1: who builds it, where, on what, how.
6. **Sue and the CISO (140-158 s).** The reply mail, short, mirroring film 1's mail ("Re:"). Dateline "Monday, 17:30".
7. **End card (158-180 s).** White title, mint subline, `SUSE Mono` link(s), QR code(s). Hold at least 12 s.

Pacing: 12 to 18 s per scene, about 140 words a minute if voiced. Voice map: Sue in the hook, the reply and the end card; a neutral narrator for the layers (same as film 1).

## Look and feel

Same as film 1 and `../CLAUDE.md`: 1920x1080, 30 fps, dark pine, SUSE and SUSE Mono, typewriter chapter headers, bullets only in cards, persimmon only for the threat (the thing that gets rejected), flat inline SVG. Reuse from film 1, copying the markup instead of redrawing: Sue's headshot (with the "Sue" label), the bubble card, the scene-1 office, the gate/shield from scene 11, the mail card.

New visual: **the layered architecture diagram** (stack of rounded bars in `--pine2`/`--jungle2`, product names in full inside, one bar highlighted at a time with a mint outline). No product screenshots, no logos of other vendors, no EU flag or emblem, Europe only as an abstract outline.

Music: SUSE brand-library track as in film 1 (licensed for SUSE use; never commit it, add an ignore rule the moment it lands in `assets/`). Silent until the requester supplies a track.

## Guardrails (inherited)

- Claim only what is in this brief; requester-supplied statements are copied exactly and noted "not independently verified".
- No compliance or certification claims (GDPR, NIS2, DORA, EUCS, CRA and so on), nothing about jurisdiction or data residency of customers' data, no competitor names, no counts or percentages.
- "Built in Europe, on European servers, by a European team", nothing more specific.
- No credentials, customer data or personal data in compositions or transcripts.

## Open questions for the requester

1. **Destination and length:** where does it play (LinkedIn, booth, keynote)? 180 s is the draft; shorter for social?
2. **Scope of the stack:** are the six layers right? Which SUSE products are in Sue's architecture (for example SUSE Linux Micro for nodes, SUSE Storage, SUSE Observability, SUSE Virtualization)? Please give the exact product names and one sentence each; only products named here get drawn.
3. **Runtime and scanning wording:** the exact sentence for SUSE Security Runtime Enforcer and SUSE Security Vulnerability Scanner.
4. **AI Factory:** include it as layer 6, link to the AI Factory film at the end, or leave it out?
5. **Sovereignty angle for the platform layers:** which of "who, where, on what, how" apply to Rancher Prime and the security products? Requester wording needed; film 1's built-in-Europe claim is about the Application Collection only.
6. **Links and QR codes** for the end card (one per link, with captions).
7. **Voiceover:** yes or no, and whose voice.
8. **Continuity:** should it start right after the 17:30 closing beat of film 1 (next Monday), or stand alone for viewers who have not seen film 1?

## Notes

### Version log
- v0 (2026-12-01): project created with `mise run new`; brief drafted from the film 1 material and the follow-up request. Nothing built yet. Waiting for answers to the open questions and approval of the copy before any picture work.
