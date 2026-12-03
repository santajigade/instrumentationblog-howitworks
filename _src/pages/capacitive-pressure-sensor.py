PAGE = dict(
    slug="capacitive-pressure-sensor", grp="Pressure", name="Capacitive Pressure Sensor", kw="How a Capacitive Pressure Sensor Works",
    title="How a Capacitive Pressure Sensor Works: Animated Diagram",
    desc="How a capacitive pressure sensor works, animated: pressure moves a sensing diaphragm between two plates, one capacitance rises, the other falls.",
    h1="How a Capacitive Pressure Sensor Works",
    hero="Change the differential pressure, the gap between the diaphragm and the fixed plates, and the plate diameter. Watch the sensing diaphragm move and see the two capacitances split while their ratio stays linear with pressure.",
    quick="A capacitive pressure sensor uses a thin metal diaphragm as the moving plate of a capacitor. Pressure moves the diaphragm closer to one fixed plate and away from the other, so one capacitance rises and the other falls, and the electronics turn the difference into a pressure signal.",
    intro=["Capacitive sensing is the classic principle inside many differential pressure transmitters used for flow, level and pressure in process plants. It measures a tiny movement of a diaphragm without any strain gauge bonded to it.",
           "In the differential cell shown here, process pressure acts on isolating diaphragms on each side and is passed through silicone oil to a central sensing diaphragm. The sensing diaphragm sits between two fixed capacitor plates.",
           "Using two capacitances in a ratio makes the signal linear with diaphragm movement and cancels the fill fluid permittivity and plate area. That is why the method gives good stability and a wide turndown."],
    sliders=[("dp", "Differential pressure", 0, 250, 150, 1, 0, "mbar"), ("d", "Rest gap to each plate", 50, 200, 100, 1, 0, "µm"), ("D", "Plate diameter", 5, 20, 10, 0.5, 1, "mm")],
    outs=[("c0", "Rest capacitance C0 = ε0 × A ÷ d"), ("c", "CL and CH at this pressure"), ("r", "(CL − CH) ÷ (CL + CH) = δ ÷ d"), ("ma", "Output for a 0 to 250 mbar range")],
    legend=["High side isolating diaphragm", "Silicone oil fill", "Sensing diaphragm (moving plate)", "Fixed capacitor plates", "Electronics: capacitance to 4 to 20 mA", "Low side isolating diaphragm"],
    steps=["Process pressure pushes on the isolating diaphragms on the high and low sides of the cell.",
           "Silicone oil behind each isolating diaphragm passes the pressure to the central sensing diaphragm.",
           "The difference in pressure bends the sensing diaphragm toward the low side by a distance δ proportional to the differential pressure.",
           "The gap to the low side plate shrinks and the gap to the high side plate grows, so CL rises and CH falls.",
           "The electronics measure both capacitances, compute the ratio (CL − CH) ÷ (CL + CH), linearise and temperature correct it, and send a 4 to 20 mA or digital signal."],
    formula=["Parallel plate capacitance C = ε0 × εr × A ÷ d, with ε0 = 8.854 pF per m",
             "With the diaphragm moved δ toward the low side: CL = ε0 × εr × A ÷ (d − δ) and CH = ε0 × εr × A ÷ (d + δ)",
             "(CL − CH) ÷ (CL + CH) = δ ÷ d, so the ratio is linear in δ and does not depend on εr or A",
             "Flat plate model with εr = 1 and δ = 25 µm at the full 250 mbar span, for illustration",
             "Example: ΔP 150 mbar, d 100 µm, plate 10 mm: δ = 15 µm, C0 = 6.95 pF, CL = 8.18 pF, CH = 6.05 pF, ratio 0.150, output 4 + 16 × 150 ÷ 250 = 13.60 mA"],
    parts=[("Isolating diaphragms", "Thin corrugated metal diaphragms that touch the process and pass the pressure to the fill oil"),
           ("Fill fluid", "Silicone oil that transmits the pressure and acts as the dielectric between the plates"),
           ("Sensing diaphragm", "Stretched metal diaphragm in the centre of the cell that forms the moving capacitor plate"),
           ("Fixed plates", "Metal coatings on the insulated cell walls on each side of the sensing diaphragm"),
           ("Electronics", "Measures both capacitances, applies linearisation and temperature correction and drives the output")],
    uses=[("Differential pressure flow", "Measuring DP across orifice plates, venturis and other primary elements."),
          ("Level measurement", "DP level on open and closed tanks, including with remote seals."),
          ("Low pressure and draught", "Very low ranges such as furnace draught and filter DP."),
          ("Gauge and absolute pressure", "The same cell with a reference or vacuum on one side.")],
    pros=["High sensitivity to very small diaphragm movement, good for low ranges", "Ratio measurement gives good linearity, stability and wide turndown", "Overpressure is stopped by the diaphragm resting on a fixed wall, so the cell is robust"],
    cons=["Electronics are more complex than for a simple strain gauge bridge", "Cable and stray capacitance must be controlled, so the electronics sit close to the cell", "Oil filled cells can be affected by large temperature changes and by hydrogen permeation in some services"],
    tips=["Zero the transmitter at operating static pressure if the datasheet shows a significant static pressure effect on zero.",
          "Equalise both sides with the manifold before a zero check, and open the equalising valve before the isolation valves when putting it back.",
          "Do not hammer or overpressure one side alone during commissioning; follow the manifold valve sequence.",
          "If a reading drifts after a hot or hydrogen rich process, ask the vendor about a gold plated isolating diaphragm or a different fill fluid."],
    faq=[("Why use two capacitances instead of one?", "The ratio (CL − CH) ÷ (CL + CH) is linear in diaphragm movement and cancels the fill fluid permittivity and the plate area. One capacitance alone is nonlinear because it varies as 1 ÷ gap."),
         ("What is the role of the silicone oil?", "It passes the process pressure from the isolating diaphragms to the sensing diaphragm and also acts as the dielectric between the plates."),
         ("How does a capacitive sensor survive overpressure?", "The sensing diaphragm moves only a small distance before it rests against the fixed wall, which supports it and stops further bending."),
         ("How is it different from a piezoresistive sensor?", "A piezoresistive sensor measures strain in resistors on a silicon diaphragm. A capacitive sensor measures the change in gap between a diaphragm and fixed plates.")],
    cal=[("pressure/pressure-transmitter-turndown-calculator", "Pressure Transmitter Turndown Calculator"), ("pressure/absolute-gauge-vacuum-pressure-calculator", "Absolute, Gauge and Vacuum Pressure Calculator")],
    glo=[("capacitive-pressure-sensor", "Capacitive Pressure Sensor"), ("differential-pressure", "Differential Pressure"), ("piezoresistive-pressure-sensor", "Piezoresistive Pressure Sensor"), ("static-pressure-effect", "Static Pressure Effect")],
    cmp=[("capacitive-vs-piezoresistive-pressure-sensor", "Capacitive vs Piezoresistive Pressure Sensor")],
    tool=[("tools/practice-tests/pressure-measurement-quiz", "Pressure Measurement Quiz")],
    blog=("piezoresistive-vs-capacitive-pressure-sensor", "Piezoresistive vs capacitive pressure sensor"))

