const fs=require('fs'),run=require('child_process').execFileSync
function atlas(id){return 'generated_images/'+fs.readdirSync('generated_images').find(p=>p.startsWith('exec-'+id))}
function cut(file,name,x,y,r,b){
 x&=~1;y&=~1
 run('cwebp',['-quiet','-q','94','-crop',x,y,r-x,b-y,file,'-o','Content/art/rr_k_'+name+'.webp'].map(String))
}
for(const [i,id] of ['ed4faf95','02b80ef5'].entries())for(let j=0;j<9;j++){
 const x=Math.round(j%3*1672/3)+5,y=Math.round(Math.floor(j/3)*941/3)+5
 cut(atlas(id),'bg'+(27+i*9+j),x,y,x+546,y+302)
}
// Atlas cuts include padding for antialiased edges. The row heights vary by sheet.
const grids=[
 ['9b5e1b61',null,[0,426,834,1254],[[0,398,836,1254],[0,385,841,1254],[0,395,816,1254]]],
 ['d6a0db20',null,[0,424,835,1254],[[0,410,830,1254],[0,396,838,1254],[0,410,836,1254]]],
 ['4eeb8152',null,[0,418,823,1254],[[0,398,818,1254],[0,406,828,1254],[0,388,820,1254]]],
 ['62ee8577',null,[0,426,826,1254],[[0,417,818,1254],[0,420,820,1254],[0,407,815,1254]]],
 ['e1be0064',[0,320,614,932,1254],[0,339,674,965,1254]],
 ['0ad8835e',[0,315,628,939,1254],[0,344,684,1030,1254]]]
for(const [i,[id,xs,ys,rows]] of grids.entries()){
 const file=atlas(id),pixels=run('ffmpeg',['-loglevel','error','-i',file,'-vf','alphaextract','-f','rawvideo','-'],{maxBuffer:2000000})
 const count=ys.length-1
 for(let row=0;row<count;row++)for(let col=0;col<count;col++){
  const x=rows?rows[row]:xs
  let l=1254,t=l,r=0,b=0
  for(let u=x[col];u<x[col+1];u++)for(let v=ys[row];v<ys[row+1];v++){
   if(pixels[v*1254+u]<130)continue
   l=Math.min(l,u);r=Math.max(r,u);t=Math.min(t,v);b=Math.max(b,v)
  }
  if(l>r||pixels[ys[row]*1254+x[col]]>240)throw Error(id+' check alpha '+row+' '+col)
  const n=row*count+col
  cut(file,i<4?'p'+(54+9*i+n):'s'+(48+16*(i-4)+n),Math.max(x[col],l-3),Math.max(ys[row],t-3),Math.min(x[col+1],r+4),Math.min(ys[row+1],b+4))
 }
}
