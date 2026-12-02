var PER=4.8,ph=0,th=0,dl=0,ld=0;
var PC=['#dc2626','#ca8a04','#2563eb'],PN=['A','B','C'];
function upd(){}
function step(dt){ph=(ph+dt)%PER;var u=ph/PER;th=2*Math.PI*2*u;ld=0.5-0.5*Math.cos(2*Math.PI*u);dl=(8+27*ld)*Math.PI/180;}
function draw(){
L('Rotation slowed down: here one turn shows one AC cycle; 2 pole motor',20,22,11,'#5b6576','left');
var cx=190,cy=196;
// stator ring
ci(cx,cy,135,'#e2e8f0','#475569',2);ci(cx,cy,100,'#ffffff','#475569',2);
// coils: phase k at angle k*120 deg and opposite
for(var k=0;k<3;k++){var cur=Math.cos(th-k*2*Math.PI/3);
 for(var s=0;s<2;s++){var a=k*2*Math.PI/3+s*Math.PI;
  var x=cx+117*Math.cos(a),y=cy-117*Math.sin(a);
  C.save();C.translate(x,y);C.rotate(-a);
  C.globalAlpha=0.25+0.75*Math.abs(cur);rc(-14,-17,28,34,PC[k],'#1f2937',5);C.globalAlpha=1;C.restore();
  L(PN[k]+(s?"'":''),x,y,13,'#ffffff','center',1);}}
// rotating field arrow (stator field axis)
var fx=Math.cos(th),fy=-Math.sin(th);
// rotor: 2 pole salient rotor lagging field by load angle
var ra=th-dl;C.save();C.translate(cx,cy);C.rotate(-ra);
rc(-62,-20,124,40,'#94a3b8','#334155',8);
rc(46,-34,34,68,'#dc2626','#7f1d1d',8);rc(-80,-34,34,68,'#2563eb','#1e3a8a',8);
C.restore();
L('N',cx+63*Math.cos(ra),cy-63*Math.sin(ra),15,'#fff','center',1);
L('S',cx-63*Math.cos(ra),cy+63*Math.sin(ra),15,'#fff','center',1);
C.globalAlpha=0.85;ln(cx-97*fx,cy-97*fy,cx+80*fx,cy+80*fy,'#7c3aed',6);C.fillStyle='#7c3aed';C.beginPath();C.moveTo(cx+99*fx,cy+99*fy);C.lineTo(cx+78*fx-10*fy,cy+78*fy+10*fx);C.lineTo(cx+78*fx+10*fy,cy+78*fy-10*fx);C.closePath();C.fill();C.globalAlpha=1;
ci(cx,cy,10,'#1f2937');L('DC',cx,cy+1,9,'#fff','center',1);
// load angle arc
C.strokeStyle='#16a34a';C.lineWidth=3;C.beginPath();C.arc(cx,cy,88,-th,-ra,false);C.stroke();
// right panel: 3 phase currents
var gx=380,gw=230,gy=95,ga=34;
L('Currents',gx,48,13,'#1f2733','left',1);
ln(gx,gy,gx+gw,gy,'#94a3b8',1);
for(var k=0;k<3;k++){C.strokeStyle=PC[k];C.lineWidth=2.5;C.beginPath();
 for(var i=0;i<=gw;i+=3){var p=i/gw*2*Math.PI,yy=gy-ga*Math.cos(p-k*2*Math.PI/3);if(i==0)C.moveTo(gx+i,yy);else C.lineTo(gx+i,yy);}C.stroke();}
var px=gx+gw*((th%(2*Math.PI))/(2*Math.PI));ln(px,gy-42,px,gy+42,'#7c3aed',2,[4,3]);
for(var k=0;k<3;k++){L('I'+PN[k],gx+130+k*34,48,13,PC[k],'center',1);}
// load and readouts
var by=180;L('Shaft load',gx,by,13,'#1f2733','left',1);
rc(gx+82,by-9,148,18,'#e2e8f0',null,9);rc(gx+82,by-9,148*(0.15+0.85*ld),18,'#ea580c',null,9);
L('Load angle δ = '+m(dl*180/Math.PI,0)+'°',gx,by+32,14,'#16a34a','left',1);
L('Stator current '+m(30+70*ld,0)+' %',gx,by+56,14,'#334155','left');
rc(gx-6,by+76,248,74,'#f1f5f9','#cbd5e1',8);
L('Speed = 3000 rpm',gx+118,by+98,18,'#7c3aed','center',1);
L('Ns = 120 × 50 Hz ÷ 2 poles',gx+118,by+122,13,'#334155');
L('Load changes δ, never the speed',gx+118,by+140,12,'#5b6576');
mk(1,cx+117,cy-30);mk(2,cx-78*fx+24*Math.sin(th),cy-78*fy+24*Math.cos(th));mk(3,cx-30*Math.cos(ra)-16*Math.sin(ra),cy+30*Math.sin(ra)-16*Math.cos(ra));
mk(4,cx+150*Math.cos(th-dl/2),cy-150*Math.sin(th-dl/2));mk(5,gx+gw+18,gy+20);mk(6,gx+250,by+98);
}
