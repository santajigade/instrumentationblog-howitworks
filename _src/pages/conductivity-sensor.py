PAGE = dict(
    slug="conductivity-sensor", grp="Analytical", name="Conductivity Sensor", kw="How a Conductivity Sensor Works",
    title="How a Conductivity Sensor Works: Cell Constant, Animated Diagram",
    desc="How a conductivity sensor works, animated: an AC voltage drives ions between two electrodes, and the cell constant turns conductance into µS/cm.",
    h1="How a Conductivity Sensor Works",
    hero="Change the solution conductivity at 25 °C, the cell constant and the sample temperature. Watch the ions swing with the AC voltage and see how the analyser turns the cell conductance into a compensated reading.",
    quick="A contacting conductivity sensor applies a small AC voltage across two electrodes in the liquid and measures the current carried by the dissolved ions. The conductance G = I ÷ V is multiplied by the cell constant K = d ÷ A to give conductivity in µS/cm, which is then corrected to 25 °C.",
    intro=["Conductivity tells you how well a liquid carries electric current, which depends on how many ions are dissolved in it and how mobile they are. It is a fast, cheap way to follow dissolved salts, acids and alkalis.",
           "Plants use it to check the purity of boiler feed water and condensate, to track RO and demineraliser performance, and to control cleaning chemical strength and cooling tower blowdown.",
           "The raw reading depends on the electrode geometry and on temperature, because ions move faster in warm water. The cell constant fixes the first and temperature compensation corrects the second."],
    sliders=[("k25", "Conductivity at 25 °C", 10, 5000, 1000, 10, 0, "µS/cm"), ("kc", "Cell constant K", 0.01, 10, 1, 0.01, 2, "cm⁻¹"), ("t", "Sample temperature", 0, 80, 35, 1, 0, "°C")],
    outs=[("kt", "Conductivity at sample temperature, α = 2 % per °C"), ("g", "Cell conductance G = κ ÷ K"), ("r", "Cell resistance R = 1 ÷ G"), ("c", "Reading compensated to 25 °C")],
    legend=["Electrodes with area A", "Electrode gap d", "Ions carrying current in the sample", "AC excitation source and current measurement", "Temperature sensor", "Conductivity analyser"],
    steps=["Two electrodes of known area A are fixed at a known distance d apart, which gives the cell its constant K = d ÷ A.",
           "The analyser applies a small AC voltage, so the electrodes do not polarise and no net electrolysis takes place.",
           "Positive and negative ions in the sample move back and forth with the AC field and carry a current proportional to their number and mobility.",
           "The analyser measures the current, works out the conductance G = I ÷ V and multiplies it by K to get conductivity.",
           "A temperature sensor in the probe lets the analyser correct the reading to the reference temperature of 25 °C."],
    formula=["Conductivity κ = G × K, where G = I ÷ V and K = d ÷ A in cm⁻¹",
             "Linear compensation: κ25 = κT ÷ (1 + α × (T − 25)), with α about 2 % per °C for many salt solutions",
             "Cell resistance R = 1 ÷ G = K ÷ κ, which must stay in the range the analyser measures well",
             "Use a low K such as 0.01 cm⁻¹ for pure water and a high K such as 10 cm⁻¹ for strong solutions",
             "Example: κ25 = 1000 µS/cm at 35 °C: κT = 1000 × (1 + 0.02 × 10) = 1200 µS/cm; with K = 1.00 cm⁻¹, G = 1200 µS and R = 833 Ω; compensated reading 1000 µS/cm"],
    parts=[("Electrodes", "Two or four metal or graphite electrodes with a fixed area and spacing"),
           ("Cell body and insulator", "Holds the electrodes at a fixed geometry so the cell constant stays stable"),
           ("Temperature sensor", "Pt100, Pt1000 or NTC in the probe for automatic temperature compensation"),
           ("AC excitation circuit", "Drives the cell with an alternating voltage and measures the current"),
           ("Analyser or transmitter", "Applies the cell constant and compensation and gives a 4 to 20 mA or digital output")],
    uses=[("Boiler feed water and condensate", "Detecting contamination from cooling water leaks."),
          ("RO and demineraliser plants", "Checking product water quality and when resin needs regeneration."),
          ("Cooling towers", "Controlling blowdown to keep dissolved solids in range."),
          ("Cleaning in place", "Checking acid and caustic strength and detecting rinse water.")],
    pros=["Fast, continuous and inexpensive measurement", "Very sensitive to small amounts of dissolved ions", "Simple probe with no consumables in the contacting type"],
    cons=["Measures all ions together and cannot tell one salt from another", "Strongly temperature dependent, so compensation must be right", "Electrodes can foul, coat or polarise in dirty or strong solutions"],
    tips=["Choose the cell constant for the expected range, because a wrong K puts the cell resistance where the analyser is least accurate.",
          "Enter the cell constant from the certificate and verify it with a standard solution close to the process value.",
          "Mount the probe where it is always full and where air bubbles cannot collect between the electrodes.",
          "For dirty, coating or very conductive liquids consider an inductive (toroidal) sensor, which has no wetted electrodes."],
    faq=[("What is the cell constant?", "It is the ratio of electrode spacing to electrode area, d ÷ A, in cm⁻¹. It converts the measured conductance into conductivity, which is independent of the probe size."),
         ("Why is AC used instead of DC?", "DC would cause polarisation and electrolysis at the electrodes, which builds up a layer and gives a false low reading. A small AC voltage avoids this."),
         ("Why is conductivity corrected to 25 °C?", "Ion mobility rises with temperature by roughly 2 % per °C for many solutions. Referring to 25 °C lets readings at different temperatures be compared."),
         ("Can conductivity give TDS?", "Approximately. TDS is estimated by multiplying conductivity by a factor that depends on the dissolved salts, so it is an estimate, not a direct measurement.")],
    cal=[("analytical/conductivity-temperature-compensation-calculator", "Conductivity Temperature Compensation Calculator"), ("analytical/tds-calculator", "TDS Calculator")],
    glo=[("conductivity", "Conductivity"), ("cell-constant", "Cell Constant"), ("conductivity-temperature-compensation", "Conductivity Temperature Compensation"), ("tds", "TDS")],
    cmp=[],
    tool=[("tools/practice-tests/process-analyser-quiz", "Process Analyser Quiz")],
    blog=("conductivity-sensor-working", "Conductivity sensor working"))

