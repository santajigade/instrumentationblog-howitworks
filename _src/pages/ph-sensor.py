PAGE = dict(
    slug="ph-sensor", grp="Analytical", name="pH Sensor", kw="How a pH Sensor Works",
    title="How a pH Sensor Works: Nernst Equation and Animated Diagram",
    desc="How a pH sensor works, animated: hydrogen ions set a voltage on the glass bulb, the reference closes the circuit and the analyser turns mV into pH.",
    h1="How a pH Sensor Works",
    hero="Change the sample pH, the temperature and the electrode slope efficiency. Watch the electrode voltage follow the Nernst equation and see how far the reading drifts without temperature compensation.",
    quick="A pH sensor is a pair of electrodes: a glass electrode whose thin membrane develops a voltage that depends on the hydrogen ion activity, and a reference electrode that gives a stable voltage. At 25 °C the difference changes by about 59.16 mV per pH unit and is close to 0 mV at pH 7, so the analyser can convert millivolts into pH.",
    intro=["pH tells you how acidic or alkaline a water based solution is, on a scale from 0 to 14 where 7 is neutral at 25 °C. It is measured in water treatment, boiler chemistry, effluent plants, food, pharma and almost every chemical process.",
           "The signal is a small voltage from a source with a very high resistance, because the glass membrane itself has a resistance of tens to hundreds of megaohms. That is why pH analysers have very high impedance inputs and why cable and connector care matters so much.",
           "The voltage per pH unit changes with temperature and with electrode ageing. Calibration with buffers fixes the zero and the slope, and a temperature sensor in the probe corrects the slope as the process temperature changes."],
    sliders=[("ph", "Sample pH", 0, 14, 4, 0.1, 1, ""), ("t", "Sample temperature", 0, 100, 25, 1, 0, "°C"), ("eff", "Electrode slope efficiency", 85, 100, 100, 1, 0, "%")],
    outs=[("s", "Slope S = 0.19842 × (t + 273.15) × efficiency"), ("e", "Electrode voltage E = S × (7 − pH)"), ("nc", "pH shown by an analyser fixed at 59.16 mV per pH"), ("err", "Error without compensation")],
    legend=["pH glass membrane (bulb)", "Inner buffer and Ag/AgCl inner electrode", "Reference electrode in KCl electrolyte", "Junction (diaphragm) to the sample", "Temperature sensor for compensation", "pH transmitter: mV to pH", "Line: mV against pH at this temperature"],
    steps=["The thin glass membrane at the tip has hydrated gel layers on both faces, where hydrogen ions exchange with the glass.",
           "The bulb is filled with a buffer of fixed pH, usually pH 7, so the inner surface potential stays constant and only the outer one follows the sample.",
           "An Ag/AgCl wire in the inner buffer picks up the glass electrode potential, while a second Ag/AgCl element in KCl electrolyte forms the reference electrode.",
           "The reference electrolyte touches the sample through a porous junction, which closes the electrical circuit without letting the sample change the reference.",
           "The analyser measures the voltage between the two electrodes with a very high input impedance, applies temperature compensation and calculates pH from the calibrated zero and slope."],
    formula=["Nernst relation for an ideal electrode with its zero at pH 7: E = S × (7 − pH)",
             "Theoretical slope S = 2.303 × R × T ÷ F = 0.19842 × T mV per pH, with T in kelvin",
             "S is 54.20 mV per pH at 0 °C, 59.16 at 25 °C and 74.04 at 100 °C",
             "Slope efficiency = measured slope ÷ theoretical slope × 100, found with two buffers during calibration",
             "Example: pH 4 at 25 °C: S = 0.19842 × 298.15 = 59.16 mV per pH; E = 59.16 × (7 − 4) = 177.5 mV"],
    parts=[("Glass membrane", "pH sensitive glass bulb whose surface potential depends on the hydrogen ion activity of the sample"),
           ("Inner buffer and inner electrode", "Fixed pH filling and Ag/AgCl wire that pick up the potential from the inside of the membrane"),
           ("Reference electrode", "Ag/AgCl element in KCl electrolyte that provides a stable comparison voltage"),
           ("Junction", "Porous ceramic, PTFE or open path that lets the reference electrolyte make contact with the sample"),
           ("Temperature sensor and analyser", "Pt100 or Pt1000 in the probe and a high impedance transmitter that converts mV to pH with compensation")],
    uses=[("Water and effluent treatment", "Controlling acid, alkali or coagulant dosing and proving discharge limits."),
          ("Boiler feed water", "Keeping water chemistry in range to limit corrosion in the steam cycle."),
          ("Chemical reactors", "Following neutralisation and reaction end points."),
          ("Food and pharma", "Monitoring fermentation, cleaning solutions and product quality.")],
    pros=["Direct, continuous and sensitive measurement over the whole 0 to 14 range", "Simple two point calibration with standard buffers", "Combination probes are compact and easy to fit in a pipe or tank"],
    cons=["Glass ages, so the slope falls and the probe needs regular calibration and replacement", "The junction can clog or be poisoned by sulphides, oils or proteins", "The very high impedance signal is sensitive to wet connectors and long unscreened cables"],
    tips=["Calibrate with two fresh buffers that bracket the process pH, and record the zero offset and slope efficiency every time.",
          "Replace the probe when the slope efficiency drops below the limit in your site procedure or the response becomes slow.",
          "Never let the glass bulb dry out; keep the probe in its storage solution, not in distilled water.",
          "Keep connectors dry and use the low noise cable meant for pH, because a small leakage across a wet connector shifts the reading."],
    faq=[("Why does a pH sensor need temperature compensation?", "The mV per pH slope rises with temperature, from about 54.2 mV at 0 °C to about 74.0 mV at 100 °C. The analyser uses the temperature sensor to apply the right slope at the process temperature."),
         ("What is slope efficiency?", "It is the measured mV per pH divided by the theoretical Nernst slope. A new probe is close to 100 % and the value falls as the glass ages."),
         ("Does temperature compensation correct the sample pH to 25 °C?", "No. Standard compensation only corrects the electrode slope. The real pH of the sample also changes with temperature, which needs a separate solution temperature correction if required."),
         ("Why is a reference electrode needed?", "A voltage can only be measured between two points. The reference electrode gives a stable second point, so changes in the measured voltage come only from the glass membrane.")],
    cal=[("analytical/ph-calculator", "pH Calculator"), ("analytical/ph-electrode-calibration-calculator", "pH Electrode Calibration Calculator")],
    glo=[("ph", "pH"), ("ph-electrode", "pH Electrode"), ("nernst-slope", "Nernst Slope"), ("reference-electrode", "Reference Electrode"), ("ph-temperature-compensation", "pH Temperature Compensation"), ("buffer-solution", "Buffer Solution")],
    cmp=[],
    tool=[("tools/practice-tests/process-analyser-quiz", "Process Analyser Quiz")],
    blog=("what-is-ph-sensor-how-does-it-work", "What is a pH sensor and how does it work"))

