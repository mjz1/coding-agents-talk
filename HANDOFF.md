# Handoff: lab talk deck on coding agents (talk is Monday 7 Dec 2026)

## Start here

A 37-slide HTML deck for a 30-40 minute lab meeting talk is built, working and committed. The owner is reviewing it slide by slide and dictating notes; apply them. Reviewed in detail so far: the opening, act 1, and act 2 up to "Levels of automation". Not yet reviewed in detail: "Shared versus personal", all of act 3 ("The ladder" onwards) and the close. Expect the next notes to start around "Levels of automation" or "Shared versus personal", but the owner also goes back to earlier slides.

Working folder: `/Users/zatzmanm/Documents/presentations/mcpher-pres-dec7`. `CLAUDE.md` has the build, check and preview commands. `OUTLINE.md` has the content of every slide; `git log` has what changed in each round.

## How the owner works

- Dictates with OpenWhispr and pastes long notes covering several slides. Expect transcription slips and looped phrases.
- Make executive decisions and apply changes directly; the owner reviews and cuts afterwards. Propose first only when a request is ambiguous enough that a wrong guess wastes a round.
- Wants brief replies: what changed per slide, then decisions needed.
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

- Keys: right/space next, left back, M menu, F fullscreen, R resets the current slide's steps. On the ladder slide, 1 to 6 set "you are here" and 0 clears it.
- Steps: a slide with `data-steps="n"` gets classes `ge1`..`gen` as the presenter advances; `.rev.r1`..`.r4` reveal on those. A slide with `data-sim` is driven by a simulation in `deck.js` (`meter`, `board`, and `scene` for stepped or auto-looping scenes).
- Slide changes cross-fade: the old slide stays under the new one for half a second.
- The menu's act links find their target by `data-title`.
- `.stag` on a container makes its children arrive one after another when the slide opens. `.need` (and `.need.big`) is the labelled-rows list used for principles.
- Checking in the pane: it is often hidden while the owner works elsewhere (`document.visibilityState` is "hidden"), and then transitions and animations freeze and screenshots are stale or blank. Inject `*{transition:none!important;animation:none!important}` to see final states, and say so when an animation could not be watched.
- `tools/overflow.js` should also skip `.fog` (the fog layer is deliberately larger than its card); add it to the `closest(...)` list when running it.
- Optional screenshot slots (`img.slot`) replace mock-ups if the file exists in `assets/`.

## State of the reworked slides

- **Quick survey**: nine questions, large QR (`assets/poll-qr.png`), typed link. The Microsoft Forms poll is live and anonymous: https://forms.cloud.microsoft/r/YVH4rtCybg. Answer options are in `OUTLINE.md`.
- **Code is no longer the bottleneck**: two presses. First: the "Now" bar slides down out of "Before" and its segments resize. Second: the bottleneck graphic (dots streaming into a generated head that fills, shakes, bursts and resets on a 14-second loop).
- **Why structure still matters**: bars fill on entry; three presses reveal option 1, option 2, then a box and tag on option 2 while option 1 dims.
- **The goal**: four blocks, one per press.
- **Menu (three acts)**: acts appear one per press, each with a looping preview.
- **An agent is a loop**: auto-plays and repeats; "Your prompt" enters from the top.
- **The context window**: one bar on a 1M-token scale, curves for performance, speed and cost underneath on the same axis, points appearing below, smart zone introduced on its own step, compaction last.
- **Handoff or delegate**: same panel; ends with a subagent bar and the example prompt.

- **Handoff or delegate**: four presses. The handoff file sits between sessions 1 and 2; the subagent bar fills, then empties while a small answer segment lands in session 2. Notes inside the bars say why.
- **One big prompt**: prompt across the top, three presses: "it will return a result", six questions in two columns, the result line.
- **Reach a shared understanding first**: you (`assets/human.png`) and the agent either side of a plan card under CSS fog; three presses clear one row each with a question and answer bubble, the fourth marks it written down.
- **A grilling session** (new): simulated terminal (`grill` scene), four presses: round of three questions with options and a recommended answer, typed answers, a follow-up round, spec written.

- **Understanding → spec → tickets**: five presses. The dark "Vague prompt" box moves to the top left, is greyed and crossed out as grilling and the plan appear, then the question, tickets, dependencies, sessions.
- **A ticket an agent can build**: principles on the left, the example issue appears on one press.
- **Why GitHub**: chain cards arrive one by one; press 1 shows who does each step (planning session with you, fresh build session, a different agent reviews, you merge) and marks the reviewer; press 2 the points and task board.
- **Recap** (new): four steps arrive one by one; press 1 "Why this works" (low context, less to hold in your head, after the fog); press 2 the hard-decisions line and "Next".
- **Set up the repo** (new): glossary, coding standards, decisions, folder structure on the left; one press shows an example tree and "these are just markdown files and pointers".
- **The repo is the memory**: unchanged. **No one right way** (new): iterate on the workflow, with an example prompt and what comes back. **Levels of automation**: retitled "Then automate, but only what you do again and again".

## Open points for the owner

