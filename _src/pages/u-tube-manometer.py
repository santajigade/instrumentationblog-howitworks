PAGE = dict(
    slug="u-tube-manometer", grp="Pressure", name="U Tube Manometer", kw="How a U Tube Manometer Works",
    title="How a U Tube Manometer Works: Animated Diagram and Formula",
    desc="How a U tube manometer works, animated: a pressure difference pushes the liquid down one limb and up the other, and ΔP = ρ × g × h gives the value.",
    h1="How a U Tube Manometer Works",
    hero="Change the pressure difference and the density of the manometer liquid. Watch the liquid swing and settle, and read the height difference h on the scale.",
    quick="A U tube manometer is a glass or plastic tube bent into a U and partly filled with a liquid. A pressure difference between the two limbs pushes the liquid down on the high side and up on the low side until the weight of the column difference balances it, so ΔP = ρ × g × h.",
    intro=["The U tube manometer is the simplest pressure instrument and needs no calibration other than a correct scale and a known liquid density. It is still used in workshops and laboratories as a reference for low pressures and draft.",
           "One limb is connected to the high pressure point and the other to the low pressure point or left open to atmosphere. The liquid moves until the extra height of liquid on the low side exactly balances the pressure difference.",
           "Water gives a large, easy to read movement for small pressures, while a dense liquid such as mercury keeps the tube short for higher pressures. The same formula works for both; only the density changes."],
    sliders=[("dp", "Pressure difference P1 − P2", -10, 10, 5, 0.1, 1, "kPa"), ("rho", "Manometer liquid density", 700, 13600, 998, 1, 0, "kg/m³")],
    outs=[("h", "Column difference h"), ("lb", "Movement of each limb (equal bore)"), ("wc", "Same pressure in mm water column"), ("sd", "Which side is higher")],
    legend=["High pressure connection P1", "Low pressure connection P2 or atmosphere", "Glass U tube", "Manometer liquid", "Height difference h read on the scale", "Zero line with no pressure applied"],
    steps=["With both limbs at the same pressure, the liquid stands at the same level in both limbs; set the scale zero at this level.",
           "Connect the high pressure point to one limb and the low pressure point to the other.",
           "The pressure difference pushes the liquid down on the high side and up on the low side.",
           "The liquid swings and settles when the weight of the extra column, ρ × g × h, equals the pressure difference.",
           "Read both levels and add the two movements from zero to get h, then work out ΔP from the formula."],
    formula=["ΔP = P1 − P2 = ρ × g × h, with ρ in kg/m³, g = 9.81 m/s² and h in m, giving ΔP in Pa",
             "h = ΔP ÷ (ρ × g); with equal bore limbs each level moves h ÷ 2",
             "With a process liquid of density ρf above the manometer liquid: ΔP = (ρ − ρf) × g × h",
             "1 mm water column = 9.80665 Pa (conventional value)",
             "Example: 5 kPa with water at 998 kg/m³: h = 5000 ÷ (998 × 9.81) = 0.5107 m = 510.7 mm, each limb moves 255.3 mm, and 5 kPa = 509.9 mm water column"],
    parts=[("U tube", "Transparent glass or plastic tube of uniform bore bent into a U shape"),
           ("Manometer liquid", "Water, coloured oil or mercury of known density, chosen for the pressure range"),
           ("Scale", "Graduated scale in mm or in pressure units, with a sliding or adjustable zero"),
           ("Connections and valves", "Tubing to the high and low pressure points, often with isolating and equalising valves"),
           ("Frame and level", "Board that holds the tube vertical; a spirit level checks it")],
    uses=[("Low pressure reference", "Checking draft gauges, low range transmitters and pressure switches."),
          ("Duct and furnace draft", "Measuring small pressure differences in air ducts and boiler furnaces."),
          ("Filter differential pressure", "Showing the pressure drop across air filters in HVAC and clean rooms."),
          ("Teaching and laboratories", "Demonstrating hydrostatic pressure and checking flow element readings.")],
    pros=["Simple, cheap and needs no power", "Accuracy depends only on density, gravity and the scale", "Easy to understand and check visually"],
    cons=["Only suits low pressures, or the tube becomes very long", "Liquid can be blown out on overpressure", "Reading depends on temperature, meniscus and tube being vertical"],
    tips=["Keep the tube vertical with a spirit level; a tilted tube reads more than the true h.",
          "Read water at the bottom of the curved surface and mercury at the top, with your eye level with the surface.",
          "Open the equalising valve first and close it last so a sudden pressure does not blow the liquid out.",
          "Use the liquid density at the working temperature; mercury is toxic and is now avoided in most plants."],
    faq=[("Why do we add the movement of both limbs?", "The pressure balances the full height difference between the two surfaces. One limb falls and the other rises, so h is the sum of both movements."),
         ("Does the tube diameter matter?", "No, the height difference does not depend on diameter as long as both limbs have the same bore. Very narrow tubes add capillary error, so tubes are not made too thin."),
         ("What is mm water column?", "It is the pressure that a column of water of that height produces. One mm water column is about 9.81 Pa, so it suits very low pressures."),
         ("Why is mercury used for higher pressures?", "Mercury is about 13.6 times denser than water, so the same pressure gives a column about 13.6 times shorter and the tube stays a practical length.")],
    cal=[("pressure/manometer-calculator", "Manometer Calculator"), ("pressure/hydrostatic-pressure-calculator", "Hydrostatic Pressure Calculator")],
    glo=[("manometer", "Manometer"), ("differential-pressure", "Differential Pressure"), ("pressure-head", "Pressure Head")],
    cmp=[],
    tool=[("tools/practice-tests/pressure-measurement-quiz", "Pressure Measurement Quiz")],
    blog=("u-tube-manometer-working-formula", "U tube manometer working and formula"))

