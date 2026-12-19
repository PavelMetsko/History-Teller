const fs=require('fs'),{execFileSync:run}=require('child_process')
const files=['f32efaec','8478333b','1eb59b76','2ea8143a','55f1a767'].map(id=>'generated_images/'+fs.readdirSync('generated_images').find(p=>p.startsWith('exec-'+id)))
const rect={}
function crop(name,src,x,y,w,h){
 run('cwebp',['-quiet','-q','95','-crop',x,y,w,h,files[src],'-o','Content/art/'+name+'.webp'].map(String))
}
for(let s=0;s<3;s++){
 const alpha=run('ffmpeg',['-loglevel','error','-i',files[s],'-vf','alphaextract','-f','rawvideo','-'],{maxBuffer:3000000})
 for(let i=0;i<9;i++){
  const x=i%3*418,y=Math.floor(i/3)*418,b=s===1?1:6
  let left=418,top=418,right=0,base=0
  for(let u=b;u<418-b;u++)for(let v=b;v<418-b;v++)if(alpha[(y+v)*1254+x+u]>115){
   left=Math.min(left,u);right=Math.max(right,u);top=Math.min(top,v);base=Math.max(base,v)
  }
  left=Math.max(b,left-3)&~1;top=Math.max(b,top-3)&~1
  const name='rr_found_'+'rbp'[s]+i
  rect[name]=[s,x+left,y+top,Math.min(418-b,right+4)-left,Math.min(418-b,base+4)-top]
 }
}
rect.rr_found_stone=[4,16,150,2140,450]
for(const [name,r] of Object.entries(rect))crop(name,...r)
for(const [id,n] of Object.entries({hill:0,build:1,wall:3,gate:2}))crop('scene_rr_found_'+id,3,n%2*836+6,Math.floor(n/2)*470+6,824,458)
for(const [id,k] of [['r','r0'],['e','b0']])fs.copyFileSync('Content/art/rr_found_'+k+'.webp','Content/art/char_rr_found_'+id+'.webp')
fs.writeFileSync(__dirname+'/found-rect.json',JSON.stringify(rect,null,1))
