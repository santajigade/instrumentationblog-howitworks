PAGE = dict(
    slug="partial-stroke-test", grp="Safety", name="Partial Stroke Testing", kw="How Partial Stroke Testing Works",
    title="How Partial Stroke Testing Works: Animated Diagram and PFD",
    desc="How partial stroke testing works, animated: the ESD valve moves a small step toward closed and back while position feedback proves it is free to move.",
    h1="How Partial Stroke Testing Works",
    hero="Change the test travel, the interval between partial stroke tests and the share of dangerous failures the test can find. Watch the valve move a small step and return, and see how the average probability of failure on demand falls.",
    quick="A partial stroke test moves an emergency shutdown valve a small way toward its safe position, typically a short travel, and then back to fully open while the plant keeps running. It proves the valve is not stuck and finds part of the dangerous hidden failures between full proof tests.",
    intro=["An ESD valve may sit fully open for years and only has to close on a real demand. Failures such as a seized stem, a sticking ball or a blocked actuator vent stay hidden until the valve is tested.",
           "A full stroke test closes the valve and usually needs a shutdown or a bypass. A partial stroke test moves the valve only a little, so flow continues and the test can be run every few weeks or months.",
           "The test does not find every failure, for example a damaged seat that only leaks when fully closed. Its credit in the SIL calculation therefore depends on the partial stroke test coverage, used together with a full proof test at a longer interval."],
    sliders=[("st", "Test travel toward closed", 5, 30, 15, 1, 0, "%"), ("tm", "Partial stroke test interval", 1, 12, 3, 1, 0, "months"), ("pc", "Partial stroke test coverage", 30, 80, 60, 5, 0, "%")],
    outs=[("tr", "Valve travel during the test"), ("p0", "PFDavg, full proof test only"), ("p1", "PFDavg with partial stroke testing"), ("rrf", "Risk reduction factor")],
    legend=["ESD valve (quarter turn, fail closed)", "Spring return actuator", "Trip solenoid valve", "Partial stroke test device with position feedback", "Logic solver of the safety system", "Valve position trend during the test"],
    steps=["The operator or a schedule in the safety system starts the test from the logic solver or the test device.",
           "The test device vents part of the actuator air, so the spring starts to drive the valve toward closed.",
           "Position feedback is watched against the target travel; the test aborts if the valve moves too far or too fast.",
           "When the target travel is reached in the expected time, air is restored and the valve returns to fully open.",
           "The result, travel and time are logged, and a failed test raises an alarm so the valve can be repaired."],
    formula=["PFDavg ≈ PTC × λDU × T pst ÷ 2 + (1 − PTC) × λDU × T proof ÷ 2",
             "Without partial stroke testing: PFDavg ≈ λDU × T proof ÷ 2",
             "Risk reduction factor RRF = 1 ÷ PFDavg; low demand bands in IEC 61511: SIL 1 from 0.1 to 0.01, SIL 2 from 0.01 to 0.001",
             "Assumed in the demo: λDU = 1 × 10⁻⁶ per hour (example value) and a full proof test every 4 years = 35 040 h",
             "Example: PTC 60% and a test every 3 months (2190 h): 0.6 × 10⁻⁶ × 2190 ÷ 2 + 0.4 × 10⁻⁶ × 35 040 ÷ 2 = 0.00066 + 0.00701 = 0.0077, against 0.0175 without the test"],
    parts=[("ESD valve", "Ball, gate or butterfly valve that must reach its safe position on demand"),
           ("Spring return actuator", "Holds the valve open with air and closes it with the spring when air is vented"),
           ("Trip solenoid valve", "De energised by the logic solver to vent the actuator and close the valve"),
           ("Partial stroke test device", "A smart positioner or test module that vents air in a controlled way and records travel and time"),
           ("Position feedback", "Limit switches or a position sensor that confirm the travel and the return to open")],
    uses=[("Extending proof test intervals", "Gives credit for hidden failures found between full proof tests."),
          ("Plants without bypasses", "Tests the final element online where a full stroke would trip the process."),
          ("Valve health trending", "Compares breakaway and travel time between tests to spot rising friction."),
          ("Meeting a SIL target", "Helps a single valve reach the required PFDavg in the safety calculation.")],
    pros=["Runs online with little effect on the process", "Finds stuck valves and sticky stems early", "Records travel and time for trend and audit"],
    cons=["Cannot prove seat tightness or full closure", "A badly set test can overshoot and trip the plant", "Adds a device whose own failures must be considered"],
    tips=["Set the test travel and an abort limit with operations, and check that the flow change at that travel is acceptable.",
          "Make sure the trip solenoid still has priority, so a real demand during a test closes the valve.",
          "Trend breakaway time and travel time on every test; a slow rise often warns of packing or stem trouble.",
          "Use only the coverage value justified for your valve and test method in the SIL verification, not a generic figure."],
    faq=[("How far does the valve move in a partial stroke test?", "Only a small part of its travel, chosen so that flow is not disturbed too much. The travel and the abort limit are agreed with operations for each valve."),
         ("Does a partial stroke test replace the full proof test?", "No. It finds only part of the dangerous failures, so a full proof test is still needed at a longer interval."),
         ("What is partial stroke test coverage?", "It is the fraction of dangerous undetected failures that the partial stroke test can reveal. It depends on the valve, actuator and test method and must be justified."),
         ("What happens if a demand comes during the test?", "The trip solenoid or the test device must vent the actuator fully, so the valve still closes. This is checked when the test logic is designed.")],
    cal=[("safety/partial-stroke-test-calculator", "Partial Stroke Test Calculator"), ("safety/pfdavg-calculator", "PFDavg Calculator"), ("safety/proof-test-interval-calculator", "Proof Test Interval Calculator")],
    glo=[("partial-stroke-testing", "Partial Stroke Testing"), ("proof-test-coverage", "Proof Test Coverage"), ("pfdavg", "PFDavg"), ("stroke-time", "Stroke Time")],
    cmp=[],
    tool=[("tools/troubleshooting/esd-valve-fault-finder", "ESD Valve Fault Finder"), ("downloads/templates/esd-valve-stroke-test-report", "ESD Valve Stroke Test Report")],
    blog=("partial-stroke-testing-esd-valves", "Partial stroke testing of ESD valves"))

