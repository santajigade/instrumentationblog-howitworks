PAGE = dict(
    slug="vfd", grp="Electrical", name="Variable Frequency Drive (VFD)", kw="How a Variable Frequency Drive Works",
    title="How a Variable Frequency Drive Works: Animated Diagram",
    desc="How a variable frequency drive works, animated: a rectifier charges the DC link and IGBTs build a PWM output whose frequency sets the motor speed.",
    h1="How a Variable Frequency Drive Works",
    hero="Set the supply voltage, the output frequency and the number of motor poles. Watch the inverter switches build the PWM voltage, see the voltage rise with frequency and the motor turn faster or slower.",
    quick="A variable frequency drive turns the fixed 50 Hz supply into DC and then back into AC of any frequency. Since an induction motor runs close to its synchronous speed 120 f ÷ P, changing the output frequency changes the motor speed.",
    intro=["A standard induction motor on the mains runs at one speed set by the supply frequency and its number of poles. A variable frequency drive, also called a VFD or AC drive, lets the same motor run at any speed from near zero to above its base speed.",
           "Inside the drive a diode rectifier charges a DC link capacitor, and an inverter of six IGBT switches chops that DC into pulses. By changing the width of the pulses the drive builds an output voltage whose fundamental is a sine wave of the wanted frequency.",
           "To keep the motor flux constant the drive raises the voltage in proportion to the frequency, the V/f rule. Above the base frequency the voltage cannot rise further, so the motor runs in field weakening with less torque available."],
    sliders=[("vs", "Supply line voltage", 380, 480, 415, 5, 0, "V"), ("f", "Output frequency", 5, 75, 40, 1, 0, "Hz"), ("p", "Motor poles", 2, 8, 4, 2, 0, "")],
    outs=[("vdc", "DC link voltage ≈ 1.35 × V_L"), ("ns", "Synchronous speed Ns = 120 f ÷ P"), ("vo", "Output voltage from V/f"), ("vf", "V/f ratio")],
    legend=["Three phase AC supply", "Diode rectifier bridge", "DC link capacitor", "IGBT inverter, six switches", "Motor", "PWM output voltage U to V", "Fundamental sine wave of the output"],
    steps=["The three phase supply feeds a six diode rectifier, which turns AC into pulsating DC.",
           "The DC link capacitor smooths it to a steady bus voltage of about 1.35 times the line voltage.",
           "The control board compares a sine reference of the wanted frequency with a fast triangle carrier for each phase.",
           "Six IGBTs switch the motor terminals between the positive and negative bus, giving PWM pulses whose average follows the sine.",
           "The motor winding inductance smooths the pulses into a near sine current, and the motor turns at a speed set by the output frequency."],
    formula=["Synchronous speed Ns = 120 × f ÷ P (rpm), where f is the output frequency and P the number of poles",
             "DC link voltage ≈ 1.35 × V_L for a six diode rectifier, peak about 1.414 × V_L at light load",
             "Constant V/f: V_out = V_rated × f ÷ f_base up to base frequency, then V_out stays at V_rated",
             "Actual shaft speed N = Ns × (1 − s), where s is the slip at the running load",
             "Example: 415 V supply, 40 Hz, 4 poles: V_dc ≈ 560 V, Ns = 120 × 40 ÷ 4 = 1200 rpm, V_out = 415 × 40 ÷ 50 = 332 V, V/f = 8.3 V/Hz"],
    parts=[("Rectifier", "Six diode bridge that converts the three phase supply into DC"),
           ("DC link", "Capacitor bank, often with a choke, that stores energy and holds the bus voltage steady"),
           ("Inverter", "Six IGBTs with free wheeling diodes that switch the bus onto the motor terminals"),
           ("Control board", "Generates the PWM pattern, follows the speed reference and protects the drive"),
           ("Braking chopper", "Optional switch and resistor that burns regenerated energy when the motor slows a high inertia load")],
    uses=[("Pumps and fans", "Match flow to demand by speed instead of throttling with a valve or damper."),
          ("Conveyors", "Give a soft start and set the line speed from the PLC or DCS."),
          ("Process control loops", "Use the drive as the final control element with a 4 to 20 mA speed reference."),
          ("Compressors and mixers", "Limit the starting current and adjust the speed to the load.")],
    pros=["Smooth stepless speed control from near zero to above base speed", "Low starting current with soft acceleration", "Energy saving on centrifugal pumps and fans running below full speed"],
    cons=["Creates harmonics on the supply and fast voltage edges at the motor", "Needs cooling and clean panel conditions for the electronics", "Long motor cables can cause reflected voltage peaks and bearing currents"],
    tips=["Enter the motor nameplate data and run the auto tuning before commissioning, so the drive models the motor correctly.",
          "Use a screened, symmetrical motor cable with the screen bonded at both ends to cut interference.",
          "Measure the motor current with a true RMS clamp; ordinary meters read wrong on PWM waveforms.",
          "Check the DC link voltage on the keypad when you get over voltage trips during deceleration; a longer ramp or a braking resistor usually cures it."],
    faq=[("Why does a VFD raise the voltage with frequency?", "The motor flux is proportional to V ÷ f. Keeping that ratio constant keeps the flux and the available torque roughly constant across the speed range."),
         ("Can a VFD run a motor above 50 Hz?", "Yes, within the motor and load mechanical limits. Above base frequency the voltage stays at its rated value, so flux and available torque fall as the speed rises."),
         ("What is the DC bus voltage of a 415 V drive?", "About 1.35 × 415 ≈ 560 V DC in normal running. It rises during deceleration when the motor sends energy back into the drive."),
         ("What is the switching frequency of a VFD?", "It is the carrier frequency of the PWM, typically a few kHz. A higher value makes the motor quieter but increases the drive losses.")],
    cal=[("electrical/vfd-speed-calculator", "VFD Speed Calculator"), ("electrical/synchronous-speed-calculator", "Synchronous Speed Calculator")],
    glo=[],
    cmp=[],
    tool=[("tools/troubleshooting/vfd-fault-finder", "VFD Fault Finder")],
    dl=("downloads/fault-finding-guides/vfd-fault-finding-guide", "VFD Fault Finding Guide"),
    blog=("vfd-working-principle-explained", "VFD working principle explained"))

