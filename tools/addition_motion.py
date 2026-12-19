"""One-off actions for the inserted episodes. Coordinates match the 640×360 board."""
from math import sin, pi


def gesture(country, s, i, t, ids, props, pose, ramp):
    n = int(s['key'])
    code = s['codes'][i]
    u = ramp(t, .08, .84)
    wave = sin(pi*u)
    p = pose
    if country == 'russia':
        if (n,i) == (1001,2):
            return [p(ids[0],185+63*u,339,175,1,6*wave,139),
                    p(ids[1],342+138*u,340-9*abs(sin(pi*u*6)),166,1,12*wave,120)]
        if n in (1002,1004) and i == 2:
            return [p(ids[0],160,340,178,1,8*wave,122),p(ids[1],469,340,161,-1,-9*wave,118),
                    p(513,320,350,18+158*u,1,0,164)]
        if (n,i) == (1010,2):
            return [p(526,462-192*u,181,99,-1,2*sin(4*pi*t),156)] + [
                p(c,168+153*j,339,160,1 if j<2 else -1,5*wave,116) for j,c in enumerate(ids)]
    if country == 'usa':
        if (n,i) == (1009,1):
            return [p(ids[0],166,339,164,1,6*wave,120),p(ids[1],469,341,164,-1,-9*wave,121),
                    p(524,285+58*u,347,145,1,3*sin(6*pi*t),182)]
        if (n,i) == (1010,1):
            return [p(ids[0],185,337,167,1,8*wave,126),p(525,390,350,168,1,0,201),
                    p(113,273,308,77,1,30*sin(5*pi*u),85)]
        if (n,i) == (1010,2):
            y=351-90*u
            return [p(ids[0],132,168,104,1,7*wave,126),p(ids[1],375,y-43,94,-1,-4*wave,84),
                    p(526,380,y,126,1,0,226)]
    if country == 'france' and (n,i)==(1010,2):
        x=212+202*u
        y=350-5*sin(5*pi*t)
        return [p(ids[0],x,y-39,148,1,3*wave,93),p(514,x,y,98,1,3*sin(5*pi*t),205)]
    if country=='italy' and n==1007 and i in (1,2):
        hit = abs(sin(4*pi*u))
        crew = [p(ids[0],219,340,180,1,7*wave,144)] if i==1 else []
        x, face = (413,-1) if i==1 else (269,1)
        return crew + [p(ids[-1],x,342,176,face,face*9*hit,130),
                       p(118,x+face*(46+14*hit),279+6*hit,85,face,face*(55*hit-12),95)]
    objects = {
        'russia': {(1003,1):512,(1013,0):515,(1013,1):515},
        'england': {(1001,2):517,(1002,0):516,(1002,2):517},
        'france': {(1001,0):520,(1004,2):198,(1012,0):154},
        'usa': {(1006,0):521,(1006,1):521},
        'italy': {(1002,0):522,(1004,0):523,(1003,0):137},
        'poland': {(1001,2):527}
    }
    obj=objects[country].get((n,i))
    if obj and len(ids)==1:
        return [p(ids[0],219,339,181,1,9*wave,142),p(obj,368,339-35*wave,94+28*u,1,6*wave,146)]
    if len(ids)==2 and code in ('give','key','pay','grain','paper','wool','cotton','letter','cloth','map','book'):
        prop = obj or props[code]
        left=175+35*ramp(t,.08,.37)
        right=463-34*ramp(t,.39,.78)
        x=left+62+(right-left-124)*u
        return [p(ids[0],left,340,181,1,9*wave,137),
                p(ids[1],right,340,177,-1,-9*sin(pi*ramp(t,.42,.92)),141),
                p(prop,x,303-40*wave,55 if code=='pay' else 74,1,10*wave,91)]
    return None
