# -*- coding: utf-8 -*-
"""暫用主視覺與圖示（主耀提供正式主視覺後，換掉 img/cover.jpg 與各 icon 即可）"""
import os, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = '/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc'
def font(sz): return ImageFont.truetype(F, sz, index=3)  # TC
NAVY=(12,26,70); GOLD=(240,196,98); LEAF=(47,125,79); BARK=(138,90,43)
def bg(w,h):
    im=Image.new('RGB',(w,h),NAVY); px=im.load()
    cx,cy=w/2,h*0.42; R=max(w,h)*0.75
    for y in range(h):
        for x in range(w):
            d=min(1,math.hypot(x-cx,y-cy)/R); t=(1-d)**2
            px[x,y]=(int(12+60*t),int(26+70*t),int(70+70*t))
    return im
def tree(d,cx,base,s):
    # 光
    # 樹冠
    for dx,dy,r in [(0,-250,150),(-120,-190,115),(120,-190,115),(-70,-300,105),(70,-300,105),(-150,-110,80),(150,-110,80)]:
        d.ellipse([cx+dx*s-r*s,base+dy*s-r*s,cx+dx*s+r*s,base+dy*s+r*s],fill=LEAF)
    # 樹幹
    d.polygon([(cx-26*s,base),(cx-14*s,base-250*s),(cx+14*s,base-250*s),(cx+26*s,base)],fill=BARK)
    for dx in (-1,1):
        d.line([(cx+dx*20*s,base-4*s),(cx+dx*90*s,base+34*s)],fill=BARK,width=max(2,int(14*s)))
    # 十字架
    w=max(3,int(18*s))
    d.line([(cx,base-330*s),(cx,base-130*s)],fill=GOLD,width=w)
    d.line([(cx-52*s,base-262*s),(cx+52*s,base-262*s)],fill=GOLD,width=w)
    # 果子（文明的枝子）
    for i,(dx,dy) in enumerate([(-150,-210),(-95,-320),(-170,-110),(150,-210),(95,-320),(170,-110),(-60,-170),(60,-170),(-120,-260),(120,-260),(-30,-380),(30,-380)]):
        r=11*s; d.ellipse([cx+dx*s-r,base+dy*s-r,cx+dx*s+r,base+dy*s+r],fill=GOLD)
def icon(sz,pad):
    S=4; im=bg(sz,sz) if sz<=256 else bg(256,256).resize((sz,sz),Image.BICUBIC)
    big=im.resize((sz*S//2,sz*S//2),Image.BICUBIC); d=ImageDraw.Draw(big); W=big.size[0]
    s=W/620.0*(1-pad)
    tree(d,W/2,W*0.66+W*pad*0.1,s)
    f=font(int(W*0.15*(1-pad))); t='321'
    tw=d.textlength(t,font=f); d.text(((W-tw)/2,W*(0.74-pad*0.08)),t,font=f,fill=(255,255,255))
    return big.resize((sz,sz),Image.LANCZOS)
icon(512,0).save(ROOT+'/icon-512.png'); icon(192,0).save(ROOT+'/icon-192.png')
icon(512,0.22).save(ROOT+'/icon-maskable-512.png'); icon(180,0).save(ROOT+'/apple-touch-icon.png'); icon(64,0).resize((48,48),Image.LANCZOS).save(ROOT+'/favicon.png')
# 16:9 主視覺
w,h=1280,720; im=bg(320,180).resize((w*2,h*2),Image.BICUBIC); d=ImageDraw.Draw(im)
glow=Image.new('RGB',im.size,(0,0,0)); g=ImageDraw.Draw(glow); g.polygon([(1760,0),(2160,0),(2500,1440),(1420,1440)],fill=(70,58,24)); glow=glow.filter(ImageFilter.GaussianBlur(90))
from PIL import ImageChops
im=ImageChops.add(im,glow); d=ImageDraw.Draw(im)
tree(d,1960,1130,1.85)
d.text((150,400),'321人類文明史',font=font(170),fill=(255,255,255))
d.text((156,660),'在人的發明裡看見神的恩典',font=font(84),fill=GOLD)
d.text((156,780),'在歷史的腳步裡看見神的國度',font=font(84),fill=GOLD)
d.text((156,1240),'貴格會新埔教會 · 國度321空中團契',font=font(52),fill=(210,215,235))
im.resize((w,h),Image.LANCZOS).save(ROOT+'/img/cover.jpg',quality=88)
