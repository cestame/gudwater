import json, re
from PIL import Image
t=open('page.tpl.html').read()
a=t.index('<div id="h0"') if '<div id="h0"' in t else t.index('<div id="b1"'); b=t.index('<button id="replay"')
# keep the closing of #shk/#cam that sits right before the button
tailclose=t[a:b][t[a:b].rindex('</div></div>\n</div></div>'):]  # last scene close + shk/cam close
def sz(n,box):
    w,h=Image.open(f'p/{n}_base.png').size; k=min(box/w,box/h); return round(w*k),round(h*k)
def dz(n,x,y,box,t0,cap=None,capt=None):
    w,h=sz(n,box); ox=x+(box-w)//2; oy=y+(box-h)//2
    s=(f'<div class="dz" style="left:{ox}px;top:{oy}px;width:{w}px;height:{h}px">'
       f'<img data-a="slap" data-t="{t0}" src="p/{n}_base.png" alt="" width="{w}" height="{h}">'
       f'<img class="ink" data-a="write" data-t="{t0+150}" src="p/{n}_ink.png" alt="{n} doodle" width="{w}" height="{h}"></div>')
    if cap: s+=f'<p class="abs dcap" data-a="write" data-t="{capt}" style="left:{x+box//2-150}px;top:{y+box+4}px">{cap}</p>'
    return s
def scene(sid,tin,tout,body,bg='#fff'):
    o=f'<div id="{sid}" class="layer" data-a="out" data-t="{tout}">' if tout else f'<div id="{sid}" class="layer">'
    return f'{o}<div class="sin" style="background:{bg}" data-a="in" data-t="{tin}">\n{body}\n</div></div>'

out=[]
import sys; sys.path.insert(0,'/tmp'); import scene as SC
OL=json.load(open('oneline.json'))
def path(d,t,dur,sw=5,col='#17171b',extra=''):
    return f'<path data-a="line" data-t="{t}" style="--d:{dur}ms" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" d="{d}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def svg(inner,label): return f'<svg class="abs" style="left:0;top:0;overflow:visible" width="1920" height="1080" viewBox="0 0 1920 1080" role="img" aria-label="{label}">{inner}</svg>'
def dood(n,cx,cy,box,t,dur):
    v=OL[n]; k=box/max(v['w'],v['h']); w,h=round(v['w']*k),round(v['h']*k)
    return (f'<svg class="abs" style="left:{cx-w//2}px;top:{cy-h//2}px;overflow:visible" width="{w}" height="{h}" viewBox="0 0 {v["w"]} {v["h"]}" role="img" aria-label="{n} doodle">'
            + path(v['d'],t,dur,4.5,'#17171b','vector-effect="non-scaling-stroke"') + '</svg>')
# hook: 2 slides
HK=Image.open('hook.png').size
DOODS=[('107', 70, 60), ('47', 480, 30), ('94', 1090, 20), ('103', 1390, 40), ('57', 1830, 40), ('58', 20, 300), ('18', 1850, 330), ('81', 40, 760), ('34', 1840, 760), ('41', 560, 760), ('63', 1430, 760), ('110', 860, 30), ('20', 260, 300), ('104', 1640, 300), ('71', 760, 990), ('17', 1890, 980), ('26', -10, 990), ('48', 1150, 995)]
ANS=[('GOOD','b',240,120,66,-6),('ROUGH','',600,95,60,-8),('WILD','r',960,90,58,9),('UGH','r',1230,170,54,8),('BAD','',1700,115,70,7),
     ('PEACHY','b',420,235,56,5),('SO-SO','',800,215,52,-9),('ICONIC','b',1480,215,60,-6),('LONG','',150,430,56,-4),('CHAOTIC','r',1750,440,54,5),
     ('BLESSED','b',160,650,52,-5),('GLORIOUS','b',1740,680,56,3),('HORRIBLE','r',340,880,84,-4),('SWIMMINGLY','b',930,870,78,-3),('FANTASTIC','b',1530,880,84,5),
     ('ADORED','r',170,1015,62,8),('MEH','',640,1000,58,-7),('EXHAUSTING','',1180,1010,60,4),('UNREAL','b',1760,1015,54,6),('A LOT','r',1300,925,48,-5)]
