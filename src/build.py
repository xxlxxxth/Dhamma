# Builds ../index.html from template.html + data.json
# Run from the repository root:  python3 src/build.py
# The main script is converted with esbuild to older JavaScript (Safari 11 / iOS 11),
# so the site also works on old iPhones (iPhone 8, X) and inside Messenger/Viber.
import json, pathlib, subprocess, shutil
root = pathlib.Path(__file__).resolve().parent
data = json.loads((root / 'data.json').read_text(encoding='utf-8'))
for L in data:
    for c in L['chapters']:
        for i, q in enumerate(c['qs']):
            assert len(q['o']) == 4 and 0 <= q['a'] < 4, (c['id'], i)
# --- version stamps for "changed since you studied it" badges. Spacing/dash-only edits don't count.
import hashlib, re as _re
_norm = lambda x: _re.sub(r'[\s\u2014\u2013\-]+', '', x if isinstance(x, str) else json.dumps(x, ensure_ascii=False, sort_keys=True))
_h = lambda x, n: hashlib.sha1(_norm(x).encode('utf-8')).hexdigest()[:n]
for L in data:
    for c in L['chapters']:
        for q in c['qs']:
            q['hs'] = _h([q.get('p'), q.get('o'), q.get('a'), q.get('e')], 6)
        c['v'] = _h([[q['hs'] for q in c['qs']], c.get('lessons')], 8)
    for x in L.get('exams', []):
        x['v'] = _h(x.get('qs'), 8)
# --- old-question year tags on lessons (official papers only; a card page that an old answer also cites)
_MM = str.maketrans('၀၁၂၃၄၅၆၇၈၉', '0123456789')
def _pages(sx):
    out = set()
    for a, b in _re.findall(r'(\d+)(?:\s*[–-]\s*(\d+))?', str(sx).translate(_MM)):
        a = int(a); b = int(b) if b else a
        if 0 <= b - a < 40: out |= set(range(a, b + 1))
    return out
for L in data:
    ex = []
    for x in L.get('exams', []):
        m = _re.search(r'([၀-၉]{4})', x.get('title', ''))
        if not m or 'လေ့ကျင့်' in x.get('title', ''): continue
        for q in x['qs']:
            if not q.get('pending'): ex.append((m.group(1), _pages(q.get('pg', ''))))
    for c in L['chapters']:
        for ls in c.get('lessons', []):
            cp = set()
            for t, pg in ls['cards']: cp |= _pages(pg)
            ys = sorted({y for y, ep in ex if cp & ep})
            if ys: ls['oq'] = ys
            else: ls.pop('oq', None)
import time
build_id = time.strftime('%Y%m%d%H%M%S')
html = (root / 'template.html').read_text(encoding='utf-8').replace('/*DATA*/', json.dumps(data, ensure_ascii=False)).replace('/*BUILD*/', build_id)
start = html.index("<script>\n(function(){ 'use strict';") + len('<script>\n')
end = html.index('</script>', start)
esb = shutil.which('esbuild') or '/opt/npm-tools/node_modules/esbuild/bin/esbuild'
if pathlib.Path(esb).exists():
    out = subprocess.run([esb, '--target=safari11', '--charset=utf8', '--log-level=warning'],
                         input=html[start:end], capture_output=True, text=True, check=True).stdout
    html = html[:start] + out + html[end:]
    print('converted script for old phones (safari11)')
else:
    print('WARNING: esbuild not found - script NOT converted for old phones')
(root.parent / 'index.html').write_text(html, encoding='utf-8')
print('built index.html')

# --- Answer-length check: the correct option must not give itself away by being much longer.
# (Known leftovers where every wrong option is only a word or two are listed in LEN_OK until their wrong options are filled out from the book.)
LEN_OK = {'ba1-c23#3', 'ba1-c25#9', 'ba1-c27#3'}
longest, flagged, total = 0, [], 0
for L in data:
    for C in L.get('chapters', []):
        for qi, Q in enumerate(C.get('qs', [])):
            if 'o' not in Q: continue
            total += 1
            a = Q['a']; A = len(Q['o'][a]); w = max(len(x) for i, x in enumerate(Q['o']) if i != a)
            if A == max(len(x) for x in Q['o']): longest += 1
            k = f"{C['id']}#{qi}"
            if A >= 1.6 * w and A - w >= 15 and k not in LEN_OK: flagged.append(f"{k} ({A} vs {w})")
print(f'answer-length check: correct is the longest option in {longest}/{total} ({100*longest//max(total,1)}%)')
if flagged:
    print('WARNING: correct answer much longer than the others in', len(flagged), 'question(s):', ', '.join(flagged[:20]))
