import numpy as np
rng=np.random.default_rng(11)
def dens(P,step=6):
    out=[]
    for a,b in zip(P[:-1],P[1:]):
        a,b=np.array(a,float),np.array(b,float); n=max(2,int(np.hypot(*(b-a))/step))
        out+= [a+(b-a)*t for t in np.linspace(0,1,n,endpoint=False)]
    out.append(np.array(P[-1],float)); return np.array(out)
def wob(P,amp=3.0):
    d=np.gradient(P,axis=0); n=np.c_[-d[:,1],d[:,0]]; n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-6)
    s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]
    return P+n*(amp*np.sin(s/45+rng.uniform(0,6)))[:,None]
def D(P): return 'M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in P)
def fridge(a=1240,b=1860):
    P=[(a,1050),(a,150),(b,150),(b,1050),(a,1050),(a,770),(b,770),(b,400),(a,400),(a,470),(a+28,470),(a+28,560),(a,560)]
    return D(wob(dens(P),2.5))
def cloud(cx,cy):
    th=np.linspace(np.pi*0.95,np.pi*2.95,220)
    r=1+0.22*np.abs(np.sin(2.5*(th-np.pi)))*(np.sin(th)<0.15)
    P=np.c_[cx+150*r*np.cos(th), cy+70*r*np.sin(th)]
    return D(wob(P,1.5))
def rain(cx,cy):
    return [D(dens([(cx+dx,cy+dy),(cx+dx-14,cy+dy+46)],4)) for dx,dy in [(-90,95),(-30,110),(30,95),(90,110),(-60,175),(0,190),(60,175)]]
def sun(cx,cy):
    th=np.linspace(0,2*np.pi*1.04,160); P=np.c_[cx+75*np.cos(th),cy+75*np.sin(th)]
    rays=[D(dens([(cx+105*np.cos(a),cy+105*np.sin(a)),(cx+150*np.cos(a),cy+150*np.sin(a))],4)) for a in np.linspace(0,2*np.pi,11)[:-1]]
    face=[D(wob(np.c_[cx+np.linspace(-32,32,30),cy+18+14*np.sin(np.linspace(0,np.pi,30))],0.5))]
    return [D(wob(P,1.5))]+rays+face
def arrow(x0,y0,x1,y1,lift=200):
    t=np.linspace(0,1,80); mx,my=(x0+x1)/2,min(y0,y1)-lift
    P=np.c_[(1-t)**2*x0+2*(1-t)*t*mx+t*t*x1,(1-t)**2*y0+2*(1-t)*t*my+t*t*y1]
    v=P[-1]-P[-4]; v/=np.linalg.norm(v); n=np.array([-v[1],v[0]])
    h1=P[-1]-v*36+n*22; h2=P[-1]-v*36-n*22
    return D(np.vstack([wob(P,2),dens([P[-1],h1],4),dens([h1,P[-1],h2],4)]))

def rr(x0,y0,x1,y1,r=18,step=5):
    th=lambda a,b,c: [(c[0]+r*np.cos(t),c[1]+r*np.sin(t)) for t in np.linspace(a,b,6)]
    P=[(x0+r,y0),(x1-r,y0)]+th(-np.pi/2,0,(x1-r,y0+r))+[(x1,y1-r)]+th(0,np.pi/2,(x1-r,y1-r))+[(x0+r,y1)]+th(np.pi/2,np.pi,(x0+r,y1-r))+[(x0,y0+r)]+th(np.pi,1.5*np.pi,(x0+r,y0+r))
    return wob(dens(P,step),1.6)
def aisle():
    paths=[]
    # fridge frame + 3 doors + shelves + handles
    paths.append(D(wob(dens([(330,1000),(330,150),(1590,150),(1590,1000),(330,1000)]),2.2)))
    for x in (645,960,1275): paths.append(D(wob(dens([(x,150),(x,1000)]),1.5)))
    for y in (330,770): paths.append(D(wob(dens([(330,y),(1590,y)]),1.8)))
    for x in (625,940,1255,1570): paths.append(D(wob(dens([(x,480),(x,600)]),1)))
    # sign
    paths.append(D(wob(dens([(800,30),(800,70)]),0.5))); paths.append(D(wob(dens([(1120,30),(1120,70)]),0.5)))
    paths.append(D(rr(720,70,1200,135,20)))
    # floor + perspective
    paths.append(D(wob(dens([(0,1000),(1920,1000)]),2)))
    for x0,x1 in [(330,-200),(1590,2120),(645,560),(1275,1360)]: paths.append(D(wob(dens([(x0,1000),(x1,1080)]),1)))
    # side shelves with perspective
    for side in (0,1):
        X0,X1=(0,330) if side==0 else (1920,1590)
        for ya,yb in [(60,150),(330,360),(560,560),(800,770),(1060,1000)]:
            paths.append(D(wob(dens([(X0,ya),(X1,yb)]),1.5)))
    # stuff on side shelves: boxes/cans
    items=[]
    for side in (0,1):
        for k,(by,h) in enumerate([(355,110),(558,120),(782,120)]):
            for j in range(2):
                x=(40+j*130) if side==0 else (1920-40-j*130-90)
                if (k+j)%2: items.append(D(rr(x,by-h,x+90,by,8)))
                else: items.append(D(rr(x+10,by-h+20,x+75,by,22)))
    # small bottles on top & bottom fridge shelves
    for x in list(range(380,1560,95)):
        if min(abs(x+27-v) for v in (645,960,1275))<45: continue
        items.append(D(rr(x,215,x+55,328,14))); items.append(D(rr(x,880,x+55,998,14)))
    return paths, items
