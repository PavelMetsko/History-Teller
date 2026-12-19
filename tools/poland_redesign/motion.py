"""Poland stage blocking, 25fps. The movie and game share one coordinate space."""
from stories import A
from stage import OBJECTS
from math import sin,cos,pi,hypot
from functools import lru_cache

def ease(x):
    x=min(1,max(0,x))
    return x*x*(3-2*x)
def ramp(t,start,stop):return ease((t-start)/(stop-start))
def asset(index):return 'pol_a'+str(index)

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
PROPS.update(write=135,read=138,sail=192,build=160,work=118,loaf=180,
             chest=121,scroll=174,cart=165,ledger=166,spinning=169,bible=171,ship=198,shield=210)
GESTURES=set('talk argue meet flee march cheer wait mourn'.split())

def opening(n,i,ids,t):
    p=pose
    u=ramp(t,.09,.82)
    wave=sin(pi*u)
    if n==1 and i==1:
        land=ramp(t,.09,.65)
        return [p(ids[0],176+51*u,342,192,1,-7*wave,155),
                p(178,418,185,91,1,0,180),
                p(176 if land<.97 else 177,273+152*land,100+33*land-19*sin(pi*land),86+7*sin(22*t)*wave,-1,-9*wave,110)]
    if n==1 and i==2:
        row=[p(c,x,338,163,1 if j==0 else -1,(-1 if j else 1)*7*wave,125)
             for j,(c,x) in enumerate(zip(ids,[160,328,480]))]
        if u>.08:row.append(p(179,320,155-13*u,108*ramp(u,.08,.71),1,0,128))
        return row
    if n==2 and i==2:
        return [p(ids[0],152,340,170,1,7*wave,118),
                p(ids[1],328,340,168,-1,-9*wave,116),
                p(ids[2],477,333,168,-1,-4*wave,115),
                p(180,388-176*u,310-24*wave,62,1,4*wave,83),
                p(143,400,351,61,1,0,78)]
    if n==3 and i==1:
        row=[p(ids[0],222,340,133,1,4*wave,119),p(ids[1],408,340,187,-1,-12*wave,147),
             p(181,353-92*wave,270-71*wave,63,-1,37*wave,83)]
        if t>.5:
            drop=ramp(t,.50,.83)
            row.append(p(182,262+42*drop,235+99*drop,39,1,71*drop,50))
        return row
    if n==3 and i==2:
        return [p(ids[0],320,337,147,1,3*wave,143),p(179,320,158,103*u+2,1,0,91)]
    if n==8 and i==2:
        return [p(ids[0],202,341,191-27*wave,1,14*wave,146),
                p(ids[1],431,342,188,-1,-10*wave,142),p(183,312,351,117,1,0,111),
                p(117,383-77*wave,238-84*wave,63,1,5*wave,69)]
    if n==94 and i==2:
        return [p(ids[0],185+63*u,340,181,1,7*wave,138),
                p(ids[1],464-104*wave,339-8*abs(sin(pi*u*4)),180,-1 if u<.54 else 1,9*wave,144)]
    if n==140 and i==1:
        return [p(ids[0],304-143*u,341-8*abs(sin(5*pi*u)),175,-1,-5*wave,130),
                p(ids[1],455,340,181,-1,-6*wave,141)]
    if n==88 and i==2:
        row=[p(ids[1],343+18*u,339,164,-1,15*u,118),p(ids[2],172+35*u,339,178,1,10*wave,133)]
        row.append(p(ids[0],487-18*u,166+6*u,96+11*u,-1,-5*wave,95))
        return row
    if n in (119,129) and i==(2 if n==119 else 1):
        return [p(c,base-134*ramp(t,.1+.11*j,.74+.1*j),340-10*abs(sin(pi*u*5)),187,-1,-9*wave,143)
                for j,(c,base) in enumerate(zip(ids,[298,469]))]
    if n==129 and i==2:
        return [p(ids[0],168+143*u,335-7*abs(sin(4*pi*u)),185,1,9*wave,154),
                p(ids[1],390+86*ramp(t,.42,.88),336,173,-1,19*u,136),
                p(199,226+139*u,260,102,1,47*u,93)]
    if n==135 and i==1:
        return [p(198,199+130*u,330-4*sin(11*t),164,1,3*sin(10*t),182),
                p(198,416+61*u,245+72*u,130-53*u,-1,33*u,129)]
    if n==151 and i==2:
        return [p(ids[0],153+41*u,311,148,1,7*wave,116),
                p(ids[1],240+89*u,347-8*abs(sin(4*pi*u)),181,1,8*wave,146),
                p(ids[2],406+73*u,336,173,-1,12*u,122)]
    if n==172 and i==1:
        return [p(ids[0],184,345,179,1,7*wave,134),p(ids[1],459,345,175,-1,-8*wave,130),
                p(200,320,319-34*u,108+44*u,1,0,131),p(116,327,165+98*u,45*u+2,1,-15*wave,53)]
    if n==179 and i==2:
        return [p(ids[1],156+31*u,303,145,1,6*wave,111),
                p(ids[2],434+49*u,310,164,-1,11*u,122),
                p(203,405,351,90,-1,0,124),
                p(ids[0],212+92*u,345-9*abs(sin(5*pi*u)),173,1,9*wave,112),
                p(202,257+67*u,308,148,1,39*wave,80)]
    if n==219 and i==0:
        return [p(ids[0],184,344,179,1,6*wave,136),p(ids[1],445,344,182,-1,-7*wave,139),
                p(217,318,336,98,1,0,108),p(204,297+47*u,205+39*u,87,1,49*u,63)]
    if n in (19,64) and i==(0 if n==19 else 1):
        kneel=ramp(t,.08,.28)-ramp(t,.71,.9)
        return [p(ids[0],219,340,185-20*kneel,1,6*kneel,147),
                p(ids[1],430,341,193,-1,-11*wave,151),
                p(117,373-61*wave,226-64*wave,68,1,-7*wave,63)]
    if n==114 and i==2:
        return [p(ids[0],150,337,157,1,5*wave,112),p(ids[1],475,337,156,-1,-6*wave,111),
                p(ids[2],312,283,162,1,6*wave,113),p(138,318,355,114,1,0,162),
                p(116,282,336,2+38*ramp(t,.21,.42)),p(116,355,336,2+38*ramp(t,.56,.75))]
    if n==183 and i==0:
        return [p(ids[0],187,340,183,1,10*wave,146),
                p(138,361,342,112,1,0,132),p(135,313+91*u,267+7*sin(17*t),79,1,12*wave,80),
                p(112,413,136+98*u,78-41*u,1,24*u,94)]
    if n==208 and i==2:
        return [p(ids[0],163+74*u,339-8*abs(sin(pi*u*4)),173,1,7*wave,135),
                p(ids[1],453,338,176,-1,-8*wave,140),
                p(220,210+174*u,287-34*wave,80,1,-12*wave,102)]
    if n==228 and i==2:
        return [p(ids[0],190,337,184,1,7*wave,146),
                p(ids[1],427,338-7*wave,146,-1,-5*wave,126),
                p(171,226+121*u,326-24*wave,64,1,6*wave,88)]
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
            special=gesture('poland',story,i,t,ids,PROPS,pose,ramp)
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
            if c in (2,101,111):h*=.76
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
        if n==137 and code=='telescope':row.append(pose(197,405,104,75,1,0,80))
        if n==196 and i==2:row.append(pose(147,297,179,73,1,33*move,77))
        if prop is not None:
            center={1:393,2:320,3:253}[count]
            u=e(.19,.8)
            x=center
            y=295
            h=80
            ang=0
            width=122 if count<3 else 88
            if n==87 and code=='sword':
                x=239+162*u
                h=99
                y=306-31*arc
            elif code=='train':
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
                x+=((u-.5)*95 if count==2 else (u-.5)*51)
                y-=40*arc
                ang=8*sin(2*pi*u)
            if h>2:row.append(pose(prop,x,y,h,1,ang,width))
        frames.append([row,'',flash])
    return frames
