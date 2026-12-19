"""Generate the editorial audit from both reviewers and the compiled chapter."""
from html import escape as h
import base64,json
from functools import lru_cache

images=[]
clips={}
@lru_cache(None)
def asset(path):
    images.append('data:image/webp;base64,'+base64.b64encode(path.read_bytes()).decode())
    return len(images)-1

def add_clip(lid,lv):
    def index(name):
        return asset((C/'art'/(name+'.webp')).resolve(strict=True))
    raw=read(C/'films'/(lid+'.json'))
    clips[lid]=[]
    for i,solution in enumerate(lv['solution']):
        frames=raw[lid+'_win'+str(i)]
        for row in frames:
            for pose in row[0]:pose[0]=index(pose[0])
        clips[lid].append([index('scene_'+solution['scene']),frames])
from stories import C, T, ROOT, languages, read, stories, uid, acts

def audit(round_no):
    data={}
    for file in sorted(T.glob(f'check{round_no}-?.txt')):
        for line in file.read_text().splitlines():
            key,status,note=map(str.strip,line.split('|',2))
            key=uid(file.stem[-1],int(key))
            assert status in ('OK','FIX') and key not in data and note
            data[key]=(status,note)
    assert {s['key'] for s in stories()}==set(data)
    return data

a,b=audit(1),audit(2)
catalog={l:read(C/f'i18n/{l}.json') for l in languages}
rows=[]
changed=set()
films=0
for s in stories():
    key=s['key']
    lid='bz_'+key
    lv=read(C/'byzantium/levels'/(lid+'.json'))
    add_clip(lid,lv)
    movie=(C/'films'/(lid+'.mp4')).exists()
    films+=movie
    fixed='FIX' in (a[key][0],b[key][0])
    if fixed:changed.add(key)
    tag=' · Ролик' if movie else ''
    when='устная традиция' if s['year']=='?' else s['year'][1:]+' до н. э.' if s['year'].startswith('-') else s['year']
    row=f'<article id="n{len(rows)+1}" data-film="{int(movie)}" data-fixed="{int(fixed)}"><small>№{len(rows)+1} · {when} · {h(s["act"])}{tag}</small>'
    for lang in languages:
        d=catalog[lang]
        p=f'level.{lid}.'
        x=s['copy'][lang]
        assert all(d[p+f]==x[f] for f in ('title','intro','goal','fact','source','epilogue'))
        row+=f'<section lang="{lang}"><h2>{h(d[p+"title"])}</h2><p>{h(d[p+"intro"])}</p><b>{h(d[p+"goal"])}</b>'
        for field,prefix in [('scenes','scene.'),('characters','char.')]:
            row+='<p>'+h(' · '.join(d[prefix+item] for item in lv[field]))+'</p>'
        row+=f'<details class="stage" data-key="{lid}"><summary>Показать решение и финал</summary><button type="button">▶ Проиграть сцены</button><div></div><ol>'

        for i,move in enumerate(lv['solution']):
            row+='<li><b>'+h(d[p+'cast'+str(i)])+'</b><br>'+h(d[p+'prompt'+str(i)])+' → <span>'+h(d[f'event.{lid}_win{i}'])+'</span></li>'
        row+='</ol><b>'+h(d[p+'epilogue'])+'</b><p>'+h(d[p+'fact'])+'</p><small>'+h(d[p+'source'])+'</small></details></section>'
    row+='<details><summary>Замечания на момент ревью</summary>'
    for label,(status,note) in [('Первое чтение',a[key]),('Второе чтение',b[key])]:
        row+=f'<p><b>{label} · {"правка" if status=="FIX" else "принято"}</b> {h(note)}</p>'
    rows.append(row+'</details></article>')
