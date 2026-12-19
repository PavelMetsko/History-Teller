const assert=require('node:assert/strict'),story=require('./story'),fs=require('fs'),vm=require('vm')
const meet=(s,a=[0,1])=>({s,a}),fight=[meet(0),meet(1),meet(2)],save=[meet(0),meet(1),meet(3,[1,2]),meet(2)]
assert.equal(story(fight).at(-1).ending,'shields')
assert.equal(story(save).at(-1).ending,'gold')
assert.equal(story([meet(1),meet(0),meet(2)]).at(-1).ending,'')
assert.equal(story([meet(0),meet(1),meet(3,[0,2]),meet(2)]).at(-1).ending,'shields')
const meetings=[0,1,2,3].flatMap(s=>[[0,1],[0,2],[1,2]].map(a=>meet(s,a)))
function count(n,ending,path=[]){
 if(path.length<n)return meetings.reduce((acc,m)=>acc+count(n,ending,path.concat(m)),0)
 const r=story(path)
 const feedback=story.feedback(path,r,ending)
 const winning=ending==='gold'?save:fight
 const first=path.findIndex((f,i)=>f.s!==winning[i].s||f.a.join()!==winning[i].a.join())
 assert.equal(feedback.index,first)
 assert.ok(feedback.message)
 assert.equal(feedback.kind==='done',r.at(-1).ending===ending)
 if(first>=0){
  assert.equal(feedback.marks[first],'error')
  assert.ok(feedback.marks.slice(first+1).every(x=>x==='pending'))
  assert.ok(feedback.marks.slice(0,first).every(x=>x==='good'))
 }
 if(r.at(-1).ending!==ending)return 0
 assert.equal(r.at(-2).ending,'')
 return 1
}
assert.equal(count(3,'shields'),1)
assert.equal(count(4,'gold'),1)
const stub=()=>{},ctx=new Proxy({},{get:(target,key)=>target[key]||stub})
const sandbox={Image:class{width=1536;decode(){return new Promise(stub)}},matchMedia:()=>({matches:false}),document:{getElementById:()=>({}),addEventListener:stub},Path2D:class{},files:{},canvas:{width:654,height:654,getContext:()=>ctx},cases:[fight,save,[meet(1),meet(3,[0,2]),meet(3,[2,1])],meetings,[meet(-1,[]),meet(2,[]),meet(1,[0])]]}
vm.runInNewContext(fs.readFileSync(__dirname+'/story.js','utf8')+'\n'+fs.readFileSync(__dirname+'/../shared/drawing.js','utf8')+'\n'+fs.readFileSync(__dirname+'/stage.js','utf8')+
'\nfor(let f of cases){story(f).forEach((s,i)=>{for(let frame=0;frame<60;frame++)render(canvas,f[i],s,frame/30,frame/30)})}',sandbox)
console.log("PASS 22,464 sequences, one solution per goal, mock drawing pass")

const gap=[save[0],{s:1,a:[0]},save[2],save[3]]
assert.deepEqual(story.feedback(gap,story(gap),'gold').marks,['good','waiting','pending','pending'])
const warning=[save[0],save[1],meet(3,[0,2]),save[3]]
assert.match(story.feedback(warning,story(warning),'gold').message,/щит остался/)
assert.equal(story.feedback(save.map(f=>({...f,a:f.a.slice().reverse()})),story(save),'gold').kind,'done')
console.log('PASS first blocker, deferred frames, reversed roles, wrong guard meeting')
