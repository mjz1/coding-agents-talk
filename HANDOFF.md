# Handoff: lab talk deck on coding agents (talk is Monday 7 Dec 2026)

## Start here

A 32-slide HTML deck for a 30-40 minute lab meeting talk is built and working. A first design pass (the impeccable skill's `polish`) is done and checked in the browser. The owner has approved the roadmap below. The next job is step 1: build the missing visuals, starting with slide 28, and show that slide to the owner before doing slides 30 and 20. Content was settled through a long interview; do not re-open it unless asked.

Working folder: `/Users/zatzmanm/Documents/presentations/mcpher-pres-dec7`

## Artifacts (read these, they are the source of truth)

- `deck.html`: the whole deck in one file (styles, 32 slides, script). Fixed 1280x720 stage scaled to the window.
- `OUTLINE.md`: slide-by-slide content, settled decisions, survey questions, what is still needed from the owner.
- `deck.backup-pre-polish.html`: the deck as it was before the design pass. Delete once the owner is happy.
- `.claude/launch.json`: preview server config named `deck` (python http.server on port 8765). Open `http://localhost:8765/deck.html`.

## How the deck works

- Keys: right/space next, left back, M menu, F fullscreen, R resets the current simulation.
- Slides with steps: on a slide with `data-steps` or `data-sim`, right-arrow advances the step first, then the slide. Going back lands on the final step.
- Three simulations in the script: `meter` (slides 7-9, context window), CSS-step ticket board (slides 11 and 13), `board` (slide 24, orchestrator board).
- Optional images: `assets/poll-qr.png`, `assets/remote-control.png`, `assets/herdr.png` replace their placeholders automatically if present. These are the only screenshot slots.
- `window.deck.go(i, true)` jumps to slide index i at its final step; useful for checking layout.
- The footer shows the section name, plus `data-stage` where a slide has one (slides 21-24).

## Constraints from the owner

- Audience is a computational biology lab, "a science lab, not a hype lab". Keep the tone sober and descriptive. The original title "Leverage, not slop" was rejected; current title is "Using coding agents for computational biology".
- No speaker notes. No PHI, policy or agent-safety content. All demos are simulated with toy content (a toy scRNA-seq project); nothing from real projects may appear.
- Light background, large type, dark panels only for simulations. Single self-contained HTML file, no network dependencies.
- Design changes are a refinement of the existing look, not a redesign. Keep content, slide order, the three simulations and the keyboard behaviour intact. The owner wants the first 2-3 changes proposed and approved before editing.
- Owner prefers brief replies, and dictates prompts with OpenWhispr, so expect transcription slips ("cloud code" = Claude Code, "Herder" = herdr).

## Design pass: what was done (4 Dec)

- Kickers above headings removed on all slides; other small uppercase labels are sentence case.
- Coloured side stripes replaced: handoff card (9), assumption list (11), stairs (18, now on a ground line), ladder (20, now numbered rungs), decision row (24).
- Glyphs replaced by drawn icons: `.arr` (arrow, `.both` for two-way), `.chev` (footer), a CSS checkbox on slide 14, `.dot` status dots on slide 22, `<kbd>` key caps. Arrows and `›` marks that are text inside mock files, terminals and menu titles were left alone.
- Type scale: every font size is a `--t-*` token (12, 14, 16, 18, 21, 25, 30, 42, 56, 66px). One deliberate exception: the 10px blurred file on slide 16.
- Card grids un-boxed on slides 3, 5, 19, 28, 30, 31 and the callout on 32: open columns under a thin dark rule (`.blk`), text at 30/25px. White boxes are kept for mock-ups of real things (files, tickets, chats, diagram nodes).
- Small fixes: the in-bar meter label "Command output" was clipped and now reads "Output" (legend unchanged); "non-responders" and "lock-in" no longer break across lines; loop diagram boxes widened.
- Content: slide 32 lists OpenWhispr instead of Wispr Flow (outline updated).
- Script changes are two lines only: the footer label and the meter label.
- Checked: no slide overflows at its final step, keys and simulations behave as before, no console errors.

## The impeccable skill: current state

- Installed and listed by the Skill tool as `impeccable:impeccable` (v4.13.1). Invoke it; the relevant playbooks are `reference/polish.md` and `reference/craft-floor.md`.
- Its launcher (`scripts/impeccable context`, also `shot`, `font-fetch`) has no bundled binary and would download and run one. The owner has not approved it. Do not run it without an explicit yes; say context loading did not run and read the project directly. There is no PRODUCT.md or DESIGN.md.
- Remaining conflicts with the skill's floor, all left on purpose: system fonts as the display face (the no-network, single-file constraint rules out fetched fonts), the five boxed steps on slide 15, the four review layers on slide 26 (the orange border on "A person" carries meaning).

## Roadmap (approved by the owner, 4 Dec)

1. **Fill the visual gaps.** 23 of 32 slides already have a diagram, mock-up or simulation. Build, in this order, showing slide 28 for approval before the other two:
   - Slide 28 (Small things that help): keep the three text columns and add a small mock-up under each: a status line, a notification that an agent needs input, a dictated prompt. Toy content only.
   - Slide 30 (What I'm working on next): a small diagram per item (second vendor's agent as reviewer; an orchestrator per repo under a master; a report site or rendered notebooks).
   - Slide 20 (The ladder): the "you are here" marker from the survey that the outline promised and was never built. It needs a way to set the rung on the day (a key or a click), since the survey result is only known live.
   - Maybe slide 10 (Three rules): a small echo of the context meter per rule. Ask first.
   - Leave as text: 3, 19, 31, 32, and 1 and 29 by design.
2. **Balance the layout.** Slides 3, 5, 10, 19, 25, 28, 30, 31 are top-aligned with the lower half empty. Nothing is reserved for that space. Once the visuals are in, centre whatever is still top-heavy.
3. **Owner inputs.** Poll QR saved as `assets/poll-qr.png` (owner creates the Slido or Mentimeter poll). Optional real captures for slides 21 and 22 (`assets/remote-control.png`, `assets/herdr.png`), which must show toy content only.
4. **Timing pass, with the owner.** 32 slides in 30-40 minutes is tight; slides 19 and 28 are marked "Cut" in the outline as the first to drop.
5. **PDF fallback.** Print styles exist but are untested. Test them so there is a backup file for Monday.

New visuals must follow the existing look: `--t-*` type tokens, `.arr` / `.dot` / `kbd` icons, dark panels only for simulated terminals, white boxes only for mock-ups of real things, no coloured side stripes, no label above a heading, no unicode glyphs as icons.

## Other open points

- All four links on slide 32 load (checked 4 Dec).
- Toy numbers (context percentages, 18% doublet rate, cell counts) are invented; only slides 4 and 7 say "illustrative".
- Slide 26 shows "a person" as a fourth review layer, slightly beyond the outline.
- Possibly too punchy for the room: slide 4 heading, slide 29 one-line statement.
- Optional: un-box the four review layers on slide 26 for consistency.

## Gotcha

- The desktop app's preview pane can serve a cached `deck.html` after an edit. Force it with `await fetch('deck.html', {cache: 'reload'}); location.reload()` before judging a change.

## Suggested skills

- `impeccable:impeccable` for further design work.
- `anthropic-skills:built-in-browser` to preview and check slides.
