# -*- coding: utf-8 -*-
"""321人類文明史 資料建置：src/ -> data/、index.html、sw.js、version.json
用法：python3 tools/build.py [和合本資料夾]   （預設 /home/claude/cuv，取自 321互動聖經 repo 的 bible.zh.*.json 與 toc.json）
經文一律由和合本資料機械取出，不手打。{{書 章:節}} 取整節；{{書 章:節|其中一段}} 取節內的一段（會核對確實在經文裡）。"""
import sys, json, re, os, glob, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CUV = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/cuv'
VER = os.environ.get('CV_VER') or ('1.0.' + time.strftime('%Y%m%d%H%M'))

# 時代：編號、名稱、年代、一句話、救恩主軸、人類文明、神作為的亮點、對應 321世界歷史的時代
ERAS = [
 (1, '起初', '創世記一至十一章', '神創造，人受託管理；人墮落，神仍施恩。', '創造、墮落、洪水、巴別', '耕種、畜牧、樂器、銅鐵', '恩典保守人類', 1),
 (2, '列祖與古文明', '約主前 3500–1500 年', '人在大河邊建造文明，神呼召一個人賜福萬族。', '亞伯拉罕蒙召、約瑟治理埃及', '文字、車輪、金字塔、法典', '萬族蒙福的應許', 2),
 (3, '出埃及與律法', '約主前 1500–1050 年', '神救贖一個民族，把祂的話寫下來。', '出埃及、西奈之約、士師', '字母、冶鐵、甲骨文', '神賜律法，寫下祂的話', 3),
 (4, '王國與先知', '約主前 1050–586 年', '神立大衛的約，先知指向那要來的王。', '大衛、聖殿、先知', '字母傳播、希西家水道、西周禮樂', '彌賽亞的預言', 4),
 (5, '被擄與預備', '主前 586–主前 5 年', '神的百姓分散各地，世界正被預備。', '被擄、歸回、七十士譯本', '希臘哲學與科學、孔子、羅馬道路、絲路', '語言與道路為福音鋪路', 6),
 (6, '基督與初代教會', '約主前 5–主後 313 年', '時候滿足，神差遣祂的兒子；教會在逼迫中成長。', '道成肉身、十架、復活、五旬節', '羅馬工程、冊子本、蔡倫改良造紙', '時候滿足', 7),
 (7, '帝國與信仰', '313–1000 年', '帝國興衰，神保守祂的話與祂的教會。', '大公會議、修道院、景教入唐', '抄經保存典籍、阿拉伯科學、印度數字與零', '黑暗中保守真理', 8),
 (8, '中世紀', '1000–1453 年', '大學與教堂興起，改革的種子已經撒下。', '修會復興、改革先聲', '大學、活字、指南針、機械鐘', '預備改教的工具', 9),
 (9, '改教與大航海', '1453–1650 年', '聖經回到百姓手中，世界連成一片。', '宗教改革、譯經、差傳', '古騰堡印刷、哥白尼、伽利略', '聖經回到百姓手中', 10),
 (10, '科學與大復興', '1650–1800 年', '人探索自然的定律，聖靈更新人心。', '敬虔運動、衛理復興', '牛頓力學、蒸汽機、牛痘疫苗', '復興更新社會', 11),
 (11, '工業與宣教', '1800–1914 年', '機器改變世界，福音傳到地極。', '宣教大世紀、廢奴運動', '鐵路、電報、電燈、微生物學', '福音傳到地極', 11),
 (12, '全球化與盼望', '1914 年至今', '人的能力空前，人的需要也空前；主必再來。', '聖經翻譯、全球教會、主再來的盼望', '飛機、電腦、網路、太空、基因、人工智能', '使命與儆醒', 12),
]
# 文明線：編號、名稱、圖示、代表里程碑、屬靈主題、主題經文
LINES = [
 (1, '文字與傳播', '✍', '楔形文字、字母、紙、印刷、網路', '道與話語', '約 1:1'),
 (2, '天文與曆法', '🌌', '曆法、哥白尼、望遠鏡、太空望遠鏡', '諸天述說神的榮耀', '詩 19:1'),
 (3, '數學', '🔢', '計數、幾何、零、微積分', '創造的秩序', '林前 14:33'),
 (4, '物理與化學', '⚛', '槓桿、力學、電磁、原子', '萬有靠祂而立', '西 1:17'),
 (5, '生命與醫藥', '⚕', '草藥、醫院、疫苗、抗生素、基因', '憐憫與醫治', '太 14:14'),
 (6, '農業與糧食', '🌾', '耕種、灌溉、輪作、綠色革命', '日用的飲食', '太 6:11'),
 (7, '能源與機械', '⚙', '火、水車、蒸汽、電力、核能', '能力與節制', '亞 4:6'),
 (8, '交通與航海', '⛵', '車輪、道路、羅盤、鐵路、飛機', '往普天下去', '可 16:15'),
 (9, '建築與城市', '🏛', '金字塔、聖殿、大教堂、摩天樓', '巴別塔與神的殿', '詩 127:1'),
 (10, '藝術與音樂', '🎵', '詩篇、記譜法、巴哈、韓德爾', '敬拜與美', '詩 150:6'),
 (11, '法律與公義', '⚖', '十誡、法典、人權觀念、廢奴', '公平與憐憫', '彌 6:8'),
 (12, '教育與學問', '🎓', '會堂、書院、大學、主日學、女子教育', '敬畏耶和華是智慧的開端', '箴 9:10'),
]
toc = json.load(open(CUV + '/toc.json', encoding='utf-8'))
AB = {}
for b in toc:
    AB[b['azh']] = b; AB[b['zh']] = b
