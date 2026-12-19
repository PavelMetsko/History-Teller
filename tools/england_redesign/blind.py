"""Blind play sheets, with the exact palette shuffle used by the game."""
from stories import *
import random
out=ROOT/'dist/england-read'
out.mkdir(parents=True,exist_ok=True)
for lang in languages:
    cards=[]
    for s in stories(True):
        x=s['copy'][lang]
        rng=random.Random('gb_'+s['key'])
        order=list(range(4));rng.shuffle(order)
        if order[0]==0:order.reverse()
        cast=x['names'][:];rng.shuffle(cast)
        cards.append(' | '.join([s['key'],x['title'],x['intro'],x['goal'],' / '.join(x['scenes'][i] for i in order),' / '.join(cast)]))
    (out/(lang+'.txt')).write_text('\n'.join(cards)+'\n')