def bottle(cx,base,w=170,h=420):
    x0,x1=cx-w/2,cx+w/2; top=base-h
    body=rr(x0,top+60,x1,base,30)
    cap=rr(cx-w*0.42,top,cx+w*0.42,top+60,12)
    grate=[D(wob(dens([(cx-w*0.3+i*w*0.15,top+14),(cx-w*0.3+i*w*0.15,top+46)],4),0.6)) for i in range(5)]
    return [D(cap),D(body)]+grate
def hand(x0,y0,x1,y1):
    L=np.hypot(x1-x0,y1-y0); ang=np.arctan2(y1-y0,x1-x0)
    def T(P): P=np.array(P,float); c,s=np.cos(ang),np.sin(ang); return np.c_[x0+P[:,0]*c-P[:,1]*s, y0+P[:,0]*s+P[:,1]*c]
    a=L-150
    arm=[(0,-55),(a*0.5,-48),(a,-40)]
    palm=[(a,-40),(a+40,-62),(a+70,-58),(a+75,-46)]
    fingers=[]
    for k,yy in enumerate([-46,-20,6,30]):
        fl=78 if k in (1,2) else 66
        fingers+= [(a+75,yy),(a+75+fl,yy-4),(a+80+fl,yy+8),(a+75+fl,yy+20),(a+78,yy+22)]
    bottom=[(a+60,52),(a+20,46),(a,40),(a*0.5,46),(0,55)]
    P=dens(arm+palm+fingers+bottom,5)
    cuff=dens([(a*0.55,-48),(a*0.6,47)],4)
    return D(T(wob(P,1.2))), D(T(cuff))
def ellipse(cx,cy,rx,ry):
    th=np.linspace(-0.3,2*np.pi+0.4,160); return D(wob(np.c_[cx+rx*np.cos(th),cy+ry*np.sin(th)],3))

def line(P,amp=1.5,step=6): return D(wob(dens(P,step),amp))
def building(x0,top,x1,base=905,win=True):
    out=[line([(x0,base),(x0,top),(x1,top),(x1,base)])]
    if win:
        for wy in range(top+30,base-70,70):
            for wx in range(x0+22,x1-40,58): out.append(D(rr(wx,wy,wx+30,wy+38,5,4)))
    return out
def city():
    P=[line([(0,905),(1920,905)],2),line([(0,965),(1920,965)],2)]
    for x in range(60,1920,200): P.append(line([(x,1030),(x+110,1030)],1))
    P+=building(720,420,900)+building(930,300,1120)+building(1150,470,1300)+building(1690,360,1900)
    # bus stop
    P+= [line([(1340,905),(1340,600)]),line([(1640,905),(1640,600)]),line([(1310,600),(1670,585)]),line([(1380,820),(1600,820)]),line([(1400,820),(1400,880)]),line([(1580,820),(1580,880)])]
    P.append(D(rr(1440,630,1540,690,10)))
    # lamp
    P+= [line([(640,905),(640,520),(700,505)]),D(rr(690,500,740,530,8))]
    # puddles
    th=np.linspace(0,2*np.pi,60)
    for cx,cy,rx in [(820,1000,90),(1250,1050,120),(1780,995,80)]: P.append(D(wob(np.c_[cx+rx*np.cos(th),cy+16*np.sin(th)],1)))
    # rain across the scene
    rng2=np.random.default_rng(3)
    for k in range(70):
        x=rng2.uniform(620,1900); y=rng2.uniform(330,860); P.append(line([(x,y),(x-9,y+34)],0.3,4))
    return P
def tree(cx,base,h=320,r=120):
    th=np.linspace(0,2*np.pi*1.02,140); rr_=r*(1+0.12*np.sin(7*th))
    can=np.c_[cx+rr_*np.cos(th),base-h+rr_*0.85*np.sin(th)]
    return [line([(cx-14,base),(cx-10,base-h+60)]),line([(cx+14,base),(cx+10,base-h+60)]),D(wob(can,1.5))]
def campus():
    P=[line([(0,905),(1920,905)],2)]
    # columned building
    x0,x1,top=1120,1760,470
    P+= [line([(x0-30,top),(x1+30,top),((x0+x1)/2,top-130),(x0-30,top)]),line([(x0-30,top+30),(x1+30,top+30)]),line([(x0-40,905),(x1+40,905),(x1+40,875),(x0-40,875),(x0-40,905)])]
    for k in range(6):
        cx=x0+40+k*(x1-x0-80)/5; P+= [line([(cx-22,top+30),(cx-22,875)]),line([(cx+22,top+30),(cx+22,875)])]
    P.append(D(rr((x0+x1)/2-50,top-80,(x0+x1)/2+50,top-20,25)))
    P+=tree(860,905,330,125)+tree(1860,905,300,95)
    # birds
    for bx,by in [(780,300),(845,268),(1560,265),(1640,235),(1720,280)]:
        P.append(line([(bx-22,by),(bx-10,by-10),(bx,by),(bx+10,by-10),(bx+22,by)],0.3,3))
    # flowers on the ground
    for fx in [700,980,1040,1500,1800]:
        P.append(line([(fx,905),(fx,860)],0.5,4)); th=np.linspace(0,2*np.pi,40); P.append(D(np.c_[fx+14*np.cos(th),850+14*np.sin(th)]))
    # path/walkway perspective
    P+= [line([(960,905),(820,1080)],1),line([(1120,905),(1300,1080)],1)]
    return P
