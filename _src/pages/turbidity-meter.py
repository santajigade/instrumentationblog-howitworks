PAGE = dict(
    slug="turbidity-meter", grp="Analytical", name="Turbidity Meter", kw="How a Turbidity Meter Works",
    title="How a Turbidity Meter Works: Animated Diagram and Example",
    desc="How a turbidity meter works, animated: particles scatter light at 90 degrees, a detector reads it and a ratio to the lamp reference gives NTU live.",
    h1="How a Turbidity Meter Works",
    hero="Change the turbidity of the sample and let the lamp age. Watch the scattered light at the 90 degree detector and see how the ratio reading stays correct while the single beam reading drifts.",
    quick="A turbidity meter shines a light beam through the sample and measures the light scattered sideways by suspended particles, usually at 90 degrees. More particles scatter more light, and the instrument converts the scattered light, divided by a reference signal, into NTU or FNU.",
    intro=["Turbidity is the cloudiness of water caused by suspended particles such as clay, silt, algae and precipitated chemicals. It is one of the main checks on raw, filtered and treated water, and on effluent leaving a plant.",
           "A nephelometric turbidity meter does not look for light lost through the sample. It looks for the small amount of light that particles scatter to the side, which is far more sensitive at the low values seen in treated water.",
           "Most instruments also measure a reference signal from the lamp or from the transmitted beam. Dividing the scattered signal by the reference cancels lamp ageing and slow window fouling, which is called the ratio method."],
    sliders=[("ntu", "Sample turbidity", 0, 100, 20, 1, 0, "NTU"), ("age", "Loss of lamp output (ageing)", 0, 40, 20, 1, 0, "%")],
    outs=[("s", "Scattered light at 90°"), ("r", "Reference detector signal"), ("ratio", "Ratio reading (compensated)"), ("single", "Single beam reading (no compensation)")],
    legend=["Light source (860 nm LED or white lamp)", "Reference detector watching the lamp", "Sample cell with suspended particles", "90° scattered light detector", "Light trap for the straight beam", "Signal processor showing NTU"],
    steps=["The light source sends a focused beam into the sample cell.",
           "Suspended particles in the beam scatter light in all directions; the amount grows with the number of particles.",
           "A detector at 90° to the beam collects the scattered light, while the straight beam ends in a light trap or a transmitted detector.",
           "A reference detector measures the lamp output at the same time.",
           "The processor divides the scattered signal by the reference and multiplies by a calibration constant set with formazin standards to show NTU."],
    formula=["Turbidity (NTU) = K × scattered signal ÷ reference signal",
             "K is found by calibrating with a formazin standard of known NTU",
             "Single beam reading = K1 × scattered signal, so it falls when the lamp weakens",
             "Example constants: scattered signal 0.5 nA per NTU and reference 1000 nA with a new lamp, so K = 2000",
             "Example: 20 NTU with 20 % lamp loss: scattered 0.5 × 20 × 0.8 = 8 nA, reference 800 nA; ratio reading 2000 × 8 ÷ 800 = 20 NTU; single beam 2 × 8 = 16 NTU"],
    parts=[("Light source", "Infrared LED at 860 nm for ISO 7027 (FNU) or a tungsten lamp for EPA 180.1 (NTU)"),
           ("Sample cell or flow cell", "Clean glass cuvette or a flow through chamber with optical windows"),
           ("90° detector", "Photodiode that collects the side scattered light"),
           ("Reference or transmitted detector", "Measures lamp output or the straight beam for ratio compensation"),
           ("Bubble trap and wiper", "Online sensors remove air bubbles and wipe the windows to limit fouling")],
    uses=[("Water treatment plants", "Monitoring raw water, settled water and the outlet of each filter."),
          ("Drinking water compliance", "Checking treated water against IS 10500 and plant targets."),
          ("Effluent and ETP outlet", "Watching suspended solids carried over from clarifiers."),
          ("Boiler and process water", "Spotting corrosion products and carryover in condensate and makeup water.")],
    pros=["Very sensitive at low turbidity, well below 1 NTU", "No moving parts in the optical path apart from an optional wiper", "Ratio method cancels lamp ageing and much of the window fouling"],
    cons=["Air bubbles scatter light and read as false turbidity", "Coloured samples absorb light and can read low, especially with white light", "Readings from different designs disagree on the same sample, so the method must be stated"],
    tips=["Remove bubbles before blaming the analyser; a degassing chamber or a slower sample flow usually cures a noisy reading.",
          "Handle cuvettes by the top, wipe them with lint free cloth and use the same orientation mark every time.",
          "Calibrate with fresh formazin or stable polymer standards and verify with a low standard close to the normal reading.",
          "Report FNU for infrared ISO 7027 instruments and NTU for white light EPA 180.1 instruments so results are compared fairly."],
    faq=[("What is the difference between NTU and FNU?", "Both are based on formazin and 90° scattering. NTU usually refers to white light instruments per EPA 180.1 and FNU to 860 nm infrared instruments per ISO 7027."),
         ("What turbidity is allowed in drinking water in India?", "IS 10500 sets an acceptable limit of 1 NTU, and 5 NTU is permissible only when no alternate source is available."),
         ("Why measure at 90 degrees?", "At 90° the detector sees almost none of the direct beam, so even a little scattered light from fine particles stands out clearly."),
         ("Is turbidity the same as suspended solids?", "No. Turbidity is an optical effect and depends on particle size, shape and colour, so a site correlation is needed to estimate TSS in mg/L from NTU.")],
    cal=[("analytical/dilution-calculator", "Dilution Calculator"), ("analytical/sample-line-lag-time-calculator", "Sample Line Lag Time Calculator"), ("analytical/tds-calculator", "TDS Calculator")],
    glo=[("turbidity", "Turbidity")],
    cmp=[],
    tool=[("downloads/cheat-sheets/analytical-instruments-cheat-sheet", "Analytical Instruments Cheat Sheet")],
    blog=("turbidity-measurement-guide", "Turbidity measurement guide"))

