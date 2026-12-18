PAGE = dict(
    slug="ldr", grp="Switches", name="LDR Light Sensor", kw="How an LDR Light Sensor Works",
    title="How an LDR Light Sensor Works: Animated Diagram and Formula",
    desc="How an LDR light sensor works, animated: light lowers the CdS resistance, a voltage divider turns it into volts and a comparator switches a dusk lamp.",
    h1="How an LDR Light Sensor Works",
    hero="Change the light falling on the LDR and the fixed resistor in the divider. Watch the LDR resistance, the divider voltage and the point where the comparator switches the lamp on at dusk.",
    quick="An LDR is a resistor made of a light sensitive semiconductor, usually cadmium sulphide, whose resistance falls as light increases. Placed in a voltage divider, it gives a voltage that follows the light level, and a comparator or PLC input uses that voltage to switch a load.",
    intro=["A light dependent resistor, also called a photoresistor or photocell, is the simplest light sensor in electronics. It has no polarity and needs no amplifier, which is why it appears in street light controls, dusk to dawn switches and simple light alarms.",
           "In the dark the semiconductor has few free charge carriers and its resistance is high, often in the megohm range. Light gives energy to electrons so that they can conduct, and the resistance falls to a few kilohms or less in bright light.",
           "Because the resistance change is large but not linear, an LDR suits switching at a light level rather than accurate lux measurement. For measurement, a photodiode with an amplifier is the better choice."],
    sliders=[("lux", "Light on the LDR", 1, 500, 50, 1, 0, "lux"), ("rf", "Fixed resistor in the divider", 1, 47, 10, 1, 0, "kΩ")],
    outs=[("r", "LDR resistance"), ("v", "Divider output (5 V supply)"), ("sw", "Lamp switches on below"), ("st", "Street lamp state")],
    legend=["Light falling on the LDR", "LDR with its CdS track", "Fixed resistor to 0 V", "Divider output voltage", "Comparator with 2.5 V threshold", "Relay and street lamp"],
    steps=["Light falls on the zigzag cadmium sulphide track of the LDR.",
           "Photons free charge carriers in the track, so its resistance falls as light increases.",
           "The LDR and a fixed resistor form a voltage divider across the 5 V supply; the output rises in bright light and falls in darkness.",
           "A comparator compares the divider output with a threshold of 2.5 V.",
           "When the output drops below the threshold at dusk, the comparator energises the relay and the lamp turns on."],
    formula=["LDR resistance R = R10 × (E ÷ 10)^(−γ)",
             "Divider output Vout = Vs × Rf ÷ (Rf + R)",
             "Switch point: Vout = Vs ÷ 2 when R = Rf, so E = 10 × (Rf ÷ R10)^(−1 ÷ γ)",
             "Example LDR: R10 = 10 kΩ at 10 lux, γ = 0.7, supply Vs = 5 V",
             "Example: at 50 lux R = 10 × 5^(−0.7) = 3.24 kΩ; Vout = 5 × 10 ÷ 13.24 = 3.78 V, above 2.5 V, so the lamp stays off; switch point 10 lux"],
    parts=[("CdS track", "Light sensitive cadmium sulphide layer laid in a zigzag to give a long, narrow path"),
           ("Ceramic base and leads", "Carries the track and connects it to the circuit; there is no polarity"),
           ("Clear coating or window", "Lets light reach the track while keeping out moisture"),
           ("Fixed resistor", "Completes the voltage divider and sets the switching light level"),
           ("Comparator or PLC input", "Turns the divider voltage into an on off signal, often with hysteresis")],
    uses=[("Street light control", "Dusk to dawn switches that turn lamps on at night."),
          ("Garden and security lights", "Photocell switches that work alongside a timer or motion sensor."),
          ("Light alarms", "Detecting a door opening in a dark cabinet or panel."),
          ("Teaching and prototyping", "Simple analog input practice for microcontrollers and PLC analog cards.")],
    pros=["Very simple, cheap and needs no polarity or amplifier", "Large resistance change gives a strong signal for switching", "Spectral response close to the human eye, which suits daylight sensing"],
    cons=["Slow response, from tens to hundreds of milliseconds, with slower recovery after bright light", "Nonlinear curve and wide spread between parts, so not suited to accurate lux measurement", "Cadmium content restricts its use under RoHS rules in many markets"],
    tips=["Add hysteresis to the comparator or a time delay in the PLC so passing headlights and clouds do not make the lamp chatter.",
          "Point the sensor north or away from the lamp it controls, otherwise the lamp light switches itself off at night.",
          "Choose the fixed resistor close to the LDR resistance at the light level where you want switching; then the output sits at half supply there.",
          "Measure the LDR with a meter in daylight and with the window covered; a reading that hardly changes means a failed or dirty cell."],
    faq=[("Does an LDR resistance increase or decrease with light?", "It decreases. More light frees more charge carriers in the cadmium sulphide, so the resistance falls from megohms in the dark to kilohms or less in bright light."),
         ("What is the gamma value of an LDR?", "Gamma is the slope of the resistance versus light curve on a log log graph. Typical cells have a gamma between about 0.5 and 1, and the datasheet gives it with the resistance at 10 lux."),
         ("Can an LDR measure lux accurately?", "Not really. Its curve is nonlinear, varies between parts and with temperature, and it responds slowly, so a photodiode sensor is used for measurement."),
         ("Why is the LDR connected in a voltage divider?", "A controller reads voltage, not resistance. The divider converts the changing resistance into a voltage between 0 V and the supply.")],
    cal=[("electrical/voltage-divider-calculator", "Voltage Divider Calculator"), ("electrical/ohms-law-calculator", "Ohms Law Calculator"), ("electrical/resistor-color-code-calculator", "Resistor Color Code Calculator")],
    glo=[("interposing-relay", "Interposing Relay")],
    cmp=[("pnp-vs-npn-sensor", "PNP vs NPN Sensor")],
    tool=[("downloads/cheat-sheets/electrical-formulas-cheat-sheet", "Electrical Formulas Cheat Sheet")],
    blog=("ldr-light-dependent-resistor-working-principle", "LDR light dependent resistor working principle"))