SH = {}
def book(b):
    if b['shard'] not in SH:
        SH[b['shard']] = json.load(open(CUV + '/bible.zh.%s.json' % b['shard'], encoding='utf-8')) if os.path.exists(CUV + '/bible.zh.%s.json' % b['shard']) else json.load(open(CUV + '/%s.json' % b['shard'], encoding='utf-8'))
    return SH[b['shard']][b['id']]
def clean(t):
    t = re.sub(r'〔[^〕]*〕', '', t)
    return re.sub(r'\s+', '', t)
def verse(b, c, v):
    chs = book(b)
    if c < 1 or c > len(chs): return None
    out = []; cur = None
    for para in chs[c - 1]:
        i = 1
        while i < len(para) - 1:
            n, t = para[i], para[i + 1]; i += 2
            if n != 0: cur = n
            if cur == v: out.append(t)
    return clean(''.join(out)) if out else None
REF = re.compile(r'^(\S+?) ?(\d+):(\d+)(?:-(\d+))?$')
VERSES = {}; BAD = []
def getref(r):
    m = REF.match(r.strip())
    if not m or m.group(1) not in AB: BAD.append(r); return None
    b = AB[m.group(1)]; c = int(m.group(2)); a = int(m.group(3)); e = int(m.group(4) or a)
    ts = []
    for v in range(a, e + 1):
        t = verse(b, c, v)
        if t is None: BAD.append(r); return None
        ts.append(t)
    unit = '篇' if b['zh'] == '詩篇' else '章'
    name = '%s%d%s%s節' % (b['zh'], c, unit, (str(a) if a == e else '%d-%d' % (a, e)))
    key = '%s %d:%s' % (b['azh'], c, (str(a) if a == e else '%d-%d' % (a, e)))
    VERSES[key] = {'n': name, 't': ''.join(ts), 'b': b['id'], 'c': c}
    return key
def requote(src):
    out = []; d = 1; st = []
    for ch in src:
        if ch in '「『':
            c = '『' if d % 2 else '「'; out.append(c); st.append(c); d += 1
        elif ch in '」』':
            if st:
                o = st.pop(); d -= 1; out.append('』' if o == '『' else '」')
        else: out.append(ch)
    while st:
        o = st.pop(); out.append('』' if o == '『' else '」')
    t = ''.join(out)
    t = re.sub(r'[，；：、]$', '。', t)
    t = re.sub(r'[，；：、]([』」]+)$', r'。\1', t)
    return t