out.append('<div id="h0" class="layer" data-a="out" data-t="2600"><div class="sin" style="background:#fff;transform:none">\n<div class="stk" style="left:210px;top:290px;--r:-2deg"><img data-a="slap" data-t="150" data-shake="2" src="hook.png" alt="how’s your day going?" width="1500" height="{round(1500*HK[1]/HK[0])}"></div>'
  + ''.join(f'<div class="stk" style="left:{x}px;top:{y}px;--r:{r}deg;transform:translate(-50%,-50%) rotate(var(--r));z-index:3"><div class="pill {c}" data-a="slap" data-t="{1100+k*60}" {"data-shake=\"1\"" if k%3==0 else ""} style="font-size:{fs}px">{v}</div></div>' for k,(v,c,x,y,fs,r) in enumerate(ANS))
  + ''.join(f'<div class="stk" style="left:{x}px;top:{y}px;--r:{(-1)**k*(6+k%5*2)}deg"><img data-a="slap" data-t="{1130+k*62}" src="s/{f}.png" alt="" width="150" height="150" style="object-fit:contain"></div>' for k,(f,x,y) in enumerate(DOODS))
  + '\n</div></div>')
SHELF=[('b3','GOOD','b'),('b2','BAD',''),('b1','HORRIBLE','r'),('b4','FANTASTIC','b')]
BX=[1330,1460,1590,1720]
P=[dict(key='daniel',T=2600,name='Daniel',demo='30s · South LA · dad, back in school',pick=2,mood='long day.',
        reveal='STILL GUD.',says='finally, something that matches my mood.',line='“Taking longer. Still growing.”',dd=['tools','mug'],notes=[('soaked.',735,345,-6),('missed the bus.',1330,505,-4),('class ran late.',1540,265,5)]),
   dict(key='maya',T=9400,name='Maya',demo='early 20s · Boyle Heights · first-gen college student',pick=3,mood='best day ever.',
        reveal='ALWAYS GUD.',says='okay, it matches my mood!',line='“Quiet doesn’t mean I don’t care.”',dd=['chairs','headphones'])]
