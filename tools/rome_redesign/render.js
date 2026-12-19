const fs=require('fs'),vm=require('vm'),dir='prototype/horatii/'
const out=(...v)=>lines.push(v.join(' '));let lines=[]
const ctx={setTransform(k){out('T',k)},save(){out('S')},restore(){out('R')},rotate(a){out('r',a)},scale(x,y){out('s',x,y)},translate(x,y){out('t',x,y)},beginPath(){out('B')},moveTo(x,y){out('M',x,y)},lineTo(x,y){out('L',x,y)},ellipse(x,y,r,h){out('E',x,y,r,h)},quadraticCurveTo(...v){out('Q',...v)},closePath(){out('Z')},fill(p){if(p)this.path(p);out('F',this.fillStyle.slice(1))},stroke(p){out('D',this.strokeStyle.slice(1),this.lineWidth)},fillRect(x,y,w,h){out('B');out('A',x,y,w,h);this.fill()},fillText(t,x,y){out('P',x,y,t)},clip(){out('C')},drawImage(img,...v){out('I',img.src,...v)},path(p){out('B');let tokens=p.d.match(/[MLQZ]|-?[0-9]+/g);while(tokens.length){let k=tokens.shift();out(k,...tokens.splice(0,k=='Q'?4:k=='Z'?0:2))}}}
const sandbox={tiber:require('./tiber.json'),Image:class{width=1536;decode(){return new Promise(()=>{})}},matchMedia:()=>({matches:false}),document:{getElementById:()=>({}),addEventListener(){}},Path2D:class{constructor(d){this.d=d}},files:{back:0,faces:1,bodies:2,cloth:3,keys:4,between:5},canvas:{width:1280,getContext:()=>ctx},out,flush(){process.stdout.write(lines.join('\n')+'\n');lines=[]}}
const read=p=>fs.readFileSync('prototype/'+p,'utf8')
let oath=read('oath/stage.js'),h=read('horatii/stage.js')
const support=read('shared/drawing.js')+h.slice(0,h.indexOf('const episode'))+h.slice(h.indexOf('function face'),h.indexOf('function render'))+
read('horatii/cinema.js').split('episode.assets')[0]+read('horatii/cinema.js').split('episode.film=playFilm')[1].split('function slash')[0]+
oath.slice(oath.indexOf('function face'),oath.indexOf('function bubble')).replaceAll('face(','otherFace(').replace('drawImage(faces','drawImage({src:7}').replace(/const sat=.*\n/,'')
const tools=fs.readFileSync(__dirname+'/alba.js','utf8')+read('rome10/ru.js')+fs.readFileSync(__dirname+'/paint.js','utf8')
let film=read('rome10/film.js').replace('const clamp=x=>Math.min(1,Math.max(0,x)),mix','const mix').replace('1.5,0,0,1.5','2,0,0,2')
film=film.slice(0,film.indexOf(' function cape'))+`
 function cape(x,y,z=1){cloak(x,y,0,z)}
 function person(k,x,dir=1,size=1,y=342,rot=0,run=0,mantle=false){
 if(!k)return
 begin(x,y,rot,size)
 role(k,0,0,dir,t*4.8,run,mantle,(action==='grief'&&k==='d'&&t>.37)||(action==='strike'&&k==='r')||(action==='shields'&&k==='a'&&t>.35)||action==='argue'||action==='clash',action)
 end()}
 landscape(place,t)
`+film.slice(film.indexOf(' const A='))
sandbox.document.querySelector=()=>sandbox.canvas
sandbox.arg=process.argv[2]
vm.runInNewContext(support+'\n'+tools+'\n'+film+'\nrunAll()',sandbox)
