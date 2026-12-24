PAGE = dict(
    slug="laser-level-transmitter", grp="Level", name="Laser Level Transmitter", kw="How a Laser Level Transmitter Works",
    title="How a Laser Level Transmitter Works: Animated Diagram, Formula",
    desc="How a laser level transmitter works, animated: a light pulse travels to the material and back, and the flight time gives distance, level and 4 to 20 mA.",
    h1="How a Laser Level Transmitter Works",
    hero="Change the mounting height and the material level in the silo. Watch the light pulse travel down and back and see how the flight time turns into distance, level and a 4 to 20 mA signal.",
    quick="A laser level transmitter sends a short pulse of light to the material surface and measures the time until the reflection returns. Distance is half the round trip time multiplied by the speed of light, and level is the mounting height minus that distance.",
    intro=["A laser level transmitter is a non contact level sensor that measures with light instead of sound or microwaves. It sits on top of the vessel and aims a narrow beam straight down at the material.",
           "Most designs use pulsed time of flight. The electronics time each pulse from leaving the lens to returning from the surface, and because light is so fast the times are only nanoseconds.",
           "The narrow beam is the main reason to choose laser. It can hit a small spot between internals or down a narrow chute where a wider radar or ultrasonic beam would see the walls."],
    sliders=[("h", "Mounting height above bottom", 5, 40, 20, 0.5, 1, "m"), ("lv", "Material level", 0, 95, 40, 1, 0, "%")],
    outs=[("t", "Round trip time of the pulse"), ("d", "Distance to the surface"), ("l", "Level from the bottom"), ("ma", "Output for 0 to H range")],
    legend=["Laser head with emitter and receiver lens", "Light pulse going down and coming back", "Material surface reflecting the light", "Timing of emitted and received pulse", "Level calculation and 4 to 20 mA output"],
    steps=["The laser diode fires a very short light pulse through the lens toward the surface.",
           "The light hits the material and part of it is scattered back to the receiver lens.",
           "A fast timing circuit measures the round trip time t between the emitted and the received pulse.",
           "The transmitter calculates distance D = c × t ÷ 2 and level L = H − D, averaging many pulses for a stable reading.",
           "Level is scaled to 4 to 20 mA or sent over HART or a fieldbus to the control system."],
    formula=["D = c × t ÷ 2, with c ≈ 299 792 458 m/s", "L = H − D", "Output = 4 + 16 × L ÷ span (mA)",
             "1 cm of distance changes the round trip time by only about 0.067 ns",
             "Example: H = 20 m and level 40 % give L = 8 m and D = 12 m; t = 2 × 12 ÷ 299 792 458 ≈ 80.1 ns and the output is 4 + 16 × 0.4 = 10.40 mA"],
    parts=[("Laser emitter", "Laser diode that sends short light pulses in a narrow beam"),
           ("Receiver", "Lens and photodiode that collect the scattered return light"),
           ("Timing electronics", "Measures nanosecond flight times and averages many pulses"),
           ("Aiming flange", "Lets the beam be pointed at a clear spot away from walls and inlet streams"),
           ("Dust tube or air purge", "Keeps the lens clean in dusty silos")],
    uses=[("Solids silos", "Measures cement, grain, plastic pellets and other powders and granules."),
          ("Narrow chutes and hoppers", "The small spot fits where wide beams hit the walls."),
          ("Vessels with internals", "Can be aimed between ladders, stiffeners and agitator blades."),
          ("Hot material through a window", "The head can measure through a suitable sight glass, away from heat.")],
    pros=["Very narrow beam for tight spaces and internals", "No dielectric constant needed, unlike radar", "Fast response and fine resolution"],
    cons=["Heavy dust, steam, fog or foam can absorb or scatter the light", "Clear liquids may let the beam pass through and give weak echoes", "Lens fouling needs a purge, dust tube or cleaning routine"],
    tips=["Aim the beam away from the fill stream and walls; the reading is only the single spot the beam hits.",
          "On solids the spot sees one point of a sloped heap, so choose a spot that represents the inventory you need.",
          "Fit an air purge or dust tube in dusty silos and include lens cleaning in the maintenance plan.",
          "Read the laser class on the nameplate and follow the eye safety notes before looking toward the lens."],
    faq=[("Is a laser level transmitter the same as radar?", "No. Both use time of flight, but laser uses light in a very narrow beam while radar uses microwaves with a wider beam that copes better with dust and vapour."),
         ("Can a laser measure liquid level?", "It can on many opaque or scattering liquids, but clear liquids may reflect poorly because light passes into them. Check the application with the supplier first."),
         ("Why is the time so short?", "Light travels about 30 cm in one nanosecond, so a 12 m distance gives a round trip of only about 80 ns."),
         ("What is the blocking distance?", "It is a short zone in front of the lens where the transmitter cannot measure. Keep the maximum level below it.")],
    cal=[("level/tank-ullage-calculator", "Tank Ullage Calculator"), ("level/silo-volume-calculator", "Silo Volume Calculator"), ("level/radar-level-calculator", "Radar Level Calculator")],
    glo=[("radar-level-transmitter", "Radar Level Transmitter"), ("ultrasonic-level-transmitter", "Ultrasonic Level Transmitter"), ("level-terms", "Level Terms")],
    cmp=[("radar-vs-ultrasonic-level-transmitter", "Radar vs Ultrasonic Level Transmitter")],
    tool=[("tools/practice-tests/level-measurement-quiz", "Level Measurement Quiz")],
    blog=("laser-level-transmitter-working-principle", "Laser level transmitter working principle"))

