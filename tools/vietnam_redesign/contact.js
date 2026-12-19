const fs=require('fs'),run=require('child_process').execFileSync
// proof sheets of the actual cut-outs with their bounds, not the source atlases
const start=Number(process.argv[2]),end=Number(process.argv[3])
let frames=[]
for(let i=start;i<=end;i++){
 const path='Content/art/vnr_a'+i+'.webp'
 let bytes=Buffer.alloc(64*72*4)
 if(fs.existsSync(path))bytes=run('ffmpeg',['-v','error','-i',path,'-vf','scale=62:70:force_original_aspect_ratio=decrease,pad=64:72:(ow-iw)/2:(oh-ih)/2:color=black@0','-pix_fmt','rgba','-f','rawvideo','-'])
 frames.push(bytes)
}
const rows=Math.ceil((end-start+1)/16)
run('ffmpeg',['-v','error','-f','rawvideo','-s','64x72','-pix_fmt','rgba','-i','-','-filter_complex','color=c=0xE2D6BA:s=1024x'+rows*72+'[bg];[0]tile=16x'+rows+'[t];[bg][t]overlay','-frames:v','1','-y','/tmp/vnproof'+start+'.png'],{input:Buffer.concat(frames)})
