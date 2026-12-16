PAGE = dict(
    slug="induction-motor", grp="Electrical", name="AC Induction Motor", kw="How an AC Induction Motor Works",
    title="How an AC Induction Motor Works: Animated Diagram and Slip",
    desc="How an AC induction motor works, animated: three phase stator currents create a rotating field that drags the cage rotor round just below synchronous speed.",
    h1="How an AC Induction Motor Works",
    hero="Set the supply frequency, the number of poles and the slip. Watch the stator currents build a rotating magnetic field and see the cage rotor follow it a little slower.",
    quick="An AC induction motor has a three phase stator winding that creates a magnetic field rotating at the synchronous speed 120 f ÷ P. The field cuts the rotor bars, induces currents in them, and the force on those currents drags the rotor round slightly slower than the field.",
    intro=["The three phase squirrel cage induction motor drives most pumps, fans, compressors and conveyors in process plants. It has no brushes or commutator and no electrical connection to the rotor, which makes it rugged and cheap to maintain.",
           "Three windings placed 120 electrical degrees apart in the stator carry currents that are also 120 degrees apart in time. Together they produce a magnetic field of constant strength that rotates around the air gap.",
           "The rotor can never quite catch the field, because then no bars would be cut and no current or torque would be produced. The small difference in speed is called slip, and it grows as the load on the shaft increases."],
    sliders=[("f", "Supply frequency", 25, 60, 50, 1, 0, "Hz"), ("p", "Number of poles", 2, 8, 4, 2, 0, ""), ("s", "Slip at the running load", 0.5, 8, 4, 0.1, 1, "%")],
    outs=[("ns", "Synchronous speed Ns = 120 f ÷ P"), ("n", "Rotor speed N = Ns × (1 − s)"), ("sl", "Slip speed Ns − N"), ("fr", "Rotor current frequency f_r = s × f")],
    legend=["Stator core", "Three phase stator winding in the slots", "Rotating magnetic field poles", "Squirrel cage rotor bars", "Shaft", "Stator phase currents A, B, C"],
    steps=["The three phase supply drives currents into the A, B and C stator windings, each displaced by 120 electrical degrees.",
           "The combined ampere turns form magnetic poles that rotate around the air gap at the synchronous speed Ns = 120 f ÷ P.",
           "The moving field cuts the rotor bars and induces a voltage in them; the end rings short the bars so current flows.",
           "The rotor currents sit in the stator field and feel a force, which produces torque in the direction of field rotation.",
           "The rotor speeds up until the torque matches the load, running a few percent slower than the field; more load means more slip."],
    formula=["Synchronous speed Ns = 120 × f ÷ P (rpm)",
             "Slip s = (Ns − N) ÷ Ns, so rotor speed N = Ns × (1 − s)",
             "Rotor current frequency f_r = s × f",
             "In the normal running range the torque is roughly proportional to slip",
             "Example: 50 Hz, 4 poles, 4% slip: Ns = 120 × 50 ÷ 4 = 1500 rpm, N = 1500 × 0.96 = 1440 rpm, slip speed 60 rpm, f_r = 0.04 × 50 = 2 Hz"],
    parts=[("Stator core", "Stack of thin insulated steel laminations with slots that carry the winding"),
           ("Stator winding", "Three phase copper winding connected in star or delta to the supply"),
           ("Squirrel cage rotor", "Aluminium or copper bars in a laminated core, shorted at both ends by end rings"),
           ("Air gap", "Small radial gap between stator and rotor; a smaller gap needs less magnetising current"),
           ("Shaft, bearings and fan", "Carry the rotor, transmit torque to the load and cool the frame")],
    uses=[("Centrifugal pumps", "Run at a near constant speed directly on the supply or on a drive."),
          ("Fans and blowers", "Provide cooling and combustion air in boilers and furnaces."),
          ("Compressors", "Drive air and refrigeration compressors in utility plants."),
          ("Conveyors and mixers", "Turn gearboxes for material handling and agitation.")],
    pros=["Simple, rugged construction with no brushes or slip rings on the cage type", "Low cost and low maintenance", "Self starting on a three phase supply"],
    cons=["Speed is fixed by the supply frequency unless a VFD is used", "Direct on line starting current is several times full load current", "Lagging power factor, especially at light load"],
    tips=["Check the nameplate rpm against the measured speed; the difference from Ns gives the slip and a rough idea of the load.",
          "Swap any two supply phases to reverse the direction of rotation.",
          "Measure the current in all three phases; a large imbalance points to a supply problem or a winding fault.",
          "Use an insulation tester on the windings to earth before restarting a motor that has stood idle in damp conditions."],
    faq=[("Why can an induction motor never run at synchronous speed?", "At synchronous speed the rotor bars move with the field, so no voltage is induced, no rotor current flows and no torque is produced. Friction alone then slows the rotor until slip appears again."),
         ("What is a typical slip?", "Standard motors run with a few percent slip at full load. Small motors usually have higher slip than large ones."),
         ("How do I reverse an induction motor?", "Interchange any two of the three supply phases. This reverses the direction of the rotating magnetic field and the rotor follows it."),
         ("What decides the speed of an induction motor?", "Mainly the supply frequency and the number of poles, through Ns = 120 f ÷ P. The load then sets the slip, which lowers the speed slightly.")],
    cal=[("electrical/synchronous-speed-calculator", "Synchronous Speed Calculator"), ("electrical/motor-torque-calculator", "Motor Torque Calculator")],
    glo=[],
    cmp=[],
    dl=("downloads/engineering-reference-tables/motor-full-load-current-table", "Motor Full Load Current Table"),
    blog=("how-ac-induction-motor-works", "How an AC induction motor works"))