AP,AI=SC.aisle()
BXS=[487,802,1117,1432]
CH=['59','30','0','88']
RB=['r3','r2','r1','r4']
HS=[(260,1090),(380,1090)]
DPOS=[[(1490,765,110),(1060,870,100)],[(1010,850,130),(1440,955,110)]]
SCN=[SC.city(),SC.campus()]
for i,p in enumerate(P[:1]):
    T=p['T']; im=Image.open(f'p/{p["key"]}.png'); iw,ih=im.size; H=720; W=round(iw*H/ih); X=300-W//2
    wx=(SC.rain(1010,250)[::-1]+[SC.cloud(1010,250)]) if i==0 else SC.sun(1010,260)
    wx=wx[::-1] if i==0 else wx
    weather=''.join(path(d,T+250+k*35,380 if k==0 else 160,6,'#2C6BE0' if i==0 else '#E8A317') for k,d in enumerate(wx))
    bx=BX[p['pick']]; bf,bv,bc=SHELF[p['pick']]
    body=(f'<p class="abs ptitle" data-a="rise" data-t="{T+100}">{p["name"]}</p>'
      f'<p class="abs pdm" data-a="rise" data-t="{T+200}" style="top:146px;width:600px">{p["demo"]}</p>'
      f'<p class="abs sees" data-a="rise" data-t="{T+600}" style="left:110px;top:196px;width:600px"><span>people see:</span> a dropout dad. <span>really:</span> back in school, still growing.</p>'
      + svg(''.join(path(d,T+120+round(k*1000/len(SCN[i])),420 if len(d)>400 else 220,4 if len(d)>300 else 3) for k,d in enumerate(SCN[i])),'a rainy city street at the end of a long day' if i==0 else 'a sunny campus with trees and a columned building')
      + svg(weather,'rain cloud: a hard day' if i==0 else 'smiling sun: a great day')
      + f'<img class="person" data-a="rise" data-t="{T+100}" src="p/{p["key"]}.png" alt="{p["name"]}, one of our two personas" style="left:{X}px;width:{W}px;height:{H}px">'
      + ''.join(f'<p class="abs note" data-a="write" data-t="{T+500+k*180}" style="left:{x}px;top:{y}px;--r:{r}deg">{s}</p>' for k,(s,x,y,r) in enumerate(p.get('notes',[])))
      + f'<p class="abs mood" data-a="write" data-t="{T+650}" style="left:1230px;top:110px;width:520px">{p["mood"]}</p>'
      + ''.join(dood(n,x,y,bx_,T+550+k*250,420) for k,(n,(x,y,bx_)) in enumerate(zip(p['dd'],DPOS[i])))
      + f'<div class="abs" data-a="rise" data-t="{T+1700}" style="left:0;top:0;width:1920px;height:1080px;background:#fff"></div>'
      + (lambda cx: f'<div class="abs zw" data-a="zin" data-t="{T+3450}" style="left:0;top:0;width:1920px;height:1080px;transform-origin:{cx}px 600px;--tx:{960-cx}px;--ty:-30px">'
      + svg(''.join(path(d,T+1780+k*25,420) for k,d in enumerate(AP)) + ''.join(path(d,T+2150+k*12,260,3.5) for k,d in enumerate(AI)),'a doodled store aisle with a fridge full of water')
      + f'<p class="abs sign" data-a="write" data-t="{T+2100}">WATER</p>'
      + f'<div class="abs" data-a="hide" data-t="{T+3700}" style="left:0;top:0">' + svg(''.join(path(d,T+2350+k*90+j*20,300,4.5) for k,c2 in enumerate(BXS) for j,d in enumerate(SC.bottle(c2,770))),'four clear GUD water bottles, sketched') + '</div>'
      + ''.join(f'<div class="abs" data-a="hide" data-t="{T+3550}" style="left:{c2-55}px;top:420px"><img data-a="rise" data-t="{T+2550+k*80}" src="s/{CH[k]}.png" alt="" style="display:block;width:110px;height:150px;object-fit:contain"></div>' for k,c2 in enumerate(BXS))
      + ''.join(f'<img class="abs real" data-a="fadein" data-t="{T+3500+k*40}" src="{RB[k]}.jpg" alt="the real GUD water bottle {SHELF[k][1]}" style="left:{c2-82}px;top:344px;width:164px;height:430px;{"" if k==p["pick"] else "filter:blur(4px)"}">' for k,c2 in enumerate(BXS))
      + ''.join(f'<div class="abs lbl" data-a="unblur" data-t="{T+4350}" style="left:{c2}px;top:705px" {"" if k==p["pick"] else "data-keep=1"}><div class="pill {c}" data-a="rise" data-t="{T+2650+k*80}" style="font-size:36px;padding:8px 18px">{v}</div></div>' if k==p['pick'] else
                f'<div class="abs lbl" style="left:{c2}px;top:705px"><div class="pill {c}" data-a="rise" data-t="{T+2650+k*80}" style="font-size:36px;padding:8px 18px">{v}</div></div>' for k,((f,v,c),c2) in enumerate(zip(SHELF,BXS)))
      + svg(path(SC.ellipse(cx,725,125,55),T+4500,380,3,'#D24E36'),'')
      + '</div>')(BXS[p['pick']])
      + f'<div class="stk" style="left:1500px;top:560px;--r:7deg;transform:translateX(-50%) rotate(var(--r))"><div class="pill r" data-a="slap" data-t="{T+5150}" data-shake="2" style="font-size:80px;padding:18px 40px">{p["reveal"]}</div></div>'
      + f'<img class="abs" data-a="pop" data-t="{T+5400}" src="p/{p["key"]}.png" alt="{p["name"]}" style="left:-40px;top:{1080-560}px;width:{round(560*W/H)}px;height:560px">'
      + f'<div class="abs bub" data-a="slap" data-t="{T+5650}" data-shake="1"><i></i>{p["says"]}</div>')
    out.append(scene(f'b{i+1}',T,T+6800,body))

