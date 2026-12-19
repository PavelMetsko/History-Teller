"""Byzantium stage blocking, 25fps. The movie and game share one coordinate space."""
from stories import A
from stage import OBJECTS
from math import sin,cos,pi,hypot
from functools import lru_cache

def ease(x):
    x=min(1,max(0,x))
    return x*x*(3-2*x)
def ramp(t,start,stop):return ease((t-start)/(stop-start))
def asset(index):return 'byz_a'+str(index)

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
            row.append(pose(c,320+r*(380/len(team)+28*move),337,135 if c in (2,59) else 191+5*sin(pi*t),d,-d*7*move,360/len(team)))
        frames.append([row])
    return frames

PROPS=dict(crown=64,sword=113,shield=184,bow=115,seal=116,cross=79,hammer=118,
           wool=119,rose=120,box=121,fire=122,letter=176,cloth=75,apple=131,paper=138,
           flag=66,medicine=204,quill=135,ring=136,grain=74,give=138,sign=139,
           vote=140,pay=78,pot=143,stone=144,map=72,bell=146,key=147,wheel=148,
           book=73,lamp=150,gold=151,tool=152,strike=133,ship=180,ride=157,write=135,
           read=138,sail=190,build=160,work=118,scroll=174,cart=165,ledger=166)
GESTURES=set('talk argue meet flee march cheer wait mourn'.split())

def special(n,i,ids,t,code,bg,prop):
    p=pose
    u=ramp(t,.08,.84)
    wave=sin(pi*u)
    count=len(ids)
    if (n,i)==(5029,0):
        return [p(ids[0],185,337,161,1,7*wave,114),p(76,335-16*wave,348,149,1,-7*wave,184),
                p(122,417,273,1+86*sin(pi*ramp(t,.28,.66)),1,53,79)]
    if (n,i)==(5030,2):
        x=216+219*u
        return [p(71,142,255+91*u,83,1,0,96),p(ids[0],x,284,138,1,5*wave,90),p(190,x,350,95,1,3*wave,197)]
    if (n,i)==(5030,1):
        x=255+133*u
        row=[p(c,x-116+j*222,339-6*abs(sin(6*pi*u)),149,1,7*wave,103) for j,c in enumerate(ids)]
        return row+[p(165,x,350,112,1,0,158),p(91,x,279,131,1,-4*wave,172)]
    if (n,i)==(5031,2):
        return [p(ids[0],232,338,177,1,8*wave,139),p(prop,354,340-119*u,133,1,3*wave,143)]
    if (n,i)==(1010,0):
        return [p(80,175+280*u,236,99,1,2*wave,162),
                p(ids[0],194+19*wave,343,152,1,9*wave,124),p(ids[1],446-19*wave,343,158,-1,-10*wave,122)]
    if (n,i)==(1015,1):
        return [p(ids[0],158,340,159,1,8*wave,111),p(ids[1],472,340,161,-1,-10*wave,115),
                p(87,320,350,103+55*u,1,3*sin(10*pi*u),164)]
    if (n,i)==(1003,0):
        return [p(ids[0],211,342,177,1,11*wave,149),p(81,352,345,62+45*u),
                p(118,333,263-66*abs(sin(4*pi*u)),86,-1,22*wave,114)]
    if (n,i)==(5014,1):
        return [p(ids[0],210,339,181,1,8*sin(3*pi*u),135),p(88,395,297,38+141*u,1,0,166)]
    if (n,i)==(22,1):
        x=226+188*u
        y=350-5*sin(5*pi*t)
        return [p(ids[0],x-40,y-66,151,1,3*wave,100),p(190,x,y,125,1,2*wave,226),p(121,x+43,y-41,56)]
    if code=='crown':
        # The giver, recipient and witness have different roles.
        target=1 if n in (20,1030,2024,3006,3012,4025,4032,5003) else 2 if n==1028 else 0

        positions={1:[320],2:[221,422],3:[168,318,477]}[count]
        row=[]
        for j,c in enumerate(ids):
            h=138 if c in (2,35,59) else 173
            row.append(p(c,positions[j],340,h-10*wave,1 if j==0 else -1,5*wave,124))
            if (j in (1,2) if n==3032 else j==target or n in (3027,3031,4031)):
                x=positions[j]
                row.append(p(prop,x,340-row[-1][3]+24-83*(1-u),55,1,0,78))
        return row
    if (n,i)==(1020,1) or (n,i)==(1020,2):
        return [p(ids[0],194,336,165,1,8*wave,127),p(88,395,319,171,1,0,160),
                p(ids[1],394,299,25+113*u,-1,0,102)]
    if n==1 and i==2:
        # The quay chosen on the map becomes a city.
        return [p(ids[0],163,340,168,1,7*wave,119),
                p(70,324,349,12+148*u,1,0,180),
                p(ids[1],464,341,158,-1,-10*abs(sin(4*pi*u)),112),
                p(118,401,285-41*abs(sin(4*pi*u)),56,-1,-26*wave,73)]
    if code=='sail' or bg in (0,55,63,66,67,68) and code in ('ship','flee','sword','wait','fire','meet'):
        swell=sin(5*pi*t)
        if code in ('fire','sword','wait') and count>1:
            row=[]
            for j,c in enumerate(ids):
                face=1 if j<count-1 else -1
                x=320-face*(158-60*u)+(j-0.5)*75*(face==1 and count==3)
                row.append(p(c,x,304-4*swell,133,face,face*8*wave,86))
            for d in (1,-1):
                row.append(p(190,320-d*(158-60*u),349-4*swell,98,d,3*swell,188))
            if code=='fire' and wave>.05:
                row.append(p(122,252+141*u,287,100*wave,1,58,77))
            return row
        x=235+170*u
        y=350-5*swell
        gap=79 if count==3 else 92
        row=[p(c,x+gap*(j-(count-1)/2),y-54,148,1,4*swell,84) for j,c in enumerate(ids)]
        row.append(p(190,x,y,103,1,3*swell,273 if count==3 else 228))
        return row
    if count==2 and code in ('give','pay','letter','key','grain','box','gold','ring','cloth','map','book'):
        a,b=ids
        left=175+34*ramp(t,.05,.33)
        right=465-34*ramp(t,.4,.78)
        x=left+59+(right-left-118)*u
        y=303+20*((a in (2,59))*(1-u)+(b in (2,59))*u)-37*wave
        return [p(a,left,340,138 if a in (2,59) else 188,1,8*wave,142),
                p(b,right,340,138 if b in (2,59) else 181,-1,-9*sin(pi*ramp(t,.42,.92)),141),
                p(prop,x,y,52 if code in ('pay','ring') else 76,1,10*wave,94)]
    if code=='sword' and count==2:
        impact=ramp(t,.17,.45)-ramp(t,.5,.86)
        row=[]
        for j,c in enumerate(ids):
            d=1-2*j
            x=320-d*(151-47*impact)
            row.extend([p(c,x,340,181,d,d*10*impact,136),
                        p(113,x+d*57,300-17*impact,110,d,d*(-35+37*impact),101)])
        return row
    if code=='build' and count==2:
        return [p(ids[0],160,340,168,1,8*wave,115),p(ids[1],471,341,164,-1,-9*wave,114),
                p(prop,318,350,18+150*u,1,0,181)]
    return None

