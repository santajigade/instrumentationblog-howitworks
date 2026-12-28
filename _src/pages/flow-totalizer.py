PAGE = dict(
    slug="flow-totalizer", grp="Flow", name="Flow Totalizer", kw="How a Flow Totalizer Works",
    title="How a Flow Totalizer Works: Animated Diagram and Formula",
    desc="How a flow totalizer works, animated: the flow meter sends pulses, the counter divides the count by the K factor and the display adds up the total litres.",
    h1="How a Flow Totalizer Works",
    hero="Change the flow rate, the K factor of the meter and the range of the 4 to 20 mA signal. Watch the rotor send pulses to the counter and see the total climb in litres.",
    quick="A flow totalizer counts the pulses from a flow meter, or integrates its flow rate signal over time, to show the total quantity that has passed. Total volume equals the pulse count divided by the K factor.",
    intro=["A flow totalizer adds up flow over time and shows the total volume or mass that has passed through a pipe. It gives the number used for billing, batching and daily production reports, while the flow rate only tells you what is happening now.",
           "Most totalizers count pulses from a turbine, positive displacement, vortex or magnetic flow meter and divide the count by the K factor. Others integrate a 4 to 20 mA flow signal by adding small slices of flow multiplied by time every scan.",
           "A totalizer may be built into the transmitter, a panel mounted counter, a PLC or a DCS function block. The arithmetic is the same in every case, so the same field checks apply."],
    sliders=[("q", "Flow rate Q", 5, 200, 60, 1, 0, "L/min"), ("k", "K factor of the meter", 1, 50, 10, 1, 0, "pulses/L"), ("qm", "Flow at 20 mA (Qmax)", 50, 300, 200, 10, 0, "L/min")],
    outs=[("f", "Pulse frequency f = K × Q"), ("ma", "Analog signal I = 4 + 16 × Q ÷ Qmax"), ("h", "Total in one hour at this rate"), ("tot", "Demo totalizer (pulses ÷ K)")],
    legend=["Flow meter rotor turning with the flow", "Pickup coil making one pulse per blade", "Pulse signal cable", "Counter input of the totalizer", "Scaling: divide the count by K", "Total display in litres", "4 to 20 mA flow rate signal", "Pulse train at the counter input"],
    steps=["Fluid passes through the primary meter and turns its rotor, or creates the vortices or voltage that the meter measures.",
           "The meter electronics send one pulse for each fixed small volume, so the pulse rate rises in step with the flow rate.",
           "The counter input of the totalizer counts every rising edge and keeps the running count in memory.",
           "The count is divided by the K factor in pulses per litre to give volume, and a meter factor from proving can trim it.",
           "The total is shown on the display and saved in non volatile memory; a resettable batch total and a non resettable grand total are often kept side by side."],
    formula=["Total volume V = N ÷ K, where N is the pulse count and K is pulses per litre",
             "Pulse frequency f = K × Q, with Q in litres per second",
             "From 4 to 20 mA: Q = Qmax × (I − 4) ÷ 16, and the total adds Q × Δt every scan",
             "Corrected total = (N ÷ K) × meter factor",
             "Example: Q 60 L/min = 1 L/s and K 10 pulses per litre give f = 10 Hz; in one hour N = 36000, so V = 3600 L (3.6 m³); with Qmax 200 L/min, I = 4 + 16 × 60 ÷ 200 = 8.8 mA"],
    parts=[("Primary flow meter", "Turbine, positive displacement, vortex, magnetic or Coriolis meter that senses the flow"),
           ("Pulse or analog output", "Pickup coil, open collector or 4 to 20 mA signal that carries the flow information"),
           ("Counter input", "Hardware counter that registers each pulse edge up to a maximum input frequency"),
           ("Scaling and memory", "Divides the count by the K factor and keeps totals in non volatile memory"),
           ("Display and outputs", "Shows rate and totals, and gives a scaled pulse output or a batch relay")],
    uses=[("Billing and custody transfer", "Totals of water, fuel and gas between supplier and user."),
          ("Batching", "A preset total closes a valve when the right quantity has been dosed."),
          ("Utility monitoring", "Daily totals of steam, compressed air and cooling water for energy audits."),
          ("Production reports", "Shift and daily totals of product and raw materials in a plant.")],
    pros=["Gives the quantity directly, which is what billing and batching need", "Pulse counting does not drift with time", "Simple arithmetic that is easy to verify with a bucket or tank test"],
    cons=["Missed or extra pulses go straight into the total", "Analog integration adds up every zero and span error", "A total can be lost on power failure unless it is kept in non volatile memory"],
    tips=["Enter the K factor from the calibration certificate of that meter, not the nominal value from the catalogue.",
          "Check the maximum input frequency of the counter or PLC card against K × maximum flow; use a high speed counter or a scaled pulse output if needed.",
          "Use screened cable for pulse signals and keep the input filter shorter than the shortest pulse.",
          "Set a low flow cutoff when totalizing a 4 to 20 mA signal so the total does not creep at zero flow."],
    faq=[("What is the K factor of a flow meter?", "It is the number of pulses the meter gives for one unit of volume, for example 10 pulses per litre. It comes from the calibration certificate and is entered in the totalizer."),
         ("What is the difference between a resettable and a non resettable total?", "A resettable total is cleared for each batch or shift. The non resettable grand total keeps counting for the life of the meter and is used for audits and billing checks."),
         ("Is pulse counting better than integrating a 4 to 20 mA signal?", "Pulse counting has no drift because each pulse stands for a fixed volume. Integrating an analog signal adds every small zero or span error into the total, so a low flow cutoff is needed."),
         ("Why does a totalizer read less than the real volume?", "Typical causes are pulses faster than the counter input can accept, a filter that removes real pulses, a wrong K factor, or flow below the minimum range of the meter.")],
    cal=[("flow/flow-totalizer-calculator", "Flow Totalizer Calculator"), ("flow/k-factor-calculator", "K Factor Calculator"), ("flow/meter-factor-calculator", "Meter Factor Calculator")],
    glo=[("flow-totalizer", "Flow Totalizer"), ("k-factor", "K Factor"), ("pulse-output", "Pulse Output"), ("meter-factor", "Meter Factor")],
    cmp=[],
    tool=[("tools/practice-tests/flow-measurement-quiz", "Flow Measurement Quiz")],
    blog=("flow-totalizer-working-principle", "Flow totalizer working principle"))

