var PER=4.8,ph=0,p=0;
function upd(){}
function step(dt){ph=(ph+dt)%PER;p=0.5-0.5*Math.cos(2*Math.PI*ph/PER);}
function wire(xa,ya,xb,yb,t){var c=t>0?'#dc2626':'#2563eb';ln(xa,ya,xb,yb,'#b45309',2.4);C.globalAlpha=p;ln(xa,ya,xb,yb,c,2.4);C.globalAlpha=1;}
function draw(){
L('Pressure rises and falls; movements exaggerated for clarity',20,22,11,'#5b6576','left');
L('Unbonded strain gauge',160,48,14,'#1f2733','center',1);
L('Bonded strain gauge',480,48,14,'#1f2733','center',1);
ln(320,40,320,262,'#dde3ee',1.5);
// ---------- unbonded: fixed frame, movable armature, wires on posts
var fy=150,dx=16*p;
rc(40,70,240,160,null,'#94a3b8',10);
rc(48,78,40,144,'#cbd5e1','#64748b',4);rc(232,78,40,144,'#cbd5e1','#64748b',4);
rc(126+dx,96,68,108,'#fde68a','#b45309',6);
// pressure force moves the armature
ar(106+dx,218,124+dx,218,'#7c3aed',2.5);L('P',98+dx,218,13,'#7c3aed','center',1);
// posts
var posts=[[88,104],[88,196],[232,104],[232,196]];
var ap=[[126+dx,104],[126+dx,196],[194+dx,104],[194+dx,196]];
posts.forEach(function(q){ci(q[0],q[1],5,'#334155');});
ap.forEach(function(q){ci(q[0],q[1],5,'#334155');});
// armature moves right: left wires stretch, right wires relax
wire(88,104,126+dx,104,1);wire(88,196,126+dx,196,1);
wire(194+dx,104,232,104,-1);wire(194+dx,196,232,196,-1);
L('Fixed',68,240,11,'#5b6576','center');L('Fixed',252,240,11,'#5b6576','center');
L('Movable',160+dx,150,11,'#92400e','center',1);
// ---------- bonded: diaphragm bending with foil gauges
var bx0=360,bx1=600,by=150,sag=26*p;
rc(bx0-10,by-6,12,60,'#94a3b8');rc(bx1-2,by-6,12,60,'#94a3b8');
C.strokeStyle='#475569';C.lineWidth=6;C.beginPath();
for(var x=bx0;x<=bx1;x+=4){var s=(x-bx0)/(bx1-bx0);var y=by-sag*Math.sin(Math.PI*s)*Math.sin(Math.PI*s);if(x==bx0)C.moveTo(x,y);else C.lineTo(x,y);}C.stroke();
function dyy(x){var s=(x-bx0)/(bx1-bx0);return by-sag*Math.pow(Math.sin(Math.PI*s),2);}
// foil gauges: two at centre (tension), two near edges (compression)
var g=[[455,1],[505,1],[385,-1],[575,-1]];
g.forEach(function(q){var x=q[0],y=dyy(x)-7,c=q[1]>0?'#dc2626':'#2563eb';rc(x-14,y-5,28,10,'#b45309',null,2);C.globalAlpha=p;rc(x-14,y-5,28,10,c,null,2);C.globalAlpha=1;
 C.strokeStyle='#fff';C.lineWidth=1;C.beginPath();for(var i=0;i<4;i++){C.moveTo(x-10+i*6,y-3);C.lineTo(x-10+i*6,y+3);}C.stroke();});
// pressure arrows under diaphragm
for(var k=0;k<5;k++){var x=bx0+30+k*45;ar(x,by+48,x,by+48-14-12*p,'#7c3aed',2);}
L('Process pressure',480,by+64,11,'#7c3aed','center');
// legend for colours
ci(352,74,5,'#dc2626');L('Stretched: R rises',362,74,11,'#1f2733','left');
ci(474,74,5,'#2563eb');L('Less tension: R falls',484,74,11,'#1f2733','left');
// ---------- Wheatstone bridge output (shared)
var vy=300;rc(40,272,560,70,'#f6f8fc','#dde3ee',8);
L('Wheatstone bridge',60,288,12,'#1f2733','left',1);
L('2 gauges stretched + 2 squeezed = 4 active arms',60,306,11,'#5b6576','left');
L('Output',60,324,11,'#5b6576','left');
rc(110,318,300,12,'#e5e7eb',null,6);rc(110,318,300*p,12,'#16a34a',null,6);
L('ΔR/R grows with strain',420,324,11,'#1f2733','left');
L(Math.round(p*100)+' %',580,290,15,'#16a34a','right',1);
mk(1,252,150);mk(2,160+dx,82);mk(3,113,124);mk(4,213+dx/2,176);mk(5,458,by+26);mk(6,420,dyy(420)-26);
}
