# Using coding agents for computational biology: how they work, how to structure the work, and how to get the most out of them

Lab meeting, Monday Dec 7, 2026. 30-40 minutes. Content record for the deck.

## Settled

- **Thesis:** understanding how agents work lets us do science faster, better and more collaboratively. The practices are old (break work down, write things down, review at the right moments); agents make them cheap to follow.
- **Format:** one self-contained HTML file, presented from a browser. Light background, large type, dark terminal-style panels for simulations. A section menu on a key, to skip what the survey shows the room already knows. No speaker notes.
- **Running example:** a toy multi-patient tumour scRNA-seq analysis in scanpy and scVI. Real structure borrowed from scope (ticket sections, labels, handoff headings), toy content only.
- **Demos:** all simulated inside the deck with toy content.
- **Out of scope:** PHI, policy, agent safety, which model is best.

## Slides

In deck order. Slides are named by title; the file is `src/slides/<slug>.html`.

### Open

| Slide | What it says | Visual |
|---|---|---|
| Title | Using coding agents for computational biology. How they work, how to structure the work, and how to get the most out of them | Animated flow above the rule: you (human icon) send prompts to the agent, results (charts, documents, checks) stream out to the right |
| Quick survey | Nine quick, anonymous questions | Large QR code, typed link, the nine questions |
| What the room said | Results of the survey, sent out earlier in the day. Written by `tools/poll.py <Forms export .xlsx or .csv>`; a placeholder until then. Updates live during the talk when `tools/poll_watch.py` runs (see HANDOFF, On the day) | Nine small bar charts, top answer highlighted; bars slide to new values as answers arrive. On the right, the survey QR and typed link ("Not answered yet?"), so people can still answer while the results are up; written by `slide()` in `tools/poll.py` |
| What this is and isn't | Is: how to get the most out of agents and why, principles for any tool, Claude Code as the example, my daily setup as an example to adapt. Isn't: PHI, policy, safety; a ranking; prompt tricks | Two columns with icons |
| Code is no longer the bottleneck | Decisions are. Time on methods and code shrinks; deciding, reviewing and understanding take over | Before/now bars on a share-of-time axis, then a head-as-bottleneck graphic: zeros and ones stream in, the fill rises and turns from amber to red, charts, documents and checks come out (10 s loop) |
| Why structure still matters | Agents produce more than you can keep up with. Option 1: slow down (read everything). Option 2: build structure (you can trust); the talk is the second | Two filling bars, two options, a box on the second |
| The goal | The goal has not changed: robust science, reproducible analyses, correct code, results that benefit patients | Four blocks with icons, one per press |
| Menu | Three acts: how agents work, structuring the work, orchestrating agents | Clickable acts, each with a looping preview; act 2: a dark "One big task" box splits into A, B, C, D, each with an agent |

### Act 1: How agents work

