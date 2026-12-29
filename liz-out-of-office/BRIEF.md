---
message: "Set your out-of-office once, ask Liz, approve the fix: Sue can switch off."   # DRAFT
destination: ""   # TO CONFIRM
aspect: "16:9"
length: 46         # seconds, DRAFT; the shortest of the four
voiceover: no
---

# Out-of-office, by Liz

Type: **seasonal micro-film / social teaser**, text only, built almost entirely from the mail card of film 1. Idea 5 of four Liz Christmas films.

## Idea (revised again 2026-12-02: set it once, then switch off)

Sue sets her out-of-office a few days **before** the break (Dec 20) and talks it through. On Dec 24 a coworker mails her, the automatic reply points to Liz, Jo asks Liz in SUSE Rancher Prime, Liz proposes a fix, Jo approves. Sue is not in the middle of it: she only learns about it from Jo's thank-you mail on her phone, smiles, and goes back to her holiday. The payoff is that Sue can really switch off, and a person (Jo) still approves the change.

**Why it changed:** in the previous version Sue was still working on Dec 24 and drafting a reply, which undercut the "she can switch off" payoff. The out-of-office wording also could not say "Liz can see your cluster": Sue could not know beforehand what Jo would ask. It now speaks about platform issues in general.

**Coworker:** Jo, a new colleague on Sue's platform team (a fictional, gender-neutral first name; no surname, no employer).

**Rule for text:** incoming mail is not typed (it simply appears). Only text that someone is writing types: Sue's out-of-office draft, her speech bubbles and the chat bubbles.

**Series fit:** the Liz episode of the "Sue" series (series notes at the end).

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

### Facts this film uses
- Example prompts from the public docs: "Which deployments are currently unhealthy?" and "Summarize the health of this cluster."
- Liz lives inside SUSE Rancher Prime, context-aware, behind status badges and error messages.

## Storyline (APPROVED, built in v6)

Layout (as film 1): Sue's headshot with the label "Sue" and her speech bubble on the left; mail cards in the right column. Mail card style from film 1 (text at least 29 px). Snow throughout; the tree comes in with the chat and returns on the end card (it would collide with the right column in the mail scenes).

| # | Time | What happens | On-screen copy |
|---|---|---|---|
| 1 | 0-9.5 s | **Dec 20, 16:30.** Sue sets her out-of-office. A settings card on the right ("Out of office", "Until: the new year") has the reply typing out; a switch flips to **On**. Sue talks it through in her bubble while she writes. Her headshot gets an "Out of office" chip and dims as she leaves. | Header: "Dec 20, 16:30". Reply text: "Sorry, I'm taking a well deserved break." / "For all your platform issues," / "ask Liz in SUSE Rancher Prime." Sue's bubble: "Last thing before the break." / "Anyone on the team can ask Liz." / "Now I can switch off." |
| 2 | 9.8-16.5 s | **Dec 24, 14:10.** Sue is away (her dimmed headshot with the chip "Out of office"). Jo's mail appears on the left (not typed); the automatic reply appears beside it on the right at once with a "Sent automatically" pill; Liz's icon pops in. (Question on the left, answer on the right, as read.) | Header: "Dec 24, 14:10". Jo: Subject "Question about a deployment". "Hi Sue," / "Can you help me with a deployment that won't start?" / "I'm new here and not sure how to proceed." / "Best," / "Jo". Reply: Subject "Automatic reply: Out of office", the same three lines as in scene 1. |
| 3 | 16.8-27.6 s | **The chat** (same style as the nice-list film; the tree comes in). Jo asks Liz, Liz explains and proposes a fix and asks first, Jo clicks Approve, Liz confirms. | Header: "Christmas Eve at the office..." Jo: "Why won't my deployment start?" / Liz: "It can't pull its image: the tag does not exist. Shall I pin it to version 1.4.2?" [Approve] / Liz: "Done. The deployment is running." |
| 4 | 28-34.6 s | **Dec 24, 15:05.** Sue (full headshot again, relaxed) gets Jo's thank-you mail (appears, not typed). She smiles and talks it through. | Header: "Dec 24, 15:05". Mail: Subject "Re: Question about a deployment", "Thanks! Liz sorted it." / "Enjoy your break." Sue's bubble: "Jo didn't need me." / "Liz explained it." |
| 5 | 35.2-46 s | End card, holds about 5 s after the last reveal (no QR code); the tree returns fully lit with gifts. | "Happy holidays" / "from Sue and Liz." Subtitle: "Platform expertise for everyone on the team." and a quiet mono line "Ask Liz. Approve once." Sue's headshot (label "Sue") and Liz's icon (label "Liz"). |

