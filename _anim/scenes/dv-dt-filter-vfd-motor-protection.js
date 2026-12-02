var PER=4.8,ph=0;
function upd(){}
function step(dt){ph=(ph+dt)%PER;}
function vA(t){if(t<0)return 0;return 650*Math.min(t/0.1,1)*(1+Math.exp(-t/1.6)*Math.cos(2*Math.PI*t/1.2));}
function vB(t){if(t<0)return 0;var s=sm(t/1.3);return 650*s*(1+0.38*s*Math.exp(-Math.max(t-1.3,0)/1.5)*Math.cos(2*Math.PI*Math.max(t-1.3,0)/4));}
function row(y,filt){
 var c='#334155',x0=filt?168:96,x1=330,fade=ph>4.3?1-(ph-4.3)/0.5:1;
 rc(18,y-28,70,56,'#1e3a8a',null,8);L('VFD',53,y-8,14,'#fff','center',1);L('480 V',53,y+11,11,'#bfdbfe');
 if(filt){ln(88,y,104,y,c,4);rc(104,y-24,58,48,'#ecfdf5','#059669',8);L('dv/dt',133,y-8,12,'#047857','center',1);L('filter',133,y+9,12,'#047857','center',1);ln(162,y,168,y,c,4);}
 // cable
 rc(x0,y-7,x1-x0,14,'#e2e8f0','#94a3b8',7);
 var u=clamp((ph-0.2)/1.0,0,1),xf=x0+(x1-x0)*u;
 C.globalAlpha=fade;
 if(filt){var g=C.createLinearGradient(xf-60,0,xf,0);g.addColorStop(0,'#f59e0b');g.addColorStop(1,'rgba(245,158,11,0)');C.fillStyle=g;C.fillRect(x0,y-6,Math.max(xf-x0,0),12);}
 else{rc(x0,y-6,Math.max(xf-x0,0),12,'#f59e0b',null,6);}
 if(!filt&&ph>1.2){var r=clamp((ph-1.2)/1.0,0,1),xr=x1-(x1-x0)*r;rc(xr,y-6,x1-xr,12,'#dc2626',null,6);
  if(r<1)ar(xr+30,y-18,xr,y-18,'#dc2626',2);}
 if(ph>0.2&&ph<1.2)ar(xf-26,y-18,xf+4,y-18,filt?'#d97706':'#b45309',2);
 C.globalAlpha=1;
 // motor
 ci(358,y,26,'#f1f5f9','#334155',2);L('M',358,y+1,15,'#334155','center',1);ln(x1,y,332,y,c,3);
 // scope
 var sx=400,sw=220,sy=y+46,sh=80;rc(sx-8,y-58,sw+16,116,'#0f172a',null,8);
 function Y(v){return sy-sh*v/1400;}
 ln(sx,sy,sx+sw,sy,'#475569',1);ln(sx,Y(650),sx+sw,Y(650),'#64748b',1,[3,3]);ln(sx,Y(1000),sx+sw,Y(1000),'#f87171',1,[5,4]);
 L('1000 V',sx+sw-2,Y(1000)-8,11,'#fca5a5','right');L('650 V bus',sx+sw-2,Y(650)+9,11,'#94a3b8','right');
 var tm=clamp((ph-1.2)/2.6,0,1)*8;C.globalAlpha=fade;C.strokeStyle=filt?'#34d399':'#fbbf24';C.lineWidth=2.5;C.beginPath();
 for(var k=0;k<=sw*tm/8;k+=1){var t=k/sw*8,v=filt?vB(t):vA(t);if(k==0)C.moveTo(sx+k,Y(v));else C.lineTo(sx+k,Y(v));}C.stroke();C.globalAlpha=1;
 L(filt?'Motor volts with filter':'Motor volts, no filter',sx,y-44,12,'#e2e8f0','left',1);
}
function draw(){
L('Time slowed down: real edges last 0.1 to 1.3 µs; scope spans 8 µs',20,22,11,'#5b6576','left');
L('Without filter: edge reflects, nearly doubles',20,54,13,'#b91c1c','left',1);
row(120,false);
L('Peak ≈ 1300 V, about 13000 V per µs',96,160,12,'#b91c1c','left',1);
L('With dv/dt filter at the drive output',20,209,13,'#047857','left',1);
row(275,true);
L('Peak below 1000 V, rise ≈ 1.3 µs, about 1000 V per µs',20,315,12,'#047857','left',1);
L('Critical cable length lc ≈ 150 m/µs × 0.1 µs ÷ 2 = 7.5 m',20,342,12,'#334155','left',1);
mk(1,86,92);mk(2,250,142);mk(3,358,82);mk(4,160,250);mk(5,606,156);mk(6,606,311);
}