| Slide | What it says | Visual |
|---|---|---|
| An agent is a loop | Model, tools, context; your prompt starts it, it loops until it answers, then waits | Loop diagram and terminal, auto-playing |
| The context window | Everything the agent knows, re-read every turn. As it fills, performance drops, turns cost more and are slower. Stay in the smart zone (first 200k of 1M). Compaction frees space but drops detail | Chat pane on the left ("The session, as you see it": each press adds lines in the colour of the segment they add, with their size; it scrolls as the session grows and collapses to the summary on compaction), context bar on a token scale, three curves, points |
| Handoff or delegate | Write a handoff and start a fresh session from it, or give a subagent the wide reading: it fills its own window and returns only the answer, so the main session stays fresh. Example prompt shown inside the panel, under the legend | Same panel with the same chat pane on the left (the long session's last lines, the handoff request, then a new session that reads HANDOFF.md, dispatches a subagent and gets its answer back): handoff file between sessions 1 and 2, a subagent bar that fills then empties, notes inside the bars. Panel, chat, first bar and legend sit at the same coordinates as on "The context window" |
| Three rules that follow | One task per session. Write things down in files, not in the chat. Keep each session focused | Three rows with icons |

### Act 2: Structuring the work

| Slide | What it says | Visual |
|---|---|---|
| One big prompt | "Analyse this dataset" returns a result, because the agent does not stop to ask, but it silently answers QC, doublets, batch, integration, annotation, comparison. Result: code and figures with no record of what was decided or why | Prompt across the top, six questions in two columns, result line |
| Reach a shared understanding first | Before any code, you and the agent clear up what is being done, one question at a time. The agent is a collaborator at this stage; specific instructions leave less to worry about later. Written down, the plan is what the code gets compared against later | You and the agent either side of a plan under fog; each press clears one answer; last press marks it written down |
| Understanding → spec → tickets | The vague prompt is replaced by grilling, which gives a written plan. To enact it, the plan is cut into vertical slices with dependencies, one session each; independent slices run in parallel | Five presses: the prompt moves to the top left; it is crossed out and grilling and the plan appear, then the question; tickets drop in; dependencies; sessions |
| A ticket an agent can build | The ticket alone, centred: title, then one press each for labels, summary, what to build, acceptance criteria, blocked by, with a short callout beside each section | Ticket builds piece by piece, callouts alternate left and right; labels filled (area:qc blue, ready-for-agent green), larger text, tight box |
| Why GitHub | Issues scope the work, pull requests answer them. Each step is its own narrowly scoped session: a planning session with you, a fresh build session, an independent and adversarial review by a different agent, and a person merges. Agents and collaborators read the same thing. Minimum: a markdown task board | Issue to merge chain arriving card by card; press 1 shows who does each step and marks the reviewer; press 2 the points and task board |
| Review and evidence | In act 2 since 7 Dec, after "Why GitHub" (owner: the principle comes first and carries into orchestration). Four layers of review: self-check, a fresh agent, a review bot on request (can run the code on real data), a person. Every number comes with the script that produced it: rerun it, get the same number. The evidence scripts and the dated decisions are a lab notebook that lives in git | Six presses. Pull request card on the right from the start, with four pending checks. Presses 1 to 4: one layer each with its reviewer (robot, a differently tinted robot, a robot with a shield, the person) and a tick, and the matching check on the pull request turns green (the person's in gate orange). Press 5: the number and the script path are highlighted and a terminal strip types the rerun and prints the same number. Press 6: the lab notebook line |
| Recap: from a prompt to tickets | Pause. Interview first; write the plan down; cut it into work tickets; run each through GitHub. Why it works: one ticket per session keeps context low (act 1 rules) for the best performance; each session has a scoped start and end, so less cognitive load; after the fog it is working through the pieces. Next: setting up the repo (the hard-decisions line moved to "Why orchestrate" on 7 Dec) | Numbered list arriving one by one, spread over the height of the card beside it; press 1 the "Why this works" box; press 2 "Next"; an icon left of each number calls back to earlier slides (you and the agent, the file on disk, tickets, the loop); rows arrive 0.8 s apart and each icon pops in after its row |
| Set up the repo | Entry file (read at every start, points to the rest), glossary (shared language), coding standards (an agent can draft them), decisions (dated, with reasons), a predictable folder structure. Plain markdown and pointers: the agent gets what it needs, when it needs it | Repo tree in the middle like the ticket slide; AGENTS.md and its callout from the start, then one press each for glossary, coding standards, docs/decisions, folders, each with a callout on alternating sides; the closing line on the fifth press |
| The repo is the memory | Keep the entry file brief: AGENTS.md is read at every start and only points to the rest. Examples of what each file holds: GLOSSARY.md (sample, responder, doublet: the same language for you and every session), CODING_STANDARDS.md (three rules; the independent reviewer checks against it), a dated decision record (decision, why, rejected) | AGENTS.md on the left; three presses each add one example file on the right and highlight its pointer line in AGENTS.md. The 1,400-line CLAUDE.md counter-example is gone |
| No one right way | Find what works for you; many setups get similar results. What they share: manage the context window, a session for each task, structure and documents agents can follow so a fresh session picks up where you want. Then look for where it fails and fix the setup: example prompt and what comes back; note pointing to Matt Pocock's "retro" skill (session retrospective) | Principles with act 1 icons on the left, spread to the same height as the right column; one press shows the failure-finding prompt and its result |

### Act 3: Orchestrating agents

| Slide | What it says | Visual |
|---|---|---|
| Why orchestrate | Pause before act 3. Act 2 gave scoped tickets, fresh sessions, independent review, a repo that remembers. Now you are the bottleneck: the hard decisions are still yours; several sessions, in parallel or in sequence, each asking for one; every switch costs attention. On press 2: the orchestrator keeps all the agent work organized (what is running, waiting, done) and builds on this structure. Next: an orchestrator that passes on only what needs you | Four chips (lit in accent on press 2, with the label "The orchestrator builds on this structure"); press 1: five live session bars whose status flips to a question (amber) on their own clocks, packets (questions, logs, PRs) stream into the bottleneck head, which fills, shakes and bursts on a 10s loop; press 2 (loops): an orchestrator ("answers what it can") drops in, wires to all five and pulses; the stream now ends there; it bats a ✓ back to each session as its question comes up; a few questions still reach you on staggered clocks, and each one that lands bumps the head's fill, which drains in the gaps and stays well short of bursting; the caption under the sessions swaps to the "keeps all the agent work organized" line; the "Next" line |
| The orchestrator | One session that runs the others. Builds on the structure: same tickets, same repo, the board is a file. Keeps the work organized: decides what runs next and tracks every session, never codes; strongest model you have. A session per ticket from a brief, in its own worktree. No intervention: pre-approved work runs to a reviewed PR; you merge. Decisions come back to one place: answer in a few characters or attach. All three end in PRs. Your part: one answer, three merges | Built top-down, six presses: you and the orchestrator with BOARD.md; three workers; PR #11; a "D1?" chip travels from #2 up the line, through the orchestrator (which lights up), to you, where the question appears; the box beside you shows "D1 b" for a moment, then goes as a "D1 b" chip travels back down the same way and #2 resumes when it lands; PRs #12 and #13 open, board ticks off, closing line. Three callouts a side, each centred on its part with a leader line reaching it (board and orchestrator each get one on press 1) |
| In the terminal | Now straight after "The orchestrator": how the owner has it set up. One window: herdr sidebar (a workspace per worker, attach to any), the orchestrator chat (the one conversation you talk to; reads the board, runs the workers), Claude Code's agents view (needs input / working / done), the board viewer (what waits on you at the top, a row per worker). Then a simulated example that carries the cut "The board" content: a sweep checks every session, PR and job against the board and prints only what changed; a decision is a numbered question with options, answered in a few characters | Four-pane mock-up with toy content, six presses. Starts as an empty window; presses 1 to 4 fill one pane each, rows arriving one after another, with its numbered caption (only that pane glows). Press 5: "sweep" is typed, 2 changes and D1 print, and the sidebar, agents view and board update. Press 6: "D1 b" is answered and everything settles. The captions swap for the sweep and decision lines |
| The setup is plain text | Heading "Underneath: markdown files and one skill". kit/ (shared: charter, rules, brief template, commands, board.py, and SKILL.md for /orchestrator: start or restart) and state/ (private: BOARD.md, LOCAL.md standing answers, briefs, logs). Restart the orchestrator at any time: a fresh session runs the skill, reads the board and carries on (act 1 applied to itself); your answers are kept: each correction is saved in LOCAL.md as a dated rule, so the same question is not asked twice; tune it to how you work: built by iterating with an agent, not installed | File tree left, with a restart strip (/orchestrator reads the files and carries on) arriving on press 1; three points with icons, one per press |
| Decision gates | Where you stay in the loop. Slow down at gates; pre-approve the routine (push and PR), scientific calls come back to you; never run more agents than you can review | Four presses. Entry: the eight stages arrive one by one. Press 1: the human icon and label drop in at each gate, left to right. Presses 2 to 4: one point each, with its icon. With the last point, a head on the right that copes: three agents pop in below it and the fill settles at a level it holds; every 8s a fourth agent is added, the fill climbs and reddens and the head trembles, the fourth is taken away and it settles again. It never bursts (owner, 7 Dec: by this point the workflow is manageable) |
| Stretching usage | Heading "A caveat: scale the subscription to the usage" (reworked 7 Dec: the owner wants it read as a caveat, with fewer points). Plans: $20 one session at a time, limits come quickly; $100 a few workers in parallel; $200 an orchestrator and many workers. Caveat: many sessions producing a lot of work go beyond a $20 plan, unless the workers run a lower-tier model. Three ways to stretch: lower-tier workers (the strongest model only orchestrates and plans), fresh sessions (low context costs less every turn), a warm cache (Cache Tax /keepwarm). Move up a plan once the workflow pays off and you keep hitting the limit. Dropped: subagents for wide searches, disconnecting unused tools | Three wide plan cards arriving one by one, each with the agents it sustains (one robot; three; an orchestrator and six). Press 1: the caveat line. Press 2: three tips with icons and the move-up line |

### Close

| Slide | What it says | Visual |
|---|---|---|
| The ladder | Heading "Where to start: you don't need the top rung". Chat to orchestrator; same principles on every rung | Ladder with a live "you are here" |
| What I'm working on next | A second vendor as reviewer, more orchestration, easier human review | Three small diagrams |
| Tips and tricks | Status line, worktrees, skills, plugins and mods (Cache Tax), herdr, Remote Control (step away and check in from your phone), dictation; each linked, repeats of earlier tips collected in one place | Seven cards in four columns, icon and small mock-up each, arriving one by one |
| Cheat sheet | The talk on one page | Four blocks with icons |
| Resources and your tricks | Matt Pocock's skills, Claude Code docs, herdr, OpenWhispr, Cache Tax, link to these slides (mjz1.github.io/coding-agents-talk). Then: what works for you? | Links with icons |

## Survey questions

All nine are in. Questions 1, 3, 7, 8 and 9 changed on 7 Dec (owner approved in the "Live survey sync" session); `Q` in `tools/poll.py` must match the form.

1. How you use AI for code (choose any): chat / editor autocomplete / agent in the editor / agent in the terminal / agent in a desktop app / several agents in parallel / orchestrator running several agents / I don't. The options cover the six rungs of "Where to start"
2. How often do you use a coding agent: daily / weekly / rarely / never
3. How do you use GitHub for your analyses: not at all / just to store code / also issues or pull requests
4. Could you explain what a context window is and what happens when it fills: yes / roughly / no
5. Does your main project have a CLAUDE.md or AGENTS.md: yes / no / what's that
6. How do you start a big analysis: one big prompt / ask for a plan first / written spec or issues / I don't use AI for this
7. How do you review the code an agent writes (choose any): line by line / skim it / only the results / another agent reviews it (added 7 Dec) / I don't use agents
8. What frustrates you most about coding with AI (pick up to two; was ranked until 7 Dec): it forgets things / output I can't trust / running out of usage / waiting around / don't know where to start
9. What do you most want to learn to do with agents (ranked; reworded 7 Dec): understand what the agent is doing / plan and structure an analysis / run several agents at once / make my usage go further / check and trust its output / keep it on track in long sessions (the last two added 7 Dec)

Poll tool: Microsoft Forms in Present mode (fallback: Poll Everywhere free plan).

## Needed from Matthew

- Optional: real screenshots for "Stage 1: a session per ticket" and "Stage 2: mission control".

Out of the order (files kept): Shared versus personal (cut 5 Dec for time), Levels of automation (cut 5 Dec: not critical), Stage 1: a session per ticket (cut 5 Dec; Remote Control became a tip). The board (cut 7 Dec: it did not animate or flow well; its content moved into the simulated example on "In the terminal"). A grilling session (was the appendix; out of this presentation on 7 Dec, kept in the roster: simulated terminal, four presses: a round of questions with options and a recommended answer, answers typed back, a follow-up round, the spec written).
