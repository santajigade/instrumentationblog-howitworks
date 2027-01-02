PAGE = dict(
    slug="fiber-optic-temperature-sensor", grp="Temperature", name="Fiber Optic Temperature Sensor", kw="How a Fiber Optic Temperature Sensor Works",
    title="How a Fiber Optic Temperature Sensor Works: Animated Diagram",
    desc="How a fiber optic temperature sensor works, animated: a Bragg grating reflects one wavelength that moves about 10 pm per °C as the probe heats up.",
    h1="How a Fiber Optic Temperature Sensor Works",
    hero="Move the temperature slider and watch the reflected peak slide along the spectrum. Change the base Bragg wavelength and the interrogator resolution to see how sensitivity and temperature resolution follow.",
    quick="A fiber optic temperature sensor turns temperature into a change in light instead of a change in voltage or resistance. In the common Bragg grating type, a grating written inside the fiber core reflects one narrow wavelength, and that wavelength moves as the grating heats or cools.",
    intro=["A fiber optic temperature sensor carries no electrical signal to the measuring point, only light in a glass fiber. That makes it immune to electromagnetic interference and safe inside high voltage equipment, microwave heating and strong magnetic fields.",
           "The animation shows the fiber Bragg grating (FBG) type. Broadband light travels down the fiber, the grating reflects a narrow band centred on the Bragg wavelength, and an interrogator measures that wavelength to calculate temperature.",
           "Other fiber optic methods work on the same idea of reading temperature from light. Point sensors may use a gallium arsenide crystal or a fluorescent tip, and distributed systems read Raman scattered light along kilometres of fiber."],
    sliders=[("t", "Probe temperature", -40, 250, 85, 1, 0, "°C"), ("l0", "Bragg wavelength at 25 °C", 1510, 1590, 1550, 1, 0, "nm"),
             ("res", "Interrogator wavelength resolution", 0.5, 10, 1, 0.5, 1, "pm")],
    outs=[("sh", "Wavelength shift from 25 °C"), ("lb", "Reflected Bragg wavelength"), ("sens", "Sensitivity"), ("tr", "Temperature resolution")],
    legend=["Broadband light source", "Optical circulator", "Single mode optical fiber", "Fiber Bragg grating inside the probe", "Reflected Bragg peak on the spectrum", "Spectrometer and interrogator electronics"],
    steps=["The interrogator sends broadband infrared light, typically in the band around 1550 nm, into the fiber through an optical circulator.",
           "The light reaches the Bragg grating, a short section of the core where the refractive index changes in a regular pattern with period Λ.",
           "Reflections from every grating plane add up only at the Bragg wavelength λB = 2 n Λ, so a narrow peak returns while all other wavelengths pass through.",
           "When the probe heats up, the glass expands and its refractive index rises, so Λ and n both grow and the reflected peak moves to a longer wavelength.",
           "The circulator routes the returning light to a spectrometer, which finds the peak centre and converts the shift to temperature using the calibration of that grating."],
    formula=["Bragg wavelength λB = 2 × n × Λ (n = effective index of the core, Λ = grating period)",
             "Shift Δλ = λ0 × k × (T − 25 °C), where λ0 is the wavelength at 25 °C and k ≈ 6.5 × 10⁻⁶ per °C for a bare silica grating",
             "Sensitivity = λ0 × k, about 10 pm per °C near 1550 nm",
             "Temperature resolution = interrogator resolution ÷ sensitivity",
             "Example: λ0 = 1550 nm, T = 85 °C gives Δλ = 1550 × 6.5 × 10⁻⁶ × 60 = 0.6045 nm (604.5 pm), λB = 1550.60 nm, sensitivity 10.1 pm per °C and resolution 1 ÷ 10.1 ≈ 0.10 °C"],
    parts=[("Broadband light source", "Sends a wide band of infrared light into the fiber; some interrogators use a swept laser instead"),
           ("Optical circulator or coupler", "Sends source light towards the probe and routes reflected light to the detector"),
           ("Optical fiber", "Glass single mode fiber that carries light to the measuring point with no electrical signal"),
           ("Fiber Bragg grating probe", "Grating written into the core and packaged loose in a tube so strain does not disturb the reading"),
           ("Interrogator", "Spectrometer and processor that find the peak wavelength and convert it to temperature")],
    uses=[("Transformer windings", "Direct hot spot measurement inside the windings of power transformers, where metal sensors are not allowed."),
          ("High voltage and motors", "Stator and busbar temperature in generators, motors and switchgear with no insulation problem."),
          ("Microwave and RF heating", "Temperature inside microwave dryers, RF heating and MRI rooms where metal probes would heat or disturb the field."),
          ("Long assets", "Several gratings on one fiber, or distributed sensing, monitor pipelines, cables and tunnels over long lengths.")],
    pros=["Immune to electromagnetic interference and fully electrically insulating", "Many gratings can be read on one fiber at different wavelengths", "Small, light probe that is intrinsically safe in hazardous areas when the optical power is within limits"],
    cons=["Interrogators cost more than ordinary temperature transmitters", "A grating also responds to strain, so the probe must keep the fiber strain free or compensate", "Standard gratings fade at high temperature, so hot processes need special regenerated or sapphire gratings"],
    tips=["Keep fiber bends wider than the minimum bend radius of the cable; tight bends cause losses that can hide the peak.",
          "Clean every optical connector with a proper fiber cleaner before mating; dust on the end face is the most common cause of a weak signal.",
          "When several gratings share one fiber, check that their wavelength windows do not overlap across the full temperature range.",
          "Use the calibration data supplied for each probe; do not assume the typical 10 pm per °C value for accurate work."],
    faq=[("What is a fiber Bragg grating?", "It is a short section of optical fiber whose core has a regular pattern of refractive index changes. It reflects a narrow band of light centred on the Bragg wavelength and passes all other wavelengths."),
         ("How much does the Bragg wavelength change with temperature?", "A bare silica grating near 1550 nm shifts roughly 10 pm per °C. The exact figure depends on the fiber and packaging, so each probe is calibrated."),
         ("Why are fiber optic sensors used in transformers?", "The glass fiber is an electrical insulator and carries no current, so it can sit directly in the winding at high voltage. It also ignores the strong magnetic field that would disturb an electrical sensor."),
         ("What is the difference between an FBG sensor and a DTS system?", "An FBG measures at the points where gratings are written. A distributed temperature sensing (DTS) system reads Raman backscatter from ordinary fiber and gives a temperature profile along its whole length.")],
    cal=[("temperature/sensor-response-time-calculator", "Sensor Response Time Calculator"), ("temperature/temperature-transmitter-calculator", "Temperature Transmitter Calculator")],
    glo=[("temperature-terms", "Temperature Terms"), ("response-time", "Response Time")],
    cmp=[("rtd-vs-thermocouple", "RTD vs Thermocouple")],
    tool=[("tools/practice-tests/temperature-measurement-quiz", "Temperature Measurement Quiz")],
    blog=("fiber-optic-temperature-sensors", "Fiber optic temperature sensors"))

