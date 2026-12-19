function story(frames){
 let gift=false,split=false,won=false,ending=''
 return frames.map(({s,a})=>{
  const beforeGift=gift,beforeWin=won
  const battle=!a.includes(2),siblings=!a.includes(1)
  let beat='wait',text='',reason=''
  function stop(t,r,b='miss'){text=t;reason=r;beat=b}
  if(s<0)text='Выбери место'
  else if(a.length<2)text=a.length?'Кто ещё здесь?':'Добавь двоих'
  else if(ending)stop('История закончилась','Встречу оставь на конец.')
  else if(won&&!siblings)stop('Братьев больше нет','Куриации погибли. Кто ждёт победителя дома?')
  else if(s===3){
   if(split)stop('Бой уже начался','Плащ дарят до погони. Вернись к первому кадру.')
   else if(gift)stop('Плащ уже у жениха','Теперь пора выяснить, как одолеть троих.')
   else if(battle)stop('Станок пустует','Кто из героев соткал плащ?')
   else if(siblings)stop('Брат пришёл за плащом','Она ткала для жениха. Он из другого города.')
   else{gift=true;beat='gift';text='Плащ для жениха'}
  }else if(s===2){
   if(!siblings)stop('Ворота Рима','Здесь сестра встречает брата после боя.')
   else if(!won)stop('Без победы','Гораций вернулся слишком рано. Сначала ему нужно одолеть троих.')
   else{ending=gift?'grief':'home';beat=ending;text=gift?'Она узнала плащ':'Гораций дома'}
  }else if(!battle)stop('Сестра вне боя',s?'Кто сражается за два города? Сестра ждёт дома.':'Бежать должен тот, кого преследуют трое.')
  else if(s===0){
   if(split)stop('Снова бегут','Они уже растянулись. Пора развернуться и дать бой.')
   else{split=true;beat='run';text='Трое отстали друг от друга'}
  }else if(!split)stop('Трое на одного','Вместе они сильнее. Все трое ранены и бегут с разной скоростью.','lost')
  else{won=true;beat='duel';text='По одному!'}
  return {gift,split,won,ending,beforeGift,beforeWin,beat,text,reason}
 })
}
function outstanding(r,goal){
 if(r.reason||goal==='grief'&&r.split&&!r.gift||goal==='home'&&r.gift)return Infinity
 return Number(goal==='grief'&&!r.gift)+Number(!r.split)+Number(!r.won)+Number(!r.ending)
}
function obstacle(f,r){
 if(r.beat==='run'&&!r.gift)return 'Погоня началась. Но что сестра успела подарить до боя?'
 if(r.beat==='gift')return 'Для подарка пока нет кадра. Попробуй разделить троих.'
 return r.reason
}
function feedback(board,states,goal){
 const check=typeof module==='undefined'?evaluateFrames:require('../shared/feedback')
 return check(board,states,goal,outstanding,obstacle)
}
function clue(prev,goal,depth){
 const hints=goal==='grief'&&!prev.gift?
 ['Что сестра могла узнать издалека?','До боя она соткала плащ для одного из врагов.','Ткацкая · Сестра и Куриации']:
 !prev.split?['Как превратить один бой в три?','Раненые бегут с разной скоростью. Вымани их на дорогу.','Дорога · Гораций и Куриации']:
 !prev.won?['Один уже рядом. Где остальные?','Разворачивайся, пока они не догнали первого.','Поединок · Гораций и Куриации']:
 ['Кто первым увидит победителя?','Сестра ждёт брата у входа в город.','Ворота · Гораций и Сестра']
 return hints[Math.min(2,depth)]
}
if(typeof module!=='undefined')module.exports=Object.assign(story,{feedback,clue})
