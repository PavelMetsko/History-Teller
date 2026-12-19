"""France stage blocking, 25fps. The movie and game share one coordinate space."""
from stories import A
from stage import OBJECTS
from math import sin,cos,pi,hypot
from functools import lru_cache

def ease(x):
    x=min(1,max(0,x))
    return x*x*(3-2*x)
def ramp(t,start,stop):return ease((t-start)/(stop-start))
def asset(index):return 'fra_a'+str(index)

@lru_cache(None)
def aspect(index):
    with (A/(asset(index)+'.webp')).open('rb') as f:header=f.read(30)
    assert header[12:16]==b'VP8X',index
    w,h=[int.from_bytes(header[i:i+3],'little')+1 for i in (24,27)]
    return w/h

def pose(code,x,y,height,face=1,angle=0,width=475):
    # Keep every corner inside the safe region of even a narrow board cell.
    a=round(angle)*pi/180
    ratio=aspect(code)
    h=max(1,int(min(height,width/ratio,455/(ratio*abs(cos(a))+abs(sin(a))),302/(abs(cos(a))+ratio*abs(sin(a))))))
    dx=h*ratio*.5*abs(cos(a))
    dy=h*ratio*.5*abs(sin(a))
    x=max(90+dx-min(0,h*sin(a)),min(x,550-dx-max(0,h*sin(a))))
    y=max(24+dy+h*cos(a),min(y,357-dy))
    return [asset(code),round(x),round(y),h,face,round(angle)]

def failed(story,team,waiting):
    actors=[story['cast'][i] for i in team]
    frames=[]
    for f in range(32):
        t=f/31
        row=[]
        for j,c in enumerate(actors):
            d=1 if j==0 else -1
            r=(j-(len(team)-1)/2)
            move=0 if waiting else sin(t*pi)**2
            row.append(pose(c,320+r*(380/len(team)+28*move),337,191+5*sin(pi*t),d,-d*7*move,360/len(team)))
        frames.append([row])
    return frames

PROPS={name:112+i for i,name in enumerate('''crown sword shield bow seal cross hammer wool rose box fire letter tea clock coal cotton
steam cloth telescope apple paper flag medicine quill ring grain give sign vote print pay pot
stone map bell key wheel book lamp gold tool strike telegraph rail ship ride train longship'''.split())}
PROPS.update(write=135,read=138,sail=192,build=160,work=118,grain=179,
             chest=121,scroll=174,cart=165,ledger=166,spinning=169,bible=171,ship=198,shield=260,map=138,flag=224)
GESTURES=set('talk argue meet flee march cheer wait mourn'.split())

