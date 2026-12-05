#!/usr/bin/env python3
"""Keep "What the room said" live during the talk.
  tools/poll_watch.py                      reads the summary link saved in poll-link.txt (one line, not in git)
  tools/poll_watch.py <summary link URL>   Forms: Responses > ... > Share a summary link; answers show within a few seconds
  tools/poll_watch.py --simulate [people, default 18] [seconds, default 60]   made-up answers arriving over time, to rehearse; touches nothing in Forms
  tools/poll_watch.py <Forms results .xlsx or .csv> [seconds between checks, default 2]   slow: OneDrive lags a minute or more
Re-tallies the file (with tools/poll.py's logic) whenever it changes and writes poll-live.json next to deck.html.
While that slide is on screen, the deck served by tools/serve.py fetches the JSON every few seconds and moves the bars.
A half-written, locked or not-yet-downloaded file is skipped: the last good result stays and the next check retries.
Stopping the watcher (Ctrl-C) deletes poll-live.json, so the slide falls back to what was built in."""
import hashlib, json, os, signal, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from poll import Q, live, root, rows_of, tally, tally_web, web

out = root / 'poll-live.json'
stamp = lambda: time.strftime('%H:%M:%S')

def write(data):
    tmp = out.with_suffix('.tmp')
    tmp.write_text(json.dumps(data))
    os.replace(tmp, out)  # atomic: the deck never reads half a file

def summary(counts):
    """The leading option of each question, for the one-line log."""
    return ' | '.join(opts[c.index(max(c))][1] if sum(c) else '-' for (_, opts), (_, c, _) in zip(Q, counts))

def watch_web(url, every=3):
    """Poll the summary link. A failed request keeps the last good result and retries."""
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(0))
    print(f'{stamp()} polling the summary link every {every:g}s -> {out.name} (Ctrl-C stops and restores the built-in slide)', flush=True)
    form, last, last_n, warned = None, None, None, None
    try:
        while True:
            try:
                form = form or web(url, 'form')
                unknown = {}
                counts, n = tally_web(form, web(url), unknown)
                data = live(counts, n, f'{n} responses · live')
                if data != last:
                    write(data); last = data
                    change = '' if last_n is None else f' ({n - last_n:+d})'
                    print(f'{stamp()} {n} responses{change}: {summary(counts)}', flush=True)
                    for t, odd in unknown.items(): print(f'{stamp()}   ! {t}: answers matching no option: {"; ".join(odd)}', flush=True)
                    last_n = n
                warned = None
            except Exception as e:
                if warned != str(e): print(f'{stamp()} request failed ({type(e).__name__}: {e}); keeping the last good result, retrying', flush=True); warned = str(e)
            time.sleep(every)
    except KeyboardInterrupt:
        pass
    finally:
        out.unlink(missing_ok=True)
        print(f'{stamp()} stopped; removed {out.name}')

def simulate(people=18, seconds=60):
    """Made-up respondents arriving at random moments, through the same JSON the slide reads. The slide says "simulated"."""
    import random
    rnd = random.Random()
    multi, ranked = {0, 6}, {7, 8}  # as in the form: questions 1 and 7 are choose-any, 8 and 9 are ranked (and optional)
    lean = [[rnd.uniform(.3, 3) for _ in o] for _, o in Q]  # this room's leanings, so the charts are not flat
    counts = [[0] * len(o) for _, o in Q]; pos = [[[] for _ in o] for _, o in Q]
    def res():
        out = []
        for qi, (_, o) in enumerate(Q):
            if qi in ranked:
                k = len(o); ps = pos[qi]
                out.append(('ranked · bar = points, number = average position', [sum(k - p + 1 for p in x) for x in ps], [f'{sum(x) / len(x):.1f}' if x else '' for x in ps]))
            else:
                out.append(('choose any' if qi in multi else '', counts[qi][:], [str(v) for v in counts[qi]]))
        return out
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(0))
    print(f'{stamp()} simulating {people} people over {seconds:g}s -> {out.name}', flush=True)
    try:
        write(live(res(), 0, '0 responses · simulated'))
        for n in range(1, people + 1):
            time.sleep(rnd.expovariate(people / seconds))
            for qi, (_, o) in enumerate(Q):
                idx = list(range(len(o)))
                if qi in ranked:
                    if rnd.random() < .75:
                        order = sorted(idx, key=lambda j: -lean[qi][j] * rnd.uniform(.4, 1.6))
                        for place, j in enumerate(order): pos[qi][j].append(place + 1)
                elif qi in multi:
                    for j in set(rnd.choices(idx[:-1], lean[qi][:-1], k=rnd.randint(1, 3))): counts[qi][j] += 1
                else:
                    counts[qi][rnd.choices(idx, lean[qi])[0]] += 1
            write(live(res(), n, f'{n} responses · simulated'))
            print(f'{stamp()} {n} responses (+1)', flush=True)
        print(f'{stamp()} everyone has answered; holding for 60s, then removing {out.name}', flush=True)
        time.sleep(60)
    except KeyboardInterrupt:
        pass
    finally:
        out.unlink(missing_ok=True)
        print(f'{stamp()} stopped; removed {out.name}')

def main():
    if len(sys.argv) > 1 and sys.argv[1] == '--simulate':
        return simulate(*(float(x) if '.' in x else int(x) for x in sys.argv[2:4]))
    link = root / 'poll-link.txt'
    arg = sys.argv[1] if len(sys.argv) > 1 else (link.read_text().strip() if link.exists() else '')
    if not arg: sys.exit(__doc__)
    if arg.startswith('http'): return watch_web(arg, float(sys.argv[2]) if len(sys.argv) > 2 else 3)
    src = Path(arg).expanduser()
    every = float(sys.argv[2]) if len(sys.argv) > 2 else 2
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(0))
    print(f'{stamp()} watching {src} every {every:g}s -> {out.name} (Ctrl-C stops and restores the built-in slide)')
    seen, digest, warned, last_n = None, None, None, None
    try:
        while True:
            try:
                st = src.stat(); sig = (st.st_mtime_ns, st.st_size)
            except OSError as e:
                sig = None
                if warned != 'missing': print(f'{stamp()} cannot see the file yet ({e.strerror}); retrying'); warned = 'missing'
            if sig and sig != seen:
                try:
                    data = src.read_bytes()
                    h = hashlib.sha1(data).hexdigest()
                    if h != digest:
                        unknown = {}
                        counts, n = tally(rows_of(src, data), unknown)
                        write(live(counts, n, f'{n} responses · live'))
                        digest = h
                        change = '' if last_n is None else f' ({n - last_n:+d})'
                        print(f'{stamp()} {n} responses{change}: {summary(counts)}', flush=True)
                        for t, odd in unknown.items(): print(f'{stamp()}   ! {t}: answers matching no option: {"; ".join(odd)}')
                        last_n = n
                    seen, warned = sig, None
                except Exception as e:  # half-written, locked, cloud placeholder, not a spreadsheet yet
                    if warned != str(e): print(f'{stamp()} unreadable ({type(e).__name__}: {e}); keeping the last good result, retrying'); warned = str(e)
            time.sleep(every)
    except KeyboardInterrupt:
        pass
    finally:
        out.unlink(missing_ok=True)
        print(f'{stamp()} stopped; removed {out.name}')

if __name__ == '__main__':
    main()
