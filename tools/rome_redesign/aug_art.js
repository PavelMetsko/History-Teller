const fs=require('fs'),run=require('child_process').execFileSync
function atlas(id){return 'generated_images/'+fs.readdirSync('generated_images').find(p=>p.startsWith('exec-'+id))}
function cut(file,name,x,y,r,b){
 x&=~1;y&=~1
 run('cwebp',['-quiet','-q','94','-crop',x,y,r-x,b-y,file,'-o','Content/art/rr_k_'+name+'.webp'].map(String))
}
const sheets=['f5b2417f','ed684af0','26d2ddbb','6fc14a36','0516587f']
sheets.forEach((id,i)=>{
 if(process.argv.length>2&&!process.argv.slice(2).includes(id))return
 const file=atlas(id),buf=fs.readFileSync(file),W=buf.readUInt32BE(16),H=buf.readUInt32BE(20)
 console.log(i,W,H)
 const k=i<1?4:3
 const pixels=i>=3?null:run('ffmpeg',['-loglevel','error','-i',file,'-vf','alphaextract','-f','rawvideo','-'],{maxBuffer:3000000})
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
  if(!pixels){
   // The middle row has four illustrations. The will and the pyre are separate.
   if(i===3&&r===1){
    const edges=[0,432,838,1250,W]
    if(c===0)for(let j=0;j<4;j++)cut(file,'bg'+(149+j),edges[j]+6,y+26,edges[j+1]-6,b-26)
   }else if(i===3&&r===2){
    if(c!==1)cut(file,'bg'+(c===0?153:154),x+6,y+6,e-6,b-6)
   }else cut(file,'bg'+(i===3?146+n:155+n),x+6,y+6,e-6,b-6)
   continue
  }
  let l=W,t=H,R=0,B=0
  for(let u=x+2;u<e-2;u++)for(let v=y+2;v<b-2;v++)if(pixels[v*W+u]>170){
   l=Math.min(l,u);R=Math.max(R,u);t=Math.min(t,v);B=Math.max(B,v)
  }
  if(l>R)throw Error(id)
  // Suppress translucent matte bleed and discard disconnected specks from adjacent cells.
  const name=i<1?'s'+(288+16*i+n):'p'+(342+9*(i-1)+n)
  const w=e-x,h=b-y
  const pix=Buffer.alloc(w*h), seen=new Set()
  for(let v=0;v<h;v++)for(let u=0;u<w;u++){
   const alpha=pixels[(y+v)*W+x+u]
   pix[v*w+u]=Math.min(255,Math.max(0,(alpha-172)*3.2))
  }
  for(let q=0;q<pix.length;q++)if(pix[q]&&!seen.has(q)){
   const island=[q];seen.add(q)
   for(let j=0;j<island.length;j++){
    const a=island[j]
    for(const z of [a-1,a+1,a-w,a+w])if(pix[z]&&!seen.has(z)){island.push(z);seen.add(z)}
   }
   if(island.length<110)for(const z of island)pix[z]=0
  }
  l=w;t=h;R=B=0
  for(let v=0;v<h;v++)for(let u=0;u<w;u++)if(pix[v*w+u]){
   l=Math.min(l,u);R=Math.max(R,u);t=Math.min(t,v);B=Math.max(B,v)
  }
  const png=run('ffmpeg',['-loglevel','error','-i',file,'-f','rawvideo','-pix_fmt','gray','-s',w+'x'+h,'-i','-','-filter_complex','[0:v]format=rgba,crop='+[w,h,x,y].join(':')+'[rgb];[rgb][1:v]alphamerge,crop='+[R-l+1,B-t+1,l,t].join(':')+',pad=iw+8:ih+8:4:4:color=black@0','-frames:v','1','-c:v','png','-f','image2pipe','-'],{input:pix})
  run('cwebp',['-quiet','-q','94','-o','Content/art/rr_k_'+name+'.webp','--','-'],{input:png})
 }
})
