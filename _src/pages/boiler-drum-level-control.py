PAGE = dict(
    slug="boiler-drum-level-control", grp="DCS", name="Three Element Drum Level Control", kw="How Three Element Drum Level Control Works",
    title="How Three Element Drum Level Control Works: Animated Diagram",
    desc="How three element drum level control works, animated: steam flow feedforward plus a level trim sets the feedwater flow setpoint. Check the math live.",
    h1="How Three Element Drum Level Control Works",
    hero="Change the steam flow, the drum level deviation and the level trim gain. Watch the feedwater flow setpoint, the valve and the signal paths respond, and compare the readouts with the worked example.",
    quick="Three element drum level control uses drum level, steam flow and feedwater flow together. Steam flow sets the feedwater demand as a feedforward, the level controller adds a small trim, and a feedwater flow controller makes the actual flow follow that setpoint.",
    intro=["A boiler drum holds a mixture of water and steam bubbles, and its level must stay in a narrow band. Too low risks overheating the tubes, and too high carries water into the steam line and the turbine.",
           "Controlling the feedwater valve from level alone works at steady load but fails during load changes because of shrink and swell. When steam demand rises, the drum pressure falls, bubbles grow and the level rises for a short time even though the boiler is losing water.",
           "Three element control solves this by letting the steam flow drive the feedwater demand directly. The level controller only corrects the small mismatch, and an inner flow loop removes disturbances from feedwater header pressure."],
    sliders=[("sf", "Steam flow", 20, 100, 60, 1, 0, "t/h"), ("lv", "Drum level from setpoint (NWL)", -100, 100, -20, 5, 0, "mm"), ("kp", "Level trim gain", 0.05, 0.5, 0.2, 0.01, 2, "t/h per mm")],
    outs=[("tr", "Level trim from level controller"), ("sp", "Feedwater flow setpoint"), ("bal", "Feedwater minus steam"), ("st", "Drum level trend")],
    legend=["Steam drum with water and steam bubbles", "Drum level transmitter (LT) and level controller (LIC)", "Steam flow transmitter (FT), the feedforward", "Summer: steam flow plus level trim", "Feedwater flow controller (FIC)", "Feedwater control valve"],
    steps=["The steam flow transmitter measures how much steam leaves the drum; this is the load and becomes the base feedwater demand.",
           "The level controller compares drum level with its setpoint (normal water level) and produces a small trim in t/h.",
           "A summing block adds the trim to the steam flow, giving the feedwater flow setpoint.",
           "The feedwater flow controller, a fast inner loop, moves the control valve until the measured feedwater flow equals that setpoint.",
           "During a load change the feedwater follows steam immediately, so shrink and swell no longer drive the valve the wrong way."],
    formula=["Feedwater setpoint = steam flow + level trim",
             "Level trim = Kp × (level setpoint − drum level), proportional part of the LIC",
             "Mass balance: drum level rises when feedwater > steam and falls when feedwater < steam",
             "Example: steam 60 t/h, level −20 mm, Kp = 0.2 t/h per mm",
             "Trim = 0.2 × (0 − (−20)) = +4.0 t/h, so feedwater setpoint = 64.0 t/h and the drum refills"],
    parts=[("Drum level transmitter", "Usually a DP transmitter with a reference leg; needs density compensation for drum pressure"), ("Steam flow transmitter", "Measures steam leaving the drum, often pressure and temperature compensated"),
           ("Feedwater flow transmitter", "Measures water entering the drum for the inner flow loop"), ("Level controller (LIC)", "Slow outer loop that trims the feedwater demand to hold normal water level"),
           ("Feedwater flow controller and valve", "Fast inner loop that delivers the requested flow despite header pressure changes")],
    uses=[("Utility and captive power boilers", "Holds drum level through daily load swings on turbines."), ("Process steam boilers", "Handles sudden steam demand changes from batch users."),
          ("Waste heat and HRSG drums", "Copes with fast heat input changes from the gas turbine exhaust."), ("Cascade control training", "Classic example of feedforward plus cascade control in DCS courses.")],
    pros=["Feedwater responds to load before the level moves", "Shrink and swell have little effect on the valve", "Inner flow loop rejects feedwater pressure disturbances"],
    cons=["Needs three healthy transmitters; a bad steam flow signal upsets the loop", "Flow meters must be matched in units and range, or a steady level offset appears", "More tuning work than single element control"],
    tips=["Check that steam flow and feedwater flow read the same at steady load; a mismatch shows up as a permanent level trim.", "Tune the inner flow loop first, then the level loop, and keep the level loop much slower.",
          "Use single element control at low load where flow meters are inaccurate, with a smooth bumpless switch to three element.", "Apply density compensation to the drum level DP so the reading stays correct as pressure rises."],
    faq=[("What are the three elements?", "Drum level, steam flow and feedwater flow. Level is the controlled variable, steam flow is the feedforward and feedwater flow is the inner cascade loop."),
         ("What is shrink and swell?", "When steam demand rises, pressure drops and bubbles in the drum expand, so level rises briefly (swell). When demand falls, bubbles collapse and level dips (shrink)."),
         ("Why not use two element control?", "Two element control uses level plus steam flow feedforward but drives the valve directly. It works, but feedwater pressure changes still disturb the level, which the third element removes."),
         ("Why does the level controller have a low gain?", "Steam flow already supplies almost all of the demand. The level controller only corrects small errors, so a low gain avoids reacting to shrink and swell.")],
    cal=[("level/dp-level-transmitter-calculator", "DP Level Transmitter Calculator")],
    glo=[("dp-level-measurement", "DP Level Measurement")],
    cmp=[],
    tool=[("tools/pid-tuning/pid-simulator", "PID Simulator")],
    blog=("boiler-drum-level-control", "Boiler drum level control"))

