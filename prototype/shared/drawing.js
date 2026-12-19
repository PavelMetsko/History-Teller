let c
function begin(x,y,angle=0,k=1){c.save();c.translate(x,y);c.rotate(angle);c.scale(k,k)}
function end(){c.restore()}
const ink='#371925', gold='#ffc034'
function paint(f,b=ink,w=3){if(f){c.fillStyle=f;c.fill()}if(b){c.lineWidth=w;c.strokeStyle=b;c.stroke()}}
function oval(x,y,r,h,f,b,w){c.beginPath();c.ellipse(x,y,r,h,0,0,7);paint(f,b,w)}
function line(x,y,u,v,col,w){c.beginPath();c.moveTo(x,y);c.lineTo(u,v);paint(null,col,w)}
function path(d,f,b=ink,w=3){let p=new Path2D(d);if(f){c.fillStyle=f;c.fill(p)}if(b){c.strokeStyle=b;c.lineWidth=w;c.stroke(p)}}
function label(t,x,y,size,color=ink){c.font='bold '+size+'px Georgia';c.fillStyle=color;c.textAlign='center';c.fillText(t,x,y)}
function art(s){backdrop.width&&c.drawImage(backdrop,3+627*(s%2),3+627*Math.floor(s/2),621,621,0,0,400,400)}