- **Survey results**: "What the room said" (after "Quick survey") is written by `tools/poll.py` and can update live during the talk; see "On the day" below. The .xlsx reader is tested on a stdlib-built workbook in Forms' column layout, not yet on a real Forms export. The form was revised on 4 Dec (Q1 and Q7 choose any, Q1 gained "Agent in a desktop app", Q6 reworded, Q8 and Q9 ranked): `Q` in `tools/poll.py` has the new Q1 option, but the Q6 and other option wordings were not re-checked against the live form. `poll.py` and the watcher print `!` lines for answers that match no option; fix `Q` if any appear.
- **Short URL** for the poll: needs a third-party shortener; the owner has not said whether to make one.
- **Context window to handoff continuity**: the bar ends at 95k after compaction, then the next slide opens at 800k. Offered to end the context slide back at 800k; no answer yet.
- **Act 3 name** "How I run it": the owner wants the talk less personal; not yet decided for this section.
- **Human icon**: `assets/human.png` is `human-3.png` (curly hair, glasses), picked from four candidates in `nominees.html`; the owner has not confirmed the choice. Used on "Reach a shared understanding first", "Understanding → spec → tickets" and "Why GitHub". The owner wants a human icon throughout; act 3 diagrams (orchestrator, decision gates) do not have it yet.
- **Icons**: title, levels of automation, decision gates (human icon at each gate), stretching usage and resources now have icons; the owner has not reviewed them. New class names must be checked against `deck.css` first (`.who` and `.pr` are taken).
- **Orange gate labels** (`ready-for-human`, 4.3:1 contrast): the owner has not said whether to darken them.
- **Hard decisions**: the owner raised that real analyses still involve hard decisions with no right answer and that the toy example is simple. It is one muted line on the recap for now; the owner was unsure whether it needs more.
- **"Handoffs live on disk"** is out of `order.txt` but its file is kept; delete it if the owner confirms.
- **Timing**: 36 slides (up from 33) with many stepped reveals in 30-40 minutes is tight. "Shared versus personal" and "Small things that help" are the first to cut.
- **PDF fallback**: print styles exist and are untested.

## On the day: live survey results

**Measured 5 Dec: the OneDrive route is too slow for live use.** The workbook `Coding agents_ quick survey.xlsx` now exists in OneDrive and the real export parses with no `!` lines, but a response took about 85 s to reach the Mac with the workbook open in Excel for the web, and did not arrive in 5 minutes with it closed. The owner needs under about 15 s, so another data source is needed (candidate: the form's summary link; not yet examined, sharing it needs the owner's OK). The watcher and slide below work with any file that updates. Three test responses are in the form and need deleting before the survey goes out.

The watcher re-tallies the Forms results workbook as OneDrive syncs it and writes `poll-live.json`; while "What the room said" is on screen the deck fetches that file every 3 seconds and the bars slide to the new values.

Once, before the day (needs the owner, signed in to Forms):
1. In Forms, open the survey, Responses tab, **Open results in Excel**. This creates a workbook named after the form in OneDrive, which Forms keeps updating. On 5 Dec there was no such workbook in `~/Library/CloudStorage/OneDrive-MemorialSloanKetteringCancerCenter`.
2. Find it locally: `ls -t ~/Library/CloudStorage/OneDrive-MemorialSloanKetteringCancerCenter/*.xlsx | head -3`. In Finder, right-click it and choose **Always Keep on This Device**, so it is not an online-only placeholder.
3. Measure the lag: start the watcher (below), submit one response from a phone, note the time, and read the time on the watcher's next `N responses (+1)` line. Nobody has measured this yet. If nothing arrives after a few minutes, open the workbook in Excel for the web once (Forms may only push to it then) and measure again. Delete the test response in Forms afterwards.

During the talk, two terminals in the deck folder:
```
python3 tools/poll_watch.py ~/Library/CloudStorage/OneDrive-MemorialSloanKetteringCancerCenter/<form name>.xlsx
python3 tools/serve.py
```
Then open http://localhost:8765/deck.html. The watcher prints one line per change: time, response count, the leading answer per question. A `!` line means answers that match no option (a reworded option): the slide still runs, those answers are not counted.

What the slide shows: with the watcher running, the subtitle reads "N responses · live". Without it (watcher stopped, workbook not syncing, or `deck.html` opened as a file) the slide keeps what was built in: "responses are added before the talk" with empty striped bars, or the numbers from the last `poll.py` bake. Nothing errors either way. Ctrl-C on the watcher deletes `poll-live.json`; a reload then shows the built-in state.

Fallback: download the responses (Responses tab, Open results in Excel, or Download a copy), then `python3 tools/poll.py <file> && python3 tools/build.py` to bake the numbers in. Do this shortly before the talk anyway, so the built-in state is recent if live updating fails. Last resort (needs internet): open the form's summary link (Responses, Share a summary link) in a browser tab and reload it; it showed new responses within about 2 s when tested on 4 Dec.

## Suggested skills

- `anthropic-skills:built-in-browser` to preview and check slides.
- `impeccable:impeccable` for design work; do not run its launcher without the owner's yes.
