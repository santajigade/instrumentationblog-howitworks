PAGE = dict(
    slug="gas-filled-thermometer", grp="Temperature", name="Gas Filled Thermometer", kw="How a Gas Filled Thermometer Works",
    title="How a Gas Filled Thermometer Works: Animated Diagram, Formula",
    desc="How a gas filled thermometer works, animated: heat raises the gas pressure in a sealed bulb, the capillary carries it and a Bourdon tube turns the pointer.",
    h1="How a Gas Filled Thermometer Works",
    hero="Move the process temperature and the fill pressure sliders. Watch the gas molecules in the bulb speed up, the pressure rise and the Bourdon tube turn the pointer.",
    quick="A gas filled thermometer is a sealed system of bulb, capillary and Bourdon tube filled with an inert gas such as nitrogen. At almost constant volume the gas pressure rises in direct proportion to the absolute temperature of the bulb, and the Bourdon tube converts that pressure into pointer movement.",
    intro=["A gas filled thermometer is a filled system thermometer that needs no power supply. The bulb sits in the process, a thin capillary runs to the dial, and a Bourdon tube inside the case moves the pointer.",
           "The system is charged with an inert gas, usually nitrogen, at a fixed pressure and then sealed. Because the volume is almost constant, the pressure follows Gay Lussac's law and changes linearly with absolute temperature, so the dial has evenly spaced divisions.",
           "These gauges are common on compressors, heat exchangers, tanks and engines where a local reading is needed several metres away from the measuring point. Knowing the principle helps you install the bulb correctly and diagnose a reading that is slow, low or stuck."],
    sliders=[("t", "Process temperature at the bulb", -50, 400, 200, 5, 0, "°C"), ("p0", "Fill pressure at 20 °C", 10, 50, 20, 1, 0, "bar abs")],
    outs=[("tk", "Absolute temperature T = t + 273.15"), ("p", "Gas pressure in the bulb P = P0 × T ÷ 293.15"), ("dp", "Pressure change from 20 °C"), ("s", "Sensitivity P0 ÷ 293.15")],
    legend=["Sensing bulb immersed in the process", "Nitrogen gas molecules in the sealed system", "Capillary tube carrying the pressure", "Bourdon tube that uncoils as pressure rises", "Linkage and pointer", "Dial with a linear temperature scale"],
    steps=["The bulb is installed in the process, usually inside a thermowell, and takes up the process temperature.",
           "The gas inside the bulb warms, its molecules move faster and hit the walls harder, so the pressure rises.",
           "Since bulb, capillary and Bourdon tube form one sealed volume, the pressure rise is the same everywhere in the system.",
           "The Bourdon tube tries to straighten as its internal pressure increases, and its free tip moves.",
           "A linkage and gear sector turn the tip movement into pointer rotation over a linear temperature scale."],
    formula=["P ÷ T = constant at constant volume, so P = P0 × T ÷ T0 (temperatures in kelvin)",
             "T = t (°C) + 273.15 and T0 = 293.15 K for a fill at 20 °C",
             "Pressure change ΔP = P0 × (t − 20) ÷ 293.15",
             "Sensitivity = P0 ÷ T0 bar per °C, so the scale is linear",
             "Example: P0 = 20 bar abs, t = 200 °C gives P = 20 × 473.15 ÷ 293.15 = 32.28 bar abs, a rise of 12.28 bar"],
    parts=[("Bulb", "Stainless steel cylinder in the process; holds most of the gas volume"), ("Capillary", "Fine bore tube, often armoured, linking the bulb to the gauge"),
           ("Bourdon tube", "Curved flattened tube that uncoils in proportion to pressure"), ("Movement and pointer", "Linkage, gear sector and pinion that drive the pointer"),
           ("Fill gas", "Inert gas, usually nitrogen, charged at a set pressure and sealed")],
    uses=[("Compressors and engines", "Local reading of oil, cooling water and discharge temperature without power."), ("Heat exchangers", "Inlet and outlet temperature gauges read at grade level."),
          ("Tanks and vessels", "Remote dial mounted away from a hot or hard to reach bulb."), ("Cold service", "Low temperature duty where liquid fills would freeze or become sluggish.")],
    pros=["Linear scale because pressure is proportional to absolute temperature", "Wide range from low to high temperatures with one fill gas", "Needs no power and can be read several metres from the bulb"],
    cons=["Large bulb compared with liquid filled systems, so response is slower", "Ambient temperature on the capillary and case can add error", "A leak or a crushed capillary makes the whole system useless"],
    tips=["Immerse the full bulb length in the process; a partly immersed bulb reads low.", "Never bend the capillary sharply or use it to carry weight; a kink or crack loses the fill.",
          "Coil spare capillary loosely and keep it away from hot surfaces that add ambient error.", "Check the gauge against a reference thermometer in a bath at two points before blaming the process."],
    faq=[("Why is the scale of a gas filled thermometer linear?", "At constant volume the gas pressure is directly proportional to absolute temperature. Equal temperature steps therefore give equal pressure steps and equal pointer movement."),
         ("Which gas is used in a gas filled thermometer?", "Nitrogen is the most common fill because it is inert, cheap and stays a gas over a wide temperature range. Helium is sometimes used for very low temperatures."),
         ("Why is the bulb so large?", "The capillary and Bourdon tube also contain gas that sits at ambient temperature. A large bulb keeps most of the gas at process temperature, which reduces ambient error."),
         ("How is it different from a liquid filled thermometer?", "A liquid filled system works by liquid expansion and can use a smaller bulb. A gas filled system works by pressure change at constant volume and needs a bigger bulb but covers a wide range.")],
    cal=[("pressure/gas-law-calculator", "Gas Law Calculator"), ("temperature/sensor-response-time-calculator", "Sensor Response Time Calculator")],
    glo=[("bourdon-tube", "Bourdon Tube"), ("bimetallic-thermometer", "Bimetallic Thermometer"), ("thermowell", "Thermowell")],
    cmp=[],
    tool=[("tools/practice-tests/temperature-measurement-quiz", "Temperature Measurement Quiz")],
    blog=("how-does-a-gas-filled-thermometer-work", "How a gas filled thermometer works"))

