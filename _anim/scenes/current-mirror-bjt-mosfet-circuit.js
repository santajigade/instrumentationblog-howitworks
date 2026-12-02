var PER=4.8,ph=0,RL=6,Io=1,V2=6;
function upd(){}
function step(dt){ph=(ph+dt)%PER;var u=ph/PER;RL=6-5*Math.cos(2*Math.PI*u);var a=0.9804;Io=a*1.113/(1+a*RL/100);V2=12-Io*RL;}
function zig(x,y1,y2,c){C.strokeStyle=c||'#334155';C.lineWidth=2.5;C.beginPath();C.moveTo(x,y1);var n=6,h=(y2-y1)/n;for(var i=0;i<n;i++){C.lineTo(x+(i%2?-9:9),y1+h*(i+0.5));}C.lineTo(x,y2);C.stroke();}
function tr(xb,dir,lab){var c='#334155';ln(xb,192,xb,228,c,4);
 ln(xb,201,xb+dir*26,180,c,2.5);ln(xb,219,xb+dir*26,240,c,2.5);
 var ex=xb+dir*26,ey=240,a=Math.atan2(ey-219,ex-xb);C.fillStyle=c;C.beginPath();C.moveTo(ex,ey);C.lineTo(ex-9*Math.cos(a-.4),ey-9*Math.sin(a-.4));C.lineTo(ex-9*Math.cos(a+.4),ey-9*Math.sin(a+.4));C.closePath();C.fill();
 L(lab,xb-dir*4,252,13,'#1f2733',dir>0?'right':'left',1);}
function gnd(x,y){ln(x-12,y,x+12,y,'#334155',2.5);ln(x-7,y+5,x+7,y+5,'#334155',2);ln(x-3,y+10,x+3,y+10,'#334155',2);}
function dots(pts,col){var tot=0,seg=[];for(var i=1;i<pts.length;i++){var d=Math.hypot(pts[i][0]-pts[i-1][0],pts[i][1]-pts[i-1][1]);seg.push(d);tot+=d;}
 var off=(ph/PER)*24*8%24;for(var s=off;s<tot;s+=24){var r=s,k=0;while(k<seg.length&&r>seg[k]){r-=seg[k];k++;}if(k>=seg.length)break;var f=r/seg[k];ci(pts[k][0]+(pts[k+1][0]-pts[k][0])*f,pts[k][1]+(pts[k+1][1]-pts[k][1])*f,3.5,col);}}
function draw(){
L('Current shown as moving dots (conventional flow); BJT example from the article',20,22,11,'#5b6576','left');
var xa=110,xb=270,c='#334155';
// rails
ln(70,60,320,60,c,3);L('VCC = 12 V',70,46,13,'#1f2733','left',1);
// R ref
ln(xa,60,xa,80,c,2.5);zig(xa,80,140,'#b45309');ln(xa,140,xa,180,c,2.5);L('R 11.3 kΩ',xa-16,110,12,'#b45309','right',1);
// load
ln(xb,60,xb,80,c,2.5);zig(xb,80,140,'#7c3aed');ln(xb,140,xb,180,c,2.5);ar(xb-22,132,xb+22,88,'#7c3aed',2);
L('RL '+m(RL,1)+' kΩ',xb+28,110,12,'#7c3aed','left',1);
// transistors
tr(xa+26,-1,'Q1');tr(xb-26,1,'Q2');
// diode connection and shared base
ln(xa,165,160,165,c,2.5);ln(160,165,160,210,c,2.5);ln(xa+26,210,xb-26,210,'#0f766e',3);ci(160,210,4,'#0f766e');
L('VBE shared',190,226,12,'#0f766e','center',1);
// emitters to ground
ln(xa,240,xa,300,c,2.5);ln(xb,240,xb,300,c,2.5);ln(xa,300,xb,300,c,2.5);ln(190,300,190,308,c,2.5);gnd(190,308);
// flowing current
dots([[xa,60],[xa,180],[xa+26,201],[xa+26,219],[xa,240],[xa,298]],'#ea580c');
dots([[xb,60],[xb,180],[xb-26,201],[xb-26,219],[xb,240],[xb,298]],'#2563eb');
// readouts
L('Iref = (12 − 0.7) ÷ 11.3 kΩ = 1.00 mA',40,330,13,'#ea580c','left',1);
L('Iout = '+m(Io,3)+' mA   VCE2 = '+m(V2,1)+' V',40,350,13,'#2563eb','left',1);
// graph
var gx=390,gy=270,gw=220,gh=180,vm=12,im=1.2;
function X(v){return gx+gw*v/vm;}function Y(i){return gy-gh*i/im;}
rc(gx,gy-gh,X(0.3)-gx,gh,'#fee2e2',null);
ln(gx,gy,gx+gw,gy,'#64748b',1.5);ln(gx,gy,gx,gy-gh-8,'#64748b',1.5);
L('VCE2 (V)',gx+gw,gy+30,12,'#334155','right');L('Iout (mA)',gx-4,gy-gh-16,12,'#334155','left');
for(var v=0;v<=12;v+=4)L(String(v),X(v),gy+13,11,'#5b6576');
L('1.0',gx-6,Y(1),11,'#5b6576','right');L('0.5',gx-6,Y(0.5),11,'#5b6576','right');
ln(gx,Y(1),gx+gw,Y(1),'#ea580c',1.5,[5,4]);L('Iref',gx+gw-2,Y(1)+14,11,'#ea580c','right',1);
C.strokeStyle='#2563eb';C.lineWidth=3;C.beginPath();
for(var v=0;v<=12;v+=0.1){var i=v<0.3?0.976*v/0.3:0.9804*(1+(v-0.7)/100);if(v==0)C.moveTo(X(v),Y(i));else C.lineTo(X(v),Y(i));}C.stroke();
ci(X(V2),Y(Io),7,'#2563eb','#fff',2);
L('Saturation below 0.3 V',gx+10,gy-16,11,'#b91c1c','left');
L('Nearly flat: Iout ≈ Iref',gx+gw/2+10,Y(1)+62,12,'#1f2733','center',1);L('small slope = Early effect',gx+gw/2+10,Y(1)+80,11,'#5b6576','center');
mk(1,xa+26,96);mk(2,xa-30,212);mk(3,212,196);mk(4,xb+20,212);mk(5,xb+22,156);mk(6,X(V2),Y(Io)-24);
}
