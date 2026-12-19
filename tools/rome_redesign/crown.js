const fs=require('fs')
const [path,film,...assets]=process.argv.slice(2)
const sizes=Object.fromEntries(assets.map((id,i)=>{const b=fs.readFileSync(path+'/'+id+'.png');return [id,[i,b.readUInt32BE(16),b.readUInt32BE(20)]]}))
const out=(...v)=>console.log(v.join(' '))
const ease=x=>(x=Math.max(0,Math.min(1,x)),x*x*(3-2*x))
function actor(id,x,h,y=335){
 const [i,w,b]=sizes[id],width=h*w/b
 if(y>305){out('B');out('E',x,333,width*.39,6);out('F','341d1459')}
 out('I',i,0,0,w,b,x-width/2,y-h,width,h)
}
for(let s=0;s<6;s++)for(let f=0;f<120;f++){
 const t=f/119,z=ease(t)
 out('T',2)
 const [id,w,h]=sizes[(film==='15'?['bg19','bg18','bg19','bg19','bg20','bg15']:['bg20','bg26','bg7','gate','bg20','bg19'])[s]]
 out('I',id,0,0,w,h,-34+25*z,-8-17*z,697,394)
 if(film==='15'){
  if(s===0){actor('s32',310-120*z,223);actor('s33',590-138*z,215)}
  if(s===1){
   if(t<.32){actor('s33',205+46*ease(t/.32),218);actor('s34',520-120*ease(t/.32),201)}
   else actor('p36',320,222+22*z)
  }
  if(s===2){actor('s23',120,169);actor('s33',540-217*z,211,335-5*Math.abs(Math.sin(t*16)))}
  if(s===3){
   if(t<.4){actor('s32',85+145*ease(t/.4),201);actor('s33',420,215)}
   else actor('p37',320+5*Math.sin(40*t)*(1-z),210+36*z)
  }
  if(s===4){
   if(t<.51)actor('s32',155+252*ease(t/.51),191,335-4*Math.abs(Math.sin(t*23)))
   if(t>.42)actor('s44',315+65*ease((t-.42)/.26),69,165+164*ease((t-.42)/.26))
   out('B');out('A',0,0,640,360);out('F','30162c'+Math.round(155*ease((t-.38)/.3)).toString(16).padStart(2,'0'))
  }
  if(s===5)actor('p38',320,221+27*z)
 }else{
  if(!s){if(t<.32){actor('s37',172+50*z,212);actor('s41',473-60*z,212)}else actor('p50',320,222+22*z)}
  if(s===1)actor('p51',320,235+30*z,360)
  if(s===2){actor('s37',292+374*z,163+42*z,325-5*Math.abs(Math.sin(t*25)));actor('s33',679-470*z,196-26*z,335-4*Math.abs(Math.sin(t*26)))}
  if(s===3)actor(t<.5?'s33':'s43',514-169*ease(t*2),212)
  if(s===4)actor('p52',132+596*z,200-25*z,335-6*Math.abs(Math.sin(t*23)))
  if(s===5){if(t<.32){actor('s37',95+137*ease(t/.32),222);actor('s41',540-138*ease(t/.32),209)}else actor('p53',320,226+18*z)}
 }
 if(f<7||f>112){out('B');out('A',0,0,640,360);out('F','341704'+Math.round(255*Math.max(0,1-Math.min(f,119-f)/7)).toString(16).padStart(2,'0'))}
 out('X')
}
