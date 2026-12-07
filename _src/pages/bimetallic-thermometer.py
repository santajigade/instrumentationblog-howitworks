PAGE = dict(
    slug="bimetallic-thermometer", grp="Temperature", name="Bimetallic Thermometer", kw="How a Bimetallic Thermometer Works",
    title="How a Bimetallic Thermometer Works: Animated Diagram and Formula",
    desc="How a bimetallic thermometer works, animated: a helical bimetal coil in the stem twists as it heats and turns the dial pointer through a shaft.",
    h1="How a Bimetallic Thermometer Works",
    hero="Change the process temperature and the length of the bimetal coil. Watch the coil twist inside the stem, the pointer follow with a small lag, and see how a longer coil spreads the dial scale.",
    quick="A bimetallic thermometer uses a strip made of two metals with different expansion rates bonded together and wound into a helix. When the temperature rises the strip tries to curl, the helix twists, and a shaft carries that twist to the pointer on the dial.",
    intro=["A bimetal strip is two thin metal layers rolled and bonded along their full length, one with high thermal expansion and one with very low expansion such as Invar. Heat makes one layer grow more than the other, so the strip bends toward the low expansion side.",
           "In a dial thermometer the strip is wound into a long helix and placed in the bottom of the stem. One end is fixed at the stem tip and the other drives a thin shaft, so the bending of the whole strip adds up to a rotation of the pointer.",
           "No power, wiring or transmitter is needed, which is why bimetallic thermometers are the most common local temperature gauges on pipes, tanks and machines. Construction and testing of these gauges is covered by ASME B40.200."],
    sliders=[("t", "Process temperature", 0, 200, 120, 1, 0, "°C"), ("L", "Length of the bimetal coil strip", 200, 500, 400, 10, 0, "mm")],
    outs=[("th", "Coil rotation from 20 °C"), ("k", "Rotation per °C"), ("sp", "Dial arc for a 0 to 200 °C scale"), ("r", "Bend radius of a straight strip")],
    legend=["Dial and pointer", "Stem, inserted in the process or a thermowell", "Helical bimetal coil at the stem tip", "Fixed end of the coil", "Shaft carrying the twist to the pointer", "Two bonded layers: high expansion and Invar"],
    steps=["The stem is inserted in the process, so the bimetal coil at its tip takes up the process temperature.",
           "The high expansion layer grows more than the Invar layer, so every part of the strip bends a little toward the Invar side.",
           "Because the strip is wound into a helix with its lower end fixed, these small bends add up to a twist of the free upper end.",
           "A thin shaft running up the stem turns with the free end and carries the rotation to the dial head.",
           "The pointer on the shaft moves over a scale graduated in °C, and since the twist is nearly linear with temperature the scale divisions are evenly spaced."],
    formula=["θ = 3 × Δα × ΔT × L ÷ (2 t), the twist of a coil of strip length L with one end fixed (radians)",
             "Curvature of a straight strip: 1 ÷ r = 3 × Δα × ΔT ÷ (2 t), for two layers of equal thickness and stiffness",
             "Δα = difference in expansion coefficients of the two layers, t = total strip thickness, ΔT = change from the reference temperature",
             "Here Δα = 17 × 10⁻⁶ per °C (high expansion alloy on Invar, assumed), t = 0.5 mm and the reference is 20 °C",
             "Example: 120 °C and L = 400 mm: θ = 1.5 × 17 × 10⁻⁶ × 100 × 400 ÷ 0.5 = 2.04 rad = 116.9°, so 1.17° per °C, a 233.8° arc for 0 to 200 °C and r = 196 mm"],
    parts=[("Bimetal helix", "Bonded strip of a high expansion alloy and Invar, wound into a coil and placed at the stem tip"),
           ("Stem", "Stainless steel tube that protects the coil and is inserted in the process, usually through a thermowell"),
           ("Shaft", "Thin rod joining the free end of the coil to the pointer"),
           ("Dial and pointer", "Scale in °C, often with an external reset screw to adjust the pointer"),
           ("Case and window", "Sealed head, sometimes liquid filled to damp pointer vibration")],
    uses=[("Local reading on pipes", "Cooling water, steam condensate and lube oil lines where an operator needs a quick check."),
          ("Tanks and vessels", "Storage and day tanks where a simple local temperature is enough."),
          ("Machines and skids", "Compressors, pumps and gearboxes for bearing and oil temperature at the skid."),
          ("HVAC and utilities", "Chilled water, hot water and boiler feed lines in plant utilities.")],
    pros=["Needs no power, wiring or transmitter", "Rugged, simple and low cost", "Linear scale that is easy to read at a glance"],
    cons=["Lower accuracy than an RTD or thermocouple with a transmitter", "Local reading only, no signal to the DCS", "Slow response, especially when installed in a thermowell"],
    tips=["Install the stem so the coil at the tip is fully immersed in the flowing fluid, not in a dead leg or the thermowell air gap.",
          "Allow several minutes after installation or a process change before reading; the coil must reach the process temperature.",
          "Check the gauge in a temperature bath against a reference thermometer and use the reset screw to correct a zero offset.",
          "Choose a liquid filled case on vibrating lines such as pump discharges so the pointer does not chatter and wear."],
    faq=[("Why is Invar used in a bimetallic thermometer?", "Invar is an iron nickel alloy with very low thermal expansion. Pairing it with a high expansion alloy gives the largest difference in expansion and so the largest bend for each degree."),
         ("Why is the bimetal strip wound into a helix?", "A longer strip gives more rotation, as the formula shows. Winding it into a helix fits a long strip into a narrow stem and turns the bending directly into a rotation of the shaft."),
         ("What is the reset screw on a dial thermometer for?", "It turns the dial or pointer relative to the coil so a zero error found during calibration can be corrected. It cannot correct a coil that has lost sensitivity."),
         ("Does a bimetallic thermometer need a thermowell?", "On pressurised or hazardous lines it should be fitted in a thermowell, so it can be removed without opening the process. The thermowell adds response lag, so the reading settles more slowly.")],
    cal=[("temperature/thermal-expansion-calculator", "Thermal Expansion Calculator"), ("temperature/sensor-response-time-calculator", "Sensor Response Time Calculator")],
    glo=[("bimetallic-thermometer", "Bimetallic Thermometer"), ("thermal-expansion", "Thermal Expansion"), ("thermowell", "Thermowell")],
    cmp=[],
    tool=[("tools/practice-tests/temperature-measurement-quiz", "Temperature Measurement Quiz")],
    blog=("bimetallic-thermometer-working-principle", "Bimetallic thermometer working principle"))

