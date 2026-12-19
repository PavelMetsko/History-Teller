let focusFrame=-1,notice=null
let board=[],states=[],undo=[],sel=-1,mode=0,hints=0,won=false,rev=0,ac,sound=true,ready=false
const time=()=>performance.now()/1000
function tone(freq,duration,offset=0,kind='sine'){
 if(!ac||!sound)return
 if(offset){const turn=rev;setTimeout(()=>{if(rev===turn)tone(freq,duration,0,kind)},offset*1000);return}
 let o=ac.createOscillator(),v=ac.createGain(),t=ac.currentTime+offset
 o.type=kind;o.frequency.value=freq;v.gain.setValueAtTime(.0001,t);v.gain.exponentialRampToValueAtTime(.085,t+.015);v.gain.exponentialRampToValueAtTime(.0001,t+duration);o.connect(v);v.connect(ac.destination);o.start(t);o.stop(t+duration+.01)
}
document.addEventListener('pointerdown',()=>{try{ac??=new AudioContext();if(ac.state==='suspended')ac.resume()}catch{}},{passive:true})
$('audio').onclick=()=>{sound=!sound;$('audio').textContent=sound?'Звук ✓':'Без звука';tone(440,.18)}
function empty(){return {s:-1,a:[]}}
function start(m){
 if(m)$('switch').hidden=false
 focusFrame=-1;notice=null;mode=m;undo=[];hints=0;sel=-1;won=false;board=Array.from({length:3+m},empty);states=[]
 heading(m)
 $('frames').innerHTML=board.map((_,i)=>'<article data-panel="'+i+'"><i>'+(i+1)+'</i><canvas width="654" height="654" role="button" tabindex="0" aria-label="Кадр '+(i+1)+'"></canvas><button aria-label="Очистить кадр">×</button><span></span></article>').join('')
 for(const [i,p] of [...$('frames').children].entries()){
  p.querySelector('span').onclick=()=>{
   if(won)return
   if(notice.marks[i]==='pending'&&notice.kind!=='done'){
    $('tip').textContent='Сначала разберись с кадром '+(notice.index+1)+'. Его исход меняет продолжение.'
    return
   }
   board[i].at=time();board[i].played=false
   $('tip').textContent='Кадр '+(i+1)+' · '+(notice.index===i?notice.message:states[i].text)
  }
  p.querySelector('button').onclick=()=>{save();board[i]=empty();won=false;update()}
  p.querySelector('canvas').onclick=e=>{if(won)return;if(sel>=0)drop(i,sel);else{
    let f=board[i];if(f.a.length){save()
     const right=e.offsetX>e.target.clientWidth/2
     const pair=f.a.includes(0)?[0,Math.max(...f.a)]:[2,1]
     if(episode.reversed?.(states[i])&&notice.marks[i]!=='pending')pair.reverse()
     f.a.splice(f.a.length===1?0:f.a.indexOf(pair[Number(right)]),1);update()}
    else if(f.s>=0){f.at=time();f.played=false}
    else if(episode.quick)guide();else $('tip').textContent='Сначала выбери место внизу.'
  }}
  p.querySelector('canvas').onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();e.target.click()}}
 }
 update()
}
function save(){undo.push(structuredClone(board))}
function select(k){
 sel=k;document.querySelectorAll('footer button').forEach((el,i)=>el.classList.toggle('selected',k===i))
 $('tip').textContent=k>=0?names[k]+'   ·   Выбери кадр':'Перетащи место в кадр, затем добавь двух героев. Нажми на героя в кадре, чтобы убрать его.'
}
function drop(i,k){
 if(won)return
 let f=board[i]
 if(k>=4&&f.s<0){select(-1);$('tip').textContent='Сначала выбери место для встречи.';return}
 save()
 if(k<4)f.s=k
 else{
  let id=k-4
  if(f.a.includes(id))f.a=f.a.filter(x=>x!==id)
  else if(f.a.length===2){undo.pop();select(-1);$('tip').textContent='В кадре уже двое. Нажми на того, кого хочешь убрать.';return}
  else f.a.push(id)
 }
 f.at=0;update()
}
function update(){
 const turn=++rev
 select(-1);$('back').disabled=!undo.length
 const next=story(board);let delay=0
 const target=episode.targets[mode]
 const prior=notice
 notice=feedback(board,next,target)
 if(focusFrame!==notice.index)hints=0
 focusFrame=notice.index
 $('help').textContent=episode.quick&&hints>=3?'Собрать кадр':'Подсказка'
 $('help').disabled=notice.kind==='done'
 $('tip').classList.toggle('alert',notice.kind==='error')

 board.forEach((f,i)=>{
  const panel=$('frames').children[i]
  if(!f.at||prior?.kind!==notice.kind&&notice.marks[i]==='pending'||prior?.marks[i]!==notice.marks[i]||JSON.stringify(states[i])!==JSON.stringify(next[i])||f.key!==JSON.stringify([f.s,f.a])){
   f.at=time()+delay;f.played=false;f.key=JSON.stringify([f.s,f.a]);if(f.a.length===2)delay+=.36
  }
  const status=notice.marks[i]
  panel.dataset.status=status
  const badge={good:'✓',error:'!',waiting:'…',pending:''}[status]
  panel.querySelector('i').textContent=(i+1)+' '+badge
  const caption=panel.querySelector('span')
  caption.textContent=status==='pending'&&f.a.length===2?'Зависит от кадра '+(notice.index+1):next[i].text
  panel.querySelector('canvas').setAttribute('aria-label','Кадр '+(i+1)+'. '+(f.s<0?'':names[f.s]+'. ')+f.a.map(a=>names[4+a]).join(', ')+'. '+caption.textContent)
  if(status==='error'&&(prior?.index!==i||prior?.message!==notice.message)){
    if(!motion)panel.animate?.([{transform:'translateX(0)'},{transform:'translateX(-5px)'},{transform:'translateX(5px)'},{transform:'translateX(0)'}],{duration:270})
    tone(196,.14);tone(147,.23,.14)
  }

  panel.querySelector('button').hidden=f.s<0
 })
 states=next
 if(notice.kind==='done'){
  won=true
  if(episode.film){
   $('tip').textContent='Разгадано!'
   board.forEach((f,i)=>render($('frames').children[i].querySelector('canvas'),f,states[i],episode.duration,0))
   setTimeout(()=>{if(turn===rev)motion?finish():episode.film(finish)},280)
   return
  }
  board.forEach((f,i)=>{f.at=time()+i*episode.spacing;f.played=false})
  $('tip').textContent='Разгадано!';setTimeout(()=>{if(turn===rev)finish()},motion?500:1000*(episode.duration+(board.length-1)*episode.spacing))
 }else if(notice.kind==='error'){
  $('tip').textContent='Кадр '+(focusFrame+1)+' · '+notice.message
 }else if(episode.intro&&!board.some(f=>f.s>=0)){
  $('tip').textContent=episode.intro[mode]
 }else if(board.some(f=>f.s>=0)){
  const current=board[focusFrame]
  $('tip').textContent='Кадр '+(focusFrame+1)+' · '+(current.s<0?'Выбери место встречи.':!current.a.length?'Добавь двух героев.':'Добавь второго героя.')
 }

 if(episode.quick)guide()
}
function finish(){
 if(!mode){
  try{localStorage.setItem(episode.key,'1')}catch{}
  $('switch').hidden=false
 }
 if(!episode.film||motion)[392,494,587,784].forEach((v,i)=>tone(v,.62,i*.1))
 reward(mode)
 if(episode.film)$('replay').onclick=()=>{$('card').close();episode.film(finish)}
 $('again').onclick=()=>{$('card').close();start(mode)}
 $('more').onclick=()=>{$('card').close();start(1-mode)}
 $('card').showModal()
}
$('card').oncancel=()=>{won=false}
$('restart').onclick=()=>start(mode)
$('back').onclick=()=>{if(undo.length){board=undo.pop();won=false;update()}}
$('switch').onclick=()=>start(1-mode)
try{$('switch').hidden=localStorage.getItem(episode.key)!=='1'}catch{}
$('help').onclick=()=>{
 if(!notice||focusFrame<0)return
 if(episode.quick&&hints>=3){solveFrame();return}
 $('tip').classList.remove('alert')
 $('help').textContent=['Ещё намёк','Показать ответ',episode.quick?'Собрать кадр':'Ответ'][Math.min(2,hints)]
 $('tip').textContent='Кадр '+(focusFrame+1)+' · '+clue(states[focusFrame-1]||{},episode.targets[mode],hints++)
}
function tap(k){
 if(won)return
 if(episode.quick&&focusFrame>=0)drop(focusFrame,k)
 else select(sel===k?-1:k)
}
function tokens(){
 names.forEach((n,k)=>{
  let btn=document.createElement('button')
  btn.innerHTML='<canvas width="200" height="200"></canvas>'+n
  $(k<4?'places':'people').append(btn);c=btn.firstChild.getContext('2d');c.scale(.5,.5)
  if(k<4)art(k);else face(k-4,false,200,200,386)
  btn.onclick=e=>{if(e.detail===0)tap(k)}
  btn.onpointerdown=e=>{
   if(won)return
   const prev=sel;btn.setPointerCapture(e.pointerId);select(k);tone(320,.11)
   let ghost=null,over=null
   function clean(){ghost?.remove();over?.classList.remove('over');btn.onpointermove=btn.onpointerup=btn.onpointercancel=null}
   btn.onpointermove=v=>{
    if(!ghost&&Math.hypot(e.clientX-v.clientX,e.clientY-v.clientY)>5){
     ghost=document.createElement('canvas');ghost.id='ghost';ghost.width=ghost.height=200
     ghost.getContext('2d').drawImage(btn.firstChild,0,0);document.body.append(ghost)
    }
    if(!ghost)return
    ghost.style.left=v.clientX+'px';ghost.style.top=v.clientY+'px'
    over?.classList.remove('over');over=document.elementFromPoint(v.clientX,v.clientY)?.closest('article');over?.classList.add('over')
   }
   btn.onpointerup=v=>{const target=document.elementFromPoint(v.clientX,v.clientY)?.closest('article');clean();if(target)drop(+target.dataset.panel,k);else if(episode.quick){select(-1);if(!ghost)tap(k);else guide()}else if(prev===k)select(-1)}
   btn.onpointercancel=clean
  }
 })
}
function loop(){
 if(episode.film&&won){requestAnimationFrame(loop);return}
 const now=time()
 board.forEach((f,i)=>{
  const age=now-f.at,b=states[i].beat
  if(notice.marks[i]==='pending'&&f.a.length===2){
   if(f.waitDrawn===f.at)return
   f.waitDrawn=f.at
   render($('frames').children[i].querySelector('canvas'),f,{beat:'wait',before:true},2,now)
   return
  }
  if(age>=0&&!f.played){f.played=true
   cues(b)
  }
  if((motion||age>episode.duration&&!f.a.length)&&f.drawn===f.at)return
  render($('frames').children[i].querySelector('canvas'),f,states[i],motion?episode.duration:Math.max(0,age),now)
  f.drawn=f.at
 })
 requestAnimationFrame(loop)
}
faces.src=files.faces;backdrop.src=files.back
Promise.all([faces.decode(),backdrop.decode(),...(episode.assets||[]).map(img=>img.decode())]).then(()=>{tokens();start(location.hash==='#second'?1:0);ready=true;loop()}).catch(e=>{$('tip').textContent=e.message})
