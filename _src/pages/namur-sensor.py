PAGE = dict(
    slug="namur-sensor", grp="Signals", name="NAMUR Sensor", kw="How a NAMUR Sensor Works",
    title="How a NAMUR Sensor Works: Animated Diagram and Current Bands",
    desc="How a NAMUR sensor works, animated: a metal target damps the oscillator, the loop current falls below 1.2 mA and the amplifier also spots wire breaks.",
    h1="How a NAMUR Sensor Works",
    hero="Move the metal target closer to the sensor face and watch the loop current drop as the oscillator is damped. Then add a wire break or a short circuit and see how the switching amplifier tells a fault apart from a real signal.",
    quick="A NAMUR sensor is a two wire proximity sensor that does not switch a load itself. It changes its own current between about 1 mA and 3 mA from an 8.2 V source with 1 kΩ in series, and an isolated switching amplifier reads that current, giving an on off signal plus line fault detection.",
    intro=["A normal three wire proximity switch has a transistor output that drives the PLC input directly. A NAMUR sensor is simpler: it holds only an oscillator and a demodulator, and it behaves like a resistance that changes when a target comes close.",
           "The interface is fixed by IEC 60947 5 6, which grew out of the older DIN 19234 and the NAMUR recommendation. A current of 1.2 mA or less means one state, 2.1 mA or more means the other, and the band between them is where the amplifier switches.",
           "Because the current never falls to zero in normal service, the amplifier can tell an open wire from a switched off sensor. The low power level also makes NAMUR sensors a natural choice for intrinsically safe circuits in hazardous areas."],
    sliders=[("d", "Distance of metal target from sensor face", 0, 5, 1, 0.1, 1, "mm"), ("flt", "Line fault: 0 none, 1 wire break, 2 short circuit", 0, 2, 0, 1, 0, "")],
    outs=[("i", "Loop current I = U0 ÷ (Ri + Rs)"), ("rs", "Sensor equivalent resistance Rs"), ("st", "Sensor state"), ("out", "Amplifier output")],
    legend=["Metal target", "Sensor face with oscillator coil and field", "Two wire cable to the control room", "Switching amplifier: 8.2 V source and 1 kΩ", "Output contact to the PLC input", "Current bands read by the amplifier"],
    steps=["The switching amplifier applies about 8.2 V through an internal resistance of about 1 kΩ to the two wire sensor.",
           "Inside the sensor an oscillator drives a coil behind the face and sets up a high frequency magnetic field in front of it.",
           "When a metal target enters the field, eddy currents take energy from the oscillator, its amplitude falls and the sensor current drops to 1.2 mA or less.",
           "With no target the oscillator runs freely and the sensor draws 2.1 mA or more, typically around 3 mA.",
           "The amplifier compares the current with its switching point, drives its relay or transistor output, and flags a fault if the current is near zero or far above the normal range."],
    formula=["I = U0 ÷ (Ri + Rs), with U0 ≈ 8.2 V and Ri ≈ 1 kΩ",
             "Damped (target present): I ≤ 1.2 mA; undamped (no target): I ≥ 2.1 mA",
             "Wire break: current close to zero, commonly below about 0.1 mA; short circuit: current well above the normal range, commonly above about 6 mA",
             "Short circuit current ≈ U0 ÷ Ri = 8.2 V ÷ 1 kΩ = 8.2 mA",
             "Example: target at 1 mm, sensor equivalent 7.2 kΩ: I = 8.2 ÷ (1 + 7.2) = 1.00 mA, so the sensor is damped and the output shows target present"],
    parts=[("Oscillator and coil", "Create the high frequency field in front of the sensor face; a metal target damps it"),
           ("Demodulator", "Turns the oscillation amplitude into a change of the current the sensor draws"),
           ("Two wire cable", "Carries both the supply and the signal, often as part of an intrinsically safe circuit"),
           ("Switching amplifier", "Supplies about 8.2 V through 1 kΩ, reads the current and isolates the field side from the control side"),
           ("Output stage", "Relay or transistor output to the PLC, plus a fault output or LED for wire break and short circuit")],
    uses=[("Valve position feedback", "Open and closed limit switches on on off valves and damper drives."),
          ("Hazardous areas", "Proximity sensing in Zone 0, 1 or 2 through intrinsically safe switching amplifiers."),
          ("Speed and rotation monitoring", "Detecting teeth or cams on shafts for underspeed and standstill checks."),
          ("Safety loops", "Inputs to safety functions where an open wire must be detected and not read as a normal state.")],
    pros=["Line fault detection for wire break and short circuit", "Very low power, which suits intrinsic safety", "Simple, robust sensor with a standard interface between makers"],
    cons=["Needs a NAMUR switching amplifier or a PLC input card made for NAMUR", "Low signal current is sensitive to poor terminals and wet junction boxes", "Switching distance falls for non ferrous metals such as aluminium and copper"],
    tips=["Measure the loop current with a meter in series: about 1 mA with the target in front and about 3 mA without it means the sensor is healthy.",
          "Enable line fault detection on the amplifier channel, and fit the end of line resistors if the sensor wiring includes a mechanical contact.",
          "Set the target at well under the rated switching distance so tolerance and temperature drift do not cause chattering.",
          "If the fault LED flickers, check the junction box for moisture and loose terminals before changing the sensor."],
    faq=[("Why does a NAMUR sensor not go to zero current?", "A live zero lets the amplifier tell a real off state from a broken wire. Normal states sit near 1 mA and 3 mA, so a current near zero can only be a fault."),
         ("Can a NAMUR sensor be wired to a normal 24 V PLC input?", "No. It cannot switch a 24 V input and may be damaged by the full voltage. Use a NAMUR switching amplifier or an input card that supplies about 8.2 V through 1 kΩ."),
         ("What do damped and undamped mean?", "Damped means a target is in the field and the oscillator is weakened, giving low current. Undamped means no target, so the oscillator runs freely and the current is higher."),
         ("Can a mechanical switch be used on a NAMUR input?", "Yes, with resistors added at the switch: a series resistor and a parallel resistor make the open and closed states look like normal NAMUR currents, so line faults are still detected.")],
    cal=[("instrumentation-signal/namur-sensor-calculator", "NAMUR Sensor Calculator"), ("instrumentation-signal/namur-ne43-calculator", "NAMUR NE43 Calculator")],
    glo=[("namur-sensor", "NAMUR Sensor"), ("live-zero", "Live Zero")],
    cmp=[],
    tool=[("tools/practice-tests/plc-and-signals-quiz", "PLC and Signals Quiz")],
    blog=("namur-output-sensor", "NAMUR output sensor"))

