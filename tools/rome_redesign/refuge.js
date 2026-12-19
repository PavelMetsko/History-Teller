// Feet anchored at the baseline. Cut each contact pose as a unit so the hands meet.
const fs=require('fs'),run=require('child_process').execFileSync
const input=id=>'generated_images/'+fs.readdirSync('generated_images').find(p=>p.startsWith('exec-'+id))
const atlas=input('c0452da8'), sets=input('2a2d5d20')
function cut(src,name,...rect){
 run('cwebp',['-quiet','-q','95','-crop',...rect.map(String),src,'-o','Content/art/'+name+'.webp'])
}
for(const [i,s] of ['gate','grove','hall','market'].entries())
 cut(sets,'scene_rr_ref_'+s,6+i%2*836,6+Math.floor(i/2)*470,824,458)
const cells=[[22,36,384,364],[422,38,406,362],[854,36,388,364],[6,430,408,390],[424,444,410,374],[896,430,310,394],[18,852,388,394],[416,878,414,368],[850,852,390,394]]
cells.forEach((rect,i)=>cut(atlas,'rr_ref_'+i,...rect))
cut(atlas,'char_rr_ref_v',22,36,182,364)
cut(atlas,'char_rr_ref_p',206,54,200,346)
fs.copyFileSync('Content/art/rr_found_r0.webp','Content/art/char_rr_ref_r.webp')
const clips={},ease=u=>(u=Math.max(0,Math.min(1,u)),u*u*(3-2*u))
const pose=(n,x=320,h=231,y=340)=>[typeof n==='number'?'rr_ref_'+n:'char_rr_ref_'+n,Math.round(x),Math.round(y),Math.round(h)]
function clip(id,n,fn){
 clips['rr_ref_'+id]=Array.from({length:n},(_,i)=>{
 const [layers,line]=fn(i/(n-1))
 return line?[layers,'level.rr_3.'+line]:[layers]
 })
}
const arrival=t=>[pose('v',255),pose('p',489-101*ease(t),218,340-7*Math.abs(Math.sin(3*Math.PI*t)))]
clip('refused',93,t=>{
 if(t<.24)return [arrival(t/.24),'plea']
 if(t<.44)return [[pose(0)],'plea']
 if(t<.72)return [[pose(1,320+6*Math.sin((t-.44)*52)*Math.exp(-14*(t-.44)))],'denied']
 return [[pose(2)]]
})
clip('asylum',100,t=>{
 if(t<.31)return [[pose(3,320,242)],'appeal']
 if(t<.66)return [[pose(4,320-6*ease((t-.31)/.35),223+8*ease((t-.31)/.35))],'hand']
 const u=Math.min(1,(t-.66)/.18)
 return [[pose(5,320,241,340-14*4*u*(1-u))]]
})
clip('senate',130,t=>{
 if(t<.27)return [[pose(6)],'question']
 if(t<.56)return [[pose(7,320,214)],'answer']
 return [[pose(8,320,233,340-6*Math.sin(Math.PI*ease((t-.56)/.15)))],t<.81?'invite':null]
})
for(const [name,frames] of Object.entries({
 guest:[3,4,5],watch:[6,6],rest:[3,4],lost:[0,1],scout:[6,7,8],
 early:[6,7,6],petition:[3,3],wait:[0,2],meal:[3,4,5],poor:[0,2],price:[6,7]
}))clip(name,56,t=>{
 const f=frames[Math.floor(t*.999*frames.length)]
 if(name==='rest' && t>.7)return [[pose(5)]]
 return [[pose(f,320,Math.round(cells[f][3]*.605),340-5*Math.sin(Math.PI*t))]]
})
fs.writeFileSync('Content/films/rr_3.json',JSON.stringify(clips))