SCENE = r"""
var tt=4,pos=100,hist=[],ph=0,res='',air=1,flow=[];for(var i=0;i<26;i++)flow.push(Math.random());
var LDU=1e-6,TP=35040;
function tp(){return P.tm*730;}
function pf0(){return LDU*TP/2;}
function pf1(){var c=P.pc/100;return c*LDU*tp()/2+(1-c)*LDU*TP/2;}
function sil(x){return x<0.001?'SIL 3 range':x<0.01?'SIL 2 range':x<0.1?'SIL 1 range':'below SIL 1';}
function upd(){o('tr','100% to '+m(100-P.st,0)+'% open and back');o('p0',m(pf0(),4)+' ('+sil(pf0())+')');o('p1',m(pf1(),4)+' ('+sil(pf1())+')');o('rrf',m(1/pf0(),0)+' without, '+m(1/pf1(),0)+' with the test');}
function tgt(t){var c=t%10;if(c<3)return 100;if(c<3.3)return 100;if(c<5)return 100-P.st*sm((c-3.3)/1.7);if(c<5.6)return 100-P.st;if(c<7)return 100-P.st*(1-sm((c-5.6)/1.4));return 100;}
function step(dt){if(!hist.length){for(var k=0;k<200;k++)hist.push([tt-10+k*0.05,tgt(tt-10+k*0.05+20)]);}tt+=dt;var c=tt%10;pos=tgt(tt);air=c>=3&&c<5.6?0.55+0.45*(pos-(100-P.st))/Math.max(1,P.st):1;
res=c<3?'Valve open, waiting for test':c<5?'Test: venting air, valve moving':c<5.6?'Target travel reached':c<7?'Air restored, returning':'PASS: '+m(P.st,0)+'% travel in 1.7 s';
hist.push([tt,pos]);while(hist.length&&tt-hist[0][0]>10)hist.shift();for(var i=0;i<flow.length;i++){flow[i]=(flow[i]+dt*0.25*(0.4+0.6*pos/100))%1;}}
function draw(){var vx=190,cy=292,ang=(100-pos)/100*Math.PI/2;
L('Test speeded up and travel time for illustration only',20,22,11,'#5b6576','left');
pipe(20,360,cy,16);for(var i=0;i<flow.length;i++){var x=20+flow[i]*340;if(Math.abs(x-vx)>30)ci(x,cy+((i*7)%5-2)*5,2.6,'#1e63b8');}
rc(vx-34,cy-34,68,68,'#9aa5b8','#475569',10);ci(vx,cy,26,'#cbd5e1','#475569',2);
C.save();C.translate(vx,cy);C.rotate(ang);rc(-26,-10,52,20,'#e6f0fd');C.restore();
rc(vx-5,cy-70,10,36,'#64748b');
rc(vx-60,186,120,52,'#e2e8f0','#475569',6);L('Actuator',vx-30,198,11,'#1a2333','center',1);
C.strokeStyle='#0f766e';C.lineWidth=2.5;C.beginPath();var sx0=vx+6,sx1=vx+54-12*(100-pos)/30;for(var k=0;k<=60;k++){var u=k/60,x=sx0+u*(sx1-sx0),y=220+9*Math.sin(u*7*2*Math.PI);if(k)C.lineTo(x,y);else C.moveTo(x,y);}C.stroke();
rc(vx-54,212,36,18,'rgba(30,99,184,'+(0.2+0.6*air)+')','#1e63b8',3);
rc(vx-50,120,100,44,'#1a2333',null,8);L('PST device',vx,134,11,'#fbbf24','center',1);L('pos '+m(pos,0)+'%',vx,152,11,'#fff','center',1);ln(vx,164,vx,186,'#475569',2);
rc(290,186,56,34,'#d97706','#78350f',4);L('SOV',318,203,11,'#fff','center',1);ln(250,203,290,203,'#1e63b8',3);ln(318,186,318,150,'#1e63b8',3);L('air supply',318,140,11,'#1e63b8','center',1);
if(air<0.99){for(var k=0;k<3;k++){var yy=232+((T*40+k*12)%34);ci(vx-36+4*Math.sin(T*9+k),yy,2,'#94a3b8');}}
rc(30,40,120,56,'#b91c1c',null,8);L('Logic solver',90,58,12,'#fff','center',1);L('SIS',90,78,11,'#fecaca','center');
C.setLineDash([5,4]);C.lineDashOffset=-T*20;ln(150,68,vx,68,'#b91c1c',1.5);ln(vx,68,vx,120,'#b91c1c',1.5);ln(150,80,318,80,'#b91c1c',1.5);ln(318,80,318,130,'#b91c1c',1.5);C.setLineDash([]);C.lineDashOffset=0;
var gx=410,gw=200,gy0=54,gh=150;rc(gx,gy0,gw,gh,'#fff','#cbd5e1');L('Valve position, last 10 s',gx,gy0-12,11,'#5b6576','left',1);
function Y(v){return gy0+10+(100-v)/40*(gh-20);}
ln(gx,Y(100),gx+gw,Y(100),'#1d7a46',1.5);ln(gx,Y(100-P.st),gx+gw,Y(100-P.st),'#d9622b',1.5,[4,4]);ln(gx,Y(Math.max(60,95-P.st)),gx+gw,Y(Math.max(60,95-P.st)),'#b91c1c',1.5,[4,4]);
L('100%',gx-4,Y(100),11,'#1d7a46','right',1);L('target',gx-4,Y(100-P.st),11,'#d9622b','right',1);L('abort',gx-4,Y(Math.max(60,95-P.st)),11,'#b91c1c','right',1);
C.strokeStyle='#1a2333';C.lineWidth=2;C.beginPath();hist.forEach(function(h,i){var x=gx+gw-(tt-h[0])/10*gw,y=Y(h[1]);if(i)C.lineTo(x,y);else C.moveTo(x,y);});C.stroke();
var py=228;rc(gx,py,gw+10,104,'#1a2333',null,8);L(res,gx+10,py+16,11,res.indexOf('PASS')==0?'#4ade80':'#fbbf24','left',1);
var b0=pf0(),b1=pf1(),bw=110;L('PFDavg',gx+10,py+40,11,'#94a3b8','left',1);
rc(gx+10,py+52,bw,12,'#334155');rc(gx+10,py+52,bw*b0/0.02,12,'#f87171');L('proof test only',gx+bw+16,py+58,11,'#cbd5e1','left');
rc(gx+10,py+72,bw,12,'#334155');rc(gx+10,py+72,bw*clamp(b1/0.02,0,1),12,'#4ade80');L('with PST',gx+bw+16,py+78,11,'#cbd5e1','left');
mk(1,vx+46,cy+26);mk(2,vx-74,212);mk(3,356,186);mk(4,vx+64,124);mk(5,30,104);mk(6,gx+gw-14,gy0+gh+12);}
"""
