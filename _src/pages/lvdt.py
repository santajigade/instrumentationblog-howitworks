PAGE = dict(
    slug="lvdt", grp="Switches", name="LVDT Displacement Sensor", kw="How an LVDT Works",
    title="How an LVDT Works: Animated Diagram, Formula and Example",
    desc="How an LVDT works, animated: an AC primary, two secondary coils and a moving core give an output whose size shows displacement and whose phase shows direction.",
    h1="How an LVDT Works",
    hero="Move the core with the displacement slider and change the excitation and sensitivity. Watch the two secondary voltages change, the output phase flip at null and the 4 to 20 mA signal follow.",
    quick="An LVDT is a transformer with one primary coil, two secondary coils and a movable iron core. The secondaries are wired in series opposition, so the output is zero at the centre and grows in proportion to how far the core moves, with the phase telling the direction.",
    intro=["LVDT stands for Linear Variable Differential Transformer. It measures straight line displacement, from fractions of a millimetre up to hundreds of millimetres, without any sliding electrical contact.",
           "A small AC voltage, usually at a few kilohertz, drives the primary coil. A free moving ferromagnetic core couples that flux into two secondary coils, and the difference between their voltages is the output.",
           "Because the core never touches the coils, an LVDT has no wear and very fine resolution. You will find it on turbine valve stems, servo valve spools, gauging fixtures and material testing machines."],
    sliders=[("x", "Core displacement from null", -10, 10, 4, 0.1, 1, "mm"),
             ("vex", "Excitation voltage", 1, 7, 3, 0.1, 1, "V rms"),
             ("s", "Sensitivity", 10, 100, 50, 1, 0, "mV/V/mm")],
    outs=[("vo", "Output voltage (S2 − S1)"), ("ph", "Output phase"), ("fs", "Full scale output at ±10 mm"), ("ma", "Conditioner output (±10 mm = 4 to 20 mA)")],
    legend=["Primary coil with AC excitation", "Secondary coil S1", "Secondary coil S2", "Movable ferromagnetic core and push rod", "Output waveform S2 − S1 compared with the excitation", "Signal conditioner: phase sensitive demodulator to 4 to 20 mA"],
    steps=["An oscillator in the signal conditioner drives the primary coil with a steady AC voltage, usually a few kilohertz.",
           "The ferromagnetic core inside the bore carries flux from the primary into the two secondary coils S1 and S2.",
           "S1 and S2 are wired in series opposition, so with the core centred (null) their equal voltages cancel and the output is close to zero.",
           "When the core moves toward S2, more flux links S2 and less links S1, so the output rises in proportion to the displacement and is in phase with the excitation; moving toward S1 gives the same size with the phase reversed.",
           "A phase sensitive demodulator turns the AC output into a signed DC value, which is scaled to 4 to 20 mA, 0 to 10 V or a digital reading."],
    formula=["Vout = S × Vex × x",
             "S = sensitivity in mV per volt of excitation per mm of travel, from the datasheet",
             "Phase 0° when the core moves toward S2, 180° toward S1, minimum at null",
             "4 to 20 mA over ±10 mm: I = 12 + 8 × x ÷ 10",
             "Example: 50 mV/V/mm × 3 V × 4 mm = 600 mV rms, in phase, I = 12 + 8 × 0.4 = 15.2 mA"],
    parts=[("Primary coil", "Centre winding driven by the AC excitation"),
           ("Secondary coils S1 and S2", "Two identical windings on each side, wired in series opposition"),
           ("Ferromagnetic core", "Free moving rod that steers the flux toward one secondary or the other"),
           ("Push rod and housing", "Connects the core to the moving part and shields the coils"),
           ("Signal conditioner", "Supplies excitation and demodulates the output into a signed DC or mA signal")],
    uses=[("Turbine valve position", "Feeds back the stem position of steam and gas turbine control valves to the governor."),
          ("Servo valve spool", "Measures the spool position inside hydraulic servo and proportional valves."),
          ("Dimensional gauging", "Gauge heads check thickness, runout and height on production lines."),
          ("Material testing", "Measures extension and deflection of samples in test machines and structural tests.")],
    pros=["The core does not touch the coils, so there is no friction or wear", "Very fine resolution, limited mainly by the electronics and noise", "Rugged construction that works with heat, vibration and shock"],
    cons=["Needs AC excitation and a demodulator, not just a DC supply", "Linear only within the rated stroke; error grows near the ends", "Output can be disturbed by strong nearby magnetic fields or a misaligned core"],
    tips=["Set mechanical zero at the true null by watching the phase change, not only the smallest voltage, because a small residual null voltage always remains.",
          "Check the push rod is straight and the core runs free in the bore; rubbing causes stick slip and jumpy readings.",
          "Use shielded twisted pair cable, earth the shield at one end and route it away from VFD and power cables.",
          "Match the excitation voltage and frequency of the conditioner to the LVDT datasheet before calibrating span."],
    faq=[("What does LVDT stand for?", "Linear Variable Differential Transformer. It is a transformer whose coupling changes with the linear position of its core."),
         ("Why are the secondaries wired in series opposition?", "So their voltages subtract. At the centre they cancel, and away from the centre the difference grows with displacement and its phase shows the direction."),
         ("What is the null position of an LVDT?", "It is the core position where both secondary voltages are equal and the output is at its minimum. Measurements are referenced to this point."),
         ("Is there a rotary version?", "Yes, the RVDT works on the same principle with a shaped rotor. It measures angle over a limited range instead of linear travel.")],
    cal=[("instrumentation-signal/lvdt-calculator", "LVDT Calculator"), ("instrumentation-signal/signal-converter-calculator", "Signal Converter Calculator")],
    glo=[("linearity", "Linearity"), ("repeatability", "Repeatability")],
    cmp=[],
    blog=("lvdt-linear-variable-differential-transformer", "LVDT linear variable differential transformer explained"))

