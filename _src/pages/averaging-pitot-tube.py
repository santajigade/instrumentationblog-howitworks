PAGE = dict(
    slug="averaging-pitot-tube", grp="Flow", name="Averaging Pitot Tube", kw="How an Averaging Pitot Tube Works",
    title="How an Averaging Pitot Tube Works: Animated Diagram and Formula",
    desc="How an averaging pitot tube works, animated: impact ports across the pipe average the velocity profile and the DP gives flow by the square root law.",
    h1="How an Averaging Pitot Tube Works",
    hero="Change the average pipe velocity, the fluid density and the flow coefficient. Watch the impact ports sense the velocity profile and see the DP fall to a quarter when the flow halves.",
    quick="An averaging pitot tube is a bar across the full pipe diameter with several impact ports facing the flow and low pressure ports on the downstream side. The ports average the pressures across the velocity profile, and a DP transmitter measures the difference, which rises with the square of the flow.",
    intro=["A simple pitot tube measures velocity at one point, but the velocity in a pipe changes from the wall to the centre. The averaging pitot tube spreads several sensing ports across the diameter, so one DP reading represents the whole profile.",
           "It goes in through a single small hole in the pipe, sometimes with a hot tap, so it is a low cost way to add flow measurement to large lines. The permanent pressure loss is low compared with an orifice plate because the bar blocks only a small part of the pipe.",
           "Like every DP flow element it needs a well developed flow profile, a correct flow coefficient and careful impulse line installation. Straight run and port alignment matter more than the transmitter itself."],
    sliders=[("v", "Average pipe velocity", 0.5, 4, 2, 0.1, 1, "m/s"), ("rho", "Fluid density", 600, 1200, 1000, 10, 0, "kg/m³"),
             ("k", "Flow coefficient K (example; use the data sheet value)", 0.55, 0.85, 0.65, 0.01, 2, "")],
    outs=[("dp", "DP = ρ ÷ 2 × (v ÷ K)²"), ("q", "Volume flow Q = v × A (pipe ID 200 mm)"), ("half", "DP at half this flow (square law)"), ("ten", "DP at 10 % of this flow")],
    legend=["Flow with a turbulent velocity profile", "Upstream impact ports (high pressure)", "Downstream ports in the wake (low pressure)", "Sensor bar across the full diameter", "DP transmitter on the H and L outlets", "End view: ports spread across the diameter"],
    steps=["The bar spans the whole pipe diameter, with impact ports facing upstream at positions chosen to sample the velocity profile across the pipe area.",
           "The fluid is brought to rest at each impact port, so each port senses the static pressure plus the velocity pressure at that point.",
           "The impact ports open into a common high pressure chamber inside the bar, which averages them into one high pressure.",
           "Ports on the downstream side sit in the wake behind the bar, where the pressure is below the line static pressure, and feed a separate low pressure chamber.",
           "A DP transmitter measures high minus low; the flow is proportional to the square root of that DP, using the flow coefficient K from the sensor data."],
    formula=["Q = K × A × √(2 × DP ÷ ρ)",
             "Rearranged: DP = ρ ÷ 2 × (v ÷ K)², where v = Q ÷ A is the average pipe velocity",
             "Square law: half the flow gives a quarter of the DP, and 10 % flow gives 1 % of the DP",
             "K depends on the bar shape and how much of the pipe it blocks, so it comes from the sensor data sheet or a calibration",
             "Example: v = 2 m/s, ρ = 1000 kg/m³, K = 0.65, pipe ID 200 mm: DP = 500 × (2 ÷ 0.65)² = 4734 Pa = 47.3 mbar; A = 0.0314 m², Q = 2 × 0.0314 × 3600 = 226.2 m³/h"],
    parts=[("Sensor bar", "Profiled bar across the full pipe diameter, shaped to give a stable wake and flow coefficient"),
           ("Impact ports", "Upstream holes that sense the total pressure at several points of the velocity profile"),
           ("Wake ports", "Downstream holes that sense the low pressure in the wake behind the bar"),
           ("Head and manifold", "Bring the two averaged pressures out of the pipe to the transmitter, often through a direct mounted manifold"),
           ("DP transmitter", "Measures the DP and, with square root extraction, gives a signal proportional to flow")],
    uses=[("Large water and cooling lines", "Flow measurement where an orifice would be costly and waste pumping energy."),
          ("Combustion air and flue gas ducts", "Flow measurement in large ducts, often with more than one bar."),
          ("Steam and gas headers", "Flow monitoring with low permanent pressure loss."),
          ("Retrofit installations", "Adding flow measurement through one hole, sometimes by hot tapping while the line stays in service.")],
    pros=["Low permanent pressure loss compared with an orifice plate", "Simple installation through a single hole, even in large pipes", "Cost changes little with pipe size, so it suits large lines"],
    cons=["Needs a good straight run and correct alignment of the ports with the flow", "The small DP at low flow limits the useful turndown", "Ports can plug in dirty or sticky fluids"],
    tips=["Align the impact ports squarely upstream; a rotated bar changes K and the reading.",
          "Respect the upstream and downstream straight run given in the sensor data, or fit a flow conditioner.",
          "On liquid and steam service mount the transmitter below the sensor so the impulse lines stay full; on gas mount it above so condensate drains back.",
          "Choose the transmitter range from the DP at maximum flow; at 10 % flow the DP is only 1 % of that, so a low flow cutoff is normal."],
    faq=[("How is an averaging pitot tube different from a pitot tube?", "A pitot tube senses velocity at one point and must be traversed or placed at a known point. An averaging pitot tube has several ports across the diameter and gives one averaged DP for the whole profile."),
         ("Why is the DP so small?", "The DP equals the velocity pressure ρ v² ÷ 2 divided by K², which is small for liquids at normal pipe velocities and very small for gases. A low range DP transmitter is usually needed."),
         ("Can it be installed without shutting down the line?", "Many designs can be fitted through a hot tap with an isolation valve and an insertion mechanism. The work must follow the site permit and the instructions of the sensor maker."),
         ("Does it need square root extraction?", "Yes. Flow is proportional to the square root of DP, so the square root is taken either in the transmitter or in the control system, but not in both.")],
    cal=[("flow/averaging-pitot-tube-calculator", "Averaging Pitot Tube Calculator"), ("flow/pitot-tube-calculator", "Pitot Tube Calculator"), ("instrumentation-signal/square-root-extraction-calculator", "Square Root Extraction Calculator")],
    glo=[("pitot-tube", "Pitot Tube"), ("square-root-extraction", "Square Root Extraction"), ("permanent-pressure-loss", "Permanent Pressure Loss"), ("low-flow-cutoff", "Low Flow Cutoff")],
    cmp=[],
    tool=[("tools/practice-tests/flow-measurement-quiz", "Flow Measurement Quiz")],
    blog=("averaging-pitot-tube-working-principle", "Averaging pitot tube working principle"))

