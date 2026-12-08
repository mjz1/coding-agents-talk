# Handoff: lab talk deck on coding agents (talk is Monday 7 Dec 2026)

## Start here

A 33-slide HTML deck for a lab meeting talk. **The talk was given on Monday 7 Dec 2026 at 3pm and went well.** State at about 4:30pm that day: built, committed and published; the survey is closed with 10 responses, and those numbers are baked in (`2f75176`).

- **Possibly still running:** `python3 tools/serve.py 8765` and `python3 -u tools/poll_watch.py`, in the Terminal panel of the "Live survey sync" session (not this one, so the terminal tools here cannot reach them). Stop both (Ctrl-C there, or `kill -INT` with the owner's yes) before `preview_start` name `deck`, which needs port 8765.
- **Done on 7 Dec after the review:** pre-talk pass (sweep clean; edits: Menu act 2 summary reworded and the "Press M" hint removed, "Why structure still matters" set-aside option dims to 45%), bake-in at 2:40, survey QR added to the Title slide (`.tqr`) at the owner's request, form closed to new responses at 4:28pm. The final bake changed nothing, so the published site and PDF are final.
- **Left to do:** the full Impeccable design pass, with edits (owner asked; findings from the read-only critique are listed under "Impeccable critique, 7 Dec" below). The owner dropped the question round about its scope ("it's fine as is"), so ask before starting.
- **From the talk:** over a Teams call the animations were very laggy. Ideas, none decided: share with Teams optimised for motion; a calm mode in the deck (reveals kept, looping animations off) for remote talks.
- **Order of act 3:** Why orchestrate, The orchestrator, In the terminal, The setup is plain text, Decision gates, Stretching usage. "Review and evidence" is in act 2, after "Why GitHub" and before "Recap". Out of the order, files kept: A grilling session, The board, Stage 1: a session per ticket (the old Remote Control slide), Levels of automation, Shared versus personal.
- **Reworked on 7 Dec** (details per slide in `OUTLINE.md` and `git log`): The context window and Handoff or delegate (chat pane, shared geometry), Recap, Review and evidence, Why orchestrate (fourth chip), In the terminal, The setup is plain text, Decision gates (the head copes, never bursts), Stretching usage, The ladder (counts per rung from the survey, no keys), Tips and tricks (eight equal cards), What I'm working on next (vendor logos), Cheat sheet, What the room said (QR beside the charts).
- **Survey:** the form is final (owner, about 12:35) and the Slack invite is out; 7 responses at 13:57. Never submit test responses or delete responses. `python3 tools/poll.py "$(cat poll-link.txt)"` must show nine questions and no `!` lines; it now also compares `Q` with the form's own option lists. "What the room said" is at 680 of 690 px with every chart full: one more option on Q7, Q8 or Q9 overflows. The ladder reads Q1's short row labels (`RUNG` in `deck.js`).
- **Survey reworded on 7 Dec** (owner approved in the "Live survey sync" session; the "forms-poll" session edits the form): Q1 gains "orchestrator running several agents", Q3 is now "How do you use GitHub for your analyses?" (not at all / just to store code / also issues or pull requests), Q8 becomes pick-up-to-two instead of ranked, Q9 is reworded to "What do you most want to learn to do with agents?" with new options, six in all (still ranked). Q7 gains "another agent reviews it"; Q8 is titled "What frustrates you most about coding with AI?" and at 13:30 gained a sixth option, "Organizing the agent's work" (added with 6 responses in; none deleted). The ranked note under a chart is now "ranked · number = average rank" so it stays on one line; "What the room said" is at 680 of 690 with every chart full, so a further option on any question needs a layout check. `Q`, "Quick survey" and `OUTLINE.md` are updated; the match check passed on the final form.
- All act 3 wording is impersonal; the close may be first person ("I built this setup over the last six months"). The owner's real setup was described by the `scope-orchestrator` session; the slides use toy content only.
- **Owner decisions on 7 Dec:** no plan names on the Stretching usage cards; the heading keeps "A caveat:"; the ladder shows counts, no "Most of us" label; no skip list and no cuts for time ("don't change anything for this"); no extra tip; Subagents stays as the eighth tip unless the owner says otherwise; Remote Control stays a tip, not a slide, and backup slides for tips may come later; PR numbers stay #11 to #13; the orchestrator is "the strongest model you have", never a named model. Still open: whether simulations printing only their first frame in the PDF matters; a Grok logo (not in the Simple Icons set).

Working folder: `/Users/zatzmanm/Documents/presentations/mcpher-pres-dec7`. `CLAUDE.md` has the build, check and preview commands. `OUTLINE.md` has the content of every slide; `git log` has what changed in each round. After each round also regenerate `deck.pdf` and run `tools/publish.sh "message"` (see Open points).

## Impeccable critique, 7 Dec (read-only, before the talk)

15/20 on the five heuristics that apply to a deck; detector clean on the rendered deck. Not yet acted on (owner has not picked):

- What the room said: nine charts, about 90 labels at 12-13px. Proposal: 3-4 charts per press at twice the size.
- In the terminal: four equal 14px panes. Proposal: dim inactive panes, step through, active pane 16px.
- Handoff or delegate / The context window: 12-13px ticks and curve labels, legend repeated. Proposal: labels 15-16px, drop the repeated legend (the two slides share geometry).
- Understanding → spec → tickets: 12px chips in 132px tickets. Proposal: 150px tickets, 15px text.
- Stretching usage: five tiers of type under the price cards. Decision gates: head and robots not aligned to the statements. Tips and tricks: 12px graphics, 116px empty below the cards. Resources: columns do not share a top line. Footer: about 12px and pale. Code is no longer the bottleneck: pale "Before" bar (unmeasured).
- Measured and dismissed: "empty bottom" on What this is and isn't, The goal, Three rules that follow (content is centred).
- Readability items the owner chose to leave: "PR" never introduced, "worktree" before it is explained, "grilling" never named on Reach a shared understanding first, first person on What this is and isn't, all text under 14px, survey chart headings, and the terms cache, skill, herdr, fixture.
- In chat, cite a slide by number and title when asking the owner to check it.

## How the owner works

- Dictates with OpenWhispr and pastes long notes covering several slides. Expect transcription slips and looped phrases.
- Make executive decisions and apply changes directly; the owner reviews and cuts afterwards. Propose first only when a request is ambiguous enough that a wrong guess wastes a round.
- Wants brief replies: what changed per slide, then decisions needed.
- Corrects mid-turn with short messages; apply the correction to the thing just changed rather than starting over.
- Reviews in the browser pane while you work, so reload-dependent checks can race with their key presses. Pause animations with `getAnimations()` when you need a stable frame.
- Default for spawned sessions: Opus 5.5 at medium effort.
- Refers to slides by number while reviewing ("slide 17"). Resolve the number against `src/order.txt` at that moment, and answer by title.
- Often asks for: stepped reveals, principles on the left with the example on the right (revealed on a press), larger text, content centred vertically, and the act 1 principles (scoped sessions, low context, independent review) repeated where they apply.
- The Impeccable Stop hook fires after every turn. Agreed with the owner: do not run its launcher or save ignores; triage in one line, raise a finding only if it is new and real; one design pass over the whole deck at the end.

## Constraints

- Audience is a computational biology lab, "a science lab, not a hype lab". Sober, direct, impersonal wording. No "leverage", no fluffy phrasing.
- No speaker notes. No PHI, policy or agent-safety content. All demos are simulated with toy content (a toy scRNA-seq project); nothing from real projects may appear.
- Light background, large type, dark panels only for simulations. `deck.html` must stay one HTML file with no network dependencies; images in `assets/` are allowed.
- The owner likes animation and stepped reveals, and dislikes slides whose content sits at the top with the bottom half empty. Use the `.vmid` wrapper to centre content under the heading.
- Agents are drawn as the friendly robot (`assets/agent.png`), in light tones. The owner rejected a dark robot and a cursor chip.

## How the deck works

- Keys: right/space next, left back, M menu, F fullscreen, R resets the current slide's steps. Touch (since 7 Dec, after the talk): tap the right two thirds for next, the left third for back, or swipe sideways; links, buttons and the menu keep their own taps; a "Tap or swipe" hint (`.thint`) shows on the Title slide on touch devices only. The stage is fitted to `documentElement.clientWidth/Height`, not `innerWidth`, which cropped the slide on phones. The ladder slide has no keys of its own: since 7 Dec each rung shows its count from the survey's first question ("4 of 6") and the most-chosen rung or rungs are outlined (`rungFromSurvey` in `deck.js`; built-in numbers at load, live ones while that slide or "What the room said" is on screen; the row labels in `RUNG` must match the short labels of Q1 in `tools/poll.py`).
- Steps: a slide with `data-steps="n"` gets classes `ge1`..`gen` as the presenter advances; `.rev.r1`..`.r4` reveal on those. A slide with `data-sim` is driven by a simulation in `deck.js` (`meter`, `board`, and `scene` for stepped or auto-looping scenes).
- Slide changes cross-fade: the old slide stays under the new one for half a second.
- The menu's act links find their target by `data-title`.
- `.stag` on a container makes its children arrive one after another when the slide opens. `.need` (and `.need.big`) is the labelled-rows list used for principles.
- Checking in the pane: it is often hidden while the owner works elsewhere (`document.visibilityState` is "hidden"), and then transitions and animations freeze and screenshots are stale or blank. Inject `*{transition:none!important;animation:none!important}` to see final states, and say so when an animation could not be watched.
- Before adding a class name, grep `src/deck.css` for it: short names collide (`.who` and `.pr` were already taken and broke two slides).
- The preview server on port 8765 may be an old process from an earlier session; restart it to pick up changes to `tools/serve.py`.
- The browser pane blocks new tabs opened by a page (Forms "Open results in Excel" does this); navigate to the target URL directly.
- `tools/overflow.js` should also skip `.fog` (the fog layer is deliberately larger than its card); add it to the `closest(...)` list when running it.
- Optional screenshot slots (`img.slot`) replace mock-ups if the file exists in `assets/`.

## State of the reworked slides

- **Quick survey**: nine questions, large QR (`assets/poll-qr.png`), typed link. The Microsoft Forms poll is live and anonymous: https://forms.cloud.microsoft/r/YVH4rtCybg. Answer options are in `OUTLINE.md`.
- **Code is no longer the bottleneck**: two presses. First: the "Now" bar slides down out of "Before" and its segments resize. Second: the bottleneck graphic (dots streaming into a generated head that fills, shakes, bursts and resets on a 10-second loop).
- **Why structure still matters**: bars fill on entry; three presses reveal option 1, option 2, then a box and tag on option 2 while option 1 dims.
- **The goal**: four blocks, one per press.
- **Menu (three acts)**: acts appear one per press, each with a looping preview.
- **An agent is a loop**: auto-plays and repeats; "Your prompt" enters from the top.
- **The context window**: since 7 Dec a simulated chat sits left of the bar (`chat` in the `meter8` config, `.mchat` styles; "Handoff or delegate" has the same pane via `meter9`; `.split` is the grid, legend and points are moved under both columns with `order`; the two slides share one geometry on purpose: chat 308px, legend at the same y, a block of 87px under it (`.mpts` or `.mafter`), so a change in height on one must be matched on the other). One bar on a 1M-token scale, curves for performance, speed and cost underneath on the same axis, points appearing below, smart zone introduced on its own step, compaction last.
- **Handoff or delegate**: same panel; ends with a subagent bar and the example prompt.

- **Handoff or delegate**: four presses. The handoff file sits between sessions 1 and 2; the subagent bar fills, then empties while a small answer segment lands in session 2. Notes inside the bars say why.
- **One big prompt**: prompt across the top, three presses: "it will return a result", six questions in two columns, the result line.
- **Reach a shared understanding first**: you (`assets/human.png`) and the agent either side of a plan card under CSS fog; three presses clear one row each with a question and answer bubble, the fourth marks it written down.
- **A grilling session** (new): simulated terminal (`grill` scene), four presses: round of three questions with options and a recommended answer, typed answers, a follow-up round, spec written.

- **Understanding → spec → tickets**: five presses. The dark "Vague prompt" box moves to the top left, is greyed and crossed out as grilling and the plan appear, then the question, tickets, dependencies, sessions.
- **A ticket an agent can build**: principles on the left, the example issue appears on one press.
- **Why GitHub**: chain cards arrive one by one; press 1 shows who does each step (planning session with you, fresh build session, a different agent reviews, you merge) and marks the reviewer; press 2 the points and task board.
- **Recap** (new): four steps arrive one by one; press 1 "Why this works" (low context, less to hold in your head, after the fog); press 2 "Next" (the hard-decisions line moved into the first caption of "Why orchestrate" on 7 Dec).
- **Title**: a row of four icons above the rule (helix, clusters, terminal, agent).
- **What the room said** (new, after "Quick survey"): since 7 Dec the survey QR and link sit to the right of the charts (`.pollqr`, in `slide()` in `tools/poll.py`; requested through the "Live survey sync" session). Nine small bar charts written by `tools/poll.py`, answers sorted biggest first, live during the talk (see the runbook). The owner kept "Quick survey" with its QR for now.
- **Code is no longer the bottleneck**, graphic: zeros and ones (23px) stream in; the fill inside the head rises and turns from amber to red (only the fill, not the whole head: the owner corrected that); six kinds of result glyph come out (bar, line, scatter, heatmap, document, check).
- **Levels of automation**: an icon on each step. **Decision gates**: animated on 7 Dec at the owner's request (`.gsl`): stages on entry, gates on press 1, a point per press, and with "Never run more agents than you can review" the bottleneck head on the right (`.gbrain`, reusing the head markup) copes: three robots, a steady fill, a fourth robot that strains it and is taken away (`gfillin`, `gfillbump`, `gshake`, `gb4`). The owner asked that it never bursts here. **Stretching usage**: two tips with icons, the status line and the Cache Tax mod (`/keepwarm`, https://github.com/karanb192/cache-tax). **Resources**: an icon per link, Cache Tax added.
- **Set up the repo** (new): glossary, coding standards, decisions, folder structure on the left; one press shows an example tree and "these are just markdown files and pointers".
- **The repo is the memory**: unchanged. **No one right way** (new): iterate on the workflow, with an example prompt and what comes back. **Levels of automation**: retitled "Then automate, but only what you do again and again".

## Open points for the owner

Decided in a grilling session on 5 Dec: survey sent by Slack on Monday morning (draft in `slack-draft.md`, not sent yet), "Quick survey" stays; no short URL; `--gate` orange darkened to #b04e0a (4.85:1); hard-decisions line on "Recap" stays as one line; "Handoffs live on disk" deleted; "Shared versus personal" cut from the order (file kept); "Small things that help" became "Tips and tricks" (status line, worktrees, skills, plugins and mods, herdr, dictation) before "Cheat sheet"; act 3 renamed "Orchestrating agents"; context-window ending and `human-3` icon confirmed.

- **Source on GitHub** (since 7 Dec, owner's decision, public): this repo's `main` is pushed to the `source` branch of `mjz1/coding-agents-talk` (`origin`, upstream set, so `git push` works). The site stays on that repo's `main`, written only by `tools/publish.sh` from `../coding-agents-talk-site`. Push after each commit. `poll-link.txt` stays out of git.
- **Public slides**: https://mjz1.github.io/coding-agents-talk/ (repo `mjz1/coding-agents-talk`, local checkout `../coding-agents-talk-site`). `tools/publish.sh "message"` copies `deck.html` (as `index.html`), `deck.pdf` and the referenced assets, and pushes. The link is on "Resources and your tricks".
- **PDF**: `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --no-pdf-header-footer --virtual-time-budget=8000 --print-to-pdf=deck.pdf "file://$PWD/deck.html"` gives 36 pages with final reveal states. `deck.pdf` is not in git.
- **Tips and tricks**: rebuilt 7 Dec as eight equal cards, 4 by 2 (`.tricks.eq`, mini-graphics in `.tv`): status line, worktrees, skills, plugins and mods, subagents (the eighth), herdr, Remote Control, dictation. herdr, Remote Control and dictation are animated CSS loops that run only while the slide is on.
- **Timing**: 33 slides; next candidates to cut are not decided.
- **Out of the order, files kept**: Shared versus personal, Levels of automation, Stage 1: a session per ticket, The board (its Remote Control point moved to Tips and tricks). "A grilling session" (was the appendix) is out of the order too since 7 Dec: kept in the roster, not in this presentation.
- **Patterns from 7 Dec**: side callouts that must line up with a part use the `.otr>.tco` rules: zero height, centred on the part with `--dy` (half the connector above it) and a leader of length `--tk` that reaches the part. A stepped terminal mock-up uses `.b5`/`.u5` rows (gone at / arriving on that press, `--w` delay) inside a fixed-height `.tw`; a `.vmid` child with a fixed height needs `flex-shrink:0`, or it shrinks on the presses where its content is shorter. One-shot travel animations are scoped to the press itself (`.slide.ge4:not(.ge5) ...`) so they do not replay when the slide is entered at its last step.
- **Headings**: `h2` now uses the full width (`max-width:none`); every heading fits on one line. Keep new headings to about 50 characters at 42px.
- **Patterns the owner liked on 5 Dec**: an object in the middle that builds one piece per press with callouts on alternating sides (`.tkt` grid on "A ticket an agent can build", reused as `.tkt.repo` on "Set up the repo"); callouts take no row height (`height:0` flex trick). Class names checked against `deck.css` first (`.bot` is the robot, `.top` was avoided).
- **PDF**: simulations print only their first frame; the owner has not said whether that matters.

## Runbook: live survey results on the day

The owner has asked the agent session to run this on the day (Monday 7 Dec 2026). Everything needed is in this section; it was written on 5 Dec after an end-to-end test (a response reached the slide about 1 second after submit).

**How it works.** The survey is a Microsoft Form (https://forms.cloud.microsoft/r/YVH4rtCybg, anonymous). Its public, read-only summary link exposes live counts without sign-in. `tools/poll_watch.py` polls that link every 3 seconds and writes `poll-live.json` in the deck folder. While "What the room said" is on screen, the deck (served over http by `tools/serve.py`, port 8765) fetches that file every 3 seconds, moves the bars and re-sorts answers biggest first. Opened as a file, or with no watcher, the slide shows what was baked in at build time.

**Pieces.**
- `poll-link.txt` (deck folder, one line, not in git): the summary link. If it is missing, get it from Forms while signed in as the owner: open the form, Responses, "...", Share a summary link. The link must contain `AnalyzerToken=` and `id=`. Deleting that link in Forms (the bin icon) breaks the watcher.
- `tools/poll.py`: the question list `Q` (headings, the form's option texts, short labels), the tally, and the slide generator. `tools/poll_watch.py`: the watcher. `tools/serve.py`: the server.
- Do not use the OneDrive workbook (`Coding agents_ quick survey.xlsx`) for live results: it lagged 85 s with Excel for the web open and did not update at all with it closed.

**Rehearsal.** `python3 -u tools/poll_watch.py --simulate 18 60` feeds made-up answers from 18 people over 60 seconds through the same path (the slide says "simulated"), holds for a minute, then restores the built-in slide. It touches nothing in Forms.

**Before the survey is sent out (owner's yes needed for step 1).**
1. Delete any test responses (the form was reset to 0 on 5 Dec; only needed if more tests are submitted). Forms, Responses, "...", Delete all responses. This cannot be undone, so confirm with the owner first, and never do it once real responses are in.
2. Check the link answers: `python3 tools/poll.py "$(cat poll-link.txt)"` prints the count per question. A line starting `!` lists options or answers that differ between the form and `Q` (since 7 Dec it compares the form's own option lists too, so it works with 0 responses), meaning the form was reworded: fix the option text in `Q` in `tools/poll.py`. Then `git checkout src/slides/what-the-room-said.html` if this was only a check.
3. If the form's questions or options are edited in Forms, `Q` must be edited to match (same order, same option wording), then step 2 again.

**Shortly before the talk.**
1. Bake the current numbers in, so the slide is recent even if live fails: `python3 tools/poll.py "$(cat poll-link.txt)" && python3 tools/build.py && python3 tools/check.py`. Commit.
2. Start the server and the watcher. They must keep running for the whole talk, so start them where they will not be stopped when an agent turn or session ends: the owner's own Terminal, or the app's Terminal panel. In the deck folder:
   ```
   python3 tools/serve.py 8765
   python3 -u tools/poll_watch.py
   ```
   If port 8765 is already taken by an older preview server, stop that one first (it may be running an older `serve.py`). `preview_start` name `deck` starts the same server but belongs to the agent session.
3. The owner presents from http://localhost:8765/deck.html in their browser (F for fullscreen). Not from the `deck.html` file: live updates need http.
4. Check: the watcher prints `N responses: ...` within a few seconds; go to "What the room said" and the subtitle reads "N responses · live". Then return to the title slide.

**During the talk.** Nothing to do. Each change prints one watcher line (time, count, leading answer per question). The laptop needs internet.

**If something fails.**
- Subtitle does not say "live": the watcher is not running, or the deck was opened as a file. The slide still shows the baked-in numbers.
- Watcher prints `request failed`: no internet, or the summary link was deleted. It keeps the last good result and retries. Re-create the link (see Pieces) and restart the watcher if needed.
- Watcher prints `the form has N questions, tools/poll.py lists 9`: the form was changed; fix `Q`.
- Last resort: open the summary link itself in a browser tab; it is Forms' own results page and updates within about 2 seconds.

**After the talk.** Stop the watcher (Ctrl-C; it deletes `poll-live.json`) and the server. Close the form to new responses (owner said yes; the public slides link to it). Bake the final numbers in, build, regenerate `deck.pdf`, commit, then `tools/publish.sh "Final survey numbers"`.

## Suggested skills

- `anthropic-skills:built-in-browser` to preview and check slides.
- `impeccable:impeccable` for design work; do not run its launcher without the owner's yes.
