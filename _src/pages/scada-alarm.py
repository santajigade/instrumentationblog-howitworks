PAGE = dict(
    slug="scada-alarm", grp="SCADA", name="SCADA Alarm Lifecycle", kw="How the SCADA Alarm Lifecycle Works",
    title="How the SCADA Alarm Lifecycle Works: Animated Diagram",
    desc="How the SCADA alarm lifecycle works, animated: a noisy level crosses its setpoint, deadband and on delay stop chattering, and the alarm moves through states.",
    h1="How the SCADA Alarm Lifecycle Works",
    hero="Change the deadband, the on delay and the noise on the process value. Watch the alarm move through the ISA 18.2 states and see how deadband and delay stop a chattering alarm.",
    quick="A SCADA alarm starts in the normal state, becomes an unacknowledged alarm when the process value crosses its setpoint, moves to acknowledged when the operator accepts it, and returns to normal once the value comes back past the deadband. Deadband and on delay keep a noisy signal from making the alarm chatter.",
    intro=["Alarms tell the operator that something needs action now. When there are too many of them, or the same alarm keeps coming and going, the important ones get lost, which is why alarm handling is a field of its own.",
           "ISA 18.2 and IEC 62682 describe two lifecycles: the life of the whole alarm system, from philosophy and rationalization to monitoring and audit, and the states each single alarm passes through while the plant runs.",
           "This page animates the second one for a tank level high alarm. It shows how the alarm setpoint, the deadband and the on delay decide when the alarm comes in and when it clears."],
    sliders=[("db", "Alarm deadband", 0, 10, 2, 0.5, 1, "%"), ("dly", "On delay", 0, 10, 3, 0.5, 1, "s"), ("nz", "Noise on the level signal", 0, 6, 3, 0.5, 1, "%")],
    outs=[("set", "Alarm comes in"), ("clr", "Alarm returns to normal"), ("st", "Present alarm state"), ("cnt", "Alarms raised in the last 60 s")],
    legend=["Tank level trend (process value)", "High alarm setpoint at 80 %", "Clear limit: setpoint minus deadband", "On delay timer", "Alarm states per ISA 18.2", "Operator acknowledge"],
    steps=["Normal: the level is below the setpoint and the alarm is inactive and acknowledged.",
           "The level rises to or above 80 % and stays there for the on delay, so the alarm becomes active and unacknowledged; the HMI flashes and sounds.",
           "The operator acknowledges it; the alarm stays active but stops flashing until the condition clears.",
           "The level falls below the setpoint minus the deadband, so the alarm returns to normal.",
           "If the level clears before anyone acknowledges, the alarm sits in return to normal unacknowledged until the operator acknowledges it."],
    formula=["Alarm comes in when PV ≥ setpoint continuously for the on delay",
             "Alarm clears when PV < setpoint − deadband",
             "Alarm rate = alarms raised ÷ time, judged per operator position",
             "Example settings: setpoint 80 %, deadband 2 %, on delay 3 s",
             "Example: the level must stay at or above 80 % for 3 s to raise the alarm, and must fall below 80 − 2 = 78 % to clear it"],
    parts=[("Alarm setpoint", "Value at which the condition becomes abnormal, set during rationalization"),
           ("Deadband", "Gap between the alarm and clear values that stops chattering near the setpoint"),
           ("On and off delays", "Times the condition must persist before the alarm comes in or clears"),
           ("Alarm summary and banner", "HMI displays that show active and unacknowledged alarms with priority"),
           ("Alarm and event journal", "Record of every state change for analysis and audit")],
    uses=[("Water distribution SCADA", "Reservoir high and low level alarms with noisy level signals."),
          ("Pipeline monitoring", "Pressure alarms at remote stations polled over slow links."),
          ("Power distribution", "Breaker trip and feeder overload alarms sent to a control centre."),
          ("Alarm rationalization reviews", "Choosing setpoints, deadbands and delays for every alarm in a plant.")],
    pros=["Deadband and on delay remove most chattering alarms at almost no cost", "Clear states tell the operator what is new and what is already known", "Journalled state changes make alarm rate and bad actor analysis possible"],
    cons=["Too much delay hides a real fast rising problem", "Too large a deadband keeps an alarm standing long after the process recovers", "Settings must be reviewed under management of change, not edited freely"],
    tips=["Look at the top ten most frequent alarms every week; a few bad actors usually create most of the load.",
          "Choose deadband from the signal noise seen on the trend, not by habit, and record why in the alarm database.",
          "Use on delay for slow noisy signals such as levels, but keep it short or zero for fast safety related alarms.",
          "Never let operators silence a nuisance alarm by changing its limit; use shelving with a time limit and fix the cause."],
    faq=[("What are the stages of the ISA 18.2 alarm management lifecycle?", "Philosophy, identification, rationalization, detailed design, implementation, operation, maintenance, monitoring and assessment, management of change and audit."),
         ("What is a chattering alarm?", "An alarm that comes in and clears repeatedly in a short time, usually because a noisy signal sits close to the setpoint. Deadband and on delay are the usual cures."),
         ("How many alarms can an operator handle?", "ISA 18.2 gives about 150 alarms per day per operator position, roughly one every 10 minutes, as very likely acceptable and about 300 per day as the maximum manageable."),
         ("What is alarm shelving?", "Shelving lets the operator temporarily hide a nuisance alarm under control, usually with a time limit, so it returns automatically and is recorded.")],
    cal=[],
    glo=[("alarm-management", "Alarm Management")],
    cmp=[],
    tool=[("downloads/excel-calculators/alarm-rationalization-excel", "Alarm Rationalization Excel"), ("downloads/templates/alarm-and-trip-list", "Alarm and Trip List Template")],
    blog=("scada-alarm-management", "SCADA alarm management"))

