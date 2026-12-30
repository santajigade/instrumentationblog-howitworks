PAGE = dict(
    slug="ultrasonic-gap-level-switch", grp="Level", name="Ultrasonic Gap Level Switch", kw="How an Ultrasonic Gap Level Switch Works",
    title="How an Ultrasonic Gap Level Switch Works: Animated Diagram",
    desc="How an ultrasonic gap level switch works, animated: sound crosses the gap only when liquid fills it. See transit time, impedance and the relay change.",
    h1="How an Ultrasonic Gap Level Switch Works",
    hero="Change the gap width, the speed of sound and the density of the liquid. Watch the level rise and fall over the probe and see the received signal and the relay change state.",
    quick="An ultrasonic gap level switch sends sound pulses from one crystal across a small gap to a second crystal. Liquid in the gap carries the sound well and the receiver sees a strong signal, while air in the gap blocks it almost completely, so the relay changes state when the gap is covered or uncovered.",
    intro=["An ultrasonic gap level switch is a point level switch for liquids. Its probe has a small notch at the tip with a piezo crystal on each side, one that transmits and one that receives.",
           "Sound passes easily from the probe into a liquid but hardly at all into air, because the acoustic impedance of air is thousands of times lower. The electronics only need to decide if a strong signal arrives, so the switch has no moving parts and no calibration for the liquid in most cases.",
           "Plants use these switches for high and low alarms, overfill protection and pump dry run protection. Knowing how the gap works helps you avoid the common field problems of foam, heavy aeration and coatings that bridge the notch."],
    sliders=[("d", "Gap width", 5, 25, 12, 1, 0, "mm"), ("c", "Speed of sound in liquid", 900, 1800, 1480, 10, 0, "m/s"), ("rho", "Liquid density", 600, 1600, 1000, 10, 0, "kg/m³")],
    outs=[("tl", "Transit time across gap, liquid"), ("ta", "Transit time across gap, air"), ("z", "Liquid acoustic impedance (ratio to air)"), ("st", "Switch state now")],
    legend=["Transmit crystal", "Receive crystal", "Sensing gap at the probe tip", "Liquid level in the tank", "Electronics and output relay", "Received signal on the scope"],
    steps=["The electronics drive the transmit crystal with short bursts of ultrasonic energy.",
           "The burst enters whatever fills the gap and travels toward the receive crystal on the other side.",
           "With liquid in the gap the sound arrives strongly after a transit time of gap width divided by the speed of sound.",
           "With air in the gap almost no energy crosses, so the received signal stays below the threshold.",
           "After a short time delay the electronics change the relay or output signal, giving a wet or dry indication."],
    formula=["Transit time t = d ÷ c (gap width ÷ speed of sound)", "Acoustic impedance Z = ρ × c (density × speed of sound)",
             "Air: Z ≈ 1.2 × 343 ≈ 412 Rayl, which is why so little sound crosses a dry gap",
             "Example: d = 12 mm in water, t = 0.012 ÷ 1480 ≈ 8.11 µs; in air t = 0.012 ÷ 343 ≈ 35.0 µs but with almost no amplitude",
             "Example: Z water = 1000 × 1480 = 1.48 MRayl, about 3600 times the impedance of air"],
    parts=[("Probe with gap", "Stainless steel tip with a notch that the liquid must fill to switch"), ("Transmit crystal", "Piezo element that turns electrical bursts into ultrasonic pulses"),
           ("Receive crystal", "Piezo element that turns the arriving sound back into a voltage"), ("Electronics", "Generate the bursts, measure the received amplitude and apply the time delay"),
           ("Output", "Relay, transistor or current output that signals wet or dry to the control system")],
    uses=[("High level alarm", "Gives a separate alarm before a tank overflows."), ("Pump dry run protection", "Stops a pump when the liquid drops below the suction point."),
          ("Low level cut off", "Protects heaters and agitators that must stay covered by liquid."), ("Pipe full detection", "Confirms a line is full of liquid before a flow meter or dosing pump is trusted.")],
    pros=["No moving parts, so nothing to stick or wear", "Works in most liquids without setting density or dielectric constant", "Compact probe fits small tanks and pipes"],
    cons=["Heavy foam or aeration can weaken the signal and hide the liquid", "Sticky coatings or solids can bridge the gap and give a false wet signal", "Only for liquids and some slurries, not for dry bulk solids"],
    tips=["Mount the probe so the gap is vertical in a horizontal entry, letting liquid drain and bubbles escape.", "Check the fail safe mode: for a high alarm the relay should drop out when the gap is wet or power fails.",
          "Avoid installing the gap in the direct stream of the inlet, where splashing and air bubbles reach it.", "During proof testing, fill the gap with the real process liquid or water and confirm the relay and alarm at the DCS."],
    faq=[("Why does an ultrasonic gap switch not work in air?", "Air has an acoustic impedance thousands of times lower than steel or liquid. Almost all of the sound is reflected at the crystal face, so the receiver sees no useful signal."),
         ("Does the speed of sound in the liquid matter?", "It changes the transit time across the gap, but the switch mainly looks at signal strength. Most liquids give a strong signal, so the switch rarely needs adjustment for the liquid."),
         ("Can foam cause a problem?", "Yes. Foam and heavy aeration scatter the sound, and the switch may read dry when liquid is present. Choose another principle if dense foam is normal."),
         ("How is it different from a vibrating fork?", "A fork senses the change in its own vibration frequency when covered. A gap switch senses whether sound can cross a notch from one crystal to another.")],
    cal=[("level/ultrasonic-level-calculator", "Ultrasonic Level Calculator"), ("level/sump-pump-cycle-time-calculator", "Sump Pump Cycle Time Calculator")],
    glo=[("point-level-measurement", "Point Level Measurement"), ("overfill-protection", "Overfill Protection")],
    cmp=[],
    tool=[("tools/practice-tests/level-measurement-quiz", "Level Measurement Quiz")],
    blog=("ultrasonic-gap-level-switch", "Ultrasonic gap level switch"))

