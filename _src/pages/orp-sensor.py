PAGE = dict(
    slug="orp-sensor", grp="Analytical", name="ORP Sensor", kw="How an ORP Sensor Works",
    title="How an ORP Sensor Works: Nernst Equation and Animated Diagram",
    desc="How an ORP sensor works, animated: a platinum electrode takes up the redox potential of the sample and the analyser reads it in mV against a reference.",
    h1="How an ORP Sensor Works",
    hero="Change the ratio of oxidised to reduced species, the temperature and the standard potential of the redox couple. Watch the platinum electrode voltage follow the Nernst equation on the meter and the graph.",
    quick="An ORP sensor has an inert metal electrode, usually platinum, and a reference electrode. Electrons exchange between the metal and the oxidised and reduced species in the sample, so the metal takes up a potential set by their ratio, and the analyser shows the difference from the reference in millivolts.",
    intro=["ORP stands for oxidation reduction potential, also called redox potential. It tells you whether a water based sample tends to take electrons (oxidising, positive mV) or give them (reducing, negative mV).",
           "Unlike pH, ORP has no fixed scale and no buffer based slope calibration. The reading is a raw mV value that depends on every redox couple in the sample, so it is mostly used to follow a reaction or control a dosing step rather than to measure one chemical exactly.",
           "The sensor looks like a pH probe, but the glass bulb is replaced by a platinum or gold band. The same high impedance analyser, reference electrode care and cable rules apply."],
    sliders=[("r", "Ratio oxidised to reduced, as log₁₀", -3, 3, 1, 0.1, 1, ""),
             ("t", "Sample temperature", 0, 80, 25, 1, 0, "°C"),
             ("e0", "Standard potential E⁰ of the couple (against SHE)", 200, 1000, 771, 1, 0, "mV")],
    outs=[("s", "Nernst slope S = 0.19842 × (t + 273.15) ÷ n, n = 1"), ("rat", "Oxidised : reduced"), ("es", "Electrode potential against SHE"), ("e", "ORP reading against Ag/AgCl, saturated KCl")],
    legend=["Platinum sensing band", "Reference electrode: Ag/AgCl in KCl", "Reference junction to the sample", "Oxidised and reduced species exchanging electrons", "ORP transmitter: mV reading", "Line: ORP against log₁₀ of the ratio"],
    steps=["The platinum band is chemically inert, so it does not react itself but lets electrons pass to and from the species in the sample.",
           "Oxidised species take electrons from the metal and reduced species give electrons to it, until the metal settles at the equilibrium redox potential.",
           "That potential follows the Nernst equation: it rises by about 59 mV at 25 °C for every tenfold increase of the oxidised to reduced ratio of a one electron couple.",
           "A reference electrode, usually Ag/AgCl in KCl with a porous junction, gives a stable second point to measure against.",
           "The analyser reads the mV difference with a very high input impedance and shows it directly as ORP, often used to switch or control a dosing pump."],
    formula=["Nernst equation: E = E⁰ + (S ÷ n) × log₁₀(oxidised ÷ reduced)",
             "S = 2.303 × R × T ÷ F = 0.19842 × T mV per decade, with T in kelvin",
             "Reading against Ag/AgCl in saturated KCl ≈ E against SHE − 197 mV (at 25 °C)",
             "Example: Fe³⁺/Fe²⁺, E⁰ = 771 mV, n = 1, ratio 10 : 1 at 25 °C: E = 771 + 59.16 × 1 = 830.2 mV against SHE",
             "ORP shown = 830.2 − 197 = 633.2 mV against Ag/AgCl"],
    parts=[("Platinum or gold band", "Inert metal surface that takes up the redox potential of the sample"),
           ("Reference electrode", "Ag/AgCl element in KCl electrolyte that gives a stable comparison voltage"),
           ("Junction", "Porous path that lets the reference electrolyte touch the sample and close the circuit"),
           ("Probe body and cable", "Holds both electrodes and carries a very high impedance signal, so it needs low noise cable"),
           ("ORP analyser", "High impedance mV input, display, alarms and a 4 to 20 mA output for control")],
    uses=[("Cooling tower and pool disinfection", "Following the oxidising power of chlorine or bromine dosing."),
          ("Cyanide destruction", "Controlling oxidant dosing in plating and mining effluent treatment."),
          ("Chromium reduction", "Confirming that hexavalent chromium has been reduced before precipitation."),
          ("Wastewater treatment", "Tracking aerobic, anoxic and anaerobic conditions in biological stages.")],
    pros=["Fast, continuous indication of the oxidising or reducing state of a sample", "Simple probe with no glass membrane, so it is robust", "Uses the same analysers and fittings as pH probes"],
    cons=["Reading depends on every redox couple present, so it is not specific to one chemical", "Platinum surface can be coated or poisoned and becomes slow", "Response to a change can be slow at low concentrations and depends on pH too"],
    tips=["Check the probe with an ORP standard solution of known mV, and compare against the value printed for that solution and your reference type.",
          "Clean a slow platinum band gently with the method in the probe manual, then let it settle in the sample before trusting the reading.",
          "Always state the reference electrode with an ORP value, because readings against SHE and Ag/AgCl differ by about 200 mV.",
          "Keep pH stable or measured alongside, because many redox reactions such as chlorine change their ORP with pH."],
    faq=[("Is ORP the same as free chlorine?", "No. ORP rises with free chlorine but also depends on pH, temperature and other species, so it shows oxidising strength rather than a concentration."),
         ("Can an ORP sensor be calibrated like a pH sensor?", "Only a one point offset check is normal, using a standard solution of known mV. There is no slope calibration because the sample sets the slope through its own chemistry."),
         ("Why can ORP be negative?", "A negative value means the sample is reducing compared with the reference electrode, for example in anaerobic digesters or after a reducing agent has been added."),
         ("Why do ORP sensors respond slowly sometimes?", "At low concentrations few electrons are exchanged at the platinum surface, and a coated or poisoned surface slows this further, so the potential takes longer to settle.")],
    cal=[("analytical/ph-calculator", "pH Calculator")],
    glo=[("orp", "ORP"), ("reference-electrode", "Reference Electrode"), ("nernst-slope", "Nernst Slope")],
    cmp=[],
    tool=[("tools/practice-tests/process-analyser-quiz", "Process Analyser Quiz")],
    blog=("orp-measurement-explained", "ORP measurement explained"))

