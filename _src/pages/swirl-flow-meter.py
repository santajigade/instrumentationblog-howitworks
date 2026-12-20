PAGE = dict(
    slug="swirl-flow-meter", grp="Flow", name="Swirl Flow Meter", kw="How a Swirl Flow Meter Works",
    title="How a Swirl Flow Meter Works: Animated Diagram and Formula",
    desc="How a swirl flow meter works, animated: a swirler spins the flow, the vortex core precesses and a sensor counts its frequency to give volume flow.",
    h1="How a Swirl Flow Meter Works",
    hero="Move the flow and K factor sliders. Watch the swirling core wobble around the pipe axis faster as flow rises, and see the sensor frequency change with it.",
    quick="A swirl flow meter uses fixed helical blades to set the fluid spinning, then lets the spinning core precess around the pipe axis in a wider chamber. A sensor counts the precession frequency, which is proportional to volume flow.",
    intro=["The swirl flow meter, also called a vortex precession meter, is a cousin of the vortex meter. Instead of shedding vortices from a bluff body, it makes the whole stream rotate and then measures how fast the rotating core wobbles.",
           "Fixed swirler blades at the inlet give the fluid a spin, a short throat speeds it up and an expansion chamber makes the core of the swirl start to orbit the pipe centre. A deswirler at the outlet removes the rotation before the fluid leaves the meter.",
           "Because the meter makes its own well defined flow pattern, it is less sensitive to disturbed flow from upstream bends than many other meters. It is widely used on gases such as compressed air, natural gas and biogas, and also on steam and clean, low viscosity liquids."],
    sliders=[("q", "Volume flow", 2, 60, 20, 1, 0, "m³/h"), ("k", "Meter K factor (from calibration)", 5, 60, 20, 1, 0, "pulses/L")],
    outs=[("qs", "Flow in litres per second"), ("f", "Precession frequency"), ("per", "Time between pulses"), ("ph", "Pulses per cubic metre")],
    legend=["Swirler: fixed helical inlet blades", "Precessing vortex core", "Piezoelectric sensor", "Deswirler (flow straightener)", "Transmitter electronics and pulse output", "Cross section: core circling the pipe axis"],
    steps=["The fluid passes through fixed helical blades that make it rotate around the pipe axis.",
           "A short throat accelerates the swirling stream.",
           "In the wider expansion chamber the core of the swirl leaves the centre line and orbits around it like a spinning top that wobbles.",
           "A piezoelectric sensor in the chamber feels a pressure pulse each time the core passes and produces a frequency signal.",
           "The electronics divide the frequency by the calibrated K factor to give volume flow, and a deswirler removes the rotation at the outlet."],
    formula=["f = K × Q", "Q = f ÷ K, with Q in litres per second and K in pulses per litre", "Q (L/s) = Q (m³/h) ÷ 3.6",
             "Example: Q = 20 m³/h = 5.56 L/s and K = 20 pulses/L give f = 20 × 5.56 ≈ 111.1 Hz",
             "Time between pulses = 1000 ÷ f ≈ 9.0 ms, and the meter gives 20 × 1000 = 20000 pulses per m³"],
    parts=[("Swirler", "Fixed helical blades at the inlet that set the fluid spinning"), ("Throat and expansion chamber", "Accelerate the swirl and then let its core precess around the axis"),
           ("Piezoelectric sensor", "Picks up the pressure fluctuation each time the core passes"), ("Deswirler", "Straightening vanes that remove the rotation at the outlet"),
           ("Transmitter", "Filters the signal, applies the K factor and gives pulse, 4 to 20 mA or digital output")],
    uses=[("Compressed air", "Measuring air consumption of plant sections and headers."), ("Fuel gas and natural gas", "Burner and boiler gas flow, often with pressure and temperature correction."),
          ("Biogas", "Gas from digesters where upstream piping is often short and disturbed."), ("Steam and clean liquids", "Utility steam and low viscosity liquid lines.")],
    pros=["Needs shorter straight pipe runs than many meters because it conditions its own flow", "No moving parts in the flow path", "Frequency output is linear with volume flow over the working range"],
    cons=["Higher pressure loss than a vortex meter because of the swirler and throat", "Not suited to viscous liquids, where the Reynolds number is too low for a stable swirl", "Swirler and deswirler blades can collect dirt or deposits"],
    tips=["Always enter the K factor from the calibration certificate of that meter; it depends on meter size and construction.",
          "For gas, apply pressure and temperature correction if you need standard volume, not actual volume.",
          "Pipe vibration can couple into the sensor; support the pipe well near the meter and check the low flow cutoff.",
          "Install with the flow arrow in the right direction and keep the meter full of liquid on liquid service."],
    faq=[("What is the difference between a swirl meter and a vortex meter?", "A vortex meter counts vortices shed from a bluff body. A swirl meter spins the whole stream and counts the precession of the swirl core; both give a frequency proportional to flow."),
         ("Why does a swirl meter need less straight pipe?", "The swirler forces its own rotation pattern on the fluid, so the incoming velocity profile matters less than in meters that rely on a developed profile."),
         ("Does a swirl meter measure mass flow?", "No, it measures actual volume flow. Mass or standard volume needs density from pressure and temperature or a known fluid density."),
         ("What is the K factor of a swirl meter?", "It is the number of pulses per unit volume found by flow calibration. The transmitter divides the frequency by K to get flow.")],
    cal=[("flow/k-factor-calculator", "K Factor Calculator"), ("flow/vortex-flow-meter-calculator", "Vortex Flow Meter Calculator")],
    glo=[("k-factor", "K Factor"), ("vortex-flow-meter", "Vortex Flow Meter")],
    cmp=[("vortex-vs-magnetic-flow-meter", "Vortex vs Magnetic Flow Meter")],
    tool=[("tools/practice-tests/flow-measurement-quiz", "Flow Measurement Quiz")],
    blog=("swirl-flow-meter-working-principle", "Swirl flow meter working principle"))

