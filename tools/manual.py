# 使用手冊：python3 tools/manual.py → manual.html、sc/manual.html
# 截圖另由 tools/manshots.py 產生（img/man、sc/img/man）
import os, re, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = []   # (id, 標題, [項目])；項目：('p',文字) ('s',[步驟]) ('i',圖檔,說明) ('t',提醒)
def sec(i, t, *items): S.append((i, t, items))

sec('a', '先認識這個 App',
 ('p', '321人類文明史用聖經和教會的歷史作主幹，把人類的發現和發明當作枝子，放在一起看。讀著讀著就會看見：歷史不是一堆年代，是神拯救人、建立祂國度的故事。'),
 ('i', 'home', '打開 App 就是首頁。上面是封面，下面是「今日故事」，點一下就可以讀今天的那一篇。'),
 ('p', 'App 裡有兩樣內容：'),
 ('s', ['故事：十二個時代，每個時代十篇，一共一百二十篇。', '發明卡：十二條文明線，每條十二張，一共一百四十四張。']),
 ('p', '畫面最下面有五個按鈕：首頁、長河、時代、文明樹、我的。想去哪裡，按一下就到。首頁上還有「歷史地圖」。'),
 ('p', '畫面右上角有三個小按鈕：放大鏡是搜尋，「Aa」是換字的大小，最右邊的地球「🌐」是換語言。'))

sec('b', '把 App 放到手機桌面',
 ('p', '放到桌面以後，就像一般的 App，點一下就打開。讀過的內容，沒有網路的時候也能看。'),
 ('p', 'iPhone、iPad：'),
 ('s', ['用 Safari 打開 App 的網址。', '按畫面下方中間的「分享」按鈕（一個方框加向上的箭頭）。', '往下找到「加入主畫面」，按下去。', '按右上角的「加入」。桌面上就會出現 321人類文明史的圖示。']),
 ('p', 'Android 手機：'),
 ('s', ['用 Chrome 打開 App 的網址。', '按右上角的三個點。', '按「加到主畫面」或「安裝應用程式」。', '按「安裝」或「新增」。']),
 ('t', '如果是在 LINE 或微信裡打開的連結，請先按右上角選「用瀏覽器開啟」，再照上面的步驟做。'))

sec('c', '歷史長河：兩條線對照著看',
 ('i', 'river', '按最下面的「長河」，就看到整條時間線。'),
 ('s', ['左邊金色的是「救恩主軸」：聖經和教會歷史裡的事。', '右邊藍色的是「人類文明」：同一個時候，人發現了什麼、發明了什麼。', '最上面兩個按鈕可以把其中一條線關掉，再按一下又打開。', '按「✝ 回到中心」，畫面會跳到主耶穌降生的那個時候。']),
 ('i', 'event', '點任何一件事，下面會跳出說明和經文。'),
 ('s', ['讀完按右上角的「✕」關掉。', '標題後面有「›」的，可以按說明下面的按鈕，直接去讀那一篇故事或那一張發明卡。']))

sec('d', '十二個時代，一百二十篇故事',
 ('i', 'eras', '按最下面的「時代」，十二個時代從上到下排好。右邊的數字是讀了幾篇。'),
 ('i', 'era', '點進一個時代，先看到這個時代的十篇故事，再往下是這個時代的對照年表。'),
 ('i', 'unit', '點一篇故事就可以開始讀。'),
 ('p', '每一篇故事由上到下有這幾段：'),
 ('s', ['故事：用說故事的方式講這段歷史。', '當時的世界：那時候各地還發生了什麼事。', '文明在作什麼：這件事對人類文明有什麼影響。', '神在作什麼：在這件事裡，神作了什麼。', '聖經怎麼說。', '我怎樣回應：321 生命應用。', '無己操練、默想、小家分享、禱告。', '經文：點一下經文的名字，就能看到整節經文。', '連到文明樹：和這篇故事有關的發明卡。', '查證筆記與參考來源：點一下打開，說明哪些是聖經記載、哪些是歷史事實、哪些還待查考。']),
 ('t', '讀完了，按最下面的「讀完了，打個勾」。再按「下一篇」就接著讀。'))

