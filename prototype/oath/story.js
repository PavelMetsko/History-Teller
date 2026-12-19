// A frame describes a meeting, not a combination to match against an answer key.
function story(frames){
 let pact=false,inside=false,armed=true,ending='',warned=false
 return frames.map(({s,a})=>{
  const before=armed, pair=a.slice().sort().join('')
  let beat='wait',text='Выбери место'
  function play(b,t){beat=b;text=t}
  if(s<0)text='Выбери место'
  else if(!a.length) text='Кто здесь встретится?'
  else if(ending)text='История уже закончилась'
  else if(a.length===1)text=[
   ['Тарпея ждёт гостя','Таций любуется золотом','Страж осматривает берег'],
   ['У Тарпеи ключ','Ворота заперты','Страж на посту'],
   ['Кто ей должен?','Кому платить?','Некого судить'],
   ['Тарпея ищет стража','Таций крадётся мимо','Страж ждёт нарушителя']
  ][s][a[0]]
  else if(pair==='02'){
   if(s===3){warned=true;play('warn','Страж предупреждён')}
   else play('refuse',s===1?'Страж не даст открыть ворота':'Тарпея прячет ключ')
  }else if(pair==='12'){
   if(!armed)play('refuse','Страж уже забрал щит')
   else if(s===3 && (inside||warned)){armed=false;play('take','Страж забрал щит')}
   else if(s===3)play('refuse','За стеной Тация не достать')
   else play('refuse',s===1?'Страж преградил путь':'Таций не доверяет стражу')
  }else if(s===0){
   if(pact)play('refuse','Слово уже дано')
   else{pact=true;play('promise','«Всё, что на левой руке»')}
  }else if(s===1){
   if(inside)play('refuse','Таций уже внутри')
   else if(pact){inside=true;play('open','Таций вошёл в крепость')}
   else play('locked','Тарпея хочет плату')
  }else if(s===2){
   if(!inside)play('locked',pact?'Сначала впусти меня!':'Мы не договаривались')
   else{ending=armed?'shields':'gold';play(ending,armed?'Он сдержал слово…':'Тарпея получила золото!')}
  }else play('refuse','Тсс! Стража услышит')
  return {beat,text,before,armed,pact,inside,ending,warned}
 })
}
if(typeof module!=='undefined')module.exports=story

// The remaining actions follow from the state, independent of the order of the cast.
function outstanding(state,goal){
 if(state.ending)return state.ending===goal?0:Infinity
 if(goal==='shields'&&!state.armed)return Infinity
 return Number(!state.pact)+Number(!state.inside)+Number(goal==='gold'&&state.armed)+1
}
function obstacle(frame,state){
 const pair=frame.a.slice().sort().join('')
 if(state.beat==='shields')return 'У Тация всё ещё был щит. Им он и расплатился.'
 if(state.beat==='warn')return 'Страж услышал Тарпею, но щит остался у Тация.'
 if(state.beat==='locked'){
  if(frame.s===1)return 'Тарпея не откроет ворота без обещания награды.'
  return state.pact?'Таций дал слово, но он ещё за стеной.':'Таций ничего не обещал. Ему пока не за что платить.'
 }
 if(pair==='02')return [
  'Страж не может обещать Тарпее чужое золото.',
  'Страж видит Тарпею и не даёт ей повернуть ключ.',
  'Страж ничего не должен Тарпее. Кто обещал ей награду?'
 ][frame.s]
 if(pair==='12'){
  if(!state.before)return 'Щит уже у стража. Тацию больше нечего сдавать.'
  return ['Таций прячет золото от стража. Они не заключат сделку.',
    'Страж перекрыл вход. Ключ у другого героя.',
    'Таций не обещал стражу награду.',
    'Страж внутри, а Таций ещё за воротами. Они не встретились.'][frame.s]
 }
 return ['Условия уже согласованы. Второй торг только отнимает время.',
  'Таций уже в крепости. Открывать ворота второй раз незачем.',
  'Плата уже вручена.',
  'Тарпея и Таций прячутся от дозора. Страж никого не проверил.'][frame.s]
}
function feedback(board,states,goal){
 const check=typeof module==='undefined'?evaluateFrames:require('../shared/feedback')
 return check(board,states,goal,outstanding,obstacle)
}
function clue(prev,goal,depth){
 const options=!prev.pact?
 ['Почему Тарпея рискнёт открыть ворота?','За вход в крепость она хочет золото царя.','Сделка · Тарпея и Таций']:
 !prev.inside?['Теперь Таций ждёт своей части сделки.','Ключ от крепости у Тарпеи.','Ворота · Тарпея и Таций']:
 goal==='gold'&&prev.armed?
 ['Чем ещё, кроме золота, Таций может заплатить?','Кто в крепости вправе отобрать у него щит?','Дозор · Страж и Таций']:
 ['Кто теперь должен сдержать слово?','Сведи тех, кто заключил сделку, когда придёт время платить.','Расплата · Тарпея и Таций']
 return options[Math.min(2,depth)]
}
if(typeof module!=='undefined')Object.assign(module.exports,{feedback,clue})
