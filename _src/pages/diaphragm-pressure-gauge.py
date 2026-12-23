PAGE = dict(
    slug="diaphragm-pressure-gauge", grp="Pressure", name="Diaphragm Pressure Gauge", kw="How a Diaphragm Pressure Gauge Works",
    title="How a Diaphragm Pressure Gauge Works: Animated Diagram",
    desc="How a diaphragm pressure gauge works, animated: pressure bends a corrugated diaphragm, a push rod turns the movement and the pointer shows the reading.",
    h1="How a Diaphragm Pressure Gauge Works",
    hero="Move the process pressure, gauge range and diaphragm size sliders. Watch the diaphragm bend, the push rod lift and the pointer swing, and see what happens when the pressure goes over range.",
    quick="A diaphragm pressure gauge clamps a thin corrugated metal disc between two flanges. Process pressure under the disc bends it upward, and a push rod passes this small movement to a sector and pinion that turn the pointer over the dial.",
    intro=["The diaphragm pressure gauge is a mechanical gauge that uses a flat, corrugated metal disc instead of a curved Bourdon tube as its sensing element. The disc is clamped at its rim between a lower process flange and an upper flange.",
           "Because the diaphragm has a large area, even a small pressure produces a useful force, so these gauges suit low ranges well. The wide, open lower chamber also makes them a good choice for viscous, dirty or crystallising media that would block a thin Bourdon tube.",
           "Diaphragm gauges are covered in Europe by EN 837 part 3, and the general rules for dial gauges in ASME B40.100. Many designs let the diaphragm rest against a matching contour of the upper flange when overloaded, which gives good overpressure protection."],
    sliders=[("p", "Process pressure", 0, 30, 4, 0.1, 1, "bar"), ("rng", "Gauge range (full scale)", 1, 25, 6, 1, 0, "bar"), ("d", "Effective diaphragm diameter", 40, 160, 60, 5, 0, "mm")],
    outs=[("pc", "Reading as % of range"), ("ang", "Pointer angle on a 270° dial"), ("f", "Force on the diaphragm"), ("band", "Range check")],
    legend=["Process connection and lower flange", "Corrugated diaphragm", "Upper flange with overload contour", "Push rod", "Movement: sector gear and pinion", "Pointer and dial"],
    steps=["Process fluid enters the lower flange and fills the chamber under the diaphragm.",
           "The pressure acts on the full area of the corrugated diaphragm and bends its centre upward by a small amount, roughly in proportion to pressure.",
           "A push rod fixed to the diaphragm centre lifts with it and moves the lever of the sector gear.",
           "The sector gear turns a small pinion, which magnifies the motion so the pointer sweeps across a 270° dial.",
           "If the pressure goes far above range, the diaphragm settles against the shaped upper flange, which carries the load and protects the element."],
    formula=["Pointer angle = 270° × P ÷ full scale range",
             "Force on diaphragm F = P × A, with A = π × D² ÷ 4 (effective area)",
             "Good practice: keep the normal operating pressure between about 25 % and 75 % of full scale",
             "Example: P = 4 bar on a 0 to 6 bar gauge gives 4 ÷ 6 = 66.7 % and a pointer angle of 270 × 0.667 = 180°",
             "With D = 60 mm, A = π × 0.06² ÷ 4 = 0.002827 m², so F = 400000 Pa × 0.002827 m² ≈ 1131 N"],
    parts=[("Lower process flange", "Holds the process connection and forms the open pressure chamber below the diaphragm"),
           ("Corrugated diaphragm", "Thin metal disc whose corrugations give a larger, more linear deflection"),
           ("Upper flange", "Clamps the diaphragm rim and, in overload protected designs, supports it when pressure is too high"),
           ("Push rod and movement", "Carry the diaphragm deflection to the sector and pinion that turn the pointer"),
           ("Dial and pointer", "Show the reading, usually over a 270° arc")],
    uses=[("Low pressure service", "Gas lines, blowers and ducts where a Bourdon tube would be too stiff."),
          ("Viscous and dirty media", "Slurries, sludge and polymers, using the open flange chamber that does not clog easily."),
          ("Corrosive fluids", "Wetted parts can be lined or coated, or made of special alloys, to resist aggressive chemicals."),
          ("Pulsating or overload prone lines", "Pump discharge and filter lines where overpressure protection of the element matters.")],
    pros=["Good sensitivity at low pressures because of the large diaphragm area", "Open chamber suits viscous, dirty and crystallising media", "High overload capability when the diaphragm rests on a matching upper flange contour"],
    cons=["Larger and heavier than a Bourdon tube gauge of the same dial size", "Not suited to very high pressure ranges, where Bourdon tubes are used", "Small deflection means the movement needs careful adjustment for accuracy"],
    tips=["Choose a range so that the normal pressure sits between about 25 % and 75 % of full scale.",
          "On a flanged gauge with an open chamber, do not loosen the flange bolts to clean it while the line is under pressure; isolate and vent first.",
          "Fit a snubber or use a liquid filled case on pulsating service to stop pointer flutter and wear in the movement.",
          "When checking calibration, test both rising and falling pressure, because the diaphragm and movement can show hysteresis."],
    faq=[("What is the difference between a diaphragm gauge and a Bourdon tube gauge?", "A Bourdon tube gauge uses a curved tube that straightens under pressure, which suits medium and high ranges. A diaphragm gauge uses a flat corrugated disc with a large area, which suits low ranges and dirty or viscous media."),
         ("Why is the diaphragm corrugated?", "The corrugations make the disc more flexible and give a larger, more linear deflection than a flat plate of the same thickness."),
         ("Is a diaphragm pressure gauge the same as a gauge with a diaphragm seal?", "No. A diaphragm gauge uses the diaphragm as its measuring element. A diaphragm seal is a separate isolator filled with fill fluid that protects a normal gauge or transmitter."),
         ("Can a diaphragm pressure gauge measure vacuum?", "Yes, compound and vacuum ranges are available. The diaphragm then bends the other way and the dial is marked below zero.")],
    cal=[("pressure/pressure-gauge-range-selector", "Pressure Gauge Range Selector"), ("pressure/pressure-gauge-accuracy-calculator", "Pressure Gauge Accuracy Calculator"), ("pressure/pressure-force-calculator", "Pressure Force Calculator")],
    glo=[("gauge-pressure", "Gauge Pressure"), ("bourdon-tube", "Bourdon Tube"), ("diaphragm-seal", "Diaphragm Seal"), ("overpressure-limit", "Overpressure Limit")],
    cmp=[],
    tool=[("tools/practice-tests/pressure-measurement-quiz", "Pressure Measurement Quiz")],
    blog=("diaphragm-pressure-gauge-working", "Diaphragm pressure gauge working"))

