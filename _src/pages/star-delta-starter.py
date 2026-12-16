PAGE = dict(
    slug="star-delta-starter", grp="Electrical", name="Star Delta Starter", kw="How a Star Delta Starter Works",
    title="How a Star Delta Starter Works: Animated Diagram and Formula",
    desc="How a star delta starter works, animated: main and star contactors start the motor, a timer swaps to delta, and the starting current falls to one third.",
    h1="How a Star Delta Starter Works",
    hero="Set the line voltage, the motor full load current and the direct on line starting current. The starter runs a full start sequence every 14 seconds so you can watch the contactors change over and compare the star and delta currents.",
    quick="A star delta starter connects the motor windings in star for starting and then in delta for running. In star each winding gets the line voltage divided by √3, so the starting line current and the starting torque both fall to one third of their direct on line values.",
    intro=["A squirrel cage induction motor started direct on line draws a starting current of several times its full load current. On larger motors this dip in supply voltage disturbs other loads, so many supply rules ask for a reduced voltage starter.",
           "The star delta starter is the simplest reduced voltage method for a motor whose six winding ends are brought out to the terminal box. It uses three contactors, a timer and an overload relay and needs no transformer or electronics.",
           "The price for the lower current is a lower starting torque, only one third of the direct on line value. That is why star delta suits fans, pumps and machines that start light, and not loads that need high breakaway torque."],
    sliders=[("vl", "Line voltage V_L", 380, 690, 415, 5, 0, "V"), ("flc", "Motor full load current", 5, 200, 50, 1, 0, "A"), ("dol", "DOL starting current", 4, 8, 6, 0.5, 1, "× FLC")],
    outs=[("ph", "Winding voltage in star = V_L ÷ √3"), ("sd", "Starting line current in star"), ("dol", "Starting line current direct on line"), ("km", "Main and delta contactor current = FLC ÷ √3")],
    legend=["Main contactor KM1", "Delta contactor KM2", "Star contactor KM3", "Star delta timer KT", "Motor windings U, V, W", "Rotor and shaft", "Overload relay in the winding circuit"],
    steps=["Pressing start closes the star contactor KM3 and the main contactor KM1, so the line feeds U1, V1, W1 and KM3 shorts U2, V2, W2 together into a star point.",
           "Each winding now sees V_L ÷ √3, so the motor accelerates with one third of the direct on line current and torque.",
           "The timer KT runs for the set star time, usually until the motor is close to its full speed.",
           "When the timer expires KM3 opens first, and after a short open transition gap the delta contactor KM2 closes.",
           "KM2 connects U2 to V1, V2 to W1 and W2 to U1, each winding now sees the full line voltage and the motor runs in delta."],
    formula=["Star line current = (V_L ÷ √3) ÷ Z, delta line current = √3 × V_L ÷ Z, so I_star = I_delta ÷ 3",
             "Starting torque in star = starting torque in delta ÷ 3, because torque varies with the square of winding voltage",
             "Main and delta contactors and the overload relay carry the winding current = FLC ÷ √3 ≈ 0.58 × FLC",
             "The star contactor carries the star current, about FLC ÷ 3 ≈ 0.33 × FLC in steady star running",
             "Example: 415 V, 50 A FLC, DOL start 6 × FLC: winding voltage 239.6 V, DOL start 300 A, star start 100 A, KM1 and KM2 28.9 A"],
    parts=[("Main contactor KM1", "Feeds the line to U1, V1, W1 for both star and delta; rated for about 58% of FLC"),
           ("Star contactor KM3", "Shorts U2, V2, W2 together to form the star point during starting"),
           ("Delta contactor KM2", "Links the winding ends into a closed delta for running; interlocked with KM3"),
           ("Star delta timer KT", "Sets how long the motor runs in star before the change over"),
           ("Overload relay", "Placed in the winding circuit after KM1, so it is set to FLC ÷ √3")],
    uses=[("Centrifugal pumps", "Start against a low load torque, so one third of the DOL torque is enough."),
          ("Fans and blowers", "Accelerate slowly with low starting torque and benefit from the lower current."),
          ("Air compressors", "Start unloaded with the load valve open, then load after reaching speed."),
          ("Conveyors started empty", "Cut the voltage dip on the plant supply when the belt starts without load.")],
    pros=["Starting line current falls to one third of the direct on line value", "Simple, low cost hardware with no power electronics", "Contactors and overload are smaller because they carry only 58% of FLC"],
    cons=["Starting torque also falls to one third, so heavy loads may not accelerate", "Needs a motor rated for delta at the supply voltage with six terminals brought out", "The open transition causes a current and torque spike at change over"],
    tips=["Check the motor nameplate: on a 415 V supply the motor must be rated 415 V in delta, often written 415 Δ / 690 Y.",
          "Set the star time so the motor reaches close to full speed in star; watch the ammeter and change over when the current settles.",
          "Keep a mechanical and an electrical interlock between KM2 and KM3 so star and delta can never close together.",
          "Set the overload relay to FLC ÷ √3 when it is wired in the winding circuit, not to the full line current."],
    faq=[("Why does star delta reduce the starting current to one third?", "In star each winding gets V_L ÷ √3 and carries the line current directly. In delta each winding gets full V_L and the line current is √3 times the winding current, so the ratio of line currents is 3."),
         ("What is a typical star time?", "It depends on the load inertia; small pumps often change over in a few seconds and large fans need longer. The right time is when the motor current in star has dropped close to its running value."),
         ("Why is the overload set at 58% of full load current?", "The overload sits in series with each winding, and the winding current in delta is the line current divided by √3, which is about 0.58 times FLC."),
         ("Can any motor be started in star delta?", "Only a motor with all six winding ends brought out and rated for delta at the supply voltage. A motor rated only for star at that voltage would be over voltaged in delta.")],
    cal=[("electrical/star-delta-starter-calculator", "Star Delta Starter Calculator"), ("electrical/motor-full-load-current-calculator", "Motor Full Load Current Calculator")],
    glo=[],
    cmp=[],
    dl=("downloads/engineering-reference-tables/motor-full-load-current-table", "Motor Full Load Current Table"),
    blog=("star-vs-delta-connection", "Star vs delta connection"))

