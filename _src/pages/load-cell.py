PAGE = dict(
    slug="load-cell", grp="Level", name="Load Cell Tank Weighing", kw="How Load Cell Tank Weighing Works",
    title="How Load Cell Tank Weighing Works: Animated Diagram, Example",
    desc="How load cell tank weighing works, animated: tank weight on load cells, strain gauge bridge, junction box and indicator, with mV and net weight live.",
    h1="How Load Cell Tank Weighing Works",
    hero="Change the liquid in the tank, the empty tank mass and the number of load cells. Watch the load on each cell, the summed millivolt signal and the net weight on the indicator.",
    quick="The tank stands on load cells, so its whole weight passes through them. Each cell carries a strain gauge bridge whose millivolt output is proportional to load, the junction box sums the cells, and the indicator subtracts the empty tank weight to show the contents.",
    intro=["Tank weighing measures the mass of the contents directly instead of inferring it from level. It does not care about foam, density, vapour, internals or the shape of the tank, which makes it popular for batching and inventory.",
           "Each load cell is a steel or stainless body with strain gauges bonded to it. Under load the body deforms very slightly, the gauges change resistance and a Wheatstone bridge turns that change into a millivolt signal.",
           "The signals of all cells are wired in parallel in a junction box, so the indicator sees one averaged signal proportional to the total load. A tare value removes the empty tank weight and leaves the net weight of the contents."],
    sliders=[("liq", "Liquid in the tank", 0, 10000, 6000, 100, 0, "kg"), ("tare", "Empty tank mass (tare)", 500, 4000, 2000, 100, 0, "kg"), ("n", "Number of load cells", 3, 4, 3, 1, 0, "")],
    outs=[("g", "Gross load on the cells"), ("pc", "Load on each cell (even share)"), ("mv", "Summed bridge output"), ("net", "Indicator net weight after tare")],
    legend=["Tank and contents (gross load)", "Load cell under each support", "Strain gauge Wheatstone bridge", "Junction box that sums the cells", "Weighing indicator with tare"],
    steps=["The weight of the tank and its contents is carried by the supports, each resting on a load cell.",
           "Each load cell body deforms slightly and its strain gauges change resistance.",
           "The Wheatstone bridge, powered by the excitation voltage, gives an output in mV proportional to load.",
           "The junction box connects all cells in parallel, giving one averaged signal for the total load.",
           "The indicator converts the signal to mass, subtracts the tare and shows the net weight of the contents."],
    formula=["Gross load = tank tare + contents",
             "Load per cell = gross load ÷ number of cells (even share)",
             "Summed output (mV) = rated output (mV/V) × excitation (V) × gross ÷ (number of cells × cell capacity)",
             "Example cells: capacity 5000 kg, rated output 2 mV/V, excitation 10 V",
             "Example: 2000 + 6000 = 8000 kg; 8000 ÷ 3 = 2666.7 kg per cell; 2 × 10 × 8000 ÷ 15000 = 10.667 mV; net = 6000 kg"],
    parts=[("Load cell", "Shear beam, compression or S type body with bonded strain gauges"),
           ("Mounting kit", "Top plate, base plate and self aligning parts that keep the load vertical and allow thermal movement"),
           ("Junction box", "Connects the cells in parallel and allows corner trimming"),
           ("Weighing indicator or transmitter", "Supplies excitation, reads the mV signal, applies tare and gives a display or 4 to 20 mA output"),
           ("Flexible pipe connections", "Stop rigid pipework from carrying part of the tank weight")],
    uses=[("Batching", "Adding exact masses of ingredients to a reactor or mixing vessel."),
          ("Inventory of silos and hoppers", "Measuring powders and granules where level sensing is unreliable."),
          ("Custody and dosing", "Tracking chemical consumption from day tanks and dosing vessels."),
          ("Foaming or agitated liquids", "Measuring contents where foam or turbulence confuses level instruments.")],
    pros=["Measures mass directly, independent of density, foam and tank shape", "No contact with the process, so suits corrosive and sticky materials", "High accuracy when mechanical installation is done well"],
    cons=["Rigid pipework, cables and wind can take or add load and cause errors", "Needs a mechanical design of the supports and mounting kits", "Calibration with test weights on large tanks is difficult and costly"],
    tips=["Use flexible connections on all pipes and keep long horizontal runs before the first fixed pipe support.",
          "Check that every cell carries a similar share; a cell reading near zero points to a twisted mounting or a fouled stay rod.",
          "Choose cell capacity so the gross load uses roughly half to three quarters of total capacity, leaving margin for shock and wind.",
          "Seal the junction box well; moisture in the cable or box gives slow drift and unstable zero."],
    faq=[("Why use more than one load cell?", "A tank stands on three or four supports, and each needs a cell so the full weight is measured. Three cells always share load evenly on uneven ground, while four need careful levelling."),
         ("What does mV/V mean?", "It is the rated output: millivolts out per volt of excitation at full capacity. A 2 mV/V cell with 10 V excitation gives 20 mV at full load."),
         ("What is tare?", "Tare is the weight of the empty tank and fittings. The indicator subtracts it so the display shows only the contents."),
         ("Can a load cell weigh a tank with an agitator?", "Yes. The indicator applies filtering to steady the reading, and the cells must be sized for the extra dynamic load.")],
    cal=[("level/load-cell-tank-weighing-calculator", "Load Cell Tank Weighing Calculator"), ("instrumentation-signal/load-cell-calculator", "Load Cell Calculator"), ("instrumentation-signal/strain-gauge-calculator", "Strain Gauge Calculator")],
    glo=[("load-cell-tank-weighing", "Load Cell Tank Weighing")],
    cmp=[("dp-vs-radar-level-measurement", "DP vs Radar Level Measurement")],
    tool=[("downloads/procedures/load-cell-calibration-sop", "Load Cell Calibration SOP")],
    blog=("load-cell-working-principle", "Load cell working principle"))

