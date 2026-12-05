#!/usr/bin/env python3
"""Rebuild nominees.html: every file in assets/nominees/, with the ones the deck uses (copies in assets/icons/, plus the agent icon) outlined."""
from pathlib import Path
root = Path(__file__).resolve().parent.parent
files = sorted(p.name for p in (root / 'assets/nominees').iterdir() if p.suffix in ('.png', '.jpg'))
used = {p.name for p in (root / 'assets/icons').glob('*.png')} | {'agent-1-light.png', 'human-3.png'}
cards = ''.join(f'<figure class="{"u" if f in used else ""}"><img src="assets/nominees/{f}" alt=""><figcaption>{f}{" · in the deck" if f in used else ""}</figcaption></figure>' for f in files)
(root / 'nominees.html').write_text(f'''<!DOCTYPE html><html lang="en"><meta charset="utf-8"><title>Icon nominees</title>
<style>body{{font:15px -apple-system,Helvetica,Arial,sans-serif;background:#f7f5f0;color:#1a1d21;margin:32px}}h1{{font-size:24px;margin:0 0 6px}}p{{color:#5d646d;margin:0 0 24px}}
main{{display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:18px}}figure{{margin:0;padding:14px;border:1px solid #d9d4c9;border-radius:10px;background:#fff}}
figure.u{{border-color:#0e6f66;box-shadow:0 0 0 2px #0e6f6633}}img{{display:block;width:100%;height:150px;object-fit:contain}}figcaption{{margin-top:10px;font-size:12px;color:#5d646d;word-break:break-all}}</style>
<h1>Icon nominees</h1><p>Everything Antigravity generated for the deck. Green border: currently used in the deck. Files are in assets/nominees/.</p><main>{cards}</main></html>''')
print(len(files), 'nominees')
