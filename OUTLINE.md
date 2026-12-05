# Using coding agents for computational biology: how they work, how to structure the work, and how to get the most out of them

Lab meeting, Monday Dec 7, 2026. 30-40 minutes. Content outline for sign-off before the deck is built.

## Settled

- **Thesis:** understanding how agents work lets us do science faster, better and more collaboratively. The practices are old (break work down, write things down, review at the right moments); agents make them cheap to follow.
- **Format:** one self-contained HTML file, presented from a browser. Light background, large type, dark terminal-style panels for simulations. A section menu on a key, to skip what the survey shows the room already knows. No speaker notes.
- **Running example:** a toy multi-patient tumour scRNA-seq analysis in scanpy and scVI. Real structure borrowed from scope (ticket sections, labels, handoff headings), toy content only.
- **Demos:** all simulated inside the deck. Three are interactive (marked ▶). Everything else is a static mock-up with a slot for a real screenshot.
- **Out of scope:** PHI, policy, agent safety, which model is best.

## Slides

"Cut" marks what to drop first if time is short.

### Open (3 min)

| # | Slide | What it says | Visual |
|---|---|---|---|
| 1 | Title | Using coding agents for computational biology | Title only |
| 2 | Quick survey | Nine quick anonymous questions, for fun | Large QR code, the typed link, and the nine questions |
| 3 | What this is and isn't | Is: how to get the most out of coding agents and why those practices work, with my daily setup as a concrete example. Isn't: PHI, policy, safety (assumed followed), or which model is best. Everyone has their own tricks | Two columns |
| 4 | Code is no longer the bottleneck | Decisions are. They always mattered; now the decision points arrive faster and faster | Before/now bars on a share-of-time axis: researching methods, writing code, deciding and reviewing. On its step the "now" bar's code segment shrinks to a sliver |
| 4b | Why structure still matters | Agents produce more than you can keep up with. Either slow down and read everything, or build structure you can trust; the talk is about the second | Two bars (produced vs readable), two columns |
| 4c | The goal | The goal has not changed: robust science, reproducible analyses, correct code, results that benefit patients. Agents are a means to it. Inserted 4 Dec | Four blocks |
| 5 | Menu | Three acts: how agents work, structuring the work, how I run it | Clickable section menu; acts appear one at a time, each with a small looping preview |

### Act 1: How agents work (7 min)

