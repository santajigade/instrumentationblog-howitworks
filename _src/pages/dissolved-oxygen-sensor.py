PAGE = dict(
    slug="dissolved-oxygen-sensor", grp="Analytical", name="Optical Dissolved Oxygen Sensor", kw="How an Optical Dissolved Oxygen Sensor Works",
    title="How an Optical Dissolved Oxygen Sensor Works: Animated Diagram",
    desc="How an optical dissolved oxygen sensor works, animated: blue light excites a luminophore, oxygen quenches the red glow and the phase shift gives mg/L.",
    h1="How an Optical Dissolved Oxygen Sensor Works",
    hero="Change the dissolved oxygen in the water and the light modulation frequency. Watch oxygen molecules quench the red glow of the sensing spot and see the phase shift between blue and red light shrink.",
    quick="An optical dissolved oxygen sensor shines modulated blue light on a luminophore spot that glows red. Oxygen molecules quench that glow and shorten its decay time, so the sensor measures the phase delay of the red light and converts it to oxygen concentration with the Stern Volmer relation.",
    intro=["Dissolved oxygen is the amount of oxygen gas held in water, given in mg/L or as percent of air saturation. It is a key measurement in aeration tanks, fish farms, rivers and boiler feed water.",
           "Older sensors used a membrane and an electrochemical cell that consumed oxygen. The optical, or luminescent, sensor uses a thin layer of a luminescent dye in a polymer, and oxygen only touches it without being used up.",
           "Because nothing is consumed, the optical sensor needs no electrolyte, no polarising time and very little flow past the tip. Its main upkeep is keeping the sensing cap clean and replacing it when the dye ages."],
    sliders=[("c", "Dissolved oxygen in the water", 0, 20, 8, 0.1, 1, "mg/L"), ("fm", "LED modulation frequency", 1, 20, 5, 0.5, 1, "kHz")],
    outs=[("tau", "Luminescence decay time τ"), ("ratio", "Stern Volmer ratio τ0 ÷ τ"), ("phi", "Phase shift of red light"), ("sat", "Air saturation at 20 °C (9.09 mg/L)")],
    legend=["Blue LED, sine modulated", "Luminophore sensing spot in the cap", "Oxygen molecules in the water", "Photodiode behind a red filter", "Temperature sensor for compensation", "Blue and red light waves with phase shift"],
    steps=["A blue LED sends light that is modulated as a sine wave through the sensor window to the sensing spot.",
           "The luminophore molecules absorb the blue light and re emit red light a few microseconds later.",
           "Oxygen molecules that diffuse into the spot take energy from the excited dye, so less red light is emitted and the decay time τ gets shorter.",
           "A photodiode behind a red filter sees the red light; because of the decay time it lags the blue drive signal by a phase angle φ.",
           "The electronics turn φ into τ, then into oxygen concentration with the Stern Volmer relation, corrected for temperature, salinity and pressure."],
    formula=["Stern Volmer: τ0 ÷ τ = 1 + Ksv × C, where τ0 is the decay time with no oxygen and C the dissolved oxygen",
             "Phase shift: tan φ = 2π × f × τ, where f is the modulation frequency",
             "So C = (τ0 ÷ τ − 1) ÷ Ksv; demo values τ0 = 40 µs and Ksv = 0.25 L/mg (a real cap has its own calibration constants)",
             "Saturation % = C ÷ C saturated; fresh water at 20 °C and sea level holds about 9.09 mg/L",
             "Example: C = 8 mg/L, f = 5 kHz: τ0 ÷ τ = 1 + 0.25 × 8 = 3, τ = 13.3 µs, φ = atan(2π × 5000 × 13.3 µs) = 22.7°, saturation 88.0 %"],
    parts=[("Sensing cap", "Replaceable cap with the luminophore spot and a black optical isolation layer facing the water"),
           ("Blue LED", "Excites the luminophore with sine modulated light"),
           ("Red reference LED", "Gives a reference signal so drift in the optics and electronics is cancelled"),
           ("Photodiode and filter", "Detects only the red luminescence and its phase"),
           ("Temperature sensor", "Measures water temperature for quenching and solubility compensation")],
    uses=[("Wastewater aeration", "Controls blowers in aeration basins to hold the oxygen set point."),
          ("Aquaculture", "Monitors oxygen in fish tanks and ponds to start aerators in time."),
          ("Environmental monitoring", "Long term measurement in rivers, lakes and outfalls with little upkeep."),
          ("Boiler and process water", "Trace oxygen measurement in feed water with special low range caps.")],
    pros=["No oxygen consumption, so no minimum flow is needed past the tip", "No electrolyte or membrane to refill and no polarising time", "Stable calibration with long cap life in clean water"],
    cons=["The sensing cap ages with light exposure and must be replaced on schedule", "Response slows if the spot is coated with biofilm or oil", "Higher purchase cost than a simple galvanic probe"],
    tips=["Enter the correct salinity and barometric pressure in the transmitter; both change the mg/L reading even when the sensor is perfect.",
          "Check the sensor in water saturated air or in air above water for a quick 100 % saturation check before blaming the process.",
          "Clean the cap with a soft cloth and water only; solvents and brushes can damage the luminophore layer.",
          "Mount the probe at an angle in aeration tanks so air bubbles do not stick to the sensing spot."],
    faq=[("Does an optical DO sensor need flow past the tip?", "No. It does not consume oxygen, so it reads correctly in still water, unlike membrane electrochemical sensors that need a minimum flow."),
         ("Why is phase measured instead of light intensity?", "Phase depends on the decay time, which is not affected much by LED ageing, dirty windows or dye loss. Intensity would drift with all of these."),
         ("Why does temperature matter so much?", "Temperature changes both the quenching constant of the dye and how much oxygen water can hold. The transmitter compensates both using the built in temperature sensor."),
         ("How often should the sensing cap be changed?", "Follow the cap life given by the maker, usually counted in months of use. Signs of ageing are slow response and failure to reach 100 % in a saturation check.")],
    cal=[("analytical/dissolved-oxygen-saturation-calculator", "Dissolved Oxygen Saturation Calculator")],
    glo=[("dissolved-oxygen", "Dissolved Oxygen")],
    cmp=[],
    tool=[("tools/practice-tests/process-analyser-quiz", "Process Analyser Quiz"), ("downloads/procedures/dissolved-oxygen-analyser-calibration-sop", "Dissolved Oxygen Analyser Calibration SOP")],
    blog=("how-do-optical-dissolved-oxygen-sensors-work", "How do optical dissolved oxygen sensors work"))

