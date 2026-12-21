PAGE = dict(
    slug="interface-level-measurement", grp="Level", name="Interface Level Measurement", kw="How Interface Level Measurement Works",
    title="How Interface Level Measurement Works: Animated DP Diagram",
    desc="How interface level measurement works, animated: a DP transmitter between two flooded taps finds the oil and water interface. Change densities and watch the mA.",
    h1="How Interface Level Measurement Works",
    hero="Move the interface height and change the specific gravity of the oil and the water. Watch the differential pressure, the percent interface and the 4 to 20 mA output follow the hand calculation.",
    quick="Interface level measurement finds the boundary between two liquids that do not mix, such as oil floating on water. A DP transmitter with both taps flooded sees a pressure that rises as the heavier liquid takes up more of the column between the taps.",
    intro=["In separators, desalters, decanters and settling tanks the useful number is often not the total level but the height of the boundary between a light liquid and a heavy liquid. That boundary is called the interface, and keeping it in the right band stops oil going out with the water or water going out with the oil.",
           "The most common method uses a differential pressure transmitter with two taps that always stay covered by liquid. Because both liquids fill the column between the taps, the measured pressure difference depends only on how much of that column is heavy liquid.",
           "The method is simple and robust, but the calibrated span equals the density difference times the tap spacing, so it can be very small. Good interface measurement therefore needs stable densities, clean taps and a transmitter that can handle a low span accurately."],
    sliders=[("hi", "Interface height above lower tap", 0, 2, 0.8, 0.05, 2, "m"), ("sl", "Light liquid (oil) specific gravity", 0.6, 0.95, 0.85, 0.01, 2, ""), ("sh", "Heavy liquid (water) specific gravity", 1.0, 1.3, 1.0, 0.01, 2, "")],
    outs=[("dp", "Differential pressure across 2 m tap spacing"), ("rng", "Calibrated range (LRV to URV)"), ("pct", "Interface level"), ("ma", "Transmitter output")],
    legend=["Upper tap, always flooded with oil", "Light liquid layer (oil)", "Interface between oil and water", "Heavy liquid layer (water)", "Lower tap", "DP transmitter with 4 to 20 mA output"],
    steps=["The vessel is kept full above the upper tap, so the column between the two taps is always completely filled with liquid.",
           "The lower tap feels the weight of the water below the interface plus the oil above it; the upper tap feels only the liquid above the upper tap.",
           "The DP transmitter subtracts the two pressures, which leaves only the weight of the liquid column between the taps.",
           "When the interface rises, heavier water replaces lighter oil in that column and the differential pressure increases in a straight line.",
           "The transmitter is ranged with LRV equal to a column full of oil and URV equal to a column full of water, so its 4 to 20 mA output reads the interface directly."],
    formula=["ΔP = ρw × g × h + ρo × g × (H − h), with H the tap spacing and h the interface height",
             "LRV = SGo × H and URV = SGw × H (in mm water column), span = (SGw − SGo) × H",
             "Interface % = (ΔP − LRV) ÷ span × 100 and output = 4 + 16 × Interface % ÷ 100 mA",
             "Example: H = 2000 mm, h = 800 mm, SGo = 0.85, SGw = 1.00 gives ΔP = 800 + 1020 = 1820 mmH2O",
             "LRV = 1700 mmH2O, span = 300 mmH2O, interface = 120 ÷ 300 = 40 %, output = 10.40 mA"],
    parts=[("DP transmitter", "Measures the pressure difference between the two taps and scales it to 4 to 20 mA"), ("Upper and lower process taps", "Connection points whose vertical spacing sets the measuring range"),
           ("Isolation and equalising valves", "Manifold used to isolate, zero check and vent the transmitter"), ("Remote diaphragm seals (optional)", "Keep sticky or hot liquids out of the impulse lines; capillary fill fluid must be included in the calibration"),
           ("Vessel nozzles or bridle", "Bring both liquids to the taps without blockage from sludge or emulsion")],
    uses=[("Three phase separators", "Keeps the oil and water interface in the right band so each outlet carries the right liquid."), ("Crude desalters", "Controls the water layer height so wash water does not carry over with the crude."),
          ("Solvent extraction and decanters", "Tracks the boundary between the organic and aqueous phases in chemical plants."), ("Oily water and settling tanks", "Tells the operator when to draw off the separated water or the floating oil.")],
    pros=["Simple, well understood measurement using a standard DP transmitter", "No moving parts inside the vessel", "Easy to check by isolating and comparing with a calculated ΔP"],
    cons=["Span is small when the two densities are close, so small density changes cause large errors", "Both taps must stay flooded; a falling total level gives a false interface reading", "Emulsion layers and sludge can plug taps and blur the interface"],
    tips=["Always confirm the vessel is liquid full above the upper tap before trusting the interface reading.", "Recalculate LRV and URV whenever the process density changes, for example a new crude or a different water salinity.",
          "Mount the transmitter below the lower tap with self draining impulse lines filled with the heavy liquid so gas cannot collect.", "Check the reading against the sight glass or sample cocks after start up; an emulsion band shows up as a slow drifting value."],
    faq=[("Why must both taps stay covered?", "The method assumes the column between the taps is full of liquid. If the top tap is uncovered, gas replaces oil and the transmitter reads a falsely high interface."),
         ("What is the minimum density difference for DP interface measurement?", "There is no fixed rule, but the span is (SGw − SGo) × H. With a small difference you need a larger tap spacing or a transmitter that is accurate at very low span."),
         ("Can a guided wave radar measure interface?", "Yes. It sees a reflection from the top surface and a second one from the interface, which works well when the upper liquid has a low dielectric constant and the layer is clear."),
         ("How do I zero an interface transmitter?", "With the column full of oil only the output should read 4 mA, and with water only it should read 20 mA. In the field it is often easier to calculate the expected ΔP and check with a hand pump.")],
    cal=[("level/interface-level-calculator", "Interface Level Calculator"), ("level/dp-level-transmitter-calculator", "DP Level Transmitter Calculator")],
    glo=[("interface-level", "Interface Level"), ("dp-level-measurement", "DP Level Measurement")],
    cmp=[("displacer-vs-guided-wave-radar", "Displacer vs Guided Wave Radar")],
    tool=[("tools/practice-tests/level-measurement-quiz", "Level Measurement Quiz")],
    blog=("interface-level-measurement", "Interface level measurement"))

