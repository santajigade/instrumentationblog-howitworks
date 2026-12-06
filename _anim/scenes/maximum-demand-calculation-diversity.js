var PER=4.8,ph=0,MD=235/1.2;
// group load profiles over one day: each group peaks at its own demand at a different time
function bump(u,c,w){var d=Math.abs(u-c);d=Math.min(d,1-d);return d<w?0.5+0.5*Math.cos(Math.PI*d/w):0;}
var G=[['Motors',200,160,'#2563eb',0.30,0.28],['Lighting',50,45,'#f59e0b',0.80,0.22],['Sockets',60,30,'#16a34a',0.55,0.20]];
var BASE=[0,15,8];
function load(i,u,mb){var g=G[i],b=(i==0?mb:BASE[i]);return b+(g[2]-b)*bump(u,g[4],g[5]);}
function tot(u,mb){return load(0,u,mb)+load(1,u,mb)+load(2,u,mb);}
function peak(mb){var p=0;for(var k=0;k<2000;k++){var t=tot(k/2000,mb);if(t>p)p=t;}return p;}
// choose the motor base load so the combined peak equals the article's 195.8 kW
var lo=0,hi=160;for(var it=0;it<40;it++){var mid=(lo+hi)/2;if(peak(mid)>MD)hi=mid;else lo=mid;}var MB=(lo+hi)/2;
var UPK=0;(function(){var p=0;for(var k=0;k<2000;k++){var t=tot(k/2000,MB);if(t>p){p=t;UPK=k/2000;}}})();
function upd(){}
function step(dt){ph=(ph+dt)%PER;}
function draw(){
var u=ph/PER;
L('One day of plant load compressed into 4.8 s; worked example from the article',20,22,11,'#5b6576','left');
// bars
var by=246,sc=0.74;
L('Group loads, kW',130,48,13,'#1f2733','center',1);
for(var i=0;i<3;i++){var g=G[i],x=44+i*80,v=load(i,u,MB);
 rc(x,by-g[1]*sc,46,g[1]*sc,'#f8fafc','#94a3b8',3);
 rc(x,by-v*sc,46,v*sc,g[3],null,3);
 ln(x-4,by-g[2]*sc,x+50,by-g[2]*sc,'#111827',2,[4,3]);
 L(g[0],x+23,by+13,11,'#334155','center',1);
 L(m(v,0)+' kW',x+23,by-g[1]*sc-10,11,g[3],'center',1);
 L(g[1]+' × '+(g[2]/g[1]).toFixed(1),x+23,by+28,11,'#475569','center');L('= '+g[2]+' kW',x+23,by+42,11,'#475569','center');}
L('Dashed line: group demand',140,70,11,'#334155','center');
// chart of total demand
var gx=290,gy=258,gw=320,gh=190,ymax=260;
function X(t){return gx+gw*t;}function Y(k){return gy-gh*k/ymax;}
L('Total plant load over one day',gx+gw/2,48,13,'#1f2733','center',1);
ln(gx,gy,gx+gw,gy,'#94a3b8',1.5);ln(gx,gy,gx,gy-gh,'#94a3b8',1.5);
[0,100,200].forEach(function(k){L(String(k),gx-6,Y(k),11,'#334155','right');ln(gx,Y(k),gx+gw,Y(k),'#eef2f7',1);});
L('kW',gx-6,Y(250),11,'#334155','right',1);
ln(gx,Y(235),gx+gw,Y(235),'#7c3aed',1.5,[5,4]);L('Sum of group demands 235 kW',gx+gw-2,Y(235)-9,11,'#7c3aed','right',1);
ln(gx,Y(MD),gx+gw,Y(MD),'#dc2626',1.5,[5,4]);
C.strokeStyle='#0f172a';C.lineWidth=2.5;C.beginPath();
for(var k=0;k<=200;k++){var t=k/200;if(t>u)break;var yy=Y(tot(t,MB));if(k==0)C.moveTo(X(t),yy);else C.lineTo(X(t),yy);}C.stroke();
var now=tot(u,MB);ci(X(u),Y(now),5,'#0f172a','#fff',1.5);
var seen=u>=UPK;if(seen)ci(X(UPK),Y(MD),6,'#dc2626','#fff',2);
L('Maximum demand 195.8 kW',gx+6,Y(MD)-9,11,'#dc2626','left',1);
L('Now '+m(now,1)+' kW',gx+gw-2,gy-10,12,'#0f172a','right',1);
L('Time of day',gx+gw/2,gy+14,11,'#334155','center');
// result strip
rc(20,304,600,46,'#f1f5f9','#cbd5e1',8);
L('Groups peak at different times, so diversity = 235 ÷ 195.8 = 1.2',320,318,12,'#1f2733','center',1);
L('Maximum demand 195.8 kW ÷ 0.85 power factor = 230.4 kVA',320,338,12,'#1f2733','center');
mk(1,26,by-100*sc);mk(2,44+80*2+60,by-30*sc);mk(3,gx+22,Y(235)-14);mk(4,X(UPK),Y(MD)+32);mk(5,606,327);
}