# ---- Maya: same aisle, continuous from Daniel ----
p=P[1]; T=p['T']; H=720; im=Image.open('p/maya.png'); iw,ih=im.size; W=round(iw*H/ih)
ch,cf=BXS[2],BXS[3]
spath=lambda d,sw=5: f'<path d="{d}" fill="none" stroke="#17171b" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>'
inner=(svg(''.join(spath(d) for d in AP)+''.join(spath(d,3.5) for d in AI),'the same doodled water aisle')
  + '<p class="abs sign">WATER</p>'
  + ''.join((f'<div class="abs" data-a="hide" data-t="{T+350}" style="left:0;top:0">' if k==2 else (f'<div class="abs" data-a="unblur4" data-t="{T+4350}" style="left:0;top:0">' if k==3 else '<div class="abs" style="left:0;top:0">'))
            + f'<img class="abs real" src="{RB[k]}.jpg" alt="the real GUD water bottle {SHELF[k][1]}" style="left:{c2-82}px;top:344px;width:164px;height:430px;{"" if k>=2 else "filter:blur(4px)"}"></div>' for k,c2 in enumerate(BXS))
  + ''.join((f'<div class="abs lbl" data-a="hide" data-t="{T+350}" style="left:{c2}px;top:705px;filter:none">' if k==2 else (f'<div class="abs lbl" data-a="unblur" data-t="{T+4350}" style="left:{c2}px;top:705px">' if k==3 else f'<div class="abs lbl" style="left:{c2}px;top:705px">'))
            + f'<div class="pill {c}" style="font-size:36px;padding:8px 18px">{v}</div></div>' for k,((f,v,c),c2) in enumerate(zip(SHELF,BXS)))
  + svg(path(SC.ellipse(cf,725,125,55),T+4500,380,3,'#D24E36'),''))
zoom=(f'<div class="abs zw" data-a="zin" data-t="{T+3450}" style="left:0;top:0;width:1920px;height:1080px;transform-origin:{cf}px 600px;--tx:{960-cf}px;--ty:-30px">'
  + f'<div class="abs zw" data-a="zout" data-t="{T+80}" style="left:0;top:0;width:1920px;height:1080px;transform-origin:{ch}px 600px;--tx:{960-ch}px;--ty:-30px">'
  + inner + '</div></div>')
notes=[('aced her crit.',1180,170,-4),('sun’s out.',1610,300,5),('got the internship!',1250,900,-3)]
intro=(f'<div class="abs" data-a="hide" data-t="{T+3450}" style="left:0;top:0;width:1920px;height:1080px">'
  + f'<img class="abs" data-a="pop" data-t="{T+700}" src="p/maya.png" alt="Maya, our second persona" style="left:-60px;top:{1080-H}px;width:{W}px;height:{H}px">'
  + f'<div class="abs ntag" data-a="rise" data-t="{T+800}"><p class="ptn">Maya</p><p class="pdn">{p["demo"]}</p></div>'
  + f'<div class="abs bub" data-a="slap" data-t="{T+1050}" data-shake="1" style="left:520px;top:300px"><i></i>best. day. ever.</div>'
  + ''.join(f'<p class="abs note" data-a="write" data-t="{T+1800+k*200}" style="left:{x}px;top:{y}px;--r:{r}deg;color:#E8A317">{s}</p>' for k,(s,x,y,r) in enumerate(notes))
  + '</div>')
outro=(f'<div class="stk" style="left:1500px;top:560px;--r:7deg;transform:translateX(-50%) rotate(var(--r))"><div class="pill r" data-a="slap" data-t="{T+5150}" data-shake="2" style="font-size:80px;padding:18px 40px">{p["reveal"]}</div></div>'
  + f'<img class="abs" data-a="pop" data-t="{T+5400}" src="p/maya.png" alt="Maya" style="left:-40px;top:{1080-560}px;width:{round(560*W/H)}px;height:560px">'
  + f'<div class="abs bub" data-a="slap" data-t="{T+5650}" data-shake="1"><i></i>{p["says"]}</div>')
