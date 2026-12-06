var PER=4.8,ph=0;
function upd(){}
function step(dt){ph=(ph+dt)%PER;}
function flow(x1,x2,y,col,n){C.setLineDash([10,10]);C.lineDashOffset=-(ph/PER)*20*n;C.strokeStyle=col;C.lineWidth=3;C.beginPath();C.moveTo(x1,y);C.lineTo(x2,y);C.stroke();C.setLineDash([]);C.lineDashOffset=0;}
function tube(x1,y1,x2,y2,fill){ln(x1,y1,x2,y2,'#64748b',11);ln(x1,y1,x2,y2,fill,6);}
function tx(x,y,lab){rc(x,y,62,50,'#e0ecff','#1e3a8a',6);ci(x+31,y+20,12,'#fff','#1e3a8a',2);ln(x+31,y+20,x+38,y+13,'#dc2626',2);L(lab,x+31,y+41,11,'#1e3a8a','center',1);}
function draw(){
L('Slope exaggerated for clarity; typical slope is 1:10 to 1:12',20,22,11,'#5b6576','left');
ln(320,40,320,346,'#e2e8f0',1.5);
// LEFT: gas or steam service, transmitter above the taps, line falls to the process
L('Gas or steam service',165,48,14,'#1f2733','center',1);
L('Line slopes down to the process pipe',165,68,12,'#475569','center');
pipe(30,300,300,22,'#fff7ed');
flow(36,294,292,'#f59e0b',4);
L('Gas or steam flow',165,310,11,'#9a3412','center',1);
tube(80,278,232,148,'#fde7c4');
tx(226,98,'PT');
ln(80,278,80,268,'#64748b',11);
// condensate droplets slide down to the pipe
for(var k=0;k<3;k++){var u=((ph/PER)*2+k/3)%1;var x=232+(80-232)*u,y=148+(278-148)*u;ci(x,y,4.5,'#2563eb','#1e3a8a',1);}
// droplet falling into pipe
var uf=((ph/PER)*2)%1;var fy=284+uf*12;ci(80,fy,3,'#2563eb');
L('Condensate drains back',196,236,11,'#1d4ed8','left',1);
// slope triangle

// RIGHT: liquid service, transmitter below the taps, line falls to the instrument
L('Liquid service',480,48,14,'#1f2733','center',1);
L('Line slopes down to the transmitter',480,68,12,'#475569','center');
pipe(340,616,112,22,'#dbeafe');
flow(346,610,104,'#2563eb',4);
L('Liquid flow',478,122,11,'#1e3a8a','center',1);
tube(392,138,548,268,'#bfdbfe');
ln(392,134,392,146,'#64748b',11);
tx(542,268,'PT');
// gas bubbles rise back into the process pipe
for(var k=0;k<3;k++){var u=((ph/PER)*2+k/3)%1;var x=548+(392-548)*u,y=268+(138-268)*u;ci(x,y,5,'#fff','#2563eb',1.5);}
var ub=((ph/PER)*2)%1;ci(392-ub*0,134-ub*12,3.5,'#fff','#2563eb',1.2);
L('Gas bubbles rise back',356,234,11,'#1d4ed8','left',1);
L('to the process',356,250,11,'#1d4ed8','left',1);
L('No sags, low points or traps',480,334,12,'#334155','center',1);
L('No sags, low points or traps',165,346,12,'#334155','center',1);
mk(1,48,270);mk(2,150,198);mk(3,300,86);mk(4,600,140);mk(5,470,182);mk(6,604,268);
}
