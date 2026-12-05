#!/usr/bin/env python3
"""Keep "What the room said" live during the talk.
  tools/poll_watch.py <Forms results .xlsx or .csv> [seconds between checks, default 2]
Re-tallies the file (with tools/poll.py's logic) whenever it changes and writes poll-live.json next to deck.html.
While that slide is on screen, the deck served by tools/serve.py fetches the JSON every few seconds and moves the bars.
A half-written, locked or not-yet-downloaded file is skipped: the last good result stays and the next check retries.
Stopping the watcher (Ctrl-C) deletes poll-live.json, so the slide falls back to what was built in."""
import hashlib, json, os, signal, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from poll import Q, live, root, rows_of, tally

out = root / 'poll-live.json'
stamp = lambda: time.strftime('%H:%M:%S')

def write(data):
    tmp = out.with_suffix('.tmp')
    tmp.write_text(json.dumps(data))
    os.replace(tmp, out)  # atomic: the deck never reads half a file

def summary(counts):
    """The leading option of each question, for the one-line log."""
    return ' | '.join(opts[c.index(max(c))][1] if sum(c) else '-' for (_, opts), (_, c, _) in zip(Q, counts))

def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    src = Path(sys.argv[1]).expanduser()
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