page="""<!doctype html><html lang="ru"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>History Teller · Византия</title>
<style>body{background:#f5eee1;color:#26253b;font:17px/1.5 system-ui;max-width:900px;margin:auto;padding:20px}h1,h2{font-family:Georgia,serif;line-height:1.15;margin:12px 0}article{padding:24px;margin:15px 0;background:#fffdf9;border:1px solid #e6d9c2;border-radius:12px;overflow-wrap:anywhere;scroll-margin-top:135px}details{border-top:1px solid #e4d8c8;margin-top:12px;padding-top:12px}summary{cursor:pointer;color:#19635e;font-weight:bold}nav{position:sticky;top:0;background:#f5eee1;padding:12px 0;display:flex;flex-wrap:wrap;gap:8px;align-items:center}select,input{font:inherit;background:white;border:1px solid #baa689;border-radius:7px;padding:8px;min-width:0}input{flex:1;min-width:125px}small,b{color:#82381e}li{margin:8px 0}section{display:none}body[data-lang=ru] section[lang=ru],body[data-lang=en] section[lang=en],body[data-lang=vi] section[lang=vi]{display:block}canvas{width:100%;display:block;border-radius:12px}button{padding:10px 18px;font:inherit;color:white;border:0;background:#25564c;border-radius:24px;margin:12px 0;cursor:pointer}figcaption{text-align:center;padding:12px;background:#fff3dc}figure{margin:0 auto;max-width:640px}</style>
<body data-lang="ru"><small>HISTORY TELLER · ГЛАВА 9</small><h1>Византия · 324–1453</h1>
"""+f'<p>Эпизодов — {len(rows)} · Актов — {len(acts)} · {films} роликов. Два чтения охватили всю главу. В {len(changed)} эпизодах редакторы отметили правки. Тексты и раскладки взяты из локальной сборки. Замечания отражают состояние на момент чтения, до доработки графики.</p>'+"""
<nav><input id="q" placeholder="Номер или слово" aria-label="Поиск"><select id="lang" aria-label="Язык"><option>ru</option><option>en</option><option>vi</option></select><select id="mode" aria-label="Фильтр"><option value="">Все</option><option value="film">С роликами</option><option value="fixed">С правками</option></select><b id="count"></b></nav>
"""+''.join(rows)+"""
<script>
const el=id=>document.getElementById(id),rows=[...document.querySelectorAll('article')];
const pics=ASSET_DATA, clips=CLIP_DATA;
const figure=document.createElement("figure"), canvas=document.createElement("canvas"), cap=document.createElement("figcaption");
canvas.width=640;canvas.height=360;figure.append(canvas,cap);
let job=0;
function stop(){job++;figure.remove()}
async function play(stage){
 stop();
 const ticket=job;
 stage.querySelector('div').append(figure);
 const ctx=canvas.getContext('2d'), sequence=clips[stage.dataset.key], images={};
 const lines=Array.from(stage.querySelectorAll('li span'),s=>s.textContent);
 const need=new Set();
 for(const [bg,frames] of sequence){
  need.add(bg);
  for(const [ps] of frames)for(const [id] of ps)need.add(id);
 }
 ctx.clearRect(0,0,640,360);
 cap.textContent='…';
 await Promise.all([...need].map(id=>{const im=new Image();images[id]=im;im.src=pics[id];return im.decode()}));
 const start=performance.now();
 function paint(now){
  if(ticket!==job||!stage.open)return;
  const time=Math.max(0,now-start),i=Math.min(2,Math.floor(time/4800));
  const [bg,frames]=sequence[i], [ps,,flash]=frames[Math.min(frames.length-1,Math.floor((time-i*4800)/40))];
  ctx.drawImage(images[bg],0,0,640,360);
  for(const [id,x,y,h,dir,angle] of ps){
   const im=images[id], w=h*im.naturalWidth/im.naturalHeight;
   ctx.save();ctx.translate(x,y);ctx.rotate(angle*Math.PI/180);ctx.scale(dir,1);
   ctx.drawImage(im,-w/2,-h,w,h);ctx.restore();
  }
  if(flash){ctx.fillStyle='rgba(255,244,198,'+flash/100+')';ctx.fillRect(0,0,640,360)}
  cap.textContent=(i+1)+' / 3 · '+lines[i];
  if(time<14400)requestAnimationFrame(paint);
 }
 requestAnimationFrame(paint);
}
for(const stage of document.querySelectorAll('.stage')){
 stage.querySelector('button').onclick=()=>play(stage);
 stage.ontoggle=()=>{if(!stage.open&&stage.contains(figure))stop()};
}
function update(){
stop();
document.body.dataset.lang=el('lang').value;
const word=el('q').value.trim().toLowerCase().replace(/^№/,''),mode=el('mode').value;
let n=0;for(const row of rows){
row.hidden=(mode&&row.dataset[mode]!=='1')||(/^[0-9]{1,3}$/.test(word)?row.id!=='n'+word:!row.textContent.toLowerCase().includes(word));
if(!row.hidden)n++}
el('count').textContent=n;window.scrollTo(0,0)}
el('q').oninput=el('mode').onchange=el('lang').onchange=update;
</script></body></html>"""
page=page.replace('ASSET_DATA',json.dumps(images,separators=(',',':'))).replace('CLIP_DATA',json.dumps(clips,separators=(',',':')))
(ROOT/'docs/countries/byzantium-review.html').write_text(page)
print(len(rows),len(changed),films)
