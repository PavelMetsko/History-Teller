// Feet anchored at the baseline. Cut each contact pose as a unit so the hands meet.
const fs=require('fs'),run=require('child_process').execFileSync
const input=id=>'generated_images/'+fs.readdirSync('generated_images').find(p=>p.startsWith('exec-'+id))
const atlas=input('d5c72aa2'), sets=input('d8e1b524')
function cut(src,name,...rect){
 run('cwebp',['-quiet','-q','95','-crop',...rect.map(String),src,'-o','Content/art/'+name+'.webp'])
}
const sheet=input('86770b91')
for(const [i,s] of ['home','games','camp','ferry'].entries())
 cut(sets,'scene_rr_sab_'+s,6+i%2*836,6+Math.floor(i/2)*470,824,458)
const pairs=[[36,40,354,346],[428,42,374,342],[844,42,370,344],[18,448,380,348],[426,428,354,368],[800,458,446,338],[0,840,414,398],[422,846,378,390],[800,796,454,442]]
const singles=[[78,16,164,292],[390,20,170,290],[654,24,264,286],[964,54,236,256],
 [90,330,140,294],[368,338,188,286],[686,334,152,290],[970,334,230,290],
 [86,638,146,292],[366,638,206,292],[682,626,160,304],[970,638,242,288],
 [74,938,168,314],[348,940,200,312],[666,948,222,304],[972,928,224,324]]
pairs.forEach((rect,i)=>cut(atlas,'rr_sab_pair'+i,...rect))
singles.forEach((rect,i)=>cut(sheet,'rr_sab_'+i,...rect))
for(const [i,id] of [...'fsrt'].entries())fs.copyFileSync('Content/art/rr_sab_'+i*4+'.webp','Content/art/char_rr_sab_'+id+'.webp')
cut(atlas,'rr_sab_flower',982,650,50,54)
const clips={},ease=u=>(u=Math.max(0,Math.min(1,u)),u*u*(3-2*u))
const pose=(n,x=320,h=215,y=340)=>['rr_sab_'+n,Math.round(x),Math.round(y),Math.round(h)]
const pair=(n,x=320,h=232,y=340)=>pose('pair'+n,x,h,y)
function clip(id,n,fn){
 clips['rr_sab_'+id]=Array.from({length:n},(_,i)=>{
 const [layers,line,flash]=fn(i/(n-1))
 return line?[layers,'level.rr_4.'+line,flash||0]:[layers]
 })
}
clip('invite',88,t=>{
 if(t<.36)return [[pair(0,343)],'letter']
 if(t<.66)return [[pair(1,343,232,340-7*Math.sin(Math.PI*(t-.36)/.3))],'hurry']
 const u=(t-.66)/.34
 return [[pair(2,343-70*ease(u),232,340-7*Math.abs(Math.sin(u*Math.PI*3)))]]
})
clip('signal',138,t=>{
 if(t<.26)return [[pose(8,157,191),pose(1,309,191,340-3*Math.abs(Math.sin(t*46))),pose(5,456,190,340-10*Math.abs(Math.sin(t*30)))],'cheer']
 if(t<.49)return [[pose(10,160,209),pose(t<.37?1:0,310,191),pose(6,449,193)],'sign',Math.round(34*Math.max(0,1-(t-.26)*21))]
 if(t<.75){
  const u=(t-.49)/.26
  return [[pose(11,158,183),pose(2,307+60*ease(u),181),pose(7,452+320*u,178,338-14*Math.abs(Math.sin(3*Math.PI*u))),pose('flower',448-28*u,30,176+157*u*u)],'taken']
 }
 return [[pose(11,158,183),pose(3,386,166)],t<.89?'flower':null]
})
clip('march',118,t=>{
 if(t<.34)return [[pair(6,310,215)],'cry']
 if(t<.64)return [[pair(7,314,214)],'listen']
 return [[pair(8,320,246,340-5*Math.sin(Math.PI*ease((t-.64)/.15)))],t<.83?'order':null]
})
// Other casts retain their own reactions. Order matches the touch targets.
const variants={
 envoy:[8,0,9,1],ask:[8,4,9,5],refusal:[9,12,8,13],news:[0,12,1,12],warn:[4,12,6,13],
 quiet:[0,12,0,13],plead:[8,2,11,3],directions:[8,0,9,1],safe:[0,4,1,5],
 rivals:[8,12,11,14],leave:[8,6,11,7],shelter:[6,12,4,13],
 pursuit:[2,12,3,14],boat:[0,12,1,12],border:[9,12,8,13],way:[8,0,9,1],cross:[9,4,8,6],back:[6,12,4,12]
}
for(const [name,[a,b,c,d]] of Object.entries(variants))clip(name,50,t=>{
 const u=ease(t*2.7),v=ease((t-.38)*3)
 return [[pose(t<.37?a:c,190+39*u,210),pose(t<.55?b:d,451-34*u+(name==='leave'?66*v:0),d===3&&t>=.55?167:215,340-(d===5?12:4)*Math.sin(Math.PI*v))]]
})
clip('return',65,t=>[[pair(t<.32?1:2,380-120*ease(t),226,340-6*Math.abs(Math.sin(t*Math.PI*4)))]])
for(const [name,roles] of Object.entries({practice:[8,0,4,9,1,5],guard:[0,4,12,1,5,12],empty:[8,0,12,9,2,13],escort:[8,4,12,9,6,14]}))
 clip(name,58,t=>[roles.slice(0,3).map((id,i)=>pose(t<.3+i*.14?id:roles[i+3],160+i*160,183,340-5*Math.sin(Math.PI*ease((t-.3-i*.14)*4))))])
fs.writeFileSync('Content/films/rr_4.json',JSON.stringify(clips))
