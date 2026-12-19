const fs=require('fs')
const assets=['bg2','bg3','bg4','bg5','p3','p4','p5','p6','p7','p8','s9','s1','red','mother','father']
const path=process.argv[2]
const out=(...x)=>console.log(x.join(' '))
const sizes=assets.map(k=>{const b=fs.readFileSync(path+'/'+k+'.png');return [b.readUInt32BE(16),b.readUInt32BE(20)]})
const ease=x=>(x=Math.max(0,Math.min(1,x)),x*x*(3-2*x))
function actor(id,x,h,y=335){
 const [w,b]=sizes[id],width=h*w/b
 out('B');out('E',x,333,width*.39,6);out('F','341d1459')
 out('I',id,0,0,w,b,x-width/2,y-h,width,h)
}
for(let s=0;s<6;s++)for(let f=0;f<120;f++){
 const t=f/119,z=ease(t)
 out('T',2)
 const bg=[0,1,2,2,1,3][s]
 out('I',bg,0,0,...sizes[bg],-14-26*z,-16-10*z,677+34*z,381+20*z)
 if(!s){
  actor(10,472-60*z,237,335-4*Math.abs(Math.sin(t*16)))
  actor(14,80+138*ease(t*1.6),199,335-6*Math.abs(Math.sin(Math.min(1,t*1.6)*11)))
 }else if(s===1){
  if(t<.38){actor(12,75+135*ease(t/.38),206);actor(10,568-138*ease(t/.38),236)}
  else actor(t<.52||t>.71&&t<.84?4:5,320+5*Math.sin(52*t),236)
 }else if(s===2){
  if(t<.45){actor(4,320,219);actor(13,-78+398*ease(t/.45),159+35*t,335-10*Math.abs(Math.sin(28*t)))}
  else actor(7,320,202+23*ease((t-.45)/.55))
 }else if(s===3)actor(t<.22?7:8,320,226+25*z)
 else if(s===4)actor(t<.24?8:9,320,224-22*z)
 else if(t<.42){actor(12,124+96*ease(t/.42),194);actor(11,516-96*ease(t/.42),218)}
 else actor(6,320,214+24*ease((t-.42)/.55))
 if(f<7||f>112){out('B');out('A',0,0,640,360);out('F','341704'+Math.round(255*Math.max(0,1-Math.min(f,119-f)/7)).toString(16).padStart(2,'0'))}
 out('X')
}
