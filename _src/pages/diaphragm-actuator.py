PAGE = dict(
    slug="diaphragm-actuator", grp="Control Valve", name="Diaphragm Actuator", kw="How a Diaphragm Actuator Works",
    title="How a Diaphragm Actuator Works: Animated Diagram and Formula",
    desc="How a diaphragm actuator works, animated: air on the diaphragm makes thrust, the spring pushes back and the stem settles where the two forces balance.",
    h1="How a Diaphragm Actuator Works",
    hero="Change the air signal pressure, the effective diaphragm area and the rated stroke. Watch the air thrust compress the spring and see the stem settle where air force and spring force balance.",
    quick="A spring and diaphragm actuator turns air pressure into stem movement. Air acting on the diaphragm area gives a force F = P × A, the spring opposes it, and the stem moves until the spring force equals the air force, so travel is proportional to the air signal.",
    intro=["The spring and diaphragm actuator is the most common drive for globe control valves in process plants. It needs only instrument air, has no sliding seals in the power chamber and gives a smooth, proportional stroke.",
           "The spring does two jobs. It sets how far the stem moves for each bar of air, and it drives the valve to its fail safe position when the air supply or signal is lost.",
           "In this direct acting example air enters above the diaphragm and pushes the stem down, so with a push down to close valve the assembly is air to close and fails open. Reverse acting actuators put the air below the diaphragm and give the opposite action."],
    sliders=[("p", "Air signal pressure", 0, 1.2, 0.6, 0.01, 2, "bar"), ("a", "Effective diaphragm area", 200, 1000, 500, 10, 0, "cm²"), ("s", "Rated stroke", 10, 50, 20, 1, 0, "mm")],
    outs=[("f", "Air thrust F = 10 × P × A"), ("k", "Spring preload and rate (bench set 0.2 to 1.0 bar)"), ("x", "Stem travel x = (F − F0) ÷ k"), ("pos", "Valve opening (air to close, fail open)")],
    legend=["Air signal port and upper pressure chamber", "Rubber diaphragm", "Diaphragm plate", "Range spring", "Stem and travel indicator", "Yoke", "Valve plug and seat"],
    steps=["The positioner or I/P converter sends an air signal into the chamber above the diaphragm.",
           "The pressure acts on the effective area of the diaphragm and produces a downward thrust equal to pressure times area.",
           "The diaphragm plate passes this thrust to the stem and compresses the range spring below it.",
           "The stem moves until the spring force rises to match the air thrust; each extra bar of air gives a proportional extra travel.",
           "If the air is lost, the spring pushes the plate back up and drives the valve to its fail safe position."],
    formula=["Air thrust F = P × A; with P in bar and A in cm², F (N) = 10 × P × A",
             "Spring preload F0 = 10 × bench set start × A, the force before the stem starts to move",
             "Spring rate k = 10 × (bench set end − bench set start) × A ÷ rated stroke",
             "Travel x = (F − F0) ÷ k, limited to 0 to the rated stroke; packing friction and process forces are ignored here",
             "Example: P 0.60 bar, A 500 cm², stroke 20 mm, bench set 0.2 to 1.0 bar: F = 3000 N, F0 = 1000 N, k = 200 N per mm, x = 2000 ÷ 200 = 10 mm = 50 %"],
    parts=[("Upper and lower casings", "Pressed steel housings that form the air chamber and hold the diaphragm edge"),
           ("Diaphragm", "Fabric reinforced rubber sheet that seals the chamber and moves with the stem"),
           ("Diaphragm plate", "Rigid plate that carries the thrust from the diaphragm to the actuator stem"),
           ("Range spring", "Opposes the air thrust, sets travel per bar and gives the fail safe action"),
           ("Yoke, stem and travel indicator", "Connect the actuator to the valve body and show the valve position")],
    uses=[("Globe control valves", "The standard drive for throttling flow, pressure, level and temperature loops."),
          ("Fail safe service", "Spring return gives a defined fail open or fail closed position on air loss."),
          ("Steam and utility valves", "Simple, robust and needs only instrument air."),
          ("Small rotary valves", "With a linkage, the same principle drives butterfly and ball valves.")],
    pros=["Simple, reliable and low cost with no sliding seals in the power chamber", "Built in spring return gives a natural fail safe action", "Smooth, proportional response that works well with a positioner"],
    cons=["Thrust is limited by the low air pressure and the diaphragm size", "Bulky and heavy for high thrust or long stroke duties", "The diaphragm ages and can crack, and the spring takes part of the thrust away from seating"],
    tips=["Check the bench set with the valve out of line: note the air pressure where the stem starts to move and where it reaches full stroke.",
          "Compare the in line bench set with the nameplate; a big shift points to packing friction or process forces on the plug.",
          "Never exceed the maximum casing pressure on the nameplate, even if the supply regulator allows it.",
          "Release the spring compression with the proper procedure before opening the casing, because the stored force can be large."],
    faq=[("What is bench set?", "It is the air pressure range over which the stem travels from one end to the other with no process load, for example 0.2 to 1.0 bar. It is set by the spring rate and the spring preload."),
         ("What is the difference between direct and reverse acting actuators?", "In a direct acting actuator air pushes the stem out, toward the valve. In a reverse acting actuator air is below the diaphragm and pulls the stem in."),
         ("How is fail open or fail closed decided?", "It depends on the actuator action and on the valve body action together. The spring always drives the stem to the position it holds with no air."),
         ("Why use a positioner with a diaphragm actuator?", "Friction and process forces shift the stem away from the ideal bench set position. A positioner measures the actual travel and adjusts the air until the stem is where the signal asks.")],
    cal=[("control-valve/actuator-thrust-calculator", "Actuator Thrust Calculator"), ("control-valve/actuator-bench-set-calculator", "Actuator Bench Set Calculator"), ("control-valve/actuator-stroke-time-calculator", "Actuator Stroke Time Calculator")],
    glo=[("valve-actuator", "Valve Actuator"), ("spring-range", "Spring Range"), ("fail-safe-position", "Fail Safe Position"), ("air-to-open", "Air to Open")],
    cmp=[],
    tool=[("tools/practice-tests/control-valve-and-pid-quiz", "Control Valve and PID Quiz")],
    blog=("diaphragm-actuator-vs-piston-actuator", "Diaphragm actuator vs piston actuator"))

