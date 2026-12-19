"""Specific casting, locations and actions override generic palette directions."""
# Keys refer to the stable us_N id, indices to a position before shuffle.
ROLES={
    35:{4:174},67:{46:167},68:{46:203},72:{46:167},73:{46:166},
    90:{31:34},110:{77:196},124:{78:170},147:{52:193},
    154:{70:162,53:163},167:{63:160},174:{63:160},175:{63:160},
    179:{92:171},198:{92:170},
}
SETS={
    1:{0:77,2:78},8:{1:55},13:{0:79,2:94},14:{1:54},22:{1:55},30:{1:20},
    44:{1:63},56:{2:56},64:{1:57},65:{1:91},69:{0:58},74:{1:96},
    105:{0:55},124:{1:69},126:{0:55},168:{1:66},186:{1:86},190:{2:81},
    192:{1:71,2:62},194:{2:86},198:{0:69},202:{0:86},207:{2:82},208:{1:85},
    209:{0:83},210:{2:82},211:{2:60},216:{0:61},218:{1:61},
}
BEATS={
    4:{1:'basket',2:'tip'},5:{0:'stone'},18:{0:'tobacco'},25:{0:'hide'},
    35:{0:'knots',1:'knots',2:'knots'},42:{1:'argue'},53:{2:'cloth'},
    69:{1:'drill',2:'drill'},77:{0:'grain'},79:{0:'read'},91:{2:'gin'},
    106:{1:'picture',2:'rescue'},110:{2:'read'},122:{1:'argue'},124:{1:'read'},
    136:{2:'gold'},150:{2:'meet'},154:{2:'medical'},161:{1:'talk'},163:{2:'meet'},
    184:{0:'lamp'},186:{0:'bridge'},190:{1:'meet'},192:{0:'camera',2:'photo'},
    194:{1:'punch',2:'counter'},198:{0:'wait'},199:{0:'lamp'},202:{0:'car',1:'bike'},
    205:{1:'read'},207:{1:'plane',2:'plane'},210:{0:'plane',1:'camera'},
    211:{2:'meet'},214:{0:'science'},215:{0:'plan',1:'car'},
    218:{1:'talk'},222:{0:'plan'}
}
def direct(s):
    n=int(s['key'])
    for j,c in enumerate(s['cast']):
        if c==65 and 110<=n<=123:c=194
        s['cast'][j]=ROLES.get(n,{}).get(c,c)
    for i,b in enumerate(s['bg']):
        if b==49 and n<=180:b=70
        if b==51 and n<=148:b=72
        if b==45 and n<=148:b=73
        if b==45 and 148<n<215:b=84
        if b==26:b=74
        if b==41:b=93
        if b==9:b=90
        if n==18 and b==16:b=95
        if n==16 and i==1:b=92
        if b==38 and n<=111:b=87
        s['bg'][i]=SETS.get(n,{}).get(i,b)
    for i,code in BEATS.get(n,{}).items():s['codes'][i]=code
    assert len(set(s['cast']))==len(s['cast']) and len(set(s['bg']))==4,(n,s['cast'],s['bg'])
    return s
