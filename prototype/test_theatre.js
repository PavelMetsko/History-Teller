const fs = require('fs'), vm = require('vm'), assert = require('assert');
const code = fs.readFileSync(__dirname+'/../dist/theatre/HistoryTeller.html','utf8').split('<script>')[1].split('</script>')[0];
let saved;
const root={innerHTML:'',addEventListener(){},querySelector(){return {}}};
const context = {assert,structuredClone,document:{getElementById:()=>root},localStorage:{getItem:()=>saved,setItem:(k,v)=>saved=v},setTimeout:f=>f()};
vm.runInNewContext(code+`
for(let j=0;j<5;j++){
 start(j);pick('scene_'+levels[j].scenes[0]);apply(0);undo();assert(!panels[0].sceneId);
 const l=levels[j];
 for(const [i,p] of l.solution.entries()){
   pick('scene_'+p.scene);apply(i);
   for(const c of p.characters){pick('char_'+c);apply(i)}
 }
 assert(locked,l.id);
 assert(host.innerHTML.includes(l.text_fact));
 assert(!host.innerHTML.includes('undefined'));
 assert.equal(points,150*(1+j)+(j===4?game.bonus:0));
}
let before=points;start(4);hint();hint();hint();assert(locked);assert.equal(before,points);book();
assert(!host.innerHTML.includes('undefined'));
`,context);
assert.equal(JSON.parse(saved).done.filter(Boolean).length,5);
console.log('5 solutions, undo, hint, bonus, replay, album, saved state OK');
