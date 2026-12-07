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
    ('How we use AI for code', [('chat', 'Chat'), ('editor autocomplete', 'Autocomplete'), ('agent in the editor', 'Agent in editor'), ('agent in the terminal', 'Agent in terminal'), ('agent in a desktop app', 'Desktop app'), ('several agents in parallel', 'Several agents'), ('orchestrator running several agents', 'Orchestrator'), ("I don't", "Don't")]),
    ('How often a coding agent', [('daily', 'Daily'), ('weekly', 'Weekly'), ('rarely', 'Rarely'), ('never', 'Never')]),
    ('How we use GitHub', [('not at all', 'Not at all'), ('just to store code', 'Store code only'), ('also issues or pull requests', 'Issues or PRs')]),
    ('Could explain a context window', [('yes', 'Yes'), ('roughly', 'Roughly'), ('no', 'No')]),
    ('CLAUDE.md or AGENTS.md in the project', [('yes', 'Yes'), ('no', 'No'), ("what's that", "What's that")]),
    ('Starting a big analysis', [('one big prompt', 'One big prompt'), ('ask for a plan first', 'Plan first'), ('written spec or issues', 'Spec or issues'), ("I don't use AI for this", 'No AI')]),
    ('Reviewing agent code', [('line by line', 'Line by line'), ('skim it', 'Skim'), ('only the results', 'Results only'), ('another agent reviews it', 'Another agent'), ("I don't use agents", 'No agents')]),
    ('Biggest frustration', [('it forgets things', 'Forgets things'), ("output I can't trust", "Can't trust output"), ('running out of usage', 'Out of usage'), ('waiting around', 'Waiting'), ("don't know where to start", 'Where to start'), ("organizing the agent's work", 'Organizing work')]),
    ('Most want to learn', [('understand what the agent is doing', 'Understand agents'), ('plan and structure an analysis', 'Structure analyses'), ('run several agents at once', 'Run several'), ('make my usage go further', 'Stretch usage'), ('check and trust its output', 'Trust its output'), ('keep it on track in long sessions', 'Keep on track')]),
]
FORM = 'https://forms.cloud.microsoft/r/YVH4rtCybg'  # the survey itself; its QR is assets/poll-qr.png, shown beside the results so people can still answer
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
            out.append(('ranked · number = average rank', pts, [f'{sum(v.index(k) + 1 for v in full) / len(full):.1f}' for k in keys]))
        else:
            c = [sum(k in v for v in ans) for k in keys]
            out.append(('choose any' if many else '', c, [str(v) for v in c]))
    return out, len(body)

def web(url, what='agg'):
    """Read the form's summary link (Forms: Responses > ... > Share a summary link) without signing in.
    what='form' gives the questions and their options, 'agg' the current counts (updates within seconds of a response)."""
    import json, urllib.parse, urllib.request
    q = urllib.parse.parse_qs(urllib.parse.urlparse(url).query)
    base = f"https://forms.cloud.microsoft/formapi/api/analysisForms('{q['id'][0]}')"
    path = '/GetAggregateSurveyData' if what == 'agg' else '?$expand=questions($expand=choices)'
    req = urllib.request.Request(base + path, headers={'AnalyzerToken': q['AnalyzerToken'][0], 'Accept': 'application/json'})
    return json.load(urllib.request.urlopen(req, timeout=10))

def tally_web(form, agg, unknown=None):
    """The same result as tally(), from the summary link's data. Questions are taken in the form's order."""
    import json
    qs = sorted(form['questions'], key=lambda q: q['order'])
    data = {v['columnPropertyName']: v for v in agg['value']}
    n = next((v['summaryData']['count'] for v in agg['value'] if v['aggregationDataType'] == 'summaryData'), 0)
    if len(qs) != len(Q): raise ValueError(f'the form has {len(qs)} questions, tools/poll.py lists {len(Q)}')
    out = []
    for (title, opts), fq in zip(Q, qs):
        keys = [norm(a) for a, _ in opts]
        d = data.get(fq['id'], {})
        if fq['type'] == 'Question.Ranking':  # Borda points for the bar, average position as the number
            name = {c['id']: norm(c['displayText']) for c in fq['choices']}
            got = {name.get(r['id'], str(r['id'])): r['rankingCount'] for r in d.get('rankingData') or []}
            pts = [sum((len(keys) - rc['rank'] + 1) * rc['count'] for rc in got.get(k, [])) for k in keys]
            avg = [(sum(rc['rank'] * rc['count'] for rc in got.get(k, [])), sum(rc['count'] for rc in got.get(k, []))) for k in keys]
            out.append(('ranked · number = average rank', pts, [f'{s / c:.1f}' if c else '' for s, c in avg]))
        else:
            got = {norm(c['id']): c['count'] for c in d.get('formChoiceData') or []}
            c = [got.get(k, 0) for k in keys]
            out.append(('choose any' if json.loads(fq.get('questionInfo') or '{}').get('ChoiceType') == 2 else '', c, [str(v) for v in c]))
        odd = sorted(k for k in got if k not in keys)
        if odd and unknown is not None: unknown[title] = odd
    return out, n

def form_diff(form):
    """Per question title: options in Q that the form does not have, and the reverse. Catches a reworded form before any response exists."""
    import json
    out = {}
    for (title, opts), fq in zip(Q, sorted(form['questions'], key=lambda q: q['order'])):
        info = json.loads(fq.get('questionInfo') or '{}')
        have = [norm(c.get('Description') or c.get('displayText') or '') for c in (info.get('Choices') or fq.get('choices') or [])]
        keys = [norm(a) for a, _ in opts]
        odd = [k for k in keys if k not in have] + [h for h in have if h not in keys]
        if odd: out[title] = odd
    return out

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
  <div class="pollw">
  <div class="poll stag{"" if res else " empty"}">
{chr(10).join(cards)}
  </div>
  <div class="pollqr"><b>Not answered yet?</b><img src="assets/poll-qr.png" alt="QR code for the survey"><a href="{FORM}">{FORM.split("//")[1].replace("/r/", "<br>/r/")}</a><span>Answers appear here live.</span></div>
  </div>
</section>
'''

def report(counts, unknown):
    for (t, o), (k, c, labs) in zip(Q, counts): print(f'  {t}{" [" + k + "]" if k else ""}: ' + ', '.join(f'{l} {v}' for (_, l), v in zip(o, labs)))
    for t, odd in unknown.items(): print(f'  ! {t}: options or answers that differ between the form and Q (fix Q in tools/poll.py): {"; ".join(odd)}')

if __name__ == '__main__':
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    unknown = {}
    if arg == '--demo':
        random.seed(4); counts = [('', c, [str(v) for v in c]) for c in ([random.randint(0, 9) for _ in o] for _, o in Q)]; n = 14; note = 'made-up numbers, layout check only'
    elif arg and arg.startswith('http'):
        form = web(arg, 'form'); counts, n = tally_web(form, web(arg), unknown); note = f'{n} responses'
        for title, odd in form_diff(form).items(): unknown[title] = sorted(set(unknown.get(title, []) + odd))
    elif arg:
        counts, n = tally(rows_of(Path(arg)), unknown); note = f'{n} responses'
    else:
        counts, n, note = None, 0, 'responses are added before the talk'
    (root / 'src/slides/what-the-room-said.html').write_text(slide(counts, n, note))
    print('what-the-room-said.html:', note)
    if counts: report(counts, unknown)
