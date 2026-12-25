# -*- coding: utf-8 -*-
# 譯稿檢查。用法：
#   python3 tools/chk_lang.py <ja|ko|id|ceb> u 3-1 3-2 ...     檢查故事 src/<L>/parts/u-3-1.json
#   python3 tools/chk_lang.py <L> c 1-1 1-2 ...                檢查發明卡 src/<L>/parts/l-1-1.json
#   python3 tools/chk_lang.py <L> quiz 3 4                      檢查 src/<L>/quiz03.txt
#   python3 tools/chk_lang.py <L> misc                          檢查 events.txt、meta_<L>.py、maps_<L>.py、ui_<L>.py
import sys, os, re, json, glob, importlib
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT + '/tools'); import langs
lc, kind, ids = sys.argv[1], sys.argv[2], sys.argv[3:]
D = ROOT + '/src/' + lc; bad = []
PH = re.compile(r'\{\{([^|{}]+?)(?:\|([^{}]+?))?\}\}')
HAN = re.compile(r'[\u3400-\u9fff]'); KANA_OK = lc == 'ja'
EN = {}
for f in glob.glob(ROOT + '/src/en/u*.json') + glob.glob(ROOT + '/src/en/l*.json'):
    for o in json.load(open(f, encoding='utf-8')): EN[os.path.basename(f)[0] + o['id']] = o
def strs(v): return v if isinstance(v, list) else [v]
def chk_obj(pfx, i):
    p = '%s/parts/%s-%s.json' % (D, pfx, i); e = EN.get(pfx + i)
    if e is None: bad.append('no such id ' + i); return
    if not os.path.exists(p): bad.append('missing file ' + p); return
    try: o = json.load(open(p, encoding='utf-8'))
    except Exception as x: bad.append('%s bad JSON: %s' % (p, x)); return
    if not isinstance(o, dict): bad.append(p + ' must be one JSON object'); return
    if o.get('id') != i: bad.append('%s id must be %s' % (p, i))
    if set(o) != set(e): bad.append('%s keys differ: missing %s extra %s' % (i, sorted(set(e) - set(o)), sorted(set(o) - set(e))))
    for k, ev in e.items():
        if k not in o or k == 'id': continue
        ov = o[k]
        if type(ov) != type(ev): bad.append('%s.%s type differs' % (i, k)); continue
        if isinstance(ev, list) and len(ov) != len(ev): bad.append('%s.%s has %d items, English has %d' % (i, k, len(ov), len(ev)))
        if k == 'notes':
            for a, b in zip(ov, ev):
                if not (isinstance(a, list) and len(a) == 2 and a[0] == b[0]): bad.append('%s.notes tag must stay %s (keep the Chinese tag character)' % (i, b[0]))
            ov = [a[1] for a in ov if isinstance(a, list) and len(a) == 2]; ev = [b[1] for b in ev]
        ot = ' '.join(map(str, strs(ov))); et = ' '.join(map(str, strs(ev)))
        if not ot.strip() and et.strip(): bad.append('%s.%s is empty' % (i, k))
        er = sorted(m.group(1).strip() for m in PH.finditer(et)); orf = sorted(m.group(1).strip() for m in PH.finditer(ot))
        if er != orf: bad.append('%s.%s verse placeholders differ: English %s, yours %s' % (i, k, er, orf))
        for m in PH.finditer(ot):
            t = langs.reftext(lc, m.group(1))
            if t is None: bad.append('%s.%s bad reference %s' % (i, k, m.group(1)))
            elif m.group(2) and m.group(2).strip() not in t: bad.append('%s.%s partial is not an exact substring of %s: “%s”\n      verse text: %s' % (i, k, m.group(1), m.group(2).strip(), t))
        rest = PH.sub('', ot)
        if '{{' in rest or '}}' in rest: bad.append('%s.%s malformed placeholder' % (i, k))
        if not KANA_OK and HAN.search(rest): bad.append('%s.%s still has Chinese characters: %s' % (i, k, ''.join(sorted(set(HAN.findall(rest))))[:30]))
        if lc == 'ja' and len(rest) > 40 and not re.search(r'[\u3040-\u30ff]', rest): bad.append('%s.%s does not look like Japanese' % (i, k))
        if len(et) > 200 and len(ot) < len(et) * (0.25 if lc in ('ja', 'ko') else 0.6): bad.append('%s.%s looks too short (%d vs English %d chars): do not summarize' % (i, k, len(ot), len(et)))
def quiz(path):
    out = {}; cur = None
    for ln in open(path, encoding='utf-8'):
        ln = ln.strip()
        if not ln or ln.startswith('# '): continue
        if ln.startswith('##'): cur = ln[2:].strip(); out[cur] = []; continue
        out.setdefault(cur, []).append([x.strip() for x in ln.split('|')])
    return out
