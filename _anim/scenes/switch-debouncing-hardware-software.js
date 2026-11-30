var PER=4.8,ph=0,tS=false,tR=false,Q=0,ang=0;
var BS=[[0.60,0.70],[0.78,0.84],[0.90,0.95],[1.00,1.03],[1.08,2.80]];
var BR=[[3.00,3.10],[3.18,3.24],[3.30,3.35],[3.40,3.43],[3.48,4.81]];
function inI(t,a){for(var i=0;i<a.length;i++)if(t>=a[i][0]&&t<a[i][1])return true;return false;}
var aS=-0.588,aR=0.588;
function angAt(t){if(t<0.40)return aR;if(t<0.60)return aR+(aS-aR)*sm((t-0.40)/0.20);if(t<1.08)return inI(t,BS)?aS:aS+0.12;
if(t<2.80)return aS;if(t<3.00)return aS+(aR-aS)*sm((t-2.80)/0.20);if(t<3.48)return inI(t,BR)?aR:aR-0.12;return aR;}
function upd(){}
function step(dt){ph=(ph+dt)%PER;tS=inI(ph,BS);tR=inI(ph,BR)||ph<0.40;Q=(ph>=0.60&&ph<3.00)?1:0;ang=angAt(ph);}
function nand(x,y){C.fillStyle='#eef2ff';C.strokeStyle='#3730a3';C.lineWidth=2;C.beginPath();C.moveTo(x,y-28);C.lineTo(x+28,y-28);C.arc(x+28,y,28,-Math.PI/2,Math.PI/2);C.lineTo(x,y+28);C.closePath();C.fill();C.stroke();ci(x+61,y,5,'#fff','#3730a3',2);L('NAND',x+24,y,11,'#3730a3','center',1);}
function res(x,y1,y2){ln(x,y1,x,y1+8,'#334155',2);rc(x-6,y1+8,12,y2-y1-16,'#fde68a','#92400e',2);ln(x,y2-8,x,y2,'#334155',2);}
function trace(y,col,fn,lab){L(lab,20,y-2,12,'#334155','left',1);var x0=170,w=440;C.strokeStyle=col;C.lineWidth=2.5;C.beginPath();var prev=null;
for(var i=0;i<=w;i++){var t=i/w*PER,v=fn(t),yy=v?y-10:y+6;if(prev===null)C.moveTo(x0+i,yy);else if(prev!=yy){C.lineTo(x0+i,prev);C.lineTo(x0+i,yy);}else C.lineTo(x0+i,yy);prev=yy;}C.stroke();}
function draw(){
L('Bounce slowed down; real bounce lasts about 1 to 20 ms',20,22,11,'#5b6576','left');
var px=70,py=155,lenB=72;
// ground
ln(px,py,px,185,'#334155',2.5);ln(px-14,185,px+14,185,'#334155',2.5);ln(px-9,191,px+9,191,'#334155',2);ln(px-4,197,px+4,197,'#334155',2);
// contacts
ci(130,105,5,'#334155');ci(130,205,5,'#334155');
var ex=px+lenB*Math.cos(ang),ey=py+lenB*Math.sin(ang);ln(px,py,ex,ey,'#b45309',5);ci(px,py,6,'#b45309');
if(tS)ci(130,105,9,'rgba(250,204,21,0.7)');if(tR)ci(130,205,9,'rgba(250,204,21,0.7)');
// lines to gates
ln(130,105,300,105,tS?'#dc2626':'#334155',2.5);ln(130,205,300,205,(tR)?'#dc2626':'#334155',2.5);
L('SET',150,92,12,'#334155','left',1);L('RESET',150,222,12,'#334155','left',1);
// pull ups
res(200,45,105);L('VCC',200,36,11,'#334155','center',1);ci(200,105,3.5,'#334155');
res(240,150,205);L('VCC',240,141,11,'#334155','center',1);ci(240,205,3.5,'#334155');
// gates
nand(300,120);nand(300,190);
ln(300,105,300,105,'#334155',2);
// feedback
ln(366,120,430,120,'#334155',2.5);ln(390,120,390,160,'#334155',2);ln(390,160,285,160,'#334155',2);ln(285,160,285,175,'#334155',2);ln(285,175,300,175,'#334155',2);ci(390,120,3.5,'#334155');
ln(366,190,400,190,'#334155',2.5);ln(400,190,400,150,'#334155',2);ln(400,150,280,150,'#334155',2);ln(280,150,280,135,'#334155',2);ln(280,135,300,135,'#334155',2);
L('Q',440,120,15,'#1f2733','left',1);L('Q not',408,203,12,'#334155','left');
// LED on Q
ci(520,120,20,Q?'#22c55e':'#e5e7eb','#166534',2);if(Q){C.globalAlpha=.3;ci(520,120,32,'#86efac');C.globalAlpha=1;}ln(458,120,500,120,'#334155',2.5);
L(Q?'Q = 1':'Q = 0',520,160,14,Q?'#16a34a':'#475569','center',1);
var bouncing=(ph>=0.60&&ph<1.08)||(ph>=3.00&&ph<3.48);
L(bouncing?'Contact bouncing':'Contact settled',540,195,12,bouncing?'#dc2626':'#475569','center',1);
L('Q changes once',540,214,12,'#16a34a','center',1);
// traces
trace(266,'#dc2626',function(t){return !inI(t,BS);},'SET pin (raw)');
trace(302,'#ea580c',function(t){return !(inI(t,BR)||t<0.40);},'RESET pin (raw)');
trace(338,'#16a34a',function(t){return t>=0.60&&t<3.00;},'Q output');
var cx=170+ph/PER*440;ln(cx,248,cx,350,'#1f2733',1.5,[4,4]);
mk(1,48,128);mk(2,222,70);mk(3,330,72);mk(4,150,264);mk(5,150,336);
}
