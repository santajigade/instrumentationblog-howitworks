PAGE = dict(
    slug="ndir-gas-analyzer", grp="Analytical", name="NDIR Gas Analyzer", kw="How an NDIR Gas Analyzer Works",
    title="How an NDIR Gas Analyzer Works: Animated Diagram and Formula",
    desc="How an NDIR gas analyzer works, animated: infrared light crosses a sample cell, gas absorbs one band, and the detector ratio gives concentration.",
    h1="How an NDIR Gas Analyzer Works",
    hero="Change the gas concentration, the cell length and the absorption coefficient. Watch infrared rays cross the sample cell, see some of them absorbed by the gas and follow the detector ratio and output.",
    quick="An NDIR gas analyzer shines infrared light through a sample cell and measures how much is absorbed in a narrow band where the target gas absorbs. The drop in light at that band, compared with a reference band, gives the gas concentration through the Beer Lambert law.",
    intro=["NDIR stands for non dispersive infrared. The analyzer uses a broadband infrared source and narrow optical filters to pick the wavelength, instead of a prism or grating that would spread the light into a spectrum.",
           "Gas molecules made of different atoms, such as CO, CO₂, CH₄, NO and SO₂, absorb infrared light at their own characteristic wavelengths. Molecules made of two identical atoms, such as N₂, O₂ and H₂, do not absorb in this way, so they do not disturb the reading.",
           "For CO₂ the measurement filter is placed near 4.26 µm and a reference filter near 3.9 µm, where CO₂ does not absorb. The ratio of the two detector signals cancels most of the effects of source ageing and dirty windows."],
    sliders=[("c", "CO₂ concentration", 0, 20, 5, 0.1, 1, "% vol"), ("l", "Sample cell length", 1, 20, 10, 0.5, 1, "cm"), ("k", "Absorption coefficient k (illustrative)", 0.005, 0.1, 0.02, 0.001, 3, "per % per cm")],
    outs=[("a", "Absorbance A = k × c × L"), ("tr", "Light reaching the measurement detector"), ("dl", "Signal drop for the next 1 % vol"), ("ma", "Output for a 0 to 20 % vol range")],
    legend=["Pulsed infrared source", "Sample cell with gas in and out", "CO₂ molecules absorbing the 4.26 µm band", "Measurement detector with 4.26 µm filter", "Reference detector with 3.9 µm filter", "Signal processing: ratio and linearisation", "4 to 20 mA output"],
    steps=["The infrared source is pulsed or chopped a few times per second so the detectors see an AC signal that is easy to amplify.",
           "Sample gas flows continuously through the cell between two infrared transparent windows.",
           "Target gas molecules absorb light in their own band, so less light at that wavelength reaches the far end.",
           "The measurement detector behind a narrow filter sees the absorbed band, and the reference detector sees a band the gas does not absorb.",
           "The electronics take the ratio of the two signals, apply the calibration curve and send the concentration as 4 to 20 mA or a digital value."],
    formula=["Beer Lambert law: I = I₀ × e^(−k × c × L)",
             "Absorbance A = ln(I₀ ÷ I) = k × c × L",
             "Ratio R = I measure ÷ I reference; the analyzer converts R to concentration with a calibration curve because the response is not linear",
             "Output = 4 + 16 × c ÷ range (mA)",
             "Example: k = 0.02, c = 5 % vol, L = 10 cm: A = 0.02 × 5 × 10 = 1.0, I ÷ I₀ = e^(−1) = 0.368 (36.8 %), output = 4 + 16 × 5 ÷ 20 = 8.0 mA"],
    parts=[("Infrared source", "Heated filament or thin film emitter, pulsed or chopped to give an AC signal"),
           ("Sample cell", "Tube with gold or polished walls and infrared windows, length chosen for the range"),
           ("Optical filters", "Narrow band filters that pick the measurement and reference wavelengths"),
           ("Detectors", "Thermopile, pyroelectric or gas filled pneumatic detectors that sense the infrared energy"),
           ("Electronics", "Ratio, temperature and pressure compensation, linearisation and output")],
    uses=[("Combustion and flue gas", "Measuring CO and CO₂ in boiler and furnace exhaust."),
          ("Continuous emission monitoring", "CO, CO₂, SO₂ and NO in stack gas with sample conditioning."),
          ("Natural gas and biogas", "Methane and CO₂ content in fuel and digester gas."),
          ("Fermentation and food", "CO₂ in fermenters, cold stores and modified atmosphere packing.")],
    pros=["Specific to the chosen gas when the filter band is well chosen", "No consumable sensor element; long life optics", "Ratio method compensates for source ageing and window dirt"],
    cons=["Water vapour and other absorbing gases can interfere without proper filtering", "Reading depends on sample pressure and temperature", "Needs regular zero and span checks with certified gases"],
    tips=["Zero the analyzer with dry nitrogen or zero air and span it with a certified span gas near 80 % of the range.",
          "Keep the sample dry and clean; condensed water or dust on the windows causes drift and low readings.",
          "Check that the analyzer pressure compensation is active if the vent or sample pressure changes.",
          "Watch the zero and span drift trend over months; a steady fall in raw signal points to a weak source or dirty cell."],
    faq=[("What does non dispersive mean?", "The analyzer does not split light into a spectrum with a prism or grating. It uses optical filters to pass only the band of interest to each detector."),
         ("Why are there two detectors?", "The reference detector sees a band the target gas does not absorb. Taking the ratio of the two signals cancels changes in source brightness and window cleanliness."),
         ("Why is the output not linear with concentration?", "Absorption follows an exponential law, so each extra percent of gas removes less light than the one before. The electronics linearise the signal using a calibration curve."),
         ("Can NDIR measure oxygen?", "No. Oxygen is made of two identical atoms and does not absorb infrared in this way. Paramagnetic, zirconia or electrochemical sensors are used for O₂.")],
    cal=[("analytical/span-gas-dilution-calculator", "Span Gas Dilution Calculator"), ("analytical/ppm-to-mg-m3-calculator", "PPM to mg/m³ Calculator"), ("analytical/sample-line-lag-time-calculator", "Sample Line Lag Time Calculator")],
    glo=[("ndir-gas-analyser", "NDIR Gas Analyser"), ("span-gas", "Span Gas"), ("zero-and-span-error", "Zero and Span Error")],
    cmp=[("catalytic-vs-infrared-gas-detector", "Catalytic vs Infrared Gas Detector")],
    tool=[("tools/practice-tests/process-analyser-quiz", "Process Analyser Quiz")],
    blog=("ndir-gas-analyzer-working-principle-co-co2-ch4", "NDIR gas analyzer working principle for CO, CO₂ and CH₄"))

