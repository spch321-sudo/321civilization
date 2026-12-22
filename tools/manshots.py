# 使用手冊截圖：python3 tools/manshots.py（需先在專案根目錄開 http.server 8765）
import asyncio, os
from playwright.async_api import async_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SH = [
 ('home', "go('home')", 900),
 ('river', "go('river')", 4200),
 ('event', "(function(){var e=document.querySelector('#app .ev.lk');if(e)e.click()})()", 500),
 ('eras', "shut();go('eras')", 600),
 ('era', "go('era',6)", 600),
 ('unit', "go('u','6-7')", 1200),
 ('speak', "window.scrollTo(0,0)", 300),
 ('hl', "(function(){var m=document.querySelectorAll('#read .ms')[2];m.scrollIntoView({block:'center'});m.click()})()", 500),
 ('unitbtn', "shut();(function(){var b=document.querySelector('#app button[onclick^=quiz]');if(b)b.scrollIntoView({block:'center'})})()", 400),
 ('quiz', "quiz()", 400),
 ('quiz2', "(function(){for(var i=0;i<3;i++)if(QZ.o[i][1]){qPick(i);return}})()", 300),
 ('tree', "shut();go('tree')", 700),
 ('line', "go('line',5)", 600),
 ('card', "go('c','5-9')", 900),
 ('maps', "go('maps')", 1200),
 ('map', "go('map','roads')", 1200),
 ('me', "META.units.slice(0,10).forEach(function(u){ST.done['u'+u.id]=1});META.cards.filter(function(c){return c.l===1}).forEach(function(c){ST.done['c'+c.id]=1});go('me');window.scrollTo(0,0)", 600),
 ('set', "(function(){var h=document.querySelectorAll('#app h3'),i;for(i=0;i<h.length;i++)if(/設定|设置|设定/.test(h[i].textContent)){h[i].scrollIntoView({block:'start'});window.scrollBy(0,-70)}})()", 400),
 ('search0', "go('search')", 500),
 ('search', "document.getElementById('q').value='印刷';doSearch()", 600),
]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        for base, out in [('http://localhost:8765/', 'img/man/'), ('http://localhost:8765/sc/', 'sc/img/man/')]:
            os.makedirs(os.path.join(ROOT, out), exist_ok=True)
            cx = await b.new_context(viewport={'width': 390, 'height': 720}, device_scale_factor=2)
            pg = await cx.new_page()
            await pg.goto(base + 'index.html'); await pg.wait_for_timeout(2500)
            for name, js, w in SH:
                await pg.evaluate(js); await pg.wait_for_timeout(w)
                await pg.screenshot(path=os.path.join(ROOT, out, name + '.jpg'), type='jpeg', quality=72)
            await cx.close()
        await b.close()
asyncio.run(main())
