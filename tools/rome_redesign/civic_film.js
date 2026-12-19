const fs=require('fs')
const [path,film,...assets]=process.argv.slice(2)
const sizes=Object.fromEntries(assets.map((id,i)=>{const b=fs.readFileSync(path+'/'+id+'.png');return [id,[i,b.readUInt32BE(16),b.readUInt32BE(20)]]}))
const out=(...v)=>console.log(v.join(' '))
const ease=x=>(x=Math.max(0,Math.min(1,x)),x*x*(3-2*x))
function actor(id,x,h,y=335){
 const [i,w,b]=sizes[id],width=h*w/b
 if(y>305&&id!=="p71"&&id!=="p70"){out('B');out('E',x,333,width*.39,6);out('F','341d1459')}
 out('I',i,0,0,w,b,x-width/2,y-h,width,h)
}
for(let s=0;s<6;s++)for(let f=0;f<120;f++){
 const t=f/119,z=ease(t)
 out('T',2)
 const night=film==='43'
 const [id,w,h]=sizes['bg'+(night?[62,60,60,60,60,60]:[20,20,55,26,26,41])[s]]
 out('I',id,0,0,w,h,-34+25*z,-8-17*z,697,394)
 const step=5*Math.abs(Math.sin(t*21))
 const shot=(p,h=224)=>actor('p'+p,320,h+19*z)
 if(night){
  if(!s){actor('s110',78+293*z,203,331-step);actor('s114',522,188)}
  if(s===1)actor('p126',213+140*z,215,334-step*.45)
  if(s===2){actor('s110',57+172*z,185,334-step);actor(t<.44?'s113':'s124',417,114+21*z,332-12*Math.abs(Math.sin(t*19))*(t>.44))}
  if(s===3){if(t<.65)shot(127);else actor('s112',320,222+31*z)}
  if(s===4){if(t<.62)actor('p128',253+91*ease(t/.62),218);else{
   const u=ease((t-.62)/.38)
   actor('p128',344+42*u,218+22*u,335+14*u)
  }}
  if(s===5){actor('s112',406-39*z,220);actor('s113',240,119,330-step)}
 }else{
  if(!s){actor('s96',129+82*z,225);actor('s102',529-121*z,201)}
  if(s===1){if(t<.33){actor('s100',458-45*z,201);actor('s102',87+140*ease(t/.33),199)}else shot(111)}
  if(s===2)shot(112)
  if(s===3)shot(113)
  if(s===4){actor('s101',320,193+25*z);out('B');out('A',0,0,640,360);out('F','321c38'+Math.round(135*(1-z)).toString(16).padStart(2,'0'))}
  if(s===5){if(t<.57)shot(114);else shot(115)}
 }
 if(f<7||f>112){out('B');out('A',0,0,640,360);out('F','341704'+Math.round(255*Math.max(0,1-Math.min(f,119-f)/7)).toString(16).padStart(2,'0'))}
 out('X')
}
