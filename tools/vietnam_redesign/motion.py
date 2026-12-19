"""Vietnam stage blocking, 25fps. The movie and game share one coordinate space."""
from stories import T,A,lines
from math import sin,cos,pi,hypot
from functools import lru_cache

directions={key:codes for p in T.glob('*.moves') for key,*codes in lines(p)}
assert len(directions)==230 and all(len(v)==3 for v in directions.values())
def ease(x):
    x=min(1,max(0,x))
    return x*x*(3-2*x)
def ramp(t,start,stop):return ease((t-start)/(stop-start))
def asset(index):return 'vnr_a'+str(index)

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

def special(key,i,ids,t):
    # Character cutaways replace the whole pose at contact, never a floating head.
    e=lambda a,b:ramp(t,a,b)
    bob=3*sin(10*t)
    pop=lambda at:round(48*max(0,1-abs(t-at)*19))
    p=pose
    if key=='96':
        if i==0:
            lean=e(.26,.65)
            return [p(ids[0],192,336,222+bob,1,7*lean,173),
                    p(ids[1],470-57*lean,338,148+bob,-1,-8*lean,126),
                    p(363,269+46*lean,284+24*lean,85,1,10-16*lean)],0
        if i==1:
            nod=sin(pi*e(.44,.9))
            return [p(ids[0],135+73*e(.02,.4),338,148+bob,1,5*sin(9*t),126),
                    p(ids[1],428,338,216+bob,-1,-10*nod,165),
                    p(363,277+78*e(.33,.72),298-39*nod,78,1,10-20*nod)],0
        lower=e(.24,.74)
        bend=sin(pi*e(.15,.96))
        return [p(ids[0],178,336,213+bob,1,6*e(.36,.72),162),
                p(ids[1],465-28*bend,338,211-22*bend,-1,-14*bend,155),
                p(399,384-66*lower,246+98*lower,71,1,-9*(1-lower),95)],pop(.75)
    if key=='1':
        if i==0:
            arrival=e(0,.52)
            lord=p(336,206+55*arrival,248-63*sin(5*t),133+arrival*47,1,6*sin(8*t)) if t<.44 else p(0,209+27*arrival,334,225+bob,1,7*e(.53,.82),171)
            return [lord,p(1,463-52*arrival,333,211-bob,-1,-6*e(.54,.87),169),p(359,322,278-57*e(.51,.89),8+61*e(.45,.79))],pop(.44)
        if i==1:
            if t>.78:return [p(368,320,333,263+bob)],pop(.78)
            return [p(1,214,336,226,1,10*e(.12,.45),174),p(337 if t<.53 else 338,388,335-abs(sin(t*44))*12*e(.13,.5),147+bob,1,6*sin(t*39)*e(.1,.43),202)],pop(.53)
        part=e(.13,.77)
        return [p(369,222-42*part,332,183,-1,0,153),p(370,418+42*part,332,182,1,0,153),p(2 if t<.68 else 371,320,343,94+120*part,1,0,156)],pop(.68)
    if (key,i)==('1x1',1):
        return [p(382,313,339,238+bob,1,0,336),p(395,393,322,59+12*e(.3,.7))],0
    if (key,i)==('2',1):
        return [p(5,198,301-bob,175,1,0,154),p(3,422,334,191,-1,-8*e(.3,.65),151),p(340,318,298-71*e(.12,.83),4+101*e(.13,.5),1,0,132)],pop(.47)
    if (key,i)==('3',0):
        return [p(ids[0],185+41*e(.0,.4),338,204,1,8*e(.34,.74),193),p(7,421,334,96+17*e(.48,.61),-1,-9*sin(pi*e(.19,.89)))],pop(.55)
    scene=(key,i)
    # A paper, tool or gift must be visible while it passes between people.
    # These are board coordinates, shared with the film renderer.
    def pair():
        return [p(ids[0],176,336,198+bob,1,6*sin(pi*e(.07,.55)),145),
                p(ids[-1],464,336,194-bob,-1,-7*sin(pi*e(.4,.96)),145)]
    def handoff(obj,h=86,w=120):
        u=e(.21,.76)
        return pair()+[p(obj,244+148*u,292-40*sin(pi*u),h,1,6*sin(2*pi*u),w)],pop(.76)
    if key in ('23x2','58x1'):
        if i==0:return [p(ids[0],219,339,194+bob,1,7,143),p(420,381,319,41+83*e(.13,.74),1,0,156)],0
        if i==1 or key=='23x2':return handoff(420,76,92)
    if scene==('90',1):
        u=e(.12,.67)
        return pair()+[p(426,212,350,83),p(396,249+140*u,284-64*sin(pi*u),62)],pop(.68)
    if scene==('3x2',2):
        u=e(.12,.84)
        return [p(ids[0],174,341,190,1,9*e(.09,.38),142),
                p(ids[1],489-11*u,276+bob,123,-1,0,105),
                p(386,489-11*u,321+bob,88,-1,0,135),
                p(387,219+210*u,289+28*u-50*sin(pi*min(1,2*u))+bob,61,1,14*u,78)],0
    if scene==('7',2):return handoff(403)
    if scene==('7x1',2):
        u=e(.53,.73)
        return pair()+[p(344,312-10*sin(pi*u),270,118,1,-12,149),
                       p(403,324+161*u,208-38*u,42,1,76,45)],pop(.54)
    if scene==('64x1',0):return handoff(406)
    if scene==('51x1',2):
        row=pair()
        for j in range(3):
            u=e(.07+j*.2,.48+j*.21)
            if u>0:row.append(p(425,265+55*j,348,73*u,1,0,66))
        return row,0
    if scene in [('15',2),('72',2)]:
        return [p(ids[0],218,333,193,1,24*sin(pi*e(.16,.96)),147),p(411,416,330,183)],0
    if scene==('19x1',1):
        return [p(ids[0],210,338,198,1,8*sin(9*t),161),
                p(396,398,326-48*sin(pi*e(.2,.8)),20+104*e(.11,.56),1,12*sin(7*t))],pop(.6)
    if scene==('21x1',1):
        u=e(.05,.94)
        return [p(ids[0],172+145*u,334+bob,201,1,9,147),p(404,292+145*u,348,119,1,2*sin(18*t),170)],0
    if scene==('24x1',2):return handoff(402,105,141)
    if scene==('32',2):
        u=e(.23,.59)
        return [p(ids[2],458,328,168,-1,-9,127),
                p(ids[0],158+43*e(.05,.4)-32*e(.6,.9),337,197,1,7-15*e(.56,.8),135),
                p(358,221+35*u,290,98,1,21-60*e(.55,.88),76),
                p(ids[1],434-112*u,353,216,-1,-8*sin(pi*u),158)],pop(.57)
    if scene in [('37x1',2),('43x1',2)]:
        u=e(.24,.75)
        row=pair()
        if u<.98:row.append(p(352 if key=='37x1' else 363,320,228+86*u,108*(1-u)+1,1,25*u))
        row.append(p(351,320,345,54+78*sin(pi*e(.13,.96))+6*sin(27*t),1,0,137))
        return row,0
    if scene==('40',2):
        u=e(.1,.8)
        return [p(ids[0],213,335,200,1,-8*u,155),p(407,299+110*u,248-72*u,88,1,8*(1-u),132)],0
    if scene==('46x1',1):
        return pair()+[p(405,312,351,25+72*e(.1,.82),1,0,174),
                       p(421,364,288+26*sin(20*t),97,-1,19*sin(20*t),90)],0
    if scene==('47',2):return handoff(406)
    if scene in [('6x1',2),('71x1',2)]:
        u=e(.1,.9)
        row=[p(ids[0],173+253*u,320,171,1,12+7*sin(19*t),131)]
        for j in range(4):
            q=e(.07+j*.21,.27+j*.21)
            if q>0:row.append(p(425,177+84*j,350,68*q,1,0,72))
        return row,0
    if scene==('50x2',2):
        # The boat rounds the mark while the court observes from shore.
        u=e(.04,.95)
        a=pi*u
        x=322+125*sin(a)
        y=207+65*(1-cos(a))
        return [p(ids[0],143,309,148,1,0,99),p(ids[1],224,333,128,1,6*sin(a),90),
                p(356,219,343,66,1,0,80),p(409,x,y+bob,114,1 if u<.5 else -1,5*sin(2*a),159)],pop(.43)
    if scene==('63x1',1):
        u=e(.1,.75)
        return [p(ids[0],198,336,196,1,10*(1-u),140),p(400,409,336,61+157*u,1,0,179)],pop(.76)
    if scene==('63x1',2):
        swing=e(.14,.46)-e(.46,.79)
        ring=max(0,t-.46)
        return pair()+[p(400,292,279,210,1,-7*sin(32*ring)*(1-ring)**3,156),
                       p(401,422-51*swing,265-9*swing,75,1,9*(1-swing),125)],pop(.47)
    if scene==('78x2',1):return pair()+[p(416,320,334,70+63*e(.14,.77),1,0,137)],pop(.77)
    if scene==('78x2',2):
        return [p(416,x,231,124,1,0,121) for x in (194,320,446)]+[p(ids[0],215,349,155,1,6*sin(4*t),120),p(ids[1],416,351,155,-1,-9*sin(pi*t),114)],0
    if scene==('78x3',0):return pair()+[p(422,320,337,137,1,0,145)],0
    if scene==('78x3',2):
        u=e(.05,.95)
        return [p(365,231+210*u,211+bob,123,1,0,196),
                p(ids[0],175,343,154,1,0,111),p(ids[1],287,346,146,1,0,112),
                p(ids[2],450,344,169,-1,-5*sin(pi*u),128)],0
    if scene==('89',2):return handoff(417,134,144)
    if scene==('95',1):return pair()+[p(424,320,343,144,1,0,145),p(353,295+63*e(.12,.88),237,64)],0
    if (key,i)==('31',1):
        v=e(.2,.8)
        return [p(104,209,331,180,1,6*sin(pi*v),137),p(105,430,331,171,-1,-5*v,142),p(385,255+133*v,256-115*sin(v*pi),54,1,25*cos(v*pi))],0
    if (key,i)==('66',2):
        x=185+132*e(.1,.89)
        return [p(ids[0],x,321,132,1,0,103),p(384,x,343,192,1,0,172),p(ids[-1],453,343,183,-1,-6*sin(t*pi),129)],0
    if (key,i) in [('90',2),('93x1',1)]:
        x=166+285*e(.03,.93)
        return [p(389,x,219,94),p(ids[0],156,342,153,1,0,117),p(ids[1],286,335,140,1,0,115),p(ids[2],438,346,159,-1,0,120)],0
    if (key,i)==('80',0):
        return [p(390,391-38*e(.06,.68),296+bob,202,-1),p(388,200,270,1+120*abs(sin(t*pi*3))**4)],max(pop(.16),pop(.5),pop(.83))
    if (key,i)==('2',2):
        return [p(4,425,336,231,-1,-6*e(.44,.8),177),p(372,178+55*e(.03,.54),337,202,1,0,196)],0
    if (key,i)==('3',1):
        return [p(8,203,336,190,1,4,150),p(7,424,341,88+177*e(.28,.92),-1,0,179),p(361,255+114*e(.1,.51),322-44*sin(t*pi),72*(1-e(.45,.68))+1)],pop(.63)
    if (key,i)==('3',2):
        a=e(.02,.58)
        return [p(10,412+72*e(.45,.87),331,181-64*e(.49,.8),-1,20*e(.46,.79),122),p(373,200+117*a,330-38*sin(pi*a)-48*e(.78,1),214,1,-9*sin(pi*a),232)],pop(.5)
    if (key,i)==('4',2):
        return [p(342,207,345,115+138*e(.21,.88),1,0,222),p(343,428-39*e(.1,.6),346,95+117*e(.11,.6)-60*e(.63,.98),-1,0,231),p(11,202,219-62*e(.15,.83),106),p(12,447,243-57*sin(t*pi),113,-1)],pop(.55)
    if (key,i) in [('5',0),('5',2),('7x1',1)]:
        row=[p(ids[0],185,332,195,1,4,140),p(ids[-1],453,332,192,-1,-4,140),p(344,320,319,121,1,0,159)]
        if (key,i)!=('5',2):
            s=e(.25,.78)
            row.append(p(345,325-99*s if key=='5' else 418-99*s,245-76*sin(s*pi),49))
        return row,pop(.67)
    if (key,i)==('10',1):
        return [p(32,423+49*e(.33,.86),337,159,-1,12*e(.44,.88),109),p(374,209+47*e(.05,.79),336-abs(5*sin(18*t)),250,1,0,248)],0
    if (key,i)==('23',2):
        return [p(336,210+202*t,167-21*sin(7*t),103,1,-5),p(76,284,326,147,1,-6),p(364,294,350+bob,99,1,0,231)],pop(.27)
    if (key,i) in [('18',1),('37',0)]:
        return [p(377,305,335+bob,225,1,0,291),p(350,423,353,155-74*e(.26,.64),1,0,115)],pop(.44)
    if (key,i) in [('18',2),('37',1),('37',2)]:
        ebb=(key,i)!=('37',1)
        s=e(.1,.65)
        row=[p(351 if i==2 and key=='37' and t>.58 else 349,463-116*s,271+54*s,159 if ebb else 153,-1,-13*e(.58,.93) if ebb else 0,179)]
        if ebb:
            row+=[p(350,x,353,8+112*s,1,0,107) for x in (296,399)]
        row.append(p(376,262-87*s,340+bob,151,-1,0,173))
        return row,pop(.61) if ebb else 0
    if (key,i)==('6',0):
        return [p(20,227,321,177),p(364,242,348+bob,114),p(346,420-96*e(.13,.77),350-149*e(.07,.82),112,1,-22*e(.04,.77))],pop(.56)
    if (key,i)==('6',2):
        return [p(378,216,330+bob,211,1,0,217),p(347 if t<.55 else 379,460-61*sin(t*pi),348-37*sin(pi*t),96,-1,0,135)] if t<.55 else [p(19,215,306,159),p(364,225,337+bob,93),p(379,406+43*e(.55,1),326+17*e(.55,1),131,-1,0,141)],pop(.55)
    return None

