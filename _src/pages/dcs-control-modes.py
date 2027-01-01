PAGE = dict(
    slug="dcs-control-modes", grp="DCS", name="DCS Control Modes (Manual, Auto, Cascade)", kw="How DCS Control Modes Work",
    title="How DCS Control Modes Work: Manual, Auto, Cascade Animated",
    desc="How DCS control modes work, animated: manual, auto and cascade on a flow loop, with setpoint tracking and a bumpless transfer at each mode change.",
    h1="How DCS Control Modes Work",
    hero="Set the manual output, the local setpoint and the level controller output. Watch the flow controller move through manual, auto and cascade and see the valve, setpoint and flow trend at every mode change.",
    quick="Every DCS controller block has a mode that decides who is in charge. In manual the operator sets the output directly, in auto the PID uses a setpoint typed by the operator, and in cascade the setpoint comes from the output of another controller.",
    intro=["Every PID block in a DCS has a mode selector on its faceplate. The mode decides whether the operator, the PID algorithm or another controller sets the valve.",
           "Manual, auto and cascade are the three modes used on almost every loop. Many systems add remote, computer or initialisation modes, but they build on the same three ideas.",
           "A mode change must not bump the process. Setpoint tracking and output initialisation keep the valve steady at the moment of transfer, which is why the trend in the animation shows no jump."],
    sliders=[("op", "Manual output (OP)", 0, 100, 40, 1, 0, "%"), ("sp", "Local setpoint in auto", 0, 50, 30, 0.5, 1, "m³/h"),
             ("lop", "Level controller output in cascade", 0, 100, 70, 1, 0, "%")],
    outs=[("man", "Manual: flow from the typed output"), ("auto", "Auto: output needed for the local setpoint"), ("cas", "Cascade: remote setpoint and output"), ("st", "Demo mode now")],
    legend=["Level controller LIC (primary)", "Flow transmitter FT (process value)", "Flow controller FIC faceplate with mode buttons", "Control valve", "Remote setpoint link from LIC to FIC", "Trend of SP, PV and OP through the three modes"],
    steps=["Manual: the operator types the output (OP) and the valve goes to that value; the PID does not act, and with PV tracking enabled the setpoint follows the process value.",
           "Switch to auto: the PID starts from the present output with the setpoint equal to the process value, so the valve does not jump.",
           "Auto: the operator enters a local setpoint and the PID moves the output until the process value equals the setpoint.",
           "Cascade: the setpoint of this secondary controller now comes from the output of a primary controller, here a level controller, scaled to the flow range.",
           "If the primary signal goes bad or the primary is not ready, the secondary sheds to auto or manual as configured, and the primary output is initialised to track so the return to cascade is bumpless."],
    formula=["Cascade remote setpoint RSP = primary OP ÷ 100 × (URV − LRV) + LRV of the secondary",
             "Linear valve in the demo: flow = 50 m³/h × OP ÷ 100",
             "In auto and cascade the integral action brings PV to SP at steady state, so OP = SP ÷ 50 × 100",
             "Bumpless transfer to auto: SP starts equal to PV and the integral term starts from the present OP",
             "Example: manual OP 40 % gives 20.0 m³/h; auto SP 30 m³/h needs OP 60 %; cascade with level output 70 % gives RSP 0.70 × 50 = 35 m³/h and OP 70 %"],
    parts=[("PID function block", "Runs the control algorithm every cycle using PV, SP and the tuning constants"),
           ("Mode selector", "Buttons on the faceplate that choose manual, auto or cascade; access can be limited by operator level"),
           ("Setpoint source", "Local setpoint typed by the operator, or remote setpoint taken from a primary controller"),
           ("Primary controller", "Outer loop, here level, whose output becomes the setpoint of the secondary flow loop"),
           ("Tracking and initialisation", "PV tracking in manual and back calculation to the primary so every transfer is bumpless")],
    uses=[("Unit start up", "Loops are run in manual while the process fills and warms, then switched to auto once the PV is stable."),
          ("Level to flow cascade", "A level controller sets the outlet flow controller so valve and pressure upsets are corrected in the flow loop."),
          ("Furnace temperature", "An outlet temperature controller sets the fuel flow controller in cascade."),
          ("Instrument faults", "The operator puts a loop in manual and holds the valve while a failed transmitter is repaired.")],
    pros=["Lets operators take direct control during start up, shutdown and upsets", "Cascade corrects inner loop disturbances before they reach the main variable", "Tracking and initialisation give bumpless transfers between modes"],
    cons=["A loop left in manual gives no automatic correction and hides poor tuning", "Cascade needs the secondary loop tuned several times faster than the primary", "Automatic mode shedding can confuse operators if the faceplate status is not clear"],
    tips=["Close a cascade from the bottom up: tune and test the secondary in auto first, then the primary, then switch to cascade.",
          "Review a list of loops running in manual every shift; each one points to a tuning, valve or transmitter problem.",
          "Enable PV tracking in manual on loops where a bumpless switch to auto matters.",
          "When a transmitter fails, put the loop in manual and hold the output near its last good value before working on the instrument."],
    faq=[("What is the difference between manual and auto mode?", "In manual the operator sets the controller output directly and the PID does nothing. In auto the operator sets only the setpoint and the PID calculates the output."),
         ("What is cascade mode in a DCS?", "Cascade mode makes a controller take its setpoint from the output of another controller instead of from the operator. The outer controller is the primary and the inner one is the secondary."),
         ("What is bumpless transfer?", "It is a mode change that does not move the output suddenly. The DCS sets the setpoint equal to the process value and starts the integral term from the present output at the moment of transfer."),
         ("Why does a controller drop out of cascade by itself?", "The secondary sheds from cascade when the remote setpoint becomes bad or the primary is not ready, for example after a transmitter fault. It then runs in auto or manual as configured until the operator restores cascade.")],
    cal=[],
    glo=[],
    cmp=[],
    tool=[("tools/pid-tuning/pid-simulator", "PID Simulator"), ("tools/pid-tuning/pid-form-converter", "PID Form Converter"), ("tools/practice-tests/control-valve-and-pid-quiz", "Control Valve and PID Quiz")],
    blog=("dcs-control-modes-manual-auto-cascade", "DCS control modes: manual, auto and cascade"))