if kind == 'u':
    for i in ids: chk_obj('u', i)
elif kind == 'c':
    for i in ids: chk_obj('l', i)
elif kind == 'quiz':
    for n in ids:
        n = int(n); p = '%s/quiz%02d.txt' % (D, n)
        if not os.path.exists(p): bad.append('missing ' + p); continue
        q = quiz(p); e = quiz(ROOT + '/src/en/quiz%02d.txt' % n)
        if list(q) != list(e): bad.append('quiz%02d ids/order differ from English' % n)
        for k, rows in q.items():
            if len(rows) != 5: bad.append('quiz %s has %d questions, need 5' % (k, len(rows)))
            for r in rows:
                if len(r) != 4 or len(set(r[1:])) != 3 or not all(r): bad.append('quiz %s bad line (need question|right|wrong|wrong, 3 different answers): %s' % (k, '|'.join(r)))
                if not KANA_OK and HAN.search(''.join(r)): bad.append('quiz %s has Chinese characters: %s' % (k, '|'.join(r)))
elif kind == 'misc':
    sys.path.insert(0, D); sys.path.insert(0, ROOT + '/src/en')
    el = [l for l in open(ROOT + '/src/en/events.txt', encoding='utf-8') if l.strip() and not l.startswith('#')]
    try:
        ll = [l for l in open(D + '/events.txt', encoding='utf-8') if l.strip() and not l.startswith('#')]
        if len(ll) != len(el): bad.append('events.txt has %d lines, need %d' % (len(ll), len(el)))
        for a, b in zip(ll, el):
            if a.count('|') != b.count('|'): bad.append('events.txt line fields differ: ' + a.strip()[:60])
            if not KANA_OK and HAN.search(a): bad.append('events.txt has Chinese: ' + a.strip()[:60])
    except Exception as x: bad.append('events.txt: %s' % x)
    def shape(a, b, path):
        if type(a) != type(b) and not (isinstance(a, (list, tuple)) and isinstance(b, (list, tuple))): bad.append('%s type differs' % path); return
        if isinstance(b, dict):
            if set(a) != set(b): bad.append('%s keys differ' % path); return
            for k in b: shape(a[k], b[k], '%s[%r]' % (path, k))
        elif isinstance(b, (list, tuple)):
            if len(a) != len(b): bad.append('%s length %d, need %d' % (path, len(a), len(b))); return
            for n, (x, y) in enumerate(zip(a, b)): shape(x, y, '%s[%d]' % (path, n))
        elif isinstance(b, str):
            if b.strip() and not a.strip(): bad.append('%s empty' % path)
            if not KANA_OK and HAN.search(a): bad.append('%s has Chinese: %s' % (path, a[:40]))
    try:
        import meta_en; m = importlib.import_module('meta_' + lc); shape(m.ERAS, meta_en.ERAS, 'ERAS'); shape(m.LINES, meta_en.LINES, 'LINES')
    except Exception as x: bad.append('meta_%s.py: %s' % (lc, x))
    try:
        import maps_en; m = importlib.import_module('maps_' + lc); shape(m.M, maps_en.M, 'M')
    except Exception as x: bad.append('maps_%s.py: %s' % (lc, x))
    try:
        import en_ui; u = importlib.import_module('ui_' + lc)
        for nm in ('CODE', 'UI'):
            a = getattr(u, nm); b = getattr(en_ui, nm)
            if [x[0] for x in a] != [x[0] for x in b]: 
                miss = [x[0][:50] for x in b if x[0] not in [y[0] for y in a]]
                bad.append('ui_%s.%s left-hand strings must be identical to en_ui.py, same order (%d vs %d). Missing/changed: %s' % (lc, nm, len(a), len(b), miss[:5]))
            for x in a:
                if not x[1].strip() and x[0].strip(): bad.append('ui %s empty translation for %s' % (nm, x[0][:40]))
                if nm == 'CODE' and (x[1].count("'") % 2 != dict(b)[x[0]].count("'") % 2 if x[0] in dict(b) else False): bad.append('ui CODE quote count parity differs (unescaped apostrophe?): %s' % x[1][:70])
        for nm in ('TITLE', 'SHORT', 'DESC'):
            if not getattr(u, nm, ''): bad.append('ui_%s.%s missing' % (lc, nm))
    except Exception as x: bad.append('ui_%s.py: %s' % (lc, x))
print('\n'.join('!! ' + b for b in bad) if bad else 'OK %s %s %s' % (lc, kind, ' '.join(ids)))