SCENE = r"""
var th=0,ts=0,ra=0,NC=12;
function vout(){return P.vs*Math.min(P.f,50)/50;}
function mi(){return Math.min(1,P.f/50)*0.95;}
function upd(){o('vdc',m(1.35*P.vs,0)+' V DC');o('ns',m(120*P.f/P.p,0)+' rpm');o('vo',m(vout(),0)+' V'+(P.f>50?' (field weakening)':''));o('vf',m(vout()/P.f,1)+' V/Hz');}
function step(dt){th+=dt*2*Math.PI*P.f/50*0.5;ts+=dt*2*Math.PI*0.5;ra+=dt*2*Math.PI*0.5*P.f/50*4/P.p;}
function car(a){var x=((a*NC/(2*Math.PI))%1+1)%1;return x<0.5?4*x-1:3-4*x;}
function sw(a,k){return mi()*Math.sin(a-k*2*Math.PI/3)>car(a)?1:0;}
function bus(pts,sp,col){var L0=0,seg=[];for(var i=1;i<pts.length;i++){var d=Math.hypot(pts[i][0]-pts[i-1][0],pts[i][1]-pts[i-1][1]);seg.push(d);L0+=d;}for(var q=0;q<L0;q+=22){var s=(q+T*sp)%L0,i=0;while(s>seg[i]){s-=seg[i];i++;}var f=s/seg[i];ci(pts[i][0]+(pts[i+1][0]-pts[i][0])*f,pts[i][1]+(pts[i+1][1]-pts[i][1])*f,2.4,col);}}
function diode(x,y){C.fillStyle='#334155';C.beginPath();C.moveTo(x-6,y+5);C.lineTo(x+6,y+5);C.lineTo(x,y-5);C.closePath();C.fill();ln(x-6,y-5,x+6,y-5,'#334155',2);}
function draw(){
L('Waveforms slowed down; PWM carrier drawn far lower than real',20,22,11,'#5b6576','left');
rc(20,46,80,110,'#f8fafc','#94a3b8',8);L('Supply',60,58,11,'#1a2333','center',1);L(m(P.vs,0)+' V 50 Hz',60,72,11,'#5b6576','center');
for(var k=0;k<3;k++){C.strokeStyle=['#a16207','#1a2333','#64748b'][k];C.lineWidth=1.5;C.beginPath();for(var x=0;x<=60;x+=2){var y=118+18*Math.sin(x/60*4*Math.PI-ts-k*2*Math.PI/3);if(x)C.lineTo(30+x,y);else C.moveTo(30+x,y);}C.stroke();}
rc(118,46,92,110,'#f8fafc','#94a3b8',8);L('Rectifier',164,58,11,'#1a2333','center',1);for(var k=0;k<3;k++){var x=138+k*26;ln(x,76,x,140,'#94a3b8',1.2);diode(x,90);diode(x,126);}ln(132,76,196,76,'#dc2626',2);ln(132,140,196,140,'#1e3a8a',2);
var vdc=1.35*P.vs;rc(228,46,84,110,'#f8fafc','#94a3b8',8);L('DC link',270,58,11,'#1a2333','center',1);ln(258,96,282,96,'#334155',3);ln(258,104,282,104,'#334155',3);ln(270,76,270,96,'#dc2626',2);ln(270,104,270,140,'#1e3a8a',2);
var rip=1+0.015*Math.sin(6*ts);rc(292,140-50*rip,10,50*rip,'#f59e0b');L(m(vdc*rip,0)+' V DC',270,166,11,'#9a3412','center',1);
ln(210,76,328,76,'#dc2626',2);ln(210,140,328,140,'#1e3a8a',2);bus([[100,90],[118,90]],30,'#f59e0b');bus([[196,76],[340,76]],40,'#f59e0b');bus([[340,140],[196,140]],40,'#60a5fa');
rc(328,46,128,110,'#f8fafc','#94a3b8',8);L('IGBT inverter',392,58,11,'#1a2333','center',1);
for(var k=0;k<3;k++){var x=350+k*40,s=sw(th,k);ln(x,76,x,140,'#94a3b8',1.2);rc(x-9,80,18,18,s?'#22c55e':'#e2e8f0','#475569',3);rc(x-9,118,18,18,s?'#e2e8f0':'#22c55e','#475569',3);ln(x,108,x+14,108,'#475569',1.5);ln(456,100+k*8,482,100+k*8,['#a16207','#1a2333','#64748b'][k],2);L('UVW'[k],x,148,11,'#1a2333','center',1);}
var mx=540,my=100;rc(482,52,24,96,'#cbd5e1','#475569',4);ci(mx,my,44,'#e2e8f0','#475569',2);for(var k=0;k<6;k++){var a=ra+k*Math.PI/3;ln(mx+10*Math.cos(a),my+10*Math.sin(a),mx+40*Math.cos(a),my+40*Math.sin(a),'#64748b',3);}ci(mx,my,8,'#334155');ln(mx+44,my,mx+80,my,'#475569',6);
L('Motor '+m(120*P.f/P.p,0)+' rpm sync',mx,158,11,'#1a2333','center',1);
var gx=40,gw=400,gy=266,gh=56;rc(20,176,600,170,'#1a2333',null,8);L('Output voltage U to V over two cycles',32,192,11,'#cbd5e1','left',1);
ln(gx,gy,gx+gw,gy,'#475569',1);ln(gx,gy-gh,gx+gw,gy-gh,'#475569',1,[3,3]);ln(gx,gy+gh,gx+gw,gy+gh,'#475569',1,[3,3]);L('+V_dc',gx+gw+8,gy-gh,11,'#94a3b8','left');L('−V_dc',gx+gw+8,gy+gh,11,'#94a3b8','left');
C.strokeStyle='#60a5fa';C.lineWidth=1.6;C.beginPath();for(var x=0;x<=gw;x+=1){var a=th-(gw-x)/gw*4*Math.PI,v=sw(a,0)-sw(a,1),y=gy-v*gh;if(x)C.lineTo(gx+x,y);else C.moveTo(gx+x,y);}C.stroke();
var amp=mi()*Math.sqrt(3)/2;C.strokeStyle='#fbbf24';C.lineWidth=2.5;C.beginPath();for(var x=0;x<=gw;x+=2){var a=th-(gw-x)/gw*4*Math.PI,y=gy-amp*Math.sin(a+Math.PI/6)*gh;if(x)C.lineTo(gx+x,y);else C.moveTo(gx+x,y);}C.stroke();
L('V_out '+m(vout(),0)+' V at '+m(P.f,0)+' Hz',490,214,12,'#fbbf24','left',1);L('V/f '+m(vout()/P.f,1)+' V/Hz',490,236,11,'#cbd5e1','left');L(P.f>50?'Field weakening':'Constant V/f',490,258,11,P.f>50?'#f87171':'#4ade80','left',1);L('Blue: PWM pulses',490,284,11,'#60a5fa','left');L('Amber: fundamental',490,304,11,'#fbbf24','left');
mk(1,100,46);mk(2,210,46);mk(3,312,46);mk(4,456,46);mk(5,mx+38,my-40);mk(6,gx+gw+22,gy);mk(7,gx+gw*0.3,gy+gh+13);}
"""
