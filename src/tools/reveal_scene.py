# Rebuilds the reveal scene (bottle crowd, sticker peel, gud-to-logo zoom, punch line, red #carrytheGUD screen).
# Run from the repo root: python3 src/tools/reveal_scene.py  (edits index.html and src/page.tpl.html in place)
import random, re
random.seed(5)
DUR=20400
A=lambda s:round(16200+s*1000*1500/DUR)
fo="font:700 52px/1 'Caveat','Brush Script MT',cursive;color:#fff"
def bottle(n,l,t,w,h,at_in,anim,peel_at,px,pr,alt):
    cx,cy=l+w/2,t+h/2
    tx,ty=random.randint(120,1800),random.randint(120,960)
    sc=round(random.uniform(1.0,1.35),2); fd=round(random.uniform(2.6,4.2),1)
    return (f'<div class="abs real bt" data-a="{anim}" data-t="{at_in}" style="left:{l}px;top:{t}px;width:{w}px;height:{h}px">'
            f'<div class="pg" data-a="hide" data-t="{A(5.0)}"><img src="r{n}_plain.jpg" alt="{alt}"></div>'
            f'<div class="pk" data-a="peeloff" data-t="{peel_at}" style="--px:{round(tx-cx)}px;--py:{round(ty-cy)}px;--pr:{pr}deg;--ps:{sc}">'
            f'<div class="fl" data-a="float" data-t="{peel_at+20}" style="--fd:{fd}s"><img src="r{n}_stk.png" alt=""></div></div></div>')