SCENE = r"""
var U0=8.2,RI=1,stOn=true,pts=[];
function isens(){var d=P.d;return 1.0+2.0*clamp((d-1.4)/1.2,0,1);}
function cur(){if(P.flt==1)return 0;if(P.flt==2)return U0/RI;return isens();}
function upd(){var i=cur(),rs=P.flt==1?'Open circuit':P.flt==2?'About 0 Ω (short)':m(U0/i-RI,2)+' kΩ';o('i',m(i,2)+' mA');o('rs',rs);
var st=P.flt==1?'Wire break detected':P.flt==2?'Short circuit detected':i<=1.2?'Damped, target present':i>=2.1?'Undamped, no target':'In the switching band';o('st',st);
o('out',P.flt?'Fault: output to safe state, fault LED on':(i<1.65?'Target present':'No target'));}
function step(dt){var i=isens();if(i<1.55)stOn=true;else if(i>1.75)stOn=false;}
function dots(path,off,col,sp){var acc=0;for(var k=0;k<path.length-1;k++){var a=path[k],b=path[k+1],l=Math.hypot(b[0]-a[0],b[1]-a[1]);for(var s=((off-acc)%20+20)%20;s<l;s+=20)ci(a[0]+(b[0]-a[0])*s/l,a[1]+(b[1]-a[1])*s/l,2.8,col);acc+=l;}}
function draw(){var i=cur(),ex=P.flt==0&&i<1.65,amp=P.flt==1?0:(isens()-0.9)/2.1;
L('Field and current dots shown slowed down; distances not to scale',20,22,11,'#5b6576','left');
var fx=150,tx=fx-14-P.d*16;
rc(tx-12,70,12,80,'#94a3b8','#334155',2);L('Target',tx-6,160,11,'#1a2333','center',1);L('d = '+m(P.d,1)+' mm',tx-6,174,11,'#d9622b','center',1);
rc(fx,88,90,44,'#cbd5e1','#334155',6);rc(fx,88,10,44,'#fbbf24','#334155',2);for(var k=0;k<4;k++)ln(fx+20+k*14,88,fx+20+k*14,132,'#94a3b8',1);
L('NAMUR sensor',fx+50,78,11,'#1a2333','center',1);
if(P.flt!=1){for(var k=1;k<=3;k++){var r=k*11+4*Math.sin(T*6+k),a=0.15+0.6*amp*(0.6+0.4*Math.sin(T*8-k));C.strokeStyle='rgba(217,98,43,'+clamp(a,0.08,0.9)+')';C.lineWidth=2;C.beginPath();C.arc(fx,110,r,Math.PI*0.62,Math.PI*1.38);C.stroke();}}
var yt=100,yb=120,cx1=fx+90,bx=360;
var bk=P.flt==1,sh=P.flt==2;
ln(cx1,yt,bk?285:bx,yt,'#334155',2.5);if(bk){ln(300,yt,bx,yt,'#334155',2.5);L('open',292,yt-12,11,'#b91c1c','center',1);ci(285,yt,3,'#b91c1c');ci(300,yt,3,'#b91c1c');}
ln(cx1,yb,bx,yb,'#334155',2.5);if(sh){ln(300,yt,300,yb,'#b91c1c',3);L('short',300,yb+14,11,'#b91c1c','center',1);}
L('+',cx1+12,yt-9,12,'#1a2333','center',1);L('2 wire cable',300,140,11,'#5b6576','center',0);
var sp=T*(8+i*10),col=sh?'#dc2626':'#1e63b8';
if(!bk){if(sh){dots([[bx,yt],[300,yt],[300,yb],[bx,yb]],sp,col);}else dots([[bx,yt],[cx1,yt]],sp,col),dots([[cx1,yb],[bx,yb]],sp,col);}
rc(bx,60,170,150,'#eef2f7','#475569',10);L('Switching amplifier',bx+85,74,11,'#1a2333','center',1);
ci(bx+30,140,18,'#ffffff','#334155',2);L('8.2 V',bx+30,140,11,'#1a2333','center',1);ln(bx,yt,bx+30,yt,'#334155',2);ln(bx+30,yt,bx+30,122,'#334155',2);
rc(bx+20,166,20,10,'#ffffff','#334155');ln(bx+30,158,bx+30,166,'#334155',2);ln(bx+30,176,bx+30,190,'#334155',2);ln(bx+30,190,bx+8,190,'#334155',2);ln(bx+8,190,bx+8,yb,'#334155',2);ln(bx+8,yb,bx,yb,'#334155',2);L('1 kΩ',bx+48,171,10,'#1a2333','left',1);
rc(bx+70,92,90,38,'#1a2333',null,6);L(m(i,2)+' mA',bx+115,111,13,'#4ade80','center',1);
var fl=P.flt&&Math.sin(T*10)>0;ci(bx+90,156,7,fl?'#ef4444':'#7f1d1d');L('Fault',bx+102,156,10,'#1a2333','left',1);
ci(bx+90,182,7,ex?'#facc15':'#475569');L('Output',bx+102,182,10,'#1a2333','left',1);
ln(bx+170,120,560,120,'#334155',2);ln(560,120,560,132,'#334155',2);if(ex&&!P.flt)ln(552,132,560,156,'#16a34a',3);else ln(552,134,568,152,'#334155',2.5);ln(560,156,560,170,'#334155',2);
rc(580,104,50,70,'#ffffff','#475569',6);L('PLC',605,128,11,'#1a2333','center',1);L('input',605,144,11,'#1a2333','center',1);ln(560,170,580,170,'#334155',2);ln(560,120,580,120,'#334155',2);
var x0=40,k0=60,y0=280;
rc(x0,y0,0.1*k0+2,16,'#fecaca');rc(x0+0.1*k0+2,y0,1.1*k0-2,16,'#bbf7d0');rc(x0+1.2*k0,y0,0.9*k0,16,'#fde68a');rc(x0+2.1*k0,y0,3.9*k0,16,'#bfdbfe');rc(x0+6*k0,y0,3*k0,16,'#fecaca');
L('Damped ≤ 1.2',x0+0.65*k0,y0+28,11,'#166534','center',1);L('Switch band',x0+1.65*k0,y0+42,11,'#a16207','center',1);L('Undamped ≥ 2.1',x0+4*k0,y0+28,11,'#1e40af','center',1);L('Short circuit > 6',x0+7.5*k0,y0+28,11,'#b91c1c','center',1);L('Break',x0,y0+42,11,'#b91c1c','left',1);
for(var v=0;v<=9;v++){ln(x0+v*k0,y0+16,x0+v*k0,y0+20,'#334155',1.2);L(String(v),x0+v*k0,y0+58,11,'#1a2333','center',0);}L('mA',x0+9*k0+20,y0+58,11,'#5b6576','left',1);

var px=x0+Math.min(i,9)*k0+1.5*Math.sin(T*4);C.fillStyle='#d9622b';C.beginPath();C.moveTo(px,y0-2);C.lineTo(px-7,y0-16);C.lineTo(px+7,y0-16);C.closePath();C.fill();L(m(i,2)+' mA',px,y0-26,11,'#d9622b','center',1);
L('Loop current read by the amplifier',x0,232,11,'#5b6576','left',1);
mk(1,tx-6,56);mk(2,fx+70,150);mk(3,330,86);mk(4,bx+150,196);mk(5,560,94);mk(6,x0+9*k0,y0+8);}
"""