Notes:
- The out-of-office text is general ("for all your platform issues") because Sue cannot know beforehand what will be asked. It does not claim what Liz can see.
- Jo approves; Liz never acts alone. Liz is referred to by name, no pronouns.
- The invented problem (image tag does not exist) is generic and harmless.
- Open design choice: the dimmed headshot in scene 2 is a status shorthand for "she is away". If it reads oddly, replace it with a plain "Sue: out of office" status card.

## Open questions
1. Link and QR code for the end card (none for now); music; voiceover.
2. Product naming: "Liz" is used as the character; the November 2026 posts call the product "SUSE Rancher Prime AI Agent Crew". Confirm "Liz" is current.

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
- v16 (2026-12-16): background music added: `assets/560_full_christmas-wonderland-bound_0152.wav` (supplied by the requester, who named it full_christmas-wonderland; 152 s, mean -14.0 dB, peak -0.3 dB), played from its start for the 46 s film at volume 0.75, 1.5 s fade in, 4 s fade out. Silent otherwise (no voiceover). Git-ignored (brand-library music is not committed).
- v15 (2026-12-16): ground under the tree aligned with the Santa films: the thin grey ground line is replaced by the shared soft snowy ground band (`shared/lib/svg/floor.svg`, 9 % white, fading in with the tree). The generator now imports the shared library.
- v14 (2026-12-02): layout polish. The pill in the mail card header ("Sent automatically", "New") is now vertically centred between the card border and the divider, and the three dots and the "Inbox" label use the same centre. Liz's icon on the automatic reply moved up 16 px so it sits inside the card instead of touching its bottom edge.
- v13 (2026-12-02): Jo's mail is set with line breaks at sentence ends instead of at the card width, with small gaps between greeting, message and sign-off: "Hi Sue," / "Can you help me with a deployment that won't start?" / "I'm new here and not sure how to proceed." / "Best," / "Jo". The two scene-2 cards now use the same text size (32 px).
- v12 (2026-12-02): bringing across that Liz makes platform expertise accessible to everyone on the team (careful wording: "accessible", not "easy"; the approval step stays). A: Jo's mail says he is "new here and not sure how to proceed" (the docs' skills-gap purpose). B: only in Sue's bubble, "Anyone on the team can ask Liz." (the written out-of-office keeps the general wording). E: end-card subtitle "Platform expertise for everyone on the team." with "Ask Liz. Approve once." as a quiet mono line below it. F: Sue's closing bubble is "Jo didn't need me." / "Liz explained it." (the earlier "Liz solved the problem! Back to my holiday" is gone; can be restored).
- v11 (2026-12-02): requester remark: "latest" is bad practice in image tags. Liz's proposed fix is now to pin the image to a specific version ("Shall I pin it to version 1.4.2?"; the version number is invented). Open: how to bring across that Liz makes platform engineering accessible to everyone (see the brainstorm in the chat history; not built).
- v10 (2026-12-02): the tree stays full size for the whole film (no growing or shrinking). It is there from the start and the mail cards in the right column are drawn on top of it, hiding its upper part in the mail scenes. Its lights still come on with the approval steps.
- v9 (2026-12-02): scene 3 header is now "Christmas Eve at the office..." (Dec 24 counts as Christmas Eve; alternatives considered: "Back at the office...", "Dec 24, at the office...").
- v8 (2026-12-02): a small Christmas tree is on screen from the start at the bottom right (it never touches the right-column cards); it grows to full size for the chat and the end card and shrinks again for scene 4 (procedural). "SUSE Rancher Prime" is highlighted in persimmon in the out-of-office text (settings card and automatic reply), as in the house style for product names. Scene 3 header changed to "Back at the office..." as a provisional pick; alternatives are listed in the chat history and below the storyline.
- v7 (2026-12-02): scene 2 uses the whole screen: Jo's incoming mail on the left, the automatic reply on the right (side by side, 840 px wide, body text 32 px), Sue's dimmed headshot and chip stay under the left card.
- v6 (2026-12-02): BUILT (`index.html`, 46 s, silent) from the approved v5 copy. Requester answers: keep it under 50 s; the dimmed headshot with an "Out of office" chip is good; Sue's closing bubble is short ("Liz solved the problem!" / "Back to my holiday."). Incoming mail (Jo's question, the automatic reply, Jo's thank-you) is not typed; Sue's out-of-office text, her bubbles and the chat are. Sue and the chip fade out for the chat scene so they do not sit behind the chat; Sue returns in scene 4. The reply subject is "Automatic reply: Out of office" (the longer subject ran off the card). The v4 version is saved in `concepts/v4-friday-draft/`; generator in `concepts/build/build_ooo.py`.
- v5 (2026-12-02): story revised, copy for approval (not built). Sue sets her out-of-office on Dec 20 (draft types, bubble talk-through, switch On); on Dec 24 Jo's mail appears (not typed) and the automatic reply points to Liz (new wording: "Sorry, I'm taking a well deserved break. For all your platform issues, ask Liz in SUSE Rancher Prime.", no claim that Liz can see the cluster); chat with approval; Sue gets Jo's thank-you at 15:05 and smiles. Combines the "set it once" and "temptation" ideas. The v4 build (`index.html`) is still the previous version until the new one is approved and built.
- v4 (2026-12-02): requester feedback. The date is now Dec 24 in the early afternoon (14:10 and 14:40), no weekday, because Sue is on holiday. Sue's headshot is back in the first scene with a speech bubble: she talks it through while she drafts the reply. Layout: Jo's incoming mail on the right, Sue's reply drafted below it (with a "Sent" pill at the end), Sue and her bubble on the left (same layout as film 1's mail scene). Sue's reply subject is now "Re: Question about a deployment" (it was "Out of office: ..."). Mail cards are a little more compact so both fit in the right column. Generator in `concepts/build/build_ooo.py`.
- v3 (2026-12-02): BUILT (`index.html`, 46 s, silent). Jo's mail, Sue's out-of-office reply with Liz's icon, the chat with an approval click, Jo's thank-you, end card with Sue and Liz. Generator in `concepts/build/build_ooo.py`. `mise run check` passes (only the silent-film warning).
- v2 (2026-12-02): requester chose option 3 (reply chain) and gave the coworker's mail template. Rewrote the idea and storyline: Jo mails Sue, Sue's out-of-office points to Liz, the chat (as in the nice-list film), Jo's thank-you, end card. Length about 42 s. Added the Sue-series notes below.
- v2 (2026-12-02): Liz logos added (`assets/logos/liz-icon.svg`, `liz-extension-icon.svg`); look decided. Requester's understanding of the Rancher CLI (any outside LLM can use the crew) recorded as unverified.
- v1 (2026-12-02): added the blog and Rancher CLI findings; optional CLI line noted. Story unchanged.
- v0 (2026-12-02): project created with `mise run new`; brief drafted from the Liz docs, the deck and film 1's mail card. Dropped the "what Liz handled while you were away" idea because it implies autonomous action. Nothing built.

## Sue series (notes, 2026-12-02)

The series is about Sue, a platform engineer at a large European insurer, and the people and tools around her. Fixed ingredients: Sue's headshot with the "Sue" label, the inbox mail card, the chat with Liz and the crew, the approval beat (a person always approves), the dark pine house style, a typed header, a two-line payoff on the end card, 30 to 60 s per episode.

| # | Episode | Project | Status |
|---|---|---|---|
| 1 | Truly sovereign delivery (SUSE Application Collection) | `suse-application-collection` | Built |
| 2 | Sue's sovereign architecture | `suse-sovereign-architecture` | Brief |
| 3 | Out-of-office (this brief) | `liz-out-of-office` | Brief, copy for approval |
| 4 | Sue's last day before the holidays | `sue-holiday-handover` | Brief |
| 5 | Naughty or nice (Santa asks Liz) | `liz-nice-list` | Built (Christmas one-off) |
| 6 | Twelve days of Liz | `liz-twelve-days` | Brief |