PROPS=dict(crown=354,robe=355,give=352,read=353,write=362,learn=363,gift=360,pay=360,food=361,sword=358,lotus=359,drum=356,rise=357,sail=364,ship=349,steam=365,fire=351,key=366,free=367)
def animate(story,i):
    key=story['key']
    code=directions[key][i]
    ids=[story['cast'][j] for j in story['team'][i]]
    if code.startswith('-'):ids.reverse();code=code[1:]
    if (key,i)==('85x1',1):code='give'
    if (key,i) in [('15x1',2),('15x2',1)]:
        ids[1],ids[2]=ids[2],ids[1];code='fall'
    if (key,i)==('31',2):ids[1],ids[2]=ids[2],ids[1];code='crown'
    if (key,i)==('32x2',2):ids[1],ids[2]=ids[2],ids[1]
    if (key,i) in [('35',0),('44',1),('55',2)] and len(ids)==3:
        ids[1],ids[2]=ids[2],ids[1]
        if key in ['44','55']:code='fall'
    if code=='betray':ids.reverse()
    assert code in PROPS or code in 'meet bow talk split chase march fight fall betray wait'.split(),code
    battle=code in ('fight','betray','fall')
    boat=code in ('sail','ship','steam','fire')
    count=len(ids)
    frames=[]
    for f in range(96):
        t=f/95
        custom=special(key,i,ids,t)
        if custom:
            row,flash=custom
            frames.append([row,'',flash])
            continue
        row=[]
        e=lambda a,b:ramp(t,a,b)
        flash=0
        impact=e(.31,.52)-.7*e(.53,.8)
        move=e(.08,.84)
        if boat:
            # The crew travel in the near skiff. Larger vessels pass behind.
            near=320+74*(move-.5)
            if code!='sail':
                ship=390 if (key,i)==('80',1) else PROPS[code]
                row.append(pose(ship,430-159*move,185+4*sin(11*t),143,-1,2*sin(10*t),207))
            size=140 if count==1 else 129 if count==2 else 102
            for j,actor in enumerate(ids):
                row.append(pose(actor,near+(j-(count-1)/2)*80,287+3*sin(10*t),size,1 if j==0 else -1,3*sin(t*9+j),99))
            if count==1:
                row.append(pose(364,near,349+3*sin(10*t),116,1,2*sin(10*t),200))
            else:
                for j in range(count):
                    row.append(pose(386,near+(j-(count-1)/2)*88,341+3*sin(10*t+j),92,1,2*sin(10*t+j),112))
            frames.append([row,'',0])
            continue
        if code=='rise':
            row.append(pose(357,321,297-103*e(.15,.71),139,1,6*sin(8*t)))
        # The middle participant stands one plane behind the interlocutors.
        for j in ([1,0,2] if count==3 else range(count)):
            d=1 if j==0 else -1
            lead=j==0
            rear=count==3 and j==1
            x=320+(j-(count-1)/2)*(144 if count==3 else 205)
            y=291 if rear else 337
            h=(157 if rear else 181 if count==3 else 202 if count==2 else 238)
            width=(137 if count==3 else 180 if count==2 else 228)
            angle=0
            if count==1 and code in PROPS:x=235
            if not rear:
                x-=d*(1-e(.0,.32))*24
                y-=abs(sin(29*t))*7*(1-e(.18,.37))
                if code=='meet':x+=d*21*move;angle=d*4*sin(move*pi)
                if code=='split':
                    x+=d*(21-57*move);d*=1 if t<.36 else -1
                    y-=abs(sin(t*31))*6*sin(move*pi)
                if code in ('march','chase'):
                    x+=-55+110*move+(28*move if code=='chase' and lead else 0);d=1
                    y-=abs(sin(t*(32 if lead else 36)))*9*sin(pi*move);angle=6*sin(move*pi)
                if code=='bow':angle=d*((14 if lead else 5)*sin(e(.19 if lead else .48,.94)*pi))
                if code=='talk':
                    angle=d*9*sin(pi*e(*((.16,.52) if lead else (.49,.94))))
                    x+=angle*1.1
                if code=='wait':angle=-d*6*e(.25,.81)
                if battle:
                    if lead:
                        x+=d*52*impact;angle=d*(11*impact-6*sin(pi*e(.12,.33)))
                    else:
                        x-=d*28*e(.49,.7);angle=-d*(15*e(.46,.62)-11*e(.63,.93))
                        if code=='fall':
                            angle+=-d*37*e(.49,.97);h*=1-.27*e(.5,.91)
                    flash=int(42*max(0,1-abs(t-.51)*20))
                if code in PROPS and not boat:
                    angle=d*(6*sin(pi*e(.17,.61)) if lead else 7*sin(pi*e(.55,.93)))
            h+=2.5*sin(t*9+j*2)
            row.append(pose(ids[j],x,y,h,d,angle,width))
        if (key,i)==('55',2):
            row.append(pose(410,227+123*e(.06,.45),292-42*sin(pi*e(.06,.45)),71,1,7,90))
        if code in PROPS and not boat and code!='rise' and t>.12:
            s=e(.26,.73)
            # Payment stays with the recipient after the handoff.
            x=251+138*s if count>1 else 387
            y=302-52*sin(pi*s)
            h=84
            if code in ('read','write','learn'):x=320 if count>1 else 387;y=315;h=109
            if code=='crown':y=255-86*s
            if code=='drum':x=320;y=331;h=108+10*abs(sin(t*18))
            if code=='lotus':x=320;y=305-65*s;h=60
            if code=='free':x=320;y=300-54*s;h=66
            if code in ('sword','key','free','crown','robe'):flash=int(23*max(0,1-abs(t-.7)*14))
            prop={('6',1):346,('19x1',2):396,('4x2',2):418,('37x1',0):419,('90',1):396}.get((key,i),PROPS[code])
            row.append(pose(prop,x,y,1+h*e(.12,.27),1,5*sin(10*t),127))
        frames.append([row,'',flash])
    return frames
