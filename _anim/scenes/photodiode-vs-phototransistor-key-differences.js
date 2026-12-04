var PER=4.8,ph=0,N=480,LI=[],PD=[],PT=[];
(function(){var a=0,b=0,dt=PER/N;for(var r=0;r<4;r++)for(var i=0;i<N;i++){var t=i*dt,l=(t%2.4)<1.2?1:0;a+=(l-a)*(1-Math.exp(-dt/0.02));b+=(l-b)*(1-Math.exp(-dt/0.28));LI[i]=l;PD[i]=a;PT[i]=b;}})();
function at(A,t){t=((t%PER)+PER)%PER;return A[Math.floor(t/PER*N)%N];}
function upd(){}
function step(dt){ph=(ph+dt)%PER;}
function photons(x0,x1,y,on){if(!on)return;for(var k=0;k<3;k++){var f=((T*1.2+k/3)%1),x=x0+(x1-x0)*f;C.strokeStyle='#eab308';C.lineWidth=2;C.beginPath();for(var j=0;j<=18;j+=2){var xx=x-18+j,yy=y+3*Math.sin(j/2.5);if(j==0)C.moveTo(xx,yy);else C.lineTo(xx,yy);}C.stroke();ar(x,y,x+8,y,'#eab308',2);}}
function flow(x1,y1,x2,y2,c,w,v){if(v<0.02)return;C.setLineDash([5,7]);C.lineDashOffset=-T*60*v;C.strokeStyle=c;C.lineWidth=w;C.beginPath();C.moveTo(x1,y1);C.lineTo(x2,y2);C.stroke();C.setLineDash([]);C.lineDashOffset=0;}
function led(x,y,on){if(on){C.globalAlpha=.3;ci(x,y,24,'#fde047');C.globalAlpha=1;}ci(x,y,13,on?'#facc15':'#e5e7eb','#a16207',2);L('LED',x,y+26,11,'#334155');}
function draw(){
L('Rise and fall times not to scale: nanoseconds vs microseconds shown slowed',20,22,11,'#5b6576','left');
var on=at(LI,ph)>0.5,pd=at(PD,ph),pt=at(PT,ph);
// row 1 photodiode
var y1=105;L('Photodiode',30,58,15,'#2563eb','left',1);
led(48,y1,on);photons(70,150,y1,on);
// diode symbol pointing up (reverse biased: cathode to +V)
var dx=175;C.fillStyle='#2563eb';C.beginPath();C.moveTo(dx-14,y1+12);C.lineTo(dx+14,y1+12);C.lineTo(dx,y1-12);C.closePath();C.fill();ln(dx-15,y1-12,dx+15,y1-12,'#2563eb',3);
ln(dx,y1-12,dx,y1-40,'#334155',2);ln(dx,y1+12,dx,y1+40,'#334155',2);
L('+V',dx+8,y1-44,11,'#334155','left');L('to amplifier',dx+8,y1+46,11,'#334155','left');
flow(dx+22,y1-30,dx+22,y1+30,'#2563eb',2,pd);
L(m(5*pd,1)+' µA',300,y1-8,15,'#2563eb','right',1);L('small, fast',300,y1+12,11,'#334155','right');
// row 2 phototransistor
var y2=255;L('Phototransistor',30,198,15,'#ea580c','left',1);
led(48,y2,on);photons(70,148,y2,on);
var tx=185;ci(tx,y2,30,'#fff7ed','#ea580c',2);
ln(tx-12,y2-16,tx-12,y2+16,'#ea580c',4);
ln(tx-12,y2-6,tx+8,y2-24,'#334155',2);ln(tx-12,y2+6,tx+8,y2+24,'#334155',2);ar(tx-2,y2+14,tx+7,y2+23,'#334155',2);
ln(tx+8,y2-24,tx+8,y2-50,'#334155',2);ln(tx+8,y2+24,tx+8,y2+50,'#334155',2);
L('C',tx+16,y2-40,11,'#334155','left',1);L('E',tx+16,y2+40,11,'#334155','left',1);
flow(tx+8,y2-50,tx+8,y2-26,'#ea580c',5,pt);flow(tx+8,y2+26,tx+8,y2+50,'#ea580c',5,pt);
L(m(1000*pt,0)+' µA',300,y2-8,15,'#ea580c','right',1);L('gain 200, slow',300,y2+12,11,'#334155','right');
// responsivity box
rc(20,318,280,34,'#f1f5f9','#cbd5e1',6);L('10 µW light → 5 µA, R = 5 ÷ 10 = 0.5 A/W',160,335,12,'#1f2733','center',1);
// scope traces
var gx=340,gw=280,win=2.4;
function trace(A,y,h,c,lab,sc){L(lab,gx,y-h-12,12,c,'left',1);ln(gx,y,gx+gw,y,'#cbd5e1',1);C.strokeStyle=c;C.lineWidth=2.5;C.beginPath();
 for(var i=0;i<=gw;i+=2){var t=ph-win+win*i/gw,v=at(A,t)*sc;var yy=y-h*v;if(i==0)C.moveTo(gx+i,yy);else C.lineTo(gx+i,yy);}C.stroke();ci(gx+gw,y-h*at(A,ph)*sc,4,c);}
trace(LI,105,40,'#ca8a04','Light input',1);
trace(PD,205,40,'#2563eb','Photodiode current, 5 µA (enlarged)',0.7);
trace(PT,320,60,'#ea580c','Phototransistor current, 1000 µA',1);
mk(1,48,y1-30);mk(2,dx-30,y1+26);mk(3,dx+40,y1-26);mk(4,tx-44,y2+34);mk(5,tx+36,y2-58);mk(6,605,248);
}