SCENE = r"""
var cx=195,cp=0,fl=[];for(var i=0;i<18;i++)fl.push(Math.random());
function vo(){return P.s*P.vex*P.x;}
function upd(){var v=vo();o('vo',m(Math.abs(v),0)+' mV rms');o('ph',Math.abs(P.x)<0.05?'Null (near 0 V)':(P.x>0?'In phase (0°)':'Anti phase (180°)'));o('fs','±'+m(P.s*P.vex*10,0)+' mV rms');o('ma',m(12+8*P.x/10,2)+' mA');}
function step(dt){cp+=(P.x-cp)*Math.min(1,dt*4);fl.forEach(function(f,i){fl[i]=(f+dt*0.35)%1;});}
function coil(x,w,lab,on){rc(x,78,w,30,'#fde68a','#92400e',3);rc(x,130,w,30,'#fde68a','#92400e',3);for(var k=0;k<w/8;k++){ln(x+4+k*8,78,x+8+k*8,108,'#b45309',1.2);ln(x+4+k*8,130,x+8+k*8,160,'#b45309',1.2);}L(lab,x+w/2,180,12,'#1a2333','center',1);}
function draw(){var c=cx+cp*7,amp=P.x/10,w1=0.5-0.45*cp/10,w2=0.5+0.45*cp/10;
L('AC excitation shown slowed down',20,22,11,'#5b6576','left');
rc(30,66,330,100,'#e2e8f0','#475569',8);rc(30,110,330,18,'#f8fafc');
coil(42,96,'S1',0);coil(147,96,'Primary',1);coil(252,96,'S2',0);
var g=0.35+0.25*Math.sin(T*6);C.strokeStyle='rgba(30,99,184,'+g+')';C.lineWidth=2;
fl.forEach(function(f,i){var px=c-75+150*f,wt=px<c?w1:w2;ci(px,i%2?114:124,2.2,'rgba(30,99,184,'+(0.3+0.6*wt)+')');});
rc(c-75,112,150,14,'#64748b','#1f2937',3);L('Core',c,119,10,'#fff','center',1);
var re=c+75+50;rc(c+75,116,re-(c+75),6,'#94a3b8','#475569');rc(re,92,18,54,'#1e63b8',null,3);
var sx0=125,sx1=265;ln(sx0,208,sx1,208,'#94a3b8',1.5);for(var k=-10;k<=10;k+=5){var xx=cx+k*7;ln(xx,203,xx,213,'#94a3b8',1.5);L(m(k,0),xx,222,11,'#5b6576','center');}
ar(c,194,c,206,'#d9622b',2);L('x = '+m(cp,1)+' mm',c+10,196,11,'#d9622b','left',1);
var wx0=30,wx1=400;function wv(y,a,col,lab,fz){ln(wx0,y,wx1,y,'#e2e8f0',1);C.strokeStyle=col;C.lineWidth=2;C.beginPath();for(var x=wx0;x<=wx1;x+=3){var yy=y-a*Math.sin((x-wx0)/22-T*2.2);if(x==wx0)C.moveTo(x,yy);else C.lineTo(x,yy);}C.stroke();L(lab,wx0,y-30,11,'#5b6576','left',1);}
wv(266,18,'#d9622b','Primary excitation, '+m(P.vex,1)+' V rms');wv(326,20*amp,'#1d7a46','Output S2 − S1, '+m(Math.abs(vo()),0)+' mV rms');
var bx=430,by=300;L('Secondary voltages',bx,226,11,'#5b6576','left',1);rc(bx,by-60*w1,30,60*w1,'#f59e0b');rc(bx+50,by-60*w2,30,60*w2,'#f59e0b');ln(bx-6,by,bx+86,by,'#475569',1.5);L('S1',bx+15,by+12,11,'#1a2333','center',1);L('S2',bx+65,by+12,11,'#1a2333','center',1);
rc(460,66,160,120,'#1a2333',null,10);L('Signal conditioner',540,82,11,'#cbd5e1','center',1);L(Math.abs(P.x)<0.05?'Null':(P.x>0?'Phase 0°':'Phase 180°'),540,104,12,'#fde68a','center',1);
var ma=12+8*P.x/10;rc(476,120,128,16,'#334155',null,4);rc(476,120,128*(ma-4)/16,16,'#4ade80',null,4);L(m(ma,2)+' mA',540,158,14,'#4ade80','center',1);
ln(340,66,340,46,'#334155',1.5);ln(340,46,540,46,'#334155',1.5);ln(540,46,540,66,'#334155',1.5);var d=((T*40)%16);for(var k=0;k<12;k++){ci(344+((k*16+d)%192),46,2.2,'#1e63b8');}L('Cable',440,36,11,'#5b6576','center');
L(P.x>0.05?'Core toward S2':(P.x<-0.05?'Core toward S1':'Core at null'),bx+40,by+34,11,'#1a2333','left');
mk(1,195,58);mk(2,90,58);mk(3,300,58);mk(4,c-48,119);mk(5,414,326);mk(6,612,72);}
"""