SCENE = r"""
var ph=[],dots=0;
function rl(){return 10*Math.pow(P.lux/10,-0.7);}
function vo(){return 5*P.rf/(P.rf+rl());}
function swl(){return 10*Math.pow(P.rf/10,-1/0.7);}
function upd(){var r=rl();o('r',(r>=1000?m(r/1000,2)+' MΩ':m(r,2)+' kΩ'));o('v',m(vo(),2)+' V');o('sw',m(swl(),1)+' lux');o('st',vo()<2.5?'ON (dark)':'OFF (light)');}
function step(dt){var rate=P.lux/12;var n=rate*dt;while(Math.random()<n){ph.push({x:70+Math.random()*90,y:40,vy:120});n-=1;}
for(var i=0;i<ph.length;i++)ph[i].y+=ph[i].vy*dt;ph=ph.filter(function(p){return p.y<120;});dots=(dots+dt*(5/(P.rf+rl()))*60)%24;}
function draw(){var r=rl(),v=vo(),on=v<2.5,br=clamp(Math.log(P.lux)/Math.log(500),0,1);
L('Light shown as falling photons',20,22,11,'#5b6576','left');
ci(115,52,14,'rgba(250,204,21,'+(0.25+0.75*br)+')','#a8620a',1.5);L(m(P.lux,0)+' lux',150,56,12,'#1a2333','left',1);
for(var i=0;i<ph.length;i++){ln(ph[i].x,ph[i].y,ph[i].x,ph[i].y+6,'#eab308',2);}
ci(115,140,24,'#f1e3c8','#8a5a2b',2);C.strokeStyle='#b45309';C.lineWidth=2.5;C.beginPath();for(var k=0;k<6;k++){var y=126+k*5.5;C.moveTo(k%2?132:98,y);C.lineTo(k%2?98:132,y);}C.stroke();
L('LDR '+(r>=1000?m(r/1000,2)+' MΩ':m(r,2)+' kΩ'),150,182,12,'#1a2333','left',1);
ln(260,60,260,100,'#ef4444',2.5);L('+5 V',260,50,12,'#ef4444','center',1);ln(260,100,115,100,'#334155',2);ln(115,100,115,116,'#334155',2);
ln(115,164,115,200,'#334155',2);ln(115,200,260,200,'#334155',2);
rc(248,222,24,50,'#e2e8f0','#334155',2);L('Rf',238,240,12,'#1a2333','right',1);L(m(P.rf,0)+' kΩ',238,258,11,'#1a2333','right');
ln(260,200,260,222,'#334155',2);ln(260,272,260,300,'#334155',2);ln(240,300,280,300,'#334155',3);L('0 V',260,316,12,'#1a2333','center',1);
C.strokeStyle='#22c55e';C.lineWidth=3;C.setLineDash([3,21]);C.lineDashOffset=-dots;C.beginPath();C.moveTo(260,100);C.lineTo(115,100);C.lineTo(115,116);C.moveTo(115,164);C.lineTo(115,200);C.lineTo(260,200);C.lineTo(260,300);C.stroke();C.setLineDash([]);C.lineDashOffset=0;
ci(260,200,4,'#1e63b8');ln(260,200,340,200,'#1e63b8',2);L('Vout '+m(v,2)+' V',300,190,12,'#1e63b8','center',1);
C.fillStyle='#f8fafc';C.strokeStyle='#334155';C.lineWidth=2;C.beginPath();C.moveTo(340,170);C.lineTo(340,250);C.lineTo(410,210);C.closePath();C.fill();C.stroke();L('−',350,200,12,'#1a2333','center',1);L('+',350,232,12,'#1a2333','center',1);
ln(310,232,340,232,'#334155',2);L('2.5 V ref',300,248,11,'#5b6576','center');L('Comparator',375,160,11,'#5b6576','center',1);
ln(410,210,450,210,on?'#22c55e':'#94a3b8',3);rc(450,190,56,40,on?'#bbf7d0':'#e2e8f0','#334155',4);L('Relay',478,210,11,'#1a2333','center',1);
ln(506,210,560,210,on?'#f59e0b':'#94a3b8',3);ln(560,210,560,150,'#475569',4);ln(560,150,590,150,'#475569',4);
ci(590,166,16,on?'#fde047':'#e2e8f0','#475569',2);if(on){for(var k=0;k<8;k++){var a=k*Math.PI/4+T;ln(590+20*Math.cos(a),166+20*Math.sin(a),590+27*Math.cos(a),166+27*Math.sin(a),'#f59e0b',2);}}
L(on?'Lamp ON':'Lamp OFF',590,236,12,'#1a2333','center',1);
var gx=360,gy=270,gw=260,gh=70;rc(gx-6,gy-14,gw+12,gh+30,'#f6f8fc','#dde3ee',8);L('Vout vs light (log scale, 1 to 500 lux)',gx+gw/2,gy-2,11,'#5b6576','center',1);
C.strokeStyle='#1e63b8';C.lineWidth=2;C.beginPath();for(var j=0;j<=60;j++){var e=Math.pow(500,j/60),rr=10*Math.pow(e/10,-0.7),vv=5*P.rf/(P.rf+rr),x=gx+gw*j/60,y=gy+gh-gh*vv/5+8;if(j)C.lineTo(x,y);else C.moveTo(x,y);}C.stroke();
var ty=gy+gh-gh*0.5+8;ln(gx,ty,gx+gw,ty,'#ef4444',1,[4,3]);
var px=gx+gw*Math.log(P.lux)/Math.log(500),py=gy+gh-gh*v/5+8;ci(px,py,4+Math.sin(T*6),'#d9622b');
mk(1,90,52);mk(2,152,134);mk(3,180,248);mk(4,300,212);mk(5,410,180);mk(6,478,178);}
"""
