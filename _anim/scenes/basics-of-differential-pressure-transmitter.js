var PER=4.8,ph=0,DP=0,I=4;
function upd(){}
function step(dt){ph=(ph+dt)%PER;var u=ph/PER;DP=25-25*Math.cos(2*Math.PI*u);I=4+DP/50*16;}
function wav(x,y1,y2,amp,c){C.strokeStyle=c;C.lineWidth=3;C.beginPath();for(var y=y1;y<=y2;y+=2){var xx=x+amp*Math.sin((y-y1)/(y2-y1)*Math.PI)+2*Math.sin((y-y1)/6);if(y==y1)C.moveTo(xx,y);else C.lineTo(xx,y);}C.stroke();}
function draw(){
L('Diaphragm movement exaggerated; LP port held at a constant low pressure',20,22,11,'#5b6576','left');
var cy=205,oil='#fde68a',k=DP/50;
// body
rc(58,110,324,190,'#e2e8f0','#64748b',14);
// HP / LP flanges
rc(18,cy-26,40,52,'#cbd5e1','#64748b',4);rc(382,cy-26,40,52,'#cbd5e1','#64748b',4);
L('HP',38,cy-40,14,'#b91c1c','center',1);L('LP',402,cy-40,14,'#1d4ed8','center',1);
// process pressure arrows
var aH=18+30*k;ar(50-aH,cy,62,cy,'#b91c1c',4);ar(444,cy,420,cy,'#1d4ed8',2);
// oil cavities and channels
rc(64,cy-48,26,96,oil,null,6);rc(350,cy-48,26,96,oil,null,6);
rc(88,cy-6,84,12,oil);rc(268,cy-6,84,12,oil);
// isolating diaphragms (move with pressure)
wav(62+6*k,cy-48,cy+48,4+4*k,'#475569');wav(378,cy-48,cy+48,-4,'#475569');
// sensing capsule
C.fillStyle='#f8fafc';C.strokeStyle='#64748b';C.lineWidth=2;C.beginPath();C.ellipse(220,cy,58,78,0,0,2*Math.PI);C.fill();C.stroke();
// oil chambers inside capsule
C.fillStyle=oil;C.beginPath();C.ellipse(220,cy,44,62,0,0,2*Math.PI);C.fill();
// fixed plates (curved electrodes)
C.strokeStyle='#334155';C.lineWidth=6;C.beginPath();C.moveTo(184,cy-52);C.quadraticCurveTo(168,cy,184,cy+52);C.stroke();
C.beginPath();C.moveTo(256,cy-52);C.quadraticCurveTo(272,cy,256,cy+52);C.stroke();
// sensing diaphragm bows toward LP
var d=26*k;C.strokeStyle='#dc2626';C.lineWidth=4;C.beginPath();C.moveTo(220,cy-60);C.quadraticCurveTo(220+2*d,cy,220,cy+60);C.stroke();
// gap labels
var gH=36+d,gL=36-d;

// electronics
ln(184,cy-52,184,96,'#334155',1.5);ln(256,cy-52,256,96,'#334155',1.5);ln(220,cy-60,220,96,'#dc2626',1.5);
rc(150,52,140,44,'#1e293b',null,8);L('ADC + µP',220,66,13,'#fff','center',1);L('C ratio → DP',220,84,11,'#cbd5e1');
// capacitance bars
var cH=1/gH,cL=1/gL,cm=1/10;
L('HP side gap opens: C falls',40,318,12,'#b91c1c','left',1);rc(40,326,170,10,'#fee2e2',null,5);rc(40,326,170*clamp(cH/cm,0,1),10,'#dc2626',null,5);
L('LP side gap closes: C rises',230,318,12,'#1d4ed8','left',1);rc(230,326,170,10,'#dbeafe',null,5);rc(230,326,170*clamp(cL/cm,0,1),10,'#2563eb',null,5);
// output panel
ln(290,74,450,74,'#334155',2);
var px=450;rc(px,50,170,250,'#f1f5f9','#cbd5e1',10);
L('DP = '+m(DP,1)+' kPa',px+85,74,15,'#1f2733','center',1);
L('Range 0 to 50 kPa',px+85,94,11,'#5b6576');
// mA bar
var bx=px+30,by=118,bh=150;rc(bx,by,30,bh,'#e2e8f0',null,6);rc(bx,by+bh*(1-(I-4)/16),30,bh*(I-4)/16,'#16a34a',null,6);
L('20',bx-6,by,11,'#5b6576','right');L('12',bx-6,by+bh/2,11,'#5b6576','right');L('4',bx-6,by+bh,11,'#5b6576','right');
L(m(I,1)+' mA',bx+44,by+bh*(1-(I-4)/16),16,'#16a34a','left',1);
L('I = 4 + DP ÷ 50 × 16',px+85,286,12,'#334155','center',1);
mk(1,62,cy-64);mk(2,130,cy+24);mk(3,220,cy-76);mk(4,282,cy+44);mk(5,306,52);mk(6,px+156,by+bh-10);
}
