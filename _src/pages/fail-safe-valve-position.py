PAGE = dict(
    slug="fail-safe-valve-position", grp="Control Valve", name="Fail Safe Valve Position", kw="How Fail Safe Valve Positions Work",
    title="How Fail Safe Valve Positions Work: Animated Diagram and Formula",
    desc="How fail safe valve positions work, animated: on air failure the actuator spring drives the valve fail closed or fail open, or a lock up holds it in place.",
    h1="How Fail Safe Valve Positions Work",
    hero="Pick the fail action, set the controller output and the diaphragm area. Watch the instrument air fail and recover in a loop and see where the spring sends the valve.",
    quick="A pneumatic control valve is moved by air against a spring, so when the air fails the spring takes over. Putting the spring above or below the diaphragm makes the valve fail closed or fail open, and a lock up valve can trap the air so it fails in place.",
    intro=["Every control loop must be designed for the moment the instrument air, the signal or the power is lost. The fail safe position is the valve position the process designer chooses for that moment, based on what keeps people, plant and product safe.",
           "In a spring and diaphragm actuator, air pressure on the diaphragm fights a spring. Air to open (fail closed) has the air under the diaphragm and the spring pushing the valve shut, while air to close (fail open) has the air above and the spring pushing it open.",
           "Some services need the valve to stay where it is, called fail in place, fail last or fail locked. A lock up valve in the actuator tubing traps the air on supply failure, and the hold lasts only as long as the trapped air does not leak away."],
    sliders=[("act", "Fail action: 1 fail closed, 2 fail open, 3 fail in place", 1, 3, 1, 1, 0, ""),
             ("out", "Controller output (wanted opening)", 0, 100, 60, 1, 0, "%"),
             ("a", "Diaphragm effective area", 200, 1000, 500, 10, 0, "cm²")],
    outs=[("p", "Actuator air pressure (bench set 0.2 to 1.0 bar)"), ("f", "Air force on the diaphragm F = p × A"), ("now", "Valve opening now"), ("fp", "Valve position on air failure")],
    legend=["Instrument air supply and gauge", "Valve positioner", "Actuator air chamber and diaphragm", "Return spring that sets the fail action", "Valve plug and seat", "Status panel: normal and failure position"],
    steps=["The process designer decides what the valve must do on loss of air or signal: close, open or stay in place, usually recorded in the instrument datasheet and cause and effect.",
           "For fail closed the actuator is built air to open: air under the diaphragm lifts the stem against a spring that pushes the plug onto the seat.",
           "For fail open the actuator is built air to close: air above the diaphragm pushes the stem down and the spring below lifts the plug off the seat.",
           "On air failure the actuator pressure drops to zero and the stored spring force drives the valve fully to its fail position.",
           "For fail in place a lock up valve senses the supply, closes below its trip point and traps the actuator air so the valve stays at its last opening."],
    formula=["Air force on the diaphragm F = p × A",
             "Bench set 0.2 to 1.0 bar: air to open p = 0.2 + 0.8 × opening ÷ 100; air to close p = 0.2 + 0.8 × (1 − opening ÷ 100)",
             "On air failure p = 0, so only the spring acts: air to open goes to 0 %, air to close goes to 100 %, lock up holds the last opening",
             "Example (fail closed, 60 % output, 500 cm²): p = 0.2 + 0.8 × 0.60 = 0.68 bar",
             "F = 68 000 Pa × 0.05 m² = 3400 N; on air failure the valve closes to 0 %"],
    parts=[("Diaphragm and casing", "Turns air pressure into stem force; the air connection above or below sets air to close or air to open"),
           ("Return spring", "Stores the energy that drives the valve to its fail position when air is lost"),
           ("Positioner", "Sends the actuator the air pressure needed for the wanted opening and can be set direct or reverse"),
           ("Lock up valve", "Traps actuator air on supply failure to give fail in place action"),
           ("Plug, seat and stem", "Throttle the process flow; the stem links the plug to the diaphragm")],
    uses=[("Fuel gas to a burner", "Usually fail closed so a fire cannot be fed when air is lost."),
          ("Cooling water to a reactor", "Usually fail open so cooling continues during an air failure."),
          ("Compressor anti surge valve", "Usually fail open to protect the machine from surge."),
          ("Feed or level control on a large unit", "Sometimes fail in place to avoid a sudden upset while air is restored.")],
    pros=["Spring return gives a fail action with no external energy", "Fail direction is chosen at design and documented for every loop", "Fail in place option avoids full stroke upsets where the process needs it"],
    cons=["Spring force reduces the thrust left for shutoff and for fighting process forces", "Changing the fail action means rebuilding or replacing the actuator", "Fail in place holds only while the trapped air does not leak away"],
    tips=["Check the fail action on the datasheet, the actuator nameplate and the cause and effect before any work, and confirm they agree.",
          "Prove the fail action by isolating the air supply during commissioning or a turnaround and watch the valve move the right way.",
          "When an actuator is reversed for a new fail action, also reverse the positioner action so a rising signal still opens the valve as the control system expects.",
          "For fail in place valves, leak test the actuator and tubing, because a small leak lets the valve creep toward its spring position."],
    faq=[("What is the difference between air to open and fail closed?", "They describe the same valve. Air to open needs air to lift the plug, so when air is lost the spring closes it, which is fail closed."),
         ("Who decides the fail safe position?", "The process and safety design team decide it during hazard studies, based on which position keeps the plant in a safe state. Instrument engineers then select the actuator to match."),
         ("Does a fail closed valve also close on loss of the 4 to 20 mA signal?", "With a positioner set for air to open, a loss of signal drives the output toward zero air, so the valve closes. Confirm the positioner behaviour on signal loss in its manual, because settings can change it."),
         ("What does fail locked or fail last mean?", "It is another name for fail in place. A lock up valve or a locking device keeps the valve at its last position until air returns.")],
    cal=[("control-valve/actuator-thrust-calculator", "Actuator Thrust Calculator"), ("control-valve/actuator-bench-set-calculator", "Actuator Bench Set Calculator")],
    glo=[("fail-safe-position", "Fail Safe Position"), ("air-to-open", "Air to Open"), ("valve-actuator", "Valve Actuator"), ("valve-positioner", "Valve Positioner")],
    cmp=[],
    tool=[("tools/troubleshooting/control-valve-fault-finder", "Control Valve Fault Finder"), ("tools/practice-tests/control-valve-and-pid-quiz", "Control Valve and PID Quiz")],
    blog=("fail-safe-valve-position-fail-open-fail-closed-fail-locked", "Fail safe valve position: fail open, fail closed and fail locked"))

