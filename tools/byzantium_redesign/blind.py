"""Blind play sheets, with the exact palette shuffle used by the game."""
from stories import *
import random
import sys
block=sys.argv[1]
assert block in list('abcdef')
out=Path('/tmp')
out.mkdir(parents=True,exist_ok=True)
for lang in languages:
    cards=[]
    for s in stories(False,block):
        x=s['copy'][lang]
        rng=random.Random('bz_'+s['key'])
        order=list(range(4));rng.shuffle(order)
        if order[0]==0:order.reverse()
        cast=x['names'][:];rng.shuffle(cast)
        cards.append(' | '.join([str(int(s['key'])%1000),x['title'],x['intro'],x['goal'],' / '.join(x['scenes'][i] for i in order),' / '.join(cast)]))
    (out/('bz-'+block+'-blind'+('' if lang=='ru' else '-'+lang)+'.txt')).write_text('\n'.join(cards)+'\n')
