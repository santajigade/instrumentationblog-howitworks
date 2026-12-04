var PER=4.8,ph=0,Tw=40,fan=0;
function upd(){}
function step(dt){ph=(ph+dt)%PER;var u=ph/PER;Tw=40+135*(0.5-0.5*Math.cos(2*Math.PI*u));fan=2*Math.PI*6*u;}
function draw(){
L('Class F motor heating up and cooling down; heating time shortened',20,22,11,'#5b6576','left');
var hot=clamp((Tw-40)/135,0,1);
// motor body
var mx=40,my=110,mw=170,mh=120;
for(var i=0;i<9;i++)rc(mx+10+i*18,my-10,8,mh+20,'#94a3b8',null,3);
rc(mx,my,mw,mh,'#cbd5e1','#475569',12);
// windings glow
var wc='rgb('+Math.round(200+55*hot)+','+Math.round(120-60*hot)+','+Math.round(40)+')';
for(var i=0;i<6;i++){C.globalAlpha=0.55+0.45*hot;rc(mx+18+i*24,my+24,18,mh-48,wc,'#7c2d12',5);C.globalAlpha=1;}
// heat shimmer
if(hot>0.3){C.strokeStyle='rgba(234,88,12,'+(hot*0.8).toFixed(2)+')';C.lineWidth=2;for(var k=0;k<4;k++){var x=mx+30+k*38;C.beginPath();for(var j=0;j<=30;j+=3){var yy=my-18-j,xx=x+4*Math.sin(j/5+T*8+k);if(j==0)C.moveTo(xx,yy);else C.lineTo(xx,yy);}C.stroke();}}
// shaft
rc(mx+mw,my+mh/2-8,24,16,'#64748b',null,3);
// fan at back (left), end view circle
var fx=mx-2,fy=my+mh/2;ci(fx,fy,0.1,null);
C.save();C.translate(mx+mw/2,my+mh+60);
ci(0,0,34,'#e2e8f0','#475569',2);
for(var k=0;k<4;k++){var a=fan+k*Math.PI/2;C.fillStyle='#475569';C.beginPath();C.ellipse(16*Math.cos(a),16*Math.sin(a),15,6,a,0,2*Math.PI);C.fill();}
ci(0,0,5,'#1f2937');C.restore();
L('Cooling fan',mx+mw/2+44,my+mh+60,12,'#334155','left');
L('Ambient 40°C',mx+mw/2,my+mh+114,12,'#2563eb','center',1);
// temperature column
var cx=268,cb=330,ct=70,sc=(cb-ct)/200;function Y(t){return cb-t*sc;}
rc(cx,ct,40,cb-ct,'#f1f5f9','#94a3b8',6);
rc(cx+3,Y(40),34,40*sc,'#60a5fa');
if(Tw>40)rc(cx+3,Y(Tw),34,(Tw-40)*sc,Tw>155?'#dc2626':'#f97316');
[0,40,80,120,160,200].forEach(function(t){ln(cx-6,Y(t),cx,Y(t),'#64748b',1.5);L(t+'',cx-9,Y(t),11,'#334155','right');});
L('°C',cx+20,ct-12,12,'#334155','center',1);
var CL=[['A',105,'#94a3b8'],['B',130,'#94a3b8'],['F',155,'#16a34a'],['H',180,'#94a3b8']];
for(var i=0;i<4;i++){var c=CL[i],sel=c[0]=='F';ln(cx-2,Y(c[1]),cx+70,Y(c[1]),sel?'#16a34a':'#94a3b8',sel?3:1.5,sel?[]:[5,4]);L('Class '+c[0]+' '+c[1]+'°C',cx+74,Y(c[1]),sel?12:11,sel?'#16a34a':'#475569','left',sel?1:0);}
// readouts
var rx=450;rc(rx,60,174,150,'#f8fafc','#cbd5e1',8);
L('Winding '+m(Tw,0)+'°C',rx+12,82,15,Tw>155?'#dc2626':'#1f2733','left',1);
L('Rise = '+m(Tw,0)+' − 40 = '+m(Tw-40,0)+'°C',rx+12,106,12,'#334155','left');
L('Class F budget:',rx+12,132,12,'#334155','left',1);
L('40 + 105 rise + 10 = 155°C',rx+12,150,12,'#334155','left');
var over=Tw-155;L(over>0?'Over limit by '+m(over,0)+'°C':'Margin '+m(-over,0)+'°C',rx+12,180,14,over>0?'#dc2626':'#16a34a','left',1);
// life bar
var life=over>0?Math.pow(2,-over/10):1;
L('Insulation life',rx,236,13,'#1f2733','left',1);
rc(rx,248,174,18,'#e2e8f0',null,9);rc(rx,248,174*life,18,life<0.99?'#dc2626':'#16a34a',null,9);
L(m(life*100,0)+' % of rated life',rx,282,13,life<0.99?'#dc2626':'#16a34a','left',1);
L('Every 10°C over the limit halves life',rx,306,11,'#5b6576','left');
mk(1,mx+30,my+mh/2);mk(2,mx+mw/2-50,my+mh+60);mk(3,cx+60,Y(20));mk(4,cx+20,Y(95));mk(5,cx+56,Y(155)+14);mk(6,rx+186-14,236);
}
