var PER=4.8,ph=0,u=0,pair=0,on=false,sv=0;
function upd(){}
function step(dt){ph=(ph+dt)%PER;u=ph/PER;var k=Math.floor(u*12),uc=(k+0.5)/12,s=Math.sin(2*Math.PI*uc);sv=s;pair=s>0?1:2;on=Math.abs(u-uc)<Math.abs(s)/24;}
function path(pts,col){C.strokeStyle=col;C.lineWidth=4;C.setLineDash([7,7]);C.lineDashOffset=-ph*70;C.beginPath();C.moveTo(pts[0][0],pts[0][1]);for(var i=1;i<pts.length;i++)C.lineTo(pts[i][0],pts[i][1]);C.stroke();C.setLineDash([]);C.lineDashOffset=0;}
function sw(x,y1,y2,closed,name,right){ln(x,y1,x,y1+12,'#334155',2.5);ln(x,y2-12,x,y2,'#334155',2.5);ci(x,y1+12,3,'#334155');ci(x,y2-12,3,'#334155');
var dx=right?-18:18;if(closed)ln(x,y1+12,x,y2-12,'#16a34a',4);else ln(x,y2-12,x+dx,y1+16,'#94a3b8',3);
L(name,x+(right?-30:30),(y1+y2)/2,13,closed?'#16a34a':'#475569','center',1);}
function draw(){
L('One 50 Hz cycle slowed to 4.8 s; only 12 pulses shown',20,22,11,'#5b6576','left');
var xl=100,xr=320,yt=70,yb=300,yc=180;
// rails and battery
ln(40,yt,xr,yt,'#334155',2.5);ln(40,yb,xr,yb,'#334155',2.5);ln(40,yt,40,170,'#334155',2.5);ln(40,200,40,yb,'#334155',2.5);
ln(24,170,56,170,'#1f2937',3);ln(32,182,48,182,'#1f2937',5);ln(24,192,56,192,'#1f2937',3);ln(32,200,48,200,'#1f2937',5);
L('+',62,160,13,'#dc2626','left',1);L('DC',40,322,12,'#334155','center',1);L('input',40,337,12,'#334155');
var a=on&&pair==1,b=on&&pair==2;
// current path
// legs
ln(xl,yt,xl,100,'#334155',2.5);ln(xl,150,xl,250,'#334155',2.5);ln(xl,288,xl,yb,'#334155',2.5);
ln(xr,yt,xr,100,'#334155',2.5);ln(xr,150,xr,250,'#334155',2.5);ln(xr,288,xr,yb,'#334155',2.5);
sw(xl,100,150,a,'S1',false);sw(xl,250,288,b,'S3',false);sw(xr,100,150,b,'S2',true);sw(xr,250,288,a,'S4',true);
// load branch with LC filter
ln(xl,yc,118,yc,'#334155',2.5);
C.strokeStyle='#7c3aed';C.lineWidth=2.5;C.beginPath();for(var i=0;i<4;i++){C.arc(128+i*12,yc,6,Math.PI,0,false);}C.stroke();
ln(166,yc,200,yc,'#334155',2.5);rc(200,yc-15,62,30,'#fef3c7','#b45309',5);L('Load',231,yc,13,'#92400e','center',1);ln(262,yc,xr,yc,'#334155',2.5);
ln(180,yc,180,232,'#334155',2);ln(180,232,226,232,'#334155',2);ln(226,220,226,244,'#7c3aed',3);ln(234,220,234,244,'#7c3aed',3);ln(234,232,290,232,'#334155',2);ln(290,232,290,yc,'#334155',2);
ci(180,yc,3.5,'#334155');ci(290,yc,3.5,'#334155');ci(xl,yc,3.5,'#334155');ci(xr,yc,3.5,'#334155');
L('L',146,yc-16,12,'#7c3aed','center',1);L('C',246,250,12,'#7c3aed','left',1);
if(a)path([[40,yt],[xl,yt],[xl,yc],[xr,yc],[xr,yb],[40,yb]],'rgba(22,163,74,0.55)');
if(b)path([[40,yt],[xr,yt],[xr,yc],[xl,yc],[xl,yb],[40,yb]],'rgba(37,99,235,0.55)');
rc(200,yc-15,62,30,'#fef3c7','#b45309',5);L('Load',231,yc,13,'#92400e','center',1);
if(a)ar(205,207,255,207,'#16a34a',2.5);if(b)ar(255,207,205,207,'#2563eb',2.5);
// graph
var gx=370,gw=250,g0=170,amp=60;
L('Bridge output and filtered sine',gx+gw/2,72,13,'#1f2733','center',1);
ln(gx,g0,gx+gw,g0,'#94a3b8',1.5);ln(gx,g0-amp-12,gx,g0+amp+12,'#94a3b8',1.5);
L('+Vdc',gx-6,g0-amp,11,'#334155','right');L('0',gx-6,g0,11,'#334155','right');L('−Vdc',gx-6,g0+amp,11,'#334155','right');
for(var k=0;k<12;k++){var uc=(k+0.5)/12,s=Math.sin(2*Math.PI*uc),w=Math.abs(s)/12*gw,xc=gx+uc*gw,yy=s>0?g0-amp:g0+amp;
rc(xc-w/2,Math.min(yy,g0),w,amp,s>0?'rgba(22,163,74,0.35)':'rgba(37,99,235,0.35)',s>0?'#16a34a':'#2563eb');}
C.strokeStyle='#ea580c';C.lineWidth=3;C.beginPath();for(var i=0;i<=gw;i+=3){var yy=g0-amp*Math.sin(2*Math.PI*i/gw);if(i==0)C.moveTo(gx+i,yy);else C.lineTo(gx+i,yy);}C.stroke();
var cx=gx+u*gw;ln(cx,g0-amp-12,cx,g0+amp+12,'#1f2733',1.5,[4,4]);ci(cx,g0-amp*Math.sin(2*Math.PI*u),5,'#ea580c','#fff',2);
rc(gx,262,14,10,'rgba(22,163,74,0.35)','#16a34a');L('PWM pulses from H bridge',gx+20,267,12,'#334155','left');
ln(gx,288,gx+14,288,'#ea580c',3);L('50 Hz sine after LC filter',gx+20,288,12,'#334155','left');
L(pair==1?'Positive half: S1 and S4 switch':'Negative half: S2 and S3 switch',gx+gw/2,318,13,pair==1?'#16a34a':'#2563eb','center',1);
L(on?'Pulse ON: current flows through load':'Between pulses: pair OFF',gx+gw/2,340,12,'#475569');
mk(1,64,232);mk(2,xl+30,82);mk(3,146,148);mk(4,231,150);mk(5,gx+gw-12,95);
}