def fly(src,alt,l,t,w,h,at):
    fx=960-(l+w//2); fy=540-(t+h//2)
    return (f'<div class="abs" style="left:{l}px;top:{t}px;--fx:{fx}px;--fy:{fy}px;z-index:8" data-a="flyin" data-t="{at}">'
            f'<img class="bob" src="{src}" alt="{alt}" style="display:block;width:{w}px;height:{h}px;object-fit:contain"></div>')
def photo(src,alt,l,t,r,at,w=316):
    fx=960-(l+w//2+14); fy=540-(t+w//2+14)
    return (f'<div class="abs" style="left:{l}px;top:{t}px;--fx:{fx}px;--fy:{fy}px;z-index:8" data-a="flyin" data-t="{at}">'
            f'<div class="snap bob" style="--r:{r}deg"><div class="snapin"><img src="{src}" alt="{alt}" style="width:{w}px;height:{w}px"></div></div></div>')
def val(txt,l,t,at,align='left'):
    return f'<p class="abs" data-a="write" data-t="{at}" style="left:{l}px;top:{t}px;width:320px;margin:0;text-align:{align};z-index:8;{fo}">{txt}</p>'
names={'1':'HORRIBLE','2':'BAD','3':'GOOD','4':'FANTASTIC'}
order=[]
for ri,(top,w,h,x0,step,cnt) in enumerate([(150,94,250,10,106,18),(410,94,250,63,106,17)]):
    for c in range(cnt): order.append((x0+c*step,top,w,h,ri))
order.sort(key=lambda o:(o[0],o[4]))
crowd=''.join(bottle('1234'[(i*3+ri)%4],x,top,w,h,A(2.0+i*0.035),'fadein',A(3.6+random.random()*0.6),random.randint(-160,160),random.randint(-40,40),f'another GUD bottle, {names["1234"[(i*3+ri)%4]]} label') for i,(x,top,w,h,ri) in enumerate(order))
css=('<style>.go [data-a=bob]{}.go .bob{animation:bob 3.2s ease-in-out infinite}@keyframes bob{0%,100%{transform:translate(0,0) rotate(0)}25%{transform:translate(7px,-7px) rotate(2deg)}50%{transform:translate(0,-12px) rotate(0)}75%{transform:translate(-7px,-7px) rotate(-2deg)}}'
 '.bt img{position:absolute;inset:0;width:100%;height:100%;display:block}.pk{position:absolute;inset:0}'
 '.go [data-a=peeloff]{animation-name:peeloff;animation-duration:1300ms;animation-timing-function:cubic-bezier(.3,0,.2,1)}'
 '@keyframes peeloff{0%{transform:none}20%{transform:translate(0,-16px) rotate(calc(var(--pr) * .25)) scale(1.05)}100%{transform:translate(var(--px),var(--py)) rotate(var(--pr)) scale(var(--ps))}}'
 '.pg,.fl{position:absolute;inset:0}.go [data-a=float]{animation-name:floaty;animation-duration:var(--fd);animation-iteration-count:infinite;animation-timing-function:ease-in-out}'
 '@keyframes floaty{0%,100%{transform:translate(0,0) rotate(0)}25%{transform:translate(12px,-10px) rotate(3deg)}50%{transform:translate(0,-18px) rotate(0)}75%{transform:translate(-12px,-10px) rotate(-3deg)}}'
 '.go [data-a=gz]{animation-name:gz;animation-duration:1000ms;animation-timing-function:cubic-bezier(.6,0,.25,1)}'
 '@keyframes gz{0%{transform:none;opacity:1}85%{opacity:1}100%{transform:translate(-90px,-50px) scale(3.3);opacity:0}}'
 '[data-a=flyin]{opacity:0}.go [data-a=flyin]{animation-name:flyin;animation-duration:1000ms;animation-timing-function:cubic-bezier(.5,0,.2,1)}'
 '@keyframes flyin{0%{opacity:0;transform:translate(var(--fx),var(--fy)) scale(.55)}12%{opacity:1}25%{transform:translate(var(--fx),calc(var(--fy) - 60px)) scale(.75) rotate(-18deg)}100%{opacity:1;transform:none}}'
 '.snap{padding:14px;background:#fff;box-shadow:0 18px 30px rgb(0 0 0 / .28);transform:rotate(var(--r));border-radius:6px}.snapin{overflow:hidden;border-radius:2px}.snapin img{display:block;object-fit:cover}'
 '.go .snapin img{animation:kb 7s ease-in-out infinite alternate}@keyframes kb{from{transform:scale(1)}to{transform:scale(1.12) translate(-2%,2%)}}'
 '.go [data-a=lshr]{animation-name:lshr;animation-duration:900ms;animation-timing-function:cubic-bezier(.5,0,.2,1)}@keyframes lshr{from{transform:none}to{transform:translateY(-70px) scale(.7)}}'
 '@media (prefers-reduced-motion:reduce){.go .bob,.go .snapin img{animation:none}}</style>\n')
people=(f'<div data-a="hide" data-t="{A(5.0)}"><img class="abs" data-a="rise" data-t="{A(.2)}" src="p/daniel.png" alt="Daniel" style="left:-63px;top:360px;width:726px;height:720px">'
 f'<img class="abs" data-a="rise" data-t="{A(.4)}" src="p/maya.png" alt="Maya" style="left:1110px;top:360px;width:754px;height:720px"></div>'
 + bottle('1',700,330,140,372,A(.3),'drop',A(3.7),-120,-30,'Daniel’s HORRIBLE bottle')
 + bottle('4',880,330,140,372,A(.5),'drop',A(3.8),120,30,'Maya’s FANTASTIC bottle')
 + f'<div class="abs" data-a="hide" data-t="{A(5.0)}" style="left:0;top:0;width:1920px;height:300px"><p class="abs carry" data-a="write" data-t="{A(.6)}" style="font-size:104px;color:#17171B">the water they chose…</p></div>')
stamp1=(f'<div class="stk" style="left:860px;top:430px;--r:-5deg;transform:translate(-50%,-50%) rotate(var(--r));z-index:5"><div class="pill r" data-a="slap" data-t="{A(2.7)}" data-shake="2" style="font-size:92px;padding:20px 44px">is actually the same!</div></div>')
stamp2=(f'<div class="abs" data-a="gz" data-t="{A(5.0)}" style="left:0;top:0;width:1920px;height:1080px;transform-origin:1050px 590px;z-index:6">'
 f'<div class="stk" style="left:880px;top:590px;--r:4deg;transform:translate(-50%,-50%) rotate(var(--r))"><div class="pill b" data-a="slap" data-t="{A(3.3)}" data-shake="1" style="font-size:96px;padding:14px 44px;gap:26px;align-items:center">it was <img src="logo_gud_solid.png" alt="GUD" style="height:112px;width:auto;display:block"></div></div></div>')
logo=(f'<div class="abs" data-a="hide" data-t="{A(8.6)}" style="left:0;top:0;width:1920px;height:1080px;z-index:6">'
 f'<div class="stk" style="left:510px;top:305px;--r:-3deg"><div class="card lg" data-a="fadein" data-t="{A(5.75)}" style="width:900px;height:470px;border-radius:235px"><div class="lgw">'
 f'<img src="logo_gud_solid.png" alt="GUD logo, filled in"><div data-a="hide" data-t="{A(7.4)}" style="position:absolute;inset:0"><img data-a="fadein" data-t="{A(6.4)}" data-shake="1" src="logo_bad.png" alt="BAD hidden inside GUD" style="position:absolute;inset:0;width:100%;height:100%"></div>'
 f'<img data-a="glow" data-t="{A(7.4)}" data-shake="2" src="logo_gud_blue.png" alt=""></div></div></div>'
 f'<p class="abs" data-a="write" data-t="{A(6.0)}" style="left:0;top:830px;width:1920px;text-align:center;margin:0;font:700 72px/1 \'Caveat\',\'Brush Script MT\',cursive;color:#2C6BE0">look twice.</p></div>')
punch=(f'<div class="stk" style="left:960px;top:540px;--r:-2deg;transform:translate(-50%,-50%) rotate(var(--r));z-index:7"><div class="pill" data-a="slap" data-t="{A(8.7)}" data-shake="2" style="font-size:110px;padding:34px 80px;flex-direction:column;align-items:center;text-align:center;line-height:1.08"><span>choose to see</span><span class="b">the gud in everything.</span></div></div>')
red=(f'<div class="abs" data-a="fadein" data-t="{A(11.8)}" style="left:0;top:0;width:1920px;height:1080px;background:#D24E36;z-index:7"></div>'
 f'<div class="abs" data-a="lshr" data-t="{A(12.3)}" style="left:0;top:0;width:1920px;height:1080px;transform-origin:960px 540px;z-index:8">'
 f'<div class="stk" style="left:960px;top:540px;--r:-2deg;transform:translate(-50%,-50%) rotate(var(--r))"><div class="pill" data-a="fadein" data-t="{A(11.8)}" style="font-size:110px;padding:30px 76px;flex-direction:column;align-items:center;text-align:center;line-height:1.08;background:#D24E36;color:#fff;border:4px solid #fff;box-shadow:none"><span>choose to see</span><span>the gud in everything.</span></div></div></div>')
Z=11.8
camp=(f'<p class="abs" data-a="rise" data-t="{A(Z+.6)}" style="left:0;top:36px;width:1920px;text-align:center;margin:0;z-index:8;font:400 84px/1 \'Bagel Fat One\',\'Trebuchet MS\',sans-serif;color:#fff">#carrytheGUD</p>'
 f'<div class="stk" style="left:1395px;top:58px;--r:8deg;transform:translate(-50%,-50%) rotate(var(--r));z-index:9"><div class="pill r" data-a="slap" data-t="{A(Z+1.4)}" data-shake="1" style="font-size:34px;padding:8px 20px;background:none;color:#fff;border:3px solid #fff;box-shadow:none">PUBLIC CAMPAIGN</div></div>'
 f'<p class="abs" data-a="rise" data-t="{A(Z+1.0)}" style="left:0;top:138px;width:1920px;text-align:center;margin:0;z-index:8;font:700 32px/1.2 \'DM Sans\',Arial,sans-serif;color:#fff">a participatory campaign, told through stories from LA artists, public figures and everyday people</p>'

 + photo('see1.jpg','GUD stickers covering a phone case',45,190,-6,A(Z+1.6))
 + photo('see2.jpg','GUD stickers on a street bulletin board',1540,185,5,A(Z+2.1))
 + photo('see3.jpg','GUD stickers on a laptop at a campus table',55,575,4,A(Z+2.6))
 + photo('see4.jpg','a hand pressing a GUD sticker onto a street pole',1530,580,-5,A(Z+3.1))
 + f'<p class="abs" data-a="rise" data-t="{A(Z+4.0)}" style="left:0;top:650px;width:1920px;text-align:center;margin:0;z-index:8;font:700 30px/1.2 \'DM Sans\',Arial,sans-serif;color:#fff">free sticker drops at Metro stations and manholes</p>'
 + f'<div class="stk" style="left:960px;top:745px;--r:-2deg;transform:translate(-50%,-50%) rotate(var(--r));z-index:9"><div class="pill r" data-a="slap" data-t="{A(Z+4.4)}" data-shake="1" style="font-size:38px;background:none;color:#fff;border:3px solid #fff;box-shadow:none">keep one. give one to someone you see the good in.</div></div>'
 + f'<p class="abs" data-a="slap" data-a2="" data-t="{A(Z+5.4)}" data-shake="2" style="left:0;top:805px;width:1920px;text-align:center;margin:0;z-index:9;font:400 60px/1 \'Bagel Fat One\',\'Trebuchet MS\',sans-serif;color:#fff">join the movement: #seethegud</p>')
inner=(f'<div class="sin" style="background:#fff;overflow:hidden" data-a="in" data-t="16200">\n'+css
 + crowd + people + f'<div data-a="hide" data-t="{A(5.0)}">'+stamp1+'</div>'
 + stamp2 + logo + punch + red + camp + '\n</div></div>\n<div id="mh"')
SUBS=(f"[[{A(.3)},'But the water they chose…'],[{A(2.3)},'…is actually the same. It was GUD.'],[{A(5.2)},'Look twice at our logo: BAD becomes GUD.'],"
      f"[{A(8.6)},'Choose to see the gud in everything.'],[{A(11.8)},''],[{A(12.4)},'That’s our public campaign: #carrytheGUD.'],[{A(15.6)},'Keep one sticker. Give one to someone you see the good in.']].forEach")
# stickers land on the social screen
def sfly(src,alt,l,t,w,h,at,r):
    fx=960-(l+w//2); fy=540-(t+h//2)
    return (f'<div class="abs" style="left:{l}px;top:{t}px;--fx:{fx}px;--fy:{fy}px" data-a="fly" data-t="{at}">'
            f'<img src="{src}" alt="{alt}" style="display:block;width:{w}px;height:{h}px;object-fit:contain;transform:rotate({r}deg)"></div>')
social_stk=(sfly('s/0.png','daisy sticker',40,140,150,186,34350,-8)+sfly('s/59.png','moth sticker',1720,120,170,168,34420,9)
            +sfly('s/30.png','dog sticker',60,770,130,188,34490,-6)+sfly('s/88.png','flower sticker',1745,880,120,182,34560,7))
for fn in ['index.html','src/page.tpl.html']:
    t=open(fn).read()
    i=t.index('<div id="cg" class="layer"'); a=t.index('<div class="sin"',i); b=t.index('<div id="mh"',a)
    t=t[:a]+inner+t[b+len('<div id="mh"'):]
    m=re.search(r'const CUM=\[([^\]]*)\]',t); C=[int(x) for x in m.group(1).split(',')]
    D=[y-x for x,y in zip(C,C[1:])]; D[10]=DUR; D[17]=0  # idempotent
    C=[0]
    for d in D: C.append(C[-1]+d)
    t=t.replace(m.group(0),'const CUM=['+', '.join(map(str,C))+']')

    t=re.sub(r"\[\[\d+,'But the water they chose…'\][^\n]*?\]\]\.forEach",SUBS,t,count=1)

    t=t.replace('<style>#s1{display:none}</style>','<style>#s1,#c1{display:none}</style>')
    # social screen: swap star, spiral, arrow and the one-line daisy/dog doodles for the real stickers
    for pat in []+0*[r'<path class="nosfx" data-a="line" data-t="\d+" style="--d:\d+ms" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" d="M150 150 L150 250[^"]*"[^>]*/>',
                r'<path class="nosfx" data-a="line" data-t="\d+" style="--d:\d+ms" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" d="M1840 170[^"]*"[^>]*/>',
                r'<path class="nosfx" data-a="line" data-t="\d+" style="--d:\d+ms" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" d="M30 860[^"]*"[^>]*/>',
                r'<svg class="abs" style="left:\d+px;top:\d+px;overflow:visible" width="\d+" height="\d+" viewBox="[^"]*" aria-hidden="true"><path class="nosfx" data-a="line" data-t="37000"[^>]*/></svg>',
                r'<svg class="abs" style="left:\d+px;top:\d+px;overflow:visible" width="\d+" height="\d+" viewBox="[^"]*" aria-hidden="true"><path class="nosfx" data-a="line" data-t="37300"[^>]*/></svg>']:
        t,n=re.subn(pat,'',t); assert n==1,(fn,pat[:60],n)
    for at in ('34350','34420','34490','34560'):
        a=f'data-a="fly" data-t="{at}">'; t=t.replace(a,f'data-a="flyin" data-t="{at}">')
    open(fn,'w').write(t)
print('total',C[-1])
