PAGE = dict(
    slug="idmt-relay", grp="Electrical", name="IDMT Overcurrent Relay", kw="How an IDMT Overcurrent Relay Works",
    title="How an IDMT Overcurrent Relay Works: Curve, Formula, Example",
    desc="How an IDMT overcurrent relay works, animated: CT current, plug setting and TMS set the trip time on the IEC standard inverse curve. Try a fault.",
    h1="How an IDMT Overcurrent Relay Works",
    hero="Set the fault current, the plug setting and the time multiplier. Watch the relay measure the CT current, run its timer along the inverse curve and trip the breaker.",
    quick="An IDMT overcurrent relay measures the current from a CT and starts timing when it rises above the plug setting. The higher the current, the shorter the trip time, following an inverse time curve scaled by the time multiplier setting (TMS).",
    intro=["IDMT stands for inverse definite minimum time. It is the most common protection for feeders, transformers and motors, where a small overload should be allowed for a while but a heavy fault must be cleared fast.",
           "The relay compares the CT secondary current with its plug setting to get the plug setting multiplier (PSM). It then picks a trip time from a standard curve, and the time multiplier setting (TMS) shifts the whole curve up or down.",
           "Because each relay up the network can be given a slower curve, the relay closest to the fault trips first. This grading by time is the basis of overcurrent coordination in plant electrical systems."],
    sliders=[("ifl", "Fault current (primary)", 200, 4000, 4000, 50, 0, "A"), ("ps", "Plug setting (CT 400/1 A)", 50, 200, 100, 25, 0, "%"), ("tms", "Time multiplier setting", 0.05, 1, 0.2, 0.05, 2, "")],
    outs=[("ir", "Relay current (CT secondary)"), ("psm", "Plug setting multiplier (PSM)"), ("t", "Trip time, IEC standard inverse"), ("vi", "Trip time if very inverse curve")],
    legend=["Current transformer 400/1 A", "Circuit breaker", "Fault on the feeder", "Relay measuring element", "Inverse time element (timer)", "Operating curve: time vs PSM"],
    steps=["The CT steps the feeder current down to a small secondary current that feeds the relay.",
           "The relay divides this current by its pickup value (plug setting × CT secondary rating) to get the PSM.",
           "If the PSM is above 1 the relay picks up and starts its inverse time element.",
           "The timer runs for the time given by the curve: high PSM gives a short time, low PSM a long time.",
           "When the timer completes, the trip contact closes, the breaker opens and the fault current stops."],
    formula=["t = TMS × 0.14 ÷ (PSM^0.02 − 1) for the IEC standard inverse curve",
             "PSM = relay current ÷ (plug setting × CT secondary rating), relay current = fault current ÷ CT ratio",
             "Other IEC curves: very inverse 13.5 ÷ (PSM − 1), extremely inverse 80 ÷ (PSM² − 1), each × TMS",
             "Example: 4000 A fault, CT 400/1, plug 100 %: relay current 10 A, PSM = 10 ÷ 1 = 10",
             "t = 0.2 × 0.14 ÷ (10^0.02 − 1) = 0.2 × 0.14 ÷ 0.0471 ≈ 0.59 s; very inverse gives 0.2 × 13.5 ÷ 9 = 0.30 s"],
    parts=[("Current transformer", "Gives a secondary current in proportion to the feeder current, commonly 1 A or 5 A rated"), ("Plug setting", "Pickup current of the relay as a percentage of the CT secondary rating"),
           ("Time multiplier setting", "Scales the operating time of the whole curve, usually 0.05 to 1"), ("Inverse time element", "Induction disc in old relays, a digital timer in numerical relays"),
           ("Trip contact and breaker", "Trip contact energizes the breaker trip coil to clear the fault")],
    uses=[("Feeder protection", "Clears overloads and faults on outgoing cables from a switchboard."), ("Transformer backup", "Acts as backup to differential protection on power transformers."),
          ("Motor feeders", "Protects large HT motors together with thermal and instantaneous elements."), ("Grading studies", "Coordinates upstream and downstream relays so the nearest relay trips first.")],
    pros=["Fast clearing of heavy faults and tolerance of short overloads", "Simple to grade with time margins between relays", "Standard curves make settings portable between relays"],
    cons=["Trip time grows long at low fault levels, close to the pickup", "Grading margins add delay at relays near the source", "CT saturation at very high fault current can distort the measured current"],
    tips=["Always confirm the CT ratio and secondary rating in the relay settings before testing, a 1 A relay fed from a 5 A CT will see five times the current.", "Use a secondary injection test set at several PSM values and compare the trip time with the curve formula.",
          "Keep a grading margin of a few hundred milliseconds between relays in series, as given in your protection study.", "Add an instantaneous high set element for close in faults so the IDMT curve is not the only fast protection."],
    faq=[("What does IDMT mean?", "Inverse definite minimum time. The trip time falls as current rises, and at very high currents it levels off toward a definite minimum time."),
         ("What is PSM?", "The plug setting multiplier is the relay current divided by the pickup current. A PSM of 10 means the current is ten times the setting."),
         ("What does TMS do?", "The time multiplier setting scales the trip time. TMS 0.5 gives half the time of TMS 1 at every PSM."),
         ("Why is there no trip below PSM 1?", "Below pickup the relay treats the current as normal load. The curve formula also gives an infinite time as PSM approaches 1.")],
    cal=[("electrical/idmt-relay-calculator", "IDMT Relay Calculator"), ("electrical/cable-short-circuit-calculator", "Cable Short Circuit Calculator")],
    glo=[],
    cmp=[],
    blog=("idmt-relay-characteristics-tms-psm", "IDMT relay characteristics, TMS and PSM"))

