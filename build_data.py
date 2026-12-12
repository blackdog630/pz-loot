"""把每日上線名單 (pz-log-YYYY-MM-DD.md) 轉成 data.json"""
import glob, json, re, sys, os
src = sys.argv[1] if len(sys.argv) > 1 else 'logs'
out = sys.argv[2] if len(sys.argv) > 2 else 'data.json'
days, notes = {}, {}
for f in sorted(glob.glob(os.path.join(src, '*.md'))):
    m = re.search(r'(\d{4}-\d\d-\d\d)', os.path.basename(f))
    if not m: continue
    d = m.group(1); t = open(f, encoding='utf-8').read()
    names = []
    for l in t.splitlines():
        if l.startswith('- '):
            n = l[2:].strip()
            if n and n not in names: names.append(n)
    days[d] = names
    note = [l.strip() for l in t.splitlines() if l.strip().startswith('注意')]
    rng = re.search(r'實際讀到：(\S+)', t)
    info = []
    if rng and rng.group(1) not in ('00:00–23:59',): info.append('實際讀到 ' + rng.group(1))
    info += note
    if note: notes[d] = '；'.join(info)
json.dump({'days': days, 'notes': notes}, open(out, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print(f'{len(days)} 天 -> {out}')