def opening(n,i,ids,t):
    p=pose
    u=ramp(t,.08,.84)
    wave=sin(pi*u)
    e=lambda a,b:ramp(t,a,b)
    if n==1:
        if i==0:
            row=[p(ids[0],163,339,185,1,13*wave,137),p(ids[1],464,341,132,-1,-9*wave,104)]
            for j in range(3):
                k=e(.1+j*.12,.55+j*.12)
                row.append(p(179,233+61*j+(88-48*j)*k,340-57*sin(pi*k),94-20*k,1,21*(j-1)*k,53))
            return row
        if i==1:
            return [p(ids[0],183,340,137,1,8*wave,120),p(ids[1],441,340,184,-1,-8*wave,145),
                    p(176,387-151*u,303-42*wave,81,1,-7*wave,79)]
        row=[p(ids[0],161+55*u,340-6*abs(sin(pi*u*4)),144,1,6*wave,113),
             p(ids[1],443,340,190,-1,-12*wave,137)]
        x=235+76*e(.08,.51)
        if t>.35:
            row.append(p(178,404-54*wave,290-46*wave,77,-1,-61*wave,71))
            for j in range(6):
                a=e(.38+j*.041,.58+j*.04)
                if 0<a<1:row.append(p(179,332-25*a,220+61*a,14,1,0,9))
        row.append(p(176,x,311+37*e(.31,.53),91,1,0,91))
        return row
    if n==2 and i==0:
        return [p(182,251+152*u,244+6*sin(12*t),159,1,3*sin(11*t),240),
                p(ids[0],176,341,161,1,7*wave,122),p(ids[1],427,343,163,-1,-7*wave,125)]
    if n==3 and i==1:
        x=204+216*u
        return [p(ids[0],x,285,150,1,4*sin(12*t),111),p(177,x+64,289,89,1,0,54),
                p(192,x,340+5*sin(9*t),126,1,3*sin(9*t),225)]
    if n==10 and i==1:
        row=[p(ids[0],167,326,156,1,9*wave,119),p(ids[1],465,330,162,-1,-12*wave,122)]
        for j in range(2):
            k=e(.06+.31*j,.56+.31*j)
            if k>0:row.append(p(163,307,244+99*j,113*k,1,0,175))
        return row
    if n==15 and i==1:
        return [p(ids[0],171,328,167,1,8*wave,123),p(ids[1],469,330,170,-1,-10*wave,128),
                p(259,316,348,6+141*u,1,0,202)]
    if n==43 and i==1:
        return [p(ids[0],194,337,174-20*wave,1,8*wave,135),p(ids[1],444,339,186,-1,-7*wave,141),
                p(189,340-60*u,257-71*wave,129,1,-12*wave,75)]
    if n==49 and i==1:
        return [p(ids[0],164,340,181,1,6*wave,133),p(ids[1],467,340,176,-1,-8*wave,129),
                p(138,316,321,87+51*u,1,0,158),p(116,268,163+125*e(.43,.78),42*u+1)]
    if n==165 and i==1:
        return [p(ids[0],167+114*u,340,179,1,9*wave,132),p(ids[1],379+89*e(.37,.84),341,179,-1,14*wave,130),
                p(266,377-51*u,290+60*u-60*wave,61,1,65*u,74)]
    if n==201 and i==1:
        return [p(ids[0],161+74*u,339,171,1,7*wave,125),p(ids[1],316+164*u,337-11*abs(sin(5*pi*u)),175,1,12*wave,133)]
    if (n,i) in ((28,2),(35,0),(140,1),(185,2)):
        prop={28:261,35:123,140:271,185:112}[n]
        x,y,h={28:(318,348,115),35:(410-180*u,279-35*wave,64),
               140:(398-161*u,323-34*wave,143),185:(235+185*u,244-50*u-62*wave,76)}[n]
        return [p(ids[0],191,338,174,1,7*wave,130),p(ids[1],434,338,176,-1,-10*wave,137),
                p(prop,x,y,h,1,25*wave if n==140 else 0,126)]
    if (n,i) in ((50,0),(228,0),(226,1)):
        obj={50:159,228:228,226:230}[n]
        x=206+221*u
        y=338-abs(sin(pi*u*5))*4-(95*u if n==226 else 0)
        return [p(ids[0],x-12,y-(60 if n==50 else 35),136,1,7*wave,105),
                p(obj,x,y,119,1,-7*wave if n==226 else 0,198)]
    if n==106 and i==1:
        return [p(ids[0],168,339,164,1,4*wave,112),p(ids[1],322,339,161-13*wave,1,6*wave,117),
                p(ids[2],468,339,184,-1,-10*wave,117),p(112,417-95*u,237-45*u-55*wave,78,1,0,85)]
    if n==75 and i==1:
        return [p(c,152+j*132+57*u,340-7*abs(sin(5*pi*u+j)),170,1,6*wave,116) for j,c in enumerate(ids)]+[p(260,295+57*u,347,80)]
    if n==218 and i==1:
        return [p(ids[0],194,336,185,1,11*wave,144),p(270,393,343,39+168*u,1,0,166),
                p(118,275+38*u,294-97*u-23*abs(sin(5*pi*u)),75,1,31*sin(9*pi*u),77)]
    if n==220 and i==1:
        return [p(ids[0],164,344,154,1,7*wave,110),p(ids[1],471,342,163,-1,-9*wave,116),
                p(237,297,344,118,1,2*sin(29*t),136)]
    if n in (92,102) and i==1:
        direction=1 if n==92 else -1
        archer,target=ids[::direction]
        recoil=e(.5,.8)
        return [p(archer,320-direction*131,338,182,direction,-direction*8*wave,130),
                p(target,320+direction*(98+46*recoil),339,179,-direction,direction*15*recoil,127),
                p(115,320-direction*(83-30*wave),291-74*e(.12,.45),124,direction,direction*20*wave,102)]
    if n==153 and i==0:
        return [p(ids[0],200,340,143,1,3*wave,109),p(ids[1],438,340,188,-1,-9*wave,146),
                p(166,308,340,87+20*u,1,0,112)]
    return None

