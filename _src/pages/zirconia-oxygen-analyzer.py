PAGE = dict(
    slug="zirconia-oxygen-analyzer", grp="Analytical", name="Zirconia Oxygen Analyzer", kw="How a Zirconia Oxygen Analyzer Works",
    title="How a Zirconia Oxygen Analyzer Works: Animated Diagram",
    desc="How a zirconia oxygen analyzer works, animated: oxygen ions pass through hot zirconia from reference air to flue gas and the Nernst equation gives the O2.",
    h1="How a Zirconia Oxygen Analyzer Works",
    hero="Change the oxygen in the sample gas and the cell temperature. Watch oxygen ions move through the hot zirconia from the reference air side and see the cell voltage follow the Nernst equation.",
    quick="A zirconia oxygen analyzer uses a ceramic cell that conducts oxygen ions when it is hot. With air on one side and sample gas on the other, the difference in oxygen partial pressure makes a voltage across the cell, and the Nernst equation converts that voltage to percent oxygen.",
    intro=["Zirconia analyzers are the standard way to measure oxygen in boiler and furnace flue gas. The reading tells the operator how much excess air is going into the burner, which affects both efficiency and emissions.",
           "The sensing cell is zirconium dioxide stabilised with yttria, coated on both faces with porous platinum electrodes. Above roughly 600 °C the crystal lattice lets oxygen ions move through it, so the ceramic behaves like a solid electrolyte.",
           "Most analyzers mount the probe directly in the flue duct, called in situ, with a heater that holds the cell at a fixed temperature. Clean, dry reference air flows past the inner side of the cell as the 20.95 % oxygen reference."],
    sliders=[("o2", "Oxygen in the sample gas", 0.5, 20.9, 2, 0.1, 1, "%"), ("t", "Cell temperature", 650, 800, 700, 5, 0, "°C")],
    outs=[("e", "Cell voltage E"), ("s", "Nernst slope, mV per decade of O2"), ("ma", "Output for a 0 to 10 % O2 range"), ("dir", "Ion flow direction")],
    legend=["Sample gas side (flue gas)", "Reference air, 20.95 % O2", "Zirconia electrolyte, yttria stabilised", "Porous platinum electrodes", "Heater holds the cell temperature", "Transmitter measures the cell mV", "Nernst curve: E against O2"],
    steps=["The heater brings the zirconia cell up to its working temperature, where it starts to conduct oxygen ions.",
           "On the reference side, oxygen molecules from the air take up electrons at the platinum electrode and become oxygen ions.",
           "The ions move through the zirconia lattice toward the side with less oxygen, the flue gas side.",
           "At the sample electrode the ions give up their electrons and leave as oxygen gas, so a voltage builds up between the two electrodes.",
           "The transmitter measures that voltage and the cell temperature, and the Nernst equation gives the oxygen percentage in the sample."],
    formula=["Nernst equation: E = (R × T ÷ 4F) × ln(P ref ÷ P sample)",
             "R = 8.314 J/(mol K), F = 96485 C/mol, T in kelvin; 4 electrons move for each O2 molecule",
             "P ref = 20.95 % O2 in air; with equal total pressure on both sides the ratio of percentages can be used",
             "Output = 4 + 16 × O2 ÷ 10 mA for a 0 to 10 % range",
             "Example: 2.0 % O2 at 700 °C = 973.15 K: R T ÷ 4F = 20.96 mV, ln(20.95 ÷ 2.0) = 2.349, E = 49.2 mV; output 4 + 16 × 0.2 = 7.20 mA"],
    parts=[("Zirconia cell", "Yttria stabilised zirconium dioxide disc or tube that conducts oxygen ions when hot"),
           ("Platinum electrodes", "Porous layers on both faces that let gas reach the ceramic and carry the electrons"),
           ("Heater and thermocouple", "Keep the cell at its set temperature and measure it for the Nernst calculation"),
           ("Reference air supply", "Clean instrument air or ambient air at 20.95 % oxygen on the inner side of the cell"),
           ("Probe filter and electronics", "Ceramic filter keeps dust off the cell; electronics compute O2 and give 4 to 20 mA")],
    uses=[("Boiler combustion control", "Trims the air to fuel ratio to keep excess oxygen low and efficiency high."),
          ("Furnaces and fired heaters", "Monitors flue gas oxygen in refinery and process heaters."),
          ("Kilns and incinerators", "Combustion monitoring and emission reporting corrected to a reference O2."),
          ("Heat treatment atmospheres", "Checks protective gas in furnaces where oxygen must be very low.")],
    pros=["Fast response and a wide range from ppm levels to 100 % O2", "In situ probe needs no sample extraction or conditioning", "Logarithmic signal gives good resolution at the low O2 levels used in combustion"],
    cons=["Measures net oxygen; unburnt fuel reacts on the hot platinum and gives a low reading", "Needs a heater, so it uses power and takes time to warm up", "Reference air must be clean and dry, and the cell ages and needs periodic calibration"],
    tips=["Calibrate with two certified test gases, for example a low and a high O2 point, through the probe calibration port.",
          "Check the reference air flow and quality first when the reading drifts; contaminated reference air shifts every reading.",
          "Mount the probe where the flue gas is well mixed and away from air leaks at doors and ports, which read falsely high.",
          "Let a new or restarted probe reach full temperature and stabilise before trusting the reading or running a calibration."],
    faq=[("Why does a zirconia cell need to be hot?", "At room temperature zirconia is an insulator. Above roughly 600 °C oxygen ions can move through its lattice, so the cell can make a measurable voltage."),
         ("What voltage does a zirconia cell give?", "Zero when both sides see the same oxygen, and more as the sample oxygen falls. At 700 °C with 2 % O2 in the sample it is about 49 mV."),
         ("Is the reading wet or dry O2?", "An in situ probe measures the gas as it is, so it gives a wet basis reading. Extractive analyzers that cool and dry the sample give a dry basis reading, which is higher."),
         ("What does the Nernst equation describe?", "It links the cell voltage to the ratio of oxygen partial pressures on the two sides of the cell, scaled by the absolute temperature.")],
    cal=[("analytical/zirconia-oxygen-sensor-calculator", "Zirconia Oxygen Sensor Calculator"), ("analytical/excess-air-calculator", "Excess Air Calculator"), ("analytical/emission-oxygen-correction-calculator", "Emission Oxygen Correction Calculator")],
    glo=[("zirconia-oxygen-sensor", "Zirconia Oxygen Sensor"), ("emission-oxygen-correction", "Emission Oxygen Correction")],
    cmp=[],
    tool=[("tools/practice-tests/process-analyser-quiz", "Process Analyser Quiz")],
    blog=("zirconia-oxygen-analyzer-working-principle", "Zirconia oxygen analyzer working principle"))