out.append(f'<div id="b2" class="layer" data-a="out" data-t="{T+6800}"><div class="sin" style="background:#fff;transform:none" data-a="show" data-t="{T}">\n'+zoom+intro+outro+'\n</div></div>')
# print
S=34300
side=[('b',400,250,-13,S+1600),('a',545,205,-7,S+1700),('d',1235,250,13,S+2400),('c',1085,205,7,S+2500)]
out.append(scene('s6',S,S+3700,
  f'<div class="stk" style="left:735px;top:52px;--r:-4deg"><div class="pill r" data-a="slap" data-t="{S+500}" data-shake="1" style="font-size:46px">blind taste test</div></div>'
  + ''.join(f'<div class="phone sm" style="left:{x}px;top:{y}px;--r:{r}deg" data-a="rise" data-t="{tt}"><div class="screen"><video class="side" src="side_{k}.mp4" muted playsinline loop preload="auto" aria-hidden="true" style="width:100%;height:100%;object-fit:cover;display:block"></video></div></div>' for k,x,y,r,tt in side)
  + f'<div class="phone big" data-a="rise" data-t="{S+200}"><div class="screen"><video id="tt" src="tiktok.mp4" playsinline preload="auto" aria-label="GUD water TikTok: a blind taste test where the sewer water tastes expensive" style="width:100%;height:100%;object-fit:cover;display:block"></video></div></div>'
  + f'<div class="stk" style="left:1300px;top:760px;--r:4deg"><div data-a="slap" data-t="{S+3200}" data-shake="1"><div class="place"><p><b>WHERE</b>TikTok + Instagram Reels, targeted to LA</p><p><b>WHEN</b>launches June 2027</p></div></div></div>'))
# guerrilla
G=38000
wall=[('s/18.png',140,210),('s/98.png',330,190),('s/38.png',520,215),('s/24.png',700,195),('s/94.png',230,330),('s/57.png',430,335),('s/81.png',620,330),('s/104.png',800,320)]
cup='<svg width="120" height="150" viewBox="0 0 100 125" aria-hidden="true"><path d="M20 30 L80 30 L72 118 L28 118 Z" fill="#EAF2FB" stroke="#17171B" stroke-width="5" stroke-linejoin="round"/><path d="M23 52 L77 52" stroke="#17171B" stroke-width="4"/></svg>'
gb=(f'<div class="stk" style="left:70px;top:170px;--r:-3deg"><div class="photo2" data-a="slap" data-t="{G+100}" data-shake="2"><img src="printad.jpg" alt="Print ad: LET YOUR TASTE DECIDE. A GUD bottle capped with a manhole cover, labeled purified reclaimed water" width="470" height="627"></div></div>'
  f'<div class="stk" style="left:30px;top:770px;--r:-2deg;z-index:3"><div data-a="slap" data-t="{G+500}" data-shake="1"><div class="place"><p><b>WHERE</b>LA Magazine (June issue) + Metro stations</p><p><b>WHEN</b>June 2027</p></div></div></div>'
  f'<div class="stk" style="left:600px;top:200px;--r:3deg"><div class="photo2" data-a="slap" data-t="{G+1000}" data-shake="2"><img src="g1.jpg" alt="Guerrilla: an Arts District manhole cover sticker-bombed with GUD stickers" width="590" height="596"></div></div>'
  f'<div class="stk" style="left:640px;top:90px;--r:-4deg;z-index:3"><div class="pill r" data-a="slap" data-t="{G+1300}" data-shake="1" style="font-size:48px">sticker-bomb LA’s manholes</div></div>'
  f'<div class="stk" style="left:1250px;top:180px;--r:-3deg"><div class="photo2" data-a="slap" data-t="{G+1850}" data-shake="2"><img src="g2.jpg" alt="Guerrilla: an Echo Park edition manhole with a GUD bottle beside it" width="590" height="589"></div></div>'
  f'<div class="stk" style="left:1290px;top:28px;--r:2deg;z-index:3"><div data-a="slap" data-t="{G+2050}" data-shake="1"><div class="place"><p><b>WHERE</b>manholes in Arts District, Echo Park, Boyle Heights, Koreatown</p><p><b>WHEN</b>weekends, summer 2027</p></div></div></div>'
  f'<div class="stk" style="left:960px;top:850px;--r:-3deg;transform:translateX(-50%) rotate(var(--r));z-index:4"><div class="pill" data-a="slap" data-t="{G+2650}" data-shake="2" style="font-size:54px">WHICH ONE GETS YOU?</div></div>')
