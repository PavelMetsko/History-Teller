"""Russia stage blocking, 25fps. The movie and game share one coordinate space."""
from stories import A
from stage import OBJECTS
from math import sin,cos,pi,hypot
from functools import lru_cache

def ease(x):
    x=min(1,max(0,x))
    return x*x*(3-2*x)
def ramp(t,start,stop):return ease((t-start)/(stop-start))
def asset(index):return 'rus_a'+str(index)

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
             chest=121,scroll=174,cart=165,ledger=166,spinning=169,bible=171,ship=198,shield=183,map=138,flag=184,stone=211,tea=232,train=206,clock=236)
GESTURES=set('talk argue meet flee march cheer wait mourn'.split())

def opening(n,i,ids,t):
    p=pose
    u=ramp(t,.08,.84)
    wave=sin(pi*u)
    e=lambda a,b:ramp(t,a,b)
    # A cargo travels between three pairs of hands. Leave the receiving
    # character in place at the end so a board can be read at a glance.
    if (n,i) in ((1,0),(1,2),(2,2),(4,0),(51,1),(51,2),(127,2)):
        prop=OBJECTS.get(n,{}).get(i,147)
        child=n in (2,51)
        a,b=ids
        left=196+27*e(.06,.32)
        right=454-36*e(.32,.68)
        x=left+52+(right-left-92)*u
        y=280+24*u-43*wave
        return [p(a,left,340,143 if a==2 else 183,1,11*wave,138),
                p(b,right,340,136 if b==2 else 180,-1,-11*sin(pi*e(.4,.96)),137),
                p(prop,x,y,69 if child or n==4 else 83,1,10*wave,88)]
    if (n,i) in ((1,1),(3,0),(4,1),(6,2),(7,0),(9,2),(10,2),(11,1),(13,0),(22,1),(24,0),(52,2),(72,2)):
        x=227+184*u
        y=349-5*sin(5*pi*t)
        row=[]
        for j,c in enumerate(ids):
            row.append(p(c,x-36+j*78,y-43,129 if c!=2 else 97,1,8*sin(5*pi*t),83))
        if n==1:row.append(p(177,x+42,y-27,70,1,0,66))
        return row+[p(176,x,y,106,1,3*sin(5*pi*t),245)]
    if n==2 and i==1:
        row=[p(181,461,338,148,1,0,134),p(ids[0],185,337,179,1,9*abs(sin(4*pi*u)),132)]
        for j in range(3):
            k=e(.07+j*.16,.28+j*.16)
            if k>0 and t<.69:row.append(p(180,403-119*k+31*j,266-52*sin(pi*k),29,1,0,29))
        if t>=.63:row.append(p(178,316,287,48+56*e(.63,.9),1,0,111))
        return row
    if n==3 and i==1:
        x=247+91*u
        row=[p(c,x-74+j*108,333-7*abs(sin(pi*u*5+j)),151,1,11*wave,101) for j,c in enumerate(ids)]
        return row+[p(176,x,350-3*abs(sin(5*pi*u)),130,1,-6*wave,250)]
    if n==3 and i==2:
        return [p(ids[0],252,338,184,1,6*wave,142),p(178,365,312-62*u,108,1,10*wave,113)]
    if n==194 and i==1:
        return [p(ids[0],253,293,151,1,7*wave,107),p(ids[1],388,293,151,-1,-8*wave,107),
                p(288,320,344-4*wave,91,1,0,295)]
    if n==13 and i==1:
        row=[p(ids[0],162,299,136,1,-9*wave,90),p(ids[1],243,305,139,1,-8*wave,87),
             p(176,206,348,103,1,-5*wave,211),p(ids[2],466,335,168,-1,-10*wave,125)]
        for j in range(3):
            k=e(.1+.1*j,.56+.1*j)
            if k>0:row.append(p(122,410-139*k-24*j,280-85*sin(pi*k)+31*k,36+54*k+6*sin(27*t+j),1,-32*sin(pi*k),73))
        return row
    if n==95 and i==1:
        return [p(ids[0],155+46*u,333,171,1,-4*wave,125),
                p(ids[1],432+66*e(.42,.93),332,170,-1,8*wave,116),
                p(183,225+37*u,314,83,1,-6*wave,86)]
    if n==165 and i==2:
        return [p(ids[0],187,340,181,1,7*wave,137),p(ids[1],449,340,193,-1,-5*wave,138),
                p(308,316,301-82*u,99,1,0,119)]
    if n==104 and i==1:
        return [p(ids[0],191,338,148-10*wave,1,7*wave,112),
                p(ids[1],331,338,183,-1,-11*wave,125),p(ids[2],477,338,171,-1,-5*wave,104),
                p(189,277-86*u,227-39*u-59*wave,64,1,-9*wave,86)]
    if n==143 and i==2:
        return [p(ids[0],215,339,140,1,4*wave,118),p(ids[1],422,339,168,-1,-4*wave,117),
                p(189,215,164+36*u,66,1,0,83),p(189,422,146+26*u,66,1,0,83)]
    if n==228:
        if i==0:
            row=[p(ids[0],219,339,180,1,13*wave,147),p(177,368,344,66+39*u,1,0,95)]
            for j in range(3):
                k=e(.01+.21*j,.49+.21*j)
                if k<1:row.append(p(179,293+73*k,298-65*sin(pi*k),67-29*k,1,28*k,62))
            return row
        x=194+248*u
        row=[p(ids[0],193,320,159,1,6*wave,127),p(ids[1],438,323,162,-1,-9*wave,123)]
        if i==1:
            return row+[p(335,x,352-2*abs(sin(pi*u*10)),119,1,0,227)]
        return row+[p(334,x,352-4*sin(5*pi*t),103,1,2*sin(5*pi*t),221)]
    if n==208 and i==1:
        row=[p(c,170+285*j,327,154,1 if j==0 else -1,5*wave,112) for j,c in enumerate(ids)]
        return row+[p(303,308,318+20*u,120-104*u,1,23*u,153)]
    if (n,i) in ((12,2),(49,0)):
        # The late prince is still while the surviving witness bows.
        return [p(ids[0],185,324,169,1,0,131),p(150,262,349,86,1,0,65),
                p(ids[1],438,340,181-14*u,-1,-18*u,136)]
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
            special=gesture('russia',story,i,t,ids,PROPS,pose,ramp)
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
        if code=='crown':prop=189 if n<165 else 205
        if code=='flag' and n>=153:prop=224
        if code=='wool' and n<150:prop=235
        if code=='sail' and n>145:prop=198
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
            prop=163 if bg in (7,22,31,45,46,56) else 161 if bg in (1,35,67,77) else 162 if bg in (32,36,40,52) else 160
        if code=='work':
            prop=118 if bg in (21,54,56,65,68,81) else 217 if bg==87 else 166
        prop=OBJECTS.get(n,{}).get(i,prop)
        xs={1:[236 if prop else 320],2:[184,456],3:[158,346,485]}[count]
        for j,c in enumerate(ids):
            face=1 if j==0 else -1
            x=xs[j]
            y=337
            a=0
            h=203 if count<3 else 170
            w=155 if count<3 else 117
            if c in (2,104,241,250,262,270,276):h*=.76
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
                x+=(u-.5)*(95 if count==2 else 51)
                y-=40*arc
                ang=8*sin(2*pi*u)
            if h>2:row.append(pose(prop,x,y,h,1,ang,width))
        frames.append([row,'',flash])
    return frames
