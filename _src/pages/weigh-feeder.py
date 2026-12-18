PAGE = dict(
    slug="weigh-feeder", grp="Flow", name="Weigh Feeder", kw="How a Weigh Feeder Works",
    title="How a Weigh Feeder Works: Animated Diagram and Formula",
    desc="How a weigh feeder works, animated: a load cell weighs the belt, a speed sensor reads the belt, and the controller sets belt speed to hold the feed rate.",
    h1="How a Weigh Feeder Works",
    hero="Set the feed rate you want and change how heavily the hopper loads the belt. Watch the controller speed the belt up or slow it down so the mass flow stays on setpoint.",
    quick="A weigh feeder is a short belt conveyor that measures and controls the mass flow of bulk solids. A load cell under the belt gives the load per metre, a speed sensor gives the belt speed, and their product is the feed rate, which the controller holds at setpoint by adjusting the belt drive.",
    intro=["Cement kilns, power plant coal mills, steel sinter plants and fertiliser units all need solids fed at an exact rate in tonnes per hour. A weigh feeder does this gravimetrically, by weighing the material instead of trusting a volume or a gate opening.",
           "Material falls from a hopper through a shear gate onto a flat belt, forming a bed of fairly steady height. One or more idlers in the middle of the belt sit on load cells, so the weight of the material over that weigh span is measured continuously.",
           "The integrator multiplies belt loading by belt speed to get mass flow and adds it up into a running total. A PID controller compares the flow with the setpoint and trims the drive speed, usually through a VFD."],
    sliders=[("sp", "Feed rate setpoint", 5, 60, 36, 1, 0, "t/h"), ("q", "Belt loading from the hopper", 5, 50, 20, 1, 0, "kg/m"), ("lw", "Weigh span length", 0.5, 2, 1, 0.1, 1, "m")],
    outs=[("w", "Load on the weigh idler"), ("v", "Belt speed set by the controller"), ("f", "Measured feed rate"), ("tot", "Total fed in one minute")],
    legend=["Inlet hopper and shear gate", "Belt carrying the material bed", "Weigh idler on load cell", "Speed sensor on the tail pulley", "Integrator and PID controller driving the VFD", "Discharge to the process"],
    steps=["Material flows from the hopper through the shear gate and forms a bed on the moving belt.",
           "The weigh idler on its load cell carries the weight of the material over the weigh span; dividing by the span length gives belt loading in kg/m.",
           "A speed sensor on the tail pulley gives pulses proportional to belt travel, so the integrator knows the belt speed in m/s.",
           "The integrator multiplies loading by speed to get mass flow and adds it into a running total.",
           "The PID controller compares mass flow with the setpoint and changes the motor speed through the VFD until they match."],
    formula=["Feed rate (kg/s) = belt loading (kg/m) × belt speed (m/s)",
             "Feed rate (t/h) = 3.6 × belt loading (kg/m) × belt speed (m/s)",
             "Belt loading = load on weigh idler (kg) ÷ weigh span length (m)",
             "Belt speed needed = setpoint (t/h) ÷ (3.6 × belt loading)",
             "Example: 20 kg/m over a 1.0 m span gives 20 kg on the idler; speed = 36 ÷ (3.6 × 20) = 0.5 m/s; total in one minute = 36 ÷ 60 = 0.6 t"],
    parts=[("Inlet hopper and shear gate", "Holds the material and sets the bed height on the belt"),
           ("Belt and pulleys", "Flat endless belt on a head pulley, driven by a geared motor, and a tail pulley"),
           ("Weigh idler and load cell", "Carries the belt over a fixed span and measures the weight of material on it"),
           ("Speed sensor", "Pulse wheel or encoder on the tail pulley that measures belt travel"),
           ("Integrator controller and VFD", "Calculates flow and total, runs the PID loop and sets the motor speed")],
    uses=[("Cement plants", "Feeding limestone, clay, gypsum and clinker in fixed ratios to mills."),
          ("Thermal power plants", "Gravimetric coal feeding to pulverisers for steady firing."),
          ("Steel and sinter plants", "Proportioning ore fines, coke and flux on raw material belts."),
          ("Chemical and fertiliser units", "Dosing granular raw materials into reactors and granulators.")],
    pros=["Controls true mass flow, not volume, so density changes do not upset the feed", "Gives a running total for stock and batch records", "Wide turndown by changing belt speed while the bed stays steady"],
    cons=["Belt tension, material build up and idler misalignment cause weighing errors", "Needs regular zero and span checks to stay accurate", "Sticky, very fine or flushing powders are hard to feed on an open belt"],
    tips=["Run a zero calibration with the belt empty over several full belt revolutions, because belt weight is not uniform along its length.",
          "Keep the weigh idler and the idlers on either side of it clean and in line; a small height difference shifts the zero.",
          "Check the speed sensor pulses per metre against a measured belt length whenever the belt is changed.",
          "Verify span with a material catch test: collect the discharge for a timed run, weigh it on a scale and compare with the totaliser."],
    faq=[("What is the difference between a weigh feeder and a belt weigher?", "A belt weigher only measures the flow on a conveyor. A weigh feeder also controls the flow by changing belt speed to hold a setpoint."),
         ("Why does the controller change belt speed and not the gate?", "The gate sets a fairly steady bed, and speed is easy to change quickly and smoothly with a VFD. Some feeders also trim the gate when the speed reaches its limit."),
         ("How is a weigh feeder calibrated?", "A zero test with an empty running belt sets the tare, a test weight or test chain sets the span, and a material catch test confirms the result."),
         ("What is the formula for weigh feeder flow?", "Flow in t/h equals 3.6 times belt loading in kg/m times belt speed in m/s. The integrator calculates it continuously.")],
    cal=[("instrumentation-signal/load-cell-calculator", "Load Cell Calculator"), ("plc-signal/encoder-rpm-calculator", "Encoder RPM Calculator"), ("electrical/vfd-speed-calculator", "VFD Speed Calculator")],
    glo=[("mass-flow-rate", "Mass Flow Rate"), ("flow-totalizer", "Flow Totalizer")],
    cmp=[("mass-flow-vs-volumetric-flow", "Mass Flow vs Volumetric Flow")],
    tool=[("downloads/cheat-sheets/flow-measurement-formulas-cheat-sheet", "Flow Measurement Formulas Cheat Sheet")],
    blog=("weigh-feeder-working-principle", "Weigh feeder working principle"))

