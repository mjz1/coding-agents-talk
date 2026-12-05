#!/usr/bin/env python3
"""Static checks on the built deck.html. Exit 1 on an error; warnings do not fail.
Errors: unbalanced tags, a local asset that does not exist, a script that does not parse, duplicate slide titles.
Warnings: a class used in markup that no CSS rule or script mentions."""
import re, subprocess, sys, tempfile
from html.parser import HTMLParser
from pathlib import Path
root = Path(__file__).resolve().parent.parent
html = (root / 'deck.html').read_text()
errors, warns = [], []
VOID = {'meta', 'link', 'img', 'br', 'hr', 'input', 'source', 'path', 'rect', 'circle', 'ellipse', 'line', 'animatemotion', 'use', 'image', 'stop'}
OPTIONAL = {'html', 'head', 'body'}

class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True); self.stack = []; self.classes = set(); self.assets = set(); self.titles = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        for c in (a.get('class') or '').split(): self.classes.add(c)
        for k in ('src', 'href'):
            v = a.get(k)
            if v and not re.match(r'^(https?:|#|data:|mailto:)', v) and tag in ('img', 'image', 'script', 'link'): self.assets.add(v)
        if tag == 'section' and 'data-title' in a: self.titles.append(a['data-title'])
        if tag not in VOID: self.stack.append((tag, self.getpos()[0]))
    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID: self.stack.pop()
    def handle_endtag(self, tag):
        if tag in VOID: return
        if not self.stack or self.stack[-1][0] != tag:
            errors.append(f'line {self.getpos()[0]}: </{tag}> does not match ' + (f'<{self.stack[-1][0]}> opened on line {self.stack[-1][1]}' if self.stack else 'anything'))
            for i in range(len(self.stack) - 1, -1, -1):
                if self.stack[i][0] == tag: del self.stack[i:]; break
        else: self.stack.pop()

body = re.sub(r'<script>.*?</script>', '', html, flags=re.S)   # markup only; templates inside the script are checked by node
p = P(); p.feed(body)
for tag, line in p.stack:
    if tag not in OPTIONAL: errors.append(f'line {line}: <{tag}> is never closed')
OPTIONAL_ASSETS = {'assets/remote-control.png', 'assets/herdr.png', 'assets/status-line.png', 'assets/notification.png', 'assets/dictation.png'}   # screenshot slots; the mock-up shows when absent
for a in sorted(p.assets | set(re.findall(r'url\((assets/[^)]+)\)', html))):
    if not (root / a).exists() and a not in OPTIONAL_ASSETS: errors.append(f'missing asset: {a}')
dup = {t for t in p.titles if p.titles.count(t) > 1}
if dup: errors.append(f'duplicate slide titles: {sorted(dup)}')
js = re.search(r'<script>(.*?)</script>', html, flags=re.S).group(1)
with tempfile.NamedTemporaryFile('w', suffix='.js', delete=False) as f: f.write(js)
r = subprocess.run(['node', '--check', f.name], capture_output=True, text=True)
if r.returncode: errors.append('script does not parse:\n' + r.stderr.strip())
css = re.search(r'<style>(.*?)</style>', html, flags=re.S).group(1)
known = set(re.findall(r'\.(-?[A-Za-z_][\w-]*)', css)) | set(re.findall(r'[\w-]+', js))
for c in sorted(p.classes - known): warns.append(f'class "{c}" is used in markup but no CSS rule or script mentions it')
for w in warns: print('warning:', w)
for e in errors: print('ERROR:', e)
print(f'{len(p.titles)} slides, {len(errors)} errors, {len(warns)} warnings')
sys.exit(1 if errors else 0)
