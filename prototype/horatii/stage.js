const $=id=>document.getElementById(id),names=['Дорога','Поединок','Ворота','Ткацкая','Гораций','Куриации','Сестра'],
 faces=new Image(),backdrop=new Image(),motion=matchMedia('(prefers-reduced-motion: reduce)').matches
const bodies=new Image()
bodies.src=files.bodies
// Source rectangle and neck anchor, in pixels. The lunging sword crosses the cell boundary.
const costumes=[
 [22,10,419,497,276],[605,10,382,497,763],[1138,10,359,497,1260],
 [4,548,530,459,316],[511,548,494,459,800],[1067,535,377,472,1268]
]
const cloth=new Image()
cloth.src=files.cloth
const episode={quick:true,assets:[bodies,cloth],reversed:r=>r.beat==='run',targets:['home','grief'],key:'ht.horatii.home',duration:3,spacing:1.55,
 intro:['Трое ранены и бегут с разной скоростью. Нажми «Дорога», чтобы начать погоню.','До погони сестра соткала плащ для жениха. Где они встретились? Нажми на место.']}
function heading(m){
 $('switch').textContent=m?'К погоне':'К плащу'
 $('step').textContent='ЛЕГЕНДЫ РИМА   /   '+(m?'II   ·   СИНИЙ ПЛАЩ':'I   ·   ГОРАЦИИ И КУРИАЦИИ')
 $('goal').textContent=m?'Почему сестра заплакала при виде победителя?':'Одолей троих и вернись к сестре'
}
function reward(m){
 const title=m?'Она сама его соткала':'Бегство с разворотом'
 const story=m?'Сестра Горация ткала этот плащ для жениха. У ворот она увидела его на плечах брата и поняла, кто погиб.':'Рим и Альба-Лонга выставили по три брата. У римлян в живых остался один Гораций. Он бросился бежать. Кто из раненых догонял его первым, тот и оставался с ним один на один.'
 const next=m?'У Ливия легенда заканчивается жестоко. Гораций убил сестру за то, что она оплакивала врага. Римляне его помиловали.':'Сестра встретила победителя в слезах. В нашей истории пропущена одна сцена.'
 $('card').innerHTML='<small>РИМСКАЯ ЛЕГЕНДА · '+(m+1)+' / 2</small><h2>'+title+'</h2><p>'+story+'</p><p>'+next+'</p><small>Тит Ливий · История Рима · I, 24–26</small><p><button id="replay">▶ Смотреть ещё</button> <button id="again">Повторить</button> <button class="red" id="more">'+(m?'Сначала':'Что было до боя? →')+'</button></p>'
}
function cues(b){
 if(b==='duel'||b==='lost')for(const t of b==='lost'?[.86]:[.45,1.3,2.15]){
  tone(95,.22,t,'triangle');tone(1210,.15,t+.03);tone(1820,.13,t+.04)
 }
 if(b==='run')for(let j=0;j<10;j++)tone(j%2?109:83,.1,.18*j,'triangle')
 if(b==='gift'||b==='grief'||b==='home')[659,988,b==='grief'?494:1318].forEach((v,i)=>tone(v,.51,.73+i*.24))
}
function face(id,alt,x,y,w){
 c.drawImage(faces,512*id,alt?512:0,512,512,x-w/2,y-w/2,w,w)
}
const clamp=v=>Math.min(1,Math.max(0,v)),ease=v=>{v=clamp(v);return v*v*(3-2*v)}
function star(x,y,r,angle=0){
 if(r<.01)return
 begin(x,y,angle,r/40)
 path('M0 -40L6 -11L26 -26L11 -6L40 0L11 6L26 26L6 11L0 40L-6 11L-26 26L-11 6L-40 0L-11 -6L-26 -26L-6 -11Z','#ffe680','#b26416',2)
 end()
}
function cloak(x,y,a,k){
 begin(x,y,a,k)
 c.drawImage(cloth,0,0,1312,1199,-53,-47,106,97)
 end()
}
function burst(x,y,t){
 if(t<0||t>.46)return
 let q=t/.46
 for(let j=0;j<9;j++){
  let a=j*2.4,r=(46+j*7)*Math.sqrt(q)
  star(x+r*Math.cos(a),y+r*Math.sin(a)+34*q*q,14*(1-q),a+q)
 }
 star(x,y,65*(1-q)**3)
}
function actor(id,x,y,k,dir,t,{run=0,alt=false,swing=0,tilt=0,cape=false,reach=0}={}){
 const action=id===2?alt:run>.1||swing>.33
 const [sx,sy,sw,sh,neck]=costumes[id+(action?3:0)]
 const h=161,unit=h/sh
 const stride=Math.abs(Math.sin(t*12))*run
 oval(x,y+1,60*k,10*k,'#61262566',null)
 if(run)for(let j=0;j<4;j++){
  const u=(t*2.3+j/4)%1
  oval(x-dir*k*(24+u*58),y-k*(4+24*u*u),k*17*(1-u),k*10*(1-u),'#ffe3aaac',null)
 }
 begin(x,y-11*stride,tilt,k)
 c.scale(dir,1)
 const pivot=action&&id!==2?22:0
 const draw=(x,y,w,height)=>c.drawImage(bodies,x,y,w,height,pivot+(x-neck)*unit,-h+(y-sy)*unit,w*unit,height*unit)
 if(action&&id!==2){
  // Separate the sword tip from the other runner's trailing foot.
  const left=id?540:sx,right=sx+sw
  draw(left,sy,right-left,300)
  draw(sx,sy+300,sw-(id?0:24),sh-300)
 }else draw(sx,sy,sw,sh)
 begin(pivot,-h+9,Math.sin(t*4)*.03+alt*.09-swing*.11)
 face(id,alt,0,-52,143);end()
 if(cape)cloak(-12,-92,-.13+.06*Math.sin(t*5),.88)
 end()
}
function render(canvas,f,r,t,clock){
 c=canvas.getContext('2d');c.setTransform(canvas.width/400,0,0,canvas.height/400,0,0);c.lineCap='round';c.lineJoin='round'
 if(f.s<0){c.fillStyle='#ffefd2';c.fillRect(0,0,400,400);label('＋',200,208,69,'#b79565');label('Место + 2 героя',200,257,23,'#936d51');return}
 art(f.s)
 const b=r.beat,T=motion?0:clock,q=ease((t-.35)/.95)
 if(!f.a.length){label('?',200,225,86,'#fff2b7');return}
 if(b==='run'){
  for(let j=2;j>=0;j--){
   sprint(1,48+40*(2-j)+(74-36*j)*ease(t/(2.2-j*.32)),322-36*j,.71-j*.095,T*(1-j*.16)+j*.17,1,r.gift&&j===2)
  }
  sprint(0,226+64*ease(t/1.94),355,.83,T)
  return
 }
 if(b==='duel'||b==='lost'){
  const lost=b==='lost',hit=lost?.86:.45+Math.min(2,Math.max(0,Math.floor((t-.04)/.85)))*.85
  let d=t-hit,lunge=Math.exp(-d*d*30),fall=lost?ease(d/.39):0
  begin(200,200,0,1+.065*lunge);c.translate(-200+Math.sin(d*90)*lunge*5,-200)
  if(!lost&&t<2.58)slash(82+20*lunge,335,.91,d)
  else actor(0,88+16*lunge-25*fall,335,1,1,T,{swing:lunge,tilt:.06*lunge-.14*fall,alt:lost&&d>-.12,cape:r.gift&&t>2.42})
  for(let j=2;j>=0;j--){
   let u=t-(lost?.86:.45+j*.85),k=ease(u/.53),rush=ease((u+.42)/.42)
   let x=lost?303+j*35-56*rush:360+Math.max(0,-u-.4)*170-78*rush+245*k
   if(x>490)continue
   actor(1,x,338-(lost?j*39:Math.sin(k*Math.PI)*96),lost?.82-j*.083:.96,-1,T+j,{alt:!lost&&u>0,tilt:lost?-.14*rush:k*1.6,run:u<0?rush:0,swing:lost?lunge:0,cape:r.gift&&j===2&&u<.1})
  }
  if(r.gift&&t>2.24&&t<2.43){const v=ease((t-2.24)/.19);cloak(240-168*v,220+49*v-80*Math.sin(v*Math.PI),v*6,.94)}
  burst(192,244,d);end();return
 }
 if(b==='gift'||b==='home'||b==='grief'){
  const gift=b==='gift',sad=b==='grief',v=ease((t-.65)/.88),surprise=ease((t-1.43)/.27)
  actor(gift?2:0,66+39*q,338,1.08,1,T,{reach:1,cape:sad,alt:sad&&t>2})
  actor(gift?1:2,350-63*q+sad*surprise*15,338,1.08,-1,T+.64,{reach:sad?1-surprise:1,alt:sad&&t>1.53,tilt:sad*surprise*.09})
  if(gift)cloak(154+130*v,232-49*Math.sin(v*Math.PI),-.18+v*.31,1+Math.sin(v*Math.PI)*.33)
  if(gift||sad)burst(gift?290:93,238,t-1.45)
  if(sad&&t>1.6)for(let j=0;j<2;j++){
   let u=((t-1.6)*1.3+j*.5)%1
   oval(286-j*7,123+72*u*u,5*(1-u),8*(1-u),'#85eafa','#e3ffff',1)
  }
  return
 }
 let ids=[...f.a].sort((a,b)=>[0,2,1].indexOf(a)-[0,2,1].indexOf(b))
 ids.forEach((id,j)=>actor(id,ids.length===1?200:99+j*202,335,1.03,j?-1:1,T+j,{alt:b==='miss'&&id!==2,reach:1,cape:r.beforeGift&&id===(r.beforeWin?0:1)}))
 if(b==='miss')label('!',200,140+9*Math.sin(t*7),78,'#fff3b4')
}