SCENE = r"""
var cnt=0,ang=0,fl=[],wp=[],lp=0,lk='',cy=110;for(var i=0;i<30;i++)fl.push({x:Math.random(),y:Math.random()});
function pfq(){return P.k*P.q/60;}
function mA(){return Math.min(20,4+16*P.q/P.qm);}
function upd(){o('f',m(pfq(),2)+' Hz');o('ma',m(mA(),2)+' mA'+(P.q>P.qm?', over range':''));o('h',m(P.q*60,0)+' L ('+m(P.q*60/1000,3)+' m³), '+m(pfq()*3600,0)+' pulses');}
function step(dt){var k=P.k+'|'+P.q;if(k!==lk){lk=k;cnt=0;}
cnt+=pfq()*dt;ang+=dt*(1.5+P.q/200*8);
for(var i=0;i<fl.length;i++){var p=fl[i];p.x+=dt*(0.05+P.q/200*0.5);if(p.x>1){p.x-=1;p.y=Math.random();}}
var fv=Math.min(pfq(),4);lp+=dt*fv;if(lp>=1){lp-=1;wp.push(0);}for(var j=wp.length-1;j>=0;j--){wp[j]+=dt*1.6;if(wp[j]>1)wp.splice(j,1);}
o('tot',m(Math.floor(cnt)/P.k,1)+' L from '+Math.floor(cnt)+' pulses');}
function draw(){
L('Rotor speed and pulse travel slowed down',20,22,11,'#5b6576','left');
pipe(20,300,cy,16);for(var i=0;i<fl.length;i++){var p=fl[i];if(p.x<0.25)continue;ci(24+p.x*272,cy+(p.y-0.5)*24,2,'rgba(30,99,184,0.7)');}
ar(30,cy,72,cy,'#1e63b8',2.5);L('Flow',50,cy-8,11,'#1e63b8','center',1);
rc(115,78,90,64,'rgba(226,232,240,0.85)','#475569',8);ci(160,cy,4,'#334155');
for(var b=0;b<6;b++){var a=ang+b*Math.PI/3;var x2=160+24*Math.cos(a),y2=cy+24*Math.sin(a)*0.9;ln(160,cy,x2,y2,'#1a2333',4);}
rc(152,58,16,20,'#a8620a','#475569',3);L('Meter',160,154,11,'#1a2333','center',1);
var pon=(lp<0.35&&pfq()>0);ci(180,52,4,pon?'#22c55e':'#cbd5e1');
ln(160,58,160,40,'#334155',2);ln(160,40,330,40,'#334155',2);ln(330,40,330,89,'#334155',2);ar(330,89,354,89,'#334155',2);
for(var j=0;j<wp.length;j++){var x,y;var s=wp[j]*339;if(s<18){x=160;y=58-s;}else if(s<188){x=160+(s-18);y=40;}else if(s<237){x=330;y=40+(s-188);}else{x=330+(s-237)*0.24;y=89;}ci(x,y,4,'#22c55e','#166534',1);}
rc(340,44,280,166,'#f8fafc','#475569',12);L('Flow totalizer',480,60,12,'#1a2333','center',1);
rc(356,74,118,30,'#ffffff','#94a3b8',6);L('N = '+Math.floor(cnt),415,89,12,'#1a2333','center',1);
ar(474,89,492,89,'#334155',2);rc(492,74,112,30,'#ffffff','#94a3b8',6);L('÷ K = '+m(P.k,0),548,89,12,'#1a2333','center',1);
rc(356,118,248,46,'#0f172a',null,6);L(m(Math.floor(cnt)/P.k,1)+' L',590,141,22,'#4ade80','right',1);L('TOTAL',370,141,11,'#94a3b8','left',1);
L('Rate '+m(P.q,0)+' L/min,  f = '+m(pfq(),2)+' Hz',480,186,11,'#1a2333','center',1);
ln(195,142,195,170,'#7c3aed',2);rc(30,170,280,52,'#ffffff','#cbd5e1',8);L('4 to 20 mA rate signal: '+m(mA(),2)+' mA',44,184,11,'#1a2333','left',1);
rc(44,194,250,12,'#e2e8f0','#94a3b8',3);rc(44,194,250*(mA()-4)/16,12,'#7c3aed',null,3);L('4',44,213,11,'#5b6576','center');L('20',294,213,11,'#5b6576','center');
var x0=40,x1=610,yh=270,yl=304,f=pfq(),W=f>15?15/f:1;
L('Pulse train at the counter input, last '+m(W*1000,0)+' ms',x0,248,11,'#5b6576','left');
C.strokeStyle='#16a34a';C.lineWidth=2;C.beginPath();for(var px=0;px<=x1-x0;px++){var t=T-(1-px/(x1-x0))*W*1.0;var lv=((t*f)%1+1)%1<0.5;var yy=lv?yh:yl;if(px==0)C.moveTo(x0,yy);else C.lineTo(x0+px,yy);}C.stroke();
ln(x0,yl+12,x1,yl+12,'#94a3b8',1);L('time',x1,yl+26,11,'#5b6576','right');L('each pulse = 1 ÷ K = '+m(1000/P.k,0)+' mL',x0,yl+26,11,'#1a2333','left',1);
mk(1,108,76);mk(2,190,66);mk(3,250,40);mk(4,356,74);mk(5,604,74);mk(6,604,118);mk(7,30,170);mk(8,26,270);}
"""
