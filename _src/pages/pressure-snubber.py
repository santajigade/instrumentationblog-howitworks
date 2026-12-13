PAGE = dict(
    slug="pressure-snubber", grp="Pressure", name="Pressure Snubber", kw="How a Pressure Snubber Works",
    title="How a Pressure Snubber Works: Animated Diagram and Formula",
    desc="How a pressure snubber works, animated: a porous disc slows the flow into the gauge so fast pump pulsation is damped while the mean pressure still shows.",
    h1="How a Pressure Snubber Works",
    hero="Change the pulsation frequency, the snubber time constant and the pulsation amplitude. Watch the line pressure swing while the gauge needle behind the snubber stays almost still.",
    quick="A pressure snubber is a small restriction, such as a porous metal disc or a loose piston, fitted between the process and a gauge or switch. It slows the flow of fluid into the instrument, so fast pressure pulses are smoothed out while the steady mean pressure still reaches the instrument.",
    intro=["Reciprocating pumps, compressors and fast closing valves create pressure pulses and spikes. A gauge connected straight to such a line shows a needle that flutters, and the pointer mechanism wears out quickly.",
           "A snubber puts a deliberate flow restriction in the gauge connection. Together with the small volume of the gauge element it behaves like a filter that lets slow changes through and blocks fast ones.",
           "The result is a readable, steady needle and protection of the Bourdon tube or sensor from shock. The price is a slower response to real changes in process pressure."],
    sliders=[("f", "Pulsation frequency", 1, 20, 5, 0.5, 1, "Hz"), ("tau", "Snubber time constant τ", 0.05, 2, 0.5, 0.05, 2, "s"), ("a", "Line pulsation amplitude", 0.5, 5, 3, 0.1, 1, "bar")],
    outs=[("r", "Amplitude ratio at the gauge"), ("sw", "Gauge needle swing"), ("lag", "Phase lag of the gauge"), ("t99", "Time to follow a real step (99 %)")],
    legend=["Reciprocating pump making pulsation", "Process line at 10 bar mean pressure", "Snubber body", "Porous sintered disc restriction", "Pressure gauge reading the smoothed pressure", "Pressure traces: line against gauge"],
    steps=["The pump delivers in strokes, so the line pressure swings above and below its mean value many times per second.",
           "Fluid must pass through the fine pores of the snubber disc before it reaches the gauge element.",
           "The restriction limits how fast fluid can flow in or out, so the pressure inside the gauge cannot follow fast swings.",
           "Slow changes have enough time to pass, so the gauge settles at the mean line pressure.",
           "The higher the restriction or the larger the volume behind it, the longer the time constant and the stronger the damping."],
    formula=["Amplitude ratio for a first order lag: r = 1 ÷ √(1 + (2π × f × τ)²)",
             "Phase lag: φ = atan(2π × f × τ); response to a real step reaches 63 % in τ and 99 % in about 4.6 τ",
             "τ = R × C, where R is the flow resistance of the snubber and C the fluid capacity of the gauge element",
             "This is a linear model; a real porous disc behaves partly like an orifice, so τ changes somewhat with fluid and pressure",
             "Example: f = 5 Hz, τ = 0.5 s, ±3 bar: 2π × 5 × 0.5 = 15.7, r = 1 ÷ √(1 + 246.7) = 0.064, gauge swing ±0.19 bar, lag 86.4°, 99 % step time 2.3 s"],
    parts=[("Snubber body", "Threaded fitting, usually stainless steel or brass, placed between process and gauge"),
           ("Porous disc", "Sintered metal element with fine pores; the grade sets the damping"),
           ("Piston type insert", "Alternative design with a loose pin moving in a bore; its clearance forms the restriction and it self cleans as it moves"),
           ("Adjustable needle", "Some snubbers use a needle valve so the damping can be set in the field"),
           ("Instrument", "Gauge, transmitter or switch whose element volume forms the capacity")],
    uses=[("Pump discharge gauges", "Steady readings on reciprocating and gear pump outlets."),
          ("Compressor lines", "Smooths pulsation from piston compressors on gauges and switches."),
          ("Hydraulic systems", "Protects gauges from shock when valves close fast."),
          ("Pressure switches", "Stops chattering contacts caused by pressure pulses near the set point.")],
    pros=["Cheap and simple way to get a steady reading", "Protects the Bourdon tube and movement from fatigue and shock", "No power or adjustment needed for disc types"],
    cons=["Slows the response to real pressure changes", "Fine pores can plug in dirty or viscous fluids", "Hides real pulsation that might need attention in the process"],
    tips=["Choose a coarse disc grade for oil and viscous fluids and a fine grade for air, gas and water.",
          "If a snubbed gauge slowly drifts or stays at one value, suspect a plugged disc before suspecting the gauge.",
          "Fit an isolation valve before the snubber so it can be removed and cleaned without stopping the line.",
          "For severe pulsation combine a snubber with a liquid filled gauge, and do not use a snubber where a fast trip is needed."],
    faq=[("What does a pressure snubber do?", "It damps fast pressure pulses before they reach a gauge or switch, so the reading is steady and the instrument is protected."),
         ("Does a snubber change the reading?", "It does not change the steady mean pressure. It only slows how quickly the instrument follows changes."),
         ("What is the difference between a disc and a piston snubber?", "A disc snubber uses a sintered porous element. A piston snubber uses a loose pin in a bore, which moves with the pulses and keeps the gap clean in dirtier fluids."),
         ("Can I use a snubber on a pressure transmitter?", "Yes, though most transmitters also have electronic damping. Use the snubber mainly for mechanical protection against spikes and use electronic damping for smoothing.")],
    cal=[("pressure/pressure-gauge-range-selector", "Pressure Gauge Range Selector"), ("pressure/pressure-gauge-accuracy-calculator", "Pressure Gauge Accuracy Calculator"), ("pressure/water-hammer-calculator", "Water Hammer Calculator")],
    glo=[("snubber", "Snubber"), ("gauge-pressure", "Gauge Pressure")],
    cmp=[],
    tool=[("tools/practice-tests/pressure-measurement-quiz", "Pressure Measurement Quiz")],
    blog=("pressure-snubber-working-principle-types-selection", "Pressure snubber working principle, types and selection"))