function guide(){
 const i=focusFrame,f=board[i]
 let light=[]
 if(f){
  const first=!mode&&i===0
  if(notice.kind==='error'){
   const correct=solution()[i]
   const wrong=f.a.find(id=>!correct.a.includes(id))
   const action=f.s!==correct.s?'Нажми на другое место внизу.':'Убери героя «'+names[4+wrong]+'» повторным нажатием внизу.'
   $('tip').textContent='Кадр '+(i+1)+' · '+notice.message+' '+action
   if(first)light=f.s!==0?[0]:[6]
  }else if(f.s===-1){
   if(first)light=[0]
   if(i>0||board.some(x=>x.s>=0))$('tip').textContent='Кадр '+(i+1)+' · '+(first?episode.intro[0]:clue(states[i-1]||{},episode.targets[mode],0)+' Выбери место.')
  }else{
   const next=first&&f.s===0?[4,5].filter(k=>!f.a.includes(k-4)):[]
   light=next.slice(0,1)
   $('tip').textContent='Кадр '+(i+1)+' · '+(next.length?'Нажми «'+names[next[0]]+'».'+(next[0]===5?' Одна карточка добавит всех троих.':''):f.a.length?'Кто встретится с героем? Нажми на второй портрет.':'Выбери два портрета внизу.')
  }
 }
 document.querySelectorAll('footer button').forEach((el,k)=>{
  el.classList.toggle('guide',light.includes(k))
  el.classList.toggle('used',!!f&&(k<4?f.s===k:f.a.includes(k-4)))
 })
}
function solution(){
 const steps=[{s:0,a:[0,1]},{s:1,a:[0,1]},{s:2,a:[0,2]}]
 if(mode)steps.unshift({s:3,a:[2,1]})
 return steps
}
function solveFrame(){
 save()
 board[focusFrame]=solution()[focusFrame]
 update()
}
