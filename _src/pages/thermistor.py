PAGE = dict(
    slug="thermistor", grp="Temperature", name="NTC Thermistor", kw="How an NTC Thermistor Works",
    title="How an NTC Thermistor Works: Animated Diagram and Formula",
    desc="How an NTC thermistor works, animated: resistance falls steeply as temperature rises, a divider turns it into a voltage and the Beta equation gives temperature.",
    h1="How an NTC Thermistor Works",
    hero="Change the temperature and the Beta value of the thermistor. Watch the resistance fall along its curve, the divider voltage change at the ADC and the sensitivity shrink as the sensor gets hotter.",
    quick="An NTC thermistor is a resistor made of sintered metal oxide whose resistance falls sharply as temperature rises. A circuit measures that resistance, usually with a voltage divider, and the Beta or Steinhart Hart equation converts it back to temperature.",
    intro=["NTC stands for negative temperature coefficient: as the sensor heats up, its resistance goes down. A common part has 10 kΩ at 25 °C and changes by roughly 4 % per degree near room temperature, about ten times more than a Pt100.",
           "The body is a small bead, disc or chip of pressed and fired metal oxides such as manganese, nickel and cobalt oxides. In this semiconductor material more charge carriers are freed as temperature rises, so the material conducts better.",
           "Because the change is large but strongly non linear, the reading is converted with an equation rather than a straight line. Thermistors are cheap and fast, so they are found in HVAC sensors, motor windings, battery packs, electronics and many OEM instruments."],
    sliders=[("t", "Temperature at the thermistor", -40, 150, 50, 1, 0, "°C"), ("b", "Beta value B25/85", 3000, 4500, 3950, 10, 0, "K")],
    outs=[("r", "Thermistor resistance (R25 = 10 kΩ)"), ("a", "Sensitivity α at this temperature"), ("v", "Divider output, 5 V supply and 10 kΩ fixed"), ("p", "Power dissipated in the thermistor")],
    legend=["Process liquid around the probe", "NTC bead sealed in the probe tip", "Close up: metal oxide ceramic and free carriers", "Fixed 10 kΩ resistor of the divider", "ADC input reading V out", "Resistance against temperature curve"],
    steps=["The thermistor bead sits in the probe tip and takes up the temperature of the medium around it.",
           "Heat frees more charge carriers in the metal oxide ceramic, so its resistance falls steeply and non linearly.",
           "A fixed resistor and the thermistor form a voltage divider across a stable supply, so the resistance becomes a voltage.",
           "An ADC or transmitter reads the voltage and works out the thermistor resistance from the divider ratio.",
           "The Beta or Steinhart Hart equation converts resistance to temperature, which is then displayed, controlled or sent as 4 to 20 mA."],
    formula=["Beta equation: R T = R25 × e^(B × (1 ÷ T − 1 ÷ T25)), with T in kelvin and T25 = 298.15 K",
             "Inverse: T = 1 ÷ (1 ÷ T25 + ln(R T ÷ R25) ÷ B); Steinhart Hart for wider ranges: 1 ÷ T = A + B × ln R + C × (ln R)³",
             "Sensitivity: α = −B ÷ T² per kelvin, about −4.4 % per °C at 25 °C when B = 3950 K",
             "Divider: V out = V s × R T ÷ (R T + R fixed), here V s = 5 V and R fixed = 10 kΩ",
             "Example: 50 °C = 323.15 K, B = 3950 K: R = 10 × e^(3950 × (0.0030945 − 0.0033540)) = 10 × e^(−1.025) = 3.59 kΩ; V out = 5 × 3.59 ÷ 13.59 = 1.32 V; α = −3950 ÷ 323.15² = −3.78 % per °C"],
    parts=[("Thermistor element", "Bead, disc or chip of sintered metal oxide with two leads, rated by R25 and its B value"),
           ("Encapsulation and probe", "Glass, epoxy or a stainless sheath that protects the element and sets its response time"),
           ("Fixed resistor", "Precision resistor that forms the divider or bridge with the thermistor"),
           ("Reference supply", "Stable voltage, often the same reference used by the ADC so supply drift cancels"),
           ("ADC and linearisation", "Measures the voltage and applies the Beta or Steinhart Hart equation, or a lookup table")],
    uses=[("HVAC and building automation", "Room, duct and chilled water temperature sensors on controllers."),
          ("Motor and transformer protection", "Thermistors embedded in windings trip the drive or relay on overheating."),
          ("Battery and electronics", "Cell temperature in battery packs and heat sink temperature in drives and power supplies."),
          ("Inrush current limiting", "A power NTC starts cold with high resistance and drops once it warms up.")],
    pros=["Very high sensitivity, so small temperature changes are easy to see", "Small size and fast response", "Low cost and simple two wire connection; lead resistance matters little at 10 kΩ"],
    cons=["Strongly non linear, so it needs an equation or table", "Narrower range than RTDs and thermocouples, usually up to about 150 °C for epoxy types", "Parts are not as interchangeable as standard Pt100 sensors unless a tight tolerance grade is bought"],
    tips=["Always take R25 and B from the sensor data sheet; a 10 kΩ part with B 3435 K and one with B 3950 K read very differently away from 25 °C.",
          "Choose the fixed resistor close to the thermistor resistance at the middle of the working range to get the best resolution.",
          "Keep the excitation current low; a thermistor heats itself and reads high when the power is too large for its dissipation constant.",
          "An open circuit reads as extreme cold and a short reads as extreme heat, so set alarm limits outside the real range to catch wiring faults."],
    faq=[("What does NTC mean?", "Negative temperature coefficient. The resistance goes down as the temperature goes up, the opposite of a metal RTD."),
         ("What is the B value of a thermistor?", "It is a constant that describes how steep the resistance curve is, calculated from the resistance at two temperatures such as 25 °C and 85 °C. A larger B gives a steeper curve."),
         ("How do I test an NTC thermistor?", "Measure its resistance with a multimeter at a known temperature and compare it with the data sheet table. Warming it in your hand should make the reading fall."),
         ("What is the difference between an NTC thermistor and an RTD?", "An RTD is a metal resistor with a small, nearly linear positive change. An NTC thermistor is a ceramic semiconductor with a large, non linear negative change and a narrower range.")],
    cal=[("temperature/ntc-thermistor-calculator", "NTC Thermistor Calculator"), ("electronics/wheatstone-bridge-calculator", "Wheatstone Bridge Calculator")],
    glo=[("ntc-thermistor", "NTC Thermistor"), ("temperature-transmitter", "Temperature Transmitter")],
    cmp=[("rtd-vs-thermistor", "RTD vs Thermistor")],
    tool=[("tools/practice-tests/temperature-measurement-quiz", "Temperature Measurement Quiz")],
    blog=("ntc-ptc-thermistor-working", "NTC and PTC thermistor working"))

