PAGE = dict(
    slug="volume-booster", grp="Control Valve", name="Volume Booster", kw="How a Volume Booster Works",
    title="How a Volume Booster Works: Animated Diagram and Formula",
    desc="How a volume booster works, animated: a large signal step opens the booster supply or exhaust, small changes pass the bypass, and stroke time drops.",
    h1="How a Volume Booster Works",
    hero="Change the actuator volume, the pressure swing and the booster air delivery. Watch the booster open its supply or exhaust on large steps while small steps pass quietly through the bypass.",
    quick="A volume booster is a 1 to 1 pneumatic relay fitted between the positioner and the actuator. It copies the positioner output pressure but supplies the air from a separate large supply, so a big actuator strokes many times faster.",
    intro=["A positioner can only deliver a limited flow of air, so a large actuator fills slowly and the valve takes many seconds to stroke. A volume booster solves this by adding flow, not pressure.",
           "The positioner output goes to the booster signal port, and the booster output goes to the actuator. When the signal and output pressures differ by more than a small dead band, the booster opens its supply valve or its exhaust valve wide.",
           "An adjustable bypass needle valve lets small, slow signal changes pass straight through to the actuator. This keeps the positioner in charge of fine throttling while the booster only acts on large, fast changes."],
    sliders=[("v", "Actuator volume", 1, 40, 10, 0.5, 1, "L"), ("dp", "Actuator pressure swing", 0.5, 4, 2, 0.1, 1, "bar"), ("q", "Booster air delivery (free air)", 5, 60, 20, 1, 0, "L/s")],
    outs=[("air", "Free air needed for one stroke"), ("tb", "Stroke time with booster (estimate)"), ("tp", "Positioner alone at an assumed 2 L/s"), ("sp", "Speed gain")],
    legend=["Positioner output: signal to the booster", "Booster signal chamber and diaphragm", "Supply valve: opens on a large rise", "Exhaust port: opens on a large fall", "Bypass needle valve for small changes", "Diaphragm actuator and valve", "Filtered air supply to the booster"],
    steps=["The positioner sends its output pressure to the booster signal port instead of directly to the actuator.",
           "The booster diaphragm compares the signal pressure on top with the output pressure below it.",
           "On a large rise in signal the diaphragm pushes down, opens the supply valve and air from the separate supply fills the actuator quickly.",
           "On a large fall the diaphragm lifts, opens the exhaust port and the actuator vents fast to atmosphere.",
           "When output equals signal the valves close, and small changes inside the dead band flow through the bypass needle valve."],
    formula=["Free air needed ≈ V × ΔP ÷ P atm, with V the actuator and tubing volume and P atm = 1.013 bar",
             "Stroke time ≈ free air needed ÷ booster air delivery",
             "Booster output pressure = signal pressure for a 1 to 1 booster; it adds flow, not pressure",
             "Real stroke time is longer because flow falls as the actuator pressure nears the supply pressure",
             "Example: 10 L, 2 bar swing, 20 L/s: free air = 10 × 2 ÷ 1.013 = 19.7 L, booster time ≈ 19.7 ÷ 20 = 0.99 s; at 2 L/s alone ≈ 9.9 s, about 10 times slower"],
    parts=[("Signal port and chamber", "Receives the positioner output pressure that sets the booster output"),
           ("Diaphragm assembly", "Balances signal pressure against output pressure and moves the valve plugs"),
           ("Supply valve", "Large port that admits air from the supply to the actuator on a big rise"),
           ("Exhaust valve", "Large port that vents the actuator to atmosphere on a big fall"),
           ("Bypass needle valve", "Adjustable path between signal and output that sets the dead band and stability")],
    uses=[("Large actuators", "Gives fast stroking on big diaphragm and piston actuators."),
          ("Compressor anti surge valves", "Helps the valve open fast when the controller calls for it."),
          ("Fast throttling loops", "Improves response on valves that must follow quick setpoint changes."),
          ("Long tubing runs", "Makes up for slow filling when the positioner is far from a large actuator.")],
    pros=["Cuts stroke time on large actuators by a large factor", "Positioner still controls small movements through the bypass", "Simple pneumatic device with no electrical supply"],
    cons=["Wrong bypass setting can cause overshoot or cycling", "Needs a supply line and regulator sized for the high flow", "Adds air consumption and parts to maintain"],
    tips=["Start with the bypass partly open, then close it slowly until the valve strokes fast without overshoot or hunting.",
          "Feed the booster supply from a regulator and tubing that can carry the full flow; a small supply line chokes the booster.",
          "Keep the positioner feedback linkage tight; the positioner, not the booster, decides where the valve stops.",
          "Do a stroke test after any change and record the open and close times for future comparison."],
    faq=[("Does a volume booster raise the pressure?", "No. A normal booster has a 1 to 1 ratio, so its output pressure equals the signal pressure. It only increases the air flow."),
         ("Why does the booster need a bypass?", "Without it, every small signal change would open the booster and the valve could overshoot and cycle. The bypass lets small changes pass gently while large changes still trip the booster."),
         ("Where is the booster installed?", "Between the positioner output and the actuator, as close to the actuator as practical, with its own supply line from the air header."),
         ("Can a booster be used without a positioner?", "Yes in some on off or open loop duties. For throttling control a positioner should drive the booster so travel feedback is kept.")],
    cal=[("control-valve/actuator-stroke-time-calculator", "Actuator Stroke Time Calculator"), ("control-valve/actuator-volume-tank-calculator", "Actuator Volume Tank Calculator")],
    glo=[("volume-booster", "Volume Booster"), ("valve-positioner", "Valve Positioner"), ("stroke-time", "Stroke Time")],
    cmp=[("globe-vs-ball-control-valve", "Globe vs Ball Control Valve")],
    tool=[("tools/troubleshooting/control-valve-fault-finder", "Control Valve Fault Finder")],
    blog=("pneumatic-volume-booster-control-valve", "Pneumatic volume booster for control valves"))

