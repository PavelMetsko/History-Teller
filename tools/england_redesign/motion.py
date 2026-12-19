"""England stage blocking, 25fps. The movie and game share one coordinate space."""
from stories import A
from stage import OBJECTS
from math import sin,cos,pi,hypot
from functools import lru_cache

def ease(x):
    x=min(1,max(0,x))
    return x*x*(3-2*x)
def ramp(t,start,stop):return ease((t-start)/(stop-start))
def asset(index):return 'gbr_a'+str(index)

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
PROPS.update(write=135,read=138,sail=156,build=160,work=118,bag=176,sprout=177,harvest=178,loaf=179,axe=183,
             chest=121,scroll=174,cart=165,ledger=166,spinning=169,white=188,red=189,bible=171,coinbag=190)
GESTURES=set('talk argue meet flee march cheer wait mourn'.split())

def opening(n,i,ids,t):
    e=lambda a,b:ramp(t,a,b)
    p=pose
    u=e(.12,.79)
    if n==1:
        if i==0:
            x=171+109*u
            return [p(ids[0],x,338-7*abs(sin(pi*u*4)),197,1,6*sin(pi*u),150),
                    p(176,x+58,287-28*e(.59,.82),69,1,-10*u,85)]
        if i==1:
            row=[p(ids[0],186,340,185,1,12*sin(pi*e(.02,.4)),151),
                 p(ids[1],457,340,136,-1,-10*sin(pi*e(.24,.57)),109)]
            if t<.51:
                row.append(p(176,231,280,69,1,60*e(.1,.42),91))
                for j in range(5):
                    a=e(.14+j*.025,.42+j*.015)
                    row.append(p(137,232+(35+21*j)*a,273+65*a-42*sin(pi*a),10,1,0,9))
            for j in range(3):
                g=e(.42+j*.06,.84+j*.05)
                if g>0:row.append(p(177 if g<.55 else 178,262+j*55,350,2+102*g,1,3*sin(9*t+j),55))
            return row
        x=159+107*u
        return [p(ids[0],x,339-8*abs(sin(4*pi*u)),149,1,4*sin(3*pi*u),113),
                p(ids[1],435,340,184,-1,-9*sin(pi*e(.54,.91)),144),
                p(178,x+41+68*e(.57,.84),310-31*e(.58,.8),89,1,11*u,78)]
    if n==2:
        if i==0:return [p(ids[0],198,342,192,1,10*u,145),p(164,386,344,111,1,0,199)]
        if i==1:return [p(ids[0],187,340,190,1,6*sin(8*t),152),p(ids[1],445,340,193,-1,-5*sin(7*t),156),
                        p(181,247+145*u,292-33*sin(pi*u),76,1,0,99)]
        # Keep the lower end planted while the slab pivots up out of its pit.
        row=[p(ids[0],168,341,147,1,12-19*u,110),p(ids[1],454+28*u,328,145,-1,-8+18*u,108),
             p(ids[2],373+16*u,309,134,-1,8*u,92)]
        row.append(p(180,281,347,197,1,82*(1-u),98))
        return row
    if n==28 and i==1:
        return [p(ids[0],162+61*u,337,186,1,6*u,136),
                p(ids[1],325+144*u,336-14*abs(sin(5*pi*u)),175,1,14*sin(pi*u),130)]
    if n==43 and i==2:
        return [p(ids[0],153+191*u,343-9*abs(sin(pi*u*5)),170,1,7*sin(pi*u),119),
                p(ids[1],446,307,142,-1,-6*sin(pi*u),109),
                p(159,430,356,122,1,0,149)]
    if n==55 and i==1:
        thrust=e(.14,.46)
        fall=e(.43,.88)
        return [p(ids[0],165+122*thrust,343,186,1,12*sin(pi*thrust),151),
                p(ids[1],407+69*fall,342,186-35*fall,-1,22*fall,141),
                p(114,358+30*fall,294+56*fall,87,-1,75*fall,76)]
    if n==170 and i<2:
        if i==0:
            return [p(ids[0],179,340,185,1,10*sin(pi*u),142),
                    p(ids[1],449,340,182,-1,-10*sin(pi*u),150),
                    p(121,221+180*u,321-41*sin(pi*u),85,1,5*sin(2*pi*u),101)]
        x=449-228*u
        return [p(ids[0],x,340-11*abs(sin(5*pi*u)),193,-1,-10*sin(pi*u),151),
                p(121,x-55,318-12*abs(sin(5*pi*u)),81,1,-5,102)]
    if n==188 and i==1:
        return [p(ids[0],188,340,193,1,11*sin(pi*u),149),
                p(228,260+198*u,295+60*u-122*sin(pi*u),83-32*u,1,78*u,101)]
    if n==204 and i==1:
        x=204+250*u
        return [p(ids[0],168,304,165,1,6*sin(pi*u),121),
                p(ids[1],452,303,167,-1,-6*sin(pi*u),125),
                p(205,x,353-2*abs(sin(8*pi*u)),133,1,0,168),
                p(255,x-87,347-2*abs(sin(8*pi*u)),67,1,0,91)]
    if n==114 and i==2:
        # A third party enters between the challenger and the charge.
        charge=e(.05,.42)
        breakaway=e(.44,.9)
        return [p(ids[0],162,339,180,1,-7*charge,123),
                p(ids[1],482-122*charge+119*breakaway,339,187,-1,-10*charge+28*breakaway,126),
                p(ids[2],232+71*breakaway,223+125*breakaway,106+69*breakaway,1,7*sin(pi*u),119),
                p(114,261+88*breakaway,191+111*breakaway,54+28*breakaway,1,10*u,68)]
    if n==149 and i==1:
        row=[p(194,192+214*u,340,163,1,3*sin(9*t),206)]
        for j in range(3):
            scale=e(.12+j*.09,.57+j*.1)
            if scale>0:row.append(p(122,145+j*42+214*u,315,scale*(99+21*sin(t*24+j)),1,4,91))
        return row
    if n==115 and i==2:
        row=[p(c,x,342,153,1 if j==0 else -1,(-1 if j==2 else 1)*7*sin(pi*u),115)
             for j,(c,x) in enumerate(zip(ids,(160,312,481)))]
        if t<.57:
            for d,rose in [(-1,189),(1,188)]:
                k=e(.1,.57)
                row.append(p(rose,320+d*107*(1-k),179-49*k,65,1,25*d*k,75))
        else:
            row.append(p(223,320,130,62+36*e(.57,.84),1,0,110))
        return row
    if n==196 and i==1:
        # Two columns cross the line. Use the same ship silhouette at three depths.
        return [p(193,410-90*u,188,109,-1,3*sin(t*12),129),
                p(193,166+196*u,266,141,1,4*sin(t*10),154),
                p(193,249+189*u,354,160,1,4*sin(t*11),167)]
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
            special=gesture('england',story,i,t,ids,PROPS,pose,ramp)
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
        if bg in (9,81,139):
            x=218+191*move
            boat=192 if n<18 else 159 if n<54 else 195 if n<118 else 194 if n<165 else 193
            if n in (63,136):
                row=[pose(boat,x,316+35*move,190-162*move,1,65*move,288)]
                frames.append([row,'',0])
                continue
            row=[pose(boat,x,320-6*sin(10*t),191,1,3*sin(11*t),303)]
            if code not in ('sail','ship','wait','march','meet','talk') and prop:
                row.append(pose(prop,425,318,94,1,0,116))
            frames.append([row,'',0])
            continue
        if code=='build' and n==9:prop=118
        elif code=='build':
            prop=163 if bg in (10,24,25,58) else 161 if bg in (2,19,31) else 162 if bg in (27,35,41) else 160
        if code=='work':
            prop=118 if bg in (8,33,68,76) else 169 if bg==69 else 172 if bg==84 else 166
        prop=OBJECTS.get(n,{}).get(i,prop)
        if code in ('sail','ship') and n!=150:prop=195 if n<118 else 194 if n<165 else 193
        if n==3 and i<2:row.append(pose(196,333,151-70*(move if i==0 else 1-move),58,1,18*t))
        if n==154 and i==2:row.append(pose(201,320,352,93,1,0,104))
        xs={1:[236 if prop else 320],2:[184,456],3:[158,346,485]}[count]
        for j,c in enumerate(ids):
            face=1 if j==0 else -1
            x=xs[j]
            y=337
            a=0
            h=203 if count<3 else 170
            w=155 if count<3 else 117
            if c in (2,23,54,90,107,208,210,233):h*=.76
            if code in ('talk','argue','meet'):
                beat=rock if j==0 else reply
                x+=face*((28 if code=='argue' else 14)*beat)
                if code=='meet':x-=face*38*(1-move)
                if code=='argue':
                    x-=face*14*(reply if j==0 else rock)
                    y-=abs(sin(t*pi*6))*beat*13
                a=face*beat*(12 if code=='argue' else 7)
            elif code in ('march','flee','ride'):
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
        if n==204 and i==2:prop=255
        if n==150 and i==1:row.append(pose(229,212+228*move,280,69,1,0,120))
        if prop is not None:
            center={1:393,2:320,3:253}[count]
            u=e(.19,.8)
            x=center
            y=295
            h=80
            ang=0
            width=122 if count<3 else 88
            if prop in (205,212) or code=='train':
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
            elif code in ('ride','train','ship','sail','rail','steam','cart','spinning'):
                h=131
                width=166
                if code in ('train','ride','sail','ship','cart'):x=197+236*move
                y=351-5*abs(sin(5*pi*u))
            elif code=='crown':
                y=251-107*lift+44*answer
                h=85
                flash=round(9*sin(pi*e(.71,.95)))
            elif code in ('hammer','tool'):
                y=322-56*abs(sin(4*pi*u))
                ang=42*sin(8*pi*u)
            else:
                x+=((u-.5)*95 if count==2 else (u-.5)*51)*(-1 if n in (26,89,117,118,127,141,226) else 1)
                y-=40*arc
                ang=8*sin(2*pi*u)
            if h>2:row.append(pose(prop,x,y,h,1,ang,width))
        frames.append([row,'',flash])
    return frames
