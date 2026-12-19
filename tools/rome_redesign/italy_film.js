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
 const [id,w,h]=sizes['bg'+({'50':[67,67,68,68,50,67],'56':[78,78,73,78,78,78],'60':[77,42,75,42,42,75]})[film][s]]
 const drift=(s%2?1-z:z)
 out('I',id,0,0,w,h,-45+40*drift,-8-17*z,697,394)
 const step=5*Math.abs(Math.sin(t*23))
 function shot(n,h=212,x=320){actor('p'+n,x,h+22*z)}
 function dust(x,y){
  for(let i=0;i<13;i++){
   const k=(i*.39+2*t)%1
   out('B');out('E',x+Math.sin(i*8)*68-32*k,y-k*26,6+12*k,4+4*k)
   out('F','edd29b'+Math.floor(113*(1-k)).toString(16).padStart(2,'0'))
  }
 }
 if(film==='50'){
  if(!s)actor('s138',99+274*z,201,333-step)
  if(s===1)shot(147,201)
  if(s===2)actor('s138',142+122*ease(t*2),178,331-step*(1-ease(t*2)))
  if(s===3)shot(148,200)
  if(s===4){
   actor('s136',486-51*z,212)
   const spear=(x,y,x2,y2)=>{out('B');out('M',x,y);out('L',x2,y2);out('D','402619',11);out('D','d49c52',5)}
   spear(128,331,128,171);spear(313,331,313,171)
   const top=117+77*ease(t*1.6);spear(103,top,338,top)
  }
  if(s===5)shot(149,203)
 }else if(film==='56'){
  if(!s){actor('s151',96+142*z,178,334-step);actor('s150',506-64*z,209)}
  if(s===1){shot(165,208,302+32*z);dust(267,332)}
  if(s===2)shot(166,212)
  if(s===3){out('S');out('t',640,0);out('s',-1,1);actor('s152',155+285*z,221,332-step*.6);dust(144+285*z,332);out('R')}
  if(s===4){shot(167,217,332-36*z);dust(269,334)}
  if(s===5){out('S');out('t',640,0);out('s',-1,1);actor('s151',139+634*z,174,334-step);dust(105+634*z,332);out('R')}
 }else{
  if(!s)shot(177)
  if(s===1)actor('s157',211+101*z,201+23*z)
  if(s===2)actor('s158',428-131*z,196,334-step)
  if(s===3)shot(178)
  if(s===4)actor('s157',193+535*ease(t*.94),185,334-step)
  if(s===5)shot(179)
 }
 if(f<7||f>112){out('B');out('A',0,0,640,360);out('F','341704'+Math.round(255*Math.max(0,1-Math.min(f,119-f)/7)).toString(16).padStart(2,'0'))}
 out('X')
}
