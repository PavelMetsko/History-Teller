"""USA stage blocking, 25fps. The movie and game share one coordinate space."""
from stories import A
from math import sin,cos,pi,hypot
from functools import lru_cache

def ease(x):
    x=min(1,max(0,x))
    return x*x*(3-2*x)
def ramp(t,start,stop):return ease((t-start)/(stop-start))
def asset(index):return 'usr_a'+str(index)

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

PROPS={name:96+i for i,name in enumerate('give write sign vote print pay tea corn pot shell stone bead map flag bell key rifle wheel book lamp plane car cotton gold tool photo strike telegraph train ship sail build'.split())}
PROPS.update(grow=103,read=97,rail=154,work=120,ride=128,plane=144,car=145,ship=146,sail=147,
             basket=14,tip=14,tobacco=177,hide=178,grain=179,knots=176,cloth=188,
             gin=208,counter=209,punch=210,plan=216,bridge=217,
             picture=213,rescue=213,medical=140,camera=185,bike=137,science=186)
GESTURES=set('drill talk argue meet flee march cheer wait mourn'.split())

def animate(story,i):
    code=story['codes'][i]
    assert code in PROPS or code in GESTURES,(story['key'],code)
    ids=[story['cast'][j] for j in story['team'][i]]
    count=len(ids)
    n=int(story['key'])
    bg=story['bg'][i]
    frames=[]
    if n>=1001:
        from addition_motion import gesture
    for f in range(96):
        t=f/95
        if n>=1001:
            special=gesture('usa',story,i,t,ids,PROPS,pose,ramp)
            if special:
                frames.append([special,'',0])
                continue
        e=lambda a,b:ramp(t,a,b)
        move=e(.08,.81)
        arc=sin(pi*move)
        lift=e(.14,.46)
        answer=e(.46,.79)
        rock=sin(pi*e(.12,.48))
        reply=sin(pi*e(.47,.85))
        row=[]
        flash=0
        # The third participant witnesses the handover from the far right.
        xs={1:[249 if code in PROPS else 320],2:[186,454],3:[161,342,488]}[count]
        prop=PROPS.get(code)
        mobile=code in ('flee','march','ride','meet')
        if n==13 and i==2:
            row=[pose(ids[0],320+24*move,341,191,1,2*sin(8*t)),pose(113,334,348,98,1,31*sin(6*t))]
            frames.append([row,'',0])
            continue
        if n==207 and i>0:prop=222
        if n==202 and i==0:prop=221
        if code in ('sail','ship') and bg in (90,91,92):
            # Crew stand behind the gunwale, never on top of the water.
            boat=147 if bg in (91,92) else 212
            x=268+104*move
            y=351-3*sin(10*t)
            for j,c in enumerate(ids):
                row.append(pose(c,x+(j-(count-1)/2)*79,y-38,135,1 if j==0 else -1,0,85))
            row.append(pose(boat,x,y,95 if boat==147 else 86,1,2*sin(10*t),340))
            if boat==212:
                # A cutaway to the ship offshore replaces the crew close-up.
                if t<.44:
                    row=[pose(c,320+(j-(count-1)/2)*164,330,180,1 if j==0 else -1,0,142) for j,c in enumerate(ids)]
                    row.append(pose(147,320,355,128,1,0,386))
                else:row=[pose(212,x,y-24,213,1,2*sin(10*t),280)]
            frames.append([row,'',0])
            continue
        if code=='ride' and n==59:
            frames.append([[pose(165,188+254*move,335-10*abs(sin(t*pi*6)),223,1,3*sin(t*pi*6),221)],'',0])
            continue
        if n==210 and i==2:
            flight=e(.13,.88)
            x=195+231*flight
            row=[pose(144,x,263-135*flight,113,1,-9*arc,215),
                 pose(ids[0],163,348,119,1,-6*flight,90),
                 pose(ids[2],468,348,121,-1,0,95),pose(185,425,293,45,-1,-9*flight,54)]
            frames.append([row,'',round(36*sin(pi*e(.63,.73)))])
            continue
        if code=='car' and i==2:
            row=[pose(ids[0],162,337,154,1,0,111),pose(ids[1],477,337,153,-1,0,111),
                 pose(145,225+180*move,354-2*abs(sin(20*t)),152,1,0,203)]
            frames.append([row,'',0])
            continue
        for j,c in enumerate(ids):
            face=1 if j==0 else -1
            x=xs[j]
            y=337
            a=0
            h=203 if count<3 else 174
            w=155 if count<3 else 120
            if code in ('talk','argue','meet'):
                beat=rock if j==0 else reply
                x+=face*((28 if code=='argue' else 14)*beat)
                if code=='meet':x-=face*38*(1-move)
                if code=='argue':
                    x-=face*14*(reply if j==0 else rock)
                    y-=abs(sin(t*pi*6))*beat*13
                a=face*beat*(12 if code=='argue' else 7)
            elif code=='drill':
                face=1 if j==0 else -1
                a=face*9*sin(6*pi*t)*arc
                y-=abs(sin(6*pi*t))*arc*11
            elif n==67 and i==1:
                if j==0:
                    x=264-97*move
                    face=-1
                    y-=abs(sin(pi*6*t))*9
            elif n==108 and i==1:
                if j==2:
                    x-=28*move
                    y-=abs(sin(pi*6*t))*7
                else:face=1
            elif mobile:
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
            elif code=='wait':
                a=face*4*sin(2*pi*t)
            elif code in ('work','build','telegraph','print'):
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
            width=122 if count<3 else 92
            if code in ('counter','gin','punch'):
                y=346
                h=148
                width=152
                ang=2*arc*sin(t*36)
                if code=='counter':
                    row.append(pose(97,x+5,285-answer*80,48,-1,8,47))
                if code=='gin':
                    row.append(pose(118,x-36+56*move,244+42*move-22*arc,48-35*move,1,0,49))
            elif code=='ship':
                prop=146
                x=center
                h=99
                y=341
            elif code=='ride':
                h=143
                width=149
                y=348
            elif code=='tip':
                ang=74*answer
                y=305-42*lift
            elif code=='wheel' and n==222:
                y=341
                x=238+169*move
                ang=75*move
                h=79
            elif code=='bike':
                row.append(pose(221,194+156*move,354,105,1,0,147))
                x=340+142*move
                y=352
                h=93
            elif code=='tea' and story['key']=='56' and i==2:
                x=center-45+137*u
                y=282-126*sin(pi*u)-82*u
                ang=74*u
                h=87*(1-e(.65,.79))
                flash=round(14*sin(pi*e(.78,.93)))
            elif code in ('build','grow'):
                h=18+100*move
                y=350
                width=139
                if code=='build' and n<=7:prop=148
                elif code=='build' and n in (12,15,26,45,108,127,132):prop=130
                elif code=='build':
                    prop=120
                    h=78
                    ang=35*sin(t*pi*7)*arc
                    y=301-33*arc
            elif code=='plane' and i!=2:
                x=center
                y=331
                width=175
                h=100
            elif code=='rail':
                y=353
                h=67
                width=136
                x=center+42*move
            elif code in ('ship','sail','train','car','plane'):
                x=172+296*move
                width=164
                y=352-8*abs(sin(t*pi*4)) if code!='plane' else 351-222*move
                h=77 if code!='plane' else 85
                ang=-13*arc if code=='plane' else 2*sin(4*pi*t)
            elif code in ('flag','lamp','strike','bell'):
                y=336-110*lift
                h=98
                ang=12*sin(7*pi*t)*arc
                flash=round((24 if code=='lamp' else 9)*sin(pi*e(.32,.68)))
            elif code in ('vote','print','read','write','sign','work','telegraph','map'):
                h=65+33*lift
                y=324-43*lift
                ang=(7 if code in ('write','sign') else 3)*sin(8*pi*t)*arc
                if code=='sign':flash=round(10*sin(pi*e(.73,.92)))
            else:
                x+=((u-.5)*95 if count==2 else (u-.5)*50)
                y-=40*arc
                ang=8*sin(2*pi*u)
            if h>2:
                row.append(pose(prop,x,y,h,1,ang,width))
        frames.append([row,'',flash])
    return frames
