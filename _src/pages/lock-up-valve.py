PAGE = dict(
    slug="lock-up-valve", grp="Control Valve", name="Pneumatic Lock Up Valve", kw="How a Lock Up Valve Works",
    title="How a Lock Up Valve Works: Animated Diagram and Formula",
    desc="How a lock up valve works, animated: when instrument air supply falls below the trip point it closes and traps air, so the control valve stays in place.",
    h1="How a Lock Up Valve Works",
    hero="Change the spring force, the diaphragm area and the normal air supply. Watch the supply fail and recover in a loop, see where the lock up valve trips and compare the actuator pressure with and without it.",
    quick="A lock up valve sits in the air line between the positioner and the actuator. It senses supply pressure, and when supply falls below its set point it closes, trapping air in the actuator so the control valve holds its last position.",
    intro=["Most control valves have a fail safe action set by the actuator spring: on air failure they open or close fully. Some services need the opposite, where the valve must stay exactly where it was, called fail in place or fail freeze.",
           "A pneumatic lock up valve gives that action. A diaphragm loaded by supply pressure holds a small valve open against a spring; when supply drops below the trip point the spring wins, the valve closes and the actuator air is trapped.",
           "When the supply recovers above the trip point the lock up valve opens again and the positioner takes back control. The hold lasts only as long as the trapped air does not leak away."],
    sliders=[("f", "Spring force", 300, 1200, 700, 10, 0, "N"),
             ("a", "Diaphragm area", 10, 40, 20, 1, 0, "cm²"),
             ("ps", "Normal air supply", 3, 7, 5, 0.1, 1, "bar")],
    outs=[("sp", "Trip set point"), ("mg", "Margin between supply and trip"), ("st", "Lock up valve now"), ("tv", "Control valve travel now")],
    legend=["Instrument air supply and gauge", "Valve positioner output", "Lock up valve sensing diaphragm and spring", "Lock up valve seat in the signal line", "Actuator holding the trapped air", "Pressure trend over one supply failure"],
    steps=["Instrument air supply is piped to the positioner and also to the sensing chamber under the lock up valve diaphragm.",
           "With normal supply the force on the diaphragm is greater than the spring force, so the lock up valve is held open and the positioner output passes freely to the actuator.",
           "If supply falls, for example on compressor failure or a broken header, the diaphragm force drops below the spring force at the trip point.",
           "The spring closes the lock up valve seat and traps the air in the actuator, so the control valve stays at its last position instead of going to its spring fail position.",
           "When supply rises back above the trip point the lock up valve reopens and the positioner resumes normal control."],
    formula=["Trip set point p = F ÷ A (spring force over diaphragm area)",
             "Locks when supply < p and reopens when supply rises back above p",
             "Margin = normal supply − p; keep it positive and clear of normal supply dips",
             "Example: 700 N ÷ 0.0020 m² = 350 000 Pa = 3.5 bar",
             "Margin = 5.0 − 3.5 = 1.5 bar"],
    parts=[("Sensing diaphragm", "Feels the supply pressure and pushes the valve open against the spring"),
           ("Set point spring", "Its preload, often adjustable, sets the trip pressure"),
           ("Seat and plug", "Small valve in the signal line that closes to trap the actuator air"),
           ("Sensing connection", "Tube from the supply line to the chamber under the diaphragm"),
           ("Actuator and tubing", "Volume that holds the trapped air; tight fittings decide how long the hold lasts")],
    uses=[("Fail in place control valves", "Holds a feed or fuel valve at its last opening during a short air failure."),
          ("Double acting piston actuators", "Two lock up valves trap air on both sides so the piston cannot drift."),
          ("Large dampers and louvres", "Keeps a damper from swinging under process force when air is lost."),
          ("Process restart", "Avoids a full valve stroke that could upset the plant while air is being restored.")],
    pros=["Simple pneumatic device with no electrical supply", "Holds the valve without needing a large air reservoir", "Reopens automatically when supply returns"],
    cons=["Hold time depends on leak tightness of the actuator, tubing and fittings", "Valve is frozen, so it cannot be moved by the control system until air returns", "Wrong set point causes nuisance trips or no protection at all"],
    tips=["Set the trip point below the lowest normal supply dip but above the highest actuator pressure the positioner needs, or the valve will start to move before it locks.",
          "Leak test the actuator, tubing and fittings; a small leak slowly lets the valve drift to its fail position even while locked.",
          "Function test by slowly closing the supply isolation valve and noting the trip and reset pressures on a test gauge.",
          "Check the cause and effect and process safety requirements; fail in place is not always the safe state for the process."],
    faq=[("What is the difference between fail safe and fail in place?", "Fail safe moves the valve to a set position, open or closed, by spring force. Fail in place keeps the valve where it was, which is what a lock up valve provides."),
         ("Does the lock up valve hold the valve forever?", "No. It holds only while the trapped air stays in the actuator, so leaks decide how long the position is kept."),
         ("Where is the lock up valve installed?", "In the tubing between the positioner output and the actuator, with its sensing port connected to the supply line."),
         ("Can a lock up valve be used with a double acting actuator?", "Yes. One lock up valve is fitted in each actuator line, or a dual lock up valve traps both sides together.")],
    cal=[("control-valve/actuator-volume-tank-calculator", "Actuator Volume Tank Calculator"), ("control-valve/actuator-thrust-calculator", "Actuator Thrust Calculator")],
    glo=[("fail-safe-position", "Fail Safe Position"), ("valve-actuator", "Valve Actuator"), ("valve-positioner", "Valve Positioner")],
    cmp=[],
    tool=[("tools/troubleshooting/control-valve-fault-finder", "Control Valve Fault Finder")],
    blog=("lock-up-valve-pneumatic-actuator", "Lock up valve for pneumatic actuators"))

