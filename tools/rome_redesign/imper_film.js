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
 const locations={
  157:[167,168,168,168,169,169],
  163:[174,174,175,175,176,176],
  171:[180,180,181,181,42,181]
 }
 const [id,w,h]=sizes['bg'+locations[film][s]]
 const pan=s%2?z:1-z
 out('I',id,0,0,w,h,-82+73*pan,-13-25*z,734,413)
 const step=6*Math.sin(t*17)**2, rush=ease((t-.18)*2)
 const move=(id,x,to,H=217)=>actor(id,x+(to-x)*z,H,337-step)
 const close=(id,x=320,H=236)=>actor(id,x,H+20*z,336-step*.35)
 function fall(ash){
  for(let k=0;k<(ash?65:32);k++){
   const x=(k*151+800-116*t)%640,y=ash?(680*t+k*79)%365:330-(k*13+242*t)%320
   out('B');out('E',x,y,1+k%4,2+k%3);out('F',ash?'65534ee8':'ffb230c8')
  }
 }
 if(+film===157){
  if(!s)move('s309',115,508)
  if(s===1)move('s308',90,276)
  if(s===2)close('p363')
  if(s===3)close('p364')
  if(s===4){move('s308',290,470,192);move('s309',98,296)}
  if(s===5)actor('p365',320,243+29*z,331-14*Math.sin(Math.PI*t))
 }
 if(+film===163){
  if(!s)move('s317',105,342)
  if(s===1){move('s329',515,350,138);close('s317',200,209)}
  if(s===2){move('s167',532,385,194);actor('s317',133,185);actor('s329',257,122)}
  if(s===3){move('s329',67,249,129);move('p373',245,431,198)}
  if(s===4){move('s313',528,413);move('s317',118,213,181)}
  if(s===5){actor('s317',211,205);actor('s329',344,132);move('s167',443,541,173)}
  if(s<4)fall(false)
 }
 if(+film===171){
  if(!s){move('s328',98,214);move('s329',504,369,141)}
  if(s===1)close('p381')
  if(s===2)close('p382')
  if(s===3)move('p383',151,468,216)
  if(s===4){actor('s167',478,199);move('p383',136,326,180)}
  if(s===5){out('B');out('A',0,0,640,360);out('F','473935'+Math.round(65+170*z).toString(16))}
  if(s>0)fall(true)
 }
 if(f<7||f>112){out('B');out('A',0,0,640,360);out('F','341704'+Math.round(255*Math.max(0,1-Math.min(f,119-f)/7)).toString(16).padStart(2,'0'))}
 out('X')
}