SCENE = r"""
var dots=[];for(var i=0;i<14;i++)dots.push(Math.random());
var cx=160,yb=266,DM=15,dc=470,dcy=168,dr=112;
function frac(){return P.p/P.rng;}
function upd(){var f=frac(),a=270*Math.min(f,1);o('pc',m(f*100,1)+' %');o('ang',m(a,0)+'°'+(f>1?' (at stop)':''));
var A=Math.PI*Math.pow(P.d/1000,2)/4;o('f',m(P.p*1e5*A,0)+' N');
o('band',f>1?'Over range: diaphragm resting on upper flange':f>0.75?'High: pick a larger range':f<0.25?'Low: pick a smaller range':'Good: within 25 to 75 % of range');}
function step(dt){for(var i=0;i<dots.length;i++){dots[i]+=dt*0.5;if(dots[i]>1)dots[i]-=1;}}
function defl(){var f=frac()*(1+0.006*Math.sin(T*6));return DM*clamp(f,0,1.02);}
function dy(x,d){var u=(x-cx)/92;return yb-d*Math.max(0,1-u*u)+2.4*Math.sin((x-68)/7);}
function draw(){var d=defl(),f=frac(),ov=f>1;
L('Diaphragm deflection exaggerated',20,22,11,'#5b6576','left');
L('Side section',cx,44,12,'#5b6576','center',1);
rc(62,58,196,170,'#f1f5f9','#94a3b8',10);
rc(148,288,24,60,'#e6f0fd');ln(148,288,148,348,'#64748b',3);ln(172,288,172,348,'#64748b',3);
for(var i=0;i<dots.length;i++){var y=346-dots[i]*70;if(y>272)ci(154+(i%3)*6,y,2.6,'#1e63b8');}
C.fillStyle='#bfdbfe';C.beginPath();C.moveTo(68,272);for(var x=68;x<=252;x+=3)C.lineTo(x,dy(x,d)+2);C.lineTo(252,272);C.closePath();C.fill();
rc(56,272,208,18,'#64748b');C.clearRect(148,272,24,18);rc(148,272,24,18,'#bfdbfe');
rc(56,234,208,14,'#64748b');C.fillStyle='#f1f5f9';C.beginPath();C.moveTo(70,248);for(var x=70;x<=250;x+=3){var u=(x-cx)/92;C.lineTo(x,yb-DM*Math.max(0,1-u*u)-3);}C.lineTo(250,248);C.closePath();C.fill();
rc(60,236,10,52,'#334155');rc(250,236,10,52,'#334155');
C.strokeStyle=ov?'#dc2626':'#b45309';C.lineWidth=2.5;C.beginPath();for(var x=68;x<=252;x+=2){var y=dy(x,d);if(x==68)C.moveTo(x,y);else C.lineTo(x,y);}C.stroke();
var rt=150-d*2.2;ln(cx,yb-d,cx,rt,'#334155',3.5);ci(cx,rt,3.5,'#334155');
var pv=[108,128],ang=-0.9+(d/DM)*0.55,le=[pv[0]+58*Math.cos(ang),pv[1]-58*Math.sin(ang)];
ln(cx,rt,le[0],le[1],'#475569',2);ln(pv[0],pv[1],le[0],le[1],'#475569',3);ci(pv[0],pv[1],5,'#475569');
var c0=-Math.PI/4+(d/DM-0.5)*0.55;C.strokeStyle='#a16207';C.lineWidth=7;C.beginPath();C.arc(pv[0],pv[1],56,c0-0.55,c0+0.55);C.stroke();
ln(pv[0],pv[1],pv[0]+52*Math.cos(c0-0.55),pv[1]+52*Math.sin(c0-0.55),'#a16207',2.5);ln(pv[0],pv[1],pv[0]+52*Math.cos(c0+0.55),pv[1]+52*Math.sin(c0+0.55),'#a16207',2.5);for(var k=-10;k<=10;k++){var a=c0+k*0.055;ln(pv[0]+52*Math.cos(a),pv[1]+52*Math.sin(a),pv[0]+61*Math.cos(a),pv[1]+61*Math.sin(a),'#713f12',1.2);}
var pa=Math.PI*1.5*Math.min(f,1.02),px=pv[0]+69*Math.cos(-Math.PI/4),py=pv[1]+69*Math.sin(-Math.PI/4);
ci(px,py,9,'#fde68a','#a16207',2);for(var k=0;k<8;k++){var a=pa*3+k*Math.PI/4;ln(px+6*Math.cos(a),py+6*Math.sin(a),px+11*Math.cos(a),py+11*Math.sin(a),'#a16207',1.5);}
ar(276,dcy,330,dcy,'#94a3b8',2);L('drives pointer',303,dcy-14,11,'#5b6576','center');
ci(dc,dcy,dr+8,'#334155');ci(dc,dcy,dr,'#ffffff','#94a3b8');
var st=[0.2,0.5,1,2,5],s=st[0];for(var i=0;i<st.length;i++){s=st[i];if(P.rng/s<=10)break;}
for(var v=0;v<=P.rng+1e-6;v+=s/5){var a=Math.PI*0.75+Math.PI*1.5*v/P.rng,maj=Math.abs(v/s-Math.round(v/s))<1e-6;ln(dc+(maj?dr-16:dr-9)*Math.cos(a),dcy+(maj?dr-16:dr-9)*Math.sin(a),dc+(dr-3)*Math.cos(a),dcy+(dr-3)*Math.sin(a),'#1a2333',maj?2:1);
if(maj)L(m(v,s<1?1:0),dc+(dr-30)*Math.cos(a),dcy+(dr-30)*Math.sin(a),11,'#1a2333','center',1);}
C.strokeStyle='#16a34a';C.lineWidth=5;C.beginPath();C.arc(dc,dcy,dr-6,Math.PI*0.75+Math.PI*1.5*0.25,Math.PI*0.75+Math.PI*1.5*0.75);C.stroke();
L('bar',dc,dcy+44,12,'#5b6576','center',1);L(m(P.p,1)+' bar',dc,dcy+66,13,ov?'#dc2626':'#1a2333','center',1);
var a=Math.PI*0.75+Math.PI*1.5*Math.min(f*(1+0.006*Math.sin(T*6)),1.02);ln(dc-16*Math.cos(a),dcy-16*Math.sin(a),dc+(dr-18)*Math.cos(a),dcy+(dr-18)*Math.sin(a),'#dc2626',3);ci(dc,dcy,7,'#1a2333');
L('Green arc: 25 to 75 % of range',dc,dcy+dr+24,11,'#16a34a','center',1);
if(ov)L('Over range: diaphragm on upper flange',cx,212,11,'#dc2626','center',1);
L('Process pressure',cx+20,340,11,'#1e63b8','left',1);
mk(1,120,300);mk(2,214,dy(214,d));mk(3,240,241);mk(4,178,196);mk(5,82,96);mk(6,dc+dr-4,dcy-dr+10);}
"""