SCENE = r"""
var io=[];for(var i=0;i<90;i++)io.push([Math.random(),Math.random(),Math.random()*6.28,i%2]);
function KT(){return P.k25*(1+0.02*(P.t-25));}
function G(){return KT()/P.kc;}
function upd(){o('kt',m(KT(),0)+' µS/cm');var g=G();o('g',g>=1000?m(g/1000,2)+' mS':m(g,1)+' µS');var r=1e6/g;o('r',r>=1000?m(r/1000,2)+' kΩ':m(r,0)+' Ω');o('c',m(KT()/(1+0.02*(P.t-25)),0)+' µS/cm');}
function step(dt){}
function draw(){var lk=Math.log(KT())/Math.LN10,gap=clamp(70+22*Math.log(P.kc)/Math.LN10,24,100),cx=160,xa=cx-gap/2,xb=cx+gap/2,ph=Math.sin(T*2*Math.PI*0.8),n=Math.round(clamp(8+18*(lk-1),8,90));
var ph2=P.kc<0.1?0:0;var hA=clamp(150-30*Math.log(P.kc)/Math.LN10,90,200),y0=230-hA/2;
L('Ion motion and AC frequency slowed down',20,22,11,'#5b6576','left');
rc(30,60,260,280,'#eef2f7','#64748b',8);wave(36,284,92,334,'rgba(186,230,253,0.55)');
for(var i=0;i<n;i++){var q=io[i],x=xa+6+(gap-12)*q[0]+(q[3]?-1:1)*7*ph*(0.4+0.6*q[1])+3*Math.sin(T*1.3+q[2]),y=y0+6+(hA-12)*q[1]+3*Math.cos(T*1.1+q[2]);
if(q[3]){ci(x,y,4,'#dc2626');L('+',x,y,9,'#fff','center',1);}else{ci(x,y,4,'#2563eb');L('−',x,y,9,'#fff','center',1);}}
var ia=0.35+0.45*Math.abs(ph);rc(xa-8,y0,8,hA,ph>0?'rgba(217,98,43,'+ia+')':'#94a3b8','#334155',2);rc(xb,y0,8,hA,ph<0?'rgba(217,98,43,'+ia+')':'#94a3b8','#334155',2);
ln(xa-4,y0,xa-4,46,'#334155',2);ln(xb+4,y0,xb+4,46,'#334155',2);ln(xa-4,46,xb+4,46,'#334155',2);
ar(xa,346,xb,346,'#1d7a46',1.5);ar(xb,346,xa,346,'#1d7a46',1.5);L('d',cx,334,11,'#1d7a46','center',1);
L('A',xa-20,y0+12,11,'#1d7a46','center',1);
ci(cx,46,14,'#fff','#334155',2);C.strokeStyle='#d9622b';C.lineWidth=2;C.beginPath();for(var k=0;k<=20;k++){var xx=cx-9+18*k/20,yy=46-6*Math.sin(k/20*2*Math.PI+T*5);if(k==0)C.moveTo(xx,yy);else C.lineTo(xx,yy);}C.stroke();
rc(252,110,10,190,'#cbd5e1','#475569',4);L('Pt1000',257,312,11,'#1a2333','center',1);ln(257,110,257,46,'#475569',2);
ln(cx+14,46,330,46,'#334155',2);
rc(330,28,290,118,'#1a2333',null,10);L('Conductivity analyser',344,44,11,'#cbd5e1','left',1);
L(m(KT()/(1+0.02*(P.t-25)),0)+' µS/cm',475,74,20,'#fde68a','center',1);L('at 25 °C   raw '+m(KT(),0)+' µS/cm at '+m(P.t,0)+' °C',475,100,11,'#cbd5e1','center');L('K = '+m(P.kc,2)+' cm⁻¹',475,124,12,'#4ade80','center',1);
var gx0=360,gx1=612,gy0=180,gy1=320;rc(gx0,gy0,gx1-gx0,gy1-gy0,'#f8fafc','#e2e8f0');L('Cell voltage and current (in phase)',gx0,gy0-14,11,'#1a2333','left',1);
var mid=(gy0+gy1)/2,ga=clamp(0.25+0.15*(Math.log(G())/Math.LN10-1),0.15,0.95);ln(gx0,mid,gx1,mid,'#cbd5e1',1);
C.lineWidth=2;C.strokeStyle='#94a3b8';C.beginPath();for(var x=gx0;x<=gx1;x+=3){var yy=mid-50*Math.sin((x-gx0)/40-T*5);if(x==gx0)C.moveTo(x,yy);else C.lineTo(x,yy);}C.stroke();
C.strokeStyle='#d9622b';C.beginPath();for(var x=gx0;x<=gx1;x+=3){var yy=mid-60*ga*Math.sin((x-gx0)/40-T*5);if(x==gx0)C.moveTo(x,yy);else C.lineTo(x,yy);}C.stroke();
L('V',gx1-6,gy0+12,11,'#94a3b8','right',1);L('I',gx1-20,gy0+12,11,'#d9622b','right',1);L('G = '+(G()>=1000?m(G()/1000,2)+' mS':m(G(),1)+' µS'),gx0+6,gy1-10,11,'#1a2333','left',1);
mk(1,xa-22,y0+hA-14);mk(2,cx+28,326);mk(3,cx,y0-14>100?y0-14:y0+hA+16);mk(4,cx-30,46);mk(5,270,140);mk(6,606,44);}
"""