SCENE = r"""
var T0=40,KSV=0.25,mol=[],cs=8,hits=[];for(var i=0;i<40;i++)mol.push({x:Math.random(),y:Math.random(),vx:Math.random()*2-1,vy:Math.random()*2-1});
function tau(c){return T0/(1+KSV*c);}
function upd(){var t=tau(P.c);o('tau',m(t,2)+' µs');o('ratio',m(T0/t,2));o('phi',m(Math.atan(2*Math.PI*P.fm*1000*t*1e-6)*180/Math.PI,1)+'°');o('sat',m(P.c/9.09*100,1)+' %');}
function step(dt){cs+=(P.c-cs)*Math.min(1,dt/0.5);var n=Math.round(clamp(cs/20,0,1)*38)+2;for(var i=0;i<mol.length;i++){var p=mol[i];p.on=i<n;p.x+=p.vx*dt*0.25;p.y+=p.vy*dt*0.25;if(p.x<0){p.x=0;p.vx*=-1;}if(p.x>1){p.x=1;p.vx*=-1;}if(p.y>1){p.y=1;p.vy*=-1;}if(p.y<0){p.y=0;p.vy=Math.abs(p.vy);if(p.on)hits.push({x:p.x,t:T});}}while(hits.length&&T-hits[0].t>0.5)hits.shift();}
function draw(){var t=tau(cs),phi=Math.atan(2*Math.PI*P.fm*1000*t*1e-6),amp=1/Math.sqrt(1+Math.pow(2*Math.PI*P.fm*1000*t*1e-6,2)),q=t/T0,w=T*2.2,b=0.5+0.5*Math.sin(w),r=0.5+0.5*Math.sin(w-phi);
L('Light waves slowed down; molecule count scaled to the reading',20,22,11,'#5b6576','left');
var wx=20,wy=210,ww=380,wh=130;rc(wx,wy,ww,wh,'#dbeafe');L('Water sample',wx+ww-8,wy+wh-10,11,'#1e40af','right',1);
mol.forEach(function(p){if(!p.on)return;var X=wx+12+p.x*(ww-24),Y=wy+14+p.y*(wh-28);ci(X-3,Y,3.4,'#dc2626');ci(X+3,Y,3.4,'#dc2626');});
var sx=110,sw=200;rc(sx-20,40,sw+40,164,'#334155',null,10);rc(sx,190,sw,14,'rgba(220,38,38,'+(0.25+0.7*q*r)+')','#7f1d1d');rc(sx,204,sw,4,'#111827');
hits.forEach(function(h){var X=wx+12+h.x*(ww-24);if(X>sx&&X<sx+sw)ci(X,206,6*(1-(T-h.t)/0.5),'rgba(250,204,21,0.8)');});
rc(sx+20,60,40,26,'#1e3a8a',null,4);ci(sx+40,96,9,'rgba(59,130,246,'+(0.3+0.7*b)+')','#93c5fd');L('LED',sx+40,73,11,'#fff','center',1);
C.strokeStyle='rgba(96,165,250,'+(0.3+0.6*b)+')';C.lineWidth=3;C.beginPath();C.moveTo(sx+44,104);C.lineTo(sx+90,186);C.stroke();
rc(sx+140,60,40,26,'#7f1d1d',null,4);L('PD',sx+160,73,11,'#fff','center',1);rc(sx+146,90,28,8,'#ef4444');
C.strokeStyle='rgba(248,113,113,'+(0.2+0.7*q*r)+')';C.lineWidth=3;C.beginPath();C.moveTo(sx+110,186);C.lineTo(sx+156,100);C.stroke();
rc(sx+86,120,28,50,'#64748b',null,4);L('T',sx+100,145,12,'#fff','center',1);
var gx=430,gy=56,gw=190,gh=230;rc(gx,gy,gw,gh,'#f8fafc','#e2e8f0',8);L('Light at the sensor',gx+10,gy+14,11,'#5b6576','left',1);
var mid1=gy+80,mid2=gy+170,A=34,cyc=2.2;ln(gx+10,mid1,gx+gw-10,mid1,'#e2e8f0',1);ln(gx+10,mid2,gx+gw-10,mid2,'#e2e8f0',1);
C.lineWidth=2.2;C.strokeStyle='#2563eb';C.beginPath();for(var k=0;k<=170;k++){var X=gx+10+k,ph=w-(170-k)/170*cyc*2*Math.PI;var Y=mid1-A*Math.sin(ph);if(k)C.lineTo(X,Y);else C.moveTo(X,Y);}C.stroke();
C.strokeStyle='#dc2626';C.beginPath();for(var k=0;k<=170;k++){var X=gx+10+k,ph=w-(170-k)/170*cyc*2*Math.PI;var Y=mid2-A*amp*Math.sin(ph-phi);if(k)C.lineTo(X,Y);else C.moveTo(X,Y);}C.stroke();
L('blue drive',gx+10,mid1-A-8,11,'#2563eb','left',1);L('red glow',gx+10,mid2-A-8,11,'#dc2626','left',1);
var pk=gx+10+170*(1-(((w-Math.PI/2)%(2*Math.PI)+2*Math.PI)%(2*Math.PI))/(cyc*2*Math.PI));var dx=170*phi/(cyc*2*Math.PI);ln(pk,mid1-A,pk,mid2+A,'#2563eb',1,[3,3]);ln(pk+dx,mid2-A*amp,pk+dx,mid2+A,'#dc2626',1,[3,3]);
rc(gx,300,gw,40,'#1a2333',null,6);L('φ '+m(phi*180/Math.PI,1)+'°',gx+10,320,13,'#fff','left',1);L(m(cs,1)+' mg/L',gx+gw-10,320,13,'#fbbf24','right',1);
mk(1,sx+8,96);mk(2,sx-30,197);mk(3,wx+ww-24,wy+20);mk(4,sx+192,73);mk(5,sx+126,145);mk(6,gx+gw-14,gy+14);}
"""
