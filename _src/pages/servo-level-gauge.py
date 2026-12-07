PAGE = dict(
    slug="servo-level-gauge", grp="Level", name="Servo Level Gauge", kw="How a Servo Level Gauge Works",
    title="How a Servo Level Gauge Works: Animated Diagram and Formula",
    desc="How a servo level gauge works, animated: a servo motor winds a wire drum so a displacer stays partly immersed, and the wire length gives tank level.",
    h1="How a Servo Level Gauge Works",
    hero="Change the tank level and the liquid density. Watch the servo drum turn to keep the displacer just touching the surface, and see how the immersion depth and buoyancy change with density.",
    quick="A servo level gauge hangs a small displacer from a thin wire wound on a measuring drum. A servo motor turns the drum until the weighed wire tension equals a set value, which happens when the displacer is partly immersed, and the drum rotation then gives the liquid level.",
    intro=["Servo gauges are used on large storage tanks for crude, products and chemicals where level must be read to the millimetre for inventory. The principle is a balance of forces, so the reading does not depend on the dielectric or vapour above the liquid.",
           "The displacer hangs on a wire from a grooved drum. A force transducer weighs the wire tension, and a servo motor raises or lowers the displacer until the apparent weight equals the set point, so it always rests at the same small immersion in the surface.",
           "The drum turns a known length of wire per revolution, so counting the rotation gives the displacer position and from that the level. Automatic tank gauging with servo and other gauges is covered by API MPMS Chapter 3.1B."],
    sliders=[("lv", "Liquid level in the tank", 0.5, 19.5, 12.5, 0.1, 1, "m"), ("rho", "Liquid density", 500, 1100, 800, 10, 0, "kg/m³")],
    outs=[("imm", "Displacer immersion at balance"), ("b", "Buoyancy on the displacer"), ("wire", "Wire paid out from the 20 m reference"), ("turn", "Drum turns from the reference")],
    legend=["Servo gauge head on the tank roof", "Measuring drum with wire", "Servo motor driving the drum", "Force transducer weighing the wire tension", "Displacer resting partly immersed", "Stilling well guiding the wire", "Forces on the displacer"],
    steps=["The displacer hangs on the measuring wire, and in air the force transducer reads its full weight.",
           "The servo motor unwinds the drum and lowers the displacer until it touches the liquid surface.",
           "As the displacer dips in, buoyancy reduces the wire tension; the motor stops when the tension equals the set point.",
           "If the level rises, tension falls below the set point and the motor winds the wire in; if the level falls, tension rises and the motor lets the wire out.",
           "The processor counts the drum rotation, converts it to wire length and gives level = reference height − wire length + immersion depth."],
    formula=["Balance: W set = m g − ρ g A h, so the immersion depth h = (m g − W set) ÷ (ρ g A)",
             "Level = H ref − wire length + h, and wire length = drum turns × drum circumference",
             "Here the displacer is 90 mm across (A = 0.006362 m²) with a mass of 0.25 kg (m g = 2.4525 N), W set = 1.70 N, H ref = 20 m, drum circumference 300 mm",
             "Example: level 12.5 m, ρ = 800 kg/m³: h = 0.7525 ÷ (800 × 9.81 × 0.006362) = 15.1 mm, buoyancy 0.75 N, wire = 20 − 12.5 + 0.015 = 7.515 m = 25.05 turns",
             "A wrong density entry changes h, so a lighter liquid gives a deeper immersion and a small level error unless the gauge is told the density"],
    parts=[("Displacer", "Small weight, usually a short cylinder, that rests partly immersed in the liquid surface"),
           ("Measuring wire and drum", "Thin wire wound in a grooved drum of known circumference"),
           ("Force transducer", "Weighs the wire tension, which is the apparent weight of the displacer"),
           ("Servo motor and processor", "Drives the drum to hold the tension at the set point and counts its rotation"),
           ("Stilling well", "Vertical pipe that keeps the displacer away from turbulence and roof movement")],
    uses=[("Bulk storage tanks", "Crude oil, products and chemicals in tank farms for inventory."),
          ("Custody transfer", "Tank level for transfers when the gauge is certified for that duty."),
          ("Interface level", "Water bottom or two liquid layers, by lowering the displacer to the interface."),
          ("Density profile", "Some gauges step the displacer down through the liquid to measure density at levels.")],
    pros=["Very fine resolution and repeatability over a tall tank", "Not affected by vapour, foam above the surface or dielectric constant", "Can also measure interface, water bottom and density"],
    cons=["Moving parts: wire, drum and bearings need maintenance", "Displacer can stick or the wire can break in viscous or waxy products", "Needs a stilling well in turbulent tanks and a correct density entry"],
    tips=["Run a gauge test (raise the displacer a set distance and let it return) after maintenance to confirm the servo and wire are free.",
          "Check the reference height against a manual dip with a gauging tape before trusting the level for inventory.",
          "Enter the correct product density; a large density change shifts the immersion depth and the reading.",
          "Inspect the wire and displacer for product build up, and raise the displacer to its stowed position before tank cleaning."],
    faq=[("Why does the displacer not float?", "Its weight is much more than the buoyancy it gets at the balance immersion. The wire carries the rest of the weight, and the servo keeps that tension constant."),
         ("How does a servo gauge measure interface level?", "The displacer is lowered through the upper liquid. When it reaches the denser lower layer the buoyancy rises and the tension drops, which marks the interface."),
         ("Why does liquid density matter in a servo gauge?", "The immersion depth at balance depends on density. The gauge uses the entered density to correct for it; a wrong value gives a small offset."),
         ("Servo gauge or radar gauge?", "Both are used for tank gauging. A servo gauge has moving parts but can also measure interface and density; a radar gauge is non contact with no moving parts.")],
    cal=[("level/tank-strapping-table-calculator", "Tank Strapping Table Calculator"), ("level/tank-ullage-calculator", "Tank Ullage Calculator"), ("level/displacer-level-calculator", "Displacer Level Calculator")],
    glo=[("displacer-level-transmitter", "Displacer Level Transmitter"), ("tank-strapping-table", "Tank Strapping Table"), ("interface-level", "Interface Level")],
    cmp=[("dp-vs-radar-level-measurement", "DP vs Radar Level Measurement")],
    tool=[("tools/practice-tests/level-measurement-quiz", "Level Measurement Quiz")],
    blog=("servo-level-gauge-working-principle", "Servo level gauge working principle"))