SCENE = r"""
var lvl=52,wet=false,tmr=0,amp=0,sw=0,pre=0;
var ZA=1.2*343;
function Y(l){return 330-l*2.8;}
function tl(){return P.d/1000/P.c*1e6;}
function ta(){return P.d/1000/343*1e6;}
function upd(){if(!pre){pre=1;for(var q=0;q<400;q++){T+=0.04;step(0.04);}}var z=P.rho*P.c;o('tl',m(tl(),2)+' µs');o('ta',m(ta(),1)+' µs (very weak)');o('z',m(z/1e6,2)+' MRayl, about '+m(Math.round(z/ZA/100)*100,0)+' × air');o('st',wet?'Gap wet: relay off, alarm':'Gap dry: relay on, normal');}
function cover(){return clamp((194-Y(lvl))/18,0,1);}
function step(dt){lvl=52+30*Math.sin(2*Math.PI*T/16);var c=cover();amp+=(c-amp)*Math.min(1,dt/0.15);
var w=amp>0.5;if(w!==wet){tmr+=dt;if(tmr>0.8){wet=w;tmr=0;upd();}}else tmr=0;sw=(sw+dt/1.6)%1;}
function burst(x,y,t0,A,px){C.beginPath();for(var u=0;u<=5;u+=0.125){var xx=x+(t0+u)*px,v=A*Math.sin(u*4.4)*Math.exp(-Math.pow((u-2)/1.3,2));if(u===0)C.moveTo(xx,y-v);else C.lineTo(xx,y-v);}C.stroke();}
function draw(){var s=Y(lvl),c=cover();
L('Level cycle sped up; pulses and waveforms drawn schematically',20,22,11,'#5b6576','left');
rc(24,40,206,296,'#e2e8f0','#64748b',6);rc(30,46,194,284,'#f8fafc');
wave(30,224,s,330,'rgba(147,197,253,0.85)');
if(Math.cos(2*Math.PI*T/16)>0){stream(60,46,s);L('Filling',70,58,11,'#1e63b8','left',1);}else L('Draining',70,58,11,'#1e63b8','left',1);
rc(224,166,8,38,'#475569');rc(232,164,60,42,'#cbd5e1','#334155',6);L('Head',262,185,11,'#1a2333','center',1);
rc(150,170,74,32,'#94a3b8','#334155',3);rc(158,180,26,12,c>0.5?'rgba(96,165,250,0.95)':'#f8fafc','#334155');
var py=180+((T*2.4)%1)*12;if(c>0.5)ln(160,py,182,py,'#d9622b',2);
ln(292,185,312,185,'#475569',2);ln(312,185,312,110,'#475569',2);ln(312,110,330,110,'#475569',2);
rc(330,42,150,136,'#f8fafc','#cbd5e1',8);L('Gap close up',405,54,11,'#5b6576','center',1);
rc(348,66,114,24,'#fde68a','#92400e',4);L('Transmit crystal',405,78,11,'#1a2333','center',1);
rc(348,144,114,24,'#bbf7d0','#166534',4);L('Receive crystal',405,156,11,'#1a2333','center',1);
rc(348,90,114,54,c>0.5?'rgba(147,197,253,0.75)':'#ffffff','#cbd5e1');
for(var k=0;k<3;k++){var f=((T*0.9)+k/3)%1,yy=92+f*50,a=c>0.5?0.9:Math.max(0,0.9-f*5);if(a>0.02){C.globalAlpha=a;C.strokeStyle='#d9622b';C.lineWidth=2.5;C.beginPath();C.moveTo(356,yy);C.quadraticCurveTo(405,yy+8,454,yy);C.stroke();C.globalAlpha=1;}}
rc(363,109,84,17,'rgba(255,255,255,0.9)',null,4);L(c>0.5?'Sound crosses':'Sound blocked',405,118,11,c>0.5?'#1e3a8a':'#5b6576','center',1);
rc(492,42,130,136,'#1a2333',null,8);L('Electronics',557,56,11,'#cbd5e1','center',1);
L('Received',512,76,11,'#cbd5e1','left');rc(512,86,90,12,'#334155');rc(512,86,90*clamp(0.06+0.94*amp,0,1),12,amp>0.5?'#22c55e':'#f59e0b');ln(557,82,557,102,'#fbbf24',2);L('threshold',557,110,11,'#fbbf24','center');
var on=!wet;ci(516,146,12,on?'#22c55e':'#334155','#94a3b8',2);if(wet){var g=0.5+0.5*Math.sin(T*8);ci(516,146,17+3*g,null,'rgba(251,113,133,0.7)',2);}
L(on?'Relay on':'Relay off',536,140,11,'#fff','left',1);L(wet?'HIGH ALARM':'Normal',536,156,11,wet?'#fda4af':'#cbd5e1','left',1);
var gx0=340,gx1=620,gy0=212,gy1=322,mid=(gy0+gy1)/2+6,px=(gx1-gx0)/80;
rc(gx0,gy0,gx1-gx0,gy1-gy0,'#f8fafc','#e2e8f0');ln(gx0,mid,gx1,mid,'#e2e8f0',1);
for(var u=0;u<=80;u+=20){L(String(u),gx0+u*px,gy1+8,11,'#5b6576','center');}
L('Scope: time after transmit burst, µs',gx0,gy0-10,11,'#1e63b8','left',1);
C.save();C.beginPath();C.rect(gx0,gy0,(gx1-gx0)*sw,gy1-gy0);C.clip();
C.strokeStyle='#d97706';C.lineWidth=1.8;burst(gx0,mid,0,30,px);
var t0=c>0.5?tl():ta(),A=c>0.5?36*(0.4+0.6*amp):2;C.strokeStyle='#16a34a';C.lineWidth=2;burst(gx0,mid,Math.min(t0,70),A,px);C.restore();
ln(gx0+(gx1-gx0)*sw,gy0,gx0+(gx1-gx0)*sw,gy1,'#94a3b8',1,[3,3]);
L('TX',gx0+6,gy0+12,11,'#d97706','left',1);L('RX at '+m(t0,1)+' µs',gx1-6,gy0+12,11,'#16a34a','right',1);
L('Gap at '+m(51.8,0)+' % of tank height',127,346,11,'#5b6576','center');
mk(1,470,78);mk(2,470,156);mk(3,171,214);mk(4,206,s-16);mk(5,610,66);mk(6,gx0+16,gy1-14);}
"""
