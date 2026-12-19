const fs=require('fs')
const [path,film,...assets]=process.argv.slice(2)
const sizes=Object.fromEntries(assets.map((id,i)=>{const b=fs.readFileSync(path+'/'+id+'.png');return [id,[i,b.readUInt32BE(16),b.readUInt32BE(20)]]}))
const out=(...v)=>console.log(v.join(' '))
const ease=x=>(x=Math.max(0,Math.min(1,x)),x*x*(3-2*x))
function actor(id,x,h,y=335){
 const [i,w,b]=sizes[id],width=h*w/b
 if(y>305&&!id.startsWith("s19")){out('B');out('E',x,333,width*.39,6);out('F','341d1459')}
 out('I',i,0,0,w,b,x-width/2,y-h,width,h)
}
for(let s=0;s<6;s++)for(let f=0;f<120;f++){
 const t=f/119,z=ease(t)
 out('T',2)
 const mylae=film==='66'
 const [id,w,h]=sizes['bg'+(mylae?[97,87,97,97,91,96]:[87,88,97,96,97,98])[s]]
 out('I',id,0,0,w,h,-34+25*z,-8-17*z,697,394)
 const time=2*Math.PI*t
 function ship(n,x,H,y,phase=0){
  const wave=Math.sin(time*1.6+phase)
  out('S');out('t',x,y+4*wave);out('r',.025*wave)
  actor('s'+n,0,H,0);out('R')
  for(let a=0;a<8;a++){
   const k=(t*2+a*.71)%1
   const fx=x+(a-4)*H*.124,fy=y-7+(a%3)*3+wave*4
   out('B');out('E',fx,fy,4+10*k,1.3);out('F','d0f9ff'+Math.round(191*(1-k)).toString(16).padStart(2,'0'))
  }
 }
 function close(n,H=219){actor('p'+n,320,H+22*z)}
 if(mylae){
  if(!s){ship(192,96+107*z,150,304);ship(193,543-82*z,152,291,2)}
  if(s===1)close(195)
  if(s===2){ship(196,123+114*z,195,320);ship(193,540-96*z,154,320,1)}
  if(s===3){
   // The hinge stays on the bow. Pivot the deck down onto the opposing hull.
   const a=ease((t-.18)/.47)
   ship(193,460,181,315,2)
   ship(192,173,187,317)
   out('S');out('t',246,259);out('r',-1.42*(1-a)-.04)
   out('B');out('A',0,-9,176,18);out('F','b86b32');out('D','512908',3)
   for(let q=6;q<175;q+=15){out('B');out('M',q,-8);out('L',q,7);out('D','753807',2)}
   out('B');out('M',157,9);out('L',164,36);out('L',171,9);out('Z');out('F','bec9cc');out('D','2a3036',2)
   out('R')
   if(t>.62&&t<.77){out('B');out('E',412,258,23,16);out('F','ffebaa66')}
  }
  if(s===4)actor('p197',215+190*z,216,337-6*Math.abs(Math.sin(t*21)))
  if(s===5)actor('s172',320,222+21*z)
 }else{
  if(!s)close(213)
  if(s===1)close(214)
  if(s===2)ship(195,528-333*z,195,320)
  if(s===3)actor('s182',417-95*z,221+14*z)
  if(s===4){ship(195,495-75*z,168,315);ship(192,109+103*z,181,313,2)}
  if(s===5)close(216)
 }
 if(f<7||f>112){out('B');out('A',0,0,640,360);out('F','341704'+Math.round(255*Math.max(0,1-Math.min(f,119-f)/7)).toString(16).padStart(2,'0'))}
 out('X')
}
