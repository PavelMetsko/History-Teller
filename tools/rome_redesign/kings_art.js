const fs=require('fs'),run=require('child_process').execFileSync
function atlas(id){return 'generated_images/'+fs.readdirSync('generated_images').find(p=>p.startsWith('exec-'+id))}
function cut(file,name,x,y,r,b){
 x&=~1;y&=~1
 run('cwebp',['-quiet','-q','94','-crop',x,y,r-x,b-y,file,'-o','Content/art/rr_k_'+name+'.webp'].map(String))
}
for(const [i,id] of ['679a37d7','97a57602'].entries())for(let j=0;j<9;j++){
 const x=Math.round(j%3*1672/3)+5,y=Math.round(Math.floor(j/3)*941/3)+5
 cut(atlas(id),'bg'+(i*9+j),x,y,x+546,y+302)
}
const boxes=[
[[0,18,390,396],[424,58,835,396],[840,22,1254,404],[0,458,412,814],[414,468,838,812],[856,448,1254,834],[0,866,412,1240],[416,886,840,1240],[842,898,1254,1240]],
[[22,44,382,392],[400,44,804,392],[830,12,1238,388],[0,454,402,774],[404,470,820,774],[822,432,1254,772],[0,850,390,1246],[392,838,826,1246],[838,836,1246,1246]],
[[22,16,382,400],[414,34,826,396],[868,48,1200,402],[12,440,396,806],[404,450,826,812],[836,442,1240,810],[10,836,408,1244],[422,842,806,1246],[816,858,1240,1246]],
[[24,60,394,380],[410,46,800,380],[802,52,1244,382],[88,428,370,814],[428,442,798,814],[914,414,1164,816],[10,858,400,1244],[456,834,784,1244],[882,840,1184,1244]]]
for(const [i,id] of ['ff018f28','8e2316dd','18eb2787','3608817c'].entries())
 boxes[i].forEach((box,j)=>cut(atlas(id),'p'+(9*i+j),...box))
for(const [i,id] of ['c0906760','27a8f255'].entries()){
 const file=atlas(id),buf=run('ffmpeg',['-loglevel','error','-i',file,'-vf','alphaextract','-f','rawvideo','-'],{maxBuffer:2000000})
 const rows=i?[0,320,632,942,1254]:[0,334,628,954,1254]
 for(let j=0;j<16;j++){
  const y=Math.floor(j/4),x=j%4
  let l=1254,t=l,r=0,b=0
  for(let u=x*314;u<Math.min(1254,x*314+314);u++)for(let v=rows[y];v<rows[y+1];v++){
   if(buf[v*1254+u]<170)continue
   l=Math.min(l,u);r=Math.max(r,u);t=Math.min(t,v);b=Math.max(b,v)
  }
  cut(file,'s'+(i*16+j),l-3,Math.max(rows[y],t-2),Math.min(1254,r+4),Math.min(rows[y+1],b+3))
 }
}
for(let j=0;j<9;j++){
 const x=Math.round(j%3*1672/3)+5,y=Math.round(Math.floor(j/3)*941/3)+5
 cut(atlas('9e4d671f'),'bg'+(18+j),x,y,x+546,y+302)
}
const last=[
 [[154,36,402,394],[404,38,840,392],[850,0,1244,392],[0,466,404,820],[418,422,844,828],[850,420,1254,826],[0,854,400,1236],[402,856,844,1234],[844,868,1254,1234]],
 [[8,76,402,384],[426,70,830,384],[852,146,1248,358],[24,456,398,826],[422,454,824,826],[850,434,1246,826],[4,860,410,1246],[426,862,810,1246],[846,866,1246,1246]]]
for(const [i,id] of ['8987aaeb','84b963aa'].entries())last[i].forEach((box,j)=>cut(atlas(id),'p'+(36+i*9+j),...box))
for(let j=0;j<16;j++){
 const rows=[0,324,636,962,1254],i=Math.floor(j/4)
 const x=j%4*314
 cut(atlas('f065761f'),'s'+(32+j),j===10?612:x+6,rows[i],Math.min(x+312,1254),rows[i+1])
}