SCENE = r"""
var ph=0,tm=0,st=0,tr=false;
var CTR=400;
function ir(){return P.ifl/CTR;}
function psm(){return ir()/(P.ps/100);}
function tsi(p){return P.tms*0.14/(Math.pow(p,0.02)-1);}
function tvi(p){return P.tms*13.5/(p-1);}
function upd(){var p=psm();o('ir',m(ir(),2)+' A');o('psm',m(p,2));o('t',p>1?m(tsi(p),2)+' s':'No trip, below pickup');o('vi',p>1?m(tvi(p),2)+' s':'No trip, below pickup');}
function step(dt){ph+=dt;var p=psm();
if(st===0){tr=false;tm=0;if(ph>1.4){st=1;ph=0;}}
else if(st===1){if(p>1){tm+=dt/3;if(tm>=1){tm=1;st=2;ph=0;tr=true;}}else if(ph>4){st=0;ph=0;}}
else if(st===2){if(ph>1.8){st=0;ph=0;}}}
function lx(p){return 360+Math.log(p)/Math.log(20)*255;}
function ly(t){return 310-(Math.log(t)/Math.LN10+1)/3*180;}
function draw(){var p=psm(),fault=st===1||(st===2&&ph<0.05),flow=!tr,I=fault?1:0.15;
L('Timer sped up or slowed to fit; readouts show real values',20,22,11,'#5b6576','left');
rc(26,46,8,48,'#1a2333');L('Bus',30,104,11,'#5b6576','center',1);ln(34,70,170,70,'#475569',3);
ci(104,70,11,null,'#1e63b8',2.5);ci(116,70,11,null,'#1e63b8',2.5);L('CT',110,50,11,'#1e63b8','center',1);
rc(170,58,40,24,tr?'#fee2e2':'#dcfce7','#334155',4);L(tr?'Open':'Closed',190,70,11,'#1a2333','center',1);L('Breaker',190,48,11,'#5b6576','center',1);
ln(210,70,tr?210:330,70,'#475569',3);if(tr){ln(214,70,232,58,'#475569',3);}ln(240,70,610,70,tr?'#cbd5e1':'#475569',3);ar(590,70,612,70,tr?'#cbd5e1':'#475569',3);L('Feeder to load',560,52,11,'#5b6576','center',1);
if(flow){var sp=fault?160:40;for(var k=0;k<10;k++){var x=40+((T*sp+k*57)%570);if((x<210||!tr)&&!(x>94&&x<128)&&!(x>164&&x<216))ci(x,70,2.6,fault?'#ef4444':'#22c55e');}}
if(fault){var fl=Math.sin(T*30)>0;C.strokeStyle=fl?'#ef4444':'#f59e0b';C.lineWidth=3;C.beginPath();C.moveTo(480,73);C.lineTo(472,86);C.lineTo(486,86);C.lineTo(476,99);C.stroke();ln(468,101,488,101,'#475569',2);L('Fault',462,90,11,'#ef4444','right',1);}
ln(110,82,110,120,'#1e63b8',1.5,[4,3]);ln(190,120,190,82,tr?'#ef4444':'#94a3b8',1.5,[4,3]);
rc(30,120,300,202,'#f8fafc','#cbd5e1',10);L('IDMT relay',44,134,12,'#1a2333','left',1);L('Trip',198,134,11,tr?'#ef4444':'#5b6576','left',1);
rc(44,146,272,64,'#ffffff','#e2e8f0',6);var a=fault?18:18*0.15/Math.max(1,p);a=Math.min(18,a);
C.strokeStyle='#1e63b8';C.lineWidth=2;C.beginPath();for(var x=48;x<=312;x+=3){var y=184-(tr?0:a*Math.sin((x/18)-T*8));if(x===48)C.moveTo(x,y);else C.lineTo(x,y);}C.stroke();
L('CT secondary current',50,154,11,'#5b6576','left');
L('Relay current '+m(tr?0:(fault?ir():ir()*0.06),2)+' A',44,226,11,'#1a2333','left',1);L('Pickup '+m(P.ps/100,2)+' A',316,226,11,'#1a2333','right',1);
L('PSM '+(fault?m(p,2):'below 1'),44,246,11,p>1&&fault?'#d9622b':'#1a2333','left',1);L('TMS '+m(P.tms,2),316,246,11,'#1a2333','right',1);
rc(44,264,272,20,'#e2e8f0','#cbd5e1',4);rc(44,264,272*tm,20,tr?'#ef4444':'#f59e0b',null,4);
var tt=p>1?tsi(p):0;L(p>1?('Timer '+m(tm*tt,2)+' of '+m(tt,2)+' s'):(fault?'Below pickup: timer does not start':'Normal load, relay reset'),180,298,11,'#1a2333','center',1);
if(tr){var g=0.5+0.5*Math.sin(T*10);ci(240,134,6+2*g,'#ef4444');}else ci(240,134,6,'#cbd5e1');
var x0=360,x1=615,y0=130,y1=310;rc(x0,y0,x1-x0,y1-y0,'#ffffff','#e2e8f0');L('Trip time t, s vs PSM (log scales)',x0,118,11,'#1e63b8','left',1);
[1,2,5,10,20].forEach(function(v){ln(lx(v),y0,lx(v),y1,'#eef2f7',1);L(String(v),lx(v),y1+10,11,'#5b6576','center');});
[0.1,1,10,100].forEach(function(v){ln(x0,ly(v),x1,ly(v),'#eef2f7',1);L(v<1?m(v,1):String(v),x0-4,ly(v),11,'#5b6576','right');});
L('PSM',x1,y1+22,11,'#5b6576','right',1);
function curve(f,col,w,d){C.save();C.beginPath();C.rect(x0,y0,x1-x0,y1-y0);C.clip();C.strokeStyle=col;C.lineWidth=w;C.setLineDash(d||[]);C.beginPath();var s=0;for(var q=1.03;q<=20;q*=1.02){var t=clamp(f(q),0.05,500),y=ly(t);if(!s){C.moveTo(lx(q),y);s=1;}else C.lineTo(lx(q),y);}C.stroke();C.setLineDash([]);C.restore();}
curve(tvi,'#94a3b8',1.5,[5,4]);curve(tsi,'#1e63b8',2.5);
rc(x1-146,y0+6,140,40,'rgba(255,255,255,0.92)','#e2e8f0',4);ln(x1-138,y0+18,x1-114,y0+18,'#1e63b8',2.5);L('standard inverse',x1-108,y0+18,11,'#1e63b8','left',1);ln(x1-138,y0+34,x1-114,y0+34,'#94a3b8',1.5,[5,4]);L('very inverse',x1-108,y0+34,11,'#5b6576','left');
if(p>1){var px=lx(Math.min(p,20)),py=ly(clamp(tsi(p),0.1,100));ci(px,py,5,'#d9622b');ci(px,py,8+3*Math.sin(T*5),null,'#d9622b',1.5);}
else L('PSM below 1: no trip',x0+8,y1-12,11,'#d9622b','left',1);
mk(1,110,96);mk(2,190,102);mk(3,500,90);mk(4,300,158);mk(5,300,298);mk(6,x0+14,y1-14);}
"""