def animate(story,i):
    n=int(story['key'])
    code='march' if (n,i)==(8,2) else story['codes'][i]
    assert code in PROPS or code in GESTURES,(n,code)
    ids=[story['cast'][j] for j in story['team'][i]]
    count=len(ids)
    bg=story['bg'][i]
    frames=[]
    for f in range(96):
        t=f/95
        e=lambda a,b:ramp(t,a,b)
        move=e(.08,.84)
        arc=sin(pi*move)
        lift=e(.14,.46)
        answer=e(.46,.79)
        rock=sin(pi*e(.12,.48))
        reply=sin(pi*e(.47,.85))
        prop=OBJECTS.get(n,{}).get(i,PROPS.get(code))
        row=special(n,i,ids,t,code,bg,prop)
        if row:
            frames.append([row,'',0])
            continue
        row=[]
        flash=0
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
            prop=163 if bg in (7,22,23,52) else 161 if bg in (35,67,77) else 162 if bg in (26,36,40,48) else 160
        if code=='work':
            prop=118 if bg in (13,21,41,54,65,68,81) else 217 if bg==87 else 166
        prop=OBJECTS.get(n,{}).get(i,prop)
        xs={1:[236 if prop else 320],2:[184,456],3:[158,346,485]}[count]
        for j,c in enumerate(ids):
            face=1 if j==0 else -1
            x=xs[j]
            y=337
            a=0
            h=203 if count<3 else 170
            w=155 if count<3 else 117
            if c in (2,59):h*=.76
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
            if code in ('build','fire'):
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
            elif code in ('hammer','tool'):
                y=322-56*abs(sin(4*pi*u))
                ang=42*sin(8*pi*u)
            else:
                x+=(u-.5)*(95 if count==2 else 51)
                y-=40*arc
                ang=8*sin(2*pi*u)
            if h>2:row.append(pose(prop,x,y,h,1,ang,width))
        frames.append([row,'',flash])
    return frames
