var PER=4.8,ph=0,P=0,tripped=false,sdv=1,bdv=0,stage=0;
function pr(t){if(t<2.2)return 60+40*sm(t/2.2);if(t<4.0)return 100-78*sm((t-2.2)/1.8);return 22+38*sm((t-4.0)/0.8);}
function upd(){}
function step(dt){ph=(ph+dt)%PER;P=pr(ph);tripped=ph>=1.55&&ph<4.0;
sdv=ph<1.7?1:(ph<2.2?1-sm((ph-1.7)/0.5):(ph<4.1?0:sm((ph-4.1)/0.5)));
bdv=ph<1.8?0:(ph<2.2?sm((ph-1.8)/0.4):(ph<4.0?1:1-sm((ph-4.0)/0.4)));
stage=ph<1.2?0:ph<1.55?1:ph<1.7?2:ph<2.2?3:ph<4.0?4:5;}
function valve(x,y,open,c,lab,sub){var g=open;C.fillStyle=c;C.beginPath();C.moveTo(x-16,y-11);C.lineTo(x,y);C.lineTo(x-16,y+11);C.closePath();C.fill();C.beginPath();C.moveTo(x+16,y-11);C.lineTo(x,y);C.lineTo(x+16,y+11);C.closePath();C.fill();
ln(x,y,x,y-22,'#334155',2);rc(x-11,y-34,22,12,'#e2e8f0','#334155',3);
if(lab){L(lab,x,y+24,12,'#1f2733','center',1);L(open>0.5?'OPEN':'CLOSED',x,y+39,11,open>0.5?'#16a34a':'#dc2626','center',1);}}
function draw(){
L('Sequence compressed; plant reset and restart shown at the end of the loop',20,22,11,'#5b6576','left');
var vx=180,vy=95,vw=120,vh=190;
// inlet line and SDV
ln(20,vy+150,vx,vy+150,'#64748b',8);
if(sdv>0.05){C.setLineDash([8,10]);C.lineDashOffset=-T*50*sdv;ln(20,vy+150,vx,vy+150,'#3b82f6',3,[8,10]);C.setLineDash([]);C.lineDashOffset=0;}
valve(85,vy+150,sdv,'#0f766e','SDV, fail closed','');
// top outlet to flare and BDV
ln(vx+vw/2,vy,vx+vw/2,62,'#64748b',8);ln(vx+vw/2,62,400,62,'#64748b',8);
if(bdv>0.05){C.setLineDash([8,10]);C.lineDashOffset=-T*60*bdv;ln(vx+vw/2,62,400,62,'#f97316',3,[8,10]);C.setLineDash([]);C.lineDashOffset=0;}
valve(330,62,bdv,'#b45309','','');L('BDV, fail open: '+(bdv>0.5?'OPEN':'CLOSED'),372,96,11,bdv>0.5?'#16a34a':'#dc2626','center',1);
L('To flare',398,46,11,'#334155','right',1);
if(bdv>0.3){C.globalAlpha=0.5+0.3*Math.sin(T*12);C.fillStyle='#f97316';C.beginPath();C.moveTo(408,62);C.quadraticCurveTo(420,46,414,34);C.quadraticCurveTo(428,48,422,62);C.closePath();C.fill();C.globalAlpha=1;}
// vessel colored by pressure
var hot=clamp((P-60)/40,0,1);
rc(vx,vy,vw,vh,'rgb('+Math.round(219+30*hot)+','+Math.round(234-120*hot)+','+Math.round(254-150*hot)+')','#334155',18);
L('Vessel',vx+vw/2,vy+vh/2-10,14,'#1f2733','center',1);L('Pressure '+m(P,0)+' %',vx+vw/2,vy+vh/2+12,13,'#1f2733','center',1);
// three transmitters on the right of the vessel
var off=[3,0,-9],nm=['PT A','PT B','PT C'],votes=0;
for(var i=0;i<3;i++){var y=vy+30+i*58,rd=clamp(P+off[i],0,100),hi=rd>=90;if(hi)votes++;
 ln(vx+vw,y,vx+vw+18,y,'#334155',2);ci(vx+vw+34,y,15,hi?'#fee2e2':'#fff','#334155',2);L(nm[i],vx+vw+34,y,9,'#1f2733','center',1);
 rc(vx+vw+56,y-7,60,14,'#e2e8f0',null,7);rc(vx+vw+56,y-7,60*rd/100,14,hi?'#dc2626':'#2563eb',null,7);ln(vx+vw+56+54,y-11,vx+vw+56+54,y+11,'#dc2626',2);
 ln(vx+vw+120,y,436,y,'#94a3b8',1.5,[3,4]);}
L('Trip',vx+vw+110,vy+30+2*58+20,10,'#dc2626','center',1);
// logic solver
var lx=436,ly=110,lw=184,lh=150,tr=votes>=2||tripped;
rc(lx,ly,lw,lh,tr?'#fef2f2':'#f0fdf4',tr?'#dc2626':'#16a34a',10);
L('Safety logic solver',lx+lw/2,ly+22,13,'#1f2733','center',1);
L('2oo3 voting: '+votes+' of 3 high',lx+lw/2,ly+50,12,'#334155','center');
L(tr?'TRIP':'NORMAL',lx+lw/2,ly+84,20,tr?'#dc2626':'#16a34a','center',1);
L(tr?'Outputs de energised':'Outputs energised',lx+lw/2,ly+118,12,'#334155','center');
// output lines to valves
var oc=tr?'#dc2626':'#16a34a';
C.setLineDash([5,5]);C.strokeStyle=oc;C.lineWidth=1.8;C.beginPath();C.moveTo(lx+20,ly+lh);C.lineTo(lx+20,300);C.lineTo(140,300);C.lineTo(140,217);C.lineTo(96,217);C.stroke();
C.beginPath();C.moveTo(lx+60,ly);C.lineTo(lx+60,80);C.lineTo(346,80);C.lineTo(346,72);C.stroke();C.setLineDash([]);
// sequence strip
var st=['Deviation','2oo3 vote','Logic trips','Valves move','Safe state','Reset'],sx=20,sw=100;
for(var i=0;i<6;i++){var a=i==stage;rc(sx+i*sw+2,316,sw-6,30,a?'#1e3a8a':'#e2e8f0',null,6);L(st[i],sx+i*sw+sw/2-1,331,11,a?'#fff':'#334155','center',1);}
mk(1,vx+vw+34,vy+59);mk(2,lx+lw-14,ly-14);mk(3,48,212);mk(4,302,40);mk(5,vx+20,vy+20);mk(6,606,300);
}
