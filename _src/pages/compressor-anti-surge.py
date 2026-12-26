PAGE = dict(
    slug="compressor-anti-surge", grp="DCS", name="Compressor Anti Surge Control", kw="How Compressor Anti Surge Control Works",
    title="How Compressor Anti Surge Control Works: Animated Surge Map",
    desc="How compressor anti surge control works, animated: the recycle valve opens to hold the operating point on the control line, a margin away from surge.",
    h1="How Compressor Anti Surge Control Works",
    hero="Lower the process demand, change the compressor speed and set the surge control margin. Watch the operating point slide along the speed curve and see the recycle valve open just enough to keep it on the control line.",
    quick="A centrifugal compressor surges when its flow falls so low that it can no longer hold the discharge pressure and the gas flows backwards. Anti surge control measures the flow and head, compares the operating point with a control line set a margin to the right of the surge line, and opens a recycle valve from discharge to suction whenever the flow would fall below that line.",
    intro=["Every centrifugal and axial compressor has a minimum stable flow at each speed. Below it the compressor cannot keep up the pressure ratio, flow reverses for a moment, then recovers, and this cycle repeats as surge with loud noise, vibration and rising gas temperature.",
           "The points of minimum stable flow at different speeds form the surge line on the compressor map. Anti surge control draws a second line, the surge control line, a chosen margin to the right of the surge line, and keeps the operating point on or to the right of it.",
           "When the process takes less gas, the controller opens a recycle valve and sends cooled gas from the discharge back to the suction. The compressor then still passes enough flow to stay stable while the process gets only what it needs."],
    sliders=[("d", "Process demand flow", 20, 100, 50, 1, 0, "% of design"),
             ("n", "Compressor speed", 80, 105, 100, 1, 0, "%"),
             ("mg", "Surge control margin", 5, 20, 10, 1, 0, "%")],
    outs=[("qs", "Surge flow at this speed (50 % × speed)"), ("scl", "Control line flow, surge × (1 + margin)"), ("rv", "Recycle flow needed"), ("st", "Anti surge valve")],
    legend=["Suction flow element FT", "Centrifugal compressor", "Aftercooler", "Anti surge recycle valve", "Anti surge controller UIC", "Compressor map: speed curve and operating point", "Surge line and surge control line"],
    steps=["The flow element on the suction and the pressure transmitters on suction and discharge measure where the compressor is working on its map.",
           "The controller calculates the surge flow for the present head and adds the margin to get the control line flow.",
           "While the measured flow is to the right of the control line, the controller output keeps the recycle valve closed.",
           "When the process demand falls, the operating point moves left along the speed curve; once it reaches the control line the controller opens the recycle valve.",
           "Recycled gas, cooled in the aftercooler, adds to the suction flow so the compressor flow stays on the control line while the process receives only its demand."],
    formula=["Surge control line: Q control = Q surge × (1 + margin)",
             "Recycle flow needed: Q recycle = Q control − Q demand, and zero when the demand is already above the control line",
             "Fan laws: flow ∝ speed and head ∝ speed², so the surge line on a flow and head map is close to a parabola, H = a × Q²",
             "Compressor flow = Q demand + Q recycle",
             "Example: speed 100 % gives surge flow 50 %; margin 10 %: Q control = 50 × 1.10 = 55 %; demand 50 % needs 55 − 50 = 5 % recycle"],
    parts=[("Suction flow element and DP transmitter", "Measures compressor flow, usually as a differential pressure across an orifice or venturi"),
           ("Suction and discharge pressure transmitters", "Give the pressure ratio or head, which fixes where the surge line lies"),
           ("Anti surge controller", "Fast dedicated controller or DCS function block that compares the operating point with the control line"),
           ("Recycle valve", "Fast stroking control valve with a large capacity, fail open so the compressor is protected on air or signal failure"),
           ("Aftercooler or recycle cooler", "Removes the heat of compression so recycled gas does not keep heating the suction")],
    uses=[("Process gas compressors", "Hydrogen recycle, refrigeration and cracked gas compressors in refineries and petrochemical plants."),
          ("Gas pipelines", "Pipeline booster compressors that see large changes in throughput."),
          ("Air separation and blowers", "Main air compressors and large blowers that run at low load for long periods."),
          ("Start up and shutdown", "Opening the recycle path while the compressor is brought up to speed or stopped.")],
    pros=["Prevents surge damage to seals, bearings and impellers", "Lets the compressor run safely at any process demand down to zero", "Works automatically and much faster than an operator can react"],
    cons=["Recycled gas costs energy because it is compressed and cooled again", "Needs accurate, fast flow and pressure measurements and a fast valve", "A margin set too wide wastes power; set too narrow it risks surge on disturbances"],
    tips=["Check the stroke time of the recycle valve in both directions during shutdowns; a slow valve cannot catch a fast approach to surge.",
          "Keep the flow transmitter impulse lines short and free of liquid; a slow or noisy flow signal is the most common cause of poor anti surge control.",
          "Verify the surge line in the controller against the compressor maker's map for the actual gas, not only the design gas.",
          "Trend the distance between the operating point and the control line; frequent valve opening shows where energy is being wasted on recycle."],
    faq=[("What is compressor surge?", "It is an unstable condition at low flow where the compressor cannot hold the discharge pressure, so the flow reverses for a moment and then recovers. Repeated cycles cause noise, vibration, high temperature and damage."),
         ("What is the surge control line?", "It is a line on the compressor map drawn a chosen margin to the right of the surge line. The controller keeps the operating point on or to the right of it, so a disturbance does not reach real surge."),
         ("Why is the recycle valve fail open?", "Opening the valve always moves the compressor away from surge. If air or signal is lost, a fail open valve gives the safe direction."),
         ("Why is a normal PID loop not enough for anti surge control?", "Surge can develop within a fraction of a second, so the controller needs fast scan times and extra actions such as a quick open step when the operating point crosses a recovery line. Many plants use dedicated anti surge controllers for this.")],
    cal=[("control-valve/gas-valve-sizing-calculator", "Gas Valve Sizing Calculator"), ("control-valve/actuator-stroke-time-calculator", "Actuator Stroke Time Calculator"), ("flow/gas-flow-conversion-calculator", "Gas Flow Conversion Calculator")],
    glo=[("control-valve", "Control Valve"), ("stroke-time", "Stroke Time"), ("fail-safe-position", "Fail Safe Position")],
    cmp=[],
    tool=[("tools/pid-tuning/pid-simulator", "PID Simulator"), ("tools/practice-tests/control-valve-and-pid-quiz", "Control Valve and PID Quiz")],
    blog=("compressor-anti-surge-controller", "Compressor anti surge controller explained"))

