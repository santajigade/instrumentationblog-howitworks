var PER=4.8,ph=0;
function upd(){}
function step(dt){ph=(ph+dt)%PER;}
// moving current dots along a polyline, whole cycles per 4.8 s
function dots(pts,col,n){var Ls=[],tot=0;for(var i=1;i<pts.length;i++){var d=Math.hypot(pts[i][0]-pts[i-1][0],pts[i][1]-pts[i-1][1]);Ls.push(d);tot+=d;}
 var gap=tot/n;for(var k=0;k<n;k++){var s=((ph/PER)*gap*2+k*gap)%tot;for(var i=0;i<Ls.length;i++){if(s<=Ls[i]){var f=s/Ls[i];ci(pts[i][0]+(pts[i+1][0]-pts[i][0])*f,pts[i][1]+(pts[i+1][1]-pts[i][1])*f,2.8,col);break;}s-=Ls[i];}}}
function draw(){
L('Simplified: one 2 wire 4 to 20 mA loop per instrument, current dots slowed',20,22,11,'#5b6576','left');
var TX=['FT 101','PT 102','LT 103','TT 104'],TY=[80,150,220,290];
var w=2*Math.PI*ph/PER;
var MA=[12+6*Math.sin(w),8+4*Math.sin(w+1.6),16+3*Math.sin(w+3.1),10+5*Math.sin(w+4.4)];
var ty=[];for(var r=0;r<14;r++)ty.push(92+r*16);
var XV=[190,176,162,148],YB=[334,340,346,352],GX=[226,240,254,268];
// junction box and terminal strip
rc(210,58,190,262,'#f1f5f9','#475569',8);L('Field junction box',305,46,12,'#1f2733','center',1);
rc(296,80,42,228,'#e2e8f0','#94a3b8',3);
for(var r=0;r<14;r++){var yy=ty[r];rc(300,yy-6,34,12,r>=12?'#fef3c7':(r%3==2?'#d1fae5':'#fff'),'#94a3b8',2);
 L(r>=12?'SP':(r%3==0?'+':(r%3==1?'−':'S')),317,yy,10,'#334155','center',1);}
for(var g=0;g<4;g++)rc(GX[g]-5,320,10,10,'#64748b');
L('Field instruments',62,46,12,'#1f2733','center',1);
for(var i=0;i<4;i++){var y=TY[i],gx=GX[i],r0=i*3,mid=ty[r0+1];
 rc(24,y-18,76,36,'#e0ecff','#1e3a8a',6);L(TX[i],62,y-6,11,'#1e3a8a','center',1);L(m(MA[i],1)+' mA',62,y+8,11,'#334155','center');
 C.strokeStyle='#334155';C.lineWidth=4;C.lineJoin='round';C.beginPath();C.moveTo(100,y);C.lineTo(XV[i],y);C.lineTo(XV[i],YB[i]);C.lineTo(gx,YB[i]);C.lineTo(gx,mid+18);C.stroke();
 ln(gx,mid+18,300,ty[r0],'#dc2626',1.5);ln(gx,mid+18,300,ty[r0+1],'#111827',1.5);ln(gx,mid+18,300,ty[r0+2],'#16a34a',1.3,[2,2]);}
// cores to the multicore cable
for(var r=0;r<14;r++){var yy=ty[r],col=r>=12?'#ca8a04':(r%3==0?'#dc2626':(r%3==1?'#111827':'#16a34a')),d=(r%3==2&&r<12)?[2,2]:null;
 ln(334,yy,366,yy,col,1.3,d);ln(366,yy,400,190,col,1.1,d);}
rc(400,182,124,16,'#334155',null,8);L('Multicore cable',462,170,11,'#334155','center',1);
L('SP = spare pair',406,318,11,'#92400e','left',1);
// marshalling cabinet
rc(524,90,96,200,'#eef2ff','#4338ca',8);L('Marshalling',572,108,12,'#3730a3','center',1);L('cabinet',572,124,12,'#3730a3','center',1);
L('to DCS or PLC',572,146,11,'#3730a3','center');
for(var i=0;i<4;i++){var yy=172+i*24;rc(538,yy-8,68,16,'#fff','#6366f1',3);L('AI '+(i+1)+'  '+TX[i].split(' ')[1],572,yy,11,'#3730a3','center',1);}
// loop current dots from the system side out to each instrument
for(var i=0;i<4;i++){var gx=GX[i],r0=i*3,mid=ty[r0+1];
 dots([[400,190],[366,ty[r0]],[300,ty[r0]],[gx,mid+18],[gx,YB[i]],[XV[i],YB[i]],[XV[i],TY[i]],[100,TY[i]]],'#ef4444',7);}
mk(1,12,80);mk(2,296,338);mk(3,352,72);mk(4,284,300);mk(5,462,214);mk(6,606,72);
}
