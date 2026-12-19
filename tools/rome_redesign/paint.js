const terrain={hill:0,wall:1,gate:2,road:3,court:4,show:5,camp:6,gold:7,pass:8,war:9,line:10,hall:11,temple:12,arena:13,loom:14,alba:15,home:2,rome:4}
function landscape(k,t){
 if(k==='trial'){albaBack(2,t);return}
 const n=terrain[k],z=t*10
 c.drawImage({src:6},Math.round((n%4)*313.5)+5,Math.round(Math.floor(n/4)*313.5)+67+t*15,303,190,-z,-z*.56,640+2*z,360+1.12*z)
}
function role(k,x,y,d,time,run,mantle,alt,action){
 const id='hcd'.indexOf(k)
 if(run&&id>=0&&id<2){sprint(id,x,y,.91,time,d,mantle);return}
 if(id>=0){actor(id,x,y,.94,d,time,{alt,cape:mantle,swing:action==='duels'?Math.max(0,Math.sin(time*4)):0});return}
 const idx='abtngu'.includes(k)?({a:0,b:0,t:1,n:2,g:1,u:2})[k]:-1
 if(idx>=0){
 puppet(idx,x,y,d,alt,action==='glint'?.69:.17+.12*Math.sin(time*4),0,run?Math.sin(time*13):0,k==='g'?'shield':k==='a'&&action==='open'?'key':'',time,.99)
 return}
 const who={r:0,e:1,p:0,w:1,s:2,m:1}[k]
 actor(who,x,y,.95,d,time,{run,alt,cape:k==='e'})
 if(k==='r'){begin(x,y-246,0,d);path('M-42 5L-52 -21L-17 -8L0 -32L17 -8L52 -21L42 5Z','#ffbf23','#802c16',3);end()}
}
function runAll(){
 c=canvas.getContext('2d');faces.src=1;backdrop.src=0
 if(arg==='json'){out(JSON.stringify({levels,places,cast}));flush();return}
 if(arg==='0'){playAlba();return}
 if(arg==='art'){
 for(let k in cast){c.setTransform(2);role(k,180,339,1,0,0,false,false,'');out('X');flush()}
 for(let k in places){c.setTransform(2);landscape(k,0);out('X');flush()}
 return}
 for(let f of levels[+arg].slice(7))for(let j=0;j<120;j++){draw(f,j/119);out('X');flush()}
}