def animate(story,i):
    n=int(story['key'])
    code=story['codes'][i]
    assert code in PROPS or code in GESTURES,(n,code)
    ids=[story['cast'][j] for j in story['team'][i]]
    count=len(ids)
    bg=story['bg'][i]
    frames=[]
    if n>=1001:
        from addition_motion import gesture
    for f in range(96):
        t=f/95
        if n>=1001:
            special=gesture('france',story,i,t,ids,PROPS,pose,ramp)
            if special:
                frames.append([special,'',0])
                continue
        e=lambda a,b:ramp(t,a,b)
        move=e(.08,.84)
        arc=sin(pi*move)
        lift=e(.14,.46)
        answer=e(.46,.79)
        rock=sin(pi*e(.12,.48))
        reply=sin(pi*e(.47,.85))
        row=opening(n,i,ids,t)
        if row:
            frames.append([row,'',0])
            continue
        row=[]
        flash=0
        prop=PROPS.get(code)
        if code=='ride':
            # Keep travellers beside a full-sized mount. The cast remains readable.
            x=264+93*move if count==2 else 345+96*move
            row.append(pose(157,x,339-7*abs(sin(pi*move*5)),158,1,3*arc,157))
            for j,c in enumerate(ids):
                x=(153+57*move if j==0 else 419+67*move) if count==2 else 183+101*move
                row.append(pose(c,x,346-8*abs(sin(pi*move*5+j)),172,1,5*arc,117 if count==2 else 145))
            frames.append([row,'',0])
            continue
        if code=='build':
            prop=163 if bg in (7,14,24) else 161 if bg in (2,19,31) else 162 if bg in (18,27,35,41,56) else 160
        if code=='work':
            prop=118 if bg in (8,16,33,68,76) else 172 if bg==84 else 166
        prop=OBJECTS.get(n,{}).get(i,prop)
        xs={1:[236 if prop else 320],2:[184,456],3:[158,346,485]}[count]
        for j,c in enumerate(ids):
            face=1 if j==0 else -1
            x=xs[j]
            y=337
            a=0
            h=203 if count<3 else 170
            w=155 if count<3 else 117
            if c in (2,101,111,246,248,285):h*=.76
            if code in ('talk','argue','meet'):
                beat=rock if j==0 else reply
                x+=face*((28 if code=='argue' else 14)*beat)
                if code=='meet':x-=face*38*(1-move)
                if code=='argue':
                    x-=face*14*(reply if j==0 else rock)
                    y-=abs(sin(t*pi*6))*beat*13
                a=face*beat*(12 if code=='argue' else 7)
            elif code in ('march','flee'):
                face=-1 if code=='flee' else 1
                x+=face*(move-.5)*(90 if count<3 else 46)
                y-=abs(sin(6*pi*move))*(15 if code=='flee' else 7)
                a=face*arc*(12 if code=='flee' else 5)
            elif code=='cheer':
                y-=max(0,sin(5*pi*t-j*.6))*arc*33
                a=-face*9*arc
            elif code=='mourn':
                a=face*13*lift
                h-=13*lift
            elif code=='wait':a=face*4*sin(2*pi*t)
            elif code in ('work','build','telegraph','print','hammer','tool'):
                a=face*(3+11*abs(sin(4*pi*t))*arc)
                y-=5*abs(sin(4*pi*t))*arc
            else:
                x+=face*12*(rock if j==0 else reply)
                a=face*(9*rock if j==0 else 8*reply)
            row.append(pose(c,x,y,h+2*sin(8*t+j),face,a,w))
        if prop is not None:
            center={1:393,2:320,3:253}[count]
            u=e(.19,.8)
            x=center
            y=295
            h=80
            ang=0
            width=122 if count<3 else 88
            if code=='train':
                x=186+261*u
                h=114
                width=186
                y=356-2*abs(sin(t*pi*10))
            elif code in ('build','fire'):
                h=4+115*move
                y=350
                width=148
                if code=='fire':h+=10*arc*sin(32*t)
            elif code in ('flag','lamp','strike','bell','cross','sword','bow','shield','telescope'):
                y=336-104*lift
                h=96
                ang=12*sin(7*pi*t)*arc
                flash=round((18 if code=='lamp' else 7)*sin(pi*e(.32,.68)))
            elif code in ('vote','print','read','write','sign','work','telegraph','map','seal','scroll','ledger'):
                h=60+37*lift
                y=324-43*lift
                ang=(7 if code in ('write','sign') else 3)*sin(8*pi*t)*arc
                if code in ('sign','seal'):
                    row.append(pose(138,x,318,102,1,0,width))
                    prop=116 if code=='seal' else 135
                    h=47
                    y=229+76*answer
                    flash=round(11*sin(pi*e(.73,.92)))
            elif code in ('ship','sail','rail','steam','cart','spinning'):
                h=131
                width=166
                if code in ('sail','ship','cart'):x=197+236*move
                y=351-5*abs(sin(5*pi*u))
            elif code=='crown':
                y=251-107*lift+44*answer
                h=85
                flash=round(9*sin(pi*e(.71,.95)))
            elif code in ('hammer','tool'):
                y=322-56*abs(sin(4*pi*u))
                ang=42*sin(8*pi*u)
            else:
                x+=(-1 if (n,i)==(142,2) else 1)*(u-.5)*(95 if count==2 else 51)
                y-=40*arc
                ang=8*sin(2*pi*u)
            if h>2:row.append(pose(prop,x,y,h,1,ang,width))
        frames.append([row,'',flash])
    return frames
