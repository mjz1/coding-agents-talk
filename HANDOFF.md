# Handoff: lab talk deck on coding agents (talk is Monday 7 Dec 2026)

## Start here

A 37-slide HTML deck for a 30-40 minute lab meeting talk is built, working and committed (state as of Saturday 5 Dec 2026, end of the second review session). The owner is reviewing it slide by slide and dictating notes; apply them.

- Reviewed in detail: the opening, act 1, and act 2 up to "Levels of automation".
- Not yet reviewed in detail: "Shared versus personal", all of act 3 ("The ladder" onwards) and the close. Expect the next notes there, but the owner also goes back to earlier slides.
- Done on 5 Dec outside the slide-by-slide review: icons on five slides, the bottleneck graphic rework, the new "What the room said" slide and the whole live survey pipeline. The owner has seen a simulation of the live slide and has not yet commented on the new icons.
- On the day the agent session runs the live survey: follow "Runbook: live survey results on the day" below.

Working folder: `/Users/zatzmanm/Documents/presentations/mcpher-pres-dec7`. `CLAUDE.md` has the build, check and preview commands. `OUTLINE.md` has the content of every slide; `git log` has what changed in each round.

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

- Keys: right/space next, left back, M menu, F fullscreen, R resets the current slide's steps. On the ladder slide, 1 to 6 set "you are here" and 0 clears it.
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
- **Title**: a row of four icons above the rule (helix, clusters, terminal, agent).
- **What the room said** (new, after "Quick survey"): nine small bar charts written by `tools/poll.py`, answers sorted biggest first, live during the talk (see the runbook). The owner kept "Quick survey" with its QR for now.
- **Code is no longer the bottleneck**, graphic: zeros and ones (23px) stream in; the fill inside the head rises and turns from amber to red (only the fill, not the whole head: the owner corrected that); six kinds of result glyph come out (bar, line, scatter, heatmap, document, check).
- **Levels of automation**: an icon on each step. **Decision gates**: human icon at each gate (owner: fine for now), three points with icons, centred. **Stretching usage**: two tips with icons, the status line and the Cache Tax mod (`/keepwarm`, https://github.com/karanb192/cache-tax). **Resources**: an icon per link, Cache Tax added.
- **Set up the repo** (new): glossary, coding standards, decisions, folder structure on the left; one press shows an example tree and "these are just markdown files and pointers".
- **The repo is the memory**: unchanged. **No one right way** (new): iterate on the workflow, with an example prompt and what comes back. **Levels of automation**: retitled "Then automate, but only what you do again and again".

## Open points for the owner

- **Survey results**: "What the room said" (after "Quick survey") is written by `tools/poll.py` and updates live from the form's summary link; see "On the day" below. Checked against the live form on 5 Dec: all nine questions and their options match `Q` in `tools/poll.py`.
- **Short URL** for the poll: needs a third-party shortener; the owner has not said whether to make one.
- **Survey timing**: the owner plans to send the survey earlier in the day and also show it updating live. Not decided: when exactly it goes out, and whether "Quick survey" stays once it has.
- **Context window to handoff continuity**: the bar ends at 95k after compaction, then the next slide opens at 800k. Offered to end the context slide back at 800k; no answer yet.
- **Act 3 name** "How I run it": the owner wants the talk less personal; not yet decided for this section.
- **Human icon**: `assets/human.png` is `human-3.png` (curly hair, glasses), picked from four candidates in `nominees.html`; the owner has not confirmed the choice. Used on "Reach a shared understanding first", "Understanding → spec → tickets" and "Why GitHub". The owner wants a human icon throughout; act 3 diagrams (orchestrator, decision gates) do not have it yet.
- **Icons**: title, levels of automation, decision gates (human icon at each gate), stretching usage and resources now have icons; the owner has not reviewed them. New class names must be checked against `deck.css` first (`.who` and `.pr` are taken).
- **Orange gate labels** (`ready-for-human`, 4.3:1 contrast): the owner has not said whether to darken them.
- **Hard decisions**: the owner raised that real analyses still involve hard decisions with no right answer and that the toy example is simple. It is one muted line on the recap for now; the owner was unsure whether it needs more.
- **"Handoffs live on disk"** is out of `order.txt` but its file is kept; delete it if the owner confirms.
- **Timing**: 37 slides (up from 33) with many stepped reveals in 30-40 minutes is tight. "Shared versus personal" and "Small things that help" are the first to cut.
- **PDF fallback**: print styles exist and are untested.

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
2. Check the link answers: `python3 tools/poll.py "$(cat poll-link.txt)"` prints the count per question. A line starting `!` lists answers that match no option, meaning the form was reworded: fix the option text in `Q` in `tools/poll.py`. Then `git checkout src/slides/what-the-room-said.html` if this was only a check.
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

**After the talk.** Stop the watcher (Ctrl-C; it deletes `poll-live.json`) and the server. Optionally bake the final numbers in and commit.

## Suggested skills

- `anthropic-skills:built-in-browser` to preview and check slides.
- `impeccable:impeccable` for design work; do not run its launcher without the owner's yes.
