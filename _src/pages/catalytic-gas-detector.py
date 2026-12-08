PAGE = dict(
    slug="catalytic-gas-detector", grp="Analytical", name="Catalytic Bead Gas Detector", kw="How a Catalytic Bead Gas Detector Works",
    title="How a Catalytic Bead Gas Detector Works: Animated Diagram",
    desc="How a catalytic bead gas detector works, animated: gas burns on a hot bead, the bridge goes out of balance and the output reads % LEL as 4 to 20 mA.",
    h1="How a Catalytic Bead Gas Detector Works",
    hero="Set the gas concentration and the remaining sensor sensitivity. Watch gas molecules pass the flame arrestor and burn on the active bead, the bridge go out of balance and a poisoned sensor read low.",
    quick="A catalytic bead gas detector heats two small beads in a Wheatstone bridge. Flammable gas burns on the catalyst coated active bead, its temperature and resistance rise, and the bridge imbalance is scaled to 0 to 100 % LEL and a 4 to 20 mA signal.",
    intro=["The catalytic bead sensor, also called a pellistor, is the classic point detector for flammable gases such as methane, propane and hydrogen. It measures in % of the lower explosive limit, so 100 % LEL is the smallest mixture with air that can burn.",
           "Inside a flameproof housing two platinum wire coils sit in small ceramic beads. The active bead carries a catalyst that makes gas burn without a flame at its working temperature, while the compensator bead is made inactive and only tracks ambient temperature and humidity.",
           "Both beads form two arms of a Wheatstone bridge. Heat from the burning gas raises the resistance of the active bead only, and the small bridge voltage that results is amplified, linearised and sent to the control system."],
    sliders=[("c", "Gas concentration (methane)", 0, 100, 40, 1, 0, "% LEL"), ("s", "Remaining sensor sensitivity", 20, 100, 100, 1, 0, "%")],
    outs=[("v", "Methane in air (LEL 4.4 % vol)"), ("r", "Detector reading"), ("ma", "Transmitter output"), ("al", "Alarm state (demo set points 20 and 50 % LEL)")],
    legend=["Air sample with flammable gas", "Sintered flame arrestor", "Active bead with catalyst", "Compensator bead", "Wheatstone bridge with fixed resistors", "Bridge output to the amplifier", "Transmitter display and 4 to 20 mA output"],
    steps=["Air and gas diffuse through the sintered metal flame arrestor into the sensor chamber.",
           "The bridge supply heats both beads to their working temperature, several hundred degrees Celsius.",
           "Flammable gas burns on the catalyst of the active bead, releasing heat and raising its temperature and resistance.",
           "The compensator bead sees the same ambient changes but no combustion, so the bridge goes out of balance only because of gas.",
           "The electronics scale the bridge voltage to % LEL, compare it with alarm set points and drive a 4 to 20 mA output."],
    formula=["Output current: I = 4 + 16 × (reading ÷ 100), I in mA and reading in % LEL",
             "Gas by volume: % vol = % LEL × LEL ÷ 100, with LEL of methane = 4.4 % vol in IEC tables (5 % in some older references)",
             "Poisoned sensor: reading ≈ true % LEL × remaining sensitivity ÷ 100, which is why bump tests and calibration matter",
             "The bridge signal is close to linear with concentration from 0 to 100 % LEL",
             "Example: 40 % LEL methane, full sensitivity: 40 × 4.4 ÷ 100 = 1.76 % vol, I = 4 + 16 × 0.40 = 10.4 mA, alarm 1 active"],
    parts=[("Flame arrestor", "Sintered metal disc that lets gas diffuse in but stops a flame inside from escaping"),
           ("Active bead", "Platinum coil in a ceramic bead with a catalyst; burns gas and heats up"),
           ("Compensator bead", "Matched bead without active catalyst that cancels ambient temperature and humidity effects"),
           ("Wheatstone bridge", "Two beads and two fixed resistors; the imbalance voltage is the gas signal"),
           ("Transmitter", "Supplies the bridge, amplifies the signal, sets alarms and gives 4 to 20 mA or HART")],
    uses=[("Process areas", "Fixed point detection of hydrocarbon leaks near pumps, compressors and flanges."),
          ("Hydrogen service", "Battery rooms and hydrogen plants where infrared sensors cannot see hydrogen."),
          ("Portable gas monitors", "LEL channel of multi gas monitors for confined space entry."),
          ("Ventilation interlocks", "Starting extra ventilation or shutting equipment on a gas alarm.")],
    pros=["Responds to almost all flammable gases and vapours, including hydrogen", "Simple, proven and low cost sensor", "Output nearly linear in % LEL and little affected by humidity"],
    cons=["Can be poisoned by silicones, lead compounds and sulphur gases, and then reads low without warning", "Needs oxygen to work; reads low in oxygen deficient air", "Very high concentrations above the range can cool the bead and give a falsely low reading"],
    tips=["Bump test the detector with a known gas regularly; a poisoned bead looks healthy at zero but responds slowly or low.",
          "Calibrate with the target gas or apply the correct cross sensitivity factor; the response differs from gas to gas.",
          "Keep silicone sprays, sealants and greases away from the sensor head; they are a common cause of poisoning.",
          "Mount the head low for gases heavier than air and high for lighter ones such as methane and hydrogen."],
    faq=[("What does 100 % LEL mean?", "It is the lowest concentration of the gas in air that can burn. For methane that is about 4.4 % by volume, so 50 % LEL means about 2.2 % by volume."),
         ("Why are there two beads?", "The compensator bead cancels changes in ambient temperature, humidity and supply voltage. Only the heat from burning gas on the active bead unbalances the bridge."),
         ("What is sensor poisoning?", "Some compounds coat or react with the catalyst so gas no longer burns on it. The sensor then reads lower than the real concentration, which is unsafe."),
         ("Catalytic or infrared, which is better?", "Infrared sensors do not poison and need no oxygen, but cannot see hydrogen. Catalytic sensors see almost all flammable gases but need regular bump tests.")],
    cal=[("analytical/lel-calculator", "LEL Calculator"), ("analytical/span-gas-dilution-calculator", "Span Gas Dilution Calculator"), ("electronics/wheatstone-bridge-calculator", "Wheatstone Bridge Calculator")],
    glo=[("lower-explosive-limit", "Lower Explosive Limit"), ("span-gas", "Span Gas")],
    cmp=[("catalytic-vs-infrared-gas-detector", "Catalytic vs Infrared Gas Detector")],
    tool=[("tools/troubleshooting/gas-detector-fault-finder", "Gas Detector Fault Finder")],
    blog=("gas-analyzers-explained", "Gas analyzers explained"))

