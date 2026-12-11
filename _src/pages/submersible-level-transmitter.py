PAGE = dict(
    slug="submersible-level-transmitter", grp="Level", name="Submersible Level Transmitter", kw="How a Submersible Level Transmitter Works",
    title="How a Submersible Level Transmitter Works: Animated Diagram",
    desc="How a submersible level transmitter works, animated: the probe senses ρ g h at the bottom, a vented cable cancels the air pressure and level becomes 4 to 20 mA.",
    h1="How a Submersible Level Transmitter Works",
    hero="Move the liquid level and change the liquid density. Watch the pressure on the probe diaphragm follow ρ g h, the vent tube balance the atmosphere and the reading go wrong when the density differs from the calibration.",
    quick="A submersible level transmitter is a sealed pressure sensor lowered on its cable to the bottom of a tank, well or sump. It measures the hydrostatic pressure of the liquid above it, and with the density known it converts that pressure to level and sends it as 4 to 20 mA.",
    intro=["Submersible transmitters, also called hydrostatic level probes, are the simplest way to measure level in open tanks, borewells, sumps, rivers and reservoirs. There is no flange or nozzle to install; the probe just hangs on its cable or sits in a stilling tube.",
           "The probe carries a stainless steel diaphragm at its tip, backed by a piezoresistive or ceramic capacitive sensing cell. The deeper the liquid above it, the more pressure pushes on the diaphragm.",
           "The cable is special: besides the signal wires it carries a thin vent tube that lets the back of the diaphragm see the atmosphere. This makes the probe a gauge pressure sensor, so changes in barometric pressure do not show up as level changes."],
    sliders=[("h", "Liquid level above the probe", 1, 10, 6, 0.1, 1, "m"), ("rho", "Actual liquid density", 800, 1200, 1000, 10, 0, "kg/m³")],
    outs=[("p", "Hydrostatic pressure at the probe"), ("lv", "Level shown (calibrated for water, 1000 kg/m³)"), ("ma", "Output, range 0 to 10 m"), ("er", "Level error from density")],
    legend=["Tank or well with liquid", "Submersible probe hanging near the bottom", "Vented cable: signal wires and vent tube", "Junction box with breather filter", "Diaphragm and piezoresistive sensing cell", "Vent tube brings atmosphere to the back of the diaphragm", "Display or DCS input"],
    steps=["The probe is lowered on its cable until it hangs just above the bottom of the tank or well, below the lowest level to be measured.",
           "The liquid above the probe presses on its diaphragm with the hydrostatic pressure ρ × g × h plus the atmospheric pressure on the surface.",
           "The vent tube in the cable brings atmospheric pressure to the back of the diaphragm, so the atmosphere cancels and the cell senses only ρ × g × h.",
           "The sensing cell bends with the diaphragm, its resistance or capacitance changes and the built in electronics convert it to a current.",
           "The 4 to 20 mA signal travels up the same cable; the receiver divides the pressure by the density and g to show the level."],
    formula=["Hydrostatic pressure at the probe: P = ρ × g × h",
             "Level from pressure: h = P ÷ (ρ cal × g) + height of the probe above the tank bottom",
             "Output: I = 4 + 16 × h ÷ span mA",
             "Density error: level shown = true level × ρ ÷ ρ cal",
             "Example: h = 6.0 m of water, ρ = 1000 kg/m³, g = 9.807 m/s²: P = 1000 × 9.807 × 6.0 = 58.84 kPa; range 0 to 10 m gives I = 4 + 16 × 0.6 = 13.60 mA"],
    parts=[("Probe body", "Stainless steel or plastic housing sealed to the protection rating needed for continuous immersion"),
           ("Diaphragm", "Thin metal or ceramic membrane that receives the liquid pressure"),
           ("Sensing cell and electronics", "Piezoresistive or capacitive cell with a two wire 4 to 20 mA circuit"),
           ("Vented cable", "Carries the signal wires, a strain relief and a vent tube to atmosphere"),
           ("Junction box and breather", "Terminates the cable above the liquid and keeps moisture out of the vent tube")],
    uses=[("Borewells and tube wells", "Water level and drawdown in wells, often with a pump in the same well."),
          ("Sumps and lift stations", "Pump control and high level alarms in sewage and drainage sumps."),
          ("Open tanks and reservoirs", "Water and chemical storage where top mounted installation is easiest."),
          ("Rivers and channels", "Water level monitoring inside a stilling tube at hydrology stations.")],
    pros=["Simple to install from the top with no nozzle or flange", "Not affected by foam, vapour, dust or obstructions above the liquid", "Low cost and works in narrow wells where other methods cannot fit"],
    cons=["Reading depends on liquid density, so it needs correction if the density changes", "In contact with the liquid, so it can be damaged by solids, corrosion or lightning surges", "Not suitable for closed pressurised tanks unless the gas pressure is measured and subtracted"],
    tips=["Keep the vent tube open and dry; a blocked or wet vent makes the reading drift with weather and temperature.",
          "Hang the probe in a stilling pipe in turbulent sumps or near pump inlets so it does not swing or see velocity pressure.",
          "Set the range in metres of the actual liquid, or enter the real density, and include the height of the probe above the bottom.",
          "Fit surge protection at both ends of long cables in wells and outdoor tanks to protect the electronics."],
    faq=[("Why does a submersible transmitter need a vented cable?", "The vent tube lets the back of the diaphragm see atmospheric pressure. Without it the sensor would read absolute pressure and the level would change with the weather."),
         ("What happens if the liquid density changes?", "The pressure for the same level changes in proportion. A denser liquid reads high and a lighter one reads low unless the density setting is corrected."),
         ("Can it be used in a closed tank?", "Only if the gas pressure above the liquid is also measured and subtracted, or the vent tube is connected to the tank vapour space."),
         ("How do I check a submersible probe in the field?", "Lift the probe out and check that it reads zero in air, then lower it a known depth into water and compare the reading.")],
    cal=[("level/hydrostatic-tank-gauging-calculator", "Hydrostatic Tank Gauging Calculator"), ("level/pressure-to-level-calculator", "Pressure to Level Calculator"), ("pressure/hydrostatic-pressure-calculator", "Hydrostatic Pressure Calculator")],
    glo=[("hydrostatic-level-measurement", "Hydrostatic Level Measurement"), ("hydrostatic-pressure", "Hydrostatic Pressure"), ("two-wire-transmitter", "Two Wire Transmitter")],
    cmp=[("dp-vs-radar-level-measurement", "DP vs Radar Level Measurement")],
    tool=[("tools/practice-tests/level-measurement-quiz", "Level Measurement Quiz")],
    blog=("submersible-level-transmitter-working", "Submersible level transmitter working"))