SCENE = r"""
var K=6.5e-6,fw=[],bk=[],tx=[],em=0;
function lb(){return P.l0*(1+K*(P.t-25));}
function sens(){return P.l0*K*1000;}
function upd(){var d=P.l0*K*(P.t-25)*1000;o('sh',m(d,1)+' pm');o('lb',m(lb(),2)+' nm');o('sens',m(sens(),1)+' pm per °C');o('tr',m(P.res/sens(),2)+' °C');}
function hue(f){return 'hsl('+Math.round(280-f*280)+',85%,50%)';}
function tcol(){var f=clamp((P.t+40)/290,0,1);return 'rgb('+Math.round(60+190*f)+','+Math.round(120-60*f)+','+Math.round(220-180*f)+')';}
function step(dt){em+=dt;while(em>0.09){em-=0.09;fw.push([200,Math.random()]);}
var G=430;for(var i=fw.length-1;i>=0;i--){var p=fw[i];p[0]+=dt*140;if(p[0]>=G&&p[0]-dt*140<G){if(Math.abs(p[1]-0.5)<0.09){bk.push([G]);fw.splice(i,1);continue;}}if(p[0]>600)fw.splice(i,1);}
for(var j=bk.length-1;j>=0;j--){var b=bk[j];if(b[0]>172)b[0]-=dt*140;else{b.push(1);tx.push([172,118]);bk.splice(j,1);}}
for(var k=tx.length-1;k>=0;k--){tx[k][1]+=dt*80;if(tx[k][1]>178)tx.splice(k,1);}}
function draw(){
L('Light speed slowed, grating period drawn much larger than real',20,22,11,'#5b6576','left');
rc(20,44,190,196,'#1a2333',null,10);L('Interrogator',115,60,12,'#fff','center',1);
rc(32,92,72,36,'#334155','#64748b',6);L('Source',68,104,11,'#fde68a','center',1);var sg=C.createLinearGradient(38,0,98,0);sg.addColorStop(0,'#8b5cf6');sg.addColorStop(0.5,'#22c55e');sg.addColorStop(1,'#ef4444');rc(38,114,60,8,sg,null,2);
ln(104,110,158,110,'#fbbf24',2);ci(172,110,14,'#475569','#cbd5e1',2);C.strokeStyle='#fde68a';C.lineWidth=1.5;C.beginPath();C.arc(172,110,8,-2.2,1.2);C.stroke();
ln(172,124,172,180,'#fbbf24',2);rc(40,180,160,48,'#0f172a','#64748b',6);L('Spectrometer',120,192,11,'#cbd5e1','center',1);L('λB '+m(lb(),2)+' nm',120,208,12,'#fbbf24','center',1);L('T '+m(P.t,1)+' °C',120,222,11,'#86efac','center',1);
ln(186,110,620,110,'#94a3b8',4);ln(186,110,620,110,'#e2e8f0',1.5);L('Single mode fiber',300,92,11,'#5b6576','center',1);
var hc=tcol();rc(400,78,200,64,'rgba(0,0,0,0)',hc,12);C.globalAlpha=0.16;rc(400,78,200,64,hc,null,12);C.globalAlpha=1;L('Probe at '+m(P.t,0)+' °C',500,154,12,'#1a2333','center',1);
for(var w=0;w<5;w++){var wx=415+w*40,ph=T*3+w;C.strokeStyle=hc;C.lineWidth=1.5;C.beginPath();for(var y=80;y<102;y+=2){var xx=wx+3*Math.sin(ph+y*0.4);if(y==80)C.moveTo(xx,y);else C.lineTo(xx,y);}C.stroke();}
var pd=7*(1+(P.t-25)/700);for(var x=430;x<430+pd*11;x+=pd)ln(x,102,x,118,'#6b3fb0',2);
fw.forEach(function(p){ci(p[0],106,2.6,hue(p[1]));});bk.forEach(function(b){ci(b[0],115,3.4,'#d9622b','#fff',1);});tx.forEach(function(p){ci(p[0],p[1],3,'#d9622b');});
var gx0=250,gx1=620,gy0=190,gy1=320,wl=P.l0-1,wr=P.l0+2.5,X=function(l){return gx0+(gx1-gx0)*(l-wl)/(wr-wl);};
rc(gx0,gy0,gx1-gx0,gy1-gy0,'#f8fafc','#e2e8f0');L('Reflected spectrum seen by the spectrometer',gx0,gy0-10,11,'#1a2333','left',1);
ln(gx0,gy1-14,gx1,gy1-14,'#cbd5e1',1.5,[4,3]);L('input band',gx1-6,gy1-22,11,'#94a3b8','right');
function pk(c,col,dash,a){C.strokeStyle=col;C.lineWidth=2;C.setLineDash(dash);C.beginPath();for(var px=gx0;px<=gx1;px+=1.5){var l=wl+(px-gx0)/(gx1-gx0)*(wr-wl),y=gy1-14-a*Math.exp(-Math.pow((l-c)/0.09,2));if(px==gx0)C.moveTo(px,y);else C.lineTo(px,y);}C.stroke();C.setLineDash([]);}
pk(P.l0,'#94a3b8',[4,4],96);var a=92+4*Math.sin(T*5);pk(lb(),'#d9622b',[],a);
var xb=X(lb()),x0=X(P.l0);L('25 °C',x0,gy0+10,11,'#5b6576','center',1);L('λB',clamp(xb,gx0+14,gx1-14),gy1-a-24,12,'#d9622b','center',1);
if(Math.abs(xb-x0)>12)ar(x0,gy1-50,clamp(xb,gx0+4,gx1-4)+(xb>x0?-6:6),gy1-50,'#d9622b',1.5);
L(m(wl,1)+' nm',gx0+4,gy1+12,11,'#5b6576','left');L(m(wr,1)+' nm',gx1,gy1+12,11,'#5b6576','right');
L('Δλ = λ0 × k × (T − 25)',30,262,12,'#1a2333','left',1);L('k ≈ 6.5 × 10⁻⁶ per °C',30,282,11,'#5b6576','left');L('Shift '+m(P.l0*K*(P.t-25)*1000,1)+' pm',30,302,12,'#d9622b','left',1);L('Sensitivity '+m(sens(),1)+' pm per °C',30,322,11,'#1a2333','left');
mk(1,32,86);mk(2,196,128);mk(3,260,124);mk(4,470,130);mk(5,clamp(xb,gx0+14,gx1-14)+20,gy1-a-10);mk(6,200,186);}
"""