SCENE = r"""
var CY=10,ct=0.5,tr=60,ut=0,pr=0.68;
function act(){return Math.round(P.act);}
function air(t){return t<5||t>=8;}
function pOf(x){return act()==2?0.2+0.8*(1-x/100):0.2+0.8*x/100;}
function tgt(t){if(air(t))return P.out;if(act()==1)return 0;if(act()==2)return 100;return P.out;}
function pNow(t){if(air(t))return pOf(P.out);return act()==3?pOf(P.out):0;}
function fname(){return act()==1?'Closed, 0 %':act()==2?'Fully open, 100 %':'Stays at '+m(P.out,0)+' %';}
function upd(){var p=pOf(P.out);o('p',m(p,2)+' bar');o('f',m(p*1e5*P.a/1e4,0)+' N');o('now',m(tr,0)+' % open'+(air(ct)?'':' (air failed)'));o('fp',fname());}
function step(dt){ct=(ct+dt)%CY;tr+=(tgt(ct)-tr)*Math.min(1,dt*2.5);pr+=(pNow(ct)-pr)*Math.min(1,dt*4);ut+=dt;if(ut>0.2){ut=0;upd();}}
function dots(path,sp,col){var acc=0,off=T*sp;for(var k=0;k<path.length-1;k++){var a=path[k],b=path[k+1],l=Math.hypot(b[0]-a[0],b[1]-a[1]);for(var s=((off-acc)%16+16)%16;s<l;s+=16)ci(a[0]+(b[0]-a[0])*s/l,a[1]+(b[1]-a[1])*s/l,2.4,col);acc+=l;}}
function spring(x,y1,y2){C.strokeStyle='#475569';C.lineWidth=2;C.beginPath();for(var k=0;k<=10;k++){var y=y1+k*(y2-y1)/10;C.lineTo(x+(k%2?14:-14),y);}C.stroke();}
function draw(){var A=air(ct),a=act(),sup=A?4:0,yd=110-30*tr/100,lock=a==3&&!A;
L('Air failure simulated in a 10 s loop, valve travel shown enlarged',20,22,11,'#5b6576','left');
ci(52,78,22,'#ffffff','#334155',2);for(var k=0;k<=6;k++){var g=Math.PI*0.75+k/6*Math.PI*1.5;ln(52+16*Math.cos(g),78+16*Math.sin(g),52+20*Math.cos(g),78+20*Math.sin(g),'#64748b',1.5);}var ga=Math.PI*0.75+sup/6*Math.PI*1.5;ln(52,78,52+15*Math.cos(ga),78+15*Math.sin(ga),'#d9622b',2.5);ci(52,78,3,'#1a2333');
L('Air supply',62,116,11,'#1a2333','left',1);L(A?'Normal':'Failed',62,132,12,A?'#1d7a46':'#b91c1c','left',1);
ln(52,100,52,160,'#334155',3);ln(52,160,110,160,'#334155',3);if(A)dots([[52,100],[52,160],[110,160]],20,'#0891b2');
rc(110,140,80,46,'#1a2333',null,8);L('Positioner',150,154,11,'#cbd5e1','center',1);L(m(A?pOf(P.out):0,2)+' bar',150,172,11,'#4ade80','center',1);
var ty=a==2?56:128,tc=pr>0.05?'#d9622b':'#94a3b8';ln(190,163,230,163,tc,3);ln(230,163,230,ty,tc,3);ln(230,ty,290,ty,tc,3);if(A)dots([[190,163],[230,163],[230,ty],[290,ty]],18,'#d9622b');
if(a==3){var lc=lock?'#b91c1c':'#475569';rc(248,ty-12,26,24,lock?'#fee2e2':'#e2e8f0',lc,4);ln(261,ty-8,261,ty+8,lc,2.5);L(lock?'Locked':'Lock up',261,ty-22,11,lc,'center',1);}
rc(290,40,140,100,'#f1f5f9','#475569',8);var ac='rgba(217,98,43,'+(0.08+0.5*pr)+')';
if(a==2){rc(292,42,136,yd-42,ac);spring(360,yd,138);L('Air',300,52,11,'#1a2333','left',1);}else{rc(292,yd,136,138-yd,ac);spring(360,42,yd);L('Air',300,128,11,'#1a2333','left',1);}
ln(292,yd,428,yd,'#1a2333',3.5);L(a==2?'Air to close':'Air to open',440,48,11,'#1a2333','left',1);
var pb=yd+158;ln(360,yd,360,pb-20,'#334155',4);ln(320,140,320,212,'#475569',2);ln(400,140,400,212,'#475569',2);
pipe(150,312,270,14);pipe(408,560,270,14);rc(312,212,96,98,'#e2e8f0','#475569',10);
rc(316,264,30,8,'#64748b');rc(374,264,30,8,'#64748b');rc(348,pb-22,24,22,'#334155',null,4);
var fl=tr/100;if(fl>0.01){for(var k=0;k<16;k++){var q=((T*(0.25+0.6*fl)+k/16)%1),x=150+q*410,y=270+5*Math.sin(k*1.7+T*2);ci(x,y,2.6,'rgba(8,145,178,'+(0.35+0.6*fl)+')');}}
L('Process flow',196,308,11,'#5b6576','center');L(m(tr,0)+' % open',470,312,12,'#1d7a46','left',1);
rc(470,62,160,148,'#ffffff','#cbd5e1',8);L(['','Fail closed','Fail open','Fail in place'][a],482,78,12,'#1a2333','left',1);
L('Normal: '+m(P.out,0)+' % open',482,100,11,'#1e63b8','left',1);L('Air failure:',482,120,11,'#b91c1c','left',1);L(fname(),482,136,11,'#b91c1c','left',1);
rc(482,152,136,14,'#f1f5f9','#cbd5e1',3);rc(482,152,136*tr/100,14,A?'#1e63b8':'#b91c1c',null,3);L('Travel now',482,182,11,'#5b6576','left');var fx=482+136*(a==1?0:a==2?1:P.out/100);ln(fx,148,fx,170,'#b91c1c',2,[3,2]);
mk(1,84,62);mk(2,150,206);mk(3,442,yd+(a==2?-16:16));mk(4,318,a==2?(yd+138)/2:(42+yd)/2);mk(5,394,pb-14);mk(6,620,62);}
"""
