# -*- coding: utf-8 -*-
# 其他語言版（日、韓、印尼、宿霧）的設定。經文取自 321互動聖經 同一份資料（bible.<語言>.*.json）。
import os, re, json
BIB = os.environ.get('CV_BIB', '/home/claude/spch321-sudo/bible')
ORDER = ['ja', 'ko', 'id', 'ceb']
def _ja_q(s): return s.replace('「', '『').replace('」', '』')
def _west_q(s):
    s = s.replace('“', '‘').replace('”', '’')
    if not re.search(r'[.!?’]$', s): s = re.sub(r'[,;:]$', '', s) + '.'
    return s
def _ko_q(s): return re.sub(r'[,;:]$', '', s.replace('“', '‘').replace('”', '’'))
L = {
 'ja': dict(name='日本語', html='ja', tts='ja-JP', ver='口語訳', fmt='「%s」（%s）', q=_ja_q, label='日文版'),
 'ko': dict(name='한국어', html='ko', tts='ko-KR', ver='개역한글', fmt='“%s” (%s)', q=_ko_q, label='韓文版'),
 'id': dict(name='Bahasa Indonesia', html='id', tts='id-ID', ver='AYT', fmt='“%s” (%s)', q=_west_q, label='印尼文版'),
 'ceb': dict(name='Cebuano', html='ceb', tts='fil-PH', ver='ULB', fmt='“%s” (%s)', q=_west_q, label='宿霧文版'),
}
def booknames(lc):
    s = open(BIB + '/lang-%s.js' % lc, encoding='utf-8').read()
    names = re.findall(r'\{"\w+":"([^"]+)","a\w+":"([^"]+)"\}', s)[:66]
    toc = json.load(open(BIB + '/toc.json', encoding='utf-8'))
    if len(names) != 66: raise SystemExit('!! book names %s %d' % (lc, len(names)))
    return {b['id']: n[0] for b, n in zip(toc, names)}
_SH = {}
def verse(lc, b, c, v):
    k = (lc, b['shard'])
    if k not in _SH: _SH[k] = json.load(open(BIB + '/bible.%s.%s.json' % (lc, b['shard']), encoding='utf-8'))
    chs = _SH[k][b['id']]
    if c < 1 or c > len(chs): return None
    out = []; cur = None
    for para in chs[c - 1]:
        i = 1
        while i < len(para) - 1:
            n, t = para[i], para[i + 1]; i += 2
            if n != 0: cur = n
            if cur == v: out.append(t)
    if not out: return None
    return re.sub(r'\s+', ' ', re.sub(r'\s*\[[^\]]*\]', '', ' '.join(out))).strip()
REF = re.compile(r'^((?:[123] )?\S+?) ?(\d+):(\d+)(?:-(\d+))?$')
def reftext(lc, r):
    toc = json.load(open(BIB + '/toc.json', encoding='utf-8')); AB = {}
    for b in toc:
        for k in (b['azh'], b['zh'], b['aen'], b['en']): AB[k] = b
    m = REF.match(r.strip())
    if not m or m.group(1) not in AB: return None
    b = AB[m.group(1)]; c = int(m.group(2)); a = int(m.group(3)); e = int(m.group(4) or a); ts = []
    for v in range(a, e + 1):
        t = verse(lc, b, c, v)
        if t is None: return None
        ts.append(t)
    return ' '.join(ts)
