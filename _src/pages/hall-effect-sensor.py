PAGE = dict(
    slug="hall-effect-sensor", grp="Switches", name="Hall Effect Sensor", kw="How a Hall Effect Sensor Works",
    title="How a Hall Effect Sensor Works: Animated Diagram and Formula",
    desc="How a Hall effect sensor works, animated: a magnetic field pushes moving charges to one edge of a thin plate and a small Hall voltage appears across it.",
    h1="How a Hall Effect Sensor Works",
    hero="Change the magnetic field, including its direction, and the bias current. Watch the electrons drift to one edge, the Hall voltage build up and the switch output turn on.",
    quick="A Hall effect sensor passes a small current through a thin semiconductor plate. A magnetic field across the plate pushes the moving charges to one side, creating a Hall voltage proportional to the field, which the sensor amplifies or compares with a threshold.",
    intro=["The Hall effect was discovered by Edwin Hall in 1879. When current flows through a conductor in a magnetic field, the Lorentz force pushes the moving charges sideways until an electric field across the conductor balances it.",
           "The voltage across the plate is called the Hall voltage. It is very small in metals, so practical sensors use thin, lightly doped semiconductor plates where fewer charge carriers move faster and give a much larger voltage.",
           "A Hall sensor chip combines the plate with an amplifier and, for switch types, a comparator with hysteresis. This gives non contact sensing of magnets, gear teeth, shaft speed, position and current."],
    sliders=[("b", "Magnetic flux density B", -200, 200, 100, 5, 0, "mT"), ("i", "Bias current I", 0.5, 5, 1, 0.1, 1, "mA")],
    outs=[("vh", "Hall voltage V_H"), ("rh", "Hall coefficient 1 ÷ (n q)"), ("pol", "Polarity"), ("sw", "Switch output (example threshold 20 mV)")],
    legend=["Hall plate (n type semiconductor)", "Bias current source", "Magnetic field B through the plate", "Charge build up on the plate edges", "Hall voltage contacts and meter", "Comparator and switch output"],
    steps=["A constant bias current flows through the thin Hall plate from one end to the other.",
           "A magnetic field passes through the plate at right angles to the current.",
           "The Lorentz force pushes the moving electrons towards one edge of the plate.",
           "Charge builds up until the electric field across the plate balances the magnetic force, leaving a steady Hall voltage.",
           "The sensor amplifies the Hall voltage for a linear output, or compares it with a threshold to switch an output on and off."],
    formula=["V_H = I × B ÷ (n × q × t)", "n = carrier density, q = 1.602 × 10⁻¹⁹ C, t = plate thickness",
             "Example plate: n = 10²¹ per m³ and t = 10 µm",
             "With I = 1 mA and B = 100 mT: V_H = 0.001 × 0.1 ÷ (10²¹ × 1.602 × 10⁻¹⁹ × 10⁻⁵) ≈ 62.4 mV",
             "Reversing B reverses the sign of V_H"],
    parts=[("Hall plate", "Thin semiconductor element where the Hall voltage is produced"), ("Bias supply", "Constant current or voltage that drives carriers through the plate"),
           ("Amplifier", "Raises the small Hall voltage to a usable level and compensates offset and temperature"), ("Comparator with hysteresis", "Switches the output at the operate point and releases it at a lower field"),
           ("Output stage", "Open collector NPN, PNP or analog voltage output to the PLC or controller")],
    uses=[("Speed sensing", "Counting gear teeth or magnets on a shaft for speed and zero speed detection."), ("Position and limit sensing", "Detecting a magnet on a cylinder piston, door or valve stem."),
          ("Current measurement", "Measuring the magnetic field around a conductor for non contact current sensing."), ("Motor commutation", "Sensing rotor position in brushless DC motors.")],
    pros=["Non contact sensing with no wear", "Works at zero speed, unlike a variable reluctance pickup", "Sealed solid state construction tolerates dust, oil and vibration"],
    cons=["Needs a magnet or ferrous target and a short air gap", "Hall voltage drifts with temperature and needs compensation", "Strong stray magnetic fields near cables or motors can cause false switching"],
    tips=["Check the air gap first when a Hall speed sensor drops pulses; it is the most common cause.",
          "Confirm whether the sensor is unipolar, bipolar or latching; a latching type needs alternate north and south poles.",
          "Match the output type, NPN or PNP, to the PLC input card and fit a pull up resistor for open collector outputs.",
          "Route sensor cables away from motor power cables and VFD outputs to avoid noise."],
    faq=[("What is the Hall effect?", "It is the voltage that appears across a current carrying conductor when a magnetic field is applied at right angles to the current, caused by the Lorentz force on the moving charges."),
         ("Why are Hall sensors made from semiconductors?", "The Hall voltage is inversely proportional to carrier density. Semiconductors have far fewer carriers than metals, so they give a much larger, measurable voltage."),
         ("What is the difference between a linear and a switch Hall sensor?", "A linear sensor gives an output proportional to the field. A switch type compares the Hall voltage with a threshold and gives an on off output."),
         ("Can a Hall sensor detect a non magnetic metal?", "Not directly. It needs a magnetic field, so targets are magnets or ferrous gear teeth used with a back bias magnet.")],
    cal=[("plc-signal/encoder-rpm-calculator", "Encoder RPM Calculator")],
    glo=[("encoder", "Encoder")],
    cmp=[("pnp-vs-npn-sensor", "PNP vs NPN Sensor")],
    tool=[("tools/practice-tests/plc-and-signals-quiz", "PLC and Signals Quiz")],
    blog=("how-a-hall-effect-sensor-works", "How a Hall effect sensor works"))

