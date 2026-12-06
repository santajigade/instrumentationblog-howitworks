PAGE = dict(
    slug="diaphragm-seal", grp="Pressure", name="Diaphragm Seal", kw="How a Diaphragm Seal Works",
    title="How a Diaphragm Seal Works: Animated Diagram and Formula",
    desc="How a diaphragm seal works, animated: process pressure flexes a thin diaphragm, fill fluid carries it to the transmitter and the capillary head shifts zero.",
    h1="How a Diaphragm Seal Works",
    hero="Change the process pressure, the height of the transmitter above the seal and the density of the fill fluid. Watch the diaphragm flex, the pressure travel up the capillary and the head of fill fluid shift the transmitter reading.",
    quick="A diaphragm seal keeps the process away from a pressure instrument with a thin flexible metal diaphragm. The space behind the diaphragm, the capillary and the sensor are filled with an incompressible fill fluid, so the process pressure is passed through to the transmitter, plus or minus the head of fill fluid between them.",
    intro=["Some process fluids should never enter an impulse line: they are corrosive, viscous, full of solids, hot, or likely to freeze or crystallise. A diaphragm seal, also called a chemical seal or remote seal, puts a thin metal membrane between the process and the instrument.",
           "The diaphragm is flush or nearly flush with the process connection, so there is no dead pocket for material to build up. Behind it a sealed system of fill fluid passes the pressure to the gauge or transmitter, either directly mounted or through an armoured capillary.",
           "Because the fill fluid has weight, any height difference between seal and transmitter adds or removes a fixed pressure. The fill fluid also expands with temperature, so seal size, fill fluid and capillary length all affect accuracy."],
    sliders=[("p", "Process pressure", 0, 10, 4, 0.1, 1, "bar"), ("h", "Transmitter height above the seal", -2, 5, 3, 0.1, 1, "m"), ("sg", "Fill fluid specific gravity", 0.8, 1.9, 0.93, 0.01, 2, "")],
    outs=[("hd", "Head of fill fluid ρ × g × h"), ("raw", "Pressure at the transmitter before correction"), ("err", "Zero shift as % of a 0 to 10 bar span"), ("ma", "Output after zero correction")],
    legend=["Process pipe", "Flexible metal diaphragm", "Seal housing and flange", "Capillary filled with fill fluid", "Pressure transmitter", "Height h between seal and transmitter", "Pressure balance"],
    steps=["Process pressure pushes on the thin diaphragm at the process connection and flexes it very slightly.",
           "The diaphragm pushes on the fill fluid behind it; because the fluid is nearly incompressible, the pressure passes through it unchanged.",
           "The fill fluid in the capillary carries the pressure to the sensing diaphragm of the transmitter.",
           "If the transmitter is above the seal, the weight of the fill fluid column lowers the pressure it sees; if below, it raises it.",
           "This constant head is removed by a zero adjustment, so the transmitter output again matches the process pressure."],
    formula=["Head of fill fluid: ΔP head = ρ fill × g × h = SG × 1000 × 9.81 × h Pa, with h positive when the transmitter is above the seal",
             "Pressure at the transmitter: P tx = P process − ΔP head",
             "After the zero shift is set at installation, P reading = P tx + ΔP head = P process",
             "Output = 4 + 16 × P process ÷ span mA",
             "Example: 4.0 bar process, transmitter 3.0 m above the seal, SG 0.93: ΔP head = 930 × 9.81 × 3.0 = 27370 Pa = 0.274 bar; the transmitter sees 3.726 bar, a zero shift of 2.74 % of a 10 bar span; after correction it reads 4.00 bar = 10.40 mA"],
    parts=[("Diaphragm", "Thin corrugated metal membrane in a material chosen to resist the process"),
           ("Seal housing", "Flanged, threaded or sanitary body that holds the diaphragm on the process connection"),
           ("Fill fluid", "Silicone oil, halocarbon, glycerine water or other liquid chosen for temperature, process safety and density"),
           ("Capillary", "Small bore tube in an armoured sleeve that links the seal to a remote transmitter"),
           ("Gauge or transmitter", "Measures the pressure passed through the fill fluid")],
    uses=[("Corrosive chemicals", "Acids and caustics where only the diaphragm material touches the process."),
          ("Slurries and viscous liquids", "Pulp, polymers and sludge that would plug an impulse line."),
          ("Hygienic service", "Food, dairy and pharma lines that need a flush, cleanable connection."),
          ("Level by DP", "Two remote seals on a closed tank measure level without wet legs.")],
    pros=["Keeps the process out of the instrument and impulse lines", "Flush diaphragm avoids plugging and dead pockets", "Allows the transmitter to be mounted away from heat and vibration"],
    cons=["Fill fluid head and temperature expansion add zero shifts and errors", "Long capillaries slow the response", "A damaged diaphragm or lost fill fluid ruins the measurement and usually needs a factory repair"],
    tips=["Do the zero adjustment with the transmitter and seal mounted in their final positions, because the head depends on the height difference.",
          "Keep the capillary run short, fasten it well and keep both capillaries of a DP pair at the same temperature.",
          "Never loosen the seal from the transmitter or cut the capillary; the system is filled under vacuum and cannot be refilled on site.",
          "Choose a fill fluid that is safe if it leaks into the process, such as a food grade fluid for hygienic service or an inert fluid for oxygen."],
    faq=[("What is the fill fluid in a diaphragm seal?", "A liquid that fills the space between the seal diaphragm and the transmitter sensor. Silicone oil is common; other fluids are used for very high or low temperatures, oxygen service or food contact."),
         ("Why does a diaphragm seal shift the zero?", "The fill fluid in the capillary has weight. A column of height h adds or removes ρ × g × h of pressure, which is a fixed offset that is trimmed out at installation."),
         ("Does a diaphragm seal reduce accuracy?", "It can, mainly through temperature effects on the fill fluid and a slower response. A larger diaphragm, short capillary and a well chosen fill fluid keep those errors small."),
         ("What is the difference between a direct mount and a remote seal?", "A direct mount seal is fixed straight to the instrument. A remote seal is connected through a capillary so the instrument can be mounted away from the process.")],
    cal=[("pressure/remote-seal-calculator", "Remote Seal Calculator"), ("pressure/transmitter-elevation-correction-calculator", "Transmitter Elevation Correction Calculator"), ("pressure/hydrostatic-pressure-calculator", "Hydrostatic Pressure Calculator")],
    glo=[("diaphragm-seal", "Diaphragm Seal")],
    cmp=[("remote-seal-vs-impulse-lines", "Remote Seal vs Impulse Lines")],
    tool=[("tools/practice-tests/pressure-measurement-quiz", "Pressure Measurement Quiz")],
    blog=("what-is-a-diaphragm-seal", "What is a diaphragm seal"))