sec('e', '文明樹：十二條文明線，一百四十四張發明卡',
 ('i', 'tree', '按最下面的「文明樹」。樹上有十二個圓點，每一個是一條文明線。'),
 ('p', '十二條線是：文字與傳播、天文與曆法、數學、物理與化學、生命與醫藥、農業與糧食、能源與機械、交通與航海、建築與城市、藝術與音樂、法律與公義、教育與學問。'),
 ('i', 'line', '點一條線，就看到這條線上的十二張發明卡，從古到今排好。'),
 ('i', 'card', '點一張卡就可以讀。'),
 ('p', '每一張發明卡由上到下有這幾段：'),
 ('s', ['一、人遇到什麼難題？', '二、怎樣突破的？', '三、帶來什麼祝福？', '四、有什麼陰影和濫用？', '五、與神的國有什麼關係？', '六、我怎樣作好管家？']),
 ('t', '故事的最下面有「連到文明樹」，發明卡的最下面有「相關的故事」。兩邊可以互相跳過去讀。'))

sec('f', '用聽的：朗讀與背景音樂',
 ('p', '眼睛累了，或是在走路、作家事，可以用聽的。'),
 ('i', 'speak', '打開一篇故事或一張發明卡，標題下面有「▶ 朗讀這一篇」和「🎵 背景音樂」。'),
 ('s', ['按「▶ 朗讀這一篇」，App 會一句一句唸。', '唸到哪一句，那一句會亮起來。', '朗讀的時候會配上輕柔的背景音樂。', '按「🎵 背景音樂」可以換音樂、調大小聲，或關掉音樂。', '想停下來，按畫面下方朗讀列上的停止按鈕。']),
 ('t', '朗讀需要網路。第一次按朗讀如果沒有聲音，請看看手機是不是開了靜音，再按一次。'))

sec('g', '畫線和寫下領受',
 ('p', '讀到有感動的句子，可以畫線，也可以寫下自己的領受。'),
 ('i', 'hl', '在故事裡點一下那一句，下面會跳出這個畫面。'),
 ('s', ['選一個喜歡的顏色，那一句就畫上線了。', '想寫幾句話，就在「我的領受」的格子裡打字，再按「儲存」。', '按「從這一句朗讀」，App 會從這一句開始唸。', '不要這條線了，再點一下那一句，按「刪除畫線」。']),
 ('p', '畫過的線都收在「我的」那一頁的「我的領受」裡，隨時可以回去看，也可以按「匯出我的領受」分享給別人。'))

sec('h', '小測驗',
 ('i', 'unitbtn', '每一篇故事讀到最後，有「讀完了，打個勾」「分享給小家」和「小測驗 5 題」。'),
 ('i', 'quiz', '按「小測驗」，一次出一題，三個答案選一個。'),
 ('i', 'quiz2', '選了以後馬上知道對不對，正確的答案會變成綠色。按「下一題」繼續。'),
 ('s', ['五題答對四題以上，就算通過，這一篇會自動打勾。', '沒有通過不要緊，回去再讀一遍故事，按「再試一次」。', '每一次的題目都一樣，答案的次序會換。']))

sec('i', '讀書獎章和我的進度',
 ('i', 'me', '按最下面的「我的」，最上面是讀了幾篇故事、幾張發明卡、通過了幾篇小測驗。'),
 ('p', '下面是讀書獎章，一共三十枚：'),
 ('s', ['起步：讀完頭一篇就有。', '十二個時代：讀完一個時代的十篇故事，得一枚。', '十二條文明線：讀完一條線的十二張發明卡，得一枚。', '用心讀、融會貫通：通過三十篇、一百二十篇小測驗。', '走完長河、文明樹、得勝者：故事全部讀完、發明卡全部讀完、兩樣都讀完。']),
 ('t', '還沒有得著的獎章是淡淡的，下面的數字告訴你已經讀了多少。獎章是記念神的恩典，不是比較誰讀得多。'))