SCENE = r"""
var T25=298.15,R25=10,VS=5,RF=10,tt=50,cr=[];for(var i=0;i<40;i++)cr.push([Math.random(),Math.random(),Math.random()*6.28]);
function RT(t,b){return R25*Math.exp(b*(1/(t+273.15)-1/T25));}
function upd(){var r=RT(P.t,P.b),k=P.t+273.15,v=VS*r/(r+RF),i=VS/(r+RF);o('r',(r>=100?m(r,0):r>=10?m(r,1):m(r,2))+' kΩ');o('a',m(-P.b/(k*k)*100,2)+' % per °C');o('v',m(v,3)+' V');o('p',m(i*i*r,2)+' mW');}
function step(dt){tt+=(P.t-tt)*Math.min(1,dt/1.2);}
function col(t){var u=clamp((t+40)/190,0,1);return 'rgba('+Math.round(96+159*u)+','+Math.round(165-90*u)+','+Math.round(250-180*u)+',0.85)';}
function draw(){var u=clamp((tt+40)/190,0,1),r=RT(tt,P.b),v=VS*r/(r+RF),g=0.5+0.5*Math.sin(T*6);
L('Carrier motion drawn for illustration',20,22,11,'#5b6576','left');
rc(24,150,150,190,'#e2e8f0','#64748b',6);wave(30,168,176,334,col(tt));L(m(tt,0)+' °C',99,318,12,'#fff','center',1);
rc(92,60,14,240,'#cbd5e1','#475569',4);ci(99,286,8,'#7c2d12','#1a2333',1.5);ln(97,70,97,280,'#dc2626',1.5);ln(101,70,101,280,'#334155',1.5);
L('Probe',122,70,11,'#1a2333','left',1);
ln(99,60,99,48,'#334155',2);ln(99,48,422,48,'#dc2626',2.5);ln(422,48,422,187,'#dc2626',2.5);ln(422,187,460,187,'#dc2626',2.5);ln(99,300,99,300,'#334155',1);
rc(212,96,200,150,'#f8fafc','#cbd5e1',8);L('Metal oxide close up',220,110,11,'#5b6576','left',1);
for(var a=0;a<5;a++)for(var b2=0;b2<3;b2++){ci(236+a*38,140+b2*34,6,'#a8a29e','#57534e',1);}
var nf=Math.round(6+28*u);for(var k=0;k<nf;k++){var c=cr[k],sp=30+60*u,px=216+((c[0]*192+T*sp*(0.6+c[1]))%192),py=124+c[1]*90+4*Math.sin(T*5+c[2]);ci(px,py,2.6,'#1e63b8');}
L(u>0.6?'Hot: many free carriers, low R':u<0.3?'Cold: few free carriers, high R':'More heat frees more carriers',312,236,11,'#1a2333','center');
var X=470,Y0=40;L('Divider',X+70,Y0,11,'#5b6576','center',1);L('+5 V',X,Y0+16,12,'#b91c1c','center',1);ln(X,Y0+24,X,Y0+40,'#334155',2);
rc(X-10,Y0+40,20,46,'#fde68a','#a8620a',3);L('10 kΩ',X+16,Y0+63,11,'#1a2333','left',1);ln(X,Y0+86,X,Y0+108,'#334155',2);
ci(X,Y0+108,4,'#1a2333');ln(X,Y0+108,X+70,Y0+108,'#334155',2);ln(X,Y0+108,X,Y0+124,'#334155',2);
rc(X-10,Y0+124,20,46,'#fecaca','#b91c1c',3);ln(X-14,Y0+166,X+14,Y0+128,'#b91c1c',1.5);L('NTC',X+16,Y0+147,11,'#b91c1c','left',1);
ln(X,Y0+170,X,Y0+186,'#334155',2);ln(X-12,Y0+186,X+12,Y0+186,'#334155',2.5);ln(X-7,Y0+191,X+7,Y0+191,'#334155',2);
var i=VS/(r+RF);C.setLineDash([3,7]);C.lineDashOffset=-T*(10+60*clamp(i/0.5,0,1));ln(X+3,Y0+26,X+3,Y0+184,'#1e63b8',2,[3,7]);C.setLineDash([]);C.lineDashOffset=0;
rc(X+70,Y0+88,90,48,'#1a2333',null,8);L('ADC',X+115,Y0+100,11,'#cbd5e1','center',1);L(m(v,3)+' V',X+115,Y0+120,13,'#fbbf24','center',1);
L('R '+(r>=10?m(r,1):m(r,2))+' kΩ',X+115,Y0+156,12,'#b91c1c','center',1);ci(X+152,Y0+96,4,'rgba(34,197,94,'+(0.4+0.6*g)+')');
var gx0=262,gx1=620,gy0=268,gy1=338,lo=0,hi=Math.log10(1000),TX=function(t){return gx0+(t+40)/190*(gx1-gx0);},TY=function(rr){return gy1-(Math.log10(Math.max(rr,0.1))+1)/(hi+1)*(gy1-gy0);};
rc(gx0,gy0,gx1-gx0,gy1-gy0,'#f8fafc','#e2e8f0');C.strokeStyle='#b02a52';C.lineWidth=2;C.beginPath();for(var t=-40;t<=150;t+=5){var XX=TX(t),YY=TY(RT(t,P.b));if(t>-40)C.lineTo(XX,YY);else C.moveTo(XX,YY);}C.stroke();
L('R, kΩ (log scale)',gx0,gy0-10,11,'#b02a52','left',1);L('t from −40 to 150 °C',gx1,gy0-10,11,'#5b6576','right');L('1000',gx0-4,gy0+4,11,'#5b6576','right');L('0.1',gx0-4,gy1-2,11,'#5b6576','right');
var px=TX(tt),py=TY(r);ln(px,py,px,gy1,'#b02a52',1,[3,3]);ci(px,py,5+g,'#b02a52','#fff',2);
mk(1,48,166);mk(2,124,286);mk(3,398,110);mk(4,X-26,Y0+63);mk(5,X+115,Y0+76);mk(6,gx0+14,gy0+14);}
"""
