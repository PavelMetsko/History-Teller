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
 const bridge=film==='24'
 const [id,w,h]=sizes['bg'+(bridge?[30,30,31,31,32,35]:[38,39,42,44,43,26])[s]]
 if(bridge&&s>=4)out('I',id,0,s===4?0:15,w, s===4?206:170,-34+25*z,-8-17*z,697,394)
 else out('I',id,0,0,w,h,-34+25*z,-8-17*z,697,394)
 const step=6*Math.abs(Math.sin(t*23))
 const close=(p,size=220)=>actor('p'+p,320,size+25*z)
 if(bridge){
  if(!s){actor('s52',-12+260*z,196,328-step);actor('s54',220+421*z,222,336-step)}
  if(s===1){if(t<.48)close(63);else close(64)}
  if(s===2){if(t<.33)close(65);else actor(t<.69?'p66':'p67',320+9*Math.sin(32*t)*(1-z),215+20*z)}
  if(s===3){if(t<.56)close(68);else actor('p69',320,192+28*z,310+26*ease((t-.56)*5))}
  if(s===4){if(t<.26)actor('s53',434,203);else{
   const u=ease((t-.26)/.67)
   actor('p70',435-320*u,125,287+203*u-163*Math.sin(Math.PI*u))
  }}
  if(s===5)actor('p71',420-122*z,188+34*z,323+6*Math.sin(t*14))
 }else{
  if(!s)actor('s64',95+225*z,165+61*z,336-step)
  if(s===1)close(t<.42?81:82)
  if(s===2){if(t<.35)close(84);else actor('p85',115+471*ease((t-.35)/.78),193,332-step)}
  if(s===3){if(t<.25)actor('s72',230+82*z,214);else close(87)}
  if(s===4)close(88,202)
  if(s===5){if(t<.3){actor('s65',126+117*ease(t/.3),211);actor('s64',423,214)}else close(89,201)}
 }
 if(f<7||f>112){out('B');out('A',0,0,640,360);out('F','341704'+Math.round(255*Math.max(0,1-Math.min(f,119-f)/7)).toString(16).padStart(2,'0'))}
 out('X')
}