SCENE = r"""
var SEQ=[0.2,0.85,0.9,0.25,0.2,0.75],si=0,st=1.5,tg=0.2,p=0.2,mode=0,hist=[];
function fa(){return P.v*P.dp/1.013;}
function upd(){var a=fa(),tb=a/P.q,tp=a/2;o('air',m(a,1)+' L');o('tb',m(tb,2)+' s');o('tp',m(tp,1)+' s');o('sp','about '+m(tp/tb,1)+' times faster');}
function step(dt){st+=dt;if(st>3.2){st=0;si=(si+1)%SEQ.length;tg=SEQ[si];}
var ta=clamp(fa()/P.q,0.4,2.5),e=tg-p;
if(Math.abs(e)>0.06){mode=e>0?1:-1;p+=(e>0?1:-1)*dt/ta;if((tg-p)*e<0)p=tg;}else{mode=0;p+=e*Math.min(1,dt/0.7);}
hist.push([T,tg,p]);while(hist.length&&T-hist[0][0]>8)hist.shift();}
function flow(x1,y1,x2,y2,on,c){if(on){C.lineDashOffset=-T*40;ln(x1,y1,x2,y2,c,3,[5,6]);C.lineDashOffset=0;}}
function draw(){var g=0.5+0.5*Math.sin(T*6),big=Math.abs(tg-p)>0.06;
L('Stroke speed in the animation is scaled',20,22,11,'#5b6576','left');
rc(30,40,120,90,'#1a2333',null,8);L('Positioner',90,56,12,'#cbd5e1','center',1);rc(42,68,96,24,'#0f172a');L('Signal '+Math.round(tg*100)+' %',90,80,12,'#22c55e','center',1);L(m(4+16*tg,1)+' mA in',90,112,11,'#cbd5e1','center');
ln(150,62,320,62,'#64748b',4);ln(320,62,320,90,'#64748b',4);C.lineDashOffset=-T*20;ln(150,62,320,62,'#38bdf8',2,[4,6]);C.lineDashOffset=0;
rc(260,90,120,160,'#f1f5f9','#475569',8);L('Booster',330,264,12,'#5b6576','left',1);
rc(270,96,100,34,'#dbeafe');L('Signal',320,108,11,'#1e3a8a','center',1);
var dy=mode*6;C.strokeStyle='#334155';C.lineWidth=3;C.beginPath();C.moveTo(266,130);C.quadraticCurveTo(320,130+dy*2,374,130);C.stroke();
ln(320,130+dy,320,190+dy,'#334155',3);
rc(270,138,100,48,mode==1?'#fde68a':mode==-1?'#fee2e2':'#e2e8f0');L('Output',345,160,11,'#1a2333','center',1);
ln(270,190,304,190,'#334155',3);ln(336,190,370,190,'#334155',3);var op=mode==1?8:0;rc(306,190+op,28,10,'#64748b');
rc(270,200,100,44,'#e0f2fe');L('Supply',320,226,11,'#1e3a8a','center',1);
ln(260,152,226,152,'#64748b',4);if(mode==-1){C.lineDashOffset=-T*50;ln(260,152,222,152,'#ef4444',3,[5,5]);C.lineDashOffset=0;}ar(232,152,218,152,mode==-1?'#ef4444':'#94a3b8',2);L('Exhaust',214,152,11,'#1a2333','right',1);
ln(380,108,405,108,'#64748b',3);ln(405,108,405,150,'#64748b',3);ln(405,150,380,150,'#64748b',3);
C.fillStyle='#475569';C.beginPath();C.moveTo(397,122);C.lineTo(413,122);C.lineTo(405,130);C.closePath();C.fill();C.beginPath();C.moveTo(397,138);C.lineTo(413,138);C.lineTo(405,130);C.closePath();C.fill();
if(!big&&Math.abs(tg-p)>0.003){C.lineDashOffset=-T*15;ln(405,108,405,150,'#38bdf8',2,[3,5]);C.lineDashOffset=0;}
ln(380,170,440,170,'#64748b',5);ln(440,170,440,36,'#64748b',5);ln(440,36,535,36,'#64748b',5);ln(535,36,535,50,'#64748b',5);
flow(380,170,440,170,mode!=0,mode==1?'#f59e0b':'#ef4444');flow(440,170,440,36,mode!=0,mode==1?'#f59e0b':'#ef4444');flow(440,36,535,36,mode!=0,mode==1?'#f59e0b':'#ef4444');
var ds=p*24;rc(470,50,130,60,'#cbd5e1','#475569',12);rc(474,54,122,14+ds,mode==1?'#fde68a':'#e0f2fe');
ln(472,68+ds,598,68+ds,'#1a2333',3);
C.strokeStyle='#64748b';C.lineWidth=2;C.beginPath();var sy0=72+ds,sy1=106;for(var k=0;k<=8;k++){var yy=sy0+(sy1-sy0)*k/8,xx=535+(k%2?12:-12);if(k)C.lineTo(xx,yy);else C.moveTo(535,yy);}C.stroke();
ln(505,110,505,240,'#64748b',3);ln(565,110,565,240,'#64748b',3);ln(535,68+ds,535,262+ds,'#334155',4);
ln(560,160+ds,574,160+ds,'#d9622b',3);ln(580,160,580,184,'#334155',1.5);L('0 %',586,160,11,'#334155','left');L('100 %',586,184,11,'#334155','left');L('Travel',592,140,11,'#5b6576','center',1);
pipe(450,625,300,14);ci(535,300,26,'#94a3b8','#475569',2);rc(527,268+ds,16,14,'#334155');L('Valve',600,256,11,'#5b6576','center',1);
rc(95,288,44,28,'#e2e8f0','#475569',4);L('FR',117,302,11,'#1a2333','center',1);ln(30,302,95,302,'#64748b',5);ln(139,302,320,302,'#64748b',5);ln(320,302,320,250,'#64748b',5);
C.lineDashOffset=-T*(mode==1?50:8);ln(139,302,320,302,'#22c55e',2,[4,7]);ln(320,302,320,250,'#22c55e',2,[4,7]);C.lineDashOffset=0;L('Air supply',30,286,11,'#5b6576','left',1);
var x0=30,x1=225,y0=180,y1=262;rc(x0,y0,x1-x0,y1-y0,'#ffffff','#cbd5e1',4);L('Signal and actuator pressure, last 8 s',x0,y0-10,11,'#5b6576','left');
function tr(ix,col){C.strokeStyle=col;C.lineWidth=2;C.beginPath();hist.forEach(function(h,i){var x=x1-(T-h[0])/8*(x1-x0),y=y1-6-h[ix]*(y1-y0-12);if(i)C.lineTo(x,y);else C.moveTo(x,y);});C.stroke();}
tr(1,'#38bdf8');tr(2,'#d9622b');L('signal',x0+6,y1-10,11,'#0284c7','left',1);L('actuator',x0+56,y1-10,11,'#d9622b','left',1);
if(mode==1)ci(320,222,6,'rgba(245,158,11,'+(0.4+0.6*g)+')');
mk(1,175,46);mk(2,250,110);mk(3,252,214);mk(4,240,132);mk(5,426,128);mk(6,614,80);mk(7,165,322);}
"""
