const assert=require('node:assert/strict'),story=require('./story')
const frames=Array.from({length:4},(_,s)=>[[0,1],[0,2],[1,2]].map(a=>({s,a}))).flat()
const answer=[frames[11],frames[0],frames[3],frames[7]]
const gap={s:-1,a:[]}
for(const [goal,seq] of [['home',answer.slice(1)],['grief',answer]]){
 const check=b=>story.feedback(b,story(b),goal)
 function visit(b){
  if(b.length!==seq.length){for(const f of frames)visit([...b,f]);return}
  const bad=b.findIndex((f,i)=>f!==seq[i]),result=check(b)
  assert.equal(result.index,bad)
  assert.equal(result.kind,bad<0?'done':'error')
  assert.ok(result.message)
 }
 visit([])
 assert.equal(check(seq.map(f=>({...f,a:f.a.slice().reverse()}))).kind,'done')
 for(let i=0;i<seq.length;i++){
  const incomplete=seq.slice();incomplete[i]=gap
  assert.equal(check(incomplete).index,i)
  assert.equal(check(incomplete).kind,'waiting')
  for(let j=0;j<3;j++)assert.ok(story.clue(story(seq)[i-1]||{},goal,j))
 }
}
console.log('PASS 22464 boards, first error, reversed actors, gaps and hints')

// Exercise the actual player, including the unlock, hint buttons and edits.
const fs=require('node:fs'),vm=require('node:vm')
const noop=()=>{},ctx=new Proxy({},{get:(o,k)=>o[k]||noop})
function element(){
 const parts={}
 return {children:[],dataset:{},classList:{toggle:noop,remove:noop},setAttribute:noop,
  querySelector:k=>parts[k]??=element(),getContext:()=>ctx,showModal:noop,close:noop}
}
const els={},framesEl=els.frames=element()
Object.defineProperty(framesEl,'innerHTML',{set(v){this.children=Array.from(v.matchAll(/<article /g),element)}})
let timer
const sandbox={document:{getElementById:k=>els[k]??=element(),addEventListener:noop,querySelectorAll:()=>[]},
 Image:class{decode(){return new Promise(noop)}},Path2D:class{},matchMedia:()=>({matches:false}),
 files:{},assert,structuredClone,performance,requestAnimationFrame:noop,setTimeout:f=>timer=f,finishTimer:()=>timer(),answer}
const script=['../shared/feedback','story','../shared/drawing','stage','cinema','../shared/player'].map(n=>fs.readFileSync(__dirname+'/'+n+'.js','utf8')).join('\n')
vm.runInNewContext(script+`
start(0)
assert.match($('tip').textContent,/Дорога/)
tap(0);assert.match($('tip').textContent,/Гораций/)
tap(4);assert.match($('tip').textContent,/Куриации/)
tap(5);assert.equal(focusFrame,1)
tap(1);tap(4);tap(6)
assert.equal(notice.kind,'error')
assert.match($('tip').textContent,/Сестра/)
for(let j=0;j<3;j++)$('help').onclick()
assert.equal($('help').textContent,'Собрать кадр')
$('help').onclick();assert.equal(focusFrame,2)
$('back').onclick();assert.equal(focusFrame,1)
tap(6);tap(5);tap(2);tap(4);tap(6)
assert.ok(won)
start(1)
for(let i=0;i<4;i++){
 assert.equal(focusFrame,i)
 for(let j=0;j<4;j++)$('help').onclick()
}
assert.ok(won)
start(0)
function put(i,f){drop(i,f.s);for(let id of f.a)drop(i,4+id);loop()}
put(0,answer[2]);assert.equal(notice.kind,'error')
for(let j=0;j<3;j++)$('help').onclick()
assert.match($('tip').textContent,/Дорога/)
drop(0,0)
$('frames').children[0].querySelector('canvas').onclick({offsetX:310,target:{clientWidth:400}})
assert.equal(board[0].a[0],1)
$('back').onclick()
put(1,answer[2]);put(2,answer[3]);assert.ok(won);finishTimer()
$('skip').onclick();$('replay').onclick();$('skip').onclick()
$('more').onclick();assert.equal(mode,1)
answer.forEach((f,i)=>put(i,f));assert.ok(won);finishTimer()
$('skip').onclick()
for(const full of [true,false]){
 for(let i=0;i<(full?660:420);i++)film($('movie'),i/60,full)
}
assert.match($('card').innerHTML,/соткала/)
`,sandbox)
console.log('PASS player interaction smoke test')