SCENE = r"""
var cy=215,R=78,pt=[];for(var i=0;i<130;i++)pt.push({x:20+Math.random()*420,y:Math.random()*2-1});
function u(yr){return 60/49*Math.pow(Math.max(0.02,1-Math.abs(yr)),1/7);}
function DP(){return P.rho/2*Math.pow(P.v/P.k,2);}
function Q(){return P.v*Math.PI*0.01*3600;}
function upd(){var d=DP();o('dp',m(d/100,1)+' mbar ('+m(d,0)+' Pa)');o('q',m(Q(),1)+' m³/h');o('half',m(d/4/100,1)+' mbar');o('ten',m(d/100/100,2)+' mbar');}
function step(dt){for(var i=0;i<pt.length;i++){var p=pt[i];p.x+=u(p.y)*P.v*40*dt;if(p.x>440){p.x=20;p.y=Math.random()*2-1;}}}
function draw(){var d=DP();
L('Particle speed scaled; wake swirls only illustrate the low pressure zone',20,22,11,'#5b6576','left');
rc(20,cy-R-12,420,12,'#9aa5b8');rc(20,cy+R,420,12,'#9aa5b8');rc(20,cy-R,420,2*R,'#e6f0fd');
C.fillStyle='#1e63b8';for(var i=0;i<pt.length;i++){var p=pt[i];C.fillRect(p.x-1.5,cy+p.y*R*0.94-1.5,3,3);}
for(var j=-6;j<=6;j++){var yr=j/6.6,len=u(yr)*P.v*12;if(len>9)ar(44,cy+yr*R,44+len,cy+yr*R,'#1a2333',1.4);}
C.strokeStyle='#1a2333';C.lineWidth=1.5;C.beginPath();for(var j=-40;j<=40;j++){var yr=j/41,x=44+u(yr)*P.v*12,y=cy+yr*R;if(j==-40)C.moveTo(x,y);else C.lineTo(x,y);}C.stroke();
C.strokeStyle='rgba(30,99,184,0.55)';C.lineWidth=1.5;for(var k=0;k<6;k++){var sx=270+((T*P.v*25+k*27)%100),sy=cy+(k%2?-1:1)*(14+(k*17)%52),a=T*6+k;C.beginPath();C.arc(sx,sy,6,a,a+4.2);C.stroke();}
rc(243,113,14,180,'#475569',null,3);
[-0.866,-0.5,0.5,0.866].forEach(function(f){var y=cy+f*R;ci(236,y,3.5+1.5*Math.sin(T*6+f*3),null,'rgba(185,28,28,0.7)',2);rc(240,y-3,5,6,'#fbbf24');});
[-0.5,0.5].forEach(function(f){rc(255,cy+f*R-3,5,6,'#60a5fa');});
ln(247,113,247,96,'#b02a52',3);ln(253,113,253,96,'#1e63b8',3);L('H',236,104,11,'#b02a52','center',1);L('L',264,104,11,'#1e63b8','center',1);
rc(180,40,140,56,'#1a2333',null,8);L('DP transmitter',250,54,11,'#cbd5e1','center',1);L(m(d/100,1)+' mbar',250,78,15,'#4ade80','center',1);
ar(30,112,80,112,'#1a2333',2);L('Flow',88,112,12,'#1a2333','left',1);
L('Pipe ID 200 mm, Q = '+m(Q(),1)+' m³/h',230,322,12,'#1a2333','center',1);L('DP = '+m(P.rho,0)+' ÷ 2 × ('+m(P.v,1)+' ÷ '+m(P.k,2)+')² = '+m(d,0)+' Pa',230,342,11,'#5b6576','center');
var ex=550,R2=70;ci(ex,cy,R2+7,'#9aa5b8');ci(ex,cy,R2,'#e6f0fd');ci(ex,cy,R2*Math.SQRT1_2,'rgba(30,99,184,0.10)');C.setLineDash([4,4]);ci(ex,cy,R2*Math.SQRT1_2,null,'#1e63b8',1);C.setLineDash([]);
rc(ex-6,cy-R2,12,2*R2,'#475569');[-0.866,-0.5,0.5,0.866].forEach(function(f){ci(ex,cy+f*R2,3.5,(Math.sin(T*6+f*3)>0)?'#fbbf24':'#f59e0b');});
L('End view',ex,124,11,'#5b6576','center',1);L('Ports sample equal areas',ex,306,11,'#5b6576','center');L('of the pipe (idealised)',ex,320,11,'#5b6576','center');
mk(1,96,cy+R-14);mk(2,214,cy-39);mk(3,278,cy+39);mk(4,272,142);mk(5,316,44);mk(6,612,150);}
"""
