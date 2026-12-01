PAGE = dict(
    slug="magnetic-level-gauge", grp="Level", name="Magnetic Level Gauge", kw="How a Magnetic Level Gauge Works",
    title="How a Magnetic Level Gauge Works: Animated Diagram and Formula",
    desc="How a magnetic level gauge works, animated: a float magnet in a side chamber flips red and white flags. See how liquid density shifts the reading.",
    h1="How a Magnetic Level Gauge Works",
    hero="Raise or lower the tank level and watch the float carry its magnet up the chamber while the flags flip colour. Then change the liquid density and see how far the float sinks or rises from its design position.",
    quick="A magnetic level gauge has a float with a magnet inside a chamber mounted on the side of the tank. The float follows the liquid surface, and its magnet flips small two colour flags in a rail outside the chamber, so the level shows as a red column without any glass in contact with the process.",
    intro=["A sight glass shows the liquid directly, but the glass is a weak point at high pressure, high temperature or with toxic fluids. The magnetic level gauge keeps the process inside a closed metal chamber and shows the level through magnetic coupling instead.",
           "The chamber is joined to the tank by a top and a bottom process connection, so the liquid inside stands at the same height as in the tank. A float sized for the liquid density rides on the surface and carries a magnet set at the float's normal immersion depth.",
           "Outside the chamber a rail of small flags or rollers, each with a magnet, turns as the float magnet passes. Flags below the float show red and flags above show white, and switches or a transmitter can be clamped to the same chamber."],
    sliders=[("lv", "Actual liquid level in the tank", 200, 900, 600, 10, 0, "mm"), ("rho", "Liquid density", 600, 1200, 900, 10, 0, "kg/m³")],
    outs=[("ind", "Level shown by the flags"), ("h", "Float immersion depth h = m ÷ (ρ × A)"), ("err", "Reading error (shown minus actual)"), ("pc", "Shown level in percent of 1000 mm range")],
    legend=["Process tank", "Float chamber with top and bottom process connections", "Float with magnet", "Flag rail: red below the float, white above", "Scale, 0 to 1000 mm", "Float immersion and density effect"],
    steps=["The chamber is connected to the tank at the top and bottom, so the liquid inside the chamber stands at the tank level.",
           "A float inside the chamber rides on the liquid surface, sinking to the depth where buoyancy equals its weight.",
           "A magnet in the float is placed at the design immersion depth, so it sits at the liquid surface for the design density.",
           "As the float moves, its magnetic field turns each flag it passes, showing red below the float and white above.",
           "The level is read where the colours meet, against a scale fixed beside the rail; switches and transmitters can sense the same magnet."],
    formula=["Float immersion depth h = m ÷ (ρ × A), where m is float mass and A is float cross section area",
             "Reading error = h design − h actual (shown level minus actual level)",
             "A = π × D² ÷ 4; float here: m = 0.30 kg, D = 50 mm, A = 0.001963 m², design density 1000 kg/m³ gives h = 152.8 mm",
             "Lighter liquid: the float sinks deeper and the gauge reads low; heavier liquid: it reads high",
             "Example: level 600 mm, liquid 900 kg/m³: h = 0.30 ÷ (900 × 0.001963) = 169.8 mm, so the float sits 17.0 mm lower and the flags show 583 mm"],
    parts=[("Chamber", "Non magnetic pipe, usually stainless steel, joined to the tank by side or top and bottom connections"),
           ("Float", "Sealed float with a magnet assembly, sized for the liquid density, pressure and temperature"),
           ("Indicator rail", "Hermetically sealed strip of magnetic flags, rollers or a follower that shows the float position"),
           ("Scale", "Graduated in length, percent or volume and fixed beside the rail"),
           ("Accessories", "Clamp on level switches and a magnetostrictive or reed chain transmitter for a 4 to 20 mA signal")],
    uses=[("Boiler and steam drums", "Local level indication where a glass gauge is unsafe at high pressure and temperature."),
          ("Toxic or flammable liquids", "Level reading with the process fully contained in a welded metal chamber."),
          ("Interface level", "Oil and water interface with a float weighted to sink in the light phase and float on the heavy one."),
          ("Storage and day tanks", "Clear indication readable from a distance, with switches added for pump control.")],
    pros=["No glass in contact with the process, so it suits high pressure, high temperature and hazardous fluids", "Readable from a distance with no power supply", "Switches and transmitters clamp on without opening the process"],
    cons=["Float is sized for one density range, so density changes shift the reading", "Float can stick if the liquid is dirty, viscous or crystallising", "Strong external magnetic fields or nearby steel can disturb the flags"],
    tips=["After installation, pass a magnet down the rail to reset all flags to white, then open the valves slowly so the float rises gently.",
          "Check the float data sheet for the minimum density and pressure rating whenever the service changes.",
          "Fit vent and drain valves on the chamber so it can be flushed if the float sticks.",
          "Keep loose steel, welding cables and magnets away from the rail, as they can flip flags and give a false reading."],
    faq=[("Why do the flags change colour?", "Each flag has a small magnet and is painted two colours. The float magnet turns the flags as it passes, and they stay in their new position until the float passes back."),
         ("Does a magnetic level gauge need power?", "No. The local indication works purely by magnetism. Power is needed only for added switches or a transmitter."),
         ("What happens if the liquid density changes?", "The float sinks deeper in a lighter liquid and rises in a heavier one, so the reading shifts. The error equals the change in float immersion depth."),
         ("Can a magnetic level gauge measure interface level?", "Yes. The float is weighted so it sinks through the lighter liquid and floats on the heavier one, which needs a clear density difference between the two.")],
    cal=[("level/float-buoyancy-calculator", "Float Buoyancy Calculator"), ("level/tank-volume-calculator", "Tank Volume Calculator")],
    glo=[("magnetic-level-gauge", "Magnetic Level Gauge"), ("level-bridle", "Level Bridle"), ("sight-glass", "Sight Glass")],
    cmp=[],
    tool=[("tools/practice-tests/level-measurement-quiz", "Level Measurement Quiz")],
    blog=("magnetic-level-gauge-working-principle", "Magnetic level gauge working principle"))

