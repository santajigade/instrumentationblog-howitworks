PAGE = dict(
    slug="differential-pressure-switch", grp="Pressure", name="Differential Pressure Switch", kw="How a Differential Pressure Switch Works",
    title="How a Differential Pressure Switch Works: Animation and Formula",
    desc="How a differential pressure switch works, animated: high and low ports act on one diaphragm and the contact trips when the filter drop reaches the set point.",
    h1="How a Differential Pressure Switch Works",
    hero="Set the differential pressure set point, the deadband and the line pressure. Watch dirt build up on the filter, the diaphragm move as the pressure drop rises and the contact trip the alarm, then reset after the element is changed.",
    quick="A differential pressure switch has two ports, high and low, that act on opposite sides of one diaphragm. Only the difference between the two pressures moves the diaphragm against a range spring, and when that difference reaches the set point a snap acting microswitch changes over.",
    intro=["A differential pressure switch, often called a DP switch, compares two pressures instead of measuring one pressure against the atmosphere. It is used wherever the difference matters more than the pressure itself, such as across a filter, a strainer, a pump or a heat exchanger.",
           "The line pressure reaches both sides of the sensing element, so it pushes equally in both directions and cancels out. What is left is the force from the difference between the high and low ports, which the range spring holds back until the set point is reached.",
           "Like any switch it gives an on off signal and has a deadband between the trip and reset points. It must also be rated for the full static line pressure, because each chamber sees that pressure even when the difference is small."],
    sliders=[("sp", "Set point, rising ΔP", 0.5, 2, 1, 0.05, 2, "bar"),
             ("db", "Deadband", 0.05, 0.4, 0.2, 0.05, 2, "bar"),
             ("lp", "Line pressure upstream of the filter", 2, 20, 6, 0.5, 1, "bar")],
    outs=[("f", "Spring force at set point, F = ΔP × A (A = 10 cm²)"), ("ci", "Reset point on falling ΔP"), ("p2", "Downstream pressure when the alarm trips"), ("st", "Contact now")],
    legend=["Filter element collecting dirt", "High pressure port, upstream tap", "Low pressure port, downstream tap", "Diaphragm: force = ΔP × A", "Range spring and set screw", "Snap acting microswitch C, NC, NO", "Alarm panel", "Trend: ΔP, set and reset points"],
    steps=["The high port is piped to the upstream side of the filter and the low port to the downstream side.",
           "Each pressure fills its own chamber, one on each side of the diaphragm, so the static line pressure cancels and only the difference produces a force.",
           "As dirt builds up in the filter the pressure drop rises and the diaphragm pushes the rod harder against the range spring.",
           "When the difference reaches the set point the rod trips the snap acting microswitch and the alarm comes on.",
           "After the element is cleaned or changed the pressure drop falls, and the contact resets once it is below the set point minus the deadband."],
    formula=["Switch point: ΔP set = F spring ÷ A, where ΔP = P high − P low",
             "Static line pressure acts on both sides of the diaphragm and cancels",
             "Reset point on falling ΔP: ΔP reset = ΔP set − deadband",
             "Pressure on the low side at trip: P low = P high − ΔP set",
             "Example: A = 10 cm² = 0.001 m², ΔP set 1.0 bar = 100 000 Pa: F = 100 000 × 0.001 = 100 N; deadband 0.2 bar gives reset at 0.8 bar; with 6 bar upstream the low side reads 6 − 1 = 5 bar at trip"],
    parts=[("High and low pressure chambers", "Two sealed chambers, one on each side of the sensing element, each connected to its own port"),
           ("Diaphragm or piston", "Turns the pressure difference into a force; a larger area gives more force for small differences"),
           ("Range spring and set screw", "Hold back the force and set the switching point within the range"),
           ("Snap acting microswitch", "Gives clean C, NC and NO contacts that change over quickly"),
           ("Over range protection", "Stops on the diaphragm that keep it from damage if full line pressure appears on one side only")],
    uses=[("Filter and strainer monitoring", "Alarm when the pressure drop shows the element needs cleaning or changing."),
          ("Pump and fan proving", "Confirms that a pump or fan is really moving fluid by sensing the pressure rise across it."),
          ("Air handling and clean rooms", "Checks duct filter loading and the pressure difference between rooms."),
          ("Heat exchanger fouling", "Warns when the pressure drop across the tube side rises as deposits build up.")],
    pros=["Measures the difference directly without two separate gauges or transmitters", "Simple contact output that needs no power for the sensing part", "Static line pressure cancels, so small differences can be detected at high line pressure"],
    cons=["Gives only an on off signal, not the trend of the pressure drop", "Must be rated for the full static pressure even when the set point is small", "Wrongly opened or closed impulse valves can overrange the element"],
    tips=["Check the nameplate for both the ΔP range and the maximum static pressure before installing on a high pressure line.",
          "Use a three valve manifold: open the equalising valve first, then the high and low block valves, and close the equaliser last so one side never sees full pressure alone.",
          "Confirm the high port really goes to the upstream tap; swapped impulse lines give a switch that never trips.",
          "Test the switch with a calibrator on the high port and the low port vented, raising the pressure slowly to find the trip and reset points."],
    faq=[("What is the difference between a pressure switch and a differential pressure switch?", "A pressure switch compares one pressure with the atmosphere or a vacuum. A differential pressure switch compares two process pressures and acts only on their difference."),
         ("Why does line pressure not affect the switch point?", "The same line pressure is present in both chambers, so it pushes equally on both sides of the diaphragm. Only the difference creates a net force against the spring."),
         ("Which port goes upstream of a filter?", "The high pressure port, marked H or plus, goes upstream and the low port, marked L or minus, goes downstream. The pressure drop then appears as a positive difference."),
         ("What happens if one side is pressurised alone?", "The diaphragm sees the full line pressure as a difference, which can be far beyond its range. Over range stops protect many designs, but the correct valve sequence on the manifold avoids the problem.")],
    cal=[("pressure/pressure-force-calculator", "Pressure Force Calculator"), ("flow/pipe-pressure-drop-calculator", "Pipe Pressure Drop Calculator")],
    glo=[("differential-pressure", "Differential Pressure"), ("pressure-switch-deadband", "Pressure Switch Deadband"), ("static-pressure", "Static Pressure"), ("hysteresis", "Hysteresis")],
    cmp=[],
    tool=[("tools/practice-tests/pressure-measurement-quiz", "Pressure Measurement Quiz")],
    blog=("differential-pressure-switch-working", "Differential pressure switch working"))

