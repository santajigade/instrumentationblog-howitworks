var PER=4.8,ph=0,st=0,fill=0,col='rgba(219,234,254,0.6)',drop=-1;
var STEPS=['Sample intake','Acid molybdate','Remove phosphate','Reduce to blue','Measure absorbance','Compute result'];
function mix(a,b,t){return [a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t];}
function upd(){}
function step(dt){ph=(ph+dt)%PER;var t=ph;var clr=[224,242,254],yel=[253,224,71],blu=[96,165,250];var c=clr;drop=-1;
if(t<0.6){st=0;fill=sm(t/0.6);}else if(t<1.2){st=0;fill=1;}
else if(t<2.0){st=1;fill=1;c=mix(clr,yel,sm((t-1.2)/0.6));drop=t<1.7?0:-1;}
else if(t<2.6){st=2;fill=1;c=yel;drop=t<2.4?1:-1;}
else if(t<3.4){st=3;fill=1;c=mix(yel,blu,sm((t-2.6)/0.7));drop=t<3.0?2:-1;}
else if(t<3.9){st=4;fill=1;c=blu;}
else if(t<4.4){st=5;fill=1;c=blu;}
else{st=5;fill=1-sm((t-4.4)/0.4);c=blu;}
col='rgb('+Math.round(c[0])+','+Math.round(c[1])+','+Math.round(c[2])+')';}
function draw(){
L('Reaction times shortened; colour strength exaggerated',20,18,11,'#5b6576','left');
// reagent bottles
var names=['Molybdate','Citric acid','Reducer'],bc=['#fde047','#fef9c3','#93c5fd'];
for(var i=0;i<3;i++){var bx=70+i*70;L(names[i],bx+23,42,11,'#334155','center',1);rc(bx+16,52,14,8,'#64748b');rc(bx,58,46,40,bc[i],'#475569',6);
var tx=148+i*12;ln(bx+23,98,bx+23,112,'#94a3b8',2);ln(bx+23,112,tx,140,'#94a3b8',2);ln(tx,140,tx,154,'#94a3b8',2);
if(drop==i){var f=(ph*2.5)%1;var dx=f<0.5?bx+23+(tx-bx-23)*f*2:tx,dy=f<0.5?112+28*f*2:140+14*(f-0.5)*2;ci(dx,dy,4.5,bc[i],'#475569',1.5);}}
// cuvette
var cx=130,cy=150,cw=60,chh=140;rc(cx,cy,cw,chh,'rgba(241,245,249,0.6)','#334155',4);
var h=chh*fill*0.92;rc(cx+3,cy+chh-3-h,cw-6,h,col,null,3);
// sample inlet and drain
ln(60,282,130,282,'#64748b',5);L('Sample in',60,300,11,'#334155','left',1);
if(ph<0.6){C.setLineDash([6,6]);C.lineDashOffset=-ph*60;ln(60,282,130,282,'#3b82f6',3,[6,6]);C.setLineDash([]);C.lineDashOffset=0;}
ln(190,282,250,282,'#64748b',5);L('Drain',250,300,11,'#334155','right',1);
if(ph>4.4){C.setLineDash([6,6]);C.lineDashOffset=-ph*60;ln(190,282,250,282,'#60a5fa',3,[6,6]);C.setLineDash([]);C.lineDashOffset=0;}
// photometer
var reading=(ph>=0.6&&ph<1.2)||(ph>=3.4&&ph<4.4);
rc(70,205,30,30,'#1f2937',null,4);L('LED',85,248,11,'#334155','center',1);
rc(220,205,30,30,'#1f2937',null,4);L('Detector',235,248,11,'#334155','center',1);
if(reading){var I=ph<1.2?0.9:0.55;C.globalAlpha=0.8;ln(100,220,130,220,'#ef4444',6);C.globalAlpha=I*0.8;ln(190,220,220,220,'#ef4444',6);C.globalAlpha=1;ci(85,220,7,'#fca5a5');}
// readout
rc(40,318,270,30,'#0f172a',null,6);
var txt='Filling cuvette';if(ph>=0.6&&ph<1.2)txt='Zero reading: A blank = 0.010';else if(ph>=1.2&&ph<3.4)txt='Colour developing';else if(ph>=3.4&&ph<3.9)txt='Sample A = 0.052';else if(ph>=3.9)txt='c = 0.042 ÷ 0.250 × 50 = 8.40 ppb';
L(txt,175,333,12,'#a7f3d0','center',1);
// steps
L('Molybdenum blue method',470,50,14,'#1f2733','center',1);
for(var i=0;i<6;i++){var y=80+i*38,act=i==st;rc(340,y,260,30,act?'#dbeafe':'#f8fafc',act?'#2563eb':'#cbd5e1',6);
ci(358,y+15,10,act?'#2563eb':'#94a3b8');L(String(i+1),358,y+16,12,'#fff','center',1);L(STEPS[i],376,y+15,13,act?'#1e3a8a':'#475569','left',act?1:0);}
L('Standard: A = 0.260 for 50 ppb',470,322,12,'#334155','center');
L('Result below a 20 ppb steam limit',470,342,12,'#16a34a','center',1);
mk(1,52,78);mk(2,206,135);mk(3,58,220);mk(4,262,220);mk(5,620,95);
}
