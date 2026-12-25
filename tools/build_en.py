# -*- coding: utf-8 -*-
# 英文版建置。由 build.py 在最後 exec（共用它的變數）。來源在 src/en/；經文用 World English Bible（公有領域）。
# 只有 src/en/ 裡已經譯好的故事和發明卡會出現在英文版，其餘標「Coming soon」。
WEB = os.environ.get('CV_WEB', '/home/claude/web')
if not os.path.isdir(ROOT + '/src/en') or not os.path.exists(WEB + '/bible.en.law.json'):
    print('!! 沒有 src/en 或英文聖經資料，略過英文版')
else:
    sys.path.insert(0, ROOT + '/src/en'); sys.path.insert(0, ROOT + '/tools')
    import meta_en as ME, en_ui
    EAB = {}
    for b in toc:
        for k in (b['azh'], b['zh'], b['aen'], b['en']): EAB[k] = b
    ESH = {}; EV_ = {}; EBAD = []
    def ebook(b):
        if b['shard'] not in ESH: ESH[b['shard']] = json.load(open(WEB + '/bible.en.%s.json' % b['shard'], encoding='utf-8'))
        return ESH[b['shard']][b['id']]
    def everse(b, c, v):
        chs = ebook(b)
        if c < 1 or c > len(chs): return None
        out = []; cur = None
        for para in chs[c - 1]:
            i = 1
            while i < len(para) - 1:
                n, t = para[i], para[i + 1]; i += 2
                if n != 0: cur = n
                if cur == v: out.append(t)
        if not out: return None
        t = re.sub(r'\s*\[[^\]]*\]', '', ' '.join(out))
        return re.sub(r'\s+', ' ', t).strip()
    EREF = re.compile(r'^((?:[123] )?\S+?) ?(\d+):(\d+)(?:-(\d+))?$')
    def egetref(r):
        m = EREF.match(r.strip())
        if not m or m.group(1) not in EAB: EBAD.append(r); return None
        b = EAB[m.group(1)]; c = int(m.group(2)); a = int(m.group(3)); e = int(m.group(4) or a)
        ts = []
        for v in range(a, e + 1):
            t = everse(b, c, v)
            if t is None: EBAD.append(r); return None
            ts.append(t)
        vv = str(a) if a == e else '%d-%d' % (a, e)
        key = '%s %d:%s' % (b['aen'], c, vv)
        EV_[key] = {'n': '%s %d:%s' % ('Psalm' if b['en'] == 'Psalms' else b['en'], c, vv), 't': ' '.join(ts), 'b': b['id'], 'c': c}
        return key
    def eexpand(s):
        def rep(m):
            k = egetref(m.group(1))
            if not k: return m.group(0)
            v = EV_[k]; src = v['t']
            if m.group(2):
                part = m.group(2).strip()
                if part not in src: EBAD.append(m.group(1) + ' not found: ' + part); return m.group(0)
                src = part
            src = src.replace('“', '‘').replace('”', '’')
            if not re.search(r'[.!?’]$', src): src = re.sub(r'[,;:]$', '', src) + '.'
            return '“%s” (%s)' % (src, v['n'])
        return PH.sub(rep, s)
    def eex(o, keys):
        for k in keys:
            if k in o: o[k] = [eexpand(x) for x in o[k]] if isinstance(o[k], list) else eexpand(o[k])
    # 中文來源（取編號、年代、文明線、經文出處）
    ZU = {}; ZC = {}
    for f in sorted(glob.glob(ROOT + '/src/u*.json')):
        for u in json.load(open(f, encoding='utf-8')): ZU[u['id']] = u
    for f in sorted(glob.glob(ROOT + '/src/l*.json')):
        for c in json.load(open(f, encoding='utf-8')): ZC[c['id']] = c
    EQ = {}
    for f in sorted(glob.glob(ROOT + '/src/en/quiz*.txt')):
        cur = None
        for ln in open(f, encoding='utf-8'):
            ln = ln.strip()
            if not ln or ln.startswith('# '): continue
            if ln.startswith('##'): cur = ln[2:].strip(); EQ[cur] = []; continue
            p = [x.strip() for x in ln.split('|')]
            if len(p) != 4 or len(set(p[1:])) != 3: print('!! EN quiz format', cur, ln)
            EQ[cur].append(p)
    eunits = []; eby = {}
    for f in sorted(glob.glob(ROOT + '/src/en/u*.json')):
        for u in json.load(open(f, encoding='utf-8')):
            z = ZU[u['id']]; en_ = int(u['id'].split('-')[0])
            for k in UKEYS + ['discuss', 'notes', 't', 'one']:
                if k not in u: print('!! EN unit missing', u['id'], k)
            eex(u, UKEYS)
            u['range'] = z['range']; u['lines'] = z.get('lines', []); u['cards'] = z.get('cards', [])
            u['refs'] = [k for k in (egetref(r) for r in z['refs']) if k]
            u['q'] = EQ.get(u['id'], [])
            if len(u['q']) != 5: print('!! EN quiz count', u['id'], len(u['q']))
            if len(u['discuss']) != 3: print('!! EN discuss', u['id'])
            eunits.append({'id': u['id'], 'e': en_, 't': u['t'], 'one': u['one'], 'r': u['range'], 'l': u['lines'], 'rf': u['refs']})
            eby.setdefault(en_, []).append(u)
    ecards = []; ebl = {}
    for f in sorted(glob.glob(ROOT + '/src/en/l*.json')):
        for c in json.load(open(f, encoding='utf-8')):
            z = ZC[c['id']]; ln_ = int(c['id'].split('-')[0])
            for k in CKEYS + ['t', 'one', 'when', 'where', 'who', 'notes']:
                if k not in c: print('!! EN card missing', c['id'], k)
            eex(c, CKEYS)
            c['y'] = z['y']; c['era'] = z['era']; c['us'] = z.get('us', [])
            c['refs'] = [k for k in (egetref(r) for r in z['refs']) if k]
            ecards.append({'id': c['id'], 'l': ln_, 't': c['t'], 'one': c['one'], 'y': c['y'], 'w': c['when'], 'e': c['era'], 'us': c['us']})
            ebl.setdefault(ln_, []).append(c)
    euid = set(u['id'] for u in eunits); ecid = set(c['id'] for c in ecards)
    for u in eunits: pass
    for en_, us in eby.items():
        for u in us: u['cards'] = [x for x in u['cards'] if x in ecid]
    for ln_, cs in ebl.items():
        for c in cs: c['us'] = [x for x in c['us'] if x in euid]
    for c in ecards: c['us'] = [x for x in c['us'] if x in euid]
    os.makedirs(ROOT + '/en/data', exist_ok=True)
    for f in glob.glob(ROOT + '/en/data/*.json'): os.remove(f)
    def edump(name, obj): json.dump(obj, open(ROOT + '/en/data/' + name, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    for en_, us in eby.items():
        us.sort(key=lambda u: int(u['id'].split('-')[1])); edump('u%02d.json' % en_, us)
    for ln_, cs in ebl.items():
        cs.sort(key=lambda c: int(c['id'].split('-')[1])); edump('l%02d.json' % ln_, cs)
    eunits.sort(key=lambda u: (u['e'], int(u['id'].split('-')[1]))); ecards.sort(key=lambda c: (c['l'], int(c['id'].split('-')[1])))
    # 長河：英文標題與說明照 src/events.txt 的行序對應
    zl = [l.rstrip('\n') for l in open(ROOT + '/src/events.txt', encoding='utf-8') if l.strip() and not l.startswith('#')]
    el = [l.rstrip('\n') for l in open(ROOT + '/src/en/events.txt', encoding='utf-8') if l.strip() and not l.startswith('#')]
    if len(zl) != len(el): print('!! EN events count', len(zl), len(el))
    EMAP = {}
    for a, b in zip(zl, el):
        p = [x.strip() for x in a.split('|')]; q = [x.strip() for x in (b + '|').split('|')]
        EMAP[(p[0], p[2])] = (q[0], q[1], p[4])
    eevents = []
    zera = None; rawkey = {}
    for ln in open(ROOT + '/src/events.txt', encoding='utf-8'):
        ln = ln.rstrip('\n')
        if not ln.strip() or ln.startswith('# '): continue
        if ln.startswith('#'): zera = int(ln[1:]); continue
        p = [x.strip() for x in ln.split('|')]; rawkey[(zera, p[2])] = p[0]
    for ev in events:
        t, n, ref = EMAP.get((rawkey.get((ev['e'], ev['t'])), ev['t']), (None, None, None))
        if t is None: print('!! EN event missing', ev['t']); continue
        e2 = {'e': ev['e'], 'k': ev['k'], 't': t, 'y': ev['y'], 'id': ev['id']}
        if ev.get('c'): e2['c'] = 1
        if n: e2['n'] = n
        if ref:
            r = egetref(ref)
            if r: e2['r'] = r
        g = ev.get('g')
        if g and ((g[0] == 'u' and g[1] in euid) or (g[0] == 'c' and g[1] in ecid)): e2['g'] = g
        eevents.append(e2)
    elines = [{'n': n, 't': ME.LINES[n][0], 'ic': ic, 'ms': ME.LINES[n][1], 'th': ME.LINES[n][2], 'r': egetref(rf)} for n, t, ic, ms, th, rf in LINES]
    for r in ('Gen 1:28',): egetref(r)
    emeta = {'v': VER, 'eras': [{'n': n, 't': ME.ERAS[n][0], 'yr': ME.ERAS[n][1], 'one': ME.ERAS[n][2], 's': ME.ERAS[n][3], 'c': ME.ERAS[n][4], 'g': ME.ERAS[n][5], 'wh': wh} for n, t, yr, one, s, c, g, wh in ERAS],
             'lines': elines, 'units': eunits, 'cards': ecards}
    # 地圖
    import maps_en as MEN
    emaps = []
    for m in MAPS:
        x = MEN.M[m['id']]
        if len(x['pts']) != len(m['pts']): print('!! EN map pts', m['id'])
        pts = []
        for p, (nm, note), zp in zip(m['pts'], x['pts'], [z for z in MS.M if z['id'] == m['id']][0]['pts']):
            rk = egetref(zp[3]) if zp[3] else ''
            pts.append([p[0], p[1], nm, p[3], note, rk or '', p[6]])
        if len(x['labels']) != len(m['lb']): print('!! EN map labels', m['id'])
        rn = x.get('routes', [])
        emaps.append(dict(m, g=x['g'], t=x['t'], one=x['one'], tip=x.get('tip', ''), pts=pts,
                          lb=[[x['labels'][i]] + b[1:] for i, b in enumerate(m['lb'])],
                          rt=[[r[0], (rn[i] if i < len(rn) else ''), r[2], r[3]] for i, r in enumerate(m['rt'])],
                          us=[u for u in m['us'] if u in euid], cs=[c for c in m['cs'] if c in ecid]))
    edump('meta.json', emeta); edump('events.json', eevents); edump('maps.json', emaps); edump('verses.json', EV_)
    # 樣板
    h = tpl
    for a, b in sorted(en_ui.CODE, key=lambda p: -len(p[0])):
        if a not in h: print('!! EN UI code not found:', a[:50])
        h = h.replace(a, b)
    for a, b in sorted(en_ui.UI, key=lambda p: -len(p[0])):
        if a not in h: print('!! EN UI string not found:', a[:30])
        h = h.replace(a, b)
    for x, y in [('lang="zh-TW"', 'lang="en"'), ('href="favicon.png"', 'href="../favicon.png"'), ('href="apple-touch-icon.png"', 'href="../apple-touch-icon.png"'),
                 ('href="spk.css', 'href="../spk.css'), ('src="tts321.js', 'src="../tts321.js'), ('src="bgm321.js', 'src="../bgm321.js'),
                 ('img/cover.jpg', '../img/cover-en.jpg'), ("icon:'icon-512.png'", "icon:'../icon-512.png'"), ("'version.json?t='", "'../version.json?t='"),
                 ("register('sw.js')", "register('../sw.js')"), ("REF321.init({lang:'tc'})", "REF321.init({lang:'en'})"), ("script:'tc'", "script:null"), ("lang:'zh-TW'", "lang:'en-US'"),
                 ("verseBox('創 1:28')", "verseBox('Gen 1:28')"), ('href="manual.html"', 'href="../manual.html"')]:
        if x not in h: print('!! EN template missing', x)
        h = h.replace(x, y)
    h = h.replace('@@LANGS@@', json.dumps([['繁體中文', '../'], ['简体中文', '../sc/']], ensure_ascii=False)) if 'LCODE' in dir() else h.replace('@@LANGS@@', json.dumps([['繁體中文', '../'], ['简体中文', '../sc/']] + XL('../'), ensure_ascii=False))
    body = re.sub(r'/\*.*?\*/', '', h, flags=re.S)
    left = sorted(set(re.findall(r'[\u3400-\u9fff]+', body)) - set(['經', '史', '思', '考', '繁體中文', '简体中文', '日本語', '曉辰', '晓辰']))
    if left: print('!! EN template still has Chinese:', left[:40])
    h = h.replace('<h1 id="ttl">321 Human Civilization History</h1>', '<h1 id="ttl">321 Civilization</h1>')
    h = h.replace('</style>', '.unit p,.one,.card p{text-align:left}\n</style>', 1)
    open(ROOT + '/en/index.html', 'w', encoding='utf-8').write(h)
    man = json.load(open(ROOT + '/manifest.json', encoding='utf-8'))
    man.update({'name': '321 Human Civilization History', 'short_name': '321 Civilization', 'description': 'See God’s grace in human invention, and God’s kingdom in the steps of history.', 'lang': 'en', 'start_url': './index.html', 'scope': './'})
    for ic in man['icons']: ic['src'] = '../' + ic['src'].replace('../', '')
    json.dump(man, open(ROOT + '/en/manifest.json', 'w', encoding='utf-8'), ensure_ascii=False)
    if EBAD: print('!! EN refs:', sorted(set(EBAD)))
    lf = [f for f in glob.glob(ROOT + '/en/data/*.json') if '{{' in open(f, encoding='utf-8').read()]
    if lf: print('!! EN unexpanded:', lf)
    print('英文版 故事', len(eunits), '發明卡', len(ecards), '長河', len(eevents), '經文', len(EV_))