SCENE = r"""
var C0=299792458,ct=0,SP=260,CY=2.4,dust=[];for(var i=0;i<26;i++)dust.push({x:85+Math.random()*210,y:65+Math.random()*200,v:4+Math.random()*8});
function calc(){var L=P.h*P.lv/100,D=P.h-L,t=2*D/C0*1e9;return{L:L,D:D,t:t,ma:4+16*P.lv/100};}
function upd(){var c=calc();o('t',m(c.t,1)+' ns');o('d',m(c.D,2)+' m');o('l',m(c.L,2)+' m');o('ma',m(c.ma,2)+' mA');}
function step(dt){ct+=dt;if(ct>CY)ct-=CY;dust.forEach(function(d){d.y+=d.v*dt;d.x+=Math.sin(T*2+d.y/20)*0.3;if(d.y>300)d.y=65;});}
function draw(){var c=calc(),top=60,bot=300,sx=80,sw=220,bx=230,sy=bot-(bot-top)*P.lv/100,dpx=sy-top,tr=2*dpx/SP;
L('Light pulse shown slowed down by a huge factor',20,22,11,'#5b6576','left');
rc(sx,top,sw,bot-top,'#f8fafc');
C.fillStyle='#d6b27c';C.beginPath();C.moveTo(sx,bot);for(var x=sx;x<=sx+sw;x+=4)C.lineTo(x,sy+3*Math.sin(x/13)+2*Math.sin(x/5));C.lineTo(sx+sw,bot);C.closePath();C.fill();
C.fillStyle='rgba(160,120,70,.5)';dust.forEach(function(d){if(d.y<sy-4)C.fillRect(d.x,d.y,2,2);});
C.strokeStyle='#475569';C.lineWidth=4;C.beginPath();C.moveTo(sx,top);C.lineTo(sx,bot);C.lineTo(sx+sw,bot);C.lineTo(sx+sw,top);C.lineTo(sx,top);C.stroke();
stream(118,top,sy-2);rc(104,top-14,28,14,'#94a3b8');L('Inlet',118,top-24,11,'#334155','center',1);
rc(bx-20,top-22,40,22,'#1a2333',null,5);ci(bx,top-2,5,'#ef4444');
ln(bx,top,bx,sy,'rgba(239,68,68,.25)',1.5);
if(ct<tr){var py=ct<tr/2?top+ct*SP:sy-(ct-tr/2)*SP;ci(bx,py,5,'#ef4444','#fff',1.5);ln(bx,py-12*(ct<tr/2?1:-1),bx,py,'#ef4444',3);}
if(ct>=tr/2-0.02&&ct<tr/2+0.25){ci(bx,sy,9,'rgba(239,68,68,.35)');}
ar(58,bot,58,top,'#5b6576',1.5);ar(58,top,58,bot,'#5b6576',1.5);L('H',48,(top+bot)/2,12,'#5b6576','center',1);
if(dpx>24){ln(bx+40,top,bx+40,sy,'#1e63b8',1.2,[4,3]);L('D',bx+50,(top+sy)/2,12,'#1e63b8','center',1);}
if(bot-sy>24){ln(sx+12,bot,sx+12,sy+6,'#1d7a46',1.2,[4,3]);L('L',sx+22,(bot+sy)/2+4,12,'#1d7a46','center',1);}
var tx=360,tw=250,ty=120,tns=300;L('Emitted and received pulse',tx,66,12,'#1a2333','left',1);ln(tx,ty,tx+tw,ty,'#94a3b8',1.5);
L('0',tx,ty+14,11,'#5b6576','center');L(m(tns,0)+' ns',tx+tw,ty+14,11,'#5b6576','center');
rc(tx-2,ty-34,4,34,'#ef4444');var ex=tx+tw*Math.min(c.t,tns)/tns;var got=ct>=tr;rc(ex-2,ty-20,4,20,got?'#f59e0b':'#fde68a');
L('t = '+m(c.t,1)+' ns',Math.min(ex,tx+tw-30),ty-30,11,'#a8620a','center',1);
var cur=tr>0?Math.min(ct/tr,1.4)*Math.min(c.t,tns)/tns:0;ln(tx+tw*Math.min(cur,1),ty-40,tx+tw*Math.min(cur,1),ty+4,'#1e63b8',1.5,[3,3]);
rc(tx-10,162,tw+20,66,'#eff6ff','#1e63b8',8);L('D = c × t ÷ 2 = '+m(c.D,2)+' m',tx+tw/2,182,12,'#1a2333','center',1);L('L = H − D = '+m(P.h,1)+' − '+m(c.D,2)+' = '+m(c.L,2)+' m',tx+tw/2,208,12,'#1d7a46','center',1);
var oy=262;L('4 to 20 mA output',tx,oy-12,11,'#5b6576','left',1);rc(tx,oy,tw,20,'#e2e8f0',null,4);rc(tx,oy,tw*P.lv/100,20,'#1d7a46',null,4);L(m(c.ma,2)+' mA',tx+tw/2,oy+36,13,'#1a2333','center',1);
mk(1,bx-36,top-12);mk(2,bx-16,top+Math.max(dpx*0.5,14));mk(3,sx+sw-26,Math.min(sy+18,bot-12));mk(4,tx+tw+4,66);mk(5,tx+tw+16,oy+10);}
"""