SCENE = r"""
var DA=17e-6,TH=0.5,Ti=null,pt=[],hist=[];for(var i=0;i<70;i++)pt.push([Math.random()*300,Math.random()]);
function kd(){return 1.5*DA*P.L/TH*180/Math.PI;}
function upd(){if(Ti===null){Ti=P.t;for(var j=0;j<120;j++){var tt=T-20+j/6;hist.push([tt,P.t+1.2*Math.sin(tt*0.9),P.t+1.2*Math.sin(tt*0.9-0.6)]);}}var th=1.5*DA*(P.t-20)*P.L/TH;o('th',m(th*180/Math.PI,1)+'° ('+m(th,2)+' rad)');o('k',m(kd(),2)+'° per °C');o('sp',m(kd()*200,1)+'°');
var r=TH/(1.5*DA*Math.abs(P.t-20));o('r',P.t==20?'straight at 20 °C':m(r,0)+' mm');}
function step(dt){var tp=P.t+1.2*Math.sin(T*0.9);Ti+=(tp-Ti)*dt/2.5;for(var i=0;i<pt.length;i++){pt[i][0]+=(60+40*pt[i][1])*dt;if(pt[i][0]>276)pt[i][0]-=276;}
hist.push([T,tp,Ti]);while(hist.length&&T-hist[0][0]>20)hist.shift();}
function tc(v){var u=clamp(v/200,0,1);return 'rgb('+Math.round(59+180*u)+','+Math.round(130-70*u)+','+Math.round(246-180*u)+')';}
function draw(){
L('Strip bending exaggerated; response sped up',20,22,11,'#5b6576','left');
var cy=300,R=26;pipe(20,300,cy,R,'#eef4fd');C.fillStyle=tc(P.t);for(var i=0;i<pt.length;i++){C.globalAlpha=0.7;C.fillRect(20+pt[i][0]-2,cy-R+4+pt[i][1]*(2*R-8)-1.5,4,3);}C.globalAlpha=1;
ar(30,cy,70,cy,'#1a2333',2);L('Process',50,cy-12,11,'#1a2333','center',1);
var dx=150,dy=110,dr=66;rc(dx-9,176,18,8,'#94a3b8');rc(dx-11,184,22,cy-R+14-184,'#cbd5e1','#64748b',3);rc(dx-11,cy-R,22,R*2-6,'#e2e8f0','#475569',3);rc(dx-18,cy-R-20,36,10,'#64748b');
var span=kd()*200*Math.PI/180,a0=-Math.PI/2-span/2;ci(dx,dy,dr+6,'#475569');ci(dx,dy,dr,'#ffffff','#1a2333',2);
for(var v=0;v<=200;v+=10){var a=a0+span*v/200,big=v%50==0;ln(dx+(dr-(big?12:6))*Math.cos(a),dy+(dr-(big?12:6))*Math.sin(a),dx+(dr-2)*Math.cos(a),dy+(dr-2)*Math.sin(a),'#1a2333',big?2:1);
var lab=span<2.6?v%100==0:v%50==0;if(lab)L(String(v),dx+(dr-24)*Math.cos(a),dy+(dr-24)*Math.sin(a),11,'#1a2333','center',1);}
L('°C',dx,dy+30,11,'#5b6576','center',1);var ap=a0+span*clamp(Ti,0,200)/200;ln(dx,dy,dx+(dr-10)*Math.cos(ap),dy+(dr-10)*Math.sin(ap),'#dc2626',3);ci(dx,dy,5,'#1a2333');
var y1=cy-R+2,y2=cy+R-10,th=1.5*DA*(Ti-20)*P.L/TH;ln(dx,dy+dr+6,dx,y1,'#475569',2,[4,3]);
C.lineWidth=2.5;for(var ly=0;ly<2;ly++){C.strokeStyle=ly?'#ea580c':'#64748b';C.beginPath();for(var y=y1;y<=y2;y+=1){var f=(y2-y)/(y2-y1),ph=(y-y1)/4.2+th*f*2,x=dx+7*Math.sin(ph)+(ly?1.5:0);if(y==y1)C.moveTo(x,y);else C.lineTo(x,y);}C.stroke();}
rc(dx-8,y2,16,5,'#1a2333');
L(m(Ti,1)+' °C',dx+44,dy+dr+34,12,'#b91c1c','left',1);
var bx=330,by=40;rc(bx,by,290,180,'#f8fafc','#cbd5e1',8);L('Strip close up',bx+10,by+14,11,'#5b6576','left',1);
var x0=bx+40,y0=by+140,Ld=210,phi=clamp((Ti-20)/180,-0.2,1.05)*1.0*P.L/400,n=40;rc(x0-26,y0-16,26,32,'#475569',null,3);
var pts=[],x=x0,y=y0,a=0;pts.push([x,y,0]);for(var k=1;k<=n;k++){a=phi*k/n;x+=Ld/n*Math.cos(a);y-=Ld/n*Math.sin(a);pts.push([x,y,a]);}
for(var ly=0;ly<2;ly++){C.strokeStyle=ly?'#ea580c':'#94a3b8';C.lineWidth=6;C.beginPath();pts.forEach(function(p,i){var ox=(ly?3.2:-3.2)*Math.sin(p[2]),oy=(ly?3.2:-3.2)*Math.cos(p[2]),px=p[0]+ox,py=p[1]+oy;if(i)C.lineTo(px,py);else C.moveTo(px,py);});C.stroke();}
ln(x0,y0,x0+Ld,y0,'#cbd5e1',1,[4,4]);L('straight at 20 °C',x0+Ld,y0+26,11,'#5b6576','right');
L('Invar layer',x0+4,y0-26,11,'#475569','left',1);L('High expansion layer',x0+4,y0+20,11,'#c2410c','left',1);
var gx0=370,gx1=620,gy0=258,gy1=335,TY=function(v){return gy1-clamp(v,0,200)/200*(gy1-gy0);},TX=function(t){return gx1-(T-t)/20*(gx1-gx0);};
rc(gx0,gy0,gx1-gx0,gy1-gy0,'#f8fafc','#e2e8f0');L('200',gx0-4,gy0,11,'#5b6576','right');L('0',gx0-4,gy1,11,'#5b6576','right');
C.lineWidth=2;['#94a3b8','#dc2626'].forEach(function(col,j){C.strokeStyle=col;C.beginPath();hist.forEach(function(q,i){var px=TX(q[0]),py=TY(q[1+j]);if(i)C.lineTo(px,py);else C.moveTo(px,py);});C.stroke();});
L('Process (grey) and pointer (red), °C',gx0,gy0-12,11,'#1a2333','left',1);L('last 20 s',gx1,gy0-12,11,'#5b6576','right');
mk(1,dx+dr+16,dy-dr+6);mk(2,dx+26,210);mk(3,dx+26,cy+6);mk(4,dx-26,y2+2);mk(5,dx-24,226);mk(6,x0-14,y0+36);}
"""
