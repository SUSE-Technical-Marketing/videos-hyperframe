---
message: "Sue leaves for the holidays. Her team has Liz next to them, and the decisions stay with people."   # DRAFT
destination: ""   # TO CONFIRM
aspect: "16:9"
length: 50         # seconds, DRAFT
voiceover: no
---

# Sue's last day before the holidays (sequel, in miniature)

Type: **seasonal story**, Sue persona from the Application Collection film, text only. Idea 4 of four Liz Christmas films. Closes the circle of film 1 with a wink: the same office, the same walk out, now with a Christmas tree in the window.

## Idea

It is the last working day before the break. Sue is about to leave. Her colleague who is on call this week asks Liz a question in SUSE Rancher Prime; Liz answers, proposes a fix and **asks before changing anything**, the colleague approves. Sue leaves the office, the lights go off, the tree lights stay on.

**Reframe vs the first brainstorm:** the earlier title line "Liz is on shift" would imply Liz works alone while people are away. The sources say the opposite: Liz asks for confirmation before any change and is "designed to extend human knowledge, not replace it". So this film shows Liz helping a person who is on call, not covering for an absent one. The end line is about Sue's confidence in her team, not an unattended system.

## Source material

### Requester-supplied (2026-12-02). Requester-supplied, not independently verified.
1. A short Christmas-themed video, shorter than our other films, about SUSE's AI agent **Liz**. This is one of four sibling ideas (nice list, twelve days, Sue's holiday handover, out-of-office); each is its own project so they can be made, timed and published separately.
2. Sources for Liz: the public documentation page "Meet Liz: The Rancher AI Assistant" (documentation.suse.com/cloudnative/rancher-ai/1.1.0/en/introduction.html) and an internal slide deck ("Rancher Prime AI Assistant - CF", Google Slides).

### What Liz is, from the public documentation (Rancher AI 1.1.0). Public; not independently verified.
- Page title "Meet Liz: The Rancher AI Assistant". Liz is "a context-aware AI agent integrated into the SUSE Rancher Prime environment", available as an extension, living in the user's workspace to give real-time guidance.
- It is built to understand the live state of clusters, namespaces and workloads (not generic chat).
- Parts: the **AI Agent** (bridge between the LLM and the tools; routes requests, enforces guardrails, turns technical data into readable answers), **Rancher MCP** (talks to the Rancher API through the Model Context Protocol), and the **Rancher Assistant UI Extension** (Liz appears behind error messages and status badges, not only in a chat window).
- "Flexible Model Sovereignty": choose the LLM. Local or air-gapped via Ollama ("for maximum data privacy"), or OpenAI, Google Gemini, AWS Bedrock (the sidebar also lists a generic provider).
- Stated purposes: close the skills gap, speed up resolution (ask for a namespace summary or an explanation of a failure instead of reading logs), proactive awareness. Example prompts on the page: "Which deployments are currently unhealthy?" and "Summarize the health of this cluster."
- Tone guardrail from the page itself: Liz is "designed to extend human knowledge, not replace it", and users should verify AI recommendations and follow their organisation's security practices before applying fixes.
- Admin how-tos (sidebar titles): bring your own MCP server, multiple agents with a model per agent, RBAC, read-only mode, air-gap installation, persisted conversations. User how-tos: context awareness, user confirmation, managing conversations, manual agent selection.

### From the internal deck. Internal, not independently verified; NOT public until the requester confirms.
- The deck titles the assistant "SUSE Rancher Prime: AI Assistant Liz(ard)": the name is a lizard pun. No visual identity for Liz is given.
- Safe-looking statements that match the public docs: Liz is an agent and head of a crew of agents; Liz is context-aware and sits behind Rancher status badges and error messages; **user confirmation is required before any change** (modify or create); Liz inherits the user's permissions and the permission is not shared with the LLM; each agent can use its own model; local or air-gapped LLMs are possible.
- Deck statements that must NOT be used on screen without requester sign-off: benchmark and token numbers, pricing ("no additional cost"), timelines and roadmap items, anything marked "Futur", "Beta" or "New", the A2A, autonomous and self-healing slides (they describe future ideas: Liz acting without a human), competitor or press-incident slides, and the line "Confidential and under embargo until November 10, 2026" (the date has passed, but ask whether the content is now public).