SCENE = r"""
var xs=-1,pd=[];for(var i=0;i<60;i++)pd.push([Math.random(),Math.random()*6.28]);
function F(){return 10*P.p*P.a;}function F0(){return 10*0.2*P.a;}function K(){return 10*0.8*P.a/P.s;}
function X(){return clamp((F()-F0())/K(),0,P.s);}
function upd(){o('f',m(F(),0)+' N');o('k',m(F0(),0)+' N, '+m(K(),0)+' N per mm');o('x',m(X(),1)+' mm ('+m(X()/P.s*100,0)+' %)');o('pos',m(100-X()/P.s*100,0)+' % open');}
function step(dt){var t=X();if(xs<0)xs=t;xs+=(t-xs)*Math.min(1,dt*4);}
function dots(pts,off,col,gap){var acc=0;for(var i=0;i<pts.length-1;i++){var a=pts[i],b=pts[i+1],l=Math.hypot(b[0]-a[0],b[1]-a[1]);for(var s=((off-acc)%gap+gap)%gap;s<l;s+=gap){ci(a[0]+(b[0]-a[0])*s/l,a[1]+(b[1]-a[1])*s/l,2.6,col);}acc+=l;}}
function draw(){var fr=xs/P.s,d=30*fr,cx=170,yd=104+d,op=1-fr;
L('Stem travel drawn larger than scale',20,22,11,'#5b6576','left');
C.fillStyle='#cbd5e1';C.strokeStyle='#475569';C.lineWidth=2;C.beginPath();C.moveTo(70,104);C.quadraticCurveTo(cx,30,270,104);C.closePath();C.fill();C.stroke();
var ap=0.15+0.5*P.p/1.2;C.fillStyle='rgba(59,130,246,'+ap+')';C.beginPath();C.moveTo(78,104);C.quadraticCurveTo(cx,44,262,104);C.lineTo(262,104);C.quadraticCurveTo(cx,yd+(yd-104)*0.0,78,104);C.closePath();C.fill();
for(var i=0;i<Math.round(10+40*P.p/1.2);i++){var q=pd[i],x=86+168*q[0],yt=104-38*(1-Math.pow((x-cx)/92,2)),yy=yt+8+Math.abs(Math.sin(T*2+q[1]))*Math.max(4,(104-yt)-10+d*0.6);ci(x,yy,2,'#1e63b8');}
C.fillStyle='#e2e8f0';C.strokeStyle='#475569';C.lineWidth=2;C.beginPath();C.moveTo(70,104);C.lineTo(86,180);C.lineTo(254,180);C.lineTo(270,104);C.closePath();C.fill();C.stroke();
C.strokeStyle='#1a2333';C.lineWidth=4;C.beginPath();C.moveTo(70,104);C.quadraticCurveTo(100,104,112,yd);C.lineTo(228,yd);C.quadraticCurveTo(240,104,270,104);C.stroke();
rc(112,yd,116,8,'#64748b','#334155',2);
var sy0=yd+8,sy1=176,nc=6;C.strokeStyle='#a16207';C.lineWidth=3;C.beginPath();for(var k=0;k<=nc*2;k++){var yy=sy0+(sy1-sy0)*k/(nc*2),xx=k%2?cx+34:cx-34;if(k==0)C.moveTo(cx-34,sy0);else C.lineTo(xx,yy);}C.stroke();
rc(cx-4,yd+8,8,170+d-yd,'#94a3b8','#475569',1);
ln(36,54,cx-30,54,'#475569',4);ln(cx-30,54,cx-30,66,'#475569',4);dots([[36,54],[cx-30,54],[cx-30,68]],T*30,'#1e63b8',12);
ci(36,54,12,'#fff','#475569',2);var ga=-Math.PI*0.75+Math.PI*1.5*P.p/1.4+0.02*Math.sin(T*8);ln(36,54,36+9*Math.cos(ga),54+9*Math.sin(ga),'#dc2626',2);L(m(P.p,2)+' bar',36,78,11,'#1a2333','center',1);
rc(138,180,6,72,'#94a3b8','#475569',1);rc(196,180,6,72,'#94a3b8','#475569',1);
rc(cx-4,176,8,92+d,'#94a3b8','#475569',1);rc(cx-10,214+d,20,6,'#d9622b');ln(206,214,206,244,'#475569',1.5);L('Open',212,214,11,'#1a2333','left',1);L('Shut',212,244,11,'#1a2333','left',1);
ci(cx,300,48,'#e2e8f0','#475569',2);rc(40,300,84,24,'#e2e8f0');ln(40,300,124,300,'#475569',2);ln(40,324,124,324,'#475569',2);rc(216,276,84,24,'#e2e8f0');ln(216,276,300,276,'#475569',2);ln(216,300,300,300,'#475569',2);
rc(128,296,26,6,'#475569');rc(186,296,26,6,'#475569');
C.fillStyle='#64748b';C.beginPath();C.moveTo(cx-18,266+d);C.lineTo(cx+18,266+d);C.lineTo(cx+12,282+d+0);C.lineTo(cx-12,282+d);C.closePath();C.fill();
var gap=Math.max(0,op)*30;if(gap>0.5){var sp=8+30*op;dots([[40,312],[cx,312],[cx,288],[300,288]],T*sp,'#1e63b8',14);}
L('Flow '+m(op*100,0)+' % open',40,342,11,'#1e3a8a','left',1);
ar(296,104,296,118+30*P.p/1.2,'#1e63b8',2.5);L('Air force',296,92,11,'#1e63b8','center',1);
ar(cx-60,196,cx-60,176-10-30*clamp((F0()+K()*xs)/(10*1.2*P.a),0,1),'#a16207',2.5);L('Spring',cx-112,198,11,'#a16207','left',1);
rc(350,30,270,104,'#1a2333',null,10);L('Force balance',364,46,11,'#cbd5e1','left',1);
L('Air thrust '+m(F(),0)+' N',364,70,13,'#93c5fd','left',1);L('Spring '+m(F0()+K()*X(),0)+' N',364,92,13,'#fcd34d','left',1);
L('Travel '+m(X(),1)+' mm',364,116,13,'#4ade80','left',1);L(m(100-X()/P.s*100,0)+' % open',606,116,13,'#4ade80','right',1);
var gx0=360,gx1=612,gy0=176,gy1=318,GX=function(p){return gx0+(gx1-gx0)*p/1.2;},GY=function(x){return gy1-(gy1-gy0)*x/P.s;};
rc(gx0,gy0,gx1-gx0,gy1-gy0,'#f8fafc','#e2e8f0');C.strokeStyle='#6b3fb0';C.lineWidth=2.5;C.beginPath();C.moveTo(GX(0),GY(0));C.lineTo(GX(0.2),GY(0));C.lineTo(GX(1.0),GY(P.s));C.lineTo(GX(1.2),GY(P.s));C.stroke();
ln(GX(0.2),gy0,GX(0.2),gy1,'#cbd5e1',1,[3,3]);ln(GX(1.0),gy0,GX(1.0),gy1,'#cbd5e1',1,[3,3]);
var pr=1+0.25*Math.sin(T*6);ci(GX(P.p),GY(X()),5*pr,'#d9622b');
L('Stem travel against air pressure',gx0,gy0-14,11,'#1a2333','left',1);
L('0',GX(0),gy1+12,11,'#5b6576','center');L('0.2',GX(0.2),gy1+12,11,'#5b6576','center');L('1.0',GX(1.0),gy1+12,11,'#5b6576','center');L('bar',GX(1.2),gy1+12,11,'#5b6576','right');
L(m(P.s,0)+' mm',gx0-4,gy0+6,11,'#5b6576','right');L('0',gx0-4,gy1,11,'#5b6576','right');
mk(1,250,66);mk(2,90,124);mk(3,cx,yd+4);mk(4,cx+50,150);mk(5,258,230);mk(6,124,220);mk(7,cx-36,270+d);}
"""
