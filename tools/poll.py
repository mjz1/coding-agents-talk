#!/usr/bin/env python3
"""Write src/slides/what-the-room-said.html from the survey responses.
  tools/poll.py                 placeholder (no responses yet)
  tools/poll.py responses.xlsx  the file from Microsoft Forms: Responses > Open results in Excel / Download (.xlsx or .csv)
  tools/poll.py --demo          made-up numbers, to check the layout
Columns are matched to questions by their answers, so column order and question wording do not matter. Then run tools/build.py.
tools/poll_watch.py imports rows_of, tally and live from here to refresh the slide during the talk."""
import csv, html, io, random, re, sys, zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
root = Path(__file__).resolve().parent.parent
Q = [  # (heading on the slide, [(answer as it is in the form, short label)])
    ('Main way of using AI for code', [('chat', 'Chat'), ('editor autocomplete', 'Autocomplete'), ('agent in the editor', 'Agent in editor'), ('agent in the terminal', 'Agent in terminal'), ('agent in a desktop app', 'Desktop app'), ('several agents in parallel', 'Several agents'), ("I don't", "Don't")]),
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

def rows_of(path, data=None):
    """Rows of the first sheet (.xlsx) or of the .csv. data: the file's bytes, already read."""
    data = Path(path).read_bytes() if data is None else data
    if Path(path).suffix.lower() == '.csv':
        return list(csv.reader(io.StringIO(data.decode('utf-8-sig'), newline='')))
    ns = {'m': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
    z = zipfile.ZipFile(io.BytesIO(data))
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

def tally(rows, unknown=None):
    """Per question: (kind, bar values, labels); and the number of responses.
    unknown: a dict that collects, per question title, answers in its column that match no option (a reworded option in the form).
    Forms puts several answers in one cell joined by ';'. A cell that lists every option is a ranking (first = top)."""
    body = [r for r in rows[1:] if any(r)]
    width = max(len(r) for r in rows)
    cols = [[[x for x in map(norm, str(r[i] if i < len(r) else '').split(';')) if x] for r in body] for i in range(width)]
    out, taken = [], set()
    for title, opts in Q:
        keys = [norm(a) for a, _ in opts]
        # the column whose answers best fit this question's options; ties (two yes/no questions) go left to right
        fit = lambda i: sum(1 if x in keys else -1 for v in cols[i] for x in v)
        best = max((i for i in range(width) if i not in taken), key=lambda i: (fit(i), -i))
        taken.add(best)
        if unknown is not None:
            odd = sorted({x for v in cols[best] for x in v if x not in keys})
            if odd: unknown[title] = odd
        ans = [[x for x in v if x in keys] for v in cols[best]]
        many = [v for v in ans if len(v) > 1]
        if many and all(len(v) == len(keys) for v in many):  # ranking: Borda points for the bar, average position as the number
            full = [v for v in ans if len(v) == len(keys)]
            pts = [sum(len(keys) - v.index(k) for v in full) for k in keys]
            out.append(('ranked · bar = points, number = average position', pts, [f'{sum(v.index(k) + 1 for v in full) / len(full):.1f}' for k in keys]))
        else:
            c = [sum(k in v for v in ans) for k in keys]
            out.append(('choose any' if many else '', c, [str(v) for v in c]))
    return out, len(body)

def bars(res):
    """Per question: (kind, [(label, bar width %, number shown, is top)])."""
    out = []
    for qi, (title, opts) in enumerate(Q):
        kind, c, labs = res[qi] if res else ('', [0] * len(opts), [''] * len(opts))
        top = max(c + [1])
        out.append((kind, [(lab, round(100 * v / top), l, bool(sum(c)) and v == max(c)) for (_, lab), v, l in zip(opts, c, labs)]))
    return out

def live(res, n, note):
    """The tally as JSON-ready data for the slide's live refresh (deck.js reads poll-live.json)."""
    return {'n': n, 'note': note, 'qs': [{'kind': k, 'w': [r[1] for r in rs], 'labs': [r[2] for r in rs], 'top': [r[3] for r in rs]} for k, rs in bars(res)]}

def slide(res, n, note):
    cards = []
    for (title, _), (kind, rows) in zip(Q, bars(res)):
        rank = {j: k + 1 for k, j in enumerate(sorted(range(len(rows)), key=lambda j: -rows[j][1]))}  # biggest bar first; ties keep the form's order
        rows = [r + (rank[j],) for j, r in enumerate(rows)]
        cells = ''.join(f'<div class="prow{" top" if t else ""}" style="order:{o}"><span>{html.escape(lab)}</span><i><b style="width:{w}%"></b></i><em>{l}</em></div>' for lab, w, l, t, o in rows)
        cards.append(f'    <div class="pq"><h3>{html.escape(title)}{f" <small>{kind}</small>" if kind else ""}</h3>{cells}</div>')
    return f'''<section class="slide" data-sec="Open" data-title="What the room said">
  <h2>What the room said <span class="pn">{note}</span></h2>
  <div class="poll stag{"" if res else " empty"}">
{chr(10).join(cards)}
  </div>
</section>
'''

def report(counts, unknown):
    for (t, o), (k, c, labs) in zip(Q, counts): print(f'  {t}{" [" + k + "]" if k else ""}: ' + ', '.join(f'{l} {v}' for (_, l), v in zip(o, labs)))
    for t, odd in unknown.items(): print(f'  ! {t}: answers matching no option (fix Q in tools/poll.py): {"; ".join(odd)}')

if __name__ == '__main__':
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    unknown = {}
    if arg == '--demo':
        random.seed(4); counts = [('', c, [str(v) for v in c]) for c in ([random.randint(0, 9) for _ in o] for _, o in Q)]; n = 14; note = 'made-up numbers, layout check only'
    elif arg:
        counts, n = tally(rows_of(Path(arg)), unknown); note = f'{n} responses'
    else:
        counts, n, note = None, 0, 'responses are added before the talk'
    (root / 'src/slides/what-the-room-said.html').write_text(slide(counts, n, note))
    print('what-the-room-said.html:', note)
    if counts: report(counts, unknown)
