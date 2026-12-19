// Timeline source for the board and film. Positions refer to the centre of the feet.
const fs=require('fs')
const clips={},key='rr_found_', event='event.'+key, ui='level.rr_2.'
const ease=u=>{u=Math.min(1,Math.max(0,u));return u*u*(3-2*u)}
const pose=(name,x=320,h=224,y=340)=>[key+name,Math.round(x),Math.round(y),Math.round(h)]
function clip(id,n,fn){clips[key+id]=Array.from({length:n},(_,i)=>fn(i/n))}
const couple=(n,h=228)=>pose('p'+n,320,h+19)
const stones=(h=54,x=372)=>pose('stone',x,h,343)
clip('rivals',76,t=>[[couple(t<.2?0:t<.4?1:t<.73?2:3,226+Math.sin(70*t)*(t>.4&&t<.7?4:0))],t<.46?event+'rivals.start':''])
for(const id of ['founder','peace','reverse','partners','refuse']){
 clip(id,80,t=>{
  if(id==='refuse')return [[couple(t<.25?1:t<.65?2:3)]]
  const pair=id==='partners',blue=id==='reverse',mason=blue?'b8':'r3'
  const blocks=t<.36?[]:[stones(t<.56?23:t<.72?39:58,393)]
  const layers=pair?[couple(t<.72?4:5,215)]:blue?[pose(t<.72?mason:'b0',172+67*ease(t*2),212)]:[
   t<.24?pose('r2',248,173):t<.46?pose(mason,170+72*ease((t-.24)/.22),214):t<.71?pose('r4',264,165):pose('r5',219,219)]
  return [[...layers,...blocks],id==='founder'&&t<.64?event+'founder.start':'']
 })
}
for (const id of ['welcome','friends','guest'])clip(id,65,t=>{
 const a=ease(t*2)
 return [t<.52?[pose('r0',178+70*a,215),pose('b2',320+78*a,136+64*a,285+50*a)]:[couple(t<.78?5:0)],id==='welcome'&&t<.53?event+'welcome.start':'']
})
for (const id of ['empty','no_gate','missing','wait','switch','premature'])clip(id,48,t=>{
 let layers=[pose('r1',209,204),pose(t<.3?'b0':'b7',422,202)]
 if(id==='missing')layers=[pose('b7',320,213)]
 if(id==='wait')layers=[pose('r6',216,224),stones()]
 if(id==='switch'||id==='premature')layers=[couple(3),stones(48,325)]
 return [layers,['missing','wait'].includes(id)?ui+id:'']
})
clip('missingRed',40,t=>[[pose('r1',320,214)],ui+'missing'])
function leap(t,alone=false){
 const u=Math.min(1,Math.max(0,(t-.36)/.39))
 const a=4*u*(1-u)
 const actors=alone?[]:[pose(t<.18?'r0':'r6',157,195)]
 const run=t<.17?'b1':t<.29?'b2':t<.36?'b3':t<.75?'b4':t<.84?'b5':'b6'
 const h=t<.17?176:t<.29?150:t<.36?129:t<.75?141:t<.84?141:178
 return [...actors,pose(run,267+205*u-24*(1-ease(t/.3)),h,335-98*a),stones(47,364)]
}
for(const id of ['alone','team','play'])clip(id,85,t=>[t<.8?leap(t/.8,id==='alone'):
 id==='alone'?[pose('b7',471,191),stones(47,364)]:[couple(0),stones(40,329)],id==='alone'?ui+id:''])
// The same jump is a game when the twins have not quarrelled.
clip('play',110,t=>{
 if(t<.54)return [leap(t/.54)]
 if(t>.87)return [[couple(0),stones(38,334)]]
 const u=(t-.54)/.33
 return [[pose(u<.85?'r0':'r5',167+252*u,158,336-380*u*(1-u)),pose('b1',502,165),stones(43,330)]]
})
function aftermath(t){
 if(t<.24)return [pose('r7',174+183*ease(t/.24),198),pose('b6',464,180),stones(42)]
 return [couple(t<.39?6:t<.63?7:8,t<.39?225:205)]
}
clip('legend',137,t=>{
 const u=(t-.5)*2
 return [t<.5?leap(t*2):aftermath(u),event+'legend'+(t<.22?'.start':t<.69?'.taunt':t<.88?'.fall':''),Math.round(88*Math.max(0,1-Math.abs(u-.39)*17))]
})
fs.writeFileSync('Content/films/rr_2.json',JSON.stringify(clips))
if(process.argv[2]==='movie'){
 const rect=require('./found-rect.json')
 const out=(...v)=>console.log(v.join(' '))
 function draw([id,x,y,h]){
  const [src,a,b,w,k]=rect[id],width=w*h/k
  if(y>=318){out('B');out('E',x,y-4,width*.4,7);out('F','40201048')}
  out('I',src,a,b,w,k,x-width/2,y-h,width,h)
 }
 for(let shot=0;shot<6;shot++)for(let f=0;f<120;f++){
  const t=f/120
  out('T',2)
  const bg=[0,0,1,3,3,3][shot]
  if(shot===0&&f<48)out('I',5,4,632,1246,618,-40,0,720,360)
  else {
   const z=shot===5 ? 7*t : 0
   out('I',3,bg%2*836+5,Math.floor(bg/2)*470+5,826,460,-z,-z*.56,640+2*z,360+1.12*z)
   const frame=id=>clips[key+id][Math.floor(t*clips[key+id].length)][0]
   const layers=[()=>[couple(0,238)],()=>frame('rivals'),()=>frame('founder'),()=>leap(t),()=>aftermath(t),()=>[pose('r8',194,259)]][shot]()
   layers.forEach(draw)
   if(shot===4&&Math.abs(t-.39)<.05){out('B');out('A',0,0,640,360);out('F','ffdfa7'+Math.round(245*(1-Math.abs(t-.39)/.05)).toString(16).padStart(2,'0'))}
  }
  out('X')
 }
}
