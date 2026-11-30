# Builds ../index.html from template.html + data.json
# Run from the repository root:  python3 src/build.py
import json, pathlib
root = pathlib.Path(__file__).resolve().parent
data = json.loads((root / 'data.json').read_text(encoding='utf-8'))
for L in data:
    for c in L['chapters']:
        for i, q in enumerate(c['qs']):
            assert len(q['o']) == 4 and 0 <= q['a'] < 4, (c['id'], i)
html = (root / 'template.html').read_text(encoding='utf-8').replace('/*DATA*/', json.dumps(data, ensure_ascii=False))
(root.parent / 'index.html').write_text(html, encoding='utf-8')
print('built index.html')
