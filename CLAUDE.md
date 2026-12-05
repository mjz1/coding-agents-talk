# Lab talk deck: coding agents for computational biology

- Start with `HANDOFF.md`: current state, constraints, open points.
- `deck.html` is generated. Edit `src/` (`slides/<slug>.html`, `deck.css`, `deck.js`, `order.txt` for slide order), then run `python3 tools/build.py && python3 tools/check.py`.
- Name slides by title or slug, never by number: numbers shift whenever a slide is added.
- Preview: `preview_start` with name `deck` (no-cache server). After a visual change, run `tools/overflow.js` in the pane.
- Generated images: read `tools/agy-image.sh` and `tools/cut.py` before calling Antigravity. Every candidate goes in `assets/nominees/`; run `python3 tools/nominees.py` after adding any.
- `OUTLINE.md` is the slide-by-slide content record. Update its row when a slide's content changes.
- Commit after each round of changes.
- Live survey results on the day: follow "Runbook: live survey results on the day" in `HANDOFF.md`. `poll-link.txt` (not in git) holds the form's summary link.
