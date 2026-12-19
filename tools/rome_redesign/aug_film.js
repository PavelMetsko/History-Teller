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
  135:[80,150,150,46,46,26],140:[155,155,93,104,41,79],
  144:[157,159,159,159,136,157],150:[41,161,163,162,162,163]
 }
 const [id,w,h]=sizes['bg'+locations[film][s]]
 const pan=s%2?z:1-z
 out('I',id,0,0,w,h,-82+73*pan,-13-25*z,734,413)
 const step=6*Math.sin(t*17)**2, rush=ease((t-.18)*2),fall=ease((t-.64)*3)
 const move=(id,x,to,H=217)=>actor(id,x+(to-x)*z,H,337-step)
 const close=(id,x=320,H=236)=>actor(id,x,H+20*z,336-step*.35)
 function particles(rain=false){
  for(let k=0;k<(rain?80:32);k++){
   const x=(k*151+800-(rain?116:65)*t)%640
   out('B');out('E',x,rain?(730*t+k*79)%360:330-(k*13+62*t)%94,rain?1:6+k%14,rain?6:5+k%5);out('F',rain?'c4dafa88':'dba96453')
  }
 }
 if(+film===135){
  if(!s)close('p346')
  if(s===1){move('s256',211,506);move('s290',82,238,193)}
  if(s===2){actor('s292',450-55*rush,231);actor('s290',121+90*rush,239)}
  if(s===3){move('s291',502,423);actor('s256',201,238)}
  if(s===4){actor('p347',314+13*fall,213+57*rush,334-9*Math.sin(rush*Math.PI))}
  if(s===5)actor('s275',320,123+15*z,324)
 }
 if(+film===140){
  if(!s){actor('s292',480,142,234);move('s290',114,251)}
  if(s===1){move('p351',226,402,206);particles()}
  if(s===2){move('p352',200,417,216);particles()}
  if(s===3){close('s292');particles()}
  if(s===4)close('s291')
  if(s===5){actor('s291',493,189);move('p350',172,286,221)}
 }
 if(+film===144){
  const sea=(x,y)=>actor('s281',x,142,y+4*Math.sin(10*t))
  if(!s){sea(451,217);close('s297',178)}
  if(s===1){actor('p356',318+16*Math.sin(5*t),168+19*rush,226+6*Math.cos(9*t))}
  if(s===2){sea(310+201*z,222);close('s266',150,207)}
  if(s===3){sea(253+159*z,222);move('s290',105,260,184)}
  if(s===4){move('s266',110,268,202);move('s290',324,470,218)}
  if(s===5)close('s293')
 }
 if(+film===150){
  if(!s){close('s301',171);move('s302',533,423)}
  if(s===1){move('s302',328,542,180);move('s301',99,297,224)}
  if(s===2){for(let j=0;j<4;j++)move('s167',72+j*108,188+j*120,151+j*22);particles(true)}
  if(s===3){close('s302',320,259);particles(true)}
  if(s===4){actor('p359',278+88*rush,215+33*rush,331-23*Math.sin(Math.PI*rush));particles(true)}
  if(s===5){actor('s276',320,170-31*z,339);particles(true)}
 }
 if(f<7||f>112){out('B');out('A',0,0,640,360);out('F','341704'+Math.round(255*Math.max(0,1-Math.min(f,119-f)/7)).toString(16).padStart(2,'0'))}
 out('X')
}