PH = re.compile(r'\{\{([^}|]+)(?:\|([^}]+))?\}\}')
def expand(s):
    def rep(m):
        k = getref(m.group(1))
        if not k: return m.group(0)
        v = VERSES[k]; src = v['t']
        if m.group(2):
            part = m.group(2).strip()
            if part not in src:
                BAD.append(m.group(1) + ' 找不到這一段：' + part); return m.group(0)
            src = part
        t = requote(src)
        if not re.search(r'[。！？』」]$', t): t += '。'
        return '「%s」（%s）' % (t, v['n'])
    return PH.sub(rep, s)
def ex_all(o, keys):
    for k in keys:
        if k not in o: print('!! 缺欄位', o.get('id'), k); continue
        o[k] = [expand(x) for x in o[k]] if isinstance(o[k], list) else expand(o[k])

# ── 故事 ──
QUIZ = {}
for f in sorted(glob.glob(ROOT + '/src/quiz*.txt')):
    cur = None
    for ln in open(f, encoding='utf-8'):
        ln = ln.strip()
        if not ln or ln.startswith('# '): continue
        if ln.startswith('##'): cur = ln[2:].strip(); QUIZ[cur] = []; continue
        p = [x.strip() for x in ln.split('|')]
        if len(p) != 4 or len(set(p[1:])) != 3: print('!! 題目格式', cur, ln)
        QUIZ[cur].append(p)
UKEYS = ['story', 'world', 'god', 'civ', 'word', 'light', 'practice', 'ask', 'pray']
units_idx = []; by_era = {}
for f in sorted(glob.glob(ROOT + '/src/u*.json')):
    en = int(re.search(r'u(\d+)', os.path.basename(f)).group(1))
    for u in json.load(open(f, encoding='utf-8')):
        ex_all(u, UKEYS)
        u['q'] = QUIZ.get(u['id'], [])
        if QUIZ and len(u['q']) != 5: print('!! 題數不是五題', u['id'], len(u['q']))
        u['refs'] = [k for k in (getref(r) for r in u['refs']) if k]
        if len(u['discuss']) != 3: print('!! 討論題不是三題', u['id'])
        n = sum(len(x) for x in u['story']) + sum(len(u[k]) for k in ('world', 'god', 'civ', 'word', 'light'))
        print(u['id'], u['t'], n, '字')
        units_idx.append({'id': u['id'], 'e': en, 't': u['t'], 'one': u['one'], 'r': u['range'], 'l': u.get('lines', []), 'rf': u['refs']})
        by_era.setdefault(en, []).append(u)