SCENE = r"""
var X=0,Vx=0,SC=[50,100,200,500,1000,2000],PX=95;
function hmm(){return P.dp*1000/(P.rho*9.81)*1000;}
function sc(){var a=Math.abs(hmm())/2;for(var i=0;i<SC.length;i++)if(SC[i]>=a*1.05)return SC[i];return 2000;}
function upd(){var h=hmm();o('h',m(h,1)+' mm');o('lb',m(Math.abs(h)/2,1)+' mm each');o('wc',m(P.dp*1000/9.80665,1)+' mm H₂O');o('sd',P.dp>0?'P1 higher: left level falls':P.dp<0?'P2 higher: right level falls':'Equal: levels match');}
function step(dt){var tgt=hmm()/2/sc()*PX,w=3.2,z=0.12;var a=-w*w*(X-tgt)-2*z*w*Vx;Vx+=a*dt;X+=Vx*dt;}
function tube(){C.beginPath();C.moveTo(210,62);C.lineTo(210,270);C.arc(280,270,70,Math.PI,0,true);C.lineTo(350,62);C.stroke();}
function draw(){var y0=170,yl=y0+X,yr=y0-X,s=sc(),col=P.rho>10000?'#94a3b8':P.rho<900?'#f59e0b':'#3b82f6',g=0.5+0.5*Math.sin(T*4);
L('Scale changes automatically to fit h',20,22,11,'#5b6576','left');
rc(30,42,110,60,'#fee2e2','#b91c1c',8);L('P1',85,62,13,'#b91c1c','center',1);L(m(Math.max(P.dp,0),1)+' kPa above P2',85,84,11,'#1a2333','center');
rc(430,42,170,60,'#e0f2fe','#0369a1',8);L('P2',515,62,13,'#0369a1','center',1);L('Low side or atmosphere',515,84,11,'#1a2333','center');
ln(140,46,210,46,'#64748b',6);ln(210,46,210,62,'#64748b',6);ln(350,46,350,62,'#64748b',6);ln(350,46,430,46,'#64748b',6);
C.lineDashOffset=-T*25*(P.dp>=0?1:-1);ln(140,46,208,46,'#ef4444',2,[4,6]);C.lineDashOffset=T*25*(P.dp>=0?1:-1);ln(352,46,430,46,'#0ea5e9',2,[4,6]);C.lineDashOffset=0;
C.lineCap='butt';C.strokeStyle='#64748b';C.lineWidth=26;tube();C.strokeStyle='#f8fafc';C.lineWidth=20;tube();
C.strokeStyle=col;C.lineWidth=20;C.beginPath();C.moveTo(210,yl);C.lineTo(210,270);C.arc(280,270,70,Math.PI,0,true);C.lineTo(350,yr);C.stroke();
var rip=1.5*Math.sin(T*6);ln(200,yl+rip,220,yl-rip,'#1e3a8a',2);ln(340,yr-rip,360,yr+rip,'#1e3a8a',2);
for(var k=-4;k<=4;k++){var yy=y0+k*PX/4;ln(272,yy,288,yy,'#334155',k%2?1:2);if(k%2==0)L(m(-k*s/4,0),262,yy,11,'#334155','right');}ln(280,y0-PX-6,280,y0+PX+6,'#334155',1.5);L('mm',280,y0-PX-16,11,'#5b6576','center',1);
ln(192,y0,366,y0,'#16a34a',1.5,[6,4]);L('zero',188,y0,11,'#16a34a','right',1);
var xa=392;ln(358,yl,xa+6,yl,'#d9622b',1,[3,3]);ln(358,yr,xa+6,yr,'#d9622b',1,[3,3]);if(Math.abs(yl-yr)>14){ar(xa,y0,xa,yl,'#d9622b',2);ar(xa,y0,xa,yr,'#d9622b',2);}
L('h = '+m(Math.abs(hmm()),1)+' mm',xa+10,y0+(P.dp>=0?-16:16),12,'#d9622b','left',1);
rc(440,204,180,110,'#1a2333',null,10);L('ΔP = ρ × g × h',530,224,12,'#cbd5e1','center',1);L(m(P.dp,1)+' kPa',530,252,18,'#22c55e','center',1);L('ρ = '+m(P.rho,0)+' kg/m³',530,278,11,'#cbd5e1','center');L(P.rho>10000?'mercury range':P.rho<900?'light oil range':'water range',530,298,11,'#cbd5e1','center');ci(610,214,4,'rgba(34,197,94,'+(0.4+0.6*g)+')');
mk(1,85,118);mk(2,610,118);mk(3,178,240);mk(4,320,320);mk(5,xa+20,y0+(P.dp>=0?-40:40));mk(6,150,y0);}
"""
