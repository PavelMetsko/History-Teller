const $=id=>document.getElementById(id), names=['Сделка','Ворота','Расплата','Дозор','Тарпея','Таций','Страж'],
 faces=new Image(),backdrop=new Image(),motion=matchMedia('(prefers-reduced-motion: reduce)').matches
function face(id,alt,x,y,w){
 let bounds=[[5,8,490,498],[514,1,478,491],[1044,71,485,431],[4,521,493,494],[513,505,493,519],[1045,527,487,491]][id+(alt?3:0)]
 c.drawImage(faces,...bounds,x-w/2,y-w/2,w,w)
}
function shield(x,y,r,a=0){
 begin(x,y,a,r/50)
 oval(0,0,50,50,'#c4792b',ink,4);oval(0,0,46,46,'#9b1827','#ffe99a',3)
 for(let j=0;j<8;j++){c.rotate(Math.PI/4);path('M-7 -8L0 -39L7 -8Z','#ffc34b','#662511',1)}
 oval(0,0,15,15,'#fbb337');oval(-3,-4,8,7,'#fff0a1',null);end()
}
function ring(x,y,r){oval(x,y,r,r*.75,null,'#752d0d',r*.47);oval(x,y,r,r*.75,null,gold,r*.33);oval(x-r*.55,y-r*.61,r*.19,r*.13,'white',null)}
function key(x,y){oval(x,y,9,9,null,ink,7);oval(x,y,9,9,null,gold,4);line(x+8,y,x+33,y,ink,7);line(x+9,y,x+32,y,gold,4);line(x+28,y,x+28,y+7,gold,5)}
const sat=x=>Math.min(1,Math.max(0,x)),ease=x=>sat(x)**2*(3-2*sat(x))
function door(t){
 c.save();c.clip(new Path2D('M128 300V185A72 72 0 0 1 272 185V300Z'))
 for(let side of [-1,1]){
 begin(200+side*72,0);c.scale(-side*(1-.98*t),1)
 for(let x=0;x<72;x+=18){c.fillStyle=x%36?'#78312b':'#9b4030';c.fillRect(x,108,19,194);line(x,108,x,300,'#552122',2)}
 for(let y of [168,254]){line(0,y,62,y,'#331f2c',11);for(let x of [9,31,54]) oval(x,y,2,2,gold,null)}
 oval(58,214,9,9,null,gold,4);end()
 }c.restore()
}
function puppet(id,x,y,side,alt,reach,tilt,step,prop,clock,scale=1){
 const woman=id===0,king=id===1,skin=woman?'#ffb277':'#ee9455',robe=woman?'#fff1c8':king?'#b25629':'#31577a'
 oval(x,y,61*scale,9*scale,'#2c142763',null)
 begin(x,y,0,scale);c.scale(side,1)
 for(let d of [-1,1]){
 let foot=d*(23+step*17),lift=Math.max(0,d*step)*14
 line(d*18,-58,foot,-8-lift,ink,19);line(d*18,-56,foot,-8-lift,skin,12)
 oval(foot+5,-6-lift,17,6,'#653425');line(foot-6,-16-lift,foot+7,-16-lift,'#6e3113',6)
 }
 begin(0,-39,tilt)
 let dy=motion?0:Math.sin(clock*3+id)*2
 c.translate(0,dy)
 path('M-22 -105 Q-55 -74 -77 21L-9 12L17 -94Z',king?'#be1e29':'#892239')
 path('M-27 -93Q-13 -110 15 -102L34 -93L25 -58L47 4Q0 16 -45 4L-25 -60Z',robe)
 for(let j=-2;j<3;j++)line(j*9,-45,j*15,2,woman?'#c79369':'#582536',4)
 path('M-26 -80 Q-13 -61 24 -71L29 -47L-27 -45Z',woman?'#db9952':king?'#6c2220':'#132445',null)
 if(!woman){
   path('M-30 -90Q-13 -72 23 -89L29 -54Q0 -41 -23 -54Z',king?'#b86229':'#34567a')
   path('M-26 -85Q-11 -64 23 -83L24 -77Q0 -58 -26 -80Z','#ffbf53',null)
   for(let j=0;j<3;j++)line(10+j*5,-69,12+j*5,-58,'#67352b',2)
 }
 path('M-29 -98L-4 -105L30 -50L17 -45Z',woman?'#b32c37':'#ffce61')
 line(-26,-48,27,-48,ink,14);line(-26,-48,27,-48,'#9c4722',9)
 oval(6,-48,7,7,gold)
 if(!woman){path('M-40 -76 Q-38 -114 -5 -98L-12 -76Z',gold);oval(-20,-88,6,6,'#fff4c0')}
 // Shoulder, elbow and hand follow a two-link chain.
 let hx=19+68*reach,hy=-19-54*reach,dx=hx+13,dy2=hy+82
 let d=Math.hypot(dx,dy2),bend=Math.sqrt(Math.max(0,51*51-d*d/4))
 let ex=(hx-13)/2-dy2/d*bend,ey=(hy-82)/2+dx/d*bend
 for(let [color,w] of [[ink,21],[skin,14]]){line(-13,-82,ex,ey,color,w);line(ex,ey,hx,hy,color,w)}
 if(king&&prop!=='paid'){for(let j of [.5,.74])oval(ex+(hx-ex)*j,ey+(hy-ey)*j,10,9,gold,'#75361c',2)}
 oval(hx,hy,12,11,skin)
 oval(hx+3,hy-8,6,5,skin,'#663023',1.8)
 line(hx+6,hy+1,hx+10,hy+2,'#95462c',1.7)
 line(hx+5,hy+5,hx+9,hy+6,'#95462c',1.7)
 if(prop==='key')key(hx+3,hy)
 if(prop==='shield')shield(hx-3,hy,43)
 if(prop==='gold')ring(hx+4,hy,18)
 begin(0,-146,alt?-.14:reach*.09);face(id,alt,0,king?-10:0,king?166:150);end()
 end();end()
}
function bubble(x,y,type,t){
 if(t<=0)return
 begin(x,y,0,Math.min(1,t*5)+.09*Math.sin(sat(t*4)*Math.PI))
 oval(0,0,39,32,'#fff6df');oval(-21,32,6,5,'#fff6df')
 if(type==='gold')ring(0,0,20)
 else if(type==='shield')shield(0,0,24)
 else if(type==='key')key(-14,0)
 else label(type,0,12,39,'#9f2432')
 end()
}
function render(canvas,f,state,t,clock){
 c=canvas.getContext('2d');c.setTransform(canvas.width/400,0,0,canvas.height/400,0,0);c.lineCap='round';c.lineJoin='round'
 if(f.s<0){c.fillStyle='#ffefd2';c.fillRect(0,0,400,400);label('＋',200,208,69,'#b79565');label('Добавить сцену',200,257,23,'#936d51');return}
 art(f.s)
 const b=state.beat,opening=b==='open',pay=b==='shields',take=b==='take',paid=b==='gold',deal=b==='promise',deny=['refuse','locked'].includes(b)
 const p=ease((t-.24)/.42),q=ease((t-.73)/.55),fly=sat((t-.54)/.54)
 if(f.s===1)door(opening?q:0)
 if(!f.a.length){bubble(200,206,'?',1);return}
 let ids=f.a.slice().sort(),X=ids.length===1?200:107,Y=293
 for(let id of ids){
 const left=id===0||ids.length===1,side=left?1:-1
 let x=left?X:Y,y=358,h=0,tilt=0,step=0,prop='',alt=false,k=1
 if(ids.length===2&&id===2){x=ids[0]===1?X:Y}
 if(id===1&&state.before&&(!take&&!pay||t<.54))prop='shield'
 if(id===0&&f.s===1)prop='key'
 if(deal){h=id===1?p*.97:p*.82;tilt=.025*p; if(id===1)prop=''}
 if(opening){
  if(id===0){h=p*(1-q);tilt=.13*h;x-=13*q}
  else{x-=76*q;y-=58*q;k-=.24*q;step=Math.sin(q*15)}
 }
 if(take||paid||pay){h=p*(1-q);tilt=(id===1?.15:-.14)*h;alt=pay?id===0&&t>.6:id===1&&t>.52||take&&id===2&&t>.9
 if(pay&&id===0){let fall=ease((t-.96)/.36);tilt=-1.14*fall;x+=78*fall;y+=14*fall}
 if(paid&&id===0&&fly===1)prop='gold';if(paid&&id===1&&fly>0)prop='paid'
 if(take&&id===2&&fly===1)prop='shield'}
 if(deny){tilt=-.12*p+.08*Math.sin(20*t)*(1-q);alt=id===1}
 if(b==='warn'){h=.78*p;alt=id===2&&t>.6}
 puppet(id,x,y-(motion?0:Math.sin(Math.PI*sat(t/.31))*12),id===2&&x===X?1:side,alt,h,tilt,step,prop,clock,k)
 }
 if(pay&&t>=.54){
 for(let j=0;j<3;j++){let v=sat((t-.54-j*.145)/.54);if(v>0)shield(246-(61+j*18)*v,270+(62-j*21)*v-141*4*v*(1-v),51,5*v+j)}
 }
 if((take||paid)&&fly>0&&fly<1){
 let x=220-94*fly,y=264+37*fly-92*4*fly*(1-fly)
 if(take)shield(x,y,44,fly*5);else ring(x,y,20)
 }
 if(deal){bubble(107,62,'gold',t-.27);bubble(292,57,state.before?'shield':'gold',t-.84)}
 if(deny)bubble(203,70,b==='locked'?(state.pact?'key':'gold'):'!',t-.35)
 if(b==='warn')bubble(200,65,'shield',t-.35)
 if(take||paid||pay)bubble(190,65,paid?'gold':'!',t-.76)
}