SCENE = r"""
var CAP=5000;
function gross(){return P.liq+P.tare;}
function mv(){return 2*10*gross()/(P.n*CAP);}
function upd(){o('g',m(gross(),0)+' kg');o('pc',m(gross()/P.n,1)+' kg ('+m(gross()/P.n/CAP*100,0)+' % of 5000 kg)');o('mv',m(mv(),3)+' mV');o('net',m(P.liq,0)+' kg');}
function step(dt){}
function cell(x,y,ld,back){var d=3*ld/CAP+0.4*Math.sin(T*8+x);rc(x-16,y+d,32,18-d,back?'#94a3b8':'#cbd5e1','#475569',3);ln(x-10,y+9+d/2,x+10,y+9+d/2,'#d9622b',2);}
function draw(){var n=P.n,ld=gross()/n,ly=210-140*P.liq/10000,g=0.5+0.5*Math.sin(T*5);
L('Cell deflection exaggerated',20,22,11,'#5b6576','left');
L('Strain gauge bridge',95,50,11,'#5b6576','center',1);
var nd=[[95,82],[150,132],[95,182],[40,132]];C.strokeStyle='#334155';C.lineWidth=2;C.beginPath();nd.forEach(function(p,i){if(i)C.lineTo(p[0],p[1]);else C.moveTo(p[0],p[1]);});C.closePath();C.stroke();
for(var i=0;i<4;i++){var a=nd[i],b=nd[(i+1)%4],mx=(a[0]+b[0])/2,my=(a[1]+b[1])/2;C.save();C.translate(mx,my);C.rotate(Math.atan2(b[1]-a[1],b[0]-a[0]));rc(-13,-6,26,12,i%2?'#fde68a':'#bfdbfe','#475569',2);C.restore();
var u=(T*0.6+i*0.25)%1,px=a[0]+(b[0]-a[0])*u,py=a[1]+(b[1]-a[1])*u;ci(px,py,3,'#d9622b');}
L('+Ex',104,74,11,'#1a2333','left',1);L('−Ex',104,192,11,'#1a2333','left',1);L('S+',28,148,11,'#1a2333','center',1);L('S−',162,148,11,'#1a2333','center',1);
L(m(mv(),3)+' mV',95,212,12,'#1d7a46','center',1);
C.save();C.beginPath();C.rect(252,62,146,148);C.clip();wave(252,398,ly,212,'#93c5fd');C.restore();
rc(250,60,150,152,null,'#334155',10);C.lineWidth=3;C.stroke();
rc(312,30,26,16,'#475569',null,3);ln(325,46,325,190,'#334155',3);var w=22*Math.cos(T*4);rc(325-Math.abs(w),186,2*Math.abs(w),6,'#334155');
L(m(P.liq,0)+' kg',364,ly<200?Math.min(200,ly+20):200,12,'#1e3a8a','center',1);
var xs=n==3?[262,325,388]:[262,304,346,388],bk=n==3?[0,1,0]:[0,1,1,0];
xs.forEach(function(x,i){ln(x,212,x,246,bk[i]?'#94a3b8':'#334155',bk[i]?4:6);cell(x,246,ld,bk[i]);});
rc(220,266,210,10,'#94a3b8');
rc(450,270,52,24,'#475569',null,4);L('JB',476,282,11,'#fff','center',1);
C.setLineDash([5,6]);C.lineDashOffset=-T*30;C.strokeStyle='#d9622b';C.lineWidth=1.5;xs.forEach(function(x,i){C.beginPath();C.moveTo(x+10,264);C.lineTo(x+10,298+i*8);C.lineTo(458+i*10,298+i*8);C.lineTo(458+i*10,294);C.stroke();});
C.beginPath();C.moveTo(502,282);C.lineTo(565,282);C.lineTo(565,200);C.stroke();C.setLineDash([]);C.lineDashOffset=0;
rc(500,96,130,104,'#1a2333',null,8);L('Net weight',565,112,11,'#94a3b8','center');L(m(P.liq,0)+' kg',565,134,18,'#22c55e','center',1);
L('Gross '+m(gross(),0)+' kg',565,158,11,'#e2e8f0','center');L('Tare '+m(P.tare,0)+' kg',565,174,11,'#e2e8f0','center');L(m(mv(),3)+' mV',565,190,11,'#fde68a','center');ci(618,106,3,'rgba(34,197,94,'+(0.4+0.6*g)+')');
L(m(ld,0)+' kg per cell',325,344,12,'#1a2333','center',1);
mk(1,414,66);mk(2,422,250);mk(3,172,92);mk(4,476,250);mk(5,620,84);}
"""