SCENE = r"""
var th=0,rr=0,CX=180,CY=196,NS=36,NB=22;
function ns(){return 120*P.f/P.p;}
function upd(){var n=ns()*(1-P.s/100);o('ns',m(ns(),0)+' rpm');o('n',m(n,0)+' rpm');o('sl',m(ns()-n,0)+' rpm');o('fr',m(P.s/100*P.f,1)+' Hz');}
function sv(){return Math.min(0.6,P.s/100*5);}
function step(dt){var we=2*Math.PI*0.45*P.f/50;th+=we*dt;rr+=we/(P.p/2)*(1-sv())*dt;}
function col(v){var a=Math.min(1,Math.abs(v));return v>=0?'rgba(220,38,38,'+(0.15+0.8*a)+')':'rgba(37,99,235,'+(0.15+0.8*a)+')';}
function draw(){var pp=P.p/2,fa=(th+Math.PI/2)/pp;
L('Speeds slowed down; slip drawn 5 times larger',20,22,11,'#5b6576','left');
ci(CX,CY,140,'#cbd5e1','#475569',2);ci(CX,CY,100,'#fff','#475569',1.5);
for(var k=0;k<NS;k++){var a=k*2*Math.PI/NS,j=Math.cos(pp*a-th);C.save();C.translate(CX+118*Math.cos(a),CY+118*Math.sin(a));C.rotate(a);rc(-14,-5,28,10,col(j),'#64748b',3);C.restore();}
for(var k=0;k<P.p;k++){var a=fa+k*Math.PI/pp,nn=k%2==0;C.strokeStyle=nn?'rgba(220,38,38,0.85)':'rgba(37,99,235,0.85)';C.lineWidth=6;C.beginPath();C.arc(CX,CY,94,a-0.45/pp*2,a+0.45/pp*2);C.stroke();L(nn?'N':'S',CX+82*Math.cos(a),CY+82*Math.sin(a),12,nn?'#b91c1c':'#1d4ed8','center',1);}
ci(CX,CY,74,'#e5e7eb','#475569',1.5);
for(var k=0;k<NB;k++){var a=rr+k*2*Math.PI/NB,ib=Math.sin(pp*a-th)*Math.min(1,P.s/4);ci(CX+62*Math.cos(a),CY+62*Math.sin(a),6,col(ib),'#475569',1);}
ci(CX,CY,18,'#334155');ln(CX,CY,CX+16*Math.cos(rr),CY+16*Math.sin(rr),'#fbbf24',3);
var fx=CX+50*Math.cos(fa),fy=CY+50*Math.sin(fa);ar(CX,CY,fx,fy,'#b91c1c',2.5);
var gx=362,gw=248;rc(350,40,276,304,'#1a2333',null,8);L('Stator currents A, B, C',362,58,11,'#cbd5e1','left',1);
var gy=118,gh=42,cl=['#f87171','#4ade80','#60a5fa'];ln(gx,gy,gx+gw,gy,'#475569',1);
for(var k=0;k<3;k++){C.strokeStyle=cl[k];C.lineWidth=2;C.beginPath();for(var x=0;x<=gw;x+=2){var a=(x/gw)*4*Math.PI-k*2*Math.PI/3,y=gy-gh*Math.cos(a);if(x)C.lineTo(gx+x,y);else C.moveTo(gx+x,y);}C.stroke();L('ABC'[k],gx+6+k*18,gy+gh+12,11,cl[k],'left',1);}
var cx=gx+((th%(4*Math.PI))/(4*Math.PI))*gw;ln(cx,gy-gh-6,cx,gy+gh+4,'#fbbf24',2);
var n=ns()*(1-P.s/100),bx=gx,bw=248,mx=ns()*1.05;
L('Field Ns '+m(ns(),0)+' rpm',362,196,11,'#fca5a5','left',1);rc(bx,206,bw,12,'#334155');rc(bx,206,bw*ns()/mx,12,'#ef4444');
L('Rotor N '+m(n,0)+' rpm',362,236,11,'#86efac','left',1);rc(bx,246,bw,12,'#334155');rc(bx,246,bw*n/mx,12,'#22c55e');
L('Slip '+m(P.s,1)+'%, slip speed '+m(ns()-n,0)+' rpm',362,280,11,'#fbbf24','left',1);L('Rotor current at '+m(P.s/100*P.f,1)+' Hz',362,302,11,'#cbd5e1','left');L('Red arrow: field axis',362,324,11,'#fca5a5','left');
mk(1,CX-96,CY-96);mk(2,CX+118*Math.cos(-0.35),CY+118*Math.sin(-0.35)-20);var a3=fa+0.9/pp;mk(3,CX+94*Math.cos(a3),CY+94*Math.sin(a3));mk(4,CX-51,CY+36);mk(5,CX+22,CY+22);mk(6,gx+gw-14,gy-gh-8);}
"""
