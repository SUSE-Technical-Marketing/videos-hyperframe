---
message: "Liz makes the list, checks it twice and finds who is naughty and nice. You approve the fix."   # DRAFT
destination: ""   # TO CONFIRM
aspect: "16:9"
length: 49         # seconds, DRAFT
voiceover: no
---

# Liz checks the list (twice)

Type: **short seasonal explainer / greeting**, text only. Idea 1 of four Liz Christmas films.

## Idea (revised 2026-12-02)

Liz **makes the list first**. Asked to check the platform, Liz splits the job into a short checklist and hands each line to the right specialist agent of the crew (platform, observability, security). Then each line comes back as **nice** (mint tick) or **naughty** (persimmon: needs a person). Liz explains the naughty one and proposes a fix, and asks first: a person approves, and the line moves to the nice list. The wink is "checking it twice" (Liz checks, you approve).

**Wording guardrail:** the deck lists "planning and batch execution" as a *future* feature. The film must show the crew's supervisor splitting a request across specialists (stated as available in the public posts), not an autonomous planner that runs a multi-step change on its own. The list is a list of *checks*; nothing is changed without approval.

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

### Facts this film uses (all from the public docs unless marked)
- Liz can answer "Which deployments are currently unhealthy?" and "Summarize the health of this cluster." (public docs, example prompts).
- Liz explains a failure instead of the user reading logs (public docs).
- Liz asks for user confirmation before any change (public docs how-to "User confirmation"; deck matches).
- Optional beat 2b: the supervisor hands the question to a specialist agent (a small label "Observability agent" appears next to Liz's bubble). Backed by the March 2026 and November 2026 posts; delete if Liz must stay a single character.
- Approval wording "a person approves every action" is now backed by a public post (use it as the end-card line if the "checked twice" wink is dropped).
- Nothing else about Liz's abilities is claimed. Not claimed: scanning CVEs or signatures (other SUSE products), autonomous fixes.

## Options

- **Option B, current (v13): chat conversation.** A chat window; every bubble types; header "Somewhere on the North Pole..."; flurry snow; end card "Happy holidays from Liz and the crew." 48.5 s, silent. Built in `index.html`; generator in `concepts/chat-v4/build_chat.py`.
- **Option C: chat with the road-and-cabin intro (v12).** 54 s. Saved in `concepts/chat-intro-v12/`.
- **Option A (v3): list card.** One card with three checks, verdict pills, an approve button. 46 s, silent. Saved in `concepts/list-card-v3/` (README there explains how to restore it).

## Intro (v10 to v12): saved as an option, not active

Requester's idea: open on a snowing landscape, drive past a road marker "North Pole 3 miles", see Santa's cabin, zoom through its window (Santa seen from behind at his desk) into the computer screen, then the chat starts. It was built and refined (v10 to v12) but the requester preferred the version without it (v13). It is saved in `concepts/chat-intro-v12/` (README there: how to restore it). Everything in the chat table below is the version without the intro; add 6.6 s to every time if the intro is restored.

## Storyline, option B (chat, as built in v4)

Requester decisions (2026-12-02): Santa asks Liz; the crew members are the Rancher agent (clusters and workloads), the Observability agent and the Security agent (is any workload vulnerable); the naughty item is a vulnerable workload; Liz then hands over to the SUSE Application Collection agent for a secured image; Santa approves the hardened version; the item moves to nice and is checked again. Planning is treated as available (requester-supplied; the deck lists it as a future feature, verify before publishing). No Rancher CLI in this film.

| Time | Message (every bubble types out) |
|---|---|
| 0.8 | Header types: "Somewhere on the North Pole..." |
| 1.8 | Santa: "Liz, make a list of what's naughty and nice." |
| 4.0 | Liz, the plan: "I'll make a plan and ask each crew member:" / "1. Rancher agent: clusters and workloads" / "2. Observability agent: alerts" / "3. Security agent: vulnerable workloads" |
| 8.8 | Rancher agent: "Clusters and workloads are healthy." [nice] |
| 10.6 | Observability agent: "No alerts right now." [nice] |
| 12.4 | Security agent: "Found an nginx pod in the 'gift-distribution' namespace that is vulnerable to nginx2root." [naughty, persimmon] |
| 15.8 | Liz: "Asking the SUSE Application Collection agent for a secured nginx image." |
| 19.2 | SUSE Application Collection agent: "There is a hardened nginx image in SUSE Application Collection." |
| 22.4 | Liz: "Shall I switch the nginx pod to the hardened version?" with an Approve button |
| 26 | A cursor clicks Approve; the button turns to "Approved" |
| 27.2 | Liz: "Switched the nginx pod to the hardened version." |
| 29.2 | Security agent: [naughty turns to nice] "The nginx pod is nice now." / "Checked again: nice." |
| 32.8 | Liz: "Checked twice. Nice list complete." Tree fully lit, gifts appear. |
| 37.5-48.5 | End card (v7, shortened in v13): white title "Happy holidays from Liz and the crew.", mint subtitle "Make the list. Check it twice. Approve once.", Liz's icon with the caption "Liz". Holds about 5 s after the last reveal (shorter than before because there is no QR code to scan). No link or QR yet. |

Chat mechanics (v5 layout): Santa's bubbles sit on the right edge, Liz's on the left, and the crew agents' bubbles are indented a further step under Liz (like replies in a thread); bubble widths fit their text. The chat window starts below the header with a margin so the first message is never cut off. The window scrolls up as new messages arrive and old ones fade out once off screen. Avatars: Liz uses the supplied logo; Santa is a simple flat avatar (white beard, hat) in the palette (no real-character likeness); each crew agent has a small mint glyph (grid, eye, shield, crate). Tree lights come on with each nice verdict; snow is procedural.

Wording notes: the "hardened version" and "secured image" step is the requester's flow; the public posts only list an Application Collection agent without describing what it does, so confirm the wording. SUSE Application Collection is named in full.

## Storyline, option A (list card, kept for reference)

See `concepts/list-card-v3/README.md` for the timeline: header "Liz is making a list", a card with three checks (Rancher agent / Observability agent / Security agent), verdicts nice / nice / naughty, "payments" explained, Approve, "Checked twice. Approved by you.", tree and gifts, end card.

## Open questions
1. Link and QR code for the end card: which page? (The film ends without one for now rather than a placeholder.)
2. Music: supply a seasonal track from the brand library, or stay silent? The check flags the film as silent.
3. Planning mode: confirm it is public before publishing (the internal deck lists it as a future feature).
4. Product naming: "Liz" is used as the character; the November 2026 posts call the product "SUSE Rancher Prime AI Agent Crew". Confirm "Liz" is current.
5. Destination (social, customer greeting, internal) and whether it needs a voiceover.

## Look and feel

House style from `../CLAUDE.md`: 1920x1080, 30 fps, dark pine, SUSE and SUSE Mono, sentence case, no emoji, bullets only in cards, flat inline SVG, calm motion (fade up 0.6 s, exits 0.5 s), end card with white title, mint subline, mono link and a white QR code.

Christmas layer, inside the palette (no new colours): a stylised tree in `--jungle` / `--jungle2` with string lights in `--mint` and white, snow as small white dots drifting down (procedural, a pure function of t), gifts as rounded rectangles in `--pine2`/`--jungle` with mint ribbons, a star in `--mint`. Persimmon stays reserved for "attention" (the item that needs a person). The persistent logo is the stacked SUSE Rancher Prime logo if the requester supplies the file, otherwise the horizontal SUSE logo from `shared/brand/logos/`; never redrawn.

Liz's look (decided 2026-12-02): the requester supplied two logo files, copied into `assets/logos/` and kept in `shared/brand/logos/`: `liz-icon.svg` (a flat green chameleon with a pine outline, 24x24 viewBox) and `liz-extension-icon.svg` (the same chameleon in a mint chat bubble, the icon of the Rancher Assistant extension). Use them as supplied, never redrawn or recoloured. The bubble version is Liz's "avatar" next to chat lines; the bare chameleon works as a small mark. The pine outline disappears on the pine background, which is fine for the chameleon, and the bubble has its own light fill. Do not confuse it with the SUSE logo's chameleon: the SUSE logo stays in the corner, Liz appears inside the scene.

Music: a calm seasonal bed from the SUSE brand library only if the requester supplies it (licensed for SUSE use, never committed; add the ignore rule as soon as it lands in `assets/`). Silent otherwise. Free catalogues that add content claims are not used.

## Version log
- v16 (2026-12-16): ground under the tree aligned with the Santa films: the thin grey ground line is replaced by the shared soft snowy ground band (`shared/lib/svg/floor.svg`, 9 % white, fading in with the tree). Applies to the whole film since the tree is on screen from 0.3 s.
- v15 (2026-12-16): sign-off screen: Santa (library headshot) added left of Liz, each with a mono caption below, Santa appears first (4.4 s into the end card), Liz 0.6 s later. Removed the references to the old concept renders from BRIEF and the concept READMEs; old path corruption cleaned up everywhere.
- v14 (2026-12-16): background music added: `assets/544_full_jolly-jingle_0143.wav` (supplied by the requester, who wrote `544_full_jolly_jingle_0143.wav`; 144 s, mean -13.8 dB, peak 0 dB), used from its start for the 48.5 s film at volume 0.6 (target mean about -18 dB), 1.5 s fade in, 4 s fade out; silent film otherwise (no voiceover). Track added to the project `.gitignore`. The generator `concepts/chat-v4/build_chat.py` had a broken output path (a rename left `/Users/jerp/src/suse-tmm/hyperframe/santa-liz-nice-list/`); fixed, and it reproduces the previous `index.html` byte for byte.
- v13 (2026-12-02): requester preferred the version without the intro. The intro version (v12) moved to `concepts/chat-intro-v12/` (files, README, render); the chat-only version is active again, with the end card shortened (film 48.5 s). Also made old chat messages fade out a little sooner once scrolled off, which cleared a contrast-check warning.
- v12 (2026-12-02): the figure in the cabin window was unreadable. Replaced by Santa seen from behind at his desk: green hat with a white fur band and a drooping pompom, grey hair at the sides, round green jacket with a belt line, a chair back, and the monitor beyond his shoulder.
- v11 (2026-12-02): intro colours fixed. The cabin walls are now jungle green (they matched the hills before), the window pane is lit mint with a white frame, the monitor is a dark pine bezel and screen with a Santa silhouette beside it, so house, window and computer separate clearly. Because the bright wall and window fill the frame during the zoom, the header and the corner logo step out from 4.6 s and return when the chat starts (8.0 s).
- v10 (2026-12-02): added the opening (road, marker, cabin, zoom into the screen) before the chat; the chat and end card moved 6.6 s later. End card hold shortened (no QR code to scan): film 54 s. Previous 51 s version without the intro saved in `concepts/chat-no-intro/`.
- v9 (2026-12-02): the header of the chat scene is now "Somewhere on the North Pole..." (was "Naughty or nice?"); it sets the scene for Santa asking Liz.
- v8 (2026-12-02): snow is now a gentle flurry: 110 smaller flakes in three depth layers (far = tiny and faint, near = slightly larger and brighter), a slow gusting wind pushes them sideways with a small sway, near flakes fall faster. Still procedural (pure function of t). If it reads as busy, lower NF and the near-layer opacity in `concepts/chat-v4/build_chat.py`; the previous straight-fall version is `build_chat_before_flurry` in the scratchpad history only.
- v7 (2026-12-02): end card inverted: the title is now "Happy holidays from Liz and the crew." and "Make the list. Check it twice. Approve once." is the smaller subtitle; the "Ask Liz in SUSE Rancher Prime." line is removed. 51 s.
- v6 (2026-12-02): new end-card payoff chosen from a brainstorm (option C): "Make the list. Check it twice. Approve once." with "Happy holidays from Liz and the crew." Approval stays in the payoff so the card does not imply Liz acts on its own. Film is now 51 s.
- v5 (2026-12-02): requester feedback. The vulnerable workload is now an nginx pod in the 'gift-distribution' namespace, vulnerable to nginx2root (consistent with the first film's nginx2root, requester-supplied claim; the CVE id is not shown). Bubbles are fitted to their text and nudged: Santa right, Liz left, crew agents indented under Liz. The first Santa bubble was half cut off by the window's fade mask; the window now starts lower with a top margin. 49 s.
- v4 (2026-12-02): requester wanted a chat-interface variant. Option A (list card, v3) saved under `concepts/list-card-v3/` with its render. Option B built in `index.html`: Santa asks, Liz plans, the three agents answer, Liz hands over to the SUSE Application Collection agent, Santa approves the hardened version, the item turns nice and is checked again. 49 s, silent; `mise run check` passes (only the silent-film warning).
- v3 (2026-12-02): BUILT (`index.html`, 46 s, silent). Requester decisions: Rancher agent / Observability agent / Security agent as the three checks, naughty = a vulnerable workload, planning treated as available, no Rancher CLI in this film. Snow and tree lights are procedural (pure functions of t); Liz's bubble icon from `assets/logos/`; SUSE horizontal logo in the corner. `mise run check` passes (the only warning is film_silent). No link or QR on the end card until the requester names one.
- v2 (2026-12-02): requester suggested Liz creates a plan (a list to check) and finds out who is naughty and nice. Rewrote the storyline around the list: Liz makes it, the crew's specialists check each line, verdicts nice or naughty, approval, end card. Added the Liz logos (decided look). Planning flagged as roadmap in the deck, so shown as the supervisor splitting a request. Length 40 s.
- v1 (2026-12-02): added the blog and Rancher CLI findings (naming question, GA crew, approval wording). Story unchanged; optional specialist-agent beat noted.
- v0 (2026-12-02): project created with `mise run new`; brief drafted from the Liz docs and deck. Nothing built.
