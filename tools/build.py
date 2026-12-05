#!/usr/bin/env python3
"""Assemble deck.html from src/: shell.html + deck.css + deck.js + slides/<slug>.html in the order of order.txt."""
from pathlib import Path
root = Path(__file__).resolve().parent.parent
src = root / 'src'
order = [l.strip() for l in (src / 'order.txt').read_text().splitlines() if l.strip() and not l.startswith('#')]
on_disk = {p.stem for p in (src / 'slides').glob('*.html')}
missing, unused = [s for s in order if s not in on_disk], sorted(on_disk - set(order))
if missing:
    raise SystemExit(f'order.txt names slides with no file: {missing}')
slides = '\n'.join((src / 'slides' / f'{s}.html').read_text().rstrip('\n') + '\n' for s in order)
out = (src / 'shell.html').read_text()
for mark, text in (('/*{{CSS}}*/\n', (src / 'deck.css').read_text()), ('<!--{{SLIDES}}-->\n', slides), ('/*{{JS}}*/\n', (src / 'deck.js').read_text())):
    assert out.count(mark) == 1, mark
    out = out.replace(mark, text)
(root / 'deck.html').write_text(out)
print(f'deck.html: {len(order)} slides, {len(out) // 1024} KB' + (f' (not in order.txt, left out: {unused})' if unused else ''))