SCENE = r"""
var pts=[],SY=262,SX=140,TXX=330,HS=28;for(var i=0;i<60;i++)pts.push([Math.random()*240,Math.random()]);
function hd(){return P.sg*1000*9.81*P.h/1e5;}
function upd(){var d=hd(),raw=P.p-d;o('hd',(d<0?'−':'')+m(Math.abs(d)*1000,1)+' mbar');o('raw',m(raw,3)+' bar');o('err',m(-d/10*100,2)+' %');o('ma',m(P.p,2)+' bar = '+m(4+16*clamp(P.p/10,0,1),2)+' mA');}
function step(dt){for(var i=0;i<pts.length;i++){pts[i][0]+=dt*60;if(pts[i][0]>240)pts[i][0]-=240;}}
function draw(){var g=0.5+0.5*Math.sin(T*5),ty=SY-P.h*HS,d=hd(),raw=P.p-d,bulge=1+P.p*0.7+0.6*Math.sin(T*7);
L('Diaphragm movement exaggerated',20,22,11,'#5b6576','left');
rc(20,282,240,12,'#9aa5b8');rc(20,294,240,40,'#bfa98a');rc(20,334,240,12,'#9aa5b8');C.fillStyle='#7c5e3c';pts.forEach(function(p){ci(20+p[0],298+p[1]*32,2.4,'#7c5e3c');});
ar(30,314,70,314,'#1a2333',2);L('Process',100,314,11,'#3f2a14','center',1);
rc(SX-34,250,68,32,'#64748b','#334155',4);
C.strokeStyle='#1a2333';C.lineWidth=2.5;C.beginPath();C.moveTo(SX-24,282);C.quadraticCurveTo(SX,282-bulge*2,SX+24,282);C.stroke();
rc(SX-22,258,44,22,'rgba(253,224,71,0.8)');
var cx=SX+34,cyc=SY;C.strokeStyle='#475569';C.lineWidth=6;C.beginPath();C.moveTo(cx,cyc);C.lineTo(270,cyc);C.lineTo(270,ty);C.lineTo(TXX-18,ty);C.stroke();
C.strokeStyle='#facc15';C.lineWidth=2.5;C.setLineDash([4,6]);C.lineDashOffset=-T*30;C.beginPath();C.moveTo(cx,cyc);C.lineTo(270,cyc);C.lineTo(270,ty);C.lineTo(TXX-18,ty);C.stroke();C.setLineDash([]);C.lineDashOffset=0;
rc(TXX-18,ty-24,72,48,'#1a2333',null,8);L('PT',TXX+18,ty-10,11,'#cbd5e1','center',1);L(m(raw,2)+' bar',TXX+18,ty+8,12,'#fbbf24','center',1);ci(TXX+46,ty-16,4,'rgba(34,197,94,'+(0.4+0.6*g)+')');
var ax=230;ln(ax-14,SY,ax+14,SY,'#94a3b8',1,[3,3]);ln(ax-14,ty,ax+14,ty,'#94a3b8',1,[3,3]);if(Math.abs(P.h)>0.25){ar(ax,SY,ax,ty+(P.h>0?2:-2),'#1a2333',1.3);}
L('h = '+m(P.h,1)+' m',ax-6,(SY+ty)/2,12,'#1a2333','right',1);
var bx=430,bw=190,by=60;rc(bx,by,bw,262,'#f8fafc','#e2e8f0',8);L('Pressure balance',bx+10,by+16,11,'#5b6576','left',1);
var sc=150/10,base=by+226;function bar(x,v,c,t){var hh=Math.max(0,v)*sc;rc(x,base-hh,34,hh,c);L(t,x+17,base+14,11,'#334155','center',1);L(m(v,2),x+17,base-hh-10,11,'#1a2333','center',1);}
bar(bx+14,P.p,'#1e63b8','Process');bar(bx+78,raw,'#a8620a','At PT');bar(bx+142,P.p,'#16a34a','Reading');
L((d>=0?'− ':'+ ')+m(Math.abs(d),3)+' bar head',bx+bw/2,by+40,12,'#b02a52','center',1);L('zero shift trimmed out',bx+bw/2,by+254,11,'#16a34a','center',1);
mk(1,244,302);mk(2,SX+46,286);mk(3,SX-50,262);mk(4,290,Math.min(cyc,ty)+Math.abs(cyc-ty)/2+(Math.abs(cyc-ty)<30?-20:0));mk(5,TXX+68,ty);mk(6,ax+20,(SY+ty)/2);mk(7,bx+bw-14,by+16);}
"""
