---
message: "Twelve things Liz does for the people who run Rancher, one per day."   # DRAFT
destination: ""   # TO CONFIRM
aspect: "16:9"
length: 55         # seconds, DRAFT
voiceover: no
---

# Twelve days of Liz

Type: **seasonal countdown / feature tour**, text only, fast. Idea 2 of four Liz Christmas films. Could also be cut into 12 social posts.

## Idea

"On the first day of Christmas, Liz gave to me..." Twelve short beats, each one real Liz feature as a gift appearing under a growing tree. About 4 s per day: a gift box lands, opens, and a one-line card shows the feature. By day 12 the tree stands in a pile of gifts. Pure list, no story, high rhythm; the day number is a `SUSE Mono` label.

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

## Candidate gifts (only features from the sources; the requester picks the twelve)

| Day | Gift (draft on-screen line) | Source | Status |
|---|---|---|---|
| 1 | "A chat that knows where you are" (context awareness) | public docs | OK |
| 2 | "Help right behind the error message" (status badges, error messages) | public docs | OK |
| 3 | "A summary of your cluster's health" | public docs | OK |
| 4 | "A list of unhealthy deployments" | public docs | OK |
| 5 | "A question asked before any change" (user confirmation) | public docs + deck | OK |
| 6 | "Your own permissions, not an admin's" (inherits the user's permissions) | deck | CONFIRM public |
| 7 | "A read-only mode" (Rancher MCP read-only) | public docs how-to | OK |
| 8 | "Your choice of model" (Ollama, OpenAI, Gemini, AWS Bedrock) | public docs | OK, third-party named in text only |
| 9 | "A model that stays in the building" (local, air-gapped via Ollama) | public docs | OK, wording "maximum data privacy" is the docs' |
| 10 | "Your own tools, plugged in" (bring your own MCP server) | public docs how-to | OK |
| 11 | "A different model per agent" (multiple agents) | public docs how-to | OK |
| 12 | "Conversations that stay" (persisted conversations) | public docs how-to | OK |

**Additional candidates after the blog posts (2026-12-02), all stated as available unless marked:**

| Gift (draft line) | Source | Status |
|---|---|---|
| "A whole crew of specialists" (supervisor plus Security, Observability, Linux ... agents) | March and November posts | OK; wording on agent list to confirm |
| "A switch for every agent" (enable or disable in Global Settings) | March post | OK |
| "Approval before it acts" (a person approves every action) | November post | OK, replaces day 5 wording |
| "Local models for routine work" (vLLM, Ollama; sensitive data can stay in the network) | November post | OK with "can" |
| "Your own tools through MCP" (OAuth2) | posts | OK (public docs agree) |
| "A command line for coding agents" (Rancher CLI, dry run then apply) | repo README and posts | **BETA, label it**; optional, drop if all twelve must be generally available |

Do not use (see Guardrails): token and speed numbers, pricing, roadmap, A2A, autonomous items.

## Storyline (DRAFT copy, words first)

| # | Time | Visual | On-screen copy |
|---|---|---|---|
| 1 | 0-5 s | Snow, a bare tree, Liz's mark. | Header: "Twelve days of Liz" |
| 2 | 5-53 s | Twelve beats, 4 s each: day label (mono, mint), a gift lands under the tree, a card shows the line. The tree gets a light per day; the lights are the progress bar. Retiming: a calm repeating cadence (drop 0.6 s, hold 3 s, exit 0.4 s). | Per table, one line each, max five words after the label |
| 3 | 53-55 s+ | The lit tree, the pile of gifts. End card, held at least 8 s. | "Happy holidays." / "Ask Liz in SUSE Rancher Prime." Link + QR (TO CONFIRM) |

If the pace feels hurried for reading (house rule: the viewer has to read), cut to eight days or run 5 s per day (about 70 s).

## Open questions
1. Which twelve? Any gift to add or drop? Anything marked CONFIRM needs a yes.
2. Keep the song structure ("On the first day...") or only "Day 1 ... Day 12" for rights safety? The carol is traditional, but we would show the pattern only, no melody.
3. Pace: 4 s per day (55 s), or fewer days?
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
- v1 (2026-12-02): added six candidate gifts from the blog posts and the Rancher CLI repository; naming question added to the shared source block.
- v0 (2026-12-02): project created with `mise run new`; brief drafted from the Liz docs and deck. Nothing built.
