var PER=4.8,ph=0,te=0,fault=false,open=false;
var CV=[['Standard inverse',0.14,0.02,'#2563eb'],['Very inverse',13.5,1,'#16a34a'],['Extremely inverse',80,2,'#dc2626']];
function tt(k,a,psm){return 0.1*k/(Math.pow(psm,a)-1);}
function upd(){}
var TSI=tt(0.14,0.02,10);
function step(dt){ph=(ph+dt)%PER;fault=ph>=0.8;te=fault?Math.min((ph-0.8)/8,TSI):0;open=ph>=0.8+TSI*8;}
function draw(){
L('Same 4000 A fault on three IEC curves at TMS 0.1; trip times slowed 8 times',20,22,11,'#5b6576','left');
// feeder
var fy=70;ln(30,fy,330,fy,'#334155',3);rc(18,fy-26,12,52,'#1f2937');L('Bus',24,fy+40,11,'#334155');
// breaker
rc(80,fy-16,44,32,open?'#fee2e2':'#dcfce7','#334155',4);
if(open){ln(88,fy+6,116,fy-10,'#dc2626',3);}else{ln(88,fy,116,fy,'#16a34a',3);}
L(open?'OPEN':'CLOSED',102,fy+30,11,open?'#dc2626':'#16a34a','center',1);
// CT
C.strokeStyle='#7c3aed';C.lineWidth=4;C.beginPath();C.ellipse(175,fy,9,20,0,0,2*Math.PI);C.stroke();
L('CT 400/1',175,fy-32,11,'#7c3aed','center',1);
// current flow
var I=open?0:(fault?4000:300);
if(I>0){C.setLineDash([6,8]);C.lineDashOffset=-T*(fault?120:30);C.strokeStyle=fault?'#ea580c':'#3b82f6';C.lineWidth=3;C.beginPath();C.moveTo(130,fy);C.lineTo(300,fy);C.stroke();C.setLineDash([]);C.lineDashOffset=0;}
// fault
if(fault&&!open){C.strokeStyle='#f59e0b';C.lineWidth=3;C.beginPath();C.moveTo(300,fy);C.lineTo(290,fy+14);C.lineTo(304,fy+14);C.lineTo(294,fy+32);C.stroke();L('Fault',318,fy+32,11,'#b45309','left',1);}
L('I = '+I+' A',330,fy-14,13,fault&&!open?'#ea580c':'#334155','right',1);
// CT secondary to relay
ln(175,fy+20,175,118,'#7c3aed',2,[4,3]);
rc(30,118,300,62,'#f1f5f9','#cbd5e1',8);
L('Pickup = 100 % × 400 A = 400 A',42,136,12,'#334155','left');
var psm=I/400;L('PSM = '+I+' ÷ 400 = '+m(psm,psm>0&&psm<1?2:0),42,158,13,'#1f2733','left',1);
L(fault&&!open?'Picked up':(open?'Cleared':'No pickup'),318,158,12,fault&&!open?'#ea580c':'#64748b','right',1);
// timer bars
for(var i=0;i<3;i++){var c=CV[i],tr=tt(c[1],c[2],10),y=204+i*50;
 L(c[0],30,y,12,c[3],'left',1);
 rc(30,y+10,200,16,'#e2e8f0',null,8);var f=clamp(te/tr,0,1);if(f>0)rc(30,y+10,200*f,16,c[3],null,8);
 var done=te>=tr-1e-6&&fault;
 L(done?'TRIP '+m(tr,tr<0.1?3:2)+' s':m(te,2)+' s',330,y+18,13,done?c[3]:'#334155','right',1);}
// graph
var gx=378,gy=320,gw=240,gh=230,lx0=0,lx1=Math.log10(30),ly0=Math.log10(0.05),ly1=1;
function X(p){return gx+gw*(Math.log10(p)-lx0)/(lx1-lx0);}function Y(t){return gy-gh*(Math.log10(t)-ly0)/(ly1-ly0);}
ln(gx,gy,gx+gw,gy,'#94a3b8',1.5);ln(gx,gy,gx,gy-gh,'#94a3b8',1.5);
[0.1,1,10].forEach(function(t){ln(gx-4,Y(t),gx+gw,Y(t),'#e2e8f0',1);L(t+' s',gx-6,Y(t),11,'#334155','right');});
[1,2,5,10,20].forEach(function(p){ln(X(p),gy,X(p),gy+4,'#94a3b8',1);L(String(p),X(p),gy+13,11,'#334155');});
L('PSM',gx+gw,gy+28,11,'#334155','right',1);L('Trip time',gx+4,gy-gh-12,11,'#334155','left',1);
for(var i=0;i<3;i++){var c=CV[i];C.save();C.beginPath();C.rect(gx,gy-gh,gw,gh);C.clip();C.strokeStyle=c[3];C.lineWidth=2.5;C.beginPath();
 for(var p=1.25;p<=30;p*=1.03){var yy=Y(tt(c[1],c[2],p));if(p==1.25)C.moveTo(X(p),yy);else C.lineTo(X(p),yy);}C.stroke();C.restore();}
ln(X(10),gy,X(10),gy-gh,'#475569',1.5,[4,4]);
if(fault){var ty=Y(Math.max(te,0.05));ln(gx,ty,gx+gw,ty,'#ea580c',2);}
for(var i=0;i<3;i++){var c=CV[i],tr=tt(c[1],c[2],10),hit=fault&&te>=tr-1e-6;ci(X(10),Y(tr),hit?7:5,hit?c[3]:'#fff',c[3],2);}
mk(1,102,fy-30);mk(2,196,fy+20);mk(3,272,fy+26);mk(4,312,134);mk(5,244,204);mk(6,X(10)+22,Y(0.15));
}