SCENE = r"""
var rv=40,mol=[],fl=[];
for(var i=0;i<40;i++)mol.push({x:20+Math.random()*90,y:60+Math.random()*260,vx:0,vy:0,a:Math.random()<0.5});
function rdg(){return P.c*P.s/100;}
function upd(){var r=rdg();o('v',m(P.c*4.4/100,2)+' % vol');o('r',m(r,0)+' % LEL');o('ma',m(4+16*r/100,1)+' mA');o('al',r>=50?'Alarm 2 (high)':r>=20?'Alarm 1 (low)':'Normal');}
function step(dt){rv+=(rdg()-rv)*Math.min(1,dt/1.2);var nG=Math.round(P.c/100*mol.length);
for(var i=0;i<mol.length;i++){var p=mol[i];p.g=i<nG;p.vx+=(Math.random()-0.45)*60*dt;p.vy+=(Math.random()-0.5)*60*dt;p.vx*=0.96;p.vy*=0.96;p.x+=p.vx*dt*2;p.y+=p.vy*dt*2;
if(p.y<70)p.vy=Math.abs(p.vy);if(p.y>310)p.vy=-Math.abs(p.vy);if(p.x<20)p.vx=Math.abs(p.vx);
if(p.x>200){if(p.g&&P.s>0&&Math.random()<P.s/100){fl.push({x:226,y:150+(Math.random()-0.5)*20,t:0});}p.x=20+Math.random()*20;p.y=70+Math.random()*240;p.vx=10;}}
for(var j=fl.length-1;j>=0;j--){fl[j].t+=dt;if(fl[j].t>0.5)fl.splice(j,1);}}
function draw(){var g=0.5+0.5*Math.sin(T*5),r=rv;
L('Gas molecules and bead glow shown larger than real',20,22,11,'#5b6576','left');
L('Air with gas',65,48,12,'#5b6576','center',1);
mol.forEach(function(p){ci(p.x,p.y,3,p.g?'#d9622b':'#94a3b8');});
rc(120,60,10,260,'#64748b');for(var k=0;k<26;k++)ci(125,66+k*10,2,'#cbd5e1');
rc(130,60,150,260,'#f1f5f9','#475569',6);L('Flameproof housing',205,78,11,'#5b6576','center',1);
ln(170,150,214,150,'#334155',1.5);ln(170,250,214,250,'#334155',1.5);ln(170,150,170,250,'#334155',1.5);ln(238,150,280,150,'#334155',1.5);ln(238,250,280,250,'#334155',1.5);
var hot=clamp(r/100,0,1);ci(226,150,15+3*hot*g,'rgba(249,115,22,'+(0.15+0.5*hot)+')');ci(226,150,11,'#1f2937','#f97316',2);L('Active',226,178,11,'#1a2333','center',1);
ci(226,250,11,'#cbd5e1','#64748b',2);L('Compensator',226,278,11,'#1a2333','center',1);
fl.forEach(function(f){var a=1-f.t/0.5;ci(f.x+f.t*10,f.y-f.t*30,3+4*f.t,'rgba(251,191,36,'+a+')');});
var bx=330,by=120,bw=120,bh=160,mx=bx+bw/2,my=by+bh/2;ln(280,150,bx,by,'#334155',1.5);ln(280,250,bx,by+bh,'#334155',1.5);
ln(bx,by,bx+bw,by,'#334155',2);ln(bx,by+bh,bx+bw,by+bh,'#334155',2);ln(bx+bw,by,bx+bw,by+bh,'#334155',2);
rc(bx+bw-10,by+18,20,40,'#e2e8f0','#334155');L('R1',bx+bw-16,by+38,11,'#334155','right',1);rc(bx+bw-10,by+bh-58,20,40,'#e2e8f0','#334155');L('R2',bx+bw-16,by+bh-38,11,'#334155','right',1);
L('Bridge',mx,by-14,12,'#5b6576','center',1);ci(170,my,3,'#334155');ci(bx+bw,my,3,'#334155');
ln(170,my,mx-24,my,'#94a3b8',1.5,[3,3]);ln(mx+24,my,bx+bw,my,'#94a3b8',1.5,[3,3]);ci(mx,my,24,'#fff','#334155',2);
var na=-Math.PI/2+clamp(r/100,0,1)*1.1+0.02*Math.sin(T*9);ln(mx,my+8,mx+20*Math.cos(na),my+8+20*Math.sin(na),'#d9622b',2.5);L('mV',mx,my+16,11,'#5b6576','center');
ln(bx,by,bx-8,by-18,'#16a34a',2);L('+ supply',bx-12,by-24,11,'#16a34a','right',1);
ar(bx+bw,my,500,my,'#334155',2);
rc(500,90,124,180,'#1a2333',null,10);L('Transmitter',562,108,11,'#cbd5e1','center',1);rc(512,122,100,40,'#0f172a');L(m(r,0)+' % LEL',562,142,16,'#22c55e','center',1);
var ma=4+16*clamp(r,0,100)/100;rc(512,176,100,12,'#334155');rc(512,176,100*(ma-4)/16,12,'#38bdf8');L(m(ma,1)+' mA',562,202,12,'#fff','center',1);
var a1=r>=20,a2=r>=50;ci(536,236,8,a1?'rgba(250,204,21,'+(0.5+0.5*g)+')':'#475569');ci(588,236,8,a2?'rgba(239,68,68,'+(0.5+0.5*g)+')':'#475569');L('A1',536,256,11,'#cbd5e1','center',1);L('A2',588,256,11,'#cbd5e1','center',1);
C.setLineDash([5,6]);C.lineDashOffset=-T*25;ln(562,270,562,314,'#38bdf8',2,[5,6]);C.setLineDash([]);C.lineDashOffset=0;L('4 to 20 mA to DCS',562,330,11,'#334155','center',1);
mk(1,40,322);mk(2,108,330);mk(3,254,128);mk(4,254,228);mk(5,bx+20,by+bh-18);mk(6,480,my-16);mk(7,616,82);}
"""
