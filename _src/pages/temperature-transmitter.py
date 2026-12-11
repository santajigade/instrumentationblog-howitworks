PAGE = dict(
    slug="temperature-transmitter", grp="Temperature", name="Temperature Transmitter", kw="How a Temperature Transmitter Works",
    title="How a Temperature Transmitter Works: Animated Diagram and Formula",
    desc="How a temperature transmitter works, animated: a Pt100 signal is read, linearised, scaled to the set range and sent as 4 to 20 mA on a two wire loop.",
    h1="How a Temperature Transmitter Works",
    hero="Change the process temperature and the lower and upper range values. Watch the transmitter turn the Pt100 resistance into a 4 to 20 mA loop current and see the output saturate when the temperature leaves the set range.",
    quick="A temperature transmitter reads a weak sensor signal, such as a Pt100 resistance or a thermocouple millivolt, converts it to temperature and scales it to a set range. It then sends that value as a 4 to 20 mA current on a two wire loop, often with HART digital data on top.",
    intro=["An RTD or thermocouple gives a small signal that is easily spoiled by long cable runs, electrical noise and lead resistance. A temperature transmitter sits close to the sensor, often inside the connection head, and turns that signal into a robust current that can travel hundreds of metres to the DCS or PLC.",
           "Inside, an input stage and an analogue to digital converter measure the sensor, a microprocessor linearises it with the standard curve and applies the configured range. An output stage then regulates the loop current between 4 and 20 mA in proportion to the temperature.",
           "Most field units are loop powered, so the same two wires carry the supply and the signal. Diagnostics watch the sensor all the time and drive the output to a defined alarm level if a wire breaks or the sensor shorts."],
    sliders=[("t", "Process temperature", -50, 450, 150, 1, 0, "°C"), ("lrv", "Lower range value LRV", -50, 100, 0, 5, 0, "°C"), ("urv", "Upper range value URV", 150, 500, 200, 5, 0, "°C")],
    outs=[("r", "Pt100 resistance at the input"), ("pc", "Temperature as percent of range"), ("ma", "Loop current output"), ("v", "Voltage across the 250 Ω input resistor")],
    legend=["Process pipe, thermowell and Pt100 element", "Three sensor wires into the transmitter", "Input stage and analogue to digital converter", "Microprocessor: linearise and apply range", "Output stage: loop current regulator", "24 V DC loop power supply", "250 Ω resistor at the DCS analog input", "Output graph: mA against temperature"],
    steps=["The transmitter passes a small excitation current through the Pt100 and measures the voltage, or measures the thermocouple millivolts and its own terminal temperature for cold junction compensation.",
           "The analogue to digital converter turns the measured value into a number with high resolution.",
           "The microprocessor converts resistance or millivolts to temperature using the IEC 60751 or IEC 60584 tables.",
           "It applies the configured range, so the lower range value becomes 0 % and the upper range value becomes 100 %.",
           "The output stage sets the loop current between 4 and 20 mA, and the DCS reads it as a voltage across its input resistor and scales it back to temperature."],
    formula=["Output current: I = 4 + 16 × (t − LRV) ÷ (URV − LRV) mA",
             "Pt100 input: R t = 100 × (1 + A × t + B × t²) with A = 3.9083 × 10⁻³ and B = −5.775 × 10⁻⁷ (IEC 60751, 0 °C and above)",
             "Voltage at the DCS: V = I × 250 Ω, so 4 to 20 mA becomes 1 to 5 V",
             "NAMUR NE43: normal signal 3.8 to 20.5 mA; a sensor fault drives the output to 3.6 mA or below, or 21 mA or above",
             "Example: range 0 to 200 °C, t = 150 °C: R = 157.33 Ω, 75 % of range, I = 4 + 16 × 0.75 = 16.00 mA and V = 16 mA × 250 Ω = 4.00 V"],
    parts=[("Sensor input terminals", "Accept a 2, 3 or 4 wire RTD or a thermocouple pair"),
           ("Input stage and ADC", "Excites the sensor and converts the small signal to a digital value"),
           ("Microprocessor", "Linearises the signal, compensates the cold junction and applies the range and damping"),
           ("Output stage", "Regulates the 4 to 20 mA loop current and carries HART if fitted"),
           ("Isolation and protection", "Separates sensor and loop circuits and protects against surges and reverse polarity")],
    uses=[("Head mounted measurement", "Transmitter in the connection head right on top of the thermowell."),
          ("Rail mounted in a panel", "DIN rail units in a marshalling cabinet that receive sensor cables from the field."),
          ("Field mounted with display", "Housings with a local indicator for reactors, columns and heat exchangers."),
          ("Multi point and safety loops", "Dual input units for sensor backup and certified units for safety instrumented functions.")],
    pros=["Turns a weak sensor signal into a noise resistant 4 to 20 mA current", "Range, sensor type and damping can be set without changing hardware", "Sensor diagnostics drive the output to a known alarm level on a fault"],
    cons=["Adds a component that needs power, configuration and calibration", "A wrong range or sensor type setting gives a wrong reading that looks plausible", "Head mounted units are exposed to the process heat and vibration"],
    tips=["Match the sensor type and wire count in the configuration to the actual sensor; a 3 wire Pt100 set as 2 wire reads high.",
          "Check the burnout direction setting; choose upscale or downscale so the control loop goes to a safe state on sensor failure.",
          "Calibrate the transmitter with a resistance or millivolt source at the input and a meter in the loop, and check the sensor separately.",
          "Keep the loop supply high enough: the transmitter needs its minimum terminal voltage even at 20 mA with all loop resistance included."],
    faq=[("Why use a transmitter instead of wiring the RTD to the DCS?", "A 4 to 20 mA current is not affected by cable resistance and resists noise, so it can run long distances. The transmitter also removes lead errors and gives sensor diagnostics."),
         ("What is LRV and URV?", "They are the lower and upper range values. The transmitter sends 4 mA at the LRV and 20 mA at the URV, with a straight line in between."),
         ("What happens when the temperature goes out of range?", "The output follows past 4 or 20 mA a little and then stops at the saturation limits, 3.8 and 20.5 mA under NAMUR NE43. Values beyond 3.6 or 21 mA are kept for sensor faults."),
         ("Can one transmitter take both RTD and thermocouple?", "Most universal transmitters accept RTD, thermocouple, resistance and millivolt inputs. The sensor type is chosen in the configuration.")],
    cal=[("temperature/temperature-transmitter-calculator", "Temperature Transmitter Calculator"), ("temperature/rtd-calculator", "RTD Calculator"), ("instrumentation-signal/loop-power-supply-calculator", "Loop Power Supply Calculator")],
    glo=[("temperature-transmitter", "Temperature Transmitter"), ("two-wire-transmitter", "Two Wire Transmitter"), ("namur-ne43", "NAMUR NE43")],
    cmp=[("rtd-vs-thermocouple", "RTD vs Thermocouple"), ("4-20-ma-vs-0-10-v", "4 to 20 mA vs 0 to 10 V")],
    tool=[("tools/practice-tests/rtd-and-thermocouple-quiz", "RTD and Thermocouple Quiz")],
    blog=("what-is-a-temperature-transmitter", "What is a temperature transmitter"))