SCENE = r"""
var PER=24,cy=0,pv=20,op=40,I=40,sp=20,hist=[],lastMd='MAN',dots=[];for(var i=0;i<14;i++)dots.push(Math.random());
function md(t){return t<8?'MAN':t<16?'AUTO':'CAS';}
function rsp(){return 50*P.lop/100;}
function upd(){o('man','OP '+m(P.op,0)+' % gives '+m(50*P.op/100,1)+' m³/h');o('auto','SP '+m(P.sp,1)+' m³/h needs OP '+m(P.sp/50*100,1)+' %');
o('cas','RSP '+m(rsp(),1)+' m³/h, OP settles at '+m(P.lop,0)+' %');var d=md(cy);o('st',d=='MAN'?'Manual: operator sets OP, SP tracks PV':d=='AUTO'?'Auto: PID holds the local setpoint':'Cascade: SP comes from the level controller');}
var pre=0;function step(dt){if(!pre){pre=1;for(var k=0;k<420;k++)sim(0.05);}sim(dt);}
function sim(dt){cy+=dt;if(cy>=PER){cy-=PER;hist=[];}var d=md(cy);
if(d=='MAN'){op+=(P.op-op)*Math.min(1,dt*1.5);sp=pv;I=op;}
else{var ts=d=='AUTO'?P.sp:rsp();sp+=(ts-sp)*Math.min(1,dt*1.2);var e=(sp-pv)/50*100;I=clamp(I+e*dt/2,0,100);op=clamp(I+0.8*e,0,100);}
pv+=(50*op/100-pv)*Math.min(1,dt/1.2);
hist.push([cy,sp,pv+0.25*Math.sin(T*9),op]);if(d!=lastMd){lastMd=d;upd();}
for(var i=0;i<dots.length;i++){dots[i]+=dt*pv/50*0.6;if(dots[i]>1)dots[i]-=1;}}
function bub(x,y,t,on){ci(x,y,17,'#ffffff',on?'#d9622b':'#475569',2);ln(x-17,y,x+17,y,'#94a3b8',1);L(t,x,y-7,11,'#1a2333','center',1);}
function draw(){var d=md(cy),cas=d=='CAS';
L('Time compressed: each mode runs 8 s',20,22,11,'#5b6576','left');
rc(30,50,90,135,'#f8fafc','#475569',4);wave(32,118,92,183,'rgba(59,130,246,0.55)');stream(60,34,92);
ci(150,118,15,'#ffffff','#475569',2);L('LT',150,118,11,'#1a2333','center',1);ln(120,118,135,118,'#475569',2);
bub(150,62,'LIC',cas);ln(150,79,150,103,'#475569',1.5,[3,3]);
pipe(120,345,190,7,'#dbeafe');for(var i=0;i<dots.length;i++){var x=122+dots[i]*220;ci(x,190+4*Math.sin(i*2.1),2.5,'#1e63b8');}
ln(196,176,196,204,'#334155',2.5);bub(196,140,'FT',false);ln(196,157,196,171,'#475569',1.5);
var vx=282,vy=190,oo=op/100;C.fillStyle='#cbd5e1';C.beginPath();C.moveTo(vx-16,vy-11);C.lineTo(vx+16,vy+11);C.lineTo(vx+16,vy-11);C.lineTo(vx-16,vy+11);C.closePath();C.fill();C.strokeStyle='#475569';C.lineWidth=1.5;C.stroke();
ln(vx,vy,vx,150,'#475569',2.5);C.beginPath();C.arc(vx,150,15,Math.PI,0);C.closePath();C.fillStyle='#e2e8f0';C.fill();C.stroke();
rc(vx+20,150,8,40,'#e2e8f0','#94a3b8');rc(vx+20,190-40*oo,8,40*oo,'#16a34a');
bub(250,80,'FIC',true);L('101',250,88,10,'#5b6576','center');
ln(206,126,236,94,'#475569',1.5,[3,3]);ln(262,93,vx,135,'#475569',1.5,[3,3]);
C.setLineDash([5,7]);C.lineDashOffset=-T*30;ln(167,62,233,77,cas?'#d9622b':'#cbd5e1',cas?3:1.5,[5,7]);C.setLineDash([]);C.lineDashOffset=0;
if(cas)L('remote SP',224,56,11,'#d9622b','center',1);
rc(360,32,262,180,'#1a2333',null,10);L('FIC 101',374,48,12,'#fff','left',1);L(cas?'SP from LIC':d=='AUTO'?'Local SP':'SP tracks PV',608,48,11,'#fde68a','right',1);
var mods=['MAN','AUTO','CAS'];for(var k=0;k<3;k++){var on=mods[k]==d,bx=374+k*80;rc(bx,60,72,24,on?'#d9622b':'#334155',null,5);L(mods[k],bx+36,72,12,on?'#fff':'#94a3b8','center',1);if(on){C.globalAlpha=0.35+0.35*Math.sin(T*6);rc(bx-2,58,76,28,null,'#fde68a',6);C.globalAlpha=1;}}
var bars=[['SP',sp/50,'#fbbf24',m(sp,1)],['PV',pv/50,'#60a5fa',m(pv,1)],['OP',op/100,'#4ade80',m(op,0)+' %']];
for(var k=0;k<3;k++){var bx=398+k*76;rc(bx,96,30,80,'#334155');rc(bx,176-80*clamp(bars[k][1],0,1),30,80*clamp(bars[k][1],0,1),bars[k][2]);L(bars[k][0],bx+15,188,11,'#cbd5e1','center',1);L(bars[k][3],bx+15,202,12,'#fff','center',1);}
var x0=70,x1=620,y0=246,y1=336,X=function(t){return x0+t/PER*(x1-x0);},Y=function(f){return y1-(y1-y0)*f;};
rc(x0,y0,x1-x0,y1-y0,'#f8fafc','#e2e8f0');var bn=[[0,8,'Manual','#64748b'],[8,16,'Auto','#1e63b8'],[16,24,'Cascade','#d9622b']];
bn.forEach(function(b){rc(X(b[0]),y0-16,X(b[1])-X(b[0])-2,14,b[3],null,3);L(b[2],(X(b[0])+X(b[1]))/2,y0-9,11,'#fff','center',1);});
function cur(j,s,col){C.strokeStyle=col;C.lineWidth=2.2;C.beginPath();hist.forEach(function(h,i){var x=X(h[0]),y=Y(clamp(h[j]/s,0,1));if(i)C.lineTo(x,y);else C.moveTo(x,y);});C.stroke();}
cur(3,100,'#16a34a');cur(1,50,'#d97706');cur(2,50,'#1e63b8');ln(X(cy),y0,X(cy),y1,'#1a2333',1.5);
L('50 m³/h',x0-4,y0+6,11,'#5b6576','right');L('0',x0-4,y1-4,11,'#5b6576','right');
L('SP',x1-86,y1+12,11,'#d97706','left',1);L('PV',x1-58,y1+12,11,'#1e63b8','left',1);L('OP',x1-30,y1+12,11,'#16a34a','left',1);
mk(1,176,44);mk(2,222,134);mk(3,352,40);mk(4,310,196);mk(5,204,92);mk(6,24,290);}
"""