SCENE = r"""
var dp=0.05,al=false,ph=0,hold=0,hist=[],fl=[],dirt=[],pre=0;
for(var i=0;i<40;i++)fl.push([Math.random()*330,Math.random()]);
for(var i=0;i<60;i++)dirt.push([Math.random(),Math.random()]);
function rs(){return Math.max(0,P.sp-P.db);}
function upd(){if(!pre){pre=1;for(var q=0;q<300;q++){T+=0.04;step(0.04);}}o('f',m(P.sp*1e5*1e-3,0)+' N');o('ci',m(rs(),2)+' bar');o('p2',m(P.lp-P.sp,2)+' bar');o('st',al?'Alarm: C to NO, filter blocked':'Normal: C to NC, filter clean enough');}
function step(dt){if(ph==0){dp+=P.sp/6*dt;}else if(ph==1){hold+=dt;if(hold>2){ph=2;}}else{dp-=1.2*dt;if(dp<=0.05){dp=0.05;ph=0;}}
var w=al;if(!al&&dp>=P.sp){al=true;ph=1;hold=0;}else if(al&&dp<=rs())al=false;if(w!==al)upd();
var sp=60*(1-0.5*dp/2.5);fl.forEach(function(f){f[0]+=sp*dt;if(f[0]>330)f[0]=0;});
hist.push([T,dp]);while(hist.length&&T-hist[0][0]>16)hist.shift();}
function draw(){var dfl=dp/2.5*10;
L('Filter loading sped up; diaphragm movement exaggerated',20,22,11,'#5b6576','left');
pipe(20,350,85,14);fl.forEach(function(f){var x=20+f[0];if(x>166&&x<194)return;ci(x,74+f[1]*22,2.2,'#1e63b8');});
rc(170,71,20,28,'#e5e7eb','#475569',2);for(var k=0;k<6;k++)ln(170+k*4,71,170+k*4,99,'#94a3b8',1);
var nd=Math.round(dp/2.5*dirt.length*1.6);for(var i=0;i<Math.min(nd,dirt.length);i++){ci(166-dirt[i][0]*12,73+dirt[i][1]*24,2.3,'#78350f');}
ar(30,85,56,85,'#1e63b8',2);L('P1 '+m(P.lp,2)+' bar',110,48,11,'#1a2333','center',1);L('Filter',180,48,11,'#1a2333','center',1);L('P2 '+m(P.lp-dp,2)+' bar',290,48,11,'#1a2333','center',1);
ln(110,111,110,280,'#ef4444',3);ln(110,280,150,280,'#ef4444',3);ln(285,111,285,200,'#3b82f6',3);
rc(130,140,190,170,'#f8fafc','#94a3b8',10);L('DP switch',316,300,11,'#5b6576','right',1);
rc(150,200,150,44,'rgba(147,197,253,0.45)','#334155',3);rc(150,246,150,44,'rgba(252,165,165,0.5)','#334155',3);
L('LOW −',190,228,11,'#1e40af','center',1);L('HIGH +',190,276,11,'#b91c1c','center',1);
C.strokeStyle='#1a2333';C.lineWidth=3;C.beginPath();C.moveTo(150,245);C.quadraticCurveTo(225,245-2*dfl,300,245);C.stroke();
var top=245-dfl;ar(204,272,204,top+6,'#b91c1c',2);ar(246,272,246,top+6,'#b91c1c',2);
rc(220,186-dfl,10,top-186+dfl,'#64748b','#334155',1);rc(205,180-dfl,40,6,'#334155');
var sy0=152,sy1=180-dfl;C.strokeStyle='#0f7b80';C.lineWidth=2.5;C.beginPath();for(var k=0;k<=10;k++){var y=sy0+(sy1-sy0)*k/10,x=225+(k%2?13:-13);if(k==0||k==10)x=225;if(k)C.lineTo(x,y);else C.moveTo(x,y);}C.stroke();
rc(205,146,40,6,'#334155');rc(219,134,12,12,'#a8620a','#4a2a04',2);L('Set screw',214,128,11,'#a8620a','right',1);
rc(140,150,54,40,'#1a2333',null,6);L('C',150,160,11,'#fde68a','center',1);L('NC',178,160,11,'#cbd5e1','center',1);L('NO',178,182,11,'#cbd5e1','center',1);
var ty=al?178:164;ci(150,171,3,'#fde68a');ln(150,171,166,ty,'#fbbf24',3);ci(166,164,3,al?'#94a3b8':'#22c55e');ci(166,178,3,al?'#22c55e':'#94a3b8');
ln(194,183-dfl,205,183-dfl,'#475569',2);
rc(372,40,256,150,'#1a2333',null,8);L('Filter alarm panel',500,54,11,'#cbd5e1','center',1);
var g=0.5+0.5*Math.sin(T*8);ci(400,86,13,al?'rgba(239,68,68,'+(0.5+0.5*g)+')':'#334155','#94a3b8',2);L(al?(ph==2?'Element changed':'Filter blocked'):'Filter OK',422,86,12,al?'#fca5a5':'#86efac','left',1);
L('ΔP now '+m(dp,2)+' bar',388,118,11,'#fff','left',1);L('Set '+m(P.sp,2)+' bar',388,138,11,'#fde68a','left',1);L('Reset '+m(rs(),2)+' bar',388,158,11,'#bfdbfe','left',1);
L('Low side at trip '+m(P.lp-P.sp,2)+' bar',388,176,11,'#cbd5e1','left');
var gx0=400,gx1=620,gy0=226,gy1=330,TY=function(v){return gy1-v/2.5*(gy1-gy0);},TX=function(t){return gx1-(T-t)/16*(gx1-gx0);};
rc(gx0,gy0,gx1-gx0,gy1-gy0,'#f8fafc','#e2e8f0');ln(gx0,TY(P.sp),gx1,TY(P.sp),'#b91c1c',1,[4,4]);ln(gx0,TY(rs()),gx1,TY(rs()),'#16a34a',1,[4,4]);
L('set',gx1-4,TY(P.sp)-8,11,'#b91c1c','right');L('reset',gx1-4,TY(rs())+9,11,'#16a34a','right');
L('2.5',gx0-4,gy0,11,'#5b6576','right');L('0',gx0-4,gy1,11,'#5b6576','right');
C.strokeStyle='#d9622b';C.lineWidth=2;C.beginPath();hist.forEach(function(q,i){var x=TX(q[0]),y=TY(q[1]);if(i)C.lineTo(x,y);else C.moveTo(x,y);});C.stroke();
L('ΔP across filter, bar',gx0,gy0-10,11,'#d9622b','left',1);L('last 16 s',gx1,gy0-10,11,'#5b6576','right');
mk(1,216,48);mk(2,94,200);mk(3,304,172);mk(4,310,232);mk(5,262,166);mk(6,122,170);mk(7,616,54);mk(8,gx0+16,gy1-14);}
"""