SCENE = r"""
var pts=[],sparks=[];for(var i=0;i<120;i++)pts.push({x:250+Math.random()*120,y:60+Math.random()*190,s:0.6+Math.random()*0.8});
function lamp(){return 1-P.age/100;}
function sc(){return 0.5*P.ntu*lamp();}
function ref(){return 1000*lamp();}
function upd(){o('s',m(sc(),1)+' nA');o('r',m(ref(),0)+' nA');o('ratio',m(2000*sc()/ref(),1)+' NTU');var sb=2*sc();o('single',m(sb,1)+' NTU (error '+m(sb-P.ntu,1)+')');}
function nVis(){return Math.round(P.ntu*1.2);}
function step(dt){for(var i=0;i<pts.length;i++){var p=pts[i];p.y-=14*p.s*dt;p.x+=Math.sin(T*2+i)*6*dt;if(p.y<60){p.y=250;p.x=250+Math.random()*120;}}
var n=nVis();for(var i=0;i<n;i++){var p=pts[i];if(Math.abs(p.y-150)<9&&Math.random()<dt*4*lamp())sparks.push({x:p.x,y:p.y,t:0});}
for(var k=0;k<sparks.length;k++)sparks[k].t+=dt*1.6;sparks=sparks.filter(function(s){return s.t<1;});}
function draw(){var lm=lamp(),n=nVis();
L('Particles and light paths enlarged',20,22,11,'#5b6576','left');
rc(40,128,70,44,'#334155',null,6);L('Source',75,118,11,'#1a2333','center',1);ci(100,150,7,'rgba(253,224,71,'+(0.4+0.6*lm)+')','#a8620a',1.5);
ln(122,138,140,162,'#94a3b8',2);rc(128,94,26,20,'#1e63b8',null,3);L('Ref',141,86,11,'#1a2333','center',1);ar(131,150,141,118,'rgba(234,179,8,'+(0.5*lm+0.2)+')',1.5);
C.globalAlpha=0.25+0.6*lm;C.strokeStyle='#f59e0b';C.lineWidth=8;C.setLineDash([10,8]);C.lineDashOffset=-T*60;C.beginPath();C.moveTo(108,150);C.lineTo(520,150);C.stroke();C.setLineDash([]);C.lineDashOffset=0;C.globalAlpha=1;
rc(240,50,140,210,'rgba(186,230,253,0.35)','#475569',6);L('Sample cell',290,42,11,'#1a2333','center',1);
for(var i=0;i<n;i++){var p=pts[i];ci(p.x,p.y,2.4,'#8a5a2b');}
for(var k=0;k<sparks.length;k++){var s=sparks[k],yy=s.y+(282-s.y)*s.t;C.globalAlpha=1-s.t*0.6;ci(s.x+(310-s.x)*s.t,yy,2.2,'#facc15');C.globalAlpha=1;}
rc(285,272,50,24,'#1e63b8',null,4);L('90° detector',310,310,11,'#1a2333','center',1);ln(310,252,310,270,'#facc15',1.5,[3,3]);
rc(520,130,40,40,'#1a2333',null,4);L('Trap',540,184,11,'#1a2333','center',1);
ar(360,46,360,26,'#64748b',1.5);L('flow out',368,34,11,'#64748b','left');
rc(420,214,200,110,'#1a2333',null,8);L('Processor',520,228,12,'#fff','center',1);
var s=sc(),r=ref();L('90°: '+m(s,1)+' nA',432,250,11,'#cbd5e1','left');L('Ref: '+m(r,0)+' nA',432,268,11,'#cbd5e1','left');
L('2000 × '+m(s,1)+' ÷ '+m(r,0),432,286,11,'#cbd5e1','left');L(m(2000*s/r,1)+' NTU',520,310,16,'#fde68a','center',1);
ln(335,284,420,284,'#60a5fa',1.5,[4,3]);ln(154,104,200,104,'#60a5fa',1.5,[4,3]);ln(200,104,200,330,'#60a5fa',1.5,[4,3]);ln(200,330,420,330,'#60a5fa',1.5,[4,3]);
var gx=430,gy=60,gw=180;L('Lamp output',gx,gy,11,'#5b6576','left',1);rc(gx,gy+8,gw,12,'#e2e8f0');rc(gx,gy+8,gw*lm,12,'#f59e0b');L(m(lm*100,0)+' %',gx+gw,gy+36,11,'#1a2333','right',1);
mk(1,30,138);mk(2,166,84);mk(3,392,64);mk(4,348,284);mk(5,572,140);mk(6,616,206);}
"""