| # | Slide | What it says | Visual |
|---|---|---|---|
| 6 | An agent is a loop | Model + tools + context: read, decide, act, observe, repeat | Loop diagram with "Your prompt" feeding in, and a terminal: prompt, loops, answer, next prompt; plays by itself and repeats |
| 7+8 | The context window: why long sessions get worse (one slide since 4 Dec) | Everything the agent knows, against a 1M-token window with the first 200k as the "smart zone" (Matt Pocock's term). Every turn re-reads all of it; past the smart zone performance drops, each turn costs more and is slower; compaction frees space but drops detail | ▶ A: bar filling over a token scale, points appearing on the left, cost / speed / performance curves on the right |
| 9 | Handoff or delegate | Write the state down and start clean, or give a subagent the wide search in its own window | ▶ A: handoff note, fresh session at 40k tokens, then a subagent returning only its answer |
| 10 | Three rules that follow | One task per session. State lives on disk, not in the chat. Give it only what it needs | Three lines |

### Act 2: Structuring the work (10 min)

| # | Slide | What it says | Visual |
|---|---|---|---|
| 11 | One big prompt | "Analyse this dataset" forces the agent to guess: QC thresholds, batch key, annotation reference, which comparisons | ▶ B: prompt on the left, list of silent assumptions on the right |
| 12 | Reach a shared understanding first | Let the agent interview you, with a recommended answer for each question | Mock chat: three grilling questions on the toy dataset |
| 13 | Understanding → spec → tickets | The analysis becomes small slices with dependencies; each slice gets its own session | ▶ B: the prompt splits into an issue board (QC, doublets and ambient RNA, normalization, integration, clustering, annotation, differential expression, figures) |
| 14 | A ticket an agent can build | Summary, what to build, acceptance criteria with a check it can run, blocked by. Labelled ready for an agent or for a human | Mock GitHub issue |
| 15 | Why GitHub | Issues scope the work; pull requests answer them and receive review. Agents and collaborators read the same thing. Minimum: a task board in markdown | Issue → PR → review flow |
| 16 | The repo is the memory | A short entry file of pointers (24 lines in scope) beats a long one; detail lives in a glossary, decision records and coding standards | Lean file next to a bloated one |
| 17 | Handoffs live on disk | Written before a session ends or nears its limit. Headings: Start here, State on GitHub, What was built, Decided, Open points, Jobs running, Next steps | Mock handoff file |
| 18 | Levels of automation | By hand → saved prompt → skill → hook → bot. Automate only what you reach for again and again. Examples: process skills, literature search, PR review | Staircase |
| 19 | Shared versus personal | Shared: entry file, standards, glossary, PR template, labels. Personal: orchestrator, skills, local notes. Cut | Two columns |

### Act 3: How I run it (12 min)

| # | Slide | What it says | Visual |
|---|---|---|---|
| 20 | The ladder | Chat → agent in the editor → desktop app → terminal → parallel sessions → orchestrator. Same principles on every rung; step up when comfortable. However you want to work is possible | Ladder, with "you are here" from the survey |
| 21 | Stage 1: a session per ticket | Each ticket gets its own session and worktree; steer from the phone or desktop app with Remote Control | Phone mock-up (screenshot slot) |
| 22 | Stage 2: mission control | herdr: a space per repo, a tab per task, each agent showing working, waiting or done | herdr mock-up (screenshot slot) |
| 23 | Stage 3: the orchestrator | It dispatches and tracks; it never implements. A shareable kit (charter, worker rules, brief template) and private state (board, logs, handoffs). Usually 4 to 8 workers | Diagram: me ↔ orchestrator ↔ workers ↔ GitHub, with the folder tree |
| 24 | The board | One row per worker; a sweep reports only what changed; open decisions are numbered with lettered options | ▶ C: rows change state, a sweep runs, "D1 b" answers a decision |
| 25 | Decision gates | Where I stay in the loop: grilling answers, spec approval, pushes and merges, cluster jobs, interpreting results. Slow down at gates, batch reviews, never run more agents than you can review | The workflow line with gates marked |
| 26 | Review and evidence | Three layers: self-check against standards, a fresh agent that didn't write the code, a bot on request. A path map says what the bot may approve and what needs a person. Every number traces to a script | Three-layer diagram plus an evidence-script example |
| 27 | Stretching usage | Fresh session per task; expensive model plans, cheaper workers execute; subagents for wide searches; lean entry file; trim connected tools; hand off instead of compacting | List with a mock status line showing context % and the 5-hour limit |
| 28 | Small things that help | Status line, a notification when an agent needs input, dictation (hard in a shared office). Cut | Three small panels |
| 29 | The board is the state | Not the session's memory. The orchestrator can be cleared at any time, which is act 1 applied to itself | One line |

### Close (3 min)

| # | Slide | What it says | Visual |
|---|---|---|---|
| 30 | What I'm working on next | Cross-agent work: a second vendor's agent as an independent reviewer, and no lock-in, because the leader may change while the principles carry over. More orchestration. Automating the boring parts and making human review easier: report sites, or a local server of rendered notebooks to click through | Three cards |
| 31 | Cheat sheet | The whole talk on one page | One-page summary |
| 32 | Resources and your tricks | Matt Pocock's skills and videos, Claude Code documentation, herdr, OpenWhispr. Then: what works for you? | Links |

## Survey questions

All nine are in for now; cut later.

1. Main way you use AI for code: chat / editor autocomplete / agent in the editor / agent in the terminal / several agents in parallel / I don't
2. How often do you use a coding agent: daily / weekly / rarely / never
3. Have you run more than one agent at once: yes / no
4. Could you explain what a context window is and what happens when it fills: yes / roughly / no
5. Does your main project have a CLAUDE.md or AGENTS.md: yes / no / what's that
6. How do you start a big analysis: one big prompt / ask for a plan first / written spec or issues / I don't use AI for this
7. Do you review the code an agent writes: line by line / skim it / only the results / I don't use agents
8. Biggest frustration: it forgets things / output I can't trust / running out of usage / waiting around / don't know where to start
9. What would you most like from this talk: how agents work / structuring the work / running several agents / saving usage

Poll tool: Microsoft Forms in Present mode (fallback: Poll Everywhere free plan).

## Needed from Matthew

- Create the poll in Slido or Mentimeter and send the join link, for the QR code on slide 2.
- Optional: real screenshots for slides 21 and 22.