### Added 2026-12-02: three SUSE blog posts and the Rancher CLI repository (public; not independently verified)
- **Naming.** Only the March 2026 post ("SUSE Rancher Prime Assistant is now an Entire SRE Crew", 24 March 2026) uses "Liz": "SUSE Rancher Prime's AI Assistant, Liz", now a multi-agent crew. The two November 2026 posts (both "Last updated 16 November 2026") say "SUSE Rancher Prime AI Agent Crew" and never mention Liz. **Open: is "Liz" still the public name?** Until confirmed, on-screen copy should say "Liz" only as the character and name the product "SUSE Rancher Prime".
- **The crew (available).** A supervisor routes each request to specialist agents; the March post lists five (Security, Observability, Rancher Platform Management, SUSE Linux Enterprise, Application Collection), the November posts speak of specialists for observability, security, Linux, provisioning, fleet, applications and platform management. Stated as available to SUSE Rancher Prime customers; "the AI Agent Crew in SUSE Rancher Prime is generally available" (November post). Each agent can be enabled or disabled in Global Settings in the Rancher UI. Each specialist can run its own model; external MCP servers can be connected (OAuth2; Atlassian and GitHub are the posts' examples); organisations can add custom agents (no status label).
- **Approval (available, safest line).** "The generally available AI Agent Crew already asks for approval before it acts" and "a person approves every action" (November post).
- **Sovereignty wording (November post).** Local small models on vLLM or Ollama for routine work and a frontier model for hard problems; the post says this works "including sovereign and air-gapped data centers" and that prompts and infrastructure state "stay inside the corporate network" when local inference is used. Say "can" and "when you run the model locally"; never "always".
- **Rancher CLI (beta, experimental).** `github.com/rancher/rancher-cli`: "An AI-native command-line tool for operating Rancher Manager", a rewrite of the legacy CLI so a coding agent in a terminal can operate Rancher; copyright SUSE, Apache 2.0, requires Rancher 2.14 or later. The repository README says it is "experimental"; the November posts say "AI-first Rancher CLI ... in public beta". Safety model (README): write commands need `--dry-run` first and then `--apply`; destructive ones also need `--yes`. The posts add a mandatory server-side dry run that returns a diff, and "nothing gets applied until an engineer reviews that diff and confirms it". Neither the README nor the posts say the CLI is "Liz": treat it as a separate beta tool in the same family. **Requester understanding (2026-12-02, not verified in the sources):** the Rancher CLI lets any LLM from outside Rancher interface directly with Rancher and use the crew of agents. The repository README only says a coding agent in a terminal can operate Rancher through the CLI, and does not mention the crew. Show it only in wording the requester confirms with the product team; the safe line is "bring your own LLM to Rancher (beta)", not "bring your own LLM to the crew". Any on-screen mention must carry **"beta"**.
- **Do not use:** the "up to 67%" token figure (a vendor benchmark, only valid with its qualifier), "up to 80% of production issues", counts of libraries or performance multipliers, the Service Health Dashboard (tech preview), the SUSE Virtualization MCP server (status unclear), anything marked beta or tech preview as if it were generally available. Do not name or show the third-party coding agents the README and posts mention.

### Guardrails for every Liz film
- Liz never changes anything without the user approving. Show the approval step (user confirmation) whenever Liz suggests a fix. No autonomous remediation, no deletion by Liz, no "AI runs the platform".
- Liz extends the engineer; it does not replace Sue. Sue (or a colleague) stays the decision maker on screen.
- No marketing numbers (token savings, MTTR figures, counts), no pricing, no roadmap, no competitor or other-vendor names. Third-party technology (Ollama, OpenAI, Gemini, AWS Bedrock, MCP) is named in text only, never as a SUSE product, and never as logos.
- Product names exactly: SUSE Rancher Prime, Liz (in full: "Liz, the Rancher AI Assistant", wording to confirm). Other SUSE products only if named by the requester.
- Seasonal, not religious: tree, snow, string lights, gifts, stars, a scarf. No Santa, no sleigh and no reindeer likenesses of real characters unless the requester asks; "nice list" style gags are fine as a generic wink.
- No credentials, customer data or personal data in compositions, briefs or transcripts. Prompts shown on screen are examples from the docs or invented harmless ones.

### Carried over from the Application Collection film (agreed, same wording)
- Sue: fictional platform engineer at a large European insurer (never named), first person, headshot with the "Sue" label, same face. The office scene, the walk out, dateline style ("Monday, 17:30") and the mail card exist in `../suse-application-collection/` and should be copied, not redrawn.

### Facts this film uses
- New (2026-12-02, requester): Sue also uses the **Rancher CLI** over the holidays. It is beta/experimental, so the film labels it "beta" and shows its safety loop (`--dry-run`, review the diff, `--apply`) rather than any speed claim. README sample, reusable on screen: `rancher get clusters`, `rancher create project web --cluster c-m-abc123 --dry-run`, then `--apply` (cluster id is the README's sample, not real).
- Liz is in SUSE Rancher Prime; answers about cluster health; explains failures; user confirmation before changes (public docs). Nothing about Liz acting on its own.

## Storyline (DRAFT copy, words first)

| # | Time | Visual | On-screen copy |
|---|---|---|---|
| 1 | 0-8 s | The office from film 1, now with a tree in a window. Dateline mono. Sue walks in, headshot label. | Dateline: "Friday, 17:00" Header: "Last day before the holidays" |
| 2 | 8-16 s | Sue at her desk (headshot, bubble card), a note on a sticky: "Ask Liz first." | Bubble: "Everything is handed over. Liz is right there in Rancher." |
| 3 | 16-30 s | Right column, a colleague's chat panel (flat, no face needed): a question, Liz's short answer, the fix offered, "Approve" pressed by the colleague. | Chat: "Summarize the health of this cluster." / "All clear. One deployment is not ready." / "Approve" |
| 3b | 30-36 s | Option B (if Sue is the one acting): instead of the colleague's chat, Sue's laptop terminal card (SUSE Mono, flat) shows `rancher get clusters`, then `rancher create project web --cluster c-m-abc123 --dry-run` with a diff, then Sue types `--apply`. A mono caption: "Rancher CLI (beta)". | Terminal lines as quoted; closing line option: "From the sofa, nothing changes until I approve." |
| 4 | 36-44 s | Sue walks out as in film 1; the office windows go dark one by one, the tree lights stay on. | Closing line: "Now I can really switch off." |
| 5 | 44-50 s+ | End card, held at least 8 s. | Title: "Happy holidays." Subline: "From Sue and Liz." (TO CONFIRM wording) Link + QR (TO CONFIRM) |

Voice map if voiced: Sue in beats 1, 2 and 4, neutral for the chat.

## Open questions
0. **New:** Option A (colleague on call asks Liz) or Option B (Sue herself checks in from home with the Rancher CLI, still approving every change), or both in one film? B fits your note best; it makes Sue the actor and keeps the approval rule on screen. If both, the film runs about 55 s.
1. Is the "on-call colleague" reframe right, or should Sue herself ask Liz in the last minute before leaving?
2. Is "Now I can really switch off." acceptable? It says Sue trusts her team and tools, not that the system runs itself.
3. Should it open directly after film 1's closing beat (same Monday, 17:30 turning into Friday), or stand alone?
- **Exact on-screen name:** "Liz", "Liz, the Rancher AI Assistant", or "SUSE Rancher Prime AI Assistant"? Is the stacked product logo file available?
- **Is the internal deck content public now?** It carries an embargo line dated 10 November 2026. Which of the deck's statements may be used?
- **Destination:** LinkedIn or other social, customer greeting, internal? Sets tone and whether a link and QR code are needed.
- **Music:** supply a track from the brand library, or silent?
- **Voiceover:** none (text only) or a voice? Silent-first like the earlier films.
- **Link and QR for the end card:** which page (for example the Rancher AI documentation or a product page)?

## Look and feel

House style from `../CLAUDE.md`: 1920x1080, 30 fps, dark pine, SUSE and SUSE Mono, sentence case, no emoji, bullets only in cards, flat inline SVG, calm motion (fade up 0.6 s, exits 0.5 s), end card with white title, mint subline, mono link and a white QR code.

Christmas layer, inside the palette (no new colours): a stylised tree in `--jungle` / `--jungle2` with string lights in `--mint` and white, snow as small white dots drifting down (procedural, a pure function of t), gifts as rounded rectangles in `--pine2`/`--jungle` with mint ribbons, a star in `--mint`. Persimmon stays reserved for "attention" (the item that needs a person). The persistent logo is the stacked SUSE Rancher Prime logo if the requester supplies the file, otherwise the horizontal SUSE logo from `shared/brand/logos/`; never redrawn.

Liz's look (decided 2026-12-02): the requester supplied two logo files, copied into `assets/logos/` and kept in `shared/brand/logos/`: `liz-icon.svg` (a flat green chameleon with a pine outline, 24x24 viewBox) and `liz-extension-icon.svg` (the same chameleon in a mint chat bubble, the icon of the Rancher Assistant extension). Use them as supplied, never redrawn or recoloured. The bubble version is Liz's "avatar" next to chat lines; the bare chameleon works as a small mark. The pine outline disappears on the pine background, which is fine for the chameleon, and the bubble has its own light fill. Do not confuse it with the SUSE logo's chameleon: the SUSE logo stays in the corner, Liz appears inside the scene.

Music: a calm seasonal bed from the SUSE brand library only if the requester supplies it (licensed for SUSE use, never committed; add the ignore rule as soon as it lands in `assets/`). Silent otherwise. Free catalogues that add content claims are not used.

## Version log
- v2 (2026-12-02): Liz logos added (`assets/logos/liz-icon.svg`, `liz-extension-icon.svg`); look decided. Requester's understanding of the Rancher CLI (any outside LLM can use the crew) recorded as unverified.
- v1 (2026-12-02): requester added the Rancher CLI as something Sue uses over the holidays. Added option B (terminal beat, labelled beta, dry-run then apply). Added the blog findings to the shared sources. Length now 50 s (55 s with both options).
- v0 (2026-12-02): project created with `mise run new`; brief drafted from the Liz docs, the deck and film 1. Reframed "Liz is on shift" into "Liz next to the on-call colleague" so the film matches the user-confirmation guardrail. Nothing built.
