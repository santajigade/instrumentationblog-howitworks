var PER=4.8,ph=0,lev=0,dfl=0,trip=false;
function upd(){}
function step(dt){ph=(ph+dt)%PER;var t=ph;if(t<1.6)lev=sm(t/1.6);else if(t<2.6)lev=1;else if(t<4.2)lev=1-sm((t-2.6)/1.6);else lev=0;
var ly=300-200*lev;dfl=14*clamp((200-ly)/60,0,1);trip=dfl>8;}
function draw(){
L('Membrane movement enlarged',20,22,11,'#5b6576','left');
var ly=300-200*lev;
// silo
C.save();C.beginPath();C.moveTo(60,40);C.lineTo(300,40);C.lineTo(300,300);C.lineTo(200,345);C.lineTo(160,345);C.lineTo(60,300);C.closePath();C.clip();
var top=ly-(ph<1.6?14:4)*lev;
C.fillStyle='#d6b98c';C.beginPath();C.moveTo(55,ly);C.quadraticCurveTo(180,top-10,305,ly);C.lineTo(305,350);C.lineTo(55,350);C.closePath();C.fill();
C.fillStyle='#a8834f';for(var i=0;i<300;i++){var h1=Math.sin(i*12.9898)*43758.5453,h2=Math.sin(i*78.233)*12345.678;h1-=Math.floor(h1);h2-=Math.floor(h2);var x=62+h1*236,y=45+h2*300;if(y>ly+5)ci(x,y,2.2,'#a8834f');}
C.restore();
C.strokeStyle='#334155';C.lineWidth=4;C.beginPath();C.moveTo(60,40);C.lineTo(60,300);C.lineTo(160,345);C.moveTo(300,40);C.lineTo(300,145);C.moveTo(300,195);C.lineTo(300,300);C.lineTo(200,345);C.stroke();
// inlet stream while filling
if(ph<1.6){for(var k=0;k<8;k++){var yy=30+((ph*200+k*25)%(Math.max(20,top-30)));ci(180+((k*7)%10)-5,yy,3,'#a8834f');}}
// outlet while emptying
if(ph>=2.6&&ph<4.2){for(var k=0;k<4;k++){var yy=345+((ph*80+k*5)%15);ci(180+((k*5)%8)-4,yy,2.6,'#a8834f');}}
L('Silo',90,58,13,'#334155','left',1);
// membrane
// housing
rc(300,128,124,84,'#f1f5f9','#334155',6);
C.strokeStyle='#0d9488';C.lineWidth=6;C.beginPath();C.moveTo(300,145);C.quadraticCurveTo(300+2*dfl,170,300,195);C.stroke();
var pxp=303+dfl;rc(pxp,152,6,36,'#64748b');ln(pxp+6,170,350+dfl,170,'#475569',4);
// microswitch
rc(360,148,52,44,'#1f2937',null,5);L('Micro',386,162,11,'#fff','center',1);L('switch',386,176,11,'#fff','center',1);
var plx=352+dfl;rc(plx,165,10,10,'#f59e0b');
// signal
ln(412,160,470,160,'#334155',2);ln(412,180,470,180,'#334155',2);
L(trip?'Contact closed':'Contact open',366,230,12,trip?'#16a34a':'#475569','center',1);
ci(520,170,24,trip?'#ef4444':'#e5e7eb','#7f1d1d',2);if(trip){C.globalAlpha=.3;ci(520,170,36,'#fca5a5');C.globalAlpha=1;}
ln(470,160,496,165,'#334155',2);ln(470,180,496,175,'#334155',2);
L(trip?'HIGH LEVEL':'Level below switch',520,215,13,trip?'#dc2626':'#475569','center',1);
L('to control system',520,234,11,'#334155','center');
// status
var msg=ph<1.6?'Material rising':ph<2.6?'Material presses membrane':ph<4.2?'Level falling, switch resets':'Vessel empty';
L(msg,520,90,13,'#1f2733','center',1);
L(dfl>0.5?'Membrane pushed inward':'Membrane in normal position',520,114,12,'#475569','center');
mk(1,286,128);mk(2,330,140);mk(3,420,138);mk(4,180,322);mk(5,555,150);
}
