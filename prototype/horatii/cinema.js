// Fixed 640 × 360 stage. Playback follows elapsed time, not device refresh.
const sheets=[files.keys,files.between].map(src=>{const img=new Image();img.src=src;return img})
episode.assets.push(...sheets)
episode.film=playFilm
function pose(row,i,x,y,k,dir=1){
 const column=i>>1,origin=row===2?716:row*358
 const base=row===2?[1073,1073,1070,1073,1068,1069,1060,1070][i]:origin+355
 const center=row===2?[177,175,154,158,142,141,151,154][i]:195
 const left=column*362,top=origin+(row===2&&column!==0?7:0)
 begin(x,y,0,k*.84);c.scale(dir,1)
 c.drawImage(sheets[i%2],left,top,362,base-top,-center,top-base,362,base-top)
 end()
}
function sprint(id,x,y,k,t,dir=1,cape=false){
 const cycle=t*2.35,phase=Math.floor(cycle*8)%8
 const rise=6*Math.cos(4*Math.PI*cycle)
 oval(x,y+3,k*76,k*9,'#46162767',null)
 for(let j=0;j<7;j++){
  const u=(cycle*1.6+j/7)%1
  oval(x-dir*k*(48+u*95),y-6-u*u*(j+1)*8,k*14*(1-u),k*10*(1-u),'#ffe3aa81',null)
 }
 pose(id,phase,x,y-k*rise,k,dir)
 if(cape)cloak(x-dir*20*k,y-(112+rise)*k,.14*Math.sin(cycle*6),k*.86)
}
function slash(x,y,k,d){
 const frame=[-.34,-.265,-.085,-.028,.105,.17,.32,.44].filter(v=>d>=v).length%8
 oval(x,y,77*k,9*k,'#61262566',null)
 pose(2,frame,x,y,k)
}
function background(id,zoom,x,y){
 const w=621/zoom,h=w*9/16
 c.drawImage(backdrop,3+627*(id%2)+(621-w)*x,3+627*Math.floor(id/2)+(621-h)*y,w,h,0,0,640,360)
}
function veil(color){c.fillStyle=color;c.fillRect(0,0,640,360)}
function sparks(x,y,t){
 if(t<0||t>.64)return
 burst(x,y,t)
 for(let i=0;i<34;i++){
  const a=i*2.4,v=150+i*18,u=Math.cos(a)*v,w=Math.sin(a)*v
  const X=x+u*t,Y=y+w*t+420*t*t
  line(X,Y,X+u*.026,Y+(w+840*t)*.026,i%2?'#fffbd1':'#ffb029',(.65-t)*5)
 }
}
function film(canvas,t,long){
 c=canvas.getContext('2d');c.setTransform(canvas.width/640,0,0,canvas.width/640,0,0)
 c.lineJoin=c.lineCap='round'
 const s=t-(long?2:0)
 if(s<0){
  background(3,1.08+t*.06,.6,.54)
  const q=ease((t-.36)/1.07)
  actor(2,143+24*q,354,1.13,1,t,{reach:1})
  actor(1,492-38*q,352,1.14,-1,t,{reach:1})
  cloak(231+208*q,229-39*Math.sin(q*Math.PI),-.14+.28*q,1.12+.27*Math.sin(q*Math.PI))
  star(223+208*q,217-39*Math.sin(q*Math.PI),19*Math.sin(Math.PI*q),t*2)
 }else if(s<2.4){
  const u=s/2.4
  background(0,1.56,u,.72)
  for(let j=2;j>=0;j--)sprint(1,197-65*j+u*(136-102*j),301-j*29,.82-j*.116,s*(1-j*.16)+j*.17,1,long&&j===2)
  sprint(0,367+132*u,341,1.01,s)
  for(let i=0;i<18;i++){
   let x=740-(i*149+s*(470+i*23))%860
   oval(x,358-i%5*7,16+i,2+i%4,'#ffecab9b',null)
  }
 }else if(s<5.4){
  const n=Math.floor(s-2.4),v=s-2.4-n,d=v-.49
  const hit=Math.exp(-Math.abs(d)*12),p=ease((d+.23)/.23)-ease((d-.11)/.34)
  const zoom=[1,1.22,1.09][n]+.075*hit+.04*v
  background(1,zoom+.08,.5,.89)
  begin(320+Math.sin(d*141)*hit*9,206+Math.sin(d*92)*hit*6,[-.025,.052,-.038][n],zoom)
  if(n===1)c.scale(-1,1)
  c.translate(-320,-206)
  const q=ease((d+.42)/.42),fall=clamp((d-.047)/.48)
  const x=590-155*q+409*fall,y=325-103*Math.sin(fall*Math.PI)
  if(d<-.1)sprint(1,x,y,.95,v,-1,long&&n===2)
  else actor(1,x,y,.95,-1,v,{alt:d>.01,tilt:fall*1.2,cape:long&&n===2&&d<0})
  slash(157+57*p,327+27*p,1,d)
  sparks(365,213,d)
  if(long&&n===2&&d>=0)cloak(406-174*fall,210-106*Math.sin(Math.PI*fall),fall*3,.94+fall*2)
  end()
  if(d>=0&&d<.034)veil('#fff5b570')
 }else{
  const a=s-5.4,q=ease(a/1.26)
  if(long&&a>=1.35&&a<2.03){
   background(2,1.8,.4,.6)
   actor(0,337,565,3.55,1,a,{cape:true})
   star(285,222,22*Math.sin((a-1.35)*4.6),a*3)
  }else{
   const close=long&&a>=2.03
   background(2,close?1.75:1.04+.04*q,close?.79:.5,.69)
   if(!close)actor(0,50+133*q,341,1.09,1,a,{cape:long})
   const size=close?1.74+.14*ease((a-2)/1.45):1.06
   actor(2,close?353:497-46*q,close?172+220*size:340,size,-1,a,{reach:1,alt:close&&a>2.27,tilt:close?.055*ease((a-2.25)/.35):0})
   if(close&&a>2.42){
    const drop=clamp((a-2.42)/.91)
    oval(305-14*drop,189+140*drop*drop,5,8,'#a5e8ff','#ffffff',1)
   }
  }
  for(let i=0;i<14;i++){
   const x=(i*197+60*a)%680-20,y=(i*109+90*a)%400-20
   begin(x,y,i+a*3);oval(0,0,5,2,'#ee5267cf',null);end()
  }
 }
 const left=(long?9:7)-s
 if(left<.32)veil('#190e18'+Math.round(250*clamp(1-left/.32)).toString(16).padStart(2,'0'))
}
function score(long){
 const track=[],base=long?2:0
 function note(t,f,len,kind='sine'){track.push([t,f,len,kind])}
 if(long)[440,659,880,988].forEach((f,i)=>note(i*.39,f,.9))
 for(let i=0;i<14;i++)note(base+i*.17,i%2?93:64,.15,'triangle')
 for(let i=0;i<3;i++){
  const at=base+2.89+i
  note(at-.14,196,.16,'triangle');note(at,61,.38,'triangle')
  for(let j=0;j<4;j++)note(at,940+i*84+j*539,.41-j*.06)
 }
 ;(long?[440,659,880,988,784,523,330,220]:[392,494,587,784]).forEach((f,i)=>note(base+5.4+i*.37,f,1.15))
 return track.sort((a,b)=>a[0]-b[0])
}
function playFilm(done){
 const dialog=$('cinema'),canvas=$('movie'),long=!!mode,track=score(long)
 let closed=false
 function close(){
  if(closed)return
  closed=true;dialog.close();done()
 }
 $('skip').onclick=close
 dialog.oncancel=e=>{e.preventDefault();close()}
 dialog.showModal()
 const start=time()
 function draw(){
  if(closed)return
  const t=time()-start
  if(t>=(long?11:7)){close();return}
  while(track.length&&track[0][0]<=t){
   const [at,f,d,kind]=track.shift()
   if(t-at<.12)tone(f,d,0,kind)
  }
  film(canvas,t,long)
  requestAnimationFrame(draw)
 }
 draw()
}
