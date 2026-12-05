#!/usr/bin/env python3
"""Write src/slides/what-the-room-said.html from the survey responses.
  tools/poll.py                 placeholder (no responses yet)
  tools/poll.py responses.xlsx  the file from Microsoft Forms: Responses > Open results in Excel / Download (.xlsx or .csv)
  tools/poll.py --demo          made-up numbers, to check the layout
Columns are matched to questions by their answers, so column order and question wording do not matter. Then run tools/build.py."""
import csv, html, random, re, sys, zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
root = Path(__file__).resolve().parent.parent
Q = [  # (heading on the slide, [(answer as it is in the form, short label)])
    ('Main way of using AI for code', [('chat', 'Chat'), ('editor autocomplete', 'Autocomplete'), ('agent in the editor', 'Agent in editor'), ('agent in the terminal', 'Agent in terminal'), ('several agents in parallel', 'Several agents'), ("I don't", "Don't")]),
    ('How often a coding agent', [('daily', 'Daily'), ('weekly', 'Weekly'), ('rarely', 'Rarely'), ('never', 'Never')]),
    ('More than one agent at once', [('yes', 'Yes'), ('no', 'No')]),
    ('Could explain a context window', [('yes', 'Yes'), ('roughly', 'Roughly'), ('no', 'No')]),
    ('CLAUDE.md or AGENTS.md in the project', [('yes', 'Yes'), ('no', 'No'), ("what's that", "What's that")]),
    ('Starting a big analysis', [('one big prompt', 'One big prompt'), ('ask for a plan first', 'Plan first'), ('written spec or issues', 'Spec or issues'), ("I don't use AI for this", 'No AI')]),
    ('Reviewing agent code', [('line by line', 'Line by line'), ('skim it', 'Skim'), ('only the results', 'Results only'), ("I don't use agents", 'No agents')]),
    ('Biggest frustration', [('it forgets things', 'Forgets things'), ("output I can't trust", "Can't trust output"), ('running out of usage', 'Out of usage'), ('waiting around', 'Waiting'), ("don't know where to start", 'Where to start')]),
    ('Most wanted from this talk', [('how agents work', 'How agents work'), ('structuring the work', 'Structuring work'), ('running several agents', 'Several agents'), ('saving usage', 'Saving usage')]),
]
norm = lambda s: re.sub(r'[^a-z0-9 ]', '', str(s or '').lower().replace('’', '')).strip()

def rows_of(path):
    if path.suffix.lower() == '.csv':
        return list(csv.reader(path.open(newline='', encoding='utf-8-sig')))
    ns = {'m': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
    z = zipfile.ZipFile(path)
    shared = [''.join(t.text or '' for t in si.iter('{%s}t' % ns['m'])) for si in ET.fromstring(z.read('xl/sharedStrings.xml'))] if 'xl/sharedStrings.xml' in z.namelist() else []
    sheet = sorted(n for n in z.namelist() if n.startswith('xl/worksheets/sheet'))[0]
    out = []
    for r in ET.fromstring(z.read(sheet)).iter('{%s}row' % ns['m']):
        row = {}
        for c in r.findall('m:c', ns):
            col = 0
            for ch in re.match(r'[A-Z]+', c.get('r')).group(): col = col * 26 + ord(ch) - 64
            v = c.find('m:v', ns); t = c.get('t')
            row[col - 1] = shared[int(v.text)] if t == 's' and v is not None else ''.join(x.text or '' for x in c.iter('{%s}t' % ns['m'])) if t == 'inlineStr' else (v.text if v is not None else '')
        out.append([row.get(i, '') for i in range(max(row) + 1)] if row else [])
    return out

def tally(rows):
    """One list of counts per question, and the number of responses."""
    body = [r for r in rows[1:] if any(r)]
    width = max(len(r) for r in rows)
    cols = [[norm(r[i]) if i < len(r) else '' for r in body] for i in range(width)]
    counts, taken = [], set()
    for title, opts in Q:
        keys = [norm(a) for a, _ in opts]
        # the column whose answers best fit this question's options; ties (two yes/no questions) go left to right
        best = max((i for i in range(width) if i not in taken), key=lambda i: (sum(v in keys for v in cols[i]) - sum(bool(v) and v not in keys for v in cols[i]), -i))
        taken.add(best)
        counts.append([sum(v == k for v in cols[best]) for k in keys])
    return counts, len(body)

def slide(counts, n, note):
    cards = []
    for qi, (title, opts) in enumerate(Q):
        c = counts[qi] if counts else [0] * len(opts)
        top, tot = max(c + [1]), sum(c)
        bars = ''.join(f'<div class="prow{" top" if tot and v == max(c) else ""}"><span>{html.escape(lab)}</span><i><b style="width:{100 * v / top:.0f}%"></b></i><em>{v if counts else ""}</em></div>' for (_, lab), v in zip(opts, c))
        cards.append(f'    <div class="pq"><h3>{html.escape(title)}</h3>{bars}</div>')
    return f'''<section class="slide" data-sec="Open" data-title="What the room said">
  <h2>What the room said <span class="pn">{note}</span></h2>
  <div class="poll stag{"" if counts else " empty"}">
{chr(10).join(cards)}
  </div>
</section>
'''

arg = sys.argv[1] if len(sys.argv) > 1 else None
if arg == '--demo':
    random.seed(4); counts = [[random.randint(0, 9) for _ in o] for _, o in Q]; n = 14; note = 'made-up numbers, layout check only'
elif arg:
    counts, n = tally(rows_of(Path(arg))); note = f'{n} responses'
else:
    counts, n, note = None, 0, 'responses are added before the talk'
(root / 'src/slides/what-the-room-said.html').write_text(slide(counts, n, note))
print('what-the-room-said.html:', note)
if counts:
    for (t, o), c in zip(Q, counts): print(f'  {t}: ' + ', '.join(f'{l} {v}' for (_, l), v in zip(o, c)))