SCENE = r"""
var q=60,ang=0,pre=0;
function fn(){return P.n/100;}
function qs(){return 50*fn();}
function qc(){return qs()*(1+P.mg/100);}
function rec(){return Math.max(0,qc()-P.d);}
function hd(Q){var n=fn();return 110*n*n-0.004*Q*Q;}
function upd(){o('qs',m(qs(),1)+' %');o('scl',m(qc(),1)+' %');o('rv',m(rec(),1)+' % of design flow');o('st',rec()>0?'Open: holding flow on the control line':'Closed: operating point right of the control line');}
function step(dt){var tg=P.d+rec();q+=(tg-q)*Math.min(1,dt*2.5);ang+=dt*(6+P.n/10);}
function flowDash(x1,y1,x2,y2,f){if(f<=0.05)return;C.lineDashOffset=-T*(15+f*0.8);ln(x1,y1,x2,y2,'#bfdbfe',2.5,[5,7]);C.lineDashOffset=0;}
function draw(){var r=rec(),qq=q+0.6*Math.sin(T*3);
L('Fast dynamics slowed down; demo map with surge flow 50 % at 100 % speed',20,22,11,'#5b6576','left');
ln(20,210,128,210,'#64748b',8);flowDash(20,210,128,210,P.d+r);L('From process',22,232,11,'#1a2333','left',1);
ln(60,210,60,96,'#64748b',6);ln(60,96,300,96,'#64748b',6);ln(300,96,300,210,'#64748b',6);
flowDash(300,210,300,96,r);flowDash(300,96,60,96,r);flowDash(60,96,60,210,r);
ci(164,210,34,'#e2e8f0','#334155',2);for(var k=0;k<6;k++){var a=ang+k*1.047;ln(164,210,164+28*Math.cos(a),210+28*Math.sin(a),'#475569',3);}ci(164,210,6,'#334155');L('Compressor',164,262,11,'#1a2333','center',1);
ln(198,210,236,210,'#64748b',8);flowDash(198,210,236,210,P.d+r);
rc(236,192,40,36,'#e0f2fe','#0369a1',6);for(var k=0;k<3;k++)ln(242+k*12,196,248+k*12,224,'#0369a1',1.5);L('Cooler',256,242,11,'#0369a1','center',1);
ln(276,210,336,210,'#64748b',8);flowDash(276,210,330,210,P.d);ar(318,224,336,224,'#1e63b8',2);L('To users',336,240,11,'#1e63b8','right',1);
var op=clamp(r/30,0,1);C.fillStyle=r>0?'#fde68a':'#e2e8f0';C.strokeStyle='#334155';C.lineWidth=2;C.beginPath();C.moveTo(166,84);C.lineTo(166,108);C.lineTo(190,84);C.lineTo(190,108);C.closePath();C.fill();C.stroke();
ln(178,96,178,70,'#334155',2);rc(166,60,24,10,'#334155');L(r>0?'Recycle '+m(r,1)+' %':'Closed',200,64,11,r>0?'#a8620a':'#5b6576','left',1);
rc(80,186,26,20,'#fff','#334155',3);L('FT',93,196,11,'#1a2333','center',1);
rc(110,128,80,30,'#1a2333',null,6);L('UIC',150,143,12,'#fde68a','center',1);
C.setLineDash([3,4]);ln(93,186,93,158,'#d9622b',1.5,[3,4]);ln(93,158,110,158,'#d9622b',1.5,[3,4]);ln(178,128,178,108,'#d9622b',1.5,[3,4]);C.setLineDash([]);
var X=function(Q){return 384+Q/120*226;},Y=function(h){return 320-h/130*256;};
rc(384,64,226,256,'#f8fafc','#cbd5e1');
C.fillStyle='rgba(254,202,202,0.55)';C.beginPath();C.moveTo(X(0),Y(0));for(var Q=0;Q<=57;Q+=1)C.lineTo(X(Q),Y(Math.min(130,0.04*Q*Q)));C.lineTo(X(0),Y(130));C.closePath();C.fill();
C.strokeStyle='#b91c1c';C.lineWidth=2.5;C.beginPath();for(var Q=0;Q<=57;Q+=1){var h=0.04*Q*Q;if(h>130)break;if(Q)C.lineTo(X(Q),Y(h));else C.moveTo(X(Q),Y(h));}C.stroke();
var f2=Math.pow(1+P.mg/100,2);C.strokeStyle='#d97706';C.lineWidth=2;C.setLineDash([6,4]);C.beginPath();for(var Q=0;Q<=70;Q+=1){var h=0.04*Q*Q/f2;if(h>130)break;if(Q)C.lineTo(X(Q),Y(h));else C.moveTo(X(Q),Y(h));}C.stroke();C.setLineDash([]);
C.strokeStyle='#1e63b8';C.lineWidth=2.5;C.beginPath();for(var Q=qs();Q<=120;Q+=1){var h=hd(Q);if(Q>qs())C.lineTo(X(Q),Y(h));else C.moveTo(X(Q),Y(h));}C.stroke();
L('Surge',X(14),Y(116),11,'#b91c1c','center',1);L('Speed '+m(P.n,0)+' % curve',604,100,11,'#1e63b8','right',1);
ln(X(P.d),Y(0),X(P.d),Y(4),'#475569',2);L('demand',X(P.d),Y(0)+10,11,'#475569','center');
var g=0.5+0.5*Math.sin(T*6);ci(X(qq),Y(hd(qq)),6+2*g,null,'rgba(217,98,43,0.5)',2);ci(X(qq),Y(hd(qq)),5,'#d9622b','#fff',1.5);
L('Head %',384,54,11,'#5b6576','left',1);L('Flow % of design',610,340,11,'#5b6576','right',1);L('0',380,326,11,'#5b6576','right');L('120',610,326,11,'#5b6576','right');
L('Compressor flow '+m(P.d+r,1)+' %',468,262,11,'#1a2333','left',1);L('Head '+m(hd(P.d+r),1)+' %',468,278,11,'#1a2333','left',1);
mk(1,93,170);mk(2,198,180);mk(3,256,180);mk(4,152,74);mk(5,200,143);mk(6,X(108),Y(hd(108))+18);mk(7,X(48),Y(0.04*48*48)+16);}
"""
