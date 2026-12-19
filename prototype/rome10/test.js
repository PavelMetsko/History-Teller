const assert=require('node:assert/strict'),fs=require('fs'),vm=require('vm')
const page=fs.readFileSync(__dirname+'/../../dist/rome10/Rome10.html','utf8')
const script=page.split('<script>')[1].split('</script>')[0]
const ctx=new Proxy({drawImage(img){assert(img.src.startsWith('data:image/webp'))}},{get:(o,k)=>o[k]||(()=>{})})
let next
const nodes={}
const sandbox={assert,console,Image:class{decode(){return Promise.resolve()}},document:{querySelector(k){return nodes[k]??={getContext:()=>ctx}},addEventListener(){}},window:{scrollTo(){}},localStorage:{romeSilent:'1'},requestAnimationFrame:f=>next=f,cancelAnimationFrame:()=>next=null,step:t=>next(t)}
vm.runInNewContext(script+'\n'+`;(async()=>{
 await Promise.resolve()
 for(let n=0;n<10;n++){
 start(n)
 puzzle()
 for(let z=0;z<3;z++){
 const f=L[7+z]
 assert(main.innerHTML.includes("'"+f[0]+"',this)"))
 assert(main.innerHTML.includes("'"+f[1]+"',this)"))
 picks=[f[0]==='hill'?'gate':'hill',f[1]==='r'?'e':'r'];check();assert.equal(j,z)
 hint()
 for(let x of [1,0])pick(x,f[x],{parentNode:{children:[]}})
 check()
 }
 assert(playing)
 pauseFilm({});step(1);pauseFilm({})
 for(let ms=16;playing&&ms<36000;ms+=32)step(ms)
 assert(!playing);assert.equal(done,n+1);assert.equal(localStorage.rome10,n+1)
 assert(main.innerHTML.includes(L[5]))
 film();step(1);result();menu()
 }
 console.log('10/10 stories, 30 shots, incorrect choices, hints, playback, pause, replay, progress OK')
})()`,sandbox)