SCENE = r"""
var ph=[],mol=[],fx=[],sp=0;
for(var i=0;i<60;i++)mol.push({x:110+Math.random()*320,y:128+Math.random()*64,vx:20+Math.random()*10,vy:(Math.random()-0.5)*20});
function tr(c){return Math.exp(-P.k*c*P.l);}
function upd(){var A=P.k*P.c*P.l,t=tr(P.c);o('a',m(A,2));o('tr',m(t*100,1)+' % of I₀');o('dl',m((t-tr(P.c+1))*100,1)+' points');o('ma',m(4+16*P.c/20,1)+' mA');}
function step(dt){var pulse=Math.sin(T*2*Math.PI*1.5)>-0.2;sp+=dt;
if(pulse&&sp>0.05){sp=0;for(var n=0;n<2;n++){var meas=Math.random()<0.5,ab=meas&&Math.random()>tr(P.c);ph.push({x:90,y:132+Math.random()*56,m:meas,ab:ab,ax:110+Math.random()*330,ty:meas?140:186});}}
for(var j=ph.length-1;j>=0;j--){var q=ph[j];q.x+=240*dt;if(q.x>440)q.y+=(q.ty-q.y)*Math.min(1,dt*8);if(q.ab&&q.x>=q.ax){fx.push({x:q.x,y:q.y,t:0});ph.splice(j,1);continue;}if(q.x>470)ph.splice(j,1);}
for(var f=fx.length-1;f>=0;f--){fx[f].t+=dt;if(fx[f].t>0.4)fx.splice(f,1);}
var nC=Math.round(P.c/20*mol.length);mol.forEach(function(p,i){p.co=i<nC;p.x+=p.vx*dt;p.y+=p.vy*dt;if(p.y<128||p.y>192)p.vy=-p.vy;if(p.x>432){p.x=110;p.y=128+Math.random()*64;}});}
function draw(){var on=Math.sin(T*2*Math.PI*1.5)>-0.2,t=tr(P.c),g=0.5+0.5*Math.sin(T*5);
L('Rays and molecules drawn much larger than real; k is illustrative',20,22,11,'#5b6576','left');
rc(30,128,52,64,'#1a2333',null,6);ci(56,160,on?14:10,on?'rgba(239,68,68,0.9)':'rgba(239,68,68,0.3)');ci(56,160,6,on?'#fde047':'#7f1d1d');L('IR source',56,210,11,'#1a2333','center',1);
rc(100,118,340,84,'#f8fafc','#475569',8);rc(96,124,6,72,'#bae6fd');rc(438,124,6,72,'#bae6fd');L('Sample cell, L = '+m(P.l,1)+' cm',270,108,11,'#5b6576','center',1);
ln(130,60,130,118,'#64748b',6);C.lineDashOffset=-T*30;ln(130,62,130,116,'#22c55e',2,[4,6]);C.lineDashOffset=0;ar(130,96,130,116,'#16a34a',2);L('Sample in',140,58,11,'#1a2333','left',1);
ln(380,202,380,236,'#64748b',6);C.lineDashOffset=-T*30;ln(380,204,380,236,'#22c55e',2,[4,6]);C.lineDashOffset=0;ar(380,222,380,240,'#16a34a',2);L('Sample out',390,236,11,'#1a2333','left',1);
mol.forEach(function(p){if(p.co){ci(p.x,p.y,3.5,'#16a34a');ci(p.x-5,p.y,2.2,'#dc2626');ci(p.x+5,p.y,2.2,'#dc2626');}else ci(p.x,p.y,2.2,'#cbd5e1');});
ph.forEach(function(q){ln(q.x-10,q.y,q.x,q.y,q.m?'#f97316':'#8b5cf6',2.5);});
fx.forEach(function(f){ci(f.x,f.y,3+8*f.t,'rgba(249,115,22,'+(1-f.t/0.4)*0.7+')');});
rc(462,124,14,32,'#f97316');rc(476,122,22,36,'#334155',null,4);L('4.26 µm',487,112,11,'#c2410c','center',1);
rc(462,170,14,32,'#8b5cf6');rc(476,168,22,36,'#334155',null,4);L('3.9 µm',487,216,11,'#6d28d9','center',1);
ln(498,140,520,140,'#334155',1.5);ln(498,186,520,186,'#334155',1.5);
rc(520,80,104,170,'#1a2333',null,10);L('Electronics',572,96,11,'#cbd5e1','center',1);
var bh=60;rc(534,110,26,bh,'#334155');rc(534,110+bh*(1-t),26,bh*t,'#f97316');rc(584,110,26,bh,'#334155');rc(584,110,26,bh,'#8b5cf6');L('meas',547,180,11,'#cbd5e1','center');L('ref',597,180,11,'#cbd5e1','center');
rc(530,192,84,26,'#0f172a');L(m(P.c,1)+' % CO₂',572,205,13,'#22c55e','center',1);L('R = '+m(t,3),572,234,11,'#cbd5e1','center',1);
C.lineDashOffset=-T*25;ln(572,250,572,300,'#38bdf8',2,[5,6]);C.lineDashOffset=0;L('4 to 20 mA: '+m(4+16*P.c/20,1)+' mA',572,314,11,'#334155','center',1);ci(614,90,4,'rgba(34,197,94,'+(0.4+0.6*g)+')');
var x0=110,x1=430,y0=268,y1=340;ln(x0,y1,x1,y1,'#334155',1.5);ln(x0,y0,x0,y1,'#334155',1.5);L('Transmission I ÷ I₀ against CO₂ from 0 to 20 % vol',x0,y0-10,11,'#5b6576','left');L('1',x0-6,y0,11,'#334155','right');L('0',x0-6,y1,11,'#334155','right');
C.strokeStyle='#f97316';C.lineWidth=2;C.beginPath();for(var s=0;s<=40;s++){var cc=s/2,x=x0+(x1-x0)*cc/20,y=y1-(y1-y0)*tr(cc);if(s)C.lineTo(x,y);else C.moveTo(x,y);}C.stroke();
var px=x0+(x1-x0)*P.c/20,py=y1-(y1-y0)*t;ci(px,py,5+g,'#d9622b','#fff',1.5);
mk(1,56,234);mk(2,112,96);mk(3,300,215);mk(4,487,90);mk(5,487,238);mk(6,620,60);mk(7,546,284);}
"""
