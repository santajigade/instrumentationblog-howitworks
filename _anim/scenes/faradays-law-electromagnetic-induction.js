var PER=4.8,ph=0,mxp=0,emf=0,phase=0;
function posv(t){if(t<1.2){var u=t/1.2;return [sm(u),6*u*(1-u)];}if(t<2.4)return [1,0];if(t<3.6){var u=(t-2.4)/1.2;return [1-sm(u),-6*u*(1-u)];}return [0,0];}
function upd(){}
function step(dt){ph=(ph+dt)%PER;var r=posv(ph);mxp=r[0];emf=r[1]/1.5;phase=ph<1.2?0:ph<2.4?1:ph<3.6?2:3;}
function coil(front){C.strokeStyle='#b45309';C.lineWidth=4;for(var i=0;i<7;i++){var x=305+i*20;C.beginPath();C.ellipse(x,150,10,42,0,front?-Math.PI/2:Math.PI/2,front?Math.PI/2:3*Math.PI/2,false);C.stroke();}}
function draw(){
L('Magnet speed slowed down',20,22,11,'#5b6576','left');
// flux bar
L('Flux linking the coil',375,44,12,'#334155','center',1);rc(305,56,140,12,'#e2e8f0',null,6);rc(305,56,140*mxp,12,'#7c3aed',null,6);
coil(false);
var mx=60+230*mxp;rc(mx,135,55,30,'#dc2626','#991b1b');rc(mx+55,135,55,30,'#2563eb','#1e3a8a');L('S',mx+27,150,14,'#fff','center',1);L('N',mx+82,150,14,'#fff','center',1);
if(Math.abs(emf)>0.05)ar(mx+55+(emf>0?-20:20),118,mx+55+(emf>0?20:-20),118,'#334155',2.5);
C.globalAlpha=0.75;coil(true);C.globalAlpha=1;L('S',mx+27,150,14,'#fff','center',1);L('N',mx+82,150,14,'#fff','center',1);
L('N = 200 turns',375,206,12,'#92400e','center',1);
// leads
ln(305,192,305,222,'#334155',2);ln(305,222,560,222,'#334155',2);ln(560,222,560,166,'#334155',2);
ln(425,192,425,212,'#334155',2);ln(425,212,530,212,'#334155',2);ln(530,212,530,166,'#334155',2);
// galvanometer
var gx=545,gy=120;ci(gx,gy,48,'#f8fafc','#334155',2.5);
C.strokeStyle='#94a3b8';C.lineWidth=2;C.beginPath();C.arc(gx,gy,36,-Math.PI*0.85,-Math.PI*0.15);C.stroke();
L('0',gx,gy-28,11,'#334155','center',1);L('G',gx,gy+24,14,'#334155','center',1);
var na=-Math.PI/2+emf*0.9;ln(gx,gy,gx+38*Math.cos(na),gy+38*Math.sin(na),'#dc2626',3);ci(gx,gy,4,'#1f2733');
var msg=['Moving in: needle swings right','Magnet still: no EMF','Moving out: needle swings left','Magnet still: no EMF'][phase];
L(msg,625,22,12,'#1f2733','right',1);
// graph
var x0=40,w=380,y0=295,a=36;L('Induced EMF',x0,245,12,'#334155','left',1);
ln(x0,y0,x0+w,y0,'#94a3b8',1.5);ln(x0,y0-a-8,x0,y0+a+8,'#94a3b8',1.5);L('+',x0-8,y0-a,12,'#334155','right',1);L('−',x0-8,y0+a,12,'#334155','right',1);
C.strokeStyle='#16a34a';C.lineWidth=3;C.beginPath();for(var i=0;i<=w;i+=2){var e=posv(i/w*PER)[1]/1.5,yy=y0-a*e;if(i==0)C.moveTo(x0+i,yy);else C.lineTo(x0+i,yy);}C.stroke();
var cx=x0+ph/PER*w;ln(cx,y0-a-8,cx,y0+a+8,'#1f2733',1.5,[4,4]);ci(cx,y0-a*emf,5,'#16a34a','#fff',2);
L('in',x0+w*0.125,y0+a+18,11,'#475569');L('still',x0+w*0.375,y0+a+18,11,'#475569');L('out',x0+w*0.625,y0+a+18,11,'#475569');L('still',x0+w*0.875,y0+a+18,11,'#475569');
// formula
rc(450,248,175,96,'#f1f5f9','#cbd5e1',8);L('EMF = N × ΔΦ ÷ Δt',537,268,13,'#1f2733','center',1);
L('N = 200, ΔΦ = 0.05 Wb',537,292,12,'#334155');L('Δt = 0.1 s',537,310,12,'#334155');L('EMF = 100 V',537,330,13,'#16a34a','center',1);
mk(1,mx-14,150);mk(2,452,110);mk(3,600,72);mk(4,460,62);mk(5,415,252);
}