SCENE = r"""
var MF=0.30,AF=Math.PI*0.05*0.05/4,H0=MF/(1000*AF)*1000,disp=-1;
function hh(){return MF/(P.rho*AF)*1000;}
function shown(){return P.lv-(hh()-H0);}
function yL(v){return 310-v*0.25;}
function upd(){var h=hh(),s=shown();o('ind',m(s,0)+' mm');o('h',m(h,1)+' mm');o('err',m(s-P.lv,1)+' mm'+(s<P.lv?' (reads low)':s>P.lv?' (reads high)':''));o('pc',m(s/10,1)+' %');}
function step(dt){var s=shown();if(disp<0)disp=s;disp+=(s-disp)*Math.min(1,dt*2.5);}
function draw(){var h=hh(),s=shown(),ys=yL(P.lv),bob=1.5*Math.sin(T*2.2);
L('Surface ripple and float bob exaggerated',20,22,11,'#5b6576','left');
rc(40,50,190,270,'#f8fafc','#475569',8);wave(42,228,ys,318,'#93c5fd',0);L('Tank',135,64,12,'#1a2333','center',1);
pipe(230,300,70,6);pipe(230,300,300,6);rc(236,70-14,8,28,'#64748b');rc(286,300-14,8,28,'#64748b');
rc(300,36,40,309,'#e2e8f0','#475569',4);wave(302,338,ys,343,'#93c5fd',1);
var fb=ys+h*0.25+bob,ft=fb-75,my=fb-H0*0.25;
rc(306,ft,28,75,'#cbd5e1','#334155',8);rc(304,my-4,32,8,'#dc2626','#7f1d1d',2);
var g=0.35+0.25*Math.sin(T*5);C.strokeStyle='rgba(220,38,38,'+g+')';C.lineWidth=1.5;for(var k=1;k<=2;k++){C.beginPath();C.ellipse(336,my,8+k*7,6+k*5,0,-Math.PI/2,Math.PI/2);C.stroke();}
var my0=yL(disp);for(var v=0;v<1000;v+=20){var y=yL(v+20),red=v+10<disp,ed=Math.abs(v+10-disp)<14,w=ed?18*Math.abs(Math.cos(T*6)):18;rc(361-w/2,y+0.6,w,4,red?'#dc2626':'#f8fafc',red?'#991b1b':'#94a3b8');}
rc(350,yL(1000)-4,22,258,null,'#475569',4);
for(var v=0;v<=1000;v+=100){var y=yL(v);ln(374,y,v%200?380:384,y,'#334155',1.5);if(v%200==0)L(String(v),388,y,11,'#1a2333','left',v%1000==0?1:0);}L('mm',388,yL(1000)-14,11,'#5b6576','left',1);
ln(342,yL(s),420,yL(s),'#d9622b',1.2,[4,3]);L(m(s,0)+' mm',424,yL(s),11,'#d9622b','left',1);
rc(482,46,148,294,'#f8fafc','#cbd5e1',8);L('Float immersion',556,62,12,'#1a2333','center',1);
var sy=140,bx0=492,bx1=560;C.fillStyle='rgba(147,197,253,0.7)';C.fillRect(bx0,sy,bx1-bx0,108);
C.strokeStyle='#1e3a8a';C.lineWidth=2;C.beginPath();for(var x=bx0;x<=bx1;x+=3){var yy=sy+1.5*Math.sin(x/9+T*3);if(x==bx0)C.moveTo(x,yy);else C.lineTo(x,yy);}C.stroke();
var pb=sy+h*0.4,pt=pb-120,pm=pb-H0*0.4;rc(512,pt,30,120,'#cbd5e1','#334155',6);rc(510,pm-3,34,6,'#dc2626');
ar(574,sy,574,pb,'#1a2333',1.5);ar(574,pb,574,sy,'#1a2333',1.5);L('h',582,(sy+pb)/2,12,'#1a2333','left',1);L('h = '+m(h,1)+' mm',492,262,11,'#1a2333','left',1);
ln(544,pm,574,pm,'#dc2626',1,[3,3]);L('magnet',604,pm+(pm<sy?-10:12),10,'#dc2626','center',1);
L('Float 0.30 kg, Ø 50 mm',492,280,11,'#1a2333','left',1);L('Made for 1000 kg/m³',492,296,11,'#1a2333','left',0);L('Liquid now '+m(P.rho,0)+' kg/m³',492,312,11,'#1e63b8','left',1);
var e=s-P.lv;L(Math.abs(e)<0.05?'No error':('Reads '+m(Math.abs(e),1)+' mm '+(e<0?'low':'high')),492,328,11,e<0?'#b91c1c':'#1d7a46','left',1);
mk(1,60,90);mk(2,265,90);mk(3,295,ft+18);mk(4,361,yL(1000)-18);mk(5,410,yL(500));mk(6,620,62);}
"""