SCENE = r"""
var oil=[],ds=-1;for(var i=0;i<70;i++)oil.push([Math.random(),Math.random(),Math.random()*6.28,i%2]);
function A(){return Math.PI*Math.pow(P.D/2000,2);}
function dlt(){return 25*P.dp/250;}
function C0(){return 8.854*A()/(P.d*1e-6);}
function CL(){return 8.854*A()/((P.d-dlt())*1e-6);}function CH(){return 8.854*A()/((P.d+dlt())*1e-6);}
function upd(){o('c0',m(C0(),2)+' pF');o('c','CL '+m(CL(),2)+' pF, CH '+m(CH(),2)+' pF');o('r',m((CL()-CH())/(CL()+CH()),3));o('ma',m(4+16*P.dp/250,2)+' mA');}
function step(dt){var t=dlt()/P.d;if(ds<0)ds=t;ds+=(t-ds)*Math.min(1,dt*4);}
function draw(){var cx=180,cy=190,G=26+0.22*P.d,ph=clamp(28+0.6*P.D*2,40,80),b=G*ds+0.6*Math.sin(T*7),xl=cx-G,xr=cx+G;
L('Gap and diaphragm movement exaggerated',20,22,11,'#5b6576','left');
rc(70,86,220,208,'#cbd5e1','#475569',10);
rc(40,150,30,80,'#e2e8f0');rc(290,150,30,80,'#e2e8f0');
rc(xl,cy-ph,G*2,ph*2,'rgba(253,230,138,0.85)');rc(70,180,xl-70,20,'rgba(253,230,138,0.85)');rc(xr,180,290-xr,20,'rgba(253,230,138,0.85)');
rc(44,154,26,72,'rgba(253,230,138,0.85)');rc(290,154,26,72,'rgba(253,230,138,0.85)');
C.strokeStyle='#475569';C.lineWidth=3;C.beginPath();for(var y=150;y<=230;y+=2){var x=44+3*Math.sin((y-150)/6)+3*P.dp/250*Math.sin((y-150)/80*Math.PI)+0.6*Math.sin(T*6);if(y==150)C.moveTo(x,y);else C.lineTo(x,y);}C.stroke();
C.beginPath();for(var y=150;y<=230;y+=2){var x=316+3*Math.sin((y-150)/6)+1.5*Math.sin(T*6+1);if(y==150)C.moveTo(x,y);else C.lineTo(x,y);}C.stroke();
rc(xl-5,cy-ph,5,ph*2,'#1e63b8');rc(xr,cy-ph,5,ph*2,'#1e63b8');
C.strokeStyle='#1a2333';C.lineWidth=3;C.beginPath();C.moveTo(cx,cy-ph-14);C.quadraticCurveTo(cx+2*b,cy,cx,cy+ph+14);C.stroke();
for(var i=0;i<oil.length;i++){var q=oil[i],sp=T*0.25+q[0],u=(sp%1+1)%1,x,y;if(q[3]){x=48+(cx-G-48)*u;y=184+12*q[1];if(x>xl-10){x=xl+4+(G-8)*q[1];y=cy-ph+8+(ph*2-16)*((u*3)%1);}}else{x=312-(312-xr-10)*u;y=184+12*q[1];if(x<xr+10){x=xr-G+4+(G-8)*q[1];x=Math.max(x,cx+b+6);y=cy-ph+8+(ph*2-16)*((u*3)%1);}}
ci(x+1.5*Math.sin(T*3+q[2]),y,1.8,'rgba(161,98,7,0.7)');}
ar(4,190,36,190,'#dc2626',3);L('High',4,170,12,'#dc2626','left',1);ar(352,190,322,190,'#2563eb',2);L('Low',352,170,12,'#2563eb','right',1);
L('CH',xl-10,cy-ph-12,11,'#1e63b8','right',1);L('CL',xr+10,cy-ph-12,11,'#1e63b8','left',1);
ln(xl-3,cy-ph,xl-3,60,'#334155',1.5);ln(xr+3,cy-ph,xr+3,70,'#334155',1.5);ln(cx,cy-ph-14,cx,80,'#334155',1.5);
ln(xl-3,60,380,60,'#334155',1.5);ln(cx,80,380,80,'#334155',1.5);ln(xr+3,70,380,70,'#334155',1.5);
var cl=CL(),ch=CH();C.setLineDash([4,6]);C.lineDashOffset=-T*30;C.strokeStyle='#f59e0b';C.lineWidth=2;C.beginPath();C.moveTo(xl-3,60);C.lineTo(380,60);C.moveTo(xr+3,70);C.lineTo(380,70);C.stroke();C.setLineDash([]);C.lineDashOffset=0;
rc(380,30,240,110,'#1a2333',null,10);L('Electronics',394,46,11,'#cbd5e1','left',1);
L('CL '+m(cl,2)+' pF',394,70,13,'#93c5fd','left',1);L('CH '+m(ch,2)+' pF',394,92,13,'#93c5fd','left',1);
L(m(P.dp,0)+' mbar',606,70,13,'#fde68a','right',1);L(m(4+16*P.dp/250,2)+' mA',606,92,16,'#4ade80','right',1);L('ratio '+m((cl-ch)/(cl+ch),3),394,120,12,'#cbd5e1','left',1);
var gx0=410,gx1=612,gy0=186,gy1=324,cm=8.854*A()/((P.d-25)*1e-6)*1.08,GX=function(p){return gx0+(gx1-gx0)*p/250;},GY=function(v){return gy1-(gy1-gy0)*v/cm;};
rc(gx0,gy0,gx1-gx0,gy1-gy0,'#f8fafc','#e2e8f0');
function cur(f,col){C.strokeStyle=col;C.lineWidth=2.5;C.beginPath();for(var p=0;p<=250;p+=5){var dd=25*p/250,v=f(dd);if(p==0)C.moveTo(GX(p),GY(v));else C.lineTo(GX(p),GY(v));}C.stroke();}
cur(function(dd){return 8.854*A()/((P.d-dd)*1e-6);},'#d9622b');cur(function(dd){return 8.854*A()/((P.d+dd)*1e-6);},'#1e63b8');
var pr=1+0.25*Math.sin(T*6);ci(GX(P.dp),GY(cl),4.5*pr,'#d9622b');ci(GX(P.dp),GY(ch),4.5*pr,'#1e63b8');
L('CL and CH against ΔP',gx0,gy0-14,11,'#1a2333','left',1);L('CL',gx1-6,GY(8.854*A()/((P.d-25)*1e-6))+12,11,'#d9622b','right',1);L('CH',gx1-6,GY(8.854*A()/((P.d+25)*1e-6))-12,11,'#1e63b8','right',1);
L('0',GX(0),gy1+12,11,'#5b6576','center');L('250 mbar',GX(250),gy1+12,11,'#5b6576','right');L(m(cm,1)+' pF',gx0-4,gy0+6,11,'#5b6576','right');L('0',gx0-4,gy1,11,'#5b6576','right');
mk(1,32,246);mk(2,110,212);mk(3,cx+b+14,cy+ph-8);mk(4,xl-3,cy+ph+16);mk(5,606,124);mk(6,330,246);}
"""
