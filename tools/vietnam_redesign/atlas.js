// Import the painted grids as transparent, foot-anchored game sprites.
// Split along minimum-alpha gutters, not through stray feathers and swords.
const fs=require('fs'),run=require('child_process').execFileSync
const input=fs.readFileSync(__dirname+'/atlas.list','utf8').trim().split('\n')
const encode=(args,data)=>run('cwebp',['-quiet','-q','93',...args],{input:data})
for(const line of input) {
 let [key,base]=line.trim().split(/\s+/),file='generated_images/'+base
 const bg=key[0]==='b',k=bg?3:4,offset=+key.slice(1)*k*k
 // These sheets contain a leading scenic establishing view. The directors'
 // IDs stay stable even when the painter changes the order in a sheet.
 const layout={b0:[3,0,1,2,6,4,5,7,8],b1:[17,9,10,11,12,13,14,16,15],b4:[44,36,37,38,39,40,41,42,43]}
 const name=n=>'Content/art/vnr_'+(bg?'bg':'a')+(layout[key]?.[n]??(offset+n))+'.webp'
 if(process.argv.length>2?!process.argv.slice(2).includes(key):fs.existsSync(name(k*k-1)))continue
 const hdr=fs.readFileSync(file),W=hdr.readUInt32BE(16),H=hdr.readUInt32BE(20)
 console.log(key,W,H)
 if(bg){
   for(let j=0;j<9;j++){
    const x=Math.floor(j%3*W/3+9)&~1,y=Math.floor(Math.floor(j/3)*H/3+9)&~1
    encode(['-crop',x,y,Math.floor(W/3)-18,Math.floor(H/3)-18,file,'-o',name(j)].map(String))
   }
   continue
 }
 const raw=run('ffmpeg',['-v','error','-i',file,'-f','rawvideo','-pix_fmt','rgba','-'],{maxBuffer:W*H*5})
 function split(j,size,a,b,vertical){
   if(!j||j===k)return j?size:0
   let mid=Math.round(j*size/k),best=Infinity,g=mid
   for(let i=mid-36;i<=mid+36;i++){
    let cost=Math.abs(i-mid)*.38
    for(let s=a;s<b;s++)if(raw[(vertical?s*W+i:i*W+s)*4+3]>160)cost++
    if(cost<best){best=cost;g=i}
   }
   return g
 }
 for(let n=0;n<16;n++){
  let row=n>>2,col=n%4
  const top=split(row,H,0,W,false),bottom=split(row+1,H,0,W,false)
  const left=split(col,W,top,bottom,true),right=split(col+1,W,top,bottom,true)
  const w=right-left,h=bottom-top,A=new Uint8Array(w*h),used=new Uint8Array(w*h)
  for(let y=1;y<h-1;y++)for(let x=1;x<w-1;x++)
    A[x+y*w]=Math.min(255,Math.max(0,(raw[4*((top+y)*W+x+left)+3]-110)*2.65))
  let groups=[]
  for(let q=0;q<A.length;q++)if(A[q]&&!used[q]){
   let pts=[q];used[q]=1
   for(let j=0;j<pts.length;j++){
    let z=pts[j]
    for(let a of [z+1,z-1,z+w,z-w])if(A[a]&&!used[a]){used[a]=1;pts.push(a)}
   }
   groups.push(pts)
  }
  groups.sort((a,b)=>b.length-a.length)
  // Separate links of the chain and the stakes are intentional islands.
  const main=[350,367].includes(offset+n)?groups.filter(a=>a.length>1800).flat():groups[0]
  if(!main||main.length<w*h*.035)throw Error('Empty sprite '+key+' '+n)
  let x0=w,x1=0,y0=h,y1=0
  for(let z of main){x0=Math.min(x0,z%w);x1=Math.max(x1,z%w);y0=Math.min(y0,Math.floor(z/w));y1=Math.max(y1,Math.floor(z/w))}
  const width=x1-x0+9,height=y1-y0+9
  const buf=Buffer.alloc(width*height*4)
  for(let z of main){
    let x=z%w,y=Math.floor(z/w),i=4*((top+y)*W+left+x),j=4*((y-y0+4)*width+x-x0+4)
    raw.copy(buf,j,i,i+3);buf[j+3]=A[z]
  }
  const png=run('ffmpeg',['-v','error','-f','rawvideo','-pix_fmt','rgba','-s',width+'x'+height,'-i','-','-frames:v','1','-c:v','png','-f','image2pipe','-'],{input:buf,maxBuffer:3000000})
  encode(['-o',name(n),'--','-'],png)
  if(main.length>w*h*.9||height<h*.48||width/height>1.3)console.warn('review',offset+n,width,height)
 }
}