SCENE = r"""
var pre=0,SP=80,act=false,ack=true,tOn=0,unT=0,hist=[],ev=[],lastS='';
function pv(){return 77+6*Math.sin(T*2*Math.PI/16)+P.nz*(0.6*Math.sin(T*3.1)+0.4*Math.sin(T*7.3+1));}
function state(){return !act&&ack?'Normal':act&&!ack?'Unacknowledged':act&&ack?'Acknowledged':'Return to normal, unacknowledged';}
function upd(){if(!pre){pre=1;for(var k=0;k<1000;k++){T+=0.02;step(0.02);}}o('set','PV ≥ '+m(SP,0)+' % for '+m(P.dly,1)+' s');o('clr','PV < '+m(SP-P.db,1)+' %');o('st',state());var n=0;for(var i=0;i<ev.length;i++)if(T-ev[i]<=60)n++;o('cnt',n+'');}
function step(dt){var v=pv();if(v>=SP)tOn+=dt;else tOn=0;
if(!act&&tOn>=P.dly&&v>=SP){act=true;ack=false;unT=0;ev.push(T);}
if(act&&v<SP-P.db)act=false;
if(!ack){unT+=dt;if(unT>2.5)ack=true;}
hist.push([T,v,act]);while(hist.length&&T-hist[0][0]>20)hist.shift();while(ev.length&&T-ev[0]>60)ev.shift();
var s=state()+ev.length;if(s!=lastS){lastS=s;upd();}}
function draw(){var x0=40,x1=380,y0=50,y1=290,lo=60,hi=95;function Y(v){return y1-(v-lo)/(hi-lo)*(y1-y0);}
L('Process noise and timing shown in seconds for the demo',20,22,11,'#5b6576','left');
rc(x0,y0,x1-x0,y1-y0,'#f8fafc','#cbd5e1',6);
for(var i=1;i<hist.length;i++){if(hist[i][2]){var xa=x1-(T-hist[i-1][0])/20*(x1-x0),xb=x1-(T-hist[i][0])/20*(x1-x0);rc(xa,y0+1,xb-xa+0.5,y1-y0-2,'rgba(239,68,68,0.12)');}}
ln(x0,Y(SP),x1,Y(SP),'#dc2626',2);L('Setpoint 80 %',x0+8,y0+16,11,'#dc2626','left',1);
ln(x0,Y(SP-P.db),x1,Y(SP-P.db),'#f59e0b',1.5,[5,4]);L('Clear '+m(SP-P.db,1)+' %',x0+110,y0+16,11,'#a8620a','left',1);
C.strokeStyle='#1e63b8';C.lineWidth=2;C.beginPath();hist.forEach(function(h,i){var x=x1-(T-h[0])/20*(x1-x0),y=Y(h[1]);if(i)C.lineTo(x,y);else C.moveTo(x,y);});C.stroke();
var v=pv();ci(x1,Y(v),4,'#1e63b8');L('Level '+m(v,1)+' %',x1-4,y1-10,11,'#1e63b8','right',1);L('last 20 s',x0+6,y1-10,11,'#5b6576','left');
var tw=150,tx=x0,ty=312;rc(tx,ty,tw,12,'#e2e8f0');var fr=P.dly>0?Math.min(tOn/P.dly,1):(tOn>0?1:0);rc(tx,ty,tw*fr,12,fr>=1?'#dc2626':'#f59e0b');L('On delay '+m(Math.min(tOn,P.dly),1)+' / '+m(P.dly,1)+' s',tx+tw+8,ty+6,11,'#1a2333','left',1);
var st=state(),bx=[[420,60,'Normal'],[530,60,'Unacknowledged'],[530,170,'Acknowledged'],[420,170,'Return to normal, unacknowledged']],lab=['Normal','Active unack','Active ack','RTN unack'];
ar(500,84,528,84,'#64748b',2);ar(570,110,570,168,'#64748b',2);ar(532,174,498,108,'#64748b',2);ar(532,104,498,170,'#64748b',2);ar(460,168,460,112,'#64748b',2);
for(var k=0;k<4;k++){var b=bx[k],on=b[2]==st,fl=on&&!ack&&Math.floor(T*3)%2==0;rc(b[0],b[1],80,50,on?(k==0?'#dcfce7':fl?'#fecaca':'#fee2e2'):'#f8fafc',on?(k==0?'#16a34a':'#dc2626'):'#cbd5e1',8);if(on){C.lineWidth=2.5;C.stroke();}L(lab[k],b[0]+40,b[1]+25,11,'#1a2333','center',1);}
L('ISA 18.2 alarm states',515,44,11,'#5b6576','center',1);
var ab=!ack;rc(440,250,160,40,ab?(Math.floor(T*3)%2?'#dc2626':'#991b1b'):'#334155',null,8);L(ab?'ACK (operator)':'Acknowledged',520,270,12,'#fff','center',1);
L('Alarms in last 60 s: '+ev.length,520,312,11,'#1a2333','center',1);
mk(1,x1+12,Y(v)-14);mk(2,x1-14,Y(SP)-14);mk(3,x1-40,Y(SP-P.db)+14);mk(4,tx-12,ty+6);mk(5,420,44);mk(6,612,250);}
"""
