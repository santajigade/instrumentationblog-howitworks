PAGE = dict(
    slug="ip-converter", grp="Control Valve", name="I to P Converter", kw="How an I to P Converter Works",
    title="How an I to P Converter Works: Animated Diagram and Formula",
    desc="How an I to P converter works, animated: a coil moves a flapper over a nozzle, a relay boosts the air and 4 to 20 mA becomes 0.2 to 1.0 bar to the valve.",
    h1="How an I to P Converter Works",
    hero="Change the 4 to 20 mA signal and watch the coil pull the flapper toward the nozzle, the relay raise the output pressure and the valve stem move. Then lower the air supply to see when the output can no longer reach its target.",
    quick="An I to P converter turns a 4 to 20 mA control signal into a proportional air pressure, usually 0.2 to 1.0 bar or 3 to 15 psi. A coil moves a flapper over a nozzle to change a pilot pressure, a relay boosts it to the output, and a feedback bellows balances the coil force so the output follows the current closely.",
    intro=["Control systems speak in milliamps but most control valves still move on air. The I to P converter, also written I/P, is the small device in between, mounted on the valve yoke or in a panel near it.",
           "Inside, the heart is a flapper nozzle pair. A tiny change in the gap between flapper and nozzle gives a large change in nozzle back pressure, and a pneumatic relay boosts that pilot pressure into enough air flow to fill an actuator.",
           "Many modern positioners have the I to P stage built in, but standalone converters are still common on simple loops, dampers and older plants. Knowing how the flapper, relay and feedback work makes calibration and fault finding much easier."],
    sliders=[("i", "Control signal from the DCS", 4, 20, 12, 0.1, 1, "mA"), ("ps", "Instrument air supply pressure", 0.6, 2.5, 1.4, 0.1, 1, "bar")],
    outs=[("p", "Output pressure = 0.2 + 0.05 × (I − 4) bar"), ("psi", "Same signal on a 3 to 15 psi unit"), ("pc", "Signal in percent of span"), ("tr", "Valve travel, air to open, spring 0.2 to 1.0 bar")],
    legend=["Coil (torque motor) fed by the 4 to 20 mA signal", "Flapper beam and pivot", "Nozzle with fixed restriction", "Pneumatic relay (booster)", "Feedback bellows", "Valve actuator, air to open", "Instrument air supply"],
    steps=["The 4 to 20 mA signal flows through a coil, producing a magnetic force on the flapper beam in proportion to the current.",
           "As the force rises, the flapper moves closer to the nozzle and less air escapes, so the pressure behind the nozzle rises.",
           "Air reaches the nozzle through a small fixed restriction, so the nozzle back pressure acts as a pilot signal for the relay.",
           "The relay amplifies the pilot pressure and supplies or exhausts air to the output until output and pilot are in balance.",
           "The output pressure also feeds a feedback bellows that pushes the flapper back, so the beam settles where coil force and feedback force balance and the output tracks the current."],
    formula=["Pout = 0.2 + 0.05 × (I − 4) bar, for 4 to 20 mA in and 0.2 to 1.0 bar out",
             "On a 3 to 15 psi unit: Pout = 3 + 0.75 × (I − 4) psi",
             "Percent of span = (I − 4) ÷ 16 × 100, the same in and out for a linear converter",
             "Ideal model used here: the output cannot rise above the supply pressure",
             "Example: 12 mA gives 0.2 + 0.05 × 8 = 0.60 bar, which is 50 % of span or 9.0 psi on a 3 to 15 psi unit; with a 0.2 to 1.0 bar spring the valve is 50 % open"],
    parts=[("Coil and magnet", "Turns the input current into a force on the flapper beam"),
           ("Flapper and nozzle", "Very sensitive detector: a gap change of a fraction of a millimetre changes the nozzle back pressure over its full range"),
           ("Fixed restriction", "Small orifice that feeds supply air to the nozzle, so the nozzle pressure depends on the flapper gap"),
           ("Pneumatic relay", "Boosts the pilot pressure into a large air flow, filling and venting the actuator quickly"),
           ("Feedback bellows and range spring", "Feed the output pressure back to the beam and set zero and span")],
    uses=[("Control valves", "Driving spring and diaphragm actuators on flow, pressure, level and temperature loops."),
          ("Dampers and louvres", "Positioning pneumatic damper drives on fans, boilers and HVAC systems."),
          ("Split range and pneumatic systems", "Feeding pneumatic positioners or two valves set to different parts of the signal range."),
          ("Upgrading old plants", "Connecting a new DCS with mA outputs to existing pneumatic valves and controllers.")],
    pros=["Simple, robust and fast, with no moving parts other than the flapper and relay", "Lets an electronic control system drive pneumatic actuators", "Fails to low output on loss of signal, which suits fail safe valve design"],
    cons=["Uses air continuously through the nozzle, even at steady state", "Sensitive to dirty, wet or oily instrument air, which can block the restriction or nozzle", "Controls pressure, not valve position, so friction and stiction in the valve are not corrected"],
    tips=["Check the supply pressure first: many converters need a supply well above the maximum output, often about 1.4 bar for a 0.2 to 1.0 bar unit; see the datasheet.",
          "Calibrate with a known mA source and a test gauge at 4, 8, 12, 16 and 20 mA, adjusting zero first and span second.",
          "If the output hunts or drifts, look for water or oil in the air and clean or replace the filter regulator.",
          "Mount the converter as the datasheet shows; some units are sensitive to position and vibration."],
    faq=[("What is the output range of an I to P converter?", "The common ranges are 0.2 to 1.0 bar and 3 to 15 psi for a 4 to 20 mA input. Some units also offer split ranges or reverse action."),
         ("What is the difference between an I to P converter and a positioner?", "An I to P converter controls output pressure only. A positioner measures the valve stem position and adjusts the air until the stem reaches the demanded position."),
         ("Why does an I to P converter bleed air all the time?", "Air flows through the fixed restriction and out of the nozzle continuously, because the flapper never seals fully. This bleed is what makes the nozzle pressure sensitive to the gap."),
         ("What happens if the 4 to 20 mA signal is lost?", "With no current the coil force falls, the flapper moves away, the output falls toward zero and an air to open valve closes under its spring.")],
    cal=[("control-valve/actuator-bench-set-calculator", "Actuator Bench Set Calculator"), ("control-valve/split-range-calculator", "Split Range Calculator"), ("instrumentation-signal/signal-converter-calculator", "Signal Converter Calculator")],
    glo=[("ip-converter", "I to P Converter"), ("valve-positioner", "Valve Positioner"), ("valve-actuator", "Valve Actuator")],
    cmp=[],
    tool=[("tools/troubleshooting/control-valve-fault-finder", "Control Valve Fault Finder")],
    blog=("valve-actuator-types-applications", "Valve actuator types and applications"))