SCENE = r"""
var bub=[],stm=[],fw=[];for(var i=0;i<22;i++)bub.push({x:70+Math.random()*200,y:150+Math.random()*50,r:2+Math.random()*2.5});
function tr(){return P.kp*(0-P.lv);}
function sp(){return P.sf+tr();}
function upd(){o('tr',(tr()>=0?'+':'')+m(tr(),1)+' t/h');o('sp',m(sp(),1)+' t/h');var b=sp()-P.sf;o('bal',(b>=0?'+':'')+m(b,1)+' t/h');o('st',Math.abs(b)<0.05?'steady at setpoint':b>0?'rising back to setpoint':'falling back to setpoint');}
function step(dt){var ly=lvY();bub.forEach(function(b){b.y-=(18+P.sf*0.4)*dt;if(b.y<ly+3){b.y=205;b.x=70+Math.random()*200;}});}
function lvY(){return 140-P.lv*0.25;}
function sig(x1,y1,x2,y2,c,sp){ln(x1,y1,x2,y2,c,1.5,[5,4]);var u=(T*(sp||0.6))%1;ci(x1+(x2-x1)*u,y1+(y2-y1)*u,3,c);}
function draw(){var ly=lvY();
L('Bubble rise and signal dots not to scale',20,22,11,'#5b6576','left');
// drum
rc(60,95,220,120,'#f8fafc','#334155',55);C.save();C.beginPath();if(C.roundRect)C.roundRect(61,96,218,118,54);else C.rect(61,96,218,118);C.clip();wave(60,280,ly,215,'rgba(96,165,250,0.8)');bub.forEach(function(b){ci(b.x,b.y,b.r,'rgba(255,255,255,0.85)','#93c5fd',1);});C.restore();
ln(80,140,260,140,'#16a34a',1.2,[6,4]);L('NWL',256,130,11,'#16a34a','right',1);
// steam out
rc(200,60,14,36,'#94a3b8');ln(207,60,207,44,'#94a3b8',8);ln(207,44,560,44,'#94a3b8',8);for(var k=0;k<6;k++){var u=(T*(0.15+P.sf*0.004)+k/6)%1;ci(207+u*353,44,3,'#e2e8f0');}L('Steam to header',540,30,11,'#1a2333','right',1);
// feedwater in
var fy=250;ln(40,fy,600,fy,'#3b82f6',8);ln(40,fy,40,200,'#3b82f6',8);ln(40,200,62,200,'#3b82f6',8);
for(var k=0;k<8;k++){var u=(T*(0.1+sp()*0.004)+k/8)%1;ci(600-u*560,fy,2.5,'#bfdbfe');}L('Feedwater from pump',598,fy+18,11,'#1a2333','right',1);
// valve
var vx=470,op=clamp(sp()/120,0,1);C.fillStyle='#334155';C.beginPath();C.moveTo(vx-14,fy-10);C.lineTo(vx+14,fy+10);C.lineTo(vx+14,fy-10);C.lineTo(vx-14,fy+10);C.closePath();C.fill();ln(vx,fy,vx,fy-30,'#334155',3);rc(vx-16,fy-44+(1-op)*4,32,12,'#64748b',null,6);L('FCV',vx-20,fy+20,11,'#5b6576','right',1);
// FT on feedwater
ci(540,fy-30,13,'#fff','#334155',1.5);L('FT',540,fy-30,10,'#1a2333','center',1);ln(540,fy-17,540,fy-4,'#334155',1.5);
// steam FT
ci(330,70,13,'#fff','#334155',1.5);L('FT',330,70,10,'#1a2333','center',1);ln(330,57,330,48,'#334155',1.5);
// LT and LIC
ci(300,175,13,'#fff','#334155',1.5);L('LT',300,175,10,'#1a2333','center',1);ln(280,175,287,175,'#334155',1.5);
rc(330,150,52,28,'#1a2333',null,6);L('LIC',356,164,11,'#fff','center',1);sig(313,175,330,168,'#7c3aed',0.9);
// summer
ci(420,120,16,'#fff7ed','#d9622b',2);L('Σ',420,121,14,'#d9622b','center',1);sig(343,70,412,108,'#d9622b',0.7);sig(382,160,406,128,'#7c3aed',0.7);
L(m(P.sf,0)+' t/h',372,80,11,'#d9622b','left',1);L((tr()>=0?'+':'')+m(tr(),1)+' t/h',386,178,11,'#7c3aed','left',1);
// FIC
rc(500,140,58,28,'#1a2333',null,6);L('FIC',529,154,11,'#fff','center',1);sig(436,120,500,148,'#d9622b',0.7);L('SP '+m(sp(),1),529,128,11,'#1a2333','center',1);
sig(540,fy-43,540,168,'#0e7490',0.9);sig(500,162,vx+6,fy-44,'#0e7490',0.9);
// level arrow
var b=sp()-P.sf;if(Math.abs(b)>0.05){var yy=ly-20+4*Math.sin(T*4);ar(170,b>0?yy+10:yy-10,170,b>0?yy-6:yy+6,'#16a34a',2);}
L('Level '+(P.lv>=0?'+':'')+m(P.lv,0)+' mm',170,232,12,'#1a2333','center',1);
mk(1,92,112);mk(2,356,196);mk(3,352,62);mk(4,446,104);mk(5,578,154);mk(6,vx-28,fy-30);}
"""
