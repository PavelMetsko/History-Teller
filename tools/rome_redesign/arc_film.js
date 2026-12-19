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
  103:[117,117,92,92,50,50],109:[41,41,42,42,120,120],
  112:[125,123,123,124,125,125],118:[129,107,107,50,66,50],
  123:[57,133,93,133,133,57],128:[137,137,137,137,138,138]
 }
 const [id,w,h]=sizes['bg'+locations[film][s]]
 const gate=+film===128&&(s===2||s===3)
 const camera=gate?[-343+26*z,-32,992,554]:[-34+25*z,-8-17*z,697,394]
 out('I',id,0,0,w,h,...camera)
 const bob=5*Math.sin(5*Math.PI*t)**2, a=ease((t-.18)*2),b=ease((t-.56)*3)
 const move=(id,x,to,H=234)=>actor(id,x+(to-x)*z,H,337-bob)
 const close=(id,x=320,H=253)=>actor(id,x,H+20*z,336-bob*.35)
 const dust=(x,y)=>{for(let k=0;k<14;k++){
  out('B');out('E',x-115+((k*39+100*t)%230),y-((t*42+k*19)%54),3+k%6,2+k%3);out('F','f3cf845f')
 }}
 switch(+film){
 case 103:
  if(!s){move('s240',110,260);close('s241',478,246)}
  if(s===1){close('s240',192);actor('s241',438,227,320);actor('s275',532-100*z,73,239-27*Math.sin(t*Math.PI))}
  if(s===2){move('s243',112,216);close('s241',436)}
  if(s===3)close('p308',320,264)
  if(s===4){move('s240',98,265,215);actor('s241',453,216);actor('s243',572-84*b,153,290)}
  if(s===5)close('p309',320,237)
  break
 case 109:
  if(!s){close('s243',200);move('s275',515,374,103)}
  if(s===1)close('p314')
  if(s===2){move('p315',201,398,210);dust(300*z+104,338)}
  if(s===3){for(let k=0;k<3;k++)move('s167',72+k*115,275+k*120,161+k*22)}
  if(s===4){move('s242',342,542,215);move('p315',166,282,181);dust(215,330)}
  if(s===5)close('s243',320,281)
  break
 case 112:
  if(!s){actor('s167',434,198);close('s252',221)}
  if(s===1){move('s251',98,208);move('s253',540,437)}
  if(s===2)close('p318')
  if(s===3){actor('s279',264,320,329);actor('p319',315+19*Math.sin(t*6),196,200+156*z)}
  if(s===4){actor('s252',452,232);move('s251',100,305);dust(183,337)}
  if(s===5){move('p320',235,393,233);dust(300,335)}
  break
 case 118:
  if(!s)move('p326',195,429,197)
  if(s===1){actor('s256',167,218);move('s261',548,387,202)}
  if(s===2)close('p327',320,222)
  if(s===3){move('p326',184,460,168);dust(112+262*z,337)}
  if(s===4){move('s256',96,248);actor('s261',452,169,285);dust(170,335)}
  if(s===5){move('s282',454,160,192);move('s261',545,363,175)}
  break
 case 123:
  if(!s){actor('s265',460,150,230);move('s256',108,268)}
  if(s===1)close('p332',320,237)
  if(s===2){for(let k=0;k<3;k++)move('s261',65+k*108,249+k*127,166+k*28);dust(142+199*z,335)}
  if(s===3){actor('s256',118,185);actor('p332',372,205+35*a,336-bob)}
  if(s===4){actor('p332',397,195);actor('s261',116+85*a-105*b,211,335-bob);dust(226,332)}
  if(s===5)close('p333')
  break
 case 128:
  if(!s){move('s266',104,257);actor('s267',460,227)}
  if(s===1){if(t<.42){actor('s266',300,206,293+39*a);actor('s284',320,113,341)}else close('p338',320,182)}
  if(s===2)move('p338',182,433,201)
  if(s===3){actor('s268',488,220);actor('s284',167+93*a,154,318-12*b)}
  if(s===4){actor('s256',467,232);actor('s284',218,161,332-12*Math.sin(4*Math.PI*t)**2)}
  if(s===5)close('p340')
 }
 if(f<7||f>112){out('B');out('A',0,0,640,360);out('F','341704'+Math.round(255*Math.max(0,1-Math.min(f,119-f)/7)).toString(16).padStart(2,'0'))}
 out('X')
}