SCENE = r"""
var MG=2.4525,WS=1.70,A=Math.PI*0.045*0.045,CIRC=0.3,pos=null,hist=[];
function imm(){return(MG-WS)/(P.rho*9.81*A);}
function upd(){var h=imm(),w=20-(P.lv-h);o('imm',m(h*1000,1)+' mm');o('b',m(MG-WS,2)+' N');o('wire',m(w,3)+' m');o('turn',m(w/CIRC,2));}
function step(dt){var tgt=P.lv-imm();if(pos===null)pos=tgt;var d=tgt-pos;pos+=clamp(d,-0.8*dt,0.8*dt)+0.004*Math.sin(T*2.6)*dt*3;
var tn=WS+0.03*Math.sin(T*2.6)+clamp(-d*4,-0.6,0.6);hist.push([T,tn]);while(hist.length&&T-hist[0][0]>10)hist.shift();}
function draw(){
L('Displacer size and immersion exaggerated',20,22,11,'#5b6576','left');
var tx0=30,tx1=220,ty0=70,ty1=340,sc=(ty1-ty0)/20,ys=ty1-P.lv*sc;
rc(tx0,ty0,tx1-tx0,ty1-ty0,'#f1f5f9','#475569');wave(tx0+2,tx1-2,ys,ty1-1,'#fcd34d');
var wx=150;rc(wx-9,ty0,18,ty1-ty0-6,'rgba(148,163,184,0.25)');ln(wx-9,ty0,wx-9,ty1-6,'#94a3b8',1.5,[5,4]);ln(wx+9,ty0,wx+9,ty1-6,'#94a3b8',1.5,[5,4]);
var yb=ty1-pos*sc;ln(wx,ty0-16,wx,yb-6,'#1a2333',1);rc(wx-6,yb-8,12,8,'#64748b','#1a2333',2);
rc(wx-25,ty0-30,50,26,'#1e63b8','#1a2333',4);L('Gauge',wx,ty0-17,11,'#fff','center',1);
L(m(P.lv,1)+' m',tx0+8,ys-14,12,'#92400e','left',1);L('20 m',tx0+6,ty0+10,11,'#5b6576','left');L('Datum',tx0+4,ty1-10,11,'#5b6576','left');
var hx0=250,hy0=36;rc(hx0,hy0,370,170,'#f8fafc','#cbd5e1',10);L('Gauge head close up',hx0+10,hy0+14,11,'#5b6576','left',1);
var dx=330,dy=112,dr=42,ang=(20-pos)/CIRC*2*Math.PI;ci(dx,dy,dr,'#e2e8f0','#475569',2);for(var k=0;k<6;k++){var a=ang+k*Math.PI/3;ln(dx,dy,dx+dr*0.85*Math.cos(a),dy+dr*0.85*Math.sin(a),'#64748b',2);}ci(dx,dy,dr,null,'#b45309',3);ci(dx,dy,6,'#1a2333');
ln(dx-dr,dy,dx-dr,hy0+170,'#1a2333',1.5);L('wire',dx-dr-6,hy0+150,11,'#1a2333','right');
var mx=430,my=90;rc(mx,my,64,44,'#334155',null,6);L('Servo',mx+32,my+15,11,'#fff','center',1);L('motor',mx+32,my+30,11,'#fff','center',1);
ci(mx-10,my+22,9,null,'#475569',2);for(var k=0;k<6;k++){var a=-ang*4+k*Math.PI/3;ln(mx-10,my+22,mx-10+9*Math.cos(a),my+22+9*Math.sin(a),'#475569',1.5);}ln(dx+dr,dy-6,mx-19,my+20,'#475569',2);
var fx=510,fy=148;rc(fx,fy,96,40,'#0f766e',null,6);L('Force',fx+48,fy+13,11,'#fff','center',1);L('transducer',fx+48,fy+28,11,'#fff','center',1);ln(dx,dy,fx,fy+20,'#0f766e',2,[4,3]);
rc(510,58,96,64,'#1a2333',null,6);L('Level',558,72,11,'#cbd5e1','center');L(m(pos+imm(),3),558,93,14,'#4ade80','center',1);L('m',558,111,11,'#cbd5e1','center');
var cx0=250,cy0=222,cw=210,ch=118;rc(cx0,cy0,cw,ch,'#f8fafc','#cbd5e1',10);L('Displacer at the surface',cx0+10,cy0+14,11,'#5b6576','left',1);
var sy=cy0+76,px=1.3,hd=40*px,hi=imm()*1000*px,dw=64,dx0=cx0+50,dtop=sy+hi-hd+1.5*Math.sin(T*2.6);
wave(cx0+4,cx0+cw-4,sy,cy0+ch-4,'#fcd34d');rc(dx0,dtop,dw,hd,'#94a3b8','#1a2333',6);ln(dx0+dw/2,cy0+24,dx0+dw/2,dtop,'#1a2333',1.5);
ar(dx0+dw+16,sy+18,dx0+dw+16,sy-14,'#16a34a',2.5);L('buoyancy',dx0+dw+22,sy-22,11,'#16a34a','left',1);
ar(dx0+dw/2,dtop+8,dx0+dw/2,dtop+hd-6,'#b91c1c',2.5);L('weight',dx0-6,dtop+hd/2-14,11,'#b91c1c','right',1);ar(dx0+dw/2,dtop-2,dx0+dw/2,cy0+34,'#0f766e',2.5);L('tension',dx0+dw/2-8,cy0+30,11,'#0f766e','right',1);
L('h = '+m(imm()*1000,1)+' mm',cx0+cw-8,cy0+34,12,'#1a2333','right',1);
var bx=476,by=222,bw=144;rc(bx,by,bw,118,'#f8fafc','#cbd5e1',10);L('Forces, N',bx+10,by+14,11,'#5b6576','left',1);
var rows=[['Weight in air',MG,'#b91c1c'],['Buoyancy',MG-WS,'#16a34a'],['Wire tension',hist.length?hist[hist.length-1][1]:WS,'#0f766e']];
rows.forEach(function(r,i){var y=by+34+i*28;L(r[0],bx+10,y,11,'#1a2333','left',1);rc(bx+10,y+8,(bw-50)*clamp(r[1]/2.6,0,1),8,r[2]);L(m(r[1],2),bx+bw-8,y+12,11,'#1a2333','right',1);});
mk(1,wx+40,ty0-17);mk(2,dx+dr+4,dy-dr+4);mk(3,mx+32,my-14);mk(4,fx-14,fy+30);mk(5,wx+24,yb);mk(6,wx-24,ty0+60);mk(7,bx+bw-16,by+14);}
"""