SCENE = r"""
var ox=[],rdc=[],el=[],nd=0,pre=0;for(var k=0;k<40;k++){ox.push([Math.random(),Math.random(),Math.random()*6.28]);rdc.push([Math.random(),Math.random(),Math.random()*6.28]);}for(var k=0;k<8;k++)el.push([k/8,Math.random()]);
function S(){return 0.198416*(P.t+273.15);}
function Es(){return P.e0+S()*P.r;}
function Ea(){return Es()-197;}
function rt(){var v=Math.pow(10,P.r);return v>=1?(v>=10?m(v,0):m(v,2))+' : 1':'1 : '+(1/v>=10?m(1/v,0):m(1/v,2));}
function upd(){if(!pre){pre=1;nd=Ea();}o('s',m(S(),2)+' mV per decade');o('rat',rt());o('es',m(Es(),1)+' mV');o('e',m(Ea(),1)+' mV');}
function step(dt){nd+=(Ea()-nd)*Math.min(1,dt*2);for(var k=0;k<el.length;k++){el[k][0]+=dt*0.6;if(el[k][0]>=1){el[k][0]-=1;el[k][1]=Math.random();}}}
function draw(){var e=Ea(),f=(P.r+3)/6;
L('Particle counts only illustrate the ratio',20,22,11,'#5b6576','left');
wave(32,278,190,344,'rgba(147,197,253,0.30)');
var nO=Math.round(4+f*30),nR=Math.round(4+(1-f)*30);
for(var i=0;i<nO;i++){var d=ox[i];ci(40+232*((d[0]+0.04*Math.sin(T*1.3+d[2]))%1),205+120*((d[1]+0.04*Math.cos(T*1.1+d[2]))%1),3,'#dc2626');}
for(var i=0;i<nR;i++){var d=rdc[i];ci(40+232*((d[0]+0.04*Math.cos(T*1.2+d[2]))%1),205+120*((d[1]+0.04*Math.sin(T*1.4+d[2]))%1),3,'#2563eb');}
ln(30,150,30,345,'#475569',2);ln(30,345,280,345,'#475569',2);ln(280,345,280,150,'#475569',2);
rc(110,60,50,206,'rgba(226,232,240,0.95)','#475569',6);rc(120,266,30,34,'#cbd5e1','#1a2333',4);for(var k=0;k<4;k++)ln(122,272+k*8,148,272+k*8,'#94a3b8',1);
ln(135,60,135,266,'#78716c',2);
for(var k=0;k<el.length;k++){var q=el[k],side=q[1]<f?1:-1,y=272+q[1]*24,x=side>0?150+q[0]*26:150+(1-q[0])*26;ci(x,y,2.2,'#eab308');ci(270-x,y,2.2,'#eab308');}
rc(206,80,36,222,'rgba(220,252,231,0.9)','#475569',6);ln(224,80,224,270,'#94a3b8',2);ci(224,272,4,'#78716c');rc(218,302,12,10,'#a16207');
var jk=(T*0.3)%1;ci(224,314+jk*14,2,'rgba(22,163,74,'+(1-jk)+')');
L('Pt',88,283,12,'#1a2333','left',1);L('Ref',248,100,11,'#1a2333','left',1);
ln(135,60,135,44,'#1a2333',3);ln(135,44,300,44,'#1a2333',3);ln(224,80,224,58,'#1a2333',2);ln(224,58,300,58,'#1a2333',2);
rc(300,34,320,104,'#1a2333',null,10);L('ORP transmitter',316,46,11,'#cbd5e1','left',1);
rc(316,58,180,68,'#d9f99d','#4d7c0f',4);L(m(nd,0)+' mV',406,84,18,'#1a2333','center',1);L(m(P.t,0)+' °C   Ag/AgCl',406,110,12,'#334155','center',1);
C.strokeStyle='#94a3b8';C.lineWidth=2;C.beginPath();C.arc(560,118,40,Math.PI,2*Math.PI);C.stroke();
var na=Math.PI+(clamp(nd,-1000,1000)+1000)/2000*Math.PI+0.01*Math.sin(T*9);ln(560,118,560+36*Math.cos(na),118+36*Math.sin(na),'#f87171',2.5);ci(560,118,3,'#cbd5e1');
L('−1000',520,130,11,'#cbd5e1','center');L('1000',600,130,11,'#cbd5e1','center');L('mV',560,132,11,'#cbd5e1','center',1);
var gx0=350,gx1=610,gy0=172,gy1=330,GX=function(r){return gx0+(r+3)/6*(gx1-gx0);},GY=function(v){return gy1-(v+300)/1400*(gy1-gy0);};
rc(gx0,gy0,gx1-gx0,gy1-gy0,'#f8fafc','#e2e8f0');ln(gx0,GY(0),gx1,GY(0),'#cbd5e1',1);ln(GX(0),gy0,GX(0),gy1,'#cbd5e1',1);
var b=P.e0-197,s=S(),s25=0.198416*298.15;ln(GX(-3),GY(b-3*s25),GX(3),GY(b+3*s25),'#94a3b8',1.5,[5,4]);ln(GX(-3),GY(b-3*s),GX(3),GY(b+3*s),'#1e63b8',2.5);
ci(GX(P.r),GY(e),6,'#d9622b','#fff',2);
L('ORP against log₁₀(ox ÷ red)',gx0,gy0-12,11,'#1a2333','left',1);L('at '+m(P.t,0)+' °C',gx1-6,gy1-26,11,'#1e63b8','right',1);L('25 °C',gx1-6,gy1-12,11,'#94a3b8','right',1);
L('−3',GX(-3),gy1+10,11,'#5b6576','center');L('0',GX(0),gy1+10,11,'#5b6576','center');L('3',GX(3),gy1+10,11,'#5b6576','center');
L('800',gx0-4,GY(800),11,'#5b6576','right');L('400',gx0-4,GY(400),11,'#5b6576','right');L('0',gx0-4,GY(0),11,'#5b6576','right');
ci(44,334,3,'#dc2626');L('ox',51,334,11,'#dc2626','left',1);ci(80,334,3,'#2563eb');L('red',87,334,11,'#2563eb','left',1);
mk(1,96,256);mk(2,256,170);mk(3,206,322);mk(4,60,200);mk(5,606,48);mk(6,gx0+16,gy0+16);}
"""