SCENE = r"""
var ts=0,pg=10,hist=[],pts=[],SLOW=10;for(var i=0;i<40;i++)pts.push({x:Math.random()*400,o:Math.random()*2-1});
function wr(){return 2*Math.PI*P.f*P.tau;}
function upd(){var w=wr(),r=1/Math.sqrt(1+w*w);o('r',m(r*100,1)+' %');o('sw','±'+m(P.a*r,2)+' bar');o('lag',m(Math.atan(w)*180/Math.PI,1)+'°');o('t99',m(4.6*P.tau,2)+' s');}
function pl(t){return 10+P.a*Math.sin(2*Math.PI*P.f*t);}
function step(dt){var n=10,h=dt/SLOW/n;for(var k=0;k<n;k++){ts+=h;pg+=(pl(ts)-pg)*Math.min(1,h/P.tau);}hist.push([T,pl(ts),pg]);while(hist.length&&T-hist[0][0]>5)hist.shift();var v=40+30*Math.sin(2*Math.PI*P.f*ts);for(var i=0;i<pts.length;i++){pts[i].x+=v*dt;if(pts[i].x>400)pts[i].x-=400;}}
function gauge(cx,cy,R,v){ci(cx,cy,R,'#ffffff','#334155',3);for(var k=0;k<=8;k++){var a=Math.PI*0.75+k/8*Math.PI*1.5;ln(cx+(R-8)*Math.cos(a),cy+(R-8)*Math.sin(a),cx+(R-2)*Math.cos(a),cy+(R-2)*Math.sin(a),'#334155',1.5);if(k%2==0)L(String(k*2),cx+(R-18)*Math.cos(a),cy+(R-18)*Math.sin(a),11,'#334155','center');}
var a=Math.PI*0.75+clamp(v/16,0,1)*Math.PI*1.5;ln(cx,cy,cx+(R-12)*Math.cos(a),cy+(R-12)*Math.sin(a),'#b02a52',2.5);ci(cx,cy,4,'#1a2333');L('bar',cx,cy+22,11,'#5b6576','center');}
function draw(){var p=pl(ts),cr=0.5+0.5*Math.sin(2*Math.PI*P.f*ts);
L('Pulsation slowed down 10 times',20,22,11,'#5b6576','left');
rc(20,238,400,30,'#e6f0fd');rc(20,232,400,6,'#9aa5b8');rc(20,268,400,6,'#9aa5b8');C.fillStyle='#1e63b8';pts.forEach(function(q){C.fillRect(20+q.x-1.5,253+q.o*10-1.5,3,3);});
rc(20,284,90,40,'#1a2333',null,6);var px=34+cr*30;rc(px,292,26,24,'#94a3b8');ln(20,304,px,304,'#94a3b8',3);L('Pump',65,336,11,'#334155','center',1);
rc(208,170,24,62,'#e6f0fd');rc(204,170,4,62,'#9aa5b8');rc(232,170,4,62,'#9aa5b8');
rc(196,140,48,38,'#94a3b8','#475569',4);for(var k=0;k<5;k++)for(var j=0;j<3;j++)ci(204+k*8,152+j*8,1.6,'#475569');
rc(210,128,20,12,'#cbd5e1','#64748b',2);
gauge(220,82,46,pg);
rc(250,190,150,30,'#1a2333',null,6);L('Line '+m(p,2)+' bar',260,205,12,'#fff','left',1);
var gx=436,gy=50,gw=184,gh=230,y=function(v){return gy+gh-20-(v-4)/12*(gh-60);};rc(gx,gy,gw,gh,'#f8fafc','#e2e8f0',8);L('Pressure, last 5 s',gx+10,gy+14,11,'#5b6576','left',1);
[4,10,16].forEach(function(v){ln(gx+24,y(v),gx+gw-6,y(v),'#e2e8f0',1);L(String(v),gx+20,y(v),11,'#5b6576','right');});
C.lineWidth=1.8;C.strokeStyle='#1e63b8';C.beginPath();hist.forEach(function(h,i){var X=gx+gw-6-(T-h[0])/5*(gw-30);if(i)C.lineTo(X,y(h[1]));else C.moveTo(X,y(h[1]));});C.stroke();
C.lineWidth=2.6;C.strokeStyle='#b02a52';C.beginPath();hist.forEach(function(h,i){var X=gx+gw-6-(T-h[0])/5*(gw-30);if(i)C.lineTo(X,y(h[2]));else C.moveTo(X,y(h[2]));});C.stroke();
ln(gx+10,gy+gh+16,gx+28,gy+gh+16,'#1e63b8',2);L('line',gx+32,gy+gh+16,11,'#1e63b8','left',1);ln(gx+80,gy+gh+16,gx+98,gy+gh+16,'#b02a52',2.6);L('gauge',gx+102,gy+gh+16,11,'#b02a52','left',1);
rc(gx,gy+gh+32,gw,40,'#1a2333',null,6);L('Gauge '+m(pg,2)+' bar',gx+10,gy+gh+52,13,'#fbbf24','left',1);
mk(1,128,304);mk(2,330,253);mk(3,170,150);mk(4,264,152);mk(5,284,82);mk(6,gx+gw-14,gy+14);}
"""
