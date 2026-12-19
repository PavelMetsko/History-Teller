const clamp=x=>Math.min(1,Math.max(0,x)),mix=(x,y,t)=>x+(y-x)*clamp(t),wave=Math.sin
function draw(f,t,preview=false){
 const [place,hero,,,action,other,third]=f,C=document.querySelector('canvas'),c=C.getContext('2d')
 c.setTransform(1.5,0,0,1.5,0,0)
 const box=(x,y,w,h,color)=>{c.fillStyle=color;c.fillRect(x,y,w,h)}
 const oval=(x,y,w,h,color)=>{c.beginPath();c.ellipse(x,y,w,h,0,0,7);c.fillStyle=color;c.fill()}
 function star(x,y,r){
 c.beginPath();for(let i=0;i<16;i++){let a=i*Math.PI/8,d=i%2?r*.32:r;c.lineTo(x+d*Math.cos(a),y+d*wave(a))}c.closePath();c.fillStyle='#ffdc62';c.fill()}
 function cape(x,y,z=1){c.save();c.translate(x,y);c.scale(z,z);box(-34,-35,68,85,'#112d70');box(-34,42,68,5,'#ffb744');star(0,4,29);c.restore()}
 function person(k,x,dir=1,size=1,y=342,rot=0,run=0,cloak=false){
 if(!k)return
 let bounce=run?Math.abs(wave(t*39+x*.008))*12:wave(t*10+x*.008)*2
 oval(x,y-3,58*size,9*size,'#4c211c51')
 c.save();c.translate(x,y-bounce);c.rotate(rot+(run?wave(t*39)*.07:0));c.scale(dir*size,size)
 c.drawImage(images[cast[k][1]],-110,-323,220,330)
 if(cloak) cape(-22,-104,.92)
 c.restore()}
 const bg=images[places[place][1]]
 const zoom=t*22
 c.drawImage(bg,-zoom,-zoom*.56,640+zoom*2,360+zoom*1.12)
 const A=(x,...args)=>person(hero,x,1,...args),B=(x,...args)=>person(other,x,-1,...args)
 if(preview){A(other?168:320);B(476);return}
 const q=clamp((t-.18)*2),hit=clamp((t-.54)*4),fall=(x,h)=>B(x+22*h,1,342-35*h,1.47*h)
 function flash(x,y,v){if(v>0&&v<1)star(x,y,74*wave(v*Math.PI))}
 function brick(x,y){box(x,y,55,26,'#83432c');box(x+2,y+2,51,21,'#c47750')}
 switch(action){
 case 'six':case 'twelve':
 A(170, .84,342,-.14*q)
 for(let i=0;i<(action==='six'?6:12);i++){
 let x=700+60*(i%6)-660*t,y=44+52*Math.floor(i/6)+wave(i+t*5)*17
 c.beginPath();c.moveTo(x-23,y-13*wave(i+t*26));c.quadraticCurveTo(x-6,y-9,x,y+5);c.quadraticCurveTo(x+6,y-9,x+23,y-13*wave(i+t*26));c.lineWidth=5;c.strokeStyle='#352329';c.stroke()}
 break
 case 'build':A(80+455*t,1,342,0,1);for(let i=0;i<9*t;i++)brick(55+i*55,320);break
 case 'jump':B(535);A(110+303*t, .94,340-148*wave(t*Math.PI),-.3*wave(t*6),1);for(let j=0;j<3;j++)brick(246,332-j*26);break
 case 'strike':case 'grief':{
 let wait=action==='grief',v=clamp((t-(wait?.72:.46))*5)
 A(135+138*clamp(t*2),1,342,.28*wave(v*3),0,wait);fall(404,v);flash(343,202,v*2)
 if(wait&&t>.24&&t<.62)cape(320,135,1.6*wave((t-.24)*8.26))
 break}
 case 'open':case 'close':{
 let width=72*(action==='close'?q:1-q)
 box(248,70,144,217,'#382430');for(let x of [248,392-width]){box(x,70,width,217,'#822d20');for(let y of [100,233])box(x,y,width,10,'#ca984c')}
 B(320+154*q,.5+q*.5,288+54*q,0,1);A(200-60*q,1,342,.12*wave(t*6));break}
 case 'march':case 'gather':
 person(third,350*t-130,1,.75,300,0,1);person(other,400*t-25,1,.88,325,0,1);A(115+390*t,1,342,0,1);break
 case 'take':A(90,1,342,.2*wave(q*3));person(other,340+405*q,1,.9,324,-.25,1);person(third,220+412*q,1,1,344,.19,1);break
 case 'glint':A(100+110*q,1,342,.25*q);B(449);oval(393,223,27,19,'#9b480c');oval(393,220,23,15,'#ffbd42');star(383,212,15+10*wave(t*20));break
 case 'shields':A(127);fall(420,hit)
 for(let i=0;i<5;i++){let y=mix(-90,292-i*9,(t-.15-i*.09)*3)
 let x=349+i*42;oval(x,y,51,64,'#53232a');oval(x,y,45,57,'#c49045');oval(x,y,38,51,'#802c24');star(x,y,26)}
 break
 case 'clash':A(70+187*q,1,342,q*.18,1);B(570-187*q,1,342,-q*.18,1);flash(320,196,(t-.63)*5);break
 case 'stop':person(other,218-106*hit,1,.96,314,-hit*.15);person(third,422+106*hit,-1,.96,314,hit*.15);A(320,.28+.8*q,235+114*q,0,q<1);break
 case 'trios':
 for(let i=0;i<3;i++){let x=40+70*i+78*q,y=271+i*34,v=i<2?hit:0
 person(other,x,1,.72,y,-v*1.4);person(hero,640-x,-1,.72,y,.18*hit);flash(320,y-125,(t-.48-i*.06)*5)}
 break
 case 'chase':
 for(let i=2;i>=0;i--)person(other,159-i*64+t*(222-i*83),1,.71+i*.06,295+i*21,.08+i*.1,1,i===2)
 A(300+285*t,.9,342,0,1);break
 case 'duels':
 for(let i=2;i>=0;i--){let v=clamp(t*3.5-i),j=clamp((v-.52)*2.1)
 B(705-mix(0,318,v*2)+j*95,.85,324-i*9,1.48*j,0,i===2&&t<.87);flash(320,198,(v-.48)*3)}
 A(200+60*wave(Math.min(3,t*3.5)*Math.PI)**2,1,342,.15,0,t>.86);break
 case 'gift':A(132+80*q);B(506-77*q);cape(225+192*q,218-56*wave(Math.PI*q));flash(332,145,(t-.38)*4);break
 case 'retreat':B(508);person(hero,327-420*t,-1,1,342,0,1);break
 case 'ruin':A(114);person(other,303+t*400,1,.94,342,.22,1);for(let i=0;i<30;i++)oval(50+(i*157)%580,198-(t*211+15*i)%236,32*t,43*t,'#382d2a55');break
 default:{
 let bow=action==='bow'?.56:action==='argue'?.26:.13
 A(54+166*q,1,342,bow*wave(q*Math.PI)*.5+bow*wave(t*9)**2,q<1);B(486-57*q,1,342,-.13*wave(t*9))
 if(action==='argue')flash(320,109,(t-.53)*3)
 }}
}
const reactions={jump:'laugh',strike:'anger',clash:'anger',grief:'sad',duels:'anger',trios:'anger',six:'wow',twelve:'wow',glint:'wow',stop:'sigh',close:'sigh',argue:'anger',ruin:'sad',shields:'wow',take:'sad',gift:'sigh'}