SCENE = r"""
var N=70,el=[];for(var i=0;i<N;i++)el.push({x:185+Math.random()*270,y:Math.random()});
function vh(){return P.i*P.b/1.602;}
function upd(){var v=vh();o('vh',m(v,1)+' mV');o('rh','6.24 × 10⁻³ m³/C');o('pol',P.b>0?'Top edge positive':P.b<0?'Bottom edge positive':'No field, no Hall voltage');o('sw',v>20?'ON':'OFF');}
function step(dt){var u=30+P.i*25;for(var i=0;i<N;i++){var e=el[i];e.x-=u*dt;e.y=clamp(e.y+P.b/200*0.5*dt,0.14,0.86);if(e.x<186){e.x=454;e.y=Math.random();}}}
function draw(){var v=vh();
L('Electron drift slowed, deflection exaggerated',20,22,11,'#5b6576','left');
var px=180,py=110,pw=280,ph=120;rc(px,py,pw,ph,'#e7eefb','#475569',6);L('Hall plate',205,100,11,'#1a2333','left',1);
var a=Math.min(1,Math.abs(P.b)/200),pu=0.6+0.4*Math.sin(T*3);for(var gx=210;gx<=430;gx+=44)for(var gy=130;gy<=210;gy+=40){if(!P.b)continue;C.globalAlpha=0.25+0.6*a*pu;ci(gx,gy,6,null,'#6b3fb0',1.5);if(P.b>0)ci(gx,gy,2,'#6b3fb0');else{ln(gx-4,gy-4,gx+4,gy+4,'#6b3fb0',1.5);ln(gx-4,gy+4,gx+4,gy-4,'#6b3fb0',1.5);}C.globalAlpha=1;}
for(var i=0;i<N;i++){var e=el[i];ci(e.x,py+8+e.y*(ph-16),3,'#1e63b8');}
var nc=Math.round(12*Math.min(1,Math.abs(v)/150));for(var c=0;c<nc;c++){var cx=196+c*22,top=P.b>0;L(top?'+':'−',cx,py+10,13,top?'#c2410c':'#1e63b8','center',1);L(top?'−':'+',cx,py+ph-10,13,top?'#1e63b8':'#c2410c','center',1);}
L(P.b>0?'B out of page':P.b<0?'B into page':'B = 0',200,243,11,'#6b3fb0','left',1);
rc(60,145,70,50,'#1a2333',null,6);L('Current',95,162,11,'#fff','center',1);L('source',95,178,11,'#fff','center',1);ln(130,170,180,170,'#c2410c',2.5);ar(138,156,170,156,'#c2410c',2);L('I',154,145,12,'#c2410c','center',1);
ln(95,195,95,212,'#475569',2);ln(83,212,107,212,'#475569',2);ln(87,217,103,217,'#475569',2);ln(91,222,99,222,'#475569',2);
ln(460,170,490,170,'#c2410c',2.5);ln(490,170,490,190,'#475569',2);ln(478,190,502,190,'#475569',2);ln(482,195,498,195,'#475569',2);ln(486,200,494,200,'#475569',2);
ln(320,py,320,85,'#1a2333',2);ln(320,85,560,85,'#1a2333',2);ln(560,85,560,142,'#1a2333',2);ln(320,py+ph,320,255,'#1a2333',2);ln(320,255,560,255,'#1a2333',2);ln(560,198,560,255,'#1a2333',2);
ci(320,py,4,'#1a2333');ci(320,py+ph,4,'#1a2333');ci(560,170,28,'#ffffff','#1a2333',2);L(m(v,1),560,164,12,'#1a2333','center',1);L('mV',560,181,11,'#5b6576','center');
ln(480,255,480,285,'#1a2333',2);var on=v>20;rc(430,285,100,36,on?'#f0fdf4':'#ffffff',on?'#16a34a':'#475569',6);L('Comparator',480,303,11,'#1a2333','center',1);ln(530,303,563,303,'#475569',2);
ci(575,303,10,on?'#fde047':'#e2e8f0','#475569',1.5);if(on){for(var k=0;k<6;k++){var aa=k*Math.PI/3+T*2;ln(575+13*Math.cos(aa),303+13*Math.sin(aa),575+18*Math.cos(aa),303+18*Math.sin(aa),'#f59e0b',2);}}L('Output',575,334,11,'#5b6576','center');
mk(1,190,100);mk(2,60,140);mk(3,448,124);mk(4,474,226);mk(5,596,142);mk(6,416,303);}
"""