os.makedirs(ROOT + '/data', exist_ok=True)
for f in glob.glob(ROOT + '/data/*.json'): os.remove(f)
for en, us in by_era.items():
    us.sort(key=lambda u: int(u['id'].split('-')[1]))
    json.dump(us, open(ROOT + '/data/u%02d.json' % en, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
units_idx.sort(key=lambda u: (u['e'], int(u['id'].split('-')[1])))
# ── 發明卡 ──
CKEYS = ['need', 'break', 'bless', 'shadow', 'kingdom', 'steward']
cards_idx = []; by_line = {}
for f in sorted(glob.glob(ROOT + '/src/l*.json')):
    ln = int(re.search(r'l(\d+)', os.path.basename(f)).group(1))
    for c in json.load(open(f, encoding='utf-8')):
        ex_all(c, CKEYS)
        c['refs'] = [k for k in (getref(r) for r in c['refs']) if k]
        n = sum(len(c[k]) for k in CKEYS)
        print('卡', c['id'], c['t'], n, '字')
        cards_idx.append({'id': c['id'], 'l': ln, 't': c['t'], 'one': c['one'], 'y': c['y'], 'w': c['when'], 'e': c['era'], 'us': c.get('us', [])})
        by_line.setdefault(ln, []).append(c)
for ln, cs in by_line.items():
    json.dump(cs, open(ROOT + '/data/l%02d.json' % ln, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
uids = set(u['id'] for u in units_idx); cids = set(c['id'] for c in cards_idx)
for c in cards_idx:
    for x in c['us']:
        if x not in uids: print('!! 發明卡找不到故事', c['id'], x)
for f in glob.glob(ROOT + '/data/u*.json'):
    for u in json.load(open(f, encoding='utf-8')):
        for x in u.get('cards', []):
            if x not in cids: print('!! 故事找不到發明卡', u['id'], x)
# ── 長河 ──
events = []; era = None; seq = 0
for ln in open(ROOT + '/src/events.txt', encoding='utf-8'):
    ln = ln.rstrip('\n')
    if not ln.strip() or ln.startswith('# '): continue
    if ln.startswith('#'): era = int(ln[1:]); continue
    p = [x.strip() for x in ln.split('|')]
    if len(p) != 6 or p[1] not in 'sc': print('!! 長河格式', ln); continue
    ys, k, title, note, ref, link = p
    ev = {'e': era, 'k': k, 't': title, 'o': seq}; seq += 1
    if note: ev['n'] = note
    if ys == '?': ev['y'] = None
    else:
        if ys[0] == '~': ev['c'] = 1; ys = ys[1:]
        ev['y'] = int(ys)
    if ref:
        r = getref(ref)
        if r: ev['r'] = r
    if link:
        kind, tid = link.split(':')
        if (kind == 'u' and tid not in uids) or (kind == 'c' and tid not in cids): print('!! 長河連結找不到', ln)
        else: ev['g'] = [kind, tid]
    events.append(ev)
events.sort(key=lambda ev: (ev['e'], ev['y'] if ev['y'] is not None else (-99999 if ev['e'] == 1 else 99999), ev['o']))
for n, ev in enumerate(events): ev['id'] = n; del ev['o']
lines = []
for n, t, ic, ms, th, rf in LINES:
    lines.append({'n': n, 't': t, 'ic': ic, 'ms': ms, 'th': th, 'r': getref(rf)})
for r in ('創 1:28', '啟 11:15', '徒 17:26', '但 2:21', '出 31:3'): getref(r)
meta = {'v': VER, 'eras': [{'n': n, 't': t, 'yr': yr, 'one': one, 's': s, 'c': c, 'g': g, 'wh': wh} for n, t, yr, one, s, c, g, wh in ERAS],
        'lines': lines, 'units': units_idx, 'cards': cards_idx}
json.dump(meta, open(ROOT + '/data/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
json.dump(events, open(ROOT + '/data/events.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
# ── 地圖 ──
import math
sys.path.insert(0, ROOT + '/src'); import maps_src as MS
MLAND = json.load(open(ROOT + '/src/mapland.json'))
MAPS = []
for m in MS.M:
    w_, s_, e_, n_ = m['bb']; c_ = math.cos(math.radians((s_ + n_) / 2)); k_ = 600.0 / ((e_ - w_) * c_)
    def pj(lon, lat, w_=w_, n_=n_, c_=c_, k_=k_): return [round((lon - w_) * c_ * k_, 1), round((n_ - lat) * k_, 1)]
    def ll(q): return MS.P[q][1:] if isinstance(q, str) else q
    def path(seq, pj=pj, ll=ll): return 'M' + 'L'.join('%s,%s' % tuple(pj(*ll(q))) for q in seq)
    pts = []
    for q, a, note, ref, yr in m['pts']:
        x, y = pj(*MS.P[q][1:]); rk = getref(ref) if ref else ''
        pts.append([x, y, MS.P[q][0], a, note, rk or '', yr])
    for u in m['us']:
        if u not in uids: print('!! 地圖找不到故事', m['id'], u)
    for c in m.get('cs', []):
        if c not in cids: print('!! 地圖找不到發明卡', m['id'], c)
    MAPS.append({'id': m['id'], 'g': m['g'], 't': m['t'], 'one': m['one'], 'h': round((n_ - s_) * k_), 'land': MLAND[m['id']],
                 'rv': [path(r) for r in m['rivers']], 'lb': [[t] + pj(a, b) for t, a, b in m['labels']],
                 'rt': [[l, nm, path(seq), d] for l, nm, seq, d in m['routes']],
                 'pts': pts, 'us': m['us'], 'cs': m.get('cs', []), 'tip': m.get('tip', ''), 'big': 1 if m.get('big') else 0})
json.dump(MAPS, open(ROOT + '/data/maps.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
json.dump(VERSES, open(ROOT + '/data/verses.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
open(ROOT + '/version.json', 'w').write('{"v":"%s"}' % VER)
tpl = open(ROOT + '/tools/index.html', encoding='utf-8').read().replace('@@VER@@', VER)
sys.path.insert(0, ROOT + '/tools')
import langs as LG
XLANGS = [x for x in LG.ORDER if os.path.exists(ROOT + '/src/%s/ui_%s.py' % (x, x)) and not os.environ.get('CV_NOX')]
XL = lambda pre: [[LG.L[x]['name'], pre + x + '/'] for x in XLANGS]
open(ROOT + '/index.html', 'w', encoding='utf-8').write(tpl.replace('@@LANGS@@', json.dumps([['简体中文', 'sc/'], ['English', 'en/']] + XL(''), ensure_ascii=False)))
dfiles = ''.join("'data/%s'," % os.path.basename(f) for f in sorted(glob.glob(ROOT + '/data/[ul]*.json')))
open(ROOT + '/sw.js', 'w', encoding='utf-8').write(open(ROOT + '/tools/sw.js', encoding='utf-8').read().replace('@@VER@@', VER).replace('@@DFILES@@', dfiles))
# ── 簡體版：整份資料與介面只轉字（tools/sc321.py），放在 sc/ ──
try:
    sys.path.insert(0, ROOT + '/tools'); import sc321 as cc
    os.makedirs(ROOT + '/sc/data', exist_ok=True)
    for f in sorted(glob.glob(ROOT + '/data/*.json')):
        txt = cc.convert(open(f, encoding='utf-8').read()); json.loads(txt)
        open(ROOT + '/sc/data/' + os.path.basename(f), 'w', encoding='utf-8').write(txt)
    h = cc.convert(tpl).replace('@@LANGS@@', json.dumps([['繁體中文', '../'], ['English', '../en/']] + XL('../'), ensure_ascii=False))
    for x, y in [('lang="zh-TW"', 'lang="zh-CN"'), ('href="favicon.png"', 'href="../favicon.png"'), ('href="apple-touch-icon.png"', 'href="../apple-touch-icon.png"'),
                 ('href="spk.css', 'href="../spk.css'), ('src="tts321.js', 'src="../tts321.js'), ('src="bgm321.js', 'src="../bgm321.js'),
                 ('img/cover.jpg', '../img/cover-sc.jpg'), ("icon:'icon-512.png'", "icon:'../icon-512.png'"), ("'version.json?t='", "'../version.json?t='"),
                 ("register('sw.js')", "register('../sw.js')"), ("REF321.init({lang:'tc'})", "REF321.init({lang:'sc'})"), ("script:'tc'", "script:'sc'"), ("lang:'zh-TW'", "lang:'zh-CN'")]:
        if x not in h: print('!! 簡體版樣板找不到', x)
        h = h.replace(x, y)
    open(ROOT + '/sc/index.html', 'w', encoding='utf-8').write(h)
    man = json.load(open(ROOT + '/manifest.json', encoding='utf-8'))
    man.update({'name': '321人类文明史', 'short_name': '321文明史', 'description': cc.convert(man.get('description', '')), 'lang': 'zh-CN', 'start_url': './index.html', 'scope': './'})
    for ic in man['icons']: ic['src'] = '../' + ic['src'].replace('../', '')
    json.dump(man, open(ROOT + '/sc/manifest.json', 'w', encoding='utf-8'), ensure_ascii=False)
    print('簡體版 已產生')
except ImportError:
    print('!! 沒有 opencc，略過簡體版（pip install opencc-python-reimplemented）')
exec(open(ROOT + '/tools/build_en.py', encoding='utf-8').read())
exec(open(ROOT + '/tools/build_lang.py', encoding='utf-8').read())
print('版本', VER, '故事', len(units_idx), '發明卡', len(cards_idx), '長河', len(events), '經文', len(VERSES))
print('外殼大小', os.path.getsize(ROOT + '/index.html'), 'bytes')
if BAD: print('!! 取不到的出處：', sorted(set(BAD)))
left = [f for f in glob.glob(ROOT + '/data/*.json') if '{{' in open(f, encoding='utf-8').read()]
if left: print('!! 未展開：', left)
