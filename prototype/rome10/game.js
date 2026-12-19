const main=document.querySelector('main'),images={},canvas='<canvas width="960" height="540"></canvas>'
let i=0,L,j=0,picks=[],done=0,mute=false,frame,context,voices={},track,playing=false,paused=false
try{done=+localStorage.rome10||0;mute=localStorage.romeSilent==='1'}catch{}
function audio(){
 if(mute)return
 if(!context){
 context=new AudioContext()
 for(let [k,v] of Object.entries(sounds))context.decodeAudioData(Uint8Array.from(atob(v),a=>a.charCodeAt(0)).buffer,b=>voices[k]=b,()=>{})
 }
 context.resume()
}
function sound(k,loop=false){
 if(mute||!context||!voices[k])return
 const b=context.createBufferSource(),g=context.createGain()
 b.buffer=voices[k];b.loop=loop;g.gain.value=loop?.18:.65;b.connect(g);g.connect(context.destination);b.start()
 if(loop)track=b
}
function halt(){cancelAnimationFrame(frame);if(track)track.stop();track=null;playing=false;paused=false}
function btn(label,fn,cl=''){return '<button class="'+cl+'" onclick="'+fn+'">'+label+'</button>'}
function render(body,film=false){
 halt();main.className=film?'movie':''
 main.innerHTML='<nav>'+btn('☰ Рим','menu()')+'<small>'+(i+1)+' / 10 · Легенда</small>'+btn(mute?'Без звука':'Звук ✓','toggle(this)')+'</nav>'+body
 window.scrollTo(0,0)
}
function toggle(el){mute=!mute;try{localStorage.romeSilent=+mute}catch{}el.textContent=mute?'Без звука':'Звук ✓';if(mute)context?.suspend();else{audio();if(playing&&!track)sound(music(),true)}}
function menu(){
 halt();main.className='';main.innerHTML='<small>History Teller　/　Глава I</small><h1>Рождение Рима</h1><p>Царский Рим · VIII–VII века до н. э.</p><progress max="10" value="'+done+'"></progress><p>Пройдено '+done+' из 10　·　По преданиям Тита Ливия</p>'+levels.map((l,n)=>'<button class="full list" '+(n>done?'disabled':'')+' onclick="start('+n+')"><img src="'+images[places[l[7][0]][1]].src+'">'+(n+1)+'. '+l[0]+'<b>'+(n<done?'✓':n===done?'›':'')+'</b></button>').join('')
 window.scrollTo(0,0)
}
function start(n){
 audio();i=n;L=levels[i];j=0
 render('<h1>'+L[0]+'</h1>'+canvas+'<article><small>'+L[1]+'</small><p>'+L[3]+'</p></article>'+btn('Собрать историю →','puzzle()','primary')+'<p>Для каждого из трёх кадров подбери место и героя. Затем посмотри всю историю.</p>')
 draw(L[7],0,true)
}
function options(type,dict,key){
 const pool=[...new Set([...L.slice(7).flatMap(f=>type? [f[1],...f.slice(5)]:[f[0]]),...(type?['g','p','n']:['court','road','gate'])])].filter(x=>x!==key)
 const arr=pool.slice(0,2);arr.splice((i+j*2+type+i*j)%3,0,key)
 return arr.map(k=>btn('<img src='+images[dict[k][1]].src+'>'+dict[k][0],"pick("+type+",'"+k+"',this)")).join('')
}
function puzzle(){
 picks=[];const f=L[j+7]
 render('<h2>'+L[0]+'</h2>'+canvas+'<div id="task"><small>Кадр '+(j+1)+' / 3</small>　'+f[2]+'</div><div class="row pick sets">'+options(0,places,f[0])+'</div><h3>Кто действует?</h3><div class="row pick">'+options(1,cast,f[1])+'</div><div id="note">Выбери место и героя в любом порядке.</div><div class="row">'+btn('Подсказка','hint()')+btn(j===2?'Смотреть ▶':'Дальше →','check()','primary')+'</div>')
 preview()
}
function preview(){
 const c=document.querySelector('canvas').getContext('2d')
 c.fillStyle='#452634';c.fillRect(0,0,960,540)
 if(picks[0])c.drawImage(images[places[picks[0]][1]],0,0,960,540)
 else{c.fillStyle='#ffdd99';c.font='bold 34px Georgia';c.fillText('Где?',70,100)}
 if(picks[1])c.drawImage(images[cast[picks[1]][1]],315,48,330,495)
 else{c.fillStyle='#49242ad9';c.fillRect(338,218,284,100);c.fillStyle='#fff3d4';c.font='bold 42px Georgia';c.fillText('Кто?',430,285)}
}
function note(t){document.querySelector('#note').textContent=t}
function hint(){const f=L[j+7];note('Подсказка · '+places[f[0]][0]+' + '+cast[f[1]][0])}
function pick(n,k,el){audio();sound('select');picks[n]=k;for(let b of el.parentNode.children)b.className=b===el?'picked':'';preview();note(picks[0]&&picks[1]?'Проверь кадр, когда будешь готов.':'Осталось выбрать '+(n?'место.':'героя.'))}
function check(){
 const f=L[j+7]
 if(!picks[0]||!picks[1])return note('Для сцены нужны и место, и герой.')
 if(f[0]!==picks[0]||f[1]!==picks[1]){sound('error');return note(f[0]===picks[0]?'Место верное. Кто совершает действие?':f[1]===picks[1]?'Герой верный. Попробуй другое место.':'Измени оба выбора или открой подсказку.')}
 sound('place');if(++j===3)film();else puzzle()
}
function music(){return [3,4,7,9].includes(i)?'battle':'tension'}
function film(){
 audio();render('<h2>'+L[0]+'</h2>'+canvas+'<progress max="3"></progress><div id="sub"></div><div class="row">'+btn('Ⅱ Пауза','pauseFilm(this)')+btn('К истории →','result()')+'</div>',true)
 playing=true;sound(music(),true)
 let elapsed=0,prev=0,last=-1,react=false
 const shots=L.slice(7),dur=shots.map(f=>Math.max(4700,f[3].length*86))
 function tick(now){
 if(!playing)return
 if(!paused&&prev)elapsed+=Math.min(100,now-prev)
 prev=now
 if(!paused){
 let k=0,v=elapsed;while(k<3&&v>=dur[k])v-=dur[k++]
 if(k===3)return result()
 const f=shots[k],t=v/dur[k]
 if(k!==last){last=k;react=false;document.querySelector('#sub').textContent=f[3]}
 if(!react&&t>.4){react=true;sound(reactions[f[4]]||'accent')}
 draw(f,t);document.querySelector('progress').value=k+t
 }
 frame=requestAnimationFrame(tick)
 }
 frame=requestAnimationFrame(tick)
}
function pauseFilm(el){paused=!paused;el.textContent=paused?'▶ Дальше':'Ⅱ Пауза';if(!mute)paused?context.suspend():context.resume()}
document.addEventListener('visibilitychange',()=>{if(document.hidden)context?.suspend();else if(!paused&&!mute)context?.resume()})
function result(){
 done=Math.max(done,i+1);try{localStorage.rome10=done}catch{}
 audio();render('<h2>'+L[0]+'</h2><article><small>Что произошло</small><p>'+L[4]+'</p><small>На что это повлияло</small><p>'+L[5]+'</p><small>Тит Ливий · История Рима · I, '+L[2]+'</small></article><p>'+L[6]+'</p>'+btn(i===9?'Глава пройдена ✓':'Далее · '+levels[i+1][0],i===9?'menu()':'start(i+1)','primary')+btn('▶ Посмотреть ещё раз','film()','full'))
}
Promise.all(Object.entries(assets).map(([k,v])=>{let img=images[k]=new Image;img.src=v;return img.decode()})).then(menu).catch(()=>main.textContent='Не удалось загрузить иллюстрации')