SCENE = r"""
var HT=2,YT=60,YB=300,drops=[],dt0=0,bars=[];
for(var i=0;i<14;i++)drops.push({x:120+Math.random()*180,y:YT+Math.random()*(YB-YT),k:Math.random()<0.5?0:1});
function dp(){return 1000*(P.hi*P.sh+(HT-P.hi)*P.sl);}
function lrv(){return 1000*HT*P.sl;}
function urv(){return 1000*HT*P.sh;}
function pc(){return (dp()-lrv())/(urv()-lrv())*100;}
function upd(){o('dp',m(dp(),0)+' mmH2O ('+m(dp()*0.0980665,1)+' mbar)');o('rng',m(lrv(),0)+' to '+m(urv(),0)+' mmH2O, span '+m(urv()-lrv(),0));o('pct',m(pc(),1)+' %');o('ma',m(4+0.16*pc(),2)+' mA');}
function step(dt){var yi=YB-P.hi/HT*(YB-YT);drops.forEach(function(d){if(d.k==0){d.y-=24*dt;if(d.y<YT+8||d.y>yi+30){d.y=Math.max(yi-2,YT+20)+Math.random()*30;if(d.y>YB-6)d.y=YB-6;d.x=120+Math.random()*180;}}else{d.y+=20*dt;if(d.y>YB-6||d.y<yi-30){d.y=Math.min(yi+2,YB-20)-Math.random()*30;if(d.y<YT+6)d.y=YT+6;d.x=120+Math.random()*180;}}});}
function draw(){var yi=YB-P.hi/HT*(YB-YT),x1=110,x2=310;
L('Droplet movement exaggerated; vessel kept liquid full',20,22,11,'#5b6576','left');
rc(x1-4,YT-24,x2-x1+8,YB-YT+40,'#f1f5f9','#475569',10);
wave(x1,x2,YT-14,YB,'rgba(250,204,21,0.55)');
wave(x1,x2,yi,YB,'rgba(96,165,250,0.85)',1.3);
drops.forEach(function(d){if(d.k==0){if(d.y<yi+28)ci(d.x,d.y,3,'rgba(202,138,4,0.9)');}else{if(d.y>yi-28)ci(d.x,d.y,3,'rgba(30,64,175,0.8)');}});
L('Oil  SG '+m(P.sl,2),x1+10,YT+12,11,'#713f12','left',1);L('Water  SG '+m(P.sh,2),x1+10,YB-12,11,'#1e3a8a','left',1);
// taps
rc(x2+4,YT-6,40,12,'#94a3b8');rc(x2+4,YB-6,40,12,'#94a3b8');rc(x2+6,(YT+YB)/2-9,52,18,'#fff');L('H = 2 m',x2+32,(YT+YB)/2,11,'#1a2333','center',1);ar(x2+24,(YT+YB)/2-12,x2+24,YT+10,'#334155',1.2);ar(x2+24,(YT+YB)/2+12,x2+24,YB-10,'#334155',1.2);
// impulse lines to DP
var tx=420,ty=180;ln(x2+44,YT,tx-40,YT,'#64748b',4);ln(tx-40,YT,tx-40,ty-20,'#64748b',4);ln(x2+44,YB,tx-40,YB,'#64748b',4);ln(tx-40,YB,tx-40,ty+20,'#64748b',4);
L('L',tx-52,ty-28,11,'#1a2333','center',1);L('H',tx-52,ty+28,11,'#1a2333','center',1);
rc(tx-40,ty-22,80,44,'#1a2333',null,8);var defl=(pc()/100-0.5)*6;ln(tx,ty-16,tx+defl,ty+16,'#fbbf24',3);L('DP',tx+22,ty,12,'#fff','center',1);
// h dimension
ln(x1-18,YB,x1-18,yi,'#1a2333',1);ar(x1-18,YB-2,x1-18,yi+2,'#1a2333',1.2);L('h',x1-28,(YB+yi)/2,13,'#1a2333','center',1);
// output signal travelling
var mA=4+0.16*pc();ln(tx+40,ty,520,ty,'#16a34a',2);for(var k=0;k<4;k++){var u=(T*0.8+k/4)%1;ci(tx+40+u*80,ty,3,'#16a34a');}
rc(520,70,90,230,'#f8fafc','#94a3b8',8);L('Output',565,84,11,'#5b6576','center',1);rc(534,100,28,170,'#e2e8f0',null,4);var bh=170*clamp(pc()/100,0,1);rc(534,270-bh,28,bh,'#16a34a',null,4);
L('20 mA',568,104,11,'#5b6576','left');L('4 mA',568,266,11,'#5b6576','left');L(m(mA,2)+' mA',565,288,12,'#1a2333','center',1);
L('Interface '+m(pc(),1)+' %',210,345,12,'#1a2333','center',1);L('ΔP '+m(dp(),0)+' mmH2O',455,240,12,'#1a2333','center',1);
mk(1,x2+60,YT-18);mk(2,x2-52,(YT-14+yi)/2);mk(3,x2-18,yi);mk(4,x2-52,(yi+YB)/2);mk(5,x2+60,YB+18);mk(6,tx+30,ty-36);}
"""
