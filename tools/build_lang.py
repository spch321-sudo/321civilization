# -*- coding: utf-8 -*-
# 其他語言版（日、韓、印尼、宿霧）。由 build.py 在英文版之後 exec。
# 做法：把 build_en.py 的程式依語言改寫後執行；來源在 src/<語言>/（parts/ 內一篇一檔），經文取自互動聖經同一份資料。
import langs as LG
_SRC = open(ROOT + '/tools/build_en.py', encoding='utf-8').read()
def _merge(lc):
    d = ROOT + '/src/' + lc
    for pfx in ('u', 'l'):
        for f in glob.glob('%s/%s[0-9][0-9].json' % (d, pfx)): os.remove(f)
        grp = {}
        for f in glob.glob('%s/parts/%s-*.json' % (d, pfx)):
            try: o = json.load(open(f, encoding='utf-8'))
            except Exception as x: print('!!', lc, 'bad JSON', f, x); continue
            grp.setdefault(int(o['id'].split('-')[0]), []).append(o)
        for n, os_ in grp.items():
            os_.sort(key=lambda o: int(o['id'].split('-')[1]))
            json.dump(os_, open('%s/%s%02d.json' % (d, pfx, n), 'w', encoding='utf-8'), ensure_ascii=False)
def _code(lc):
    c = LG.L[lc]; s = _SRC
    def R(a, b, n=1):
        nonlocal s
        if s.count(a) < 1: print('!! build_lang: pattern not found:', a[:60])
        s = s.replace(a, b)
    R("WEB = os.environ.get('CV_WEB', '/home/claude/web')", "WEB = LG.BIB")
    R("bible.en.", "bible.%s." % lc)
    R("/src/en", "/src/" + lc)
    R("'/en/data", "'/%s/data" % lc)
    R("'/en/index.html'", "'/%s/index.html'" % lc); R("'/en/manifest.json'", "'/%s/manifest.json'" % lc)
    R("import meta_en as ME, en_ui", "import meta_%s as ME, ui_%s as en_ui" % (lc, lc))
    R("import maps_en as MEN", "import maps_%s as MEN" % lc)
    R("('Psalm' if b['en'] == 'Psalms' else b['en'], c, vv)", "(LBN[b['id']], c, vv)")
    R("            src = src.replace('“', '‘').replace('”', '’')\n            if not re.search(r'[.!?’]$', src): src = re.sub(r'[,;:]$', '', src) + '.'\n", "            src = LCFG['q'](src)\n")
    R("return '“%s” (%s)' % (src, v['n'])", "return LCFG['fmt'] % (src, v['n'])")
    R("'lang=\"en\"'", "'lang=\"%s\"'" % c['html'])
    R("\"lang:'en-US'\"", "\"lang:'%s'\"" % c['tts'])
    R("json.dumps([['繁體中文', '../'], ['简体中文', '../sc/']], ensure_ascii=False)", "json.dumps([['繁體中文', '../'], ['简体中文', '../sc/'], ['English', '../en/']] + [[LG.L[x]['name'], '../%s/' % x] for x in XLANGS if x != LCODE], ensure_ascii=False)")
    R("    if left: print(", "    if left and LCODE != 'ja': print(")
    R("h = h.replace('<h1 id=\"ttl\">321 Human Civilization History</h1>', '<h1 id=\"ttl\">321 Civilization</h1>')", "h = h.replace('<h1 id=\"ttl\">%s</h1>' % en_ui.TITLE, '<h1 id=\"ttl\">%s</h1>' % en_ui.SHORT)")
    R("'name': '321 Human Civilization History', 'short_name': '321 Civilization', 'description': 'See God’s grace in human invention, and God’s kingdom in the steps of history.', 'lang': 'en'", "'name': en_ui.TITLE, 'short_name': en_ui.SHORT, 'description': en_ui.DESC, 'lang': '%s'" % c['html'])
    R("print('英文版 故事'", "print('%s 故事'" % c['label'])
    s = s.replace("'!! EN", "'!! %s" % lc.upper()).replace("print('!! 沒有 src/en 或英文聖經資料，略過英文版')", "print('!! %s 來源不齊')" % lc)
    return s
for LCODE in XLANGS:
    LCFG = LG.L[LCODE]; LBN = LG.booknames(LCODE)
    _merge(LCODE)
    exec(_code(LCODE))