SCENE = r"""
var A=3.9083e-3,B=-5.775e-7,CC=-4.183e-12,tt=150,parts=[],dots=0;for(var i=0;i<16;i++)parts.push([Math.random()*230,Math.random()]);
function R(t){var r=100*(1+A*t+B*t*t);if(t<0)r+=100*CC*(t-100)*t*t*t;return r;}
function mA(t){var p=(t-P.lrv)/(P.urv-P.lrv);return clamp(4+16*p,3.8,20.5);}
function upd(){var p=(P.t-P.lrv)/(P.urv-P.lrv)*100,i=mA(P.t);o('r',m(R(P.t),2)+' Ω');o('pc',m(p,1)+' %'+(p<0||p>100?' (outside range)':''));o('ma',m(i,2)+' mA'+(i<=3.8?' (low saturation)':i>=20.5?' (high saturation)':''));o('v',m(i*0.25,2)+' V');}
function step(dt){tt+=(P.t-tt)*Math.min(1,dt/1.2);dots+=dt*mA(tt)*6;parts.forEach(function(p){p[0]+=dt*60;if(p[0]>230)p[0]-=230;});}
function col(t){var u=clamp((t+50)/500,0,1);return 'rgba('+Math.round(110+145*u)+','+Math.round(170-100*u)+','+Math.round(245-180*u)+',0.85)';}
function draw(){var i=mA(tt),pc=(tt-P.lrv)/(P.urv-P.lrv);
L('Current dots move faster as the loop current rises',20,22,11,'#5b6576','left');
pipe(14,250,296,22,col(tt));parts.forEach(function(p){ci(14+p[0],282+p[1]*28,2.5,'rgba(255,255,255,0.8)');});L(m(tt,0)+' °C',200,296,12,'#fff','center',1);
rc(62,206,14,104,'#cbd5e1','#475569',3);rc(65,290,8,18,'#fde68a','#a8620a',2);
rc(24,44,240,162,'#1a2333',null,10);L('Two wire temperature transmitter',144,58,12,'#fff','center',1);
var bl=[[34,'Input ADC','R '+m(R(tt),2)+' Ω'],[114,'CPU',m(tt,1)+' °C'],[194,'Output',m(i,2)+' mA']];
bl.forEach(function(b,k){var cx=b[0]+(k==2?30:35);rc(b[0],76,k==2?60:70,60,'#2b3a52','#64748b',6);L(b[1],cx,96,12,'#e2e8f0','center',1);L(b[2],cx,118,11,'#fbbf24','center',1);});
ar(104,106,112,106,'#94a3b8',1.5);ar(184,106,192,106,'#94a3b8',1.5);
for(var k=0;k<2;k++){var px=104+((T*12+k*5)%10);ci(px-2,100,2,'#facc15');ci(px+78,100,2,'#facc15');}
var wc=['#dc2626','#dc2626','#e2e8f0'];for(var k=0;k<3;k++){ln(64+k*5,206,64+k*5,136,wc[k],2);}
L('Linearise, then scale to range',172,156,11,'#cbd5e1','center');L('Range '+m(P.lrv,0)+' to '+m(P.urv,0)+' °C',170,180,11,'#cbd5e1','center');
ln(264,86,600,86,'#334155',2.5);ln(264,186,600,186,'#334155',2.5);ln(600,86,600,186,'#334155',2.5);
rc(470,46,160,166,'#f8fafc','#94a3b8',8);L('DCS analog input',480,60,11,'#5b6576','left',1);
ln(264,86,600,86,'#334155',2.5);ln(264,186,600,186,'#334155',2.5);
rc(320,70,92,32,'#1e63b8',null,6);L('24 V DC',366,86,12,'#fff','center',1);L('+',326,62,12,'#1a2333','left',1);L('−',406,62,12,'#1a2333','right',1);
rc(590,104,20,58,'#fff',null);C.strokeStyle='#a8620a';C.lineWidth=2;C.beginPath();C.moveTo(600,104);for(var k=0;k<6;k++){C.lineTo(k%2?592:608,110+k*9);}C.lineTo(600,162);C.stroke();ln(600,86,600,104,'#334155',2.5);ln(600,162,600,186,'#334155',2.5);L('250 Ω',586,170,11,'#a8620a','right',1);
L(m(i,2)+' mA',480,112,15,'#1a2333','left',1);L(m(i*0.25,2)+' V',480,134,13,'#1e63b8','left',1);var pv=P.lrv+(i-4)/16*(P.urv-P.lrv);L('PV '+m(pv,1)+' °C',480,156,12,'#1d7a46','left',1);
L(i<=3.8?'Low saturation':i>=20.5?'High saturation':'In range',480,198,11,i<=3.8||i>=20.5?'#b02a52':'#1d7a46','left',1);
var path=[[600,186],[600,86],[264,86],[264,186],[600,186]],seg=[100,336,100,336],tot=872;for(var k=0;k<24;k++){var d=(dots+k*tot/24)%tot,j=0;while(d>seg[j]){d-=seg[j];j++;}var a=path[j],b=path[j+1],u=d/seg[j];var x=a[0]+(b[0]-a[0])*u,y=a[1]+(b[1]-a[1])*u;if(x>=264&&!(y==86&&x>318&&x<414))ci(x,y,3,'#1e63b8');}
var gx0=300,gx1=620,gy0=238,gy1=336,X=function(t){return gx0+(t+50)/550*(gx1-gx0);},Y=function(c){return gy1-(c-2)/20*(gy1-gy0);};
rc(gx0,gy0,gx1-gx0,gy1-gy0,'#f8fafc','#e2e8f0');ln(gx0,Y(4),gx1,Y(4),'#cbd5e1',1,[3,3]);ln(gx0,Y(20),gx1,Y(20),'#cbd5e1',1,[3,3]);
C.strokeStyle='#1e63b8';C.lineWidth=2.2;C.beginPath();for(var t=-50;t<=500;t+=5){var x=X(t),y=Y(mA(t));if(t>-50)C.lineTo(x,y);else C.moveTo(x,y);}C.stroke();
L('mA',gx0+4,gy0-10,11,'#1e63b8','left',1);L('t from −50 to 500 °C',gx1,gy0-10,11,'#5b6576','right');L('20',gx0-4,Y(20),11,'#5b6576','right');L('4',gx0-4,Y(4),11,'#5b6576','right');
var g=0.5+0.5*Math.sin(T*6),px=X(tt),py=Y(i);ln(px,py,px,gy1,'#1e63b8',1,[3,3]);ci(px,py,5+g,'#d9622b','#fff',2);
mk(1,120,318);mk(2,92,180);mk(3,96,76);mk(4,176,76);mk(5,250,76);mk(6,366,120);mk(7,620,124);mk(8,gx1-14,gy0+14);}
"""
