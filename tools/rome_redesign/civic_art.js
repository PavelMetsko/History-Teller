const fs=require('fs'),run=require('child_process').execFileSync
function atlas(id){return 'generated_images/'+fs.readdirSync('generated_images').find(p=>p.startsWith('exec-'+id))}
function cut(file,name,x,y,r,b){
 x&=~1;y&=~1
 run('cwebp',['-quiet','-q','94','-crop',x,y,r-x,b-y,file,'-o','Content/art/rr_k_'+name+'.webp'].map(String))
}
const sheets=["caeb822c","e1139461","5ba4fbce","dbcfe38a","241ad807","12e7afc8","22ca0f07","0c9fa038","b60a8a7a","bcddae74"]
sheets.forEach((id,i)=>{
 const file=atlas(id),buf=fs.readFileSync(file),W=buf.readUInt32BE(16),H=buf.readUInt32BE(20)
 console.log(i,W,H)
 const k=i<3?4:3
 const pixels=i>=8?null:run('ffmpeg',['-loglevel','error','-i',file,'-vf','alphaextract','-f','rawvideo','-'],{maxBuffer:3000000})
 function border(j,size,start,end,vert){
  if(!j||j===k)return j?size:0
  let best=1e6,v=Math.round(j*size/k),a=v
  if(!pixels)return v
  for(let b=v-30;b<=v+30;b++){
   let c=Math.abs(b-v)*.18
   for(let q=start;q<end;q++)if(pixels[vert?q*W+b:b*W+q]>120)c++
   if(c<best){best=c;a=b}
  }
  return a
 }
 for(let r=0;r<k;r++)for(let c=0;c<k;c++){
  const y=border(r,H,0,W,false),b=border(r+1,H,0,W,false)
  const x=border(c,W,y,b,true),e=border(c+1,W,y,b,true),n=r*k+c
  if(!pixels){cut(file,'bg'+(45+9*(i-8)+n),x+6,y+6,e-6,b-6);continue}
  let l=W,t=H,R=0,B=0
  for(let u=x+2;u<e-2;u++)for(let v=y+2;v<b-2;v++)if(pixels[v*W+u]>170){
   l=Math.min(l,u);R=Math.max(R,u);t=Math.min(t,v);B=Math.max(B,v)
  }
  if(l>R)throw Error(id)
  cut(file,i<3?'s'+(80+16*i+n):'p'+(90+9*(i-3)+n),Math.max(x+2,l-2),Math.max(y+2,t-2),Math.min(e-1,R+3),Math.min(b-1,B+3))
 }
})
