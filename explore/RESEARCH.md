# How the animated "built with Claude" videos are made, and what fits this talk

Researched 4 Dec 2026 from blog posts and vendor pages (listed at the end), not from the tools' own documentation. Check install commands and licences against the official docs before relying on them.

## Short answer

Those videos are not edited by hand. The agent writes the animation as code, a tool renders the code frame by frame to an MP4, and the creator adds narration and cuts it together. The animation "look" comes from the same things a web page uses: easing curves, staggered reveals, typed text, things moving along paths.

For a live talk in a browser you do not need the render step. The deck already does the same thing natively: its three simulations are code-driven animation, stepped with the arrow keys. `gallery.html` in this folder has six more built that way.

## The tools

| Tool | What you write | Good for | Notes |
|---|---|---|---|
| Remotion | React components, one per scene | The typical YouTube explainer: titles, charts, code, UI mock-ups | The usual choice with Claude Code. Ships "agent skills" (instruction files) so the agent writes correct Remotion code. Preview in Remotion Studio, render from the command line. Source-available with a paid company licence above a small team size; sources disagree on the exact terms |
| HyperFrames (HeyGen) | Plain HTML and CSS | Simple motion graphics, text, diagrams | Apache 2.0, launched 2026, small ecosystem. Closest to how this deck is already built |
| Motion Canvas | TypeScript generator functions | Hand-crafted, tightly timed explainers | MIT. Needs more precise code from the agent |
| Manim (community edition) | Python | Maths and scientific figures in the 3Blue1Brown style | Fits a Python lab; overkill for UI mock-ups |
| VHS (Charm) | A `.tape` script of keystrokes | Repeatable terminal demos as GIF or MP4 | Scripted, so the same every time and safe to stage with toy content |
| asciinema + agg | A real recorded terminal session | Showing a real session | Records text, not video; `agg` converts to GIF and can trim idle time. Records whatever is really on screen |

Typical Remotion setup reported by several guides: `npx create-video@latest`, add the skills (`npx skills add remotion-dev/skills` or the Claude Code plugin), open Claude Code in that folder, describe the video. None of this was run here.

## What I would use for Monday

1. **In-deck simulations (recommended).** Same technique as the videos, no render, no new tools, works offline in the single HTML file, and you control the pace with the arrow keys. Candidates are in `gallery.html`.
2. **A scripted terminal recording (optional).** If you want one real terminal on screen, script it with VHS against a toy repo and embed the MP4. This needs VHS installed and breaks the "single self-contained file" rule (the video would sit in `assets/`).
3. **Remotion or HyperFrames (not for Monday).** Worth it for a standalone video to post afterwards, where there is no presenter to step through it. It is a separate project with its own toolchain, and a pre-rendered clip cannot be paced live.

## Other asset ideas, not built

- Real captures for the existing screenshot slots (slides 21, 22, 28), staged with toy content.
- A short screen recording of herdr switching between spaces, staged with toy content.
- Slide 10: a small echo of the context meter per rule (already on the roadmap as a "maybe").
- Slide 15: animate issue to pull request to review as steps, like the ticket board on slide 13.
- Slide 18: the staircase revealing one step per key press.

## Sources

- https://www.tella.com/blog/how-to-use-remotion-agent-skills-with-claude-code
- https://vloggingpro.com/ai/workflows/agentic-remotion-videos/
- https://beginnersinai.org/animated-explainers-with-code/
- https://apidog.com/blog/claude-code-remotion
- https://www.sabrina.dev/p/claude-remotion-unlocks-unlimited
- https://beginnersinai.org/remotion-vs-motion-canvas-vs-manim/
- https://hyperframes.heygen.com/guides/hyperframes-vs-remotion
- https://www.remotion.dev/docs/compare/motion-canvas
- https://dev.to/andrew-ooo/hyperframes-review-heygens-html-to-video-for-ai-agents-170i
- https://docs.asciinema.org/manual/agg/
- https://docsearch.algolia.com/mcp/docs/repo/charmbracelet/vhs
- https://data-wise.github.io/craft/GIF-RECORDING-WORKFLOW-2026
