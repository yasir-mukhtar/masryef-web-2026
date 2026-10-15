"""Print a readable summary of measure_refs.js output files.

Usage: python3 -I summarize_refs.py <site.json> [<site.json> ...]
"""
import json, sys, re
from collections import Counter
for f in sys.argv[1:]:
    d = json.load(open(f))
    print('=' * 100)
    print(d.get('url'), '|', d['title'][:70], '| height', d['height'], '| body', d['bodyBg'], '| html', d['htmlBg'])
    print('-- text styles (family|size|weight|lh|ls|tt) by chars')
    for s in d['textStyles'][:18]:
        print(f"   {s['chars']:6d}  {s['style']:<70} {s['sample'][:40]!r}")
    print('-- headings')
    seen = set()
    for h in d['headings']:
        k = (h['size'], h['weight'], h['ls'], h['lh'])
        if k in seen: continue
        seen.add(k)
        print(f"   {h['tag']:3} {h['size']:>9} w{h['weight']:<4} lh {h['lh']:>9} ls {h['ls']:>9} {h['color']:<22} x{h['x']:<5} w{h['w']:<5} {h['text'][:60]!r}")
    print('-- text colors', d['textColors'][:8])
    print('-- bgs', [(b[0][:60], b[1]) for b in d['bgs'][:12]])
    print('-- buttons')
    seenb = set()
    for b in d['buttons']:
        k = (b['bg'], b['radius'], b['h'])
        if k in seenb: continue
        seenb.add(k)
        print(f"   y{b['y']:<6} h{b['h']:<3} w{b['w']:<4} r{b['radius']:<7} pad {b['pad']:<12} {b['size']} w{b['weight']} bg {b['bg']:<24} fg {b['color']:<22} {b['border']:<28} {b['text'][:24]!r}")
    print('-- radii', d['radii'][:10])
    print('-- shadows', [(s[0][:110], s[1]) for s in d['shadows'][:6]])
    print('-- borders', d['borders'][:6])
    print('-- lefts', d['lefts'][:6], ' rights', d['rights'][:6])
    print('-- rhythm')
    for r in d['rhythm'][:14]:
        print(f"   {r['tag']} {r['size']:>8} gap->{r['nextTag']}:{r['gapToNext']}  secTop->h:{r['sectionTopToHeading']}  secH {r['sectionH']} pad {r['sectionPad']} bg {r['sectionBg']}  {r['text'][:40]!r}")