sec('m', '歷史地圖',
 ('i', 'maps', '在首頁按「歷史地圖」，有十張地圖可以選。'),
 ('i', 'map', '點進一張地圖。地圖上有編了號的圓點，每一個是一站。'),
 ('s', ['按「下一站 ›」，照著次序一站一站走。也可以直接點地圖上的圓點。', '地圖下面會出現這一站的說明、年代和經文。', '字太小，就按「🔍 放大地圖」，再用手指左右上下滑動。', '再往下有「每一站」的清單，還有相關的故事和發明卡，點一下就過去讀。']),
 ('t', '有的地圖上有彩色的線，那是人走過的路，或是東西傳過去的方向。箭頭指的是往哪裡去。'))

sec('j', '搜尋',
 ('i', 'search', '按右上角的放大鏡，在格子裡打字。'),
 ('s', ['可以打故事、發明、人名，例如「紙」「保羅」「印刷」。', '下面會列出找到的故事、發明卡和年表上的事。', '點一下就過去讀。']))

sec('k', '字的大小、深色畫面、繁體簡體',
 ('i', 'set', '按最下面的「我的」，往下滑到「設定」。'),
 ('s', ['字的大小：標準、大、特大，按一下就換。也可以直接按右上角的「Aa」。', '畫面：淺色或深色。晚上讀，深色比較不刺眼。', '朗讀的聲音和速度，也在這裡選。']),
 ('p', '要換語言，按右上角的地球「🌐」，再點你要的語言：繁體中文、简体中文或 English。三種語言的閱讀進度是同一份。英文版和中文版一樣，有一百二十篇故事、一百四十四張發明卡和六百題測驗；英文經文用的是 World English Bible。'))

sec('l', '分享給小家',
 ('s', ['打開一篇故事或一張發明卡，滑到最下面。', '按「分享給小家」。', '選 LINE、微信或別的 App，就會把這一篇的標題、重點和討論題傳出去。']),
 ('p', '小家聚會的時候，可以一個人開朗讀，大家一起聽，聽完用「小家分享」的三個問題彼此分享。'))

sec('n', '常見的問題',
 ('p', '畫面沒有更新到最新的內容？'),
 ('s', ['按最下面的「我的」，滑到最下面，按「檢查更新」。', '或是把 App 整個關掉再打開一次。']),
 ('p', '沒有網路可以用嗎？'),
 ('s', ['讀過的故事、發明卡和年表，沒有網路也能看。', '朗讀和背景音樂需要網路。']),
 ('p', '換了手機，進度和畫線還在嗎？'),
 ('s', ['進度、獎章和畫線存在這一支手機裡，換手機或清除瀏覽器資料就會不見。重要的領受，建議另外抄在筆記本上，或用「匯出我的領受」傳給自己。']),
 ('p', '桌面上的圖示還是舊的？'),
 ('s', ['把桌面上的圖示刪掉，再照第 2 節的步驟重新加一次。']),
 ('p', '發現錯字或年代有問題？'),
 ('s', ['歡迎告訴帶領的同工，我們會盡快更正。']))