SCENE = r"""
var ions=[],oh=[],kcl=[],nd=0,pre=0;for(var k=0;k<46;k++){ions.push([Math.random(),Math.random(),Math.random()*6.28]);oh.push([Math.random(),Math.random(),Math.random()*6.28]);}for(var k=0;k<10;k++)kcl.push(k/10);
function S(){return 0.198416*(P.t+273.15)*P.eff/100;}
function E(){return S()*(7-P.ph);}
function nc(){return 7-E()/59.16;}
function upd(){if(!pre){pre=1;nd=E();}o('s',m(S(),2)+' mV per pH');o('e',m(E(),1)+' mV');o('nc',m(nc(),2));o('err',m(nc()-P.ph,2)+' pH');}
function step(dt){nd+=(E()-nd)*Math.min(1,dt*3);for(var k=0;k<kcl.length;k++){kcl[k]+=dt*0.18;if(kcl[k]>=1)kcl[k]-=1;}}
function draw(){var h=P.ph/14*270,e=E();
L('Ion counts and colours only illustrate the pH',20,22,11,'#5b6576','left');
wave(32,278,190,344,'hsla('+h+',70%,62%,0.35)');
var nH=Math.round(3+(14-P.ph)*3),nO=Math.round(3+P.ph*3);
for(var i=0;i<nH;i++){var d=ions[i];ci(40+232*((d[0]+0.04*Math.sin(T*1.3+d[2]))%1),200+124*((d[1]+0.04*Math.cos(T*1.1+d[2]))%1),2.6,'#dc2626');}
for(var i=0;i<nO;i++){var d=oh[i];ci(40+232*((d[0]+0.04*Math.cos(T*1.2+d[2]))%1),200+124*((d[1]+0.04*Math.sin(T*1.4+d[2]))%1),2.6,'#2563eb');}
ln(30,150,30,345,'#475569',2);ln(30,345,280,345,'#475569',2);ln(280,345,280,150,'#475569',2);
ci(200,334,3,'#dc2626');L('H⁺',207,334,11,'#dc2626','left',1);ci(236,334,3,'#2563eb');L('OH⁻',243,334,11,'#2563eb','left',1);
rc(110,60,50,200,'rgba(187,247,208,0.75)','#475569',6);
var ga=0.25+0.5*(14-P.ph)/14*(0.5+0.5*Math.sin(T*4));ci(135,276,24,null,'rgba(220,38,38,'+ga+')',3);
ci(135,276,20,'rgba(254,243,199,0.95)','#1e3a8a',2.5);rc(126,70,18,200,'rgba(254,243,199,0.95)','#64748b',4);
ln(135,70,135,282,'#94a3b8',2);ci(135,282,3.5,'#78716c');ln(152,70,152,232,'#94a3b8',2);ci(152,234,3.5,'#78716c');
rc(158,238,6,12,'#a16207');for(var k=0;k<kcl.length;k++){var q=kcl[k];ci(166+q*30,244+q*16,1.8,'rgba(22,163,74,'+(1-q)+')');}
rc(214,80,10,226,'#cbd5e1','#475569',4);L('Pt100',230,120,11,'#1a2333','left',1);
ln(135,60,135,44,'#1a2333',3);ln(135,44,300,44,'#1a2333',3);ln(219,80,219,58,'#1a2333',2);ln(219,58,300,58,'#1a2333',2);
rc(300,34,320,104,'#1a2333',null,10);L('pH transmitter',316,46,11,'#cbd5e1','left',1);
rc(316,58,180,68,'#d9f99d','#4d7c0f',4);L(m(P.ph,2)+' pH',406,82,18,'#1a2333','center',1);L(m(e,1)+' mV   '+m(P.t,0)+' °C',406,110,12,'#334155','center',1);
C.strokeStyle='#94a3b8';C.lineWidth=2;C.beginPath();C.arc(560,118,40,Math.PI,2*Math.PI);C.stroke();
var na=Math.PI+(clamp(nd,-520,520)+520)/1040*Math.PI+0.01*Math.sin(T*9);ln(560,118,560+36*Math.cos(na),118+36*Math.sin(na),'#f87171',2.5);ci(560,118,3,'#cbd5e1');
L('−520',520,130,11,'#cbd5e1','center');L('520',600,130,11,'#cbd5e1','center');L('mV',560,132,11,'#cbd5e1','center',1);
var gx0=340,gx1=610,gy0=172,gy1=330,GX=function(p){return gx0+p/14*(gx1-gx0);},GY=function(v){return (gy0+gy1)/2-v/540*(gy1-gy0)/2;};
rc(gx0,gy0,gx1-gx0,gy1-gy0,'#f8fafc','#e2e8f0');ln(gx0,GY(0),gx1,GY(0),'#cbd5e1',1);ln(GX(7),gy0,GX(7),gy1,'#cbd5e1',1);
var s25=0.198416*298.15;ln(GX(0),GY(7*s25),GX(14),GY(-7*s25),'#94a3b8',1.5,[5,4]);var s=S();ln(GX(0),GY(7*s),GX(14),GY(-7*s),'#1e63b8',2.5);
ci(GX(P.ph),GY(e),6,'#d9622b','#fff',2);ci(GX(7),GY(0),3,'#1a2333');
L('Electrode mV against pH',gx0,gy0-12,11,'#1a2333','left',1);L('at '+m(P.t,0)+' °C',gx1-6,gy0+12,11,'#1e63b8','right',1);L('25 °C ideal',gx1-6,gy0+26,11,'#94a3b8','right',1);
L('0',GX(0),gy1+10,11,'#5b6576','center');L('7',GX(7),gy1+10,11,'#5b6576','center');L('14',GX(14),gy1+10,11,'#5b6576','center');
L('400',gx0-4,GY(400),11,'#5b6576','right');L('0',gx0-4,GY(0),11,'#5b6576','right');L('−400',gx0-4,GY(-400),11,'#5b6576','right');
mk(1,100,290);mk(2,135,160);mk(3,96,110);mk(4,182,228);mk(5,244,160);mk(6,606,48);mk(7,gx0+16,gy1-16);}
"""