SCENE = r"""
var RR=8.314462,FF=96485.33,ions=[],mol=[];for(var i=0;i<16;i++)ions.push([Math.random(),Math.random()]);for(var i=0;i<44;i++)mol.push([Math.random(),Math.random(),Math.random()*6.28]);
function E(o,t){return RR*(t+273.15)/(4*FF)*Math.log(20.95/o)*1000;}
function upd(){o('e',m(E(P.o2,P.t),1)+' mV');o('s',m(RR*(P.t+273.15)/(4*FF)*Math.log(10)*1000,1)+' mV');var ma=4+16*clamp(P.o2/10,0,1);o('ma',m(ma,2)+' mA'+(P.o2>10?' (over range)':''));o('dir',P.o2<20.85?'Reference air to sample':'Almost none, equal O2');}
function step(dt){var f=clamp(Math.log(20.95/P.o2)/3.7,0,1),sp=0.15+0.9*f;ions.forEach(function(a){a[1]-=dt*sp*(f>0.002?1:0);if(a[1]<0){a[1]=1;a[0]=Math.random();}});}
function draw(){var x0=40,x1=360,yt=150,yb=186,g=0.5+0.5*Math.sin(T*6),e=E(P.o2,P.t),ns=Math.max(1,Math.round(44*P.o2/20.95));
L('Ion motion drawn for illustration',20,22,11,'#5b6576','left');
rc(x0,48,x1-x0,yt-52,'#fde8d7','#e4b99a',6);L('Sample: flue gas, '+m(P.o2,1)+' % O2',x0+10,62,12,'#9a3412','left',1);
rc(x0,yb+4,x1-x0,96,'#e0f2fe','#93c5fd',6);L('Reference air, 20.95 % O2',x0+10,yb+86,12,'#1e3a8a','left',1);
function O2(x,y,c){ci(x-3,y,4,c);ci(x+3,y,4,c);}
for(var i=0;i<44;i++){var a=mol[i],mx=x0+14+a[0]*(x1-x0-28)+5*Math.sin(T*2+a[2]),my=yb+18+a[1]*52+4*Math.cos(T*2.5+a[2]);O2(mx,my,'#1e63b8');if(i<ns){var sy=76+a[1]*62+4*Math.cos(T*2.2+a[2]);O2(x0+14+((a[0]+0.37)%1)*(x1-x0-28)+5*Math.sin(T*1.7+a[2]),sy,'#1e63b8');}}
rc(x0,yt,x1-x0,yb-yt,'#fde68a','#a8620a',2);ln(x0,yt,x1,yt,'#334155',4);ln(x0,yb,x1,yb,'#334155',4);
ions.forEach(function(a){var ix=x0+10+a[0]*(x1-x0-20),iy=yt+2+a[1]*(yb-yt-4);ci(ix,iy,3.5,'#dc2626');});
rc(x1-40,(yt+yb)/2-9,32,18,'#fff7d6',null,4);L('O²⁻',x1-24,(yt+yb)/2,11,'#7f1d1d','center',1);
for(var k=0;k<8;k++){var hx=x0+20+k*40;C.strokeStyle='rgba(239,68,68,'+(0.45+0.4*g)+')';C.lineWidth=2;C.beginPath();C.arc(hx,yb+112,6,Math.PI,0);C.stroke();}
L('Heater '+m(P.t,0)+' °C',x1,yb+126,11,'#b91c1c','right',1);
ln(x1,yt,410,yt,'#334155',2);ln(x1,yb,410,yb,'#334155',2);ln(410,yt,410,128,'#334155',2);ln(410,yb,410,214,'#334155',2);
rc(380,128,100,86,'#1a2333',null,8);L('Transmitter',430,142,11,'#cbd5e1','center',1);L(m(e,1)+' mV',430,166,15,'#fbbf24','center',1);L(m(P.o2,1)+' % O2',430,192,13,'#fff','center',1);ci(468,142,4,'rgba(34,197,94,'+(0.4+0.6*g)+')');
L('−',372,yt-8,13,'#1a2333','right',1);L('+',372,yb+12,13,'#1a2333','right',1);
var gx0=520,gx1=622,gy0=70,gy1=300,lo=Math.log(0.5),hi=Math.log(20.95),EM=E(0.5,800),Xo=function(v){return gx0+(Math.log(v)-lo)/(hi-lo)*(gx1-gx0);},Ye=function(v){return gy1-v/EM*(gy1-gy0);};
rc(gx0,gy0,gx1-gx0,gy1-gy0,'#f8fafc','#e2e8f0');C.strokeStyle='#b02a52';C.lineWidth=2;C.beginPath();for(var v=0.5;v<=20.95;v*=1.08){var XX=Xo(v),YY=Ye(E(v,P.t));if(v==0.5)C.moveTo(XX,YY);else C.lineTo(XX,YY);}C.lineTo(Xo(20.95),Ye(0));C.stroke();
L('E, mV',gx0,gy0-12,11,'#b02a52','left',1);L(m(EM,0),gx0-4,gy0+4,11,'#5b6576','right');L('0',gx0-4,gy1,11,'#5b6576','right');L('0.5',gx0,gy1+14,11,'#5b6576','left');L('21 % O2',gx1,gy1+14,11,'#5b6576','right');L('log scale',(gx0+gx1)/2,gy1+28,11,'#5b6576','center');
var px=Xo(P.o2),py=Ye(e);ln(px,py,px,gy1,'#b02a52',1,[3,3]);ci(px,py,5+g,'#b02a52','#fff',2);
mk(1,x1-16,62);mk(2,x1-16,yb+86);mk(3,x0-14,(yt+yb)/2);mk(4,x0+100,yt-12);mk(5,x0-14,yb+108);mk(6,494,140);mk(7,gx1-14,gy0+16);}
"""