CSS = """*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:#faf6ee;color:#1b2140;font:22px/1.9 -apple-system,"PingFang TC","Noto Sans TC","Microsoft JhengHei",sans-serif}
header{background:#0f1c4d;color:#fff;padding:22px 18px 26px;text-align:center}
header h1{margin:0;font-size:1.5em;line-height:1.4}header p{margin:6px 0 0;color:#f0d68a;font-size:.9em}
main{max-width:760px;margin:0 auto;padding:14px 16px 90px}
.toc a{display:block;background:#fff;border:2px solid #e3d9c2;border-left:8px solid #b8860b;border-radius:14px;padding:14px 16px;margin:10px 0;color:#0f1c4d;text-decoration:none;font-weight:700}
section{background:#fff;border-radius:18px;padding:8px 18px 20px;margin:22px 0;box-shadow:0 2px 10px rgba(0,0,0,.06)}
h2{font-size:1.35em;line-height:1.45;color:#8a6400;border-bottom:3px solid #ecdcae;padding:14px 0 8px;margin:0 0 10px}
h2 b{display:inline-block;min-width:1.7em;height:1.7em;line-height:1.7em;text-align:center;background:#0f1c4d;color:#fff;border-radius:50%;margin-right:10px;font-size:.85em}
p{margin:14px 0}
ol{list-style:none;padding:0;margin:10px 0;counter-reset:s}
ol li{counter-increment:s;position:relative;padding:10px 0 10px 58px;border-bottom:1px dashed #e6dcc6}
ol li:last-child{border-bottom:0}
ol li:before{content:counter(s);position:absolute;left:0;top:10px;width:42px;height:42px;line-height:42px;text-align:center;border-radius:50%;background:#b8860b;color:#fff;font-weight:700}
figure{margin:18px 0;text-align:center}
figure img{width:100%;max-width:360px;height:auto;border:3px solid #0f1c4d;border-radius:22px;box-shadow:0 6px 18px rgba(0,0,0,.18)}
figcaption{margin-top:10px;font-weight:700;color:#0f1c4d;text-align:left}
.tip{background:#fff6d8;border-left:8px solid #b8860b;border-radius:12px;padding:12px 16px;margin:16px 0}
.back{position:fixed;left:0;right:0;bottom:0;background:#0f1c4d;padding:10px 16px;text-align:center}
.back a{display:inline-block;background:#b8860b;color:#fff;text-decoration:none;font-weight:700;border-radius:14px;padding:10px 26px;margin:0 6px}
.top{text-align:right}.top a{color:#8a6400;font-weight:700}
footer{text-align:center;color:#6b6f85;font-size:.8em;margin-top:26px}
@media print{.back{display:none}section{box-shadow:none;break-inside:avoid}}"""

def build(conv, lb, ln, out):
    e = html.escape
    h = ['<!DOCTYPE html><html lang="%s"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>321人類文明史 使用手冊</title><link rel="icon" href="%sfavicon.png"><style>%s</style></head><body id="top">' % ('zh-Hans' if conv else 'zh-Hant', '../' if conv else '', CSS)]
    h.append('<header><h1>321人類文明史<br>使用手冊</h1><p>一步一步，帶你用這個 App</p></header><main><div class="toc">')
    for n, (i, t, items) in enumerate(S):
        h.append('<a href="#%s">%d　%s</a>' % (i, n + 1, e(t)))
    h.append('</div>')
    for n, (i, t, items) in enumerate(S):
        h.append('<section id="%s"><h2><b>%d</b>%s</h2>' % (i, n + 1, e(t)))
        for it in items:
            if it[0] == 'p': h.append('<p>%s</p>' % e(it[1]))
            elif it[0] == 's': h.append('<ol>' + ''.join('<li>%s</li>' % e(x) for x in it[1]) + '</ol>')
            elif it[0] == 'i': h.append('<figure><img loading="lazy" src="img/man/%s.jpg" width="390" height="720" alt="%s"><figcaption>%s</figcaption></figure>' % (it[1], e(it[2]), e(it[2])))
            elif it[0] == 't': h.append('<div class="tip">💡 %s</div>' % e(it[1]))
        h.append('<p class="top"><a href="#top">↑ 回到目錄</a></p></section>')
    h.append('<footer>貴格會新埔教會 · 國度321空中團契</footer></main><div class="back"><a href="index.html">‹ 回到 App</a></div></body></html>')
    s = '\n'.join(h)
    if conv:
        from opencc import OpenCC
        import sys; sys.path.insert(0, ROOT + '/tools'); import sc321
        s = sc321.convert(s)
        for a, b in [('「加入主画面」', '「添加到主屏幕」'), ('按右上角的「加入」', '按右上角的「添加」'), ('「加到主画面」或「安装应用程序」', '「添加到主屏幕」或「安装应用」'), ('「安装」或「新增」', '「安装」或「添加」'), ('加到主画面', '添加到主屏幕'), ('手机桌面', '手机桌面')]: s = s.replace(a, b)
    s = s.replace('@@LB@@', lb).replace('@@LN@@', ln)
    open(os.path.join(ROOT, out), 'w', encoding='utf-8').write(s)
build(False, '简', '簡體版', 'manual.html')
build(True, '繁', '繁体版', 'sc/manual.html')
print('manual ok', len(S), '節')
