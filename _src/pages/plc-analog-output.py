PAGE = dict(
    slug="plc-analog-output", grp="PLC", name="PLC Analog Output to Valve", kw="How a PLC Analog Output Works",
    title="How a PLC Analog Output Works: Animated Diagram and Formula",
    desc="How a PLC analog output works, animated: the PID output becomes a raw count, the card drives 4 to 20 mA and the positioner strokes the control valve.",
    h1="How a PLC Analog Output Works",
    hero="Move the PID output and the raw count the card uses at 20 mA. Watch the output word change, the card drive the loop current and the positioner stroke the valve to the new opening.",
    quick="A PLC analog output card takes an integer from the program, converts it with a digital to analog converter and drives a proportional 4 to 20 mA current into the field. A valve positioner reads that current and moves the control valve to the matching opening, closed at 4 mA and fully open at 20 mA on an air to open valve.",
    intro=["In a control loop the PID block calculates a valve demand in percent, but the field device needs a current. The analog output card is the bridge: the program writes a raw count to an output word and the card turns it into milliamps.",
           "The card works as a current source, so it pushes the set current through the cable and the positioner even when the wire resistance changes a little. The positioner then compares the current with the actual stem position and adds or vents air until the two agree.",
           "Most commissioning problems with analog outputs come from wrong scaling, a reversed valve action or a loop resistance that is too high for the card. Seeing each stage of the chain makes those faults quick to find."],
    sliders=[("cv", "PID output (valve demand)", 0, 100, 60, 1, 0, "%"), ("rh", "Raw count at 20 mA (4 mA = 0)", 4000, 32000, 32000, 1000, 0, "")],
    outs=[("raw", "Raw count written to the output word"), ("i", "Loop current I = 4 + 16 × output ÷ 100"), ("pos", "Valve opening, air to open"), ("res", "Current step per count")],
    legend=["PID block output in percent", "Analog output word (raw count)", "AO card: DAC and current source", "4 to 20 mA loop to the field", "Valve positioner with instrument air", "Spring and diaphragm actuator, air to open", "Valve plug and seat in the pipe", "Trend: demand and stem position"],
    steps=["The PID block calculates the controller output as 0 to 100 % and the program scales it into a raw count between the low and high count of the card.",
           "The program writes that count to the analog output word, and the card picks it up at every output update.",
           "A digital to analog converter on the card turns the count into a set point for a current source, which drives 4 to 20 mA into the loop.",
           "The positioner on the valve reads the loop current as its set point and compares it with the stem position measured by its feedback arm.",
           "It fills or vents the actuator until the stem position matches the signal, so 4 mA holds the valve closed and 20 mA holds it fully open on an air to open valve."],
    formula=["Raw count = output % ÷ 100 × raw count at 20 mA (raw 0 = 4 mA)",
             "Loop current I = 4 + 16 × output % ÷ 100 mA",
             "Current step per count = 16 mA ÷ raw count at 20 mA",
             "Air to open valve: opening % = (I − 4) ÷ 16 × 100; air to close valve: opening % = 100 − (I − 4) ÷ 16 × 100",
             "Example: output 60 % with 32000 counts at 20 mA: raw = 0.6 × 32000 = 19200, I = 4 + 16 × 0.6 = 13.6 mA, step = 16 ÷ 32000 = 0.0005 mA per count, valve 60 % open"],
    parts=[("PID block and scaling", "Calculates the valve demand in percent and converts it to the raw count range of the card"),
           ("Analog output word", "Memory word the card reads; writing a value here sets the output current"),
           ("DAC and current source", "Converts the count to a current and holds it constant against changes in loop resistance"),
           ("Field cable and loop", "Two wire circuit carrying the current to the positioner, often through a barrier or isolator"),
           ("Valve positioner", "Uses the current as a set point, measures stem travel and controls the air to the actuator")],
    uses=[("Flow, level and pressure control", "Driving control valves from PID loops running in the PLC."),
          ("Variable speed drives", "Sending a speed reference to a drive as a 4 to 20 mA signal."),
          ("Damper and louvre control", "Positioning damper actuators on fans, boilers and air handling units."),
          ("Signal retransmission", "Repeating a measured value to a recorder, panel indicator or another system.")],
    pros=["A current signal is not affected by cable resistance within the card limit", "The live zero at 4 mA lets the positioner and the PLC detect a broken loop", "One simple straight line from percent to milliamps, easy to check with a meter"],
    cons=["Resolution is limited by the number of counts the DAC uses", "The card can drive only a limited loop resistance, so long cables and barriers must be checked", "A wrong scaling or valve action in the program moves the valve the wrong way with no error shown"],
    tips=["Measure the loop current with a meter in series or a mA clamp and compare it with the output percent before stroking the valve on line.",
          "Add up cable, barrier and positioner resistance and check the total against the maximum load the output card can drive.",
          "Confirm the fail action: on an air to open valve a loss of signal or air closes the valve, so make sure closed is the safe position.",
          "During loop checks set the output to 0, 25, 50, 75 and 100 % and record the current and the real valve travel at each point."],
    faq=[("What happens to the valve if the PLC stops?", "It depends on the card setting for CPU stop, which is usually hold last value, go to a set value or go to zero current. Choose the setting that sends the valve to the safe position for the process."),
         ("Why use 4 mA and not 0 mA for zero?", "With a live zero, 0 mA means a broken loop or a dead card, not a closed valve. The positioner can then go to its fail position and the fault can be detected."),
         ("How do I reverse the valve action?", "Reverse the action in the PID block, reverse the output scaling, or set the positioner to reverse action. Do it in one place only and document it, or the loop will fight itself."),
         ("Can I connect two devices to one analog output?", "Yes, in series, as long as the total resistance stays within the card limit. A loop powered indicator in series with the positioner is a common example.")],
    cal=[("plc-signal/analog-scaling-calculator", "Analog Scaling Calculator"), ("instrumentation-signal/loop-power-supply-calculator", "Loop Power Supply Calculator")],
    glo=[("4-20-ma-current-loop", "4 to 20 mA Current Loop"), ("valve-positioner", "Valve Positioner"), ("live-zero", "Live Zero"), ("fail-safe-position", "Fail Safe Position")],
    cmp=[("4-20-ma-vs-0-10-v", "4 to 20 mA vs 0 to 10 V")],
    tool=[("tools/practice-tests/plc-and-signals-quiz", "PLC and Signals Quiz")],
    blog=("plc-analog-input-explained", "PLC analog input explained"))

