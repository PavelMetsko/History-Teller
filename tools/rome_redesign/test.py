import json,sys,itertools
from pathlib import Path
sys.path.insert(0,'tools')
import simulate
c,s,r=simulate.load_content(Path('Content/rome'))
for f in sorted(Path('Content/rome_redesign/levels').glob('*.json')):
 l=json.loads(f.read_text())
 def win(seq):
  w=simulate.simulate([(p['scene'],p['characters']) for p in seq],simulate.initial_world(l),s,r,c)
  return simulate.goal_met(l['goal'],w)
 a=l['solution']
 print(f.stem,win(a),sum(win(b) for b in itertools.permutations(a)),[win(a[:i]+a[i+1:]) for i in range(len(a))])
 assert win(a) and not any(win(a[:i]+a[i+1:]) for i in range(len(a)))
 if l['id']=='rr_1':
  # Feeding precedes adoption.
  assert sum(win(b) for b in itertools.permutations(a))==1
  for i,panel in enumerate(a):
   for j in range(len(panel['characters'])):
    seq=json.loads(json.dumps(a));seq[i]['characters'].pop(j)
    assert not win(seq)
  casts=list(itertools.permutations(l['characters'],2))
  options=[dict(scene=k,characters=list(v)) for k in l['scenes'] for v in casts]
  winners=[seq for seq in itertools.product(options,repeat=2) if win(seq)]
  assert len(winners)==4 and all(all(p['scene']==ref['scene'] and set(p['characters'])==set(ref['characters']) for p,ref in zip(seq,a)) for seq in winners)
 if l['id']=='rr_2':
  prefix='rr_found_'
  clips=json.loads(Path('Content/films/rr_2.json').read_text())
  rules=[rule for rule in r if rule['id'].startswith(prefix)]
  assert all(rule['id'] in clips for rule in rules)
  options=[(k,[prefix+v for v in people]) for k in l['scenes'] for people in ('','r','e','re','er')]
  def ending(seq):
   return simulate.goal_met(l['goal'],simulate.simulate(seq,simulate.initial_world(l),s,rules,c))
  winners=[seq for seq in itertools.product(options,repeat=3) if ending(seq)]
  assert len(winners)==4 and all(all(sid==panel['scene'] and set(cast)==set(panel['characters']) for (sid,cast),panel in zip(seq,a)) for seq in winners)
  for pre,cast,expect in [('hill:re build:r','gate:re','welcome'),('build:r','wall:re','play'),('hill:er build:r','wall:er','legend'),('hill:re build:e','wall:re','switch'),('build:re','wall:re','team'),('hill:re build:re','wall:re','empty'),('hill:re','wall:re','empty')]:
   log=[]
   seq=[(prefix+name,[prefix+v for v in chars]) for name,chars in [p.split(':') for p in (pre+' '+cast).split()]]
   simulate.simulate(seq,simulate.initial_world(l),s,rules,c,log)
   assert prefix+expect in log[-1], log
  print('Foundation:',len(options)**3,'arrangements,',len(winners),'winning slot orders')
 if l['id']=='rr_3':
  clips=json.loads(Path('Content/films/rr_3.json').read_text())
  rules=[rule for rule in r if rule['id'].startswith('rr_ref_')]
  assert {x['id'] for x in rules}==set(clips)
  for lang in ('ru','en'):
   text=json.loads(Path('Content/i18n/'+lang+'.json').read_text())
   for name,frames in clips.items():
    assert 'event.'+name in text and frames
    for frame in frames:
     if len(frame)>1:assert frame[1] in text
     for asset,*_ in frame[0]:assert Path('Content/art/'+asset+'.webp').exists()
  opts=[(k,list(v)) for k in l['scenes'] for count in range(3) for v in itertools.permutations(l['characters'],count)]
  winners=[seq for seq in itertools.product(opts,repeat=3) if simulate.goal_met(l['goal'],simulate.simulate(seq,simulate.initial_world(l),s,rules,c))]
  assert len(winners)==8 and all(all(sid==panel['scene'] and set(cast)==set(panel['characters']) for (sid,cast),panel in zip(seq,a)) for seq in winners)
  print('Refuge:',len(opts)**3,'arrangements,',len(winners),'winning slot orders')
 if l['id']=='rr_4':
  rules=[rule for rule in r if rule['id'].startswith('rr_sab_')]
  clips=json.loads(Path('Content/films/rr_4.json').read_text())
  assert {x['id'] for x in rules}==set(clips)
  for lang in ('ru','en'):
   text=json.loads(Path('Content/i18n/'+lang+'.json').read_text())
   for name,frames in clips.items():
    assert 'event.'+name in text and frames
    for frame in frames:
     if len(frame)>1:assert frame[1] in text
     for asset,*_ in frame[0]:assert Path('Content/art/'+asset+'.webp').exists()
  def check4(seq):
   return simulate.goal_met(l['goal'],simulate.simulate(seq,simulate.initial_world(l),s,rules,c))
  answer=[(p['scene'],p['characters']) for p in a]
  assert all(check4(list(zip([p[0] for p in answer],cast))) for cast in itertools.product(*(itertools.permutations(p[1]) for p in answer)))
  assert sum(check4(seq) for seq in itertools.permutations(answer))==1
  for i in range(3):
   for k in l['scenes']:
    for count in range(4 if k=='rr_sab_games' else 3):
     for cast in itertools.combinations(l['characters'],count):
      assert check4(answer[:i]+[(k,list(cast))]+answer[i+1:]) == (k==answer[i][0] and set(cast)==set(answer[i][1]))
 if l['scenes'][0].startswith('rr_k'):
  prefix='rr_k'+str(l['order']//10)+'_'
  rules=[rule for rule in r if rule['id'].startswith(prefix)]
  clips=json.loads((Path('Content/films')/(f.stem+'.json')).read_text())
  assert {x['id'] for x in rules}==set(clips)
  for lang in ('ru','en'):
   text=json.loads(Path('Content/i18n/'+lang+'.json').read_text())
   for name,frames in clips.items():
    assert 'event.'+name in text and frames
    for frame in frames:
     if len(frame)>1 and frame[1]:assert frame[1] in text
     for asset,*_ in frame[0]:assert Path('Content/art/'+asset+'.webp').exists(),asset
  def solve(p):
   return simulate.goal_met(l['goal'],simulate.simulate(p,simulate.initial_world(l),s,rules,c))
  seq=[(p['scene'],p['characters']) for p in a]
  assert all(solve(list(zip([p[0] for p in seq],cast))) for cast in itertools.product(*(itertools.permutations(p[1]) for p in seq)))
  assert sum(solve(order) for order in itertools.permutations(seq))==1
  for i,(_,cast) in enumerate(seq):
   for j in range(len(cast)):
    assert not solve(seq[:i]+[(seq[i][0],cast[:j]+cast[j+1:])]+seq[i+1:])
