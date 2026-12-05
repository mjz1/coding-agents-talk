# Handoff: lab talk deck on coding agents (talk is Monday 7 Dec 2026)

## Start here

A 36-slide HTML deck for a 30-40 minute lab meeting talk is built, working and committed. The owner is reviewing it slide by slide and dictating notes; apply them. The opening (title to the three-acts menu) and act 1 (loop, context window, handoff or delegate, three rules) have been reworked in detail. Act 2, act 3 and the close have had icons added but no detailed review yet. Act 2 has been reviewed up to "Levels of automation": expect the next notes to start at "Shared versus personal".

Working folder: `/Users/zatzmanm/Documents/presentations/mcpher-pres-dec7`. `CLAUDE.md` has the build, check and preview commands.

## How the owner works

- Dictates with OpenWhispr and pastes long notes covering several slides. Expect transcription slips and looped phrases.
- Make executive decisions and apply changes directly; the owner reviews and cuts afterwards. Propose first only when a request is ambiguous enough that a wrong guess wastes a round.
- Wants brief replies: what changed per slide, then decisions needed.
- Reviews in the browser pane while you work, so reload-dependent checks can race with their key presses. Pause animations with `getAnimations()` when you need a stable frame.
- Default for spawned sessions: Opus 5.5 at medium effort.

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
- **Rest of act 2**, in order: Why GitHub, Recap (new), Set up the repo (new: tree, glossary, coding standards, decisions), The repo is the memory, No one right way (new: iterate on the workflow), Levels of automation, Shared versus personal. "Handoffs live on disk" was dropped from `order.txt` at the owner's request; its file is still in `src/slides/`.

## Open points for the owner

- **Live poll results on the survey slide**: asked of the Forms session, not resolved here. A Forms results page needs sign-in and may not embed.
- **Short URL** for the poll: needs a third-party shortener; the owner has not said whether to make one.
- **Keep-warm plugin** on "Stretching usage": the note says it "pings an idle session before its cache expires", which is a guess. Needs its real name and behaviour.
- **Context window to handoff continuity**: the bar ends at 95k after compaction, then the next slide opens at 800k. Offered to end the context slide back at 800k; no answer yet.
- **Act 3 name** "How I run it": the owner wants the talk less personal; not yet decided for this section.
- **Human icon**: `human-3.png` (curly hair, glasses) was picked from four candidates in `nominees.html`; the owner has not confirmed the choice. It is only used on "Reach a shared understanding first" so far, though the owner wants it throughout.
- **More icons**: title, levels of automation, decision gates, stretching usage and resources are still text-only. `nominees.html` shows every candidate generated so far.
- **Impeccable Stop hook**: flags three known findings (the shrinking code segment, the blurred CLAUDE.md mock-up, the orange gate labels at 4.3:1 contrast). The first two are intentional; the third is the owner's call. Its launcher script has not been approved to run, so no ignores can be saved.
- **Timing**: 36 slides with many stepped reveals in 30-40 minutes is tight. "Shared versus personal" and "Small things that help" are the first to cut.
- **PDF fallback**: print styles exist and are untested.

## Suggested skills

- `anthropic-skills:built-in-browser` to preview and check slides.
- `impeccable:impeccable` for design work; do not run its launcher without the owner's yes.