SCENE = r"""
var ct=5.5,CY=12,PA=1.6,lp=1,ut=0;
function pset(){return P.f/(P.a*10);}
function sup(t){var p=P.ps;if(t<3)return p;if(t<6)return p+(1-p)*(t-3)/3;if(t<8)return 1;if(t<10)return 1+(p-1)*(t-8)/2;return p;}
function always(){return pset()>=P.ps;}
function lk(t){return always()||sup(t)<pset();}
function hold(){return Math.min(PA,always()?P.ps:pset());}
function pa(t){return lk(t)?hold():Math.min(PA,sup(t));}
function pn(t){return Math.min(PA,sup(t));}
function tv(p){return clamp((p-0.4)/2.0,0,1)*100;}
function upd(){var s=pset();o('sp',m(s,2)+' bar');o('mg',m(P.ps-s,2)+' bar'+(s>=P.ps?' (always locked)':''));o('st',lk(ct)?'Locked, air trapped':'Open, air passes');o('tv',m(tv(pa(ct)),1)+' % open');}
function step(dt){ct=(ct+dt)%CY;lp+=((lk(ct)?0:1)-lp)*Math.min(1,dt*8);ut+=dt;if(ut>0.2){ut=0;upd();}}
function dots(path,sp,col){var acc=0,off=T*sp;for(var k=0;k<path.length-1;k++){var a=path[k],b=path[k+1],l=Math.hypot(b[0]-a[0],b[1]-a[1]);for(var s=((off-acc)%16+16)%16;s<l;s+=16)ci(a[0]+(b[0]-a[0])*s/l,a[1]+(b[1]-a[1])*s/l,2.4,col);acc+=l;}}
function draw(){var s=sup(ct),L0=lk(ct),p=pa(ct),t=tv(p);
L('Air supply failure simulated in a 12 s loop',20,22,11,'#5b6576','left');
ci(60,84,22,'#ffffff','#334155',2);for(var k=0;k<=7;k++){var a=Math.PI*0.75+k/7*Math.PI*1.5;ln(60+16*Math.cos(a),84+16*Math.sin(a),60+20*Math.cos(a),84+20*Math.sin(a),'#64748b',1.5);}var ga=Math.PI*0.75+s/7*Math.PI*1.5;ln(60,84,60+15*Math.cos(ga),84+15*Math.sin(ga),'#d9622b',2.5);ci(60,84,3,'#1a2333');ln(60,106,60,130,'#334155',3);
L('Instrument air',20,152,11,'#1a2333','left',1);L(m(s,2)+' bar',20,168,12,s<pset()?'#b91c1c':'#1e63b8','left',1);
ln(20,130,200,130,'#334155',3);dots([[20,130],[200,130]],10+8*s,'#0891b2');
ln(150,130,150,74,'#334155',2);ln(150,74,330,74,'#334155',2);L('Sensing line',240,64,11,'#5b6576','center');
rc(200,105,80,55,'#1a2333',null,8);L('Positioner',240,122,11,'#cbd5e1','center',1);L(m(Math.min(PA,s),2)+' bar',240,142,11,'#4ade80','center',1);
ln(280,140,330,140,'#334155',3);if(!L0)dots([[280,140],[330,140]],18,'#d9622b');
var yd=70-6*lp;rc(330,32,80,26,'#f1f5f9','#475569',4);C.strokeStyle='#475569';C.lineWidth=2;C.beginPath();for(var k=0;k<=8;k++){var y=36+k*((yd-36)/8);C.lineTo(370+(k%2?9:-9),y);}C.stroke();
rc(330,58,80,30,'rgba(8,145,178,'+(0.1+0.5*s/7)+')','#475569',4);ln(332,yd,408,yd,'#1a2333',3);L('Spring',418,34,11,'#1a2333','left',1);
var py=128-20*lp;ln(370,yd,370,py,'#334155',3);rc(330,112,80,48,'#e2e8f0','#475569',4);ln(330,140,410,140,'#94a3b8',1);ln(370,112,370,132,'#475569',3);ln(370,148,370,160,'#475569',3);rc(363,py,14,22,L0?'#b91c1c':'#334155',null,3);
L(L0?'Locked':'Open',420,100,12,L0?'#b91c1c':'#1d7a46','left',1);
var tc=L0?'#d9622b':'#334155';ln(410,140,470,140,tc,3);ln(470,140,470,70,tc,3);ln(470,70,486,70,tc,3);if(!L0)dots([[410,140],[470,140],[470,70],[486,70]],18,'#d9622b');
C.fillStyle='rgba(217,98,43,'+(0.12+0.45*p/2.4)+')';C.strokeStyle='#334155';C.lineWidth=2;C.beginPath();C.ellipse(540,70,54,30,0,0,Math.PI*2);C.fill();C.stroke();L(m(p,2)+' bar',540,L0?60:70,12,'#1a2333','center',1);if(L0)L('trapped air',540,80,11,'#b91c1c','center',1);
var st=t/100*24;ln(540,100,540,212-st,'#334155',4);pipe(440,505,232,10);pipe(575,632,232,10);rc(505,206,70,52,'#e2e8f0','#475569',6);rc(530,236-st,20,12,'#334155');ln(510,244,570,244,'#475569',2);
L(m(t,0)+' % open',540,280,12,'#1d7a46','center',1);
var gx0=48,gx1=410,gy0=330,gy1=222,ky=(gy0-gy1)/7;rc(30,196,392,152,'#ffffff','#cbd5e1',8);function Y(v){return gy0-v*ky;}function X(tt){return gx0+(gx1-gx0)*tt/CY;}
for(var v=0;v<=7;v+=1){ln(gx0,Y(v),gx1,Y(v),'#f1f5f9',1);if(v%2==1)L(m(v,0),gx0-6,Y(v),10,'#5b6576','right');}
function plot(f,col,w,dsh){C.strokeStyle=col;C.lineWidth=w;C.setLineDash(dsh||[]);C.beginPath();for(var tt=0;tt<=CY;tt+=0.05){var x=X(tt),y=Y(f(tt));if(tt==0)C.moveTo(x,y);else C.lineTo(x,y);}C.stroke();C.setLineDash([]);}
var ps0=pset();ln(gx0,Y(Math.min(ps0,7)),gx1,Y(Math.min(ps0,7)),'#b91c1c',1.5,[6,4]);plot(sup,'#1e63b8',2);plot(pn,'#64748b',2,[4,3]);plot(pa,'#d9622b',2.5);
ln(X(ct),gy1-4,X(ct),gy0,'#1a2333',1.5);ci(X(ct),Y(s),4,'#1e63b8');ci(X(ct),Y(p),4,'#d9622b');
L('Supply',44,208,11,'#1e63b8','left',1);L('Trip point',100,208,11,'#b91c1c','left',1);L('Actuator',172,208,11,'#d9622b','left',1);L('Actuator, no lock up',238,208,11,'#64748b','left',1);
mk(1,92,66);mk(2,200,104);mk(3,320,30);mk(4,392,174);mk(5,604,46);mk(6,422,196);}
"""