SCENE = r"""
var mol=[],tv=200;for(var i=0;i<26;i++)mol.push({x:Math.random(),y:Math.random(),a:Math.random()*6.283});
function pr(t){return P.p0*(t+273.15)/293.15;}
function upd(){o('tk',m(P.t+273.15,2)+' K');o('p',m(pr(P.t),2)+' bar abs');o('dp',(P.t>=20?'+':'')+m(pr(P.t)-P.p0,2)+' bar');o('s',m(P.p0/293.15,4)+' bar per °C');}
function step(dt){tv+=(P.t-tv)*Math.min(1,dt*1.5);var sp=0.18*Math.sqrt((tv+273.15)/293.15);
mol.forEach(function(q){q.x+=Math.cos(q.a)*sp*dt*3.2;q.y+=Math.sin(q.a)*sp*dt*1.1;if(q.x<0){q.x=-q.x;q.a=Math.PI-q.a;}if(q.x>1){q.x=2-q.x;q.a=Math.PI-q.a;}if(q.y<0){q.y=-q.y;q.a=-q.a;}if(q.y>1){q.y=2-q.y;q.a=-q.a;}});}
function hot(t){var f=clamp((t+50)/450,0,1);return 'rgb('+Math.round(60+190*f)+','+Math.round(140-60*f)+','+Math.round(220-180*f)+')';}
function draw(){var p=pr(tv);
L('Molecule speed exaggerated',20,22,11,'#5b6576','left');
rc(30,110,180,220,'#f8fafc','#475569',8);wave(32,208,150,328,hot(tv));L('Process '+m(tv,0)+' °C',120,316,12,'#fff','center',1);
rc(98,104,44,12,'#94a3b8','#475569',2);
rc(104,170,32,120,'#e2e8f0','#334155',6);
mol.forEach(function(q){ci(108+q.x*24,176+q.y*108,2.6,'#1e63b8');});
ln(120,104,120,60,'#64748b',3);ln(120,60,440,60,'#64748b',3);
var d=(T*30)%24;for(var k=0;k<15;k++){var s=(k*24+d);if(s<44)ci(120,104-s,1.8,'#1e63b8');else if(s<364)ci(76+s,60,1.8,'#1e63b8');}
L('P = '+m(p,2)+' bar abs',300,44,12,'#1a2333','center',1);
var cx=470,cy=210,R=110;ci(cx,cy,R,'#ffffff','#334155',3);ci(cx,cy,R-6,null,'#cbd5e1',1);
function ang(t){return (135+(t+50)/450*270)*Math.PI/180;}
for(var t=-50;t<=400;t+=25){var a=ang(t),big=(t+50)%150==0;ln(cx+(R-8)*Math.cos(a),cy+(R-8)*Math.sin(a),cx+(R-(big?20:14))*Math.cos(a),cy+(R-(big?20:14))*Math.sin(a),'#334155',big?2:1);if(big)L(m(t,0),cx+(R-34)*Math.cos(a),cy+(R-34)*Math.sin(a),11,'#1a2333','center',1);}
L('°C',cx,cy+62,12,'#5b6576','center',1);
var un=(p-P.p0*223.15/293.15)/(P.p0*673.15/293.15-P.p0*223.15/293.15);var a0=231*Math.PI/180,a1=a0+(150-12*un)*Math.PI/180;
C.strokeStyle='#b45309';C.lineWidth=7;C.beginPath();C.arc(cx,cy,48+4*un,a0,a1);C.stroke();C.strokeStyle='#fde68a';C.lineWidth=3;C.beginPath();C.arc(cx,cy,48+4*un,a0,a1);C.stroke();
ln(cx+48*Math.cos(a0),cy+48*Math.sin(a0),cx+48*Math.cos(a0),60,'#64748b',3);
var tx=cx+(48+4*un)*Math.cos(a1),ty=cy+(48+4*un)*Math.sin(a1);ln(tx,ty,cx+14,cy+8,'#475569',2);
var pa=ang(clamp(tv,-50,400));ln(cx-16*Math.cos(pa),cy-16*Math.sin(pa),cx+82*Math.cos(pa),cy+82*Math.sin(pa),'#d9622b',3);ci(cx,cy,6,'#1a2333');
L(m(tv,0)+' °C',cx,cy+84,14,'#d9622b','center',1);
mk(1,160,190);mk(2,160,240);mk(3,240,78);mk(4,tx+16,ty-6);mk(5,cx+22,cy+24);mk(6,cx+R-8,cy-R+20);}
"""
