"""Italy stage blocking, 25fps. The movie and game share one coordinate space."""
from stories import A
from stage import OBJECTS
from math import sin,cos,pi,hypot
from functools import lru_cache

def ease(x):
    x=min(1,max(0,x))
    return x*x*(3-2*x)
def ramp(t,start,stop):return ease((t-start)/(stop-start))
def asset(index):return 'ita_a'+str(index)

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
            row.append(pose(c,320+r*(380/len(team)+28*move),337,79 if c==336 else 191+5*sin(pi*t),d,-d*7*move,360/len(team)))
        frames.append([row])
    return frames

PROPS={name:112+i for i,name in enumerate('''crown sword shield bow seal cross hammer wool rose box fire letter tea clock coal cotton
steam cloth telescope apple paper flag medicine quill ring grain give sign vote print pay pot
stone map bell key wheel book lamp gold tool strike telegraph rail ship ride train longship'''.split())}
PROPS.update(write=135,read=138,sail=192,build=160,work=118,grain=137,
             chest=121,scroll=174,cart=165,ledger=166,spinning=169,bible=171,ship=198,shield=184,map=138,flag=133,stone=211,train=206)
GESTURES=set('talk argue meet flee march cheer wait mourn'.split())

def opening(n,i,ids,t):
    p=pose
    u=ramp(t,.08,.84)
    wave=sin(pi*u)
    e=lambda a,b:ramp(t,a,b)
    # Pass the same object between the hands of the sender and recipient.
    if (n,i) in ((1,0),(1,2),(3,0),(3,2),(115,2)):
        a,b=ids
        left=181+33*e(.06,.32)
        right=454-36*e(.32,.68)
        x=left+69+(right-left-136)*u
        y=(319 if n==3 else 289)+(18*(1-u) if a==2 else 18*u if b==2 else 0)-38*wave
        return [p(a,left,340,136 if a==2 else 183,1,11*wave,138),
                p(b,right,340,136 if b==2 else 180,-1,-11*sin(pi*e(.4,.96)),137),
                p(OBJECTS[n][i],x,y,67 if n==1 else 74,1,10*wave,86)]
    if n==1 and i==1:
        x=172+261*u
        y=340-12*abs(sin(pi*u*6))
        return [p(ids[0],x,y,151,1,7*wave,124),p(176,x+44,y-48,47,1,7*sin(6*pi*u),65)]
    if n==3 and i==1:
        x=215+206*u
        y=352-6*sin(5*pi*t)
        return [p(ids[0],x-55,y-34,132,1,5*sin(5*pi*t),83),
                p(180,x+10,y,158,1,3*sin(5*pi*t),218),
                p(178,x+48,y-26,56,1,0,86)]
    if n==14 and i==2:
        return [p(ids[0],159,339,151,1,8*wave,112),p(ids[1],470,341,157,-1,-8*wave,115),
                p(309,319,351-4*sin(5*pi*t),150,1,2*sin(4*pi*t),190)]
    if n==115 and i==1:
        return [p(ids[0],199,336,185,1,11*wave,142),p(212,398,335,117+40*u,1,0,130),
                p(118,286+32*u,292-40*u-21*abs(sin(5*pi*u)),85,1,35*sin(9*pi*u),85)]
    if n==122 and i==0:
        row=[p(ids[0],170,338,154,1,5*wave,109),p(ids[1],462,338,151,-1,-11*wave,112)]
        row.append(p(213 if t<.58 else 214,317,348,74+94*u,1,0,163))
        return row
    if n==191 and i==2:
        return [p(ids[0],183,336,173,1,6*wave,127),p(ids[1],458,336,174,-1,-6*wave,137),
                p(304,317,331-121*u,112,1,7*wave,154)]
    if n==17 and i in (0,1):
        row=[p(ids[0],185,337,168,1,8*abs(sin(pi*u*4)),129)]
        if i==0:
            row.append(p(324,370,337,120,1,0,158))
            row.append(p(118,275+61*u,294-42*abs(sin(pi*u*4)),80,1,26*wave,82))
        else:
            row.extend([p(325,405,327,137+58*u,1,0,184),p(ids[1],405,313,10+149*u,1,0,115)])
        return row
    if n==25 and i<2:
        x=257 if i else 300
        row=[p(ids[0],x,339,194,1,4*wave,141),
             p(ids[1],x+45+4*wave,312-5*sin(4*pi*t),79,1,-9+5*sin(4*pi*t),80)]
        if i:
            row.extend([p(ids[2],451,338,178,-1,-10*wave,129),p(189,393-31*u,263-39*wave,57)])
        return row
    if n==50 and i==2:
        row=[p(c,164+j*151,340,155,1 if j<2 else -1,5*wave,111) for j,c in enumerate(ids)]
        for j in range(2):
            k=e(.01+.4*j,.49+.4*j)
            row.append(p(112,164+j*151,130+67*k,55,1,0,74))
        return row
    if n==63 and i==0:
        return [p(ids[0],206,341,184-28*u,1,15*u,132),p(ids[1],425,341,181,-1,-9*wave,128)]
    if n==169 and i==0:
        return [p(ids[0],186,341,187,1,10*wave,140),p(301,288,342,153,1,-7*wave,143),
                p(302,442,207,21+112*u,1,0,136)]
    if n==228 and i!=1:
        a,b=ids
        left=174+38*e(.12,.38)
        right=454-36*e(.36,.74)
        return [p(a,left,340,143 if a==240 else 183,1,9*wave,130),
                p(b,right,340,180,-1,-10*sin(pi*e(.4,.96)),136),
                p(332,left+67+(right-left-132)*u,302-47*wave,65,1,11*wave,79)]
    if n==228 and i==1:
        return [p(ids[0],320,310,161,1,5*wave,132),p(229,211+218*u,353-2*abs(sin(t*pi*10)),116,1,0,226)]
    if n==225 and i==0:
        x=185+255*u
        return [p(ids[0],x,341-5*abs(sin(6*pi*u)),173,1,6*wave,174)]
    if n==147 and i==2:
        return [p(ids[0],245,339,194,1,8*wave,155),p(298,333+41*u,244-34*abs(sin(5*pi*u)),110,1,11+14*sin(4*pi*u),101)]
    if (n,i) in ((210,1),(218,2),(226,2)):
        x=236+170*u
        return [p(c,x-62+111*j,287-6*wave,125,1 if j==0 else -1,5*wave,91) for j,c in enumerate(ids)]+[
                p(238,x,353-6*wave,119,1,3*sin(4*pi*t),252)]
    if n==212 and i==2:
        return [p(ids[0],254,338,185,1,4*wave,137),p(300,387,342-97*u,129,1,5*wave,142)]
    if n==38 and i==1:
        return [p(ids[0],232,340,170-16*wave,1,7*wave,138),p(ids[1],423,341,182,-1,-9*wave,141),
                p(188,341-106*u,262-81*u-72*wave,69,1,0,85)]
    if n==104 and i==0:
        return [p(ids[0],193,338,173,1,8*wave,128),p(ids[1],443,338,175,-1,-7*wave,132),
                p(176,384-125*u,305-50*wave,69,1,0,84)]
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
            special=gesture('italy',story,i,t,ids,PROPS,pose,ramp)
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
        if code=='crown':prop=188 if n<39 else 112
        if code=='flag' and n>=200:prop=300
        if code=='pay' and n<39:prop=179
        if code=='sail' or (n,i) in ((164,2),(95,1)):
            swell=sin(5*pi*t)
            x=222+188*move
            y=350-5*swell
            if n==95:
                for j,c in enumerate(ids):
                    k=1 if not j else -1
                    xx=320-k*(163-57*move)
                    row.extend([pose(c,xx,y-36,131,k,k*8*arc,95),pose(190,xx,y,92,k,3*swell,177)])
            else:
                cargo={27:344,112:211,40:178}.get(n)
                row=[pose(c,x-46+93*j,y-42,137,1,4*swell,90) for j,c in enumerate(ids)]
                row.append(pose(190,x,y,119,1,3*swell,237))
                if cargo:row.append(pose(cargo,x+49,y-40,67,1,3*swell,87))
                if n==164:row.append(pose(198,487-93*move,185,93,-1,-4*swell,137))
            frames.append([row,'',0])
            continue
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
            if c in (2,104,240,250,260,284,336):h*=.76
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
