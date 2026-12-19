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
 const bg={
  78:[67,101,101,101,101,49],82:[105,41,105,105,105,79],
  88:[108,92,108,108,93,108],90:[109,109,98,57,110,110],96:[114,114,46,115,115,115]
 }[film][s]
 const [id,w,h]=sizes['bg'+bg]
 out('I',id,0,0,w,h,-34+25*z,-8-17*z,697,394)
 const step=Math.abs(Math.sin(t*16)),a=(n,...args)=>actor('s'+n,...args),p=(n,...args)=>actor('p'+n,...args)
 const close=n=>p(n,312+16*z,257+25*z)
 const dot=(x,y,r,color)=>{out('B');out('E',x,y,r,r);out('F',color)}
 const march=(n,x,y,size,dx)=>a(n,x+dx*z,size,y-5*step)
 switch(+film){
 case 78:
  if(s===0)close(231)
  if(s===1){march(216,135,290,130,114);march(208,265,305,161,142);march(211,386,320,177,154)}
  if(s===2)p(232,190+236*z,205+22*z,337-6*step)
  if(s===3){march(216,112,283,117,129);march(208,234,316,156,156);for(let j=0;j<7;j++)dot(505+j*12,60+((j*28+t*380)%294),4+j%5,'684837ed')}
  if(s===4)p(233,264+102*z,242,331-5*step)
  if(s===5){march(216,130,290,143,58);march(175,275,303,165,73);march(208,426,346,230,110)}
  if(s>0&&s<5)for(let k=0;k<115;k++)dot((k*101+720-floatWind(t,k))%680,(k*37+285*t)%363,1+k%3,'ffffffcc')
  break
 case 82:
  if(s===0)for(let j=0;j<3;j++)for(let k=0;k<6;k++)march(167,72+85*k+j*24,209+j*64,119+j*14,40)
  if(s===1)close(243)
  if(s===2)p(244,224+180*z,224,334-step*6)
  if(s===3||s===4){
   let u=s===3?z:1
   for(let j=-1;j<=1;j++){
    a(216,320+j*218,99,j===0?147-40*u:147+80*u)
    march(167,320+108*j,293,121,-32*j*u)
   }
   if(s===4)for(let j=0;j<3;j++)march(212,730+j*144,343,110,-550)
  }
  if(s===5)close(245)
  break
 case 88:
  if(!s){march(208,128,318,202,39);march(175,362,322,186,73)}
  if(s===1){a(217,320,228);for(const side of [-1,1])a(167,320+side*(109+86*z),172)}
  if(s===2||s===3){
   const u=s===2?z:1
   for(let row=0;row<3;row++)for(let side of [-1,1])a(167,320+side*(65+136*u),104+row*16,190+row*76)
   if(s===3)a(175,320,92+171*z,109+238*z-4*step)
  }
  if(s===4)for(let j=0;j<3;j++)march(212,92-j*127,230+j*55,116+j*26,524)
  if(s===5)close(263)
  break
 case 90:
  if(!s)close(267)
  if(s===1){for(let j=0;j<16;j++)if(t>j*.055){
    for(let k=0;k<19;k++){
     let x=22+j*30+17*Math.cos(k*11+j),y=282-j*3-5*(k%5)+26*(1-ease((t-j*.055)*8))
     dot(x,y,8+k%6,'573627ff')
     dot(x,y-2,7+k%6,['b7845aff','d7a672ff','966441ff'][k%3])
     dot(x-2,y-6,3,'f3c68bff')
    }
   }a(141,110,162)}
  if(s===2)march(195,147,305,165,338)
  if(s===3)p(268,259+112*z,236,336-6*step)
  if(s===4)close(269)
  if(s===5){a(223,453-49*z,231);for(let k=0;k<40;k++)dot((k*113+66*t)%642,360-(k*31+t*208)%360,2,'ffb641cc')}
  break
 case 96:
  if(!s){march(238,99,307,167,47);a(224,320,235);march(238,556,322,178,-46)}
  if(s===1)close(285)
  if(s===2){march(238,91,327,197,135);a(227,463,198+30*z)}
  if(s===3)p(286,240+168*z,224,331-7*step)
  if(s===4){p(287,330,200,330);p(305,141,81,340)}
  if(s===5){p(305,201,112,333);a(225,501-106*z,210+23*z)}
 }
 function floatWind(t,k){return t*(151+k%8*10)}
 if(f<7||f>112){out('B');out('A',0,0,640,360);out('F','341704'+Math.round(255*Math.max(0,1-Math.min(f,119-f)/7)).toString(16).padStart(2,'0'))}
 out('X')
}