SCENE = r"""
var cy=125,N=90,pt=[];for(var i=0;i<N;i++)pt.push({x:20+Math.random()*600,a:Math.random()*6.283,r:0.2+Math.random()*0.75});
function fr_(){return P.k*P.q/3.6;}
function fv(){return clamp(fr_()*0.012,0.35,2.6);}
function rw(x){if(x<150)return 44;if(x<210)return 44-14*(x-150)/60;if(x<250)return 30+26*(x-210)/40;if(x<440)return 56;if(x<480)return 56-12*(x-440)/40;return 44;}
function camp(x){if(x<220)return 0;if(x<300)return 28*(x-220)/80;if(x<440)return 28;if(x<480)return 28*(480-x)/40;return 0;}
function upd(){var f=fr_();o('qs',m(P.q/3.6,2)+' L/s');o('f',m(f,1)+' Hz');o('per',m(1000/f,1)+' ms');o('ph',m(P.k*1000,0)+' pulses');}
function ph(x){return 2*Math.PI*fv()*T-(x-220)*0.035;}
function step(dt){var u=40+P.q*3;for(var i=0;i<N;i++){var p=pt[i];p.x+=u*dt*(44/rw(p.x));p.a+=dt*(p.x>100&&p.x<500?4+P.q*0.08:0);if(p.x>620){p.x=20;p.a=Math.random()*6.283;}}}
function draw(){
L('Animation slowed; precession exaggerated',20,22,11,'#5b6576','left');
C.fillStyle='#9aa5b8';C.beginPath();C.moveTo(20,cy-56);for(var x=20;x<=620;x+=4)C.lineTo(x,cy-rw(x)-12);for(var x=620;x>=20;x-=4)C.lineTo(x,cy-rw(x));C.closePath();C.fill();
C.beginPath();for(var x=20;x<=620;x+=4)C.lineTo(x,cy+rw(x));for(var x=620;x>=20;x-=4)C.lineTo(x,cy+rw(x)+12);C.closePath();C.fill();
C.fillStyle='#e6f0fd';C.beginPath();for(var x=20;x<=620;x+=4)C.lineTo(x,cy-rw(x));for(var x=620;x>=20;x-=4)C.lineTo(x,cy+rw(x));C.closePath();C.fill();
for(var i=0;i<N;i++){var p=pt[i],R=rw(p.x)*0.88,y=cy+camp(p.x)*Math.sin(ph(p.x))*0.6+p.r*R*Math.sin(p.a),z=Math.cos(p.a);C.fillStyle=z>0?'#1e63b8':'#93b4e0';C.fillRect(p.x-1.5,y-1.5,3,3);}
for(var v=0;v<5;v++){C.strokeStyle='#475569';C.lineWidth=2.5;C.beginPath();var on=false;for(var x=100;x<=150;x+=2){var a=v*1.2566+(x-100)*0.06,z=Math.cos(a),y=cy+40*Math.sin(a);if(z>0){if(!on){C.moveTo(x,y);on=true;}else C.lineTo(x,y);}else on=false;}C.stroke();}
for(var x=226;x<=470;x+=5){var A=camp(x);if(A<1)continue;var a=ph(x),y=cy+A*Math.sin(a),z=Math.cos(a);ci(x,y,4+2*z,'rgba(217,98,43,'+(0.45+0.35*z)+')');}
for(var j=-2;j<=2;j++)ln(500,cy+j*16,540,cy+j*16,'#475569',3);
rc(300,28,120,24,'#1a2333',null,6);L('Transmitter',360,40,11,'#fff','center',1);ln(360,52,360,cy-50,'#1a2333',3);ci(360,cy-50,4,'#f59e0b','#92400e');
ar(30,cy,80,cy,'#1a2333',2);L('Flow',30,cy-14,11,'#1a2333','left',1);
var cx=95,cc=300,Rc=38;L('Cross section at sensor',cx,250,11,'#5b6576','center',1);ci(cx,cc,Rc+6,'#9aa5b8');ci(cx,cc,Rc,'#e6f0fd');ci(cx,cc,2,'#475569');
var aa=2*Math.PI*fv()*T;for(var q=0;q<6;q++){var b=aa*1.4+q*1.047;ar(cx+30*Math.cos(b),cc+30*Math.sin(b),cx+30*Math.cos(b+0.4),cc+30*Math.sin(b+0.4),'#93b4e0',1.5);}
ci(cx+18*Math.cos(aa),cc+18*Math.sin(aa),7,'#d9622b');ci(cx,cc-Rc+4,4,'#f59e0b','#92400e');
var x0=200,x1=620,y0=300;rc(x0,y0-44,x1-x0,84,'#f6f8fc','#dde3ee',8);L('Sensor signal: f = K × Q',x0+8,y0-32,11,'#5b6576','left',1);L(m(fr_(),1)+' Hz',x1-8,y0-32,11,'#d9622b','right',1);
C.strokeStyle='#1d7a46';C.lineWidth=2;C.beginPath();for(var x=x0+6;x<=x1-6;x+=2){var tt=T-(x1-x)/150,y=y0+6+22*Math.sin(2*Math.PI*fv()*tt);if(x==x0+6)C.moveTo(x,y);else C.lineTo(x,y);}C.stroke();
mk(1,125,56);mk(2,300,cy+44);mk(3,384,64);mk(4,520,56);mk(5,432,40);mk(6,154,292);}
"""