SCENE = r"""
var pd=-1;
function tgt(){return 0.2+0.05*(P.i-4);}
function pout(){return Math.min(tgt(),P.ps);}
function pcs(){return (pout()-0.2)/0.8*100;}
function upd(){var p=pout(),lim=P.ps<tgt();o('p',m(p,2)+' bar'+(lim?' (limited by supply)':''));o('psi',m(3+12*pcs()/100,1)+' psi');o('pc',m(pcs(),1)+' %');o('tr',m(clamp(pcs(),0,100),1)+' % open');}
function step(dt){var p=pout();if(pd<0)pd=p;pd+=(p-pd)*Math.min(1,dt*3);}
function dots(path,off,col,gap){var acc=0;gap=gap||18;for(var k=0;k<path.length-1;k++){var a=path[k],b=path[k+1],l=Math.hypot(b[0]-a[0],b[1]-a[1]);for(var s=((off-acc)%gap+gap)%gap;s<l;s+=gap)ci(a[0]+(b[0]-a[0])*s/l,a[1]+(b[1]-a[1])*s/l,2.6,col);acc+=l;}}
function draw(){var f=(pd-0.2)/0.8,gap=2+8*(1-clamp(f,0,1)),lim=P.ps<tgt();
L('Flapper gap and air flow exaggerated',20,22,11,'#5b6576','left');
rc(20,170,76,64,'#1a2333',null,8);L('DCS AO',58,186,11,'#cbd5e1','center',1);L(m(P.i,1)+' mA',58,212,13,'#4ade80','center',1);
ln(96,192,160,192,'#334155',2);ln(96,218,160,218,'#334155',2);var sp=T*(6+P.i*2.5);dots([[96,192],[160,192]],sp,'#1e63b8',16);dots([[160,218],[96,218]],sp,'#1e63b8',16);
var yE=172-gap-4,sl=(yE-162)/175;function by(x){return 162+sl*(x-125);}
rc(160,186,46,40,'#fde68a','#92400e',4);for(var k=0;k<5;k++)ln(164+k*9,186,170+k*9,226,'#b45309',1.5);L('Coil',183,238,11,'#1a2333','center',1);
ln(183,186,183,by(183)+3,'#334155',3);
var g2=0.3+0.3*Math.sin(T*5);C.strokeStyle='rgba(217,98,43,'+g2*(0.4+0.6*(P.i-4)/16)+')';C.lineWidth=1.5;C.beginPath();C.arc(183,206,26,Math.PI*1.15,Math.PI*1.85);C.stroke();
C.strokeStyle='#475569';C.lineWidth=2;C.beginPath();for(var k=0;k<=6;k++){var y=186+k*(40/6),x=k%2?232:226;if(k==0)C.moveTo(x,y);else C.lineTo(x,y);}C.stroke();C.beginPath();for(var k=0;k<=6;k++){var y=186+k*(40/6),x=k%2?258:264;if(k==0)C.moveTo(x,y);else C.lineTo(x,y);}C.stroke();
ln(226,226,264,226,'#475569',2);ln(245,186,245,by(245)+3,'#334155',3);L('Bellows',240,254,11,'#1a2333','right',1);
C.strokeStyle='#334155';C.lineWidth=6;C.beginPath();C.moveTo(120,by(120));C.lineTo(320,by(320));C.stroke();
C.fillStyle='#64748b';C.beginPath();C.moveTo(125,162);C.lineTo(113,182);C.lineTo(137,182);C.closePath();C.fill();ci(125,162,4,'#fff','#334155',2);L('Pivot',106,150,11,'#1a2333','right',1);
rc(294,172,12,40,'#94a3b8','#334155',2);ln(300,212,300,262,'#334155',3);
for(var k=0;k<3;k++){var a=((T*2.2+k/3)%1),r=2+a*14*(gap/10);var al=(1-a)*0.8;C.fillStyle='rgba(30,99,184,'+al+')';C.beginPath();C.arc(300-6-r,172-gap/2,2.2,0,7);C.fill();C.beginPath();C.arc(306+r,172-gap/2,2.2,0,7);C.fill();}
L('Nozzle',312,240,11,'#1a2333','left',1);
ln(360,60,440,60,'#334155',3);ln(360,60,360,262,'#334155',3);ln(300,262,400,262,'#334155',3);rc(354,120,12,20,'#ffffff','#334155',2);ln(354,130,366,130,'#334155',3);L('Restriction',348,130,11,'#1a2333','right',1);
ln(440,60,440,90,'#334155',3);dots([[330,60],[440,60],[440,90]],T*40,'#0891b2',18);dots([[360,60],[360,262],[300,262],[300,212]],T*12,'#0891b2',18);
L('Air supply '+m(P.ps,1)+' bar',336,44,11,'#0e7490','left',1);ln(318,60,360,60,'#334155',3);
rc(400,90,80,190,'#eef2f7','#475569',8);L('Relay',440,108,12,'#1a2333','center',1);
var pil=0.05+0.95*f;rc(410,232,60,32,'#ffffff','#94a3b8',4);rc(410,264-32*clamp(pil,0,1),60,32*clamp(pil,0,1),'rgba(8,145,178,0.35)');L('pilot',440,248,11,'#1a2333','center',0);
rc(410,130,60,60,'#ffffff','#94a3b8',4);rc(410,190-60*clamp(f,0,1),60,60*clamp(f,0,1),'rgba(217,98,43,0.35)');L(m(pd,2)+' bar',440,160,11,'#1a2333','center',1);
ln(430,280,430,300,'#334155',2);for(var k=0;k<2;k++){var a=((T*1.5+k/2)%1);ci(430+4*Math.sin(a*9),300+a*20,2.2,'rgba(100,116,139,'+(1-a)+')');}L('Exhaust',440,322,11,'#5b6576','left',0);
ln(480,150,560,150,'#334155',3);ln(560,150,560,136,'#334155',3);dots([[480,150],[560,150],[560,136]],T*(8+20*f),'#d9622b',18);
ln(500,150,500,340,'#334155',2);ln(500,340,245,340,'#334155',2);ln(245,340,245,226,'#334155',2);dots([[500,150],[500,340],[245,340],[245,226]],T*10,'#d9622b',22);
var tr=clamp(f,0,1),st=tr*26;
C.fillStyle='#cbd5e1';C.strokeStyle='#334155';C.lineWidth=2;C.beginPath();C.ellipse(578,98,52,38,0,0,Math.PI*2);C.fill();C.stroke();ln(526,98,630,98,'#334155',1.5);
var dy=98-st*0.5;C.strokeStyle='#1a2333';C.lineWidth=3;C.beginPath();C.moveTo(532,98);C.quadraticCurveTo(578,dy-6,624,98);C.stroke();
C.strokeStyle='#64748b';C.lineWidth=2;C.beginPath();for(var k=0;k<=8;k++){var y=66+k*((dy-8-66)/8);C.lineTo(578+(k%2?10:-10),y);}C.stroke();
ln(578,dy-4,578,216-st,'#334155',4);L('Spring',600,50,11,'#1a2333','center',1);
rc(540,216,76,62,'#e2e8f0','#475569',6);ln(540,252,616,252,'#475569',2);rc(568,238-st*0.6,20,14,'#334155');ln(560,252,596,252,'#1a2333',4);
pipe(520,540,252,8);pipe(616,636,252,8);
L(m(tr*100,0)+' % open',578,292,12,tr>0.01?'#1d7a46':'#b91c1c','center',1);
if(lim)L('Supply too low for this output',20,40,11,'#b91c1c','left',1);
mk(1,160,250);mk(2,140,140);mk(3,318,196);mk(4,492,108);mk(5,276,206);mk(6,520,60);mk(7,334,84);}
"""
