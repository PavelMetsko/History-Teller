// Render a strip of completed panels using the mobile game's 520-unit viewport.
const fs=require('fs'),run=require('child_process').execFileSync
const [dir,from,to]=process.argv.slice(2)
for(let n=+from;n<=+to;n++){
 const frames=JSON.parse(fs.readFileSync('Content/films/rr_'+n+'.json'))
 const ids=[],commands=[]
 const out=(...v)=>commands.push(v.join(' '))
 function sprite(name,x,y,H,bg=false){
  const file=dir+'/'+name+'.png'
  if(!fs.existsSync(file))run('dwebp',['-quiet','Content/art/'+name+'.webp','-o',file])
  if(!ids.includes(file))ids.push(file)
  const data=fs.readFileSync(file),w=data.readUInt32BE(16),h=data.readUInt32BE(20)
  const width=H*w/h
  out('I',ids.indexOf(file),0,0,w,h,bg?(640-width)/2:x-width/2,y-H,width,H)
 }
 for(let i=0;i<3;i++){
  out('T',2)
  sprite('scene_rr_k'+n+'_s'+i,320,360,360,true)
  const clip=frames['rr_k'+n+'_win'+i]
  for(const pose of clip[clip.length-1][0])sprite(...pose)
  out('X')
 }
 const raw=run(dir+'/render',ids,{input:commands.join('\n')+'\n',maxBuffer:12000000})
 fs.writeFileSync(dir+'/'+n+'.raw',raw)
}