out.append(scene('s7',G,G+3200,gb))
# reveal
R=41200
rb=(f'<p class="abs rv1" data-a="write" data-t="{R+500}">oh, and one more thing:</p>'
  f'<div class="stk" style="left:190px;top:330px;--r:-4deg"><div class="pill r" data-a="slap" data-t="{R+1200}" data-shake="2" style="font-size:118px;padding:28px 64px">it’s LA’s recycled water.</div></div>'
  f'<p class="abs rv2" data-a="write" data-t="{R+1800}">GUD things come from unexpected places.</p>'
  f'<div class="stk" style="left:1440px;top:60px;--r:6deg"><div class="card" style="width:420px;height:210px;border-radius:105px" data-a="slap" data-t="{R+2900}" data-shake="2"><img src="logo.png" alt="GUD" width="330" height="158"></div></div>'
  f'<p class="abs rv3" data-a="write" data-t="{R+3300}">see the good in it all,</p>'
  f'<p class="abs rv4" data-a="write" data-t="{R+3550}">whether it’s</p>'
  + ''.join(f'<div class="stk" style="left:{x}px;top:{y}px;--r:{r}deg"><div class="pill {c}" data-a="slap" data-t="{R+3700+k*180}" data-shake="1" style="font-size:48px">{v}</div></div>' for k,(v,c,x,y,r) in enumerate([('HORRIBLE','r',590,812,-5),('BAD','',930,822,4),('FANTASTIC','b',1120,806,-3)])))
out.append(scene('s9',R,None,rb,bg='#2C6BE0'))


# ---- carry the GUD: personas peel their character sticker and keep it ----
C0=16200
def person(key,X,H): 
    im=Image.open(f'p/{key}.png'); W=round(im.size[0]*H/im.size[1]); return W
Wd=person('daniel',0,720); Wm=person('maya',0,720)
cgb=(f'<img class="abs" data-a="rise" data-t="{C0+80}" src="p/daniel.png" alt="Daniel" style="left:-63px;top:360px;width:{Wd}px;height:720px">'
  + f'<img class="abs" data-a="rise" data-t="{C0+150}" src="p/maya.png" alt="Maya" style="left:1110px;top:360px;width:{Wm}px;height:720px">'
  + f'<img class="abs real" data-a="drop" data-t="{C0+120}" src="r1.jpg" alt="Daniel’s empty HORRIBLE bottle" style="left:700px;top:330px;width:140px;height:372px">'
  + f'<img class="abs real" data-a="drop" data-t="{C0+200}" src="r4.jpg" alt="Maya’s empty FANTASTIC bottle" style="left:880px;top:330px;width:140px;height:372px">'
  + f'<div class="abs" style="left:168px;top:900px;--fx:{770-225}px;--fy:{560-975}px" data-a="fly" data-t="{C0+500}"><img src="s/0.png" alt="the wilted-daisy sticker, now on Daniel’s thermos" style="display:block;width:115px;height:143px;object-fit:contain;transform:rotate(-8deg)"></div>'
  + f'<div class="abs" style="left:1600px;top:790px;--fx:{950-1675}px;--fy:{560-865}px" data-a="fly" data-t="{C0+650}"><img src="s/88.png" alt="the flower sticker, now on Maya’s laptop" style="display:block;width:150px;height:228px;object-fit:contain;transform:rotate(7deg)"></div>'
  + f'<p class="abs carry" data-a="write" data-t="{C0+900}">carry the GUD.</p>'
  + f'<div class="stk" style="left:960px;top:230px;--r:-3deg;transform:translateX(-50%) rotate(var(--r))"><div class="pill r" data-a="slap" data-t="{C0+1150}" data-shake="1" style="font-size:40px">a little reminder. everywhere you go.</div></div>')