SCENE = r"""
var tc=0,ra=0,n=0,cur=0,st=0,hist=[],ready=false,CY=14;
function phase(c){return c<1?0:c<7?1:c<7.35?2:c<12?3:0;}
function icur(n,ilr){var k=clamp((0.97-n)/0.97,0,1);return 0.9+(ilr-0.9)*Math.sqrt(k);}
function sim(dt){tc+=dt;var c=tc%CY;st=phase(c);var dol=P.dol||6;
if(st==1){n+=(0.86-n)*0.55*dt;cur=icur(n,dol/3);}else if(st==3){n+=(0.97-n)*1.4*dt;cur=icur(n,dol);}else{n-=n*0.9*dt;cur=0;}
if(n<0)n=0;ra+=n*dt*7;hist.push([tc,cur,n]);while(hist.length&&tc-hist[0][0]>CY)hist.shift();}
function upd(){var ph=P.vl/Math.sqrt(3);o('ph',m(ph,1)+' V');o('sd',m(P.dol*P.flc/3,0)+' A (one third of DOL)');o('dol',m(P.dol*P.flc,0)+' A');o('km',m(P.flc/Math.sqrt(3),1)+' A');}
function step(dt){if(!ready){ready=true;for(var k=0;k<400;k++)sim(0.02);}sim(dt);}
function coil(x1,y1,x2,y2,col){var dx=x2-x1,dy=y2-y1,l=Math.sqrt(dx*dx+dy*dy),ux=dx/l,uy=dy/l,nx=-uy,ny=ux;C.strokeStyle=col;C.lineWidth=2.5;C.beginPath();C.moveTo(x1,y1);var a=0.22*l,b=0.78*l;C.lineTo(x1+ux*a,y1+uy*a);for(var s=a;s<=b;s+=1.5){var w=6*Math.abs(Math.sin((s-a)/(b-a)*Math.PI*4));C.lineTo(x1+ux*s+nx*w,y1+uy*s+ny*w);}C.lineTo(x2,y2);C.stroke();}
function dotsOn(x1,y1,x2,y2,sp,col){for(var k=0;k<3;k++){var f=((T*sp+k/3)%1+1)%1;ci(x1+(x2-x1)*f,y1+(y2-y1)*f,2.6,col);}}
function kbox(x,y,t,on){rc(x,y,84,50,on?'#dcfce7':'#f1f5f9',on?'#16a34a':'#94a3b8',8);L(t,x+42,y+12,11,'#1a2333','center',1);ln(x+18,y+30,x+34,y+30,'#334155',2);ln(x+50,y+30,x+66,y+30,'#334155',2);if(on)ln(x+30,y+27,x+54,y+27,'#16a34a',3);else ln(x+30,y+21,x+54,y+21,'#94a3b8',3);L(on?'closed':'open',x+42,y+41,11,on?'#15803d':'#64748b','center');}
function draw(){var c=tc%CY,s1=st==1,s3=st==3;
L('Start sequence repeats every 14 s; times shortened, curves illustrative',20,22,11,'#5b6576','left');
L('L1  L2  L3   '+m(P.vl,0)+' V',20,44,11,'#1a2333','left',1);for(var k=0;k<3;k++)ln(20,54+k*6,330,54+k*6,['#a16207','#1a2333','#64748b'][k],1.8);
kbox(24,80,'KM1 Main',s1||s3);kbox(132,80,'KM2 Delta',s3);kbox(240,80,'KM3 Star',s1);
rc(24,140,84,38,'#fff7ed','#ea580c',8);L('Overload',66,152,11,'#1a2333','center',1);L(m(P.flc/Math.sqrt(3),1)+' A',66,168,11,'#9a3412','center',1);
var rem=s1?Math.max(0,7-c):0;rc(132,140,192,38,s1?'#eff6ff':'#f8fafc',s1?'#1e63b8':'#94a3b8',8);L('Timer KT',146,152,11,'#1a2333','left',1);L(s1?'star time left '+m(rem,1)+' s':st==2?'open transition':s3?'timed out, delta':'idle',146,168,11,s1?'#1e63b8':'#5b6576','left',1);

var cx=110,cy=270,R=52,A=[-90,30,150].map(function(d){var r=d*Math.PI/180;return[cx+R*Math.cos(r),cy+R*Math.sin(r)];});var nm=['U1','V1','W1'],cl=['#a16207','#1a2333','#64748b'];
var wc=s1?'#2563eb':s3?'#16a34a':'#94a3b8',sp=0.25+cur*0.12;
if(s3){for(var k=0;k<3;k++){var a=A[k],b=A[(k+1)%3];coil(a[0],a[1],b[0],b[1],s3?wc:'#94a3b8');if(s3)dotsOn(a[0],a[1],b[0],b[1],sp,'#f59e0b');}L('Delta: V_L across each winding',cx,cy+R+26,11,'#15803d','center',1);}
else{for(var k=0;k<3;k++){coil(A[k][0],A[k][1],cx,cy,wc);if(s1)dotsOn(A[k][0],A[k][1],cx,cy,sp,'#f59e0b');}ci(cx,cy,4,'#1a2333');L(s1?'Star: V_L ÷ √3 per winding':st==2?'Open transition gap':'Stopped',cx,cy+R+26,11,s1?'#1e63b8':'#5b6576','center',1);}
for(var k=0;k<3;k++){ci(A[k][0],A[k][1],5,'#fff',cl[k],2);var ox=k==0?20:k==1?18:-18,oy=k==0?-6:6;L(nm[k],A[k][0]+ox,A[k][1]+oy,11,'#1a2333','center',1);}
ln(66,130,66,140,'#94a3b8',1.5);ln(66,178,66,190,'#94a3b8',1.5);ln(66,190,cx,190,'#94a3b8',1.5);ln(cx,190,cx,A[0][1]-5,'#94a3b8',1.5);
var rx=262,ry=270;ci(rx,ry,42,'#e2e8f0','#475569',2);var ang=ra;for(var k=0;k<6;k++){var a=ang+k*Math.PI/3;ln(rx+10*Math.cos(a),ry+10*Math.sin(a),rx+38*Math.cos(a),ry+38*Math.sin(a),'#64748b',3);}ci(rx,ry,9,'#334155');L('Rotor '+m(n*100,0)+'% speed',rx,ry+56,11,'#1a2333','center',1);
var gx=362,gw=248;rc(350,40,276,304,'#1a2333',null,8);var stt=['Stopped','Star: running up','Open transition','Delta: full voltage'][st];L(stt,362,58,12,['#cbd5e1','#93c5fd','#fbbf24','#4ade80'][st],'left',1);
L('Line current '+m(cur*P.flc,0)+' A = '+m(cur,1)+' × FLC',362,78,11,'#fbbf24','left',1);
var TX=function(t){return gx+gw-(tc-t)/CY*gw;};L('Line current, last 14 s',362,100,11,'#cbd5e1','left',1);var gb=206,gh=92,sc=gh/Math.max(P.dol,1);
ln(gx,gb-P.dol*sc,gx+gw,gb-P.dol*sc,'#f87171',1,[4,4]);L('DOL start '+m(P.dol,1)+' × FLC',gx+gw,gb-P.dol*sc-8,11,'#f87171','right');ln(gx,gb-P.dol/3*sc,gx+gw,gb-P.dol/3*sc,'#93c5fd',1,[4,4]);L('star start ÷ 3',gx,gb-P.dol/3*sc-8,11,'#93c5fd','left');ln(gx,gb,gx+gw,gb,'#475569',1);
C.strokeStyle='#fbbf24';C.lineWidth=2;C.beginPath();hist.forEach(function(h,k){var x=TX(h[0]),y=gb-h[1]*sc;if(k)C.lineTo(x,y);else C.moveTo(x,y);});C.stroke();
L('Rotor speed, % of synchronous',362,228,11,'#cbd5e1','left',1);var sb=328,sh=82;ln(gx,sb,gx+gw,sb,'#475569',1);ln(gx,sb-sh,gx+gw,sb-sh,'#475569',1,[3,3]);L('100%',gx+gw,sb-sh-8,11,'#94a3b8','right');
C.strokeStyle='#4ade80';C.lineWidth=2;C.beginPath();hist.forEach(function(h,k){var x=TX(h[0]),y=sb-h[2]*sh;if(k)C.lineTo(x,y);else C.moveTo(x,y);});C.stroke();
mk(1,24,80);mk(2,132,80);mk(3,240,80);mk(4,322,140);mk(5,cx-44,cy-34);mk(6,rx+40,ry-36);mk(7,24,140);}
"""