SCENE = r"""
var pos=0,pre=0,dots=[],fp=[],hist=[];for(var k=0;k<12;k++)dots.push(k/12);for(var k=0;k<46;k++)fp.push([350+Math.random()*290,Math.random()*2-1]);
function raw(){return Math.round(P.cv/100*P.rh);}
function cur(){return 4+16*P.cv/100;}
function upd(){if(!pre){pre=1;pos=P.cv;for(var q=100;q>0;q--)hist.push([T-q*0.1,P.cv,P.cv]);}o('raw',m(raw(),0));o('i',m(cur(),2)+' mA');o('pos',m(P.cv,0)+' % open (closes on loss of signal)');o('res',m(16/P.rh,5)+' mA per count');}
function step(dt){pos+=(P.cv-pos)*Math.min(1,dt/1.2);for(var k=0;k<dots.length;k++){dots[k]+=dt*0.04*cur();if(dots[k]>=1)dots[k]-=1;}
for(var k=0;k<fp.length;k++){fp[k][0]+=dt*pos*1.4;if(fp[k][0]>640){fp[k][0]=350;fp[k][1]=Math.random()*2-1;}}
hist.push([T,P.cv,pos]);while(hist.length&&T-hist[0][0]>10)hist.shift();}
function draw(){var lift=pos/100*18,moving=Math.abs(P.cv-pos)>0.5;
L('Valve stroke slowed down; plug travel exaggerated',20,22,11,'#5b6576','left');
rc(20,44,110,74,'#fff7ed','#c2410c',8);L('PID block',75,58,11,'#5b6576','center',1);L('Output',75,78,11,'#1a2333','center');L(m(P.cv,0)+' %',75,100,16,'#c2410c','center',1);
ar(130,81,152,81,'#1a2333',1.5);
rc(152,44,112,74,'#f8fafc','#1e63b8',8);L('Output word',208,58,11,'#5b6576','center',1);L(m(raw(),0),208,84,16,'#1e63b8','center',1);L('of '+m(P.rh,0),208,104,11,'#5b6576','center');
ar(264,81,286,81,'#1a2333',1.5);
rc(286,44,120,74,'#1a2333',null,8);L('AO card',340,56,11,'#cbd5e1','center',1);ci(300,56,3.5,(T*4%1)<0.5?'#22c55e':'#334155');rc(300,68,92,10,'#334155');rc(300,68,92*P.cv/100,10,'#fde047');L('DAC',346,86,11,'#cbd5e1','center');L(m(cur(),2)+' mA',346,104,13,'#4ade80','center',1);
ln(406,66,470,66,'#475569',2.5);ln(406,100,470,100,'#475569',2.5);for(var k=0;k<dots.length;k++){ci(406+dots[k]*64,66,2.8,'#16a34a');ci(470-dots[k]*64,100,2.8,'#16a34a');}
rc(470,40,142,74,'#f8fafc','#475569',8);L('Positioner',541,52,11,'#5b6576','center',1);L('Set '+m(P.cv,0)+' %',541,74,12,'#c2410c','center',1);L('Stem '+m(pos,0)+' %',541,94,12,'#1e63b8','center',1);
ar(638,70,614,70,'#1e63b8',2);L('Air',626,58,11,'#1e63b8','center',1);
var pa=0.2+0.8*pos/100,py=170-lift;
ln(500,114,500,124,'#1e63b8',3);ln(500,124,478,124,'#1e63b8',3);ln(478,124,478,170,'#1e63b8',3);ln(478,170,490,170,'#1e63b8',3);
if(moving){C.setLineDash([4,6]);C.lineDashOffset=(P.cv>pos?-1:1)*T*30;ln(478,124,478,170,'#bfdbfe',1.5,[4,6]);C.setLineDash([]);C.lineDashOffset=0;}
L(m(pa,2)+' bar',470,148,11,'#1e63b8','right',1);
rc(490,134,110,46,'#e2e8f0','#334155',10);rc(492,py,106,178-py,'rgba(59,130,246,'+(0.15+0.4*pos/100)+')');rc(496,py-3,98,6,'#334155',null,2);
C.strokeStyle='#0f7b80';C.lineWidth=2;C.beginPath();for(var z=0;z<=8;z++){var yy=138+(py-5-138)*z/8,xx=545+((z%2)?12:-12);if(z==0||z==8)xx=545;if(z)C.lineTo(xx,yy);else C.moveTo(xx,yy);}C.stroke();
ln(515,180,525,258,'#64748b',3);ln(575,180,565,258,'#64748b',3);
var pb=294-lift,ptp=pb-18;ln(545,py,545,ptp,'#475569',4);
ln(545,214-lift,612,214-lift,'#94a3b8',2);ln(612,214-lift,612,114,'#94a3b8',2);ci(545,214-lift,3,'#334155');
pipe(350,640,290,20);for(var k=0;k<fp.length;k++)C.fillStyle='#1e63b8',C.fillRect(fp[k][0]-1.5,290+fp[k][1]*17-1.5,3,3);
ci(545,290,34,'rgba(203,213,225,0.85)','#334155',2);rc(511,288,23,6,'#475569');rc(556,288,23,6,'#475569');rc(532,ptp,26,18,'#1a2333',null,3);
if(pos>2){C.setLineDash([3,5]);C.lineDashOffset=-T*25;ln(536,302,536,pb,'#3b82f6',2,[3,5]);ln(554,pb,554,280,'#3b82f6',2,[3,5]);C.setLineDash([]);C.lineDashOffset=0;}
L('Flow',372,250,11,'#1e63b8','left',1);ar(372,262,404,262,'#1e63b8',1.5);L('Air to open, fail closed',415,330,11,'#5b6576','left');
var gx0=40,gx1=300,gy0=172,gy1=320,GY=function(v){return gy1-v/100*(gy1-gy0);},GX=function(t){return gx1-(T-t)/10*(gx1-gx0);};
rc(gx0,gy0,gx1-gx0,gy1-gy0,'#f8fafc','#e2e8f0');L('Demand and stem position, last 10 s',gx0,gy0-12,11,'#1a2333','left',1);
L('100 %',gx0-4,gy0,11,'#5b6576','right');L('0 %',gx0-4,gy1,11,'#5b6576','right');L('20 mA',gx1+4,gy0,11,'#5b6576','left');L('4 mA',gx1+4,gy1,11,'#5b6576','left');
C.lineWidth=2;C.strokeStyle='#d9622b';C.beginPath();hist.forEach(function(h,i){var x=GX(h[0]),y=GY(h[1]);if(i)C.lineTo(x,y);else C.moveTo(x,y);});C.stroke();
C.strokeStyle='#1e63b8';C.beginPath();hist.forEach(function(h,i){var x=GX(h[0]),y=GY(h[2]);if(i)C.lineTo(x,y);else C.moveTo(x,y);});C.stroke();
L('demand',gx1-60,gy1-12,11,'#d9622b','right',1);L('stem',gx1-8,gy1-12,11,'#1e63b8','right',1);
mk(1,126,48);mk(2,260,48);mk(3,402,48);mk(4,438,83);mk(5,606,40);mk(6,604,140);mk(7,592,246);mk(8,gx0+14,gy0+14);}
"""
