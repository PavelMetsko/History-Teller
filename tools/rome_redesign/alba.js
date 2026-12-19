function albaBack(n,t){
 const z=t*30
 c.drawImage({src:8},(n%2)*627+6,Math.floor(n/2)*627+112+25*t,615,396,-z,-z*.52,640+2*z,360+z*1.04)
}
// Four 4.8 s shots, synchronized to the native subtitle clock.
function playAlba(){
 const ramp=x=>{x=Math.max(0,Math.min(x,1));return x*x*(3-2*x)}
 function pose(key,x,y,h){
   const [src,u,v,w,l]=tiber[key],width=h*w/l
   oval(x,y-4,width*.44,9,'#43201244',null)
   c.drawImage({src},u,v,w,l,x-width/2,y-h,width,h)
 }
 for(let shot=0;shot<4;shot++)for(let frame=0;frame<120;frame++){
   const t=frame/120,seconds=4.8*t
   c.setTransform(2)
   if(shot===3){
     const family=t<.48
     const z=family?12*t:24*(1-t)
     c.drawImage({src:12},4,family?4:632,1246,618,-40-z,-z*.5,720+2*z,360+z)
   }else{
     c.drawImage({src:11},4,4,1246,618,-40,0,720,360)
     for(let k=0;k<22;k++){
       const glint=Math.max(0,Math.sin(k*51+seconds*3))
       oval(67+(k*53)%480+8*Math.sin(seconds+k),205+(k*13)%48,8*glint+.1,.9,'#fffadaaa',null)
     }
     if(shot===0){
       const drift=ramp(t*1.52)
       pose('twins',195+210*drift,244+54*drift+3*(1-drift)*Math.sin(14*t),101+29*drift)
       if(t<.68)for(let k=0;k<3;k++)oval(195+210*drift,242+k*4+54*drift,(90+k*8)*(1-drift),1.6,'#fff5cdcc',null)
     }else if(shot===1){
       if(t<.27){
         const u=ramp(t/.27)
         pose('twins',405,298,130)
         pose('wolf',-114+333*u,301-7*Math.abs(Math.sin(u*10)),206)
       }else if(t<.49)pose('wolf_plot',307,308,194)
       else if(t<.70)pose('wolf_defeated',306,311,214)
       else pose('wolf_triumph',318,326,258)
     }else{
       // Match the nine contact drawings in Board.Adoption, ending on the sleeping twins.
       if(frame<24){
         const u=ramp(frame/23)
         pose('wolf_triumph',392,323,236)
         pose('shepherd',-78+242*u,324-6*Math.abs(Math.sin(u*10)),263)
       }else{
         const beat=(frame-24)/96
         const n=[.105,.16,.255,.423,.475,.53,.65,.79].filter(cut=>beat>=cut).length
         const key='shepherd_rescue'+n
         const x=320+[-16,-12,-6,-6,-10,-6,0,0,0][n]
         pose(key,x,339,tiber[key][4]*.635)
       }
     }
   }
   out('X');flush()
 }
}
