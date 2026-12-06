var PER=4.8,ph=0,q=0,dist=0,CQ=580/(0.6*4.8);
function upd(){}
function step(dt){ph=(ph+dt)%PER;var u=ph/PER;q=0.6+0.4*Math.sin(2*Math.PI*u);dist=CQ*(0.6*ph-0.4*PER/(2*Math.PI)*(Math.cos(2*Math.PI*u)-1));}
function draw(){
L('Flow swings between 20 % and 100 %; DP follows the square law',20,22,11,'#5b6576','left');
var cy=135,R=50,x1=30,x2=610,px=300;
pipe(x1,x2,cy,R);
// flow particles: speed rises through the bore
var D=2*R,d=R;
for(var k=0;k<34;k++){
 var row=(k%6)-2.5,base=(k*53)%580;
 var x=x1+((base+dist)%580);
 var spread=R*0.8;
 var near=Math.exp(-Math.pow((x-(px+40))/70,2));
 var yy=cy+row*(spread/2.8)*(1-0.55*near);
 if(x>px-6&&x<px+6)continue;
 ci(x,yy,3,'#3b82f6');
}
// vena contracta outline
C.strokeStyle='rgba(37,99,235,0.45)';C.lineWidth=1.5;C.setLineDash([4,4]);
C.beginPath();C.moveTo(px-120,cy-R+6);C.quadraticCurveTo(px-10,cy-d/2-4,px+45,cy-d/2+6);C.quadraticCurveTo(px+140,cy-d/2+14,px+260,cy-R+6);C.stroke();
C.beginPath();C.moveTo(px-120,cy+R-6);C.quadraticCurveTo(px-10,cy+d/2+4,px+45,cy+d/2-6);C.quadraticCurveTo(px+140,cy+d/2-14,px+260,cy+R-6);C.stroke();
C.setLineDash([]);
// orifice plate with downstream bevel
C.fillStyle='#475569';
C.beginPath();C.moveTo(px-4,cy-R-14);C.lineTo(px+4,cy-R-14);C.lineTo(px+4,cy-d/2-6);C.lineTo(px+1,cy-d/2);C.lineTo(px-4,cy-d/2);C.closePath();C.fill();
C.beginPath();C.moveTo(px-4,cy+R+14);C.lineTo(px+4,cy+R+14);C.lineTo(px+4,cy+d/2+6);C.lineTo(px+1,cy+d/2);C.lineTo(px-4,cy+d/2);C.closePath();C.fill();
// D and d dimensions
ar(55,cy,55,cy-R+2,'#0f766e',1.5);ar(55,cy,55,cy+R-2,'#0f766e',1.5);L('D',70,cy,14,'#0f766e','center',1);
ar(px-18,cy,px-18,cy-d/2+2,'#b45309',1.5);ar(px-18,cy,px-18,cy+d/2-2,'#b45309',1.5);L('d',px-32,cy,14,'#b45309','center',1);
// taps and DP transmitter
var hx=px-60,lx=px+60,ty=cy-R-12;
ln(hx,ty,hx,50,'#334155',2.5);ln(lx,ty,lx,50,'#334155',2.5);
ln(hx,50,px-26,50,'#334155',2.5);ln(lx,50,px+26,50,'#334155',2.5);
rc(px-26,34,52,32,'#1e3a8a',null,6);L('DP',px,50,13,'#fff','center',1);
L('HP',hx+15,64,11,'#334155','center',1);L('LP',lx-15,64,11,'#334155','center',1);
// pressure profile along pipe
var gx0=40,gx1=600,gy0=300,gh=78;
ln(gx0,gy0,gx1,gy0,'#94a3b8',1);
L('Pressure along the pipe',gx0,gy0-gh-10,11,'#5b6576','left');
var dp=q*q,drop=gh*0.85*dp,perm=drop*0.45;
C.strokeStyle='#dc2626';C.lineWidth=2.5;C.beginPath();
for(var x=gx0;x<=gx1;x+=4){
 var p;var s=x-(px);
 if(s<-20)p=0;else if(s<45)p=drop*sm((s+20)/65);else p=drop-(drop-perm)*sm((s-45)/220);
 var y=gy0-gh+p;if(x==gx0)C.moveTo(x,y);else C.lineTo(x,y);}
C.stroke();
ln(px+45,gy0-gh,px+45,gy0-gh+drop,'#7c3aed',1.5,[3,3]);
// readout panel
rc(440,308,180,44,'#f6f8fc','#dde3ee',8);
L('Flow '+Math.round(q*100)+' %',530,322,13,'#1f2733','center',1);
L('ΔP '+Math.round(dp*100)+' % of range',530,340,12,'#7c3aed','center',1);
rc(20,308,200,44,'#f6f8fc','#dde3ee',8);
L('β = d / D, ideal 0.4 to 0.6',120,322,12,'#1f2733','center',1);
L('ΔP ∝ q²',120,340,13,'#b45309','center',1);
mk(1,px+20,cy-R+14);mk(2,px-18,cy+d/2+16);mk(3,px+70,cy+d/2+2);mk(4,hx-18,64);mk(5,lx+18,64);mk(6,px+62,gy0-gh+Math.max(14,drop/2));
}