const episode={targets:['shields','gold'],key:'ht.oath.legend',duration:2,spacing:.64}
function heading(mode){
 $('switch').textContent=m?'К легенде':'Другой исход'
 $('step').textContent='ЛЕГЕНДЫ РИМА   /   '+(m?'II    ·    ВЫДУМАННЫЙ ФИНАЛ':'I    ·    ЦЕНА СЛОВА')
 $('goal').textContent=m?'Впусти Тация. Пусть Тарпея получит золото':'Таций сдержал слово. Почему Тарпея погибла?'
}
function reward(mode){
 $('card').innerHTML='<small>'+(mode?'ВЫДУМАННЫЙ ФИНАЛ   ·   2 / 2':'РИМСКАЯ ЛЕГЕНДА   ·   1 / 2')+'</small><h2>'+(mode?'Переиграла царя':'У слова две стороны')+'</h2><p>'+(mode?'В нашей версии страж забрал щит. Теперь Таций мог расплатиться только золотом.':'Тарпея попросила у сабинян то, что они носили на левой руке. Она имела в виду золотые браслеты. Воины завалили её щитами. Их тоже носили на левой руке.')+'</p><p>'+(mode?'У Ливия есть и другая версия. Тарпея с самого начала хотела получить щиты, чтобы обезоружить врагов.':'А если изменить один момент и оставить Тарпею в живых?')+'</p><small>Тит Ливий · История Рима · I, 11</small><p><button id="again">Повторить</button> <button class="red" id="more">'+(mode?'Сначала':'Переиграть судьбу →')+'</button></p>'
}
function cues(b){
   if(b==='promise'){tone(880,.3,.28);tone(1320,.35,.47)}
   if(b==='shields')for(let j=0;j<3;j++)tone(96-j*12,.29,.99+j*.145,'triangle')
   if(b==='gold'||b==='take')tone(b==='gold'?1046:216,.42,.9)
   if(b==='open')tone(138,.4,.7,'triangle')
   if(b==='refuse'||b==='locked')tone(140,.22,.33)
}
