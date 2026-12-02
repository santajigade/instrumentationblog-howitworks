var PER=4.8,ph=0;
function upd(){}
function step(dt){ph=(ph+dt)%PER;}
function draw(){
L('Simplified NPOC flow path with UV persulfate oxidation; flow slowed down',20,22,11,'#5b6576','left');
var py=200,x0=20,x1=400,u=ph/PER;
// pipe
rc(x0,py-9,x1-x0,18,'#e0f2fe','#7dd3fc',9);
L('Sample in',x0,py-50,12,'#0369a1','left',1);ar(x0+4,py-36,x0+40,py-36,'#0369a1',2);
// stage 1: acid + sparge
rc(70,py-40,100,80,'rgba(254,243,199,0.6)','#d97706',10);
L('Acid + N2 sparge',120,py+56,12,'#b45309','center',1);
ar(120,py-44,120,py-92,'#94a3b8',2);L('IC as CO2 vented',120,py-102,11,'#64748b','center',1);
// sparge bubbles
for(var j=0;j<6;j++){var bb=((u*3+j/6)%1);ci(85+j*14,py+30-bb*60,3,'rgba(56,189,248,0.7)');}
// stage 2: UV reactor
var glow=0.55+0.25*Math.sin(2*Math.PI*u*6);
C.globalAlpha=glow*0.5;rc(206,py-48,124,96,'#c4b5fd',null,14);C.globalAlpha=1;
rc(206,py-48,124,96,null,'#7c3aed',14);
rc(214,py-40,108,10,'#ede9fe','#7c3aed',5);L('UV lamp',268,py-56,12,'#6d28d9','center',1);
C.strokeStyle='#38bdf8';C.lineWidth=3;C.beginPath();for(var x=212;x<=324;x+=2){var yy=py+16*Math.sin((x-212)/112*6*Math.PI);if(x==212)C.moveTo(x,yy);else C.lineTo(x,yy);}C.stroke();
L('UV + persulfate',268,py+56,12,'#6d28d9','center',1);
ar(190,py-60,190,py-12,'#0f766e',2.5);L('Persulfate',190,py-70,11,'#0f766e','center',1);
// stage 3: separator
rc(350,py-50,46,100,'#f1f5f9','#475569',8);rc(352,py+5,42,43,'#e0f2fe',null,6);
ln(373,py-50,373,66,'#475569',3);ln(373,66,500,66,'#475569',3);ln(500,66,500,96,'#475569',3);
ln(373,py+50,373,py+76,'#475569',3);L('to drain',382,py+80,11,'#64748b','left');
L('CO2 gas out',364,120,11,'#64748b','right');
// particles in liquid
var N=18;
for(var i=0;i<N;i++){var s=((i/N)+u)%1,x=x0+(x1-x0)*s,org=(i%3!=0);
 if(x<70){if(org)ci(x,py,4.5,'#16a34a');else rc(x-4,py-4,8,8,'#64748b',null,1);}
 else if(x<170){if(org)ci(x,py,4.5,'#16a34a');else{var f=(x-70)/100;C.globalAlpha=1-f;ci(x,py-f*36,5,'#fff','#64748b',1.5);C.globalAlpha=1;}}
 else if(x<212){if(org)ci(x,py,4.5,'#16a34a');}
 else if(x<330){if(org){var g=(x-212)/118;if(g<0.5)ci(x,py+16*Math.sin(g*6*Math.PI),4.5,'#16a34a');else ci(x,py+16*Math.sin(g*6*Math.PI),5,'#fff','#dc2626',1.8);}}
 else if(x<350){if(org)ci(x,py,5,'#fff','#dc2626',1.8);}
}
// CO2 in gas line and NDIR cell
var gp=[[373,150],[373,66],[500,66],[500,100],[598,122]];
for(var i=0;i<10;i++){var s=(i/10+u)%1,t=s*4,k=Math.floor(t),f=t-k;var p0=gp[k],p1=gp[k+1];ci(p0[0]+(p1[0]-p0[0])*f,p0[1]+(p1[1]-p0[1])*f,4.5,'#fff','#dc2626',1.8);}
// NDIR cell
rc(440,96,180,44,'rgba(254,226,226,0.25)','#475569',8);
ci(452,118,9,'#f97316');C.globalAlpha=0.3+0.2*Math.sin(2*Math.PI*u*4);ci(452,118,15,'#fdba74');C.globalAlpha=1;
C.strokeStyle='#ef4444';C.lineWidth=2;C.beginPath();for(var x=462;x<=604;x+=2){var a=1-0.5*(x-462)/142,yy=118+5*a*Math.sin((x-462)/8-u*2*Math.PI*8);if(x==462)C.moveTo(x,yy);else C.lineTo(x,yy);}C.stroke();
rc(604,104,12,28,'#1f2937',null,3);
L('IR source',452,84,11,'#c2410c','center',1);L('Detector',612,84,11,'#1f2937','center',1);
L('NDIR: CO2 absorbs IR at 4.26 µm',530,158,12,'#1f2733','center',1);
// readout
rc(440,180,180,104,'#f8fafc','#cbd5e1',10);
L('Less IR reaching detector',530,198,12,'#334155','center');
L('= more CO2 = higher TOC',530,216,12,'#334155','center');
var lev=0.55+0.08*Math.sin(2*Math.PI*u);
rc(456,234,148,14,'#e2e8f0',null,7);rc(456,234,148*lev,14,'#16a34a',null,7);ln(456+148*0.8,228,456+148*0.8,254,'#dc2626',2);
L('USP 643 limit 500 ppb',530,270,11,'#b91c1c','center',1);
// legend and steps
ci(30,318,5,'#16a34a');L('Organic carbon',42,318,12,'#1f2733','left');
rc(146,314,8,8,'#64748b',null,1);L('Inorganic carbon',160,318,12,'#1f2733','left');
ci(282,318,5,'#fff','#dc2626',1.8);L('CO2',294,318,12,'#1f2733','left');
L('Step 1 remove IC   Step 2 oxidise to CO2   Step 3 measure CO2',20,344,12,'#334155','left',1);
mk(1,160,py-52);mk(2,330,py-58);mk(3,212,py-92);mk(4,410,py-34);mk(5,466,138);mk(6,628,140);
}
