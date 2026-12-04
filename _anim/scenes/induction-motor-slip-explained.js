var PER=4.8,ph=0,thF=0,thR=0,sv=0,sr=0.02,u=0;
function upd(){}
function step(dt){ph=(ph+dt)%PER;u=ph/PER;
// field: 3 turns per loop; rotor: 2 turns per loop (visual slip averages 1/3)
thF=2*Math.PI*3*u;
// visual slip varies with load, mean 1/3 so the rotor makes whole turns
sv=1/3+0.15*Math.sin(2*Math.PI*u);
thR=2*Math.PI*3*(u-(u/3+0.15*(1-Math.cos(2*Math.PI*u))/(2*Math.PI)));
sr=0.02+0.009*Math.sin(2*Math.PI*u);}
function draw(){
L('Speeds slowed down and the slip exaggerated so the gap is visible',20,22,11,'#5b6576','left');
var cx=170,cy=200;
// stator
ci(cx,cy,140,'#e2e8f0','#475569',2);ci(cx,cy,104,'#ffffff','#475569',2);
var PC=['#dc2626','#ca8a04','#2563eb'];
for(var k=0;k<6;k++){var a=k*Math.PI/3,cur=Math.cos(thF*2/2-(k%3)*2*Math.PI/3);
 var x=cx+122*Math.cos(a),y=cy-122*Math.sin(a);C.save();C.translate(x,y);C.rotate(-a);
 C.globalAlpha=0.85;rc(-12,-16,24,32,PC[k%3],'#1f2937',5);C.globalAlpha=1;C.restore();}
// rotor drum with bars
C.save();C.translate(cx,cy);C.rotate(-thR);
ci(0,0,90,'#cbd5e1','#334155',2);
var ib=clamp(sv/0.5,0,1);
for(var b=0;b<14;b++){var a=b*2*Math.PI/14,bx=74*Math.cos(a),by=74*Math.sin(a);
 ci(bx,by,8,'rgba(234,88,12,'+(0.35+0.6*ib).toFixed(2)+')','#7c2d12',1.5);}
ln(0,0,62,0,'#0f766e',6);ci(62,0,7,'#0f766e');
C.restore();
ci(cx,cy,14,'#1f2937');
// rotating field arrow
var fx=Math.cos(thF),fy=-Math.sin(thF);
C.globalAlpha=0.9;ln(cx-30*fx,cy-30*fy,cx+92*fx,cy+92*fy,'#7c3aed',5);
C.fillStyle='#7c3aed';C.beginPath();C.moveTo(cx+108*fx,cy+108*fy);C.lineTo(cx+88*fx-10*fy,cy+88*fy+10*fx);C.lineTo(cx+88*fx+10*fy,cy+88*fy-10*fx);C.closePath();C.fill();C.globalAlpha=1;
var rx=Math.cos(thR),ry=-Math.sin(thR);ln(cx,cy,cx+62*rx,cy+62*ry,'#0f766e',6);ci(cx+62*rx,cy+62*ry,7,'#0f766e');ci(cx,cy,14,'#1f2937');
// legend under motor
L('Field at Ns',70,352,12,'#7c3aed','left',1);L('Rotor at Nr',175,352,12,'#0f766e','left',1);
// right panel readouts
var gx=350;
var nr=1500*(1-sr);
rc(gx,44,270,120,'#f8fafc','#cbd5e1',8);
L('Ns = 120 × f ÷ P = 120 × 50 ÷ 4',gx+12,64,13,'#334155','left');
L('Ns = 1500 rpm',gx+12,88,16,'#7c3aed','left',1);
L('Nr = '+m(nr,0)+' rpm',gx+150,88,16,'#0f766e','left',1);
L('S = (Ns − Nr) ÷ Ns',gx+12,114,13,'#334155','left');
L('S = '+m(1500-nr,0)+' ÷ 1500 = '+m(sr*100,1)+' %',gx+12,140,16,'#ea580c','left',1);
// load bar
var ld=(sr-0.011)/0.018;
L('Shaft load',gx,184,13,'#1f2733','left',1);
rc(gx+80,176,190,16,'#e2e8f0',null,8);rc(gx+80,176,190*(0.15+0.85*ld),16,'#ea580c',null,8);
// torque slip curve, s from 0 (left) to 1 (right)
var px=gx+20,pw=240,py=332,phh=100;
ln(px,py,px+pw+8,py,'#94a3b8',1.5);ln(px,py,px,py-phh-10,'#94a3b8',1.5);
L('Torque',px-4,py-phh-18,12,'#334155','left',1);L('Slip S',px+pw/2,py+14,12,'#334155','center',1);
L('0',px,py+12,11,'#334155');L('1',px+pw,py+12,11,'#334155');
function tq(s){var r=0.2;return 2*r*s/(r*r+s*s);}
C.strokeStyle='#2563eb';C.lineWidth=2.5;C.beginPath();
for(var i=0;i<=pw;i+=2){var s=i/pw,yy=py-phh*tq(s);if(i==0)C.moveTo(px+i,yy);else C.lineTo(px+i,yy);}C.stroke();
L('Start (S = 1)',px+pw-4,py-phh*tq(1)-26,11,'#334155','right');
L('Max torque',px+pw*0.2+6,py-phh-6,11,'#334155','left');
var sx=px+pw*sr,sy=py-phh*tq(sr);ci(sx,sy,6,'#ea580c','#fff',2);
L('Running point',sx+14,sy-6,11,'#ea580c','left',1);
mk(1,cx+122*Math.cos(Math.PI/3),cy-122*Math.sin(Math.PI/3));
mk(2,cx+122*fx,cy+122*fy);
var ra=thR+2*Math.PI/14*3;mk(3,cx+74*Math.cos(ra),cy-74*Math.sin(ra));
mk(4,cx+40*Math.cos(thR)-14*Math.sin(thR),cy-40*Math.sin(thR)-14*Math.cos(thR));
mk(5,gx+258,140);mk(6,sx-16,sy+4);
}