SCENE = r"""
var off=0,parts=[],drops=[],tot=0,vs=0.5;
function vset(){return P.sp/(3.6*P.q);}
function upd(){o('w',m(P.q*P.lw,1)+' kg');o('v',m(vset(),3)+' m/s');o('f',m(3.6*P.q*vset(),1)+' t/h');o('tot',m(P.sp/60,3)+' t');}
function vpx(){return clamp(25+45*vs,20,140);}
function step(dt){vs+=(vset()-vs)*Math.min(1,dt*1.5);var sp=vpx();off=(off+sp*dt)%30;
for(var i=0;i<parts.length;i++)parts[i].x+=sp*dt;parts=parts.filter(function(p){if(p.x>540){drops.push({x:546+Math.random()*6,y:186+p.h,vy:20});return false;}return true;});
var need=P.q/5*sp*dt/30;while(Math.random()<need){parts.push({x:118+Math.random()*10,h:-Math.random()*bed(),c:Math.random()});need-=1;}
for(var j=0;j<drops.length;j++){drops[j].vy+=300*dt;drops[j].y+=drops[j].vy*dt;}drops=drops.filter(function(d){return d.y<330;});
tot+=P.sp/3600*dt;}
function bed(){return 4+20*P.q/50;}
function draw(){var by=190,x0=90,x1=550,b=bed();
L('Belt speed shown slowed down',20,22,11,'#5b6576','left');
C.fillStyle='#94a3b8';C.beginPath();C.moveTo(70,40);C.lineTo(170,40);C.lineTo(140,120);C.lineTo(100,120);C.closePath();C.fill();C.strokeStyle='#475569';C.lineWidth=2;C.stroke();
L('Hopper',120,58,12,'#1a2333','center',1);rc(98,120,44,10,'#475569');rc(100,130,40,by-130-b,'#b08968');
ci(x0,by+10,12,'#e2e8f0','#475569',2);ci(x1,by+10,12,'#e2e8f0','#475569',2);
var a=off/30*Math.PI*2;ln(x0,by+10,x0+10*Math.cos(a),by+10+10*Math.sin(a),'#475569',2);ln(x1,by+10,x1+10*Math.cos(a),by+10+10*Math.sin(a),'#475569',2);
ln(x0,by-2,x1,by-2,'#1a2333',3);ln(x0,by+22,x1,by+22,'#1a2333',3);
for(var x=x0+off;x<x1;x+=30){ln(x,by-4,x,by,'#64748b',2);}
C.fillStyle='#b08968';C.beginPath();C.moveTo(118,by-3);C.lineTo(138,by-3-b);C.lineTo(538,by-3-b);C.lineTo(548,by-3);C.closePath();C.fill();
for(var i=0;i<parts.length;i++){var p=parts[i];if(p.x>130)ci(p.x,by-4+p.h*0.8,2.2,p.c>0.5?'#7f5539':'#9c6644');}
for(var k=0;k<drops.length;k++)ci(drops[k].x,drops[k].y,2.4,'#7f5539');
[170,230,370,430].forEach(function(x){ci(x,by+5,6,'#cbd5e1','#64748b',1.5);});
var wx=300,dl=1.5*P.q/50*(1+0.1*Math.sin(T*6));ci(wx,by+5+dl,6,'#fde68a','#a8620a',2);rc(wx-16,by+14+dl,32,16,'#f59e0b','#a8620a',3);L('LC',wx,by+22+dl,11,'#1a2333','center',1);
var sw=P.lw*60;ln(wx-sw,by+40,wx+sw,by+40,'#d9622b',2);ln(wx-sw,by+35,wx-sw,by+45,'#d9622b',2);ln(wx+sw,by+35,wx+sw,by+45,'#d9622b',2);L('weigh span '+m(P.lw,1)+' m',wx+sw+8,by+44,11,'#d9622b','left',1);
var pp=Math.floor(off/7.5)%2;ci(x0,by+10,4,pp?'#22c55e':'#334155');L('pulses',x0+8,by+42,11,'#5b6576','left');
rc(560,250,70,40,'#e2e8f0','#475569',4);L('Process',595,270,11,'#1a2333','center',1);
rc(250,262,290,84,'#1a2333',null,8);L('Integrator and PID',395,276,12,'#fff','center',1);
L('Load '+m(P.q*P.lw,1)+' kg ÷ '+m(P.lw,1)+' m = '+m(P.q,0)+' kg/m',262,296,11,'#cbd5e1','left');
L('Speed '+m(vs,3)+' m/s   Flow '+m(3.6*P.q*vs,1)+' t/h',262,314,11,'#cbd5e1','left');
L('Setpoint '+m(P.sp,0)+' t/h   Total '+m(tot,3)+' t',262,332,11,'#fde68a','left');
ln(wx,by+30+dl,wx,262,'#f59e0b',1.5,[4,3]);ln(x0,by+22,x0,300,'#22c55e',1.5,[4,3]);ln(x0,300,250,300,'#22c55e',1.5,[4,3]);
rc(470,112,70,40,'#334155',null,5);L('VFD',505,126,11,'#fff','center',1);L(m(vs,2)+' m/s',505,142,11,'#fde68a','center',1);
ln(505,262,505,152,'#a78bfa',1.5,[4,3]);ln(x1,by+10,x1,152,'#334155',2);
mk(1,175,48);mk(2,470,by-b-14);mk(3,wx+26,by+24);mk(4,x0-24,by+26);mk(5,250,262);mk(6,575,222);}
"""
