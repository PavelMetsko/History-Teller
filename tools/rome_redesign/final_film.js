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
// Shots use a tracking background, individually timed entrances and contact drawings.
const shots={
178:[
 [183,'s333', 's167','approach'],
 [57,'p390',null,'impact'],
 [185,'s399','s167','meet'],
 [185,'p389',null,'impact'],
 [183,'s333','s167','flee'],
 [183,'s337','s276','reveal']],
186:[
 [164,'s340','s167','march'],
 [93,'p396',null,'charge'],
 [93,'s167',null,'close'],
 [190,'s167',null,'rain'],
 [190,'p395',null,'rain'],
 [190,'p396',null,'charge']],
193:[
 [41,'s348','s350','meet'],
 [192,'p401',null,'charge'],
 [192,'p400',null,'impact'],
 [192,'s276',null,'close'],
 [80,'s350','s349','deal'],
 [41,'s350','s167','march']],
201:[
 [42,'s238','s357','meet'],
 [196,'p405',null,'close'],
 [196,'s399','s399','approach'],
 [196,'p406',null,'work'],
 [197,'s397','s397','march'],
 [197,'s238','s357','meet']],
207:[
 [198,'s394','s393','meet'],
 [198,'s394','s393','deal'],
 [76,'s360','s392','letter'],
 [199,'p411',null,'close'],
 [198,'s393','s394','deal'],
 [198,'s394',null,'close']],
211:[
 [42,'s365','s397','march'],
 [201,'s364','s365','approach'],
 [201,'p412',null,'charge'],
 [202,'s365','s397','march'],
 [202,'p413',null,'water'],
 [42,'s364','s397','march']],
219:[
 [208,'s370','s397','march'],
 [207,'s371','s398','meet'],
 [207,'s397','s398','approach'],
 [208,'p418',null,'charge'],
 [208,'p419',null,'impact'],
 [208,'s397',null,'close']],
226:[
 [42,'s376','s397','approach'],
 [211,'s376','s398','march'],
 [211,'p421',null,'impact'],
 [212,'p422',null,'charge'],
 [212,'s376','s398','march'],
 [209,'s374',null,'close']],
232:[
 [213,'s380','s382','meet'],
 [213,'p425',null,'close'],
 [215,'p426',null,'charge'],
 [215,'p427',null,'impact'],
 [215,'s380','s398','march'],
 [215,'s381',null,'close']],
240:[
 [217,'p429',null,'close'],
 [41,'s390','s397','meet'],
 [47,'s390','s388','approach'],
 [217,'p430',null,'close'],
 [205,'p431',null,'close'],
 [218,'s389',null,'close']]
}
const seq=shots[film]
for(let s=0;s<seq.length;s++)for(let f=0;f<120;f++){
 const t=f/119,z=ease(t),u=ease((t-.18)*2),v=ease((t-.54)*2.8)
 const [bg,A,B,mode]=seq[s]
 const [id,w,h]=sizes['bg'+bg]
 out('T',2)
 out('I',id,0,0,w,h,-69+62*(s%2?z:1-z),-10-29*z,716,405)
 const walk=7*Math.abs(Math.sin(t*18)),hit=Math.sin(u*Math.PI)
 function draw(key,x,H,y=334){
  const [,w,h]=sizes[key]
  const size=Math.min(H,Math.min(x-6,634-x)*2*h/w)
  actor(key,x,size,y)
 }
 switch(mode){
 case 'march':draw(A,235+207*z,217,337-walk);draw(B,94+177*z,174,327-walk);break
 case 'approach':draw(B,504-76*u,213);draw(A,101+113*z,208,334-walk);break
 case 'meet':draw(A,144+53*u,224,334-walk*(1-u));draw(B,496-55*v,215,334-walk*(1-v));break
 case 'deal':case 'letter':
  draw(A,172,221);draw(B,460,225);draw(mode==='deal'?'s272':'s275',221+196*u,74,273-59*hit);break
 case 'flee':draw(B,94+175*z,183,337-walk);draw(A,301+236*z,223,337-walk);break
 case 'reveal':draw(A,225,222+31*z);draw(B,416,164+36*u,333-34*u);break
 case 'charge':draw(A,182+277*z,213,336-walk);break
 case 'work':draw(A,320,215+18*z,336-14*Math.abs(Math.sin(11*t)));break
 case 'impact':draw(A,287+64*u-11*v,225+29*u,334-15*hit);break
 case 'water':draw(A,312+41*u,225,276+34*v+6*Math.cos(12*t));break
 default:draw(A,320,220+45*z,332-3*Math.cos(t*10))
 }
 if(['rain','charge','impact','work'].includes(mode)){
  const rain=mode==='rain'
  for(let k=0;k<(rain?95:22);k++){
   const x=(k*117+710-t*68)%640
   out('B');out('E',x,rain?(k*79+820*t)%360:337-(k*13+62*t)%57,rain?1:6+k%8,rain?8:4)
   out('F',rain?'c4dafa95':'c28a4f64')
  }
 }
 if(f<7||f>112){out('B');out('A',0,0,640,360);out('F','341704'+Math.round(255*Math.max(0,1-Math.min(f,119-f)/7)).toString(16).padStart(2,'0'))}
 out('X')
}