out.append(f'<div id="cg" class="layer" data-a="out" data-t="{C0+1500}"><div class="sin" style="background:#fff;overflow:hidden" data-a="in" data-t="{C0}">\n'+cgb+'\n</div></div>')
# ---- manhole covers in LA -> tilt down -> bottles (slides 27-28) ----
def manhole(k):
    return f'<img src="lid{k+1}.png" alt="GUD water manhole-cover lid" width="340" height="340">'
LOC=[('ARTS DISTRICT',None),('ECHO PARK','20'),('BOYLE HEIGHTS','18'),('KOREATOWN','98')]
MH0=36600
pan=''
for k,(loc,dd) in enumerate(LOC):
    x0=18+k*476; cx=x0+228; rb=['r1','r2','r3','r4'][k]
    lx,lc=0,228
    street=(f'<div class="abs plane" data-a="plane" data-t="{37800+k*110}" style="left:{x0}px;top:0;width:456px;height:1080px">'
      + f'<svg class="abs" style="left:0;top:0" width="456" height="1080" viewBox="0 0 456 1080" aria-hidden="true">'
      + ''.join(spath(SC.line(P,1.2)) for P in [[(40,0),(40,1080)],[(416,0),(416,1080)]])
      + ''.join(spath(SC.line([(lc-4,y),(lc-4,y+70)],0.5),4) for y in range(40,1080,150) if not 300<y<760)
      + (''.join(spath(SC.D(SC.rr(70,y,386,y+34,6)),4) for y in range(800,1060,60)) if dd is None else '') + '</svg>'
      + (f'<img class="abs" src="s/{dd}.png" alt="" style="left:300px;top:820px;width:130px;height:130px;object-fit:contain">' if dd else '')
      + '</div>')
    pan+=(f'<div class="abs" data-a="rise" data-t="{MH0+80+k*160}" style="left:0;top:0">{street}</div>'
      + f'<div class="stk" style="left:{cx}px;top:90px;--r:{(-1)**k*5}deg;transform:translateX(-50%) rotate(var(--r));z-index:3"><div class="pill {"b" if k%2 else "r"}" data-a="slap" data-t="{MH0+150+k*160}" data-shake="1" style="font-size:34px">{loc}</div></div>'
      + f'<div class="abs" data-a="rise" data-t="{MH0+80+k*160}" style="left:{cx-170}px;top:350px;z-index:2"><div class="lid" data-a="lidflip" data-t="{37800+k*110}">{manhole(k)}</div></div>'
      + f'<img class="abs real" data-a="bottleup" data-t="{37800+k*110}" src="{rb}.jpg" alt="the real GUD water bottle, its cap a manhole cover" style="left:{cx-161}px;top:170px;width:323px;height:860px">')
out.append(f'<div id="mh" class="layer" data-a="out" data-t="38400"><div class="sin" style="background:#fff;overflow:hidden" data-a="in" data-t="{MH0}">\n'+pan
  + '\n</div></div>')
t=t[:a]+'\n'.join(out)+'\n</div></div>\n'+t[b:]
pass
BEATS=[0,1200,2900,4500,6150,7200,9600,12600,14400,16100,17800,19400,21000,22800,24600,26300,28000,29600,31200,32600,34200,35800,36600,37400,37900,39800,40600,41100,42900,44000]
assert len(BEATS)==30
t=re.sub(r"const END=\d+, BEATS=\[[^\]]*\];",f"const END=45400, BEATS={json.dumps(BEATS).replace(' ','')};",t)
t=t.replace('.go #cam{animation:cam 44000ms','.go #cam{animation:cam 44000ms')
# video: keep playing across the social slides
pass
pass
# slide counter
pass
pass
open('page.tpl.html','w').write(t)
d=json.load(open('stickers.json')); pw,ph=d['peel']['w'],d['peel']['h']
t=t.replace('__DATA__',json.dumps(d,separators=(',',':'))).replace('__PW__',str(pw)).replace('__PH__',str(ph)).replace('__PX__',str(960-pw//2)).replace('__PY__',str(540-ph//2))
open('index.html','w').write(t)
print('ok', t.count('class="layer"'))