SCENE = r"""
var G=9.80665,YB=328,YT=58,SC=27,hh=6,dots=0,bub=[];for(var i=0;i<7;i++)bub.push([Math.random(),Math.random()]);
function pk(h,r){return r*G*h/1000;}
function upd(){var p=pk(P.h,P.rho),ls=p*1000/(1000*G),i=clamp(4+16*ls/10,3.8,20.5);o('p',m(p,2)+' kPa gauge');o('lv',m(ls,2)+' m');o('ma',m(i,2)+' mA'+(ls>10.3?' (saturated)':''));var e=ls-P.h;o('er',(Math.abs(e)<0.005?'0.00':m(e,2))+' m'+(e>0.005?' (reads high)':e<-0.005?' (reads low)':''));}
function step(dt){hh+=(P.h-hh)*Math.min(1,dt/1.2);dots+=dt*40;bub.forEach(function(b){b[1]+=dt*0.25;if(b[1]>1){b[1]=0;b[0]=Math.random();}});}
function draw(){var yl=YB-hh*SC,p=pk(hh,P.rho),ls=p/G,i=clamp(4+16*ls/10,3.8,20.5),u=hh/10,g=0.5+0.5*Math.sin(T*5);
L('Pressure arrows drawn larger than real',20,22,11,'#5b6576','left');
rc(30,YT,200,YB-YT+4,'#f8fafc','#475569',4);var dc=Math.round(200-60*(P.rho-800)/400);wave(32,228,yl,YB,'rgba(96,165,'+dc+',0.75)');
bub.forEach(function(b){var by=YB-8-b[1]*(YB-yl-12);ci(60+b[0]*150,by,2,'rgba(255,255,255,0.7)');});
ln(130,44,130,302,'#1a2333',3);rc(122,302,16,24,'#cbd5e1','#334155',3);rc(122,322,16,4,'#d9622b');
ln(48,YB,48,yl,'#1a2333',1,[4,3]);ar(48,YB-6,48,yl+3,'#1a2333',1.2);L('h',56,(YB+yl)/2,13,'#1a2333','left',1);
for(var k=0;k<=10;k+=2){ln(230,YB-k*SC,236,YB-k*SC,'#64748b',1);L(k+' m',240,YB-k*SC,11,'#5b6576','left');}
ln(130,44,270,44,'#1a2333',3);rc(270,30,54,30,'#e2e8f0','#475569',5);L('Vent',297,45,11,'#1a2333','center',1);ci(297,28,4,'#94a3b8','#475569');
for(var k=0;k<3;k++){var yy=26-((T*14+k*6)%16);ci(297+(k-1)*4,yy,1.6,'#64748b');}
ln(324,44,560,44,'#334155',2.5);ln(560,44,560,70,'#334155',2.5);for(var k=0;k<9;k++){var x=324+((dots+k*26)%236);ci(x,44,2.6,'#1e63b8');}
rc(320,74,150,184,'#f8fafc','#cbd5e1',8);L('Probe close up',330,88,11,'#5b6576','left',1);
rc(370,104,50,112,'#cbd5e1','#334155',6);ln(395,94,395,104,'#1a2333',4);
var bw=6*u*(0.8+0.2*g);C.strokeStyle='#d9622b';C.lineWidth=3;C.beginPath();C.moveTo(372,216);C.quadraticCurveTo(395,216-2*bw,418,216);C.stroke();
rc(380,186,30,14,'#fde68a','#a8620a',2);L('cell',395,193,10,'#7c2d12','center',1);
ln(388,108,388,184,'#60a5fa',2,[4,3]);for(var k=0;k<3;k++){var yy=110+((T*24+k*24)%72);ar(388,yy,388,yy+6,'#1e63b8',1.2);}
ln(402,108,402,184,'#334155',1.5);ln(406,108,406,184,'#dc2626',1.5);
for(var k=0;k<4;k++){var ax=378+k*12,al=8+14*u*(0.7+0.3*g);ar(ax,218+al+6,ax,220,'#b02a52',1.6);}
L('ρ g h',340,236,12,'#b02a52','center',1);L('Air',446,120,11,'#1e63b8','center',1);L('Signal',446,160,11,'#334155','center',1);
rc(490,70,140,124,'#1a2333',null,8);L('Level display',560,86,11,'#cbd5e1','center',1);L(m(ls,2)+' m',560,114,18,'#fff','center',1);L(m(i,2)+' mA',560,142,14,'#fbbf24','center',1);L(m(p,2)+' kPa',560,166,12,'#93c5fd','center',1);ci(504,182,4,'rgba(34,197,94,'+(0.4+0.6*g)+')');
var bx0=330,bx1=620,by=300;L('4 to 20 mA output',bx0,by-26,11,'#5b6576','left',1);rc(bx0,by-10,bx1-bx0,20,'#e2e8f0','#cbd5e1',4);rc(bx0,by-10,(bx1-bx0)*clamp((i-4)/16,0,1),20,'#1e63b8',null,4);
for(var k=4;k<=20;k+=4){var x=bx0+(k-4)/16*(bx1-bx0);ln(x,by+10,x,by+14,'#64748b',1);L(String(k),x,by+24,11,'#5b6576','center');}
if(Math.abs(P.rho-1000)>5)L('ρ '+m(P.rho,0)+' kg/m³, set 1000',bx1,by-26,11,'#b02a52','right',1);
mk(1,200,YB-12);mk(2,156,312);mk(3,144,150);mk(4,297,76);mk(5,440,206);mk(6,354,140);mk(7,616,86);}
"""
