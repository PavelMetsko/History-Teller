function evaluateFrames(board,states,goal,outstanding,obstacle){
 const marks=board.map(()=> 'pending')
 for(let i=0;i<board.length;i++){
  const f=board[i],r=states[i]
  if(f.s<0||f.a.length<2){
   marks[i]='waiting'
   return {marks,index:i,kind:'waiting',message:r.text}
  }
  if(outstanding(r,goal)>board.length-i-1){
   marks[i]='error'
   return {marks,index:i,kind:'error',message:obstacle(f,r)}
  }
  marks[i]='good'
 }
 return {marks,index:-1,kind:'done',message:'Разгадано!'}
}
if(typeof module!=='undefined')module.exports=evaluateFrames
