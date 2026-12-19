const fs=require('fs'),run=require('child_process').execFileSync
function atlas(id){return 'generated_images/'+fs.readdirSync('generated_images').find(p=>p.startsWith('exec-'+id))}
function cut(file,name,x,y,r,b){
 x&=~1;y&=~1
 run('cwebp',['-quiet','-q','94','-crop',x,y,r-x,b-y,file,'-o','Content/art/rr_k_'+name+'.webp'].map(String))
}
const sheets=["0cab5ae7","855c57dc","86675f5d","758eec59","917e4cdc","11656620","a20006c9","bb293052","819340ab","3a27fad0","5b6e4271","b5631819","bd068cdb"]
sheets.forEach((id,i)=>{
 if(process.argv.length>2&&!process.argv.slice(2).includes(id))return
 const file=atlas(id),buf=fs.readFileSync(file),W=buf.readUInt32BE(16),H=buf.readUInt32BE(20)
 console.log(i,W,H)
 const k=i<4?4:3
 const pixels=i>=9?null:run('ffmpeg',['-loglevel','error','-i',file,'-vf','alphaextract','-f','rawvideo','-'],{maxBuffer:3000000})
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
  let x=border(c,W,y,b,true),e=border(c+1,W,y,b,true),n=r*k+c
  if(i===6&&r===2){if(!c)continue;x=c===1?0:596;e=c===1?596:W}
  if(!pixels){cut(file,'bg'+(i===9?[183,184,185,187,188,189,190,186,191][n]:i===11?[201,202,203,204,205,207,208,209,206][n]:183+9*(i-9)+n),x+6,y+6,e-6,b-6);continue}
  let l=W,t=H,R=0,B=0
  for(let u=x+2;u<e-2;u++)for(let v=y+2;v<b-2;v++)if(pixels[v*W+u]>170){
   l=Math.min(l,u);R=Math.max(R,u);t=Math.min(t,v);B=Math.max(B,v)
  }
  if(l>R)throw Error(id)
  // Suppress translucent matte bleed and discard disconnected specks from adjacent cells.
  const name=i<4?'s'+(336+16*i+n):'p'+(387+9*(i-4)+n)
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
fs.copyFileSync('Content/art/rr_k_p410.webp','Content/art/rr_k_p411.webp')
