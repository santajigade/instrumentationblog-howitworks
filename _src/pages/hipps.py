PAGE = dict(
    slug="hipps", grp="Safety", name="HIPPS High Integrity Pressure Protection", kw="How a HIPPS System Works",
    title="How a HIPPS System Works: Animated Diagram and Timing",
    desc="How a HIPPS system works, animated: three pressure transmitters vote 2oo3 and two shutdown valves close before the protected pipe passes design pressure.",
    h1="How a HIPPS System Works",
    hero="Change the pressure rise rate, the trip setpoint and the valve closing time. Watch the pressure climb after the outlet is blocked and see whether the HIPPS valves close before the protected section passes its design pressure.",
    quick="A HIPPS (high integrity pressure protection system) is a safety instrumented system that closes fast shutdown valves when pressure rises too high, instead of relieving it to flare. It lets a downstream pipe or vessel with a lower design pressure be protected from a high pressure source.",
    intro=["Normally a relief valve protects equipment by venting excess pressure. When the source pressure is very high, venting may be impossible or unacceptable, so a HIPPS stops the source instead by closing valves in the line.",
           "A typical HIPPS uses three pressure transmitters voting two out of three, a safety logic solver and two shutdown valves in series. Any one valve closing is enough to stop the flow, so the final elements work as one out of two.",
           "HIPPS is designed and managed under IEC 61511 and is often specified for SIL 3. The key design check is timing: the valves must be fully closed before the pressure in the protected section reaches its design limit."],
    sliders=[("r", "Pressure rise rate after blockage", 0.2, 5, 1, 0.1, 1, "bar/s"), ("sp", "HIPPS trip setpoint", 32, 39, 36, 0.5, 1, "bar"), ("tc", "Valve closing time", 0.5, 10, 2, 0.5, 1, "s")],
    outs=[("tt", "Time from blockage to trip"), ("tr", "Response after trip (0.5 s sensors and logic + valve)"), ("pk", "Peak pressure in the protected section"), ("mg", "Margin to 40 bar design pressure")],
    legend=["High pressure source", "Two HIPPS shutdown valves in series (1oo2)", "Three pressure transmitters (2oo3)", "Safety logic solver", "Protected section, design pressure 40 bar", "Outlet valve that blocks the line", "Pressure trend with trip and design lines"],
    steps=["In normal operation the line runs at about 30 bar and the HIPPS valves are held open by energised solenoids.",
           "A downstream valve closes by mistake, so the outlet is blocked and pressure in the protected section starts to climb.",
           "The three pressure transmitters see the rise; when any two of them pass the trip setpoint, the logic solver trips.",
           "The logic solver removes power from the solenoids of both HIPPS valves, and they close within their stroke time.",
           "With the source cut off, the pressure stops rising, and the peak must stay below the design pressure of the protected section."],
    formula=["P peak = P trip + (dP/dt) × (t sensors and logic + t valve closing)",
             "Time from blockage to trip = (P trip − P normal) ÷ (dP/dt)",
             "Requirement: P peak must stay below the design pressure of the protected section, with margin",
             "Example: P trip = 36 bar, dP/dt = 1 bar/s, t = 0.5 + 2 = 2.5 s gives P peak = 36 + 1 × 2.5 = 38.5 bar, 1.5 bar below 40 bar",
             "Time to trip = (36 − 30) ÷ 1 = 6 s after the outlet is blocked"],
    parts=[("Pressure transmitters", "Three independent transmitters, voted two out of three for safety and availability"),
           ("Safety logic solver", "Certified safety PLC or solid state logic that performs the voting and trips the valves"),
           ("HIPPS shutdown valves", "Two fast acting valves in series, usually ball or axial valves with tight shutoff"),
           ("Actuators and solenoids", "Fail closed actuators that close when the solenoid loses power"),
           ("Test and bypass facilities", "Allow proof testing and partial stroke testing without stopping production")],
    uses=[("Wellhead flowlines", "Protecting a lower rated flowline or manifold from full shut in well pressure."),
          ("Pipeline connections", "Protecting a lower rated pipeline where it ties into a higher pressure system."),
          ("Process plant inlets", "Protecting separators and vessels from high pressure feed, instead of a large relief system."),
          ("Flare load reduction", "Removing large relief cases from the flare system so the flare can be smaller.")],
    pros=["Stops the source instead of venting, so no gas is released to flare or atmosphere", "Allows lower rated pipe and vessels downstream", "Voting 2oo3 avoids spurious trips from a single faulty transmitter"],
    cons=["Must meet strict SIL requirements, with high cost for design, verification and testing", "Depends on frequent proof testing and good maintenance to keep its rating", "Fast valve closure can cause surge, which must be checked in the design"],
    tips=["Measure the actual valve closing time during proof tests and compare it with the time used in the design calculation.",
          "Keep the three transmitters on separate impulse lines or tapping points so one blocked tapping cannot disable the voting.",
          "Control and log every bypass; a bypassed HIPPS channel lowers the protection while it is active.",
          "Use partial stroke testing between full proof tests to find stuck valves early."],
    faq=[("What does HIPPS stand for?", "High integrity pressure protection system. It is a type of safety instrumented system that protects against overpressure by closing valves at the source."),
         ("Why use HIPPS instead of a relief valve?", "When the source pressure is very high, a relief valve would need a large flare or would release a lot of gas. HIPPS stops the source instead, so the downstream equipment can have a lower design pressure."),
         ("Why are there two valves in series?", "Either valve closing is enough to stop the flow. If one valve fails to close, the other still protects the system."),
         ("What SIL is a HIPPS usually designed for?", "HIPPS is often specified for SIL 3, but the required level comes from the hazard and risk analysis of each application.")],
    cal=[("safety/pfdavg-calculator", "PFDavg Calculator"), ("safety/lopa-sil-calculator", "LOPA SIL Calculator"), ("safety/risk-reduction-factor-calculator", "Risk Reduction Factor Calculator")],
    glo=[("safety-instrumented-system", "Safety Instrumented System"), ("safety-integrity-level", "Safety Integrity Level"), ("voting-architecture", "Voting Architecture"), ("design-pressure", "Design Pressure")],
    cmp=[("1oo2-vs-2oo3-voting", "1oo2 vs 2oo3 Voting")],
    tool=[("tools/troubleshooting/esd-valve-fault-finder", "ESD Valve Fault Finder"), ("tools/practice-tests/sil-and-functional-safety-quiz", "SIL and Functional Safety Quiz")],
    blog=("hipps-system-in-oil-and-gas", "HIPPS system in oil and gas"))

SCENE = r"""
var PN=30,DP=40,TL=0.5,parts=[];for(var i=0;i<40;i++)parts.push(Math.random());var hist=[],lastCyc=-1;
function ts(){return (P.sp-PN)/P.r;}function tz(){return ts()+TL+P.tc;}function pkv(){return P.sp+P.r*(TL+P.tc);}
function kf(){return Math.max(1,tz()/7);}
function cyc(){return 1.5+tz()/kf()+3+1.5;}
function sim(){var c=T%cyc();if(c<1.5)return {s:-1,c:c,ph:0};if(c<1.5+tz()/kf())return {s:(c-1.5)*kf(),c:c,ph:1};if(c<4.5+tz()/kf())return {s:tz(),c:c,ph:2};return {s:tz(),c:c,ph:3,rf:(c-4.5-tz()/kf())/1.5};}
function pres(S){if(S.ph==0)return PN;if(S.ph==3)return pkv()+(PN-pkv())*sm(S.rf);return PN+P.r*Math.min(S.s,tz());}
function clo(S){if(S.ph==0)return 0;if(S.ph==3)return 1-sm(S.rf);return clamp((S.s-ts()-TL)/P.tc,0,1);}
function upd(){var mg=DP-pkv();o('tt',m(ts(),1)+' s');o('tr',m(TL+P.tc,1)+' s');o('pk',m(pkv(),1)+' bar');o('mg',mg>=0?m(mg,1)+' bar, safe':m(mg,1)+' bar, design pressure exceeded');}
function step(dt){var S=sim(),cl=clo(S),v=S.ph==0?1:(S.ph==1?0.35*(1-cl):0);for(var i=0;i<parts.length;i++){parts[i]+=dt*v*0.25;if(parts[i]>1)parts[i]-=1;}
var n=Math.floor(T/cyc());if(n!==lastCyc){lastCyc=n;hist=[];}if(S.ph<3)hist.push([S.ph==0?-(1.5-S.c)*kf():S.s+(S.ph==2?(S.c-1.5-tz()/kf())*kf():0),pres(S)]);}
function vlv(x,y,cl,lab){var col=cl>0.98?'#dc2626':cl>0.02?'#f59e0b':'#ffffff';C.fillStyle=col;C.strokeStyle='#334155';C.lineWidth=2;C.beginPath();C.moveTo(x-16,y-12);C.lineTo(x+16,y+12);C.lineTo(x+16,y-12);C.lineTo(x-16,y+12);C.closePath();C.fill();C.stroke();
ln(x,y,x,y-26,'#475569',3);rc(x-13,y-40,26,14,'#e2e8f0','#475569',3);if(lab)L(lab,x,y+26,11,'#1a2333','center',1);}
function draw(){var S=sim(),p=pres(S),cl=clo(S),trip=(S.ph==1&&S.s>=ts())||S.ph==2,blk=S.ph==1||S.ph==2;
L('Time compressed; pressure rise drawn as linear',20,22,11,'#5b6576','left');
rc(18,100,72,72,'#fee2e2','#b91c1c',8);L('High',54,124,11,'#7f1d1d','center',1);L('pressure',54,138,11,'#7f1d1d','center',1);L('source',54,152,11,'#7f1d1d','center',1);
pipe(90,620,136,8);rc(420,128,150,16,p>DP?'#fecaca':'#dbeafe');
for(var i=0;i<parts.length;i++){var x=92+parts[i]*526;if(Math.abs(x-170)<14||Math.abs(x-230)<14||Math.abs(x-590)<14)continue;if(x>150&&cl>0.98&&S.ph!=0)continue;ci(x,136+((i%3)-1)*4,2.4,'#1e63b8');}
vlv(170,136,cl,'SDV 1');vlv(230,136,cl,'SDV 2');vlv(590,136,blk?1:0,'');L(blk?'Outlet blocked':'Outlet open',590,184,11,blk?'#dc2626':'#16a34a','center',1);
rc(130,32,140,44,'#0f172a',null,8);L('Logic solver 2oo3',200,46,11,'#e2e8f0','center',1);
var vt=0,PX=[300,340,380];for(var i=0;i<3;i++){var pr=p+[0.12,-0.08,0.03][i]*Math.sin(T*3+i);if(pr>=P.sp)vt++;var x=PX[i],on=pr>=P.sp;ln(x,128,x,104,'#64748b',3);ci(x,92,13,on?'#fee2e2':'#e0f2fe',on?'#dc2626':'#0369a1',2);L('PT',x,92,11,on?'#b91c1c':'#0369a1','center',1);
C.setLineDash([5,5]);C.lineDashOffset=-T*25;ln(x,79,x,46+i*10,on?'#dc2626':'#22c55e',1.8,[5,5]);ln(x,46+i*10,270,46+i*10,on?'#dc2626':'#22c55e',1.8,[5,5]);C.setLineDash([]);C.lineDashOffset=0;}
var bl=trip?0.55+0.45*Math.sin(T*10):1;L(trip?'TRIP: '+vt+' of 3 high':vt+' of 3 high',200,63,11,trip?'rgba(248,113,113,'+bl+')':'#4ade80','center',1);
ln(170,76,170,96,trip?'#dc2626':'#22c55e',2,trip?[4,4]:null);ln(230,76,230,96,trip?'#dc2626':'#22c55e',2,trip?[4,4]:null);
ln(412,118,404,154,'#475569',1.5);ln(418,118,410,154,'#475569',1.5);
L('Protected: design 40 bar',485,166,11,'#1a2333','center',1);rc(450,92,92,22,'#ffffff','#94a3b8',4);L(m(p,1)+' bar',496,103,12,p>DP?'#dc2626':p>=P.sp?'#b45309':'#1e63b8','center',1);
var x0=60,x1=620,y0=200,y1=318,pmin=28,pmax=44,tmin=-0.15*tz()-1.5,tmax=tz()*1.3+0.5;function X(t){return x0+(t-tmin)/(tmax-tmin)*(x1-x0);}function Y(v){return y1-(v-pmin)/(pmax-pmin)*(y1-y0);}
rc(x0,y0,x1-x0,y1-y0,'#f8fafc','#cbd5e1');[30,35,40].forEach(function(v){L(m(v,0),x0-6,Y(v),11,'#5b6576','right');});L('bar',x0-6,y0-8,11,'#5b6576','right');
ln(x0,Y(DP),x1,Y(DP),'#dc2626',1.5,[6,4]);L('Design 40 bar',x1-4,Y(DP)-9,11,'#dc2626','right',1);ln(x0,Y(P.sp),x1,Y(P.sp),'#d97706',1.5,[6,4]);L('Trip '+m(P.sp,1)+' bar',x0+6,Y(P.sp)-9,11,'#b45309','left',1);
C.strokeStyle='#1e63b8';C.lineWidth=2.5;C.beginPath();for(var i=0;i<hist.length;i++){var xx=X(clamp(hist[i][0],tmin,tmax)),yy=Y(clamp(hist[i][1],pmin,pmax));if(i)C.lineTo(xx,yy);else C.moveTo(xx,yy);}C.stroke();
if(S.ph>=1){ln(X(0),y0,X(0),y1,'#94a3b8',1,[3,3]);ln(X(ts()),y0,X(ts()),y1,'#d97706',1,[3,3]);ln(X(tz()),y0,X(tz()),y1,'#dc2626',1,[3,3]);}
var tx=S.ph==0?'Normal flow at 30 bar, HIPPS valves open':S.ph==1&&!trip?'Outlet blocked: pressure rising':S.ph==1?'2oo3 trip: HIPPS valves closing':S.ph==2?(pkv()<=DP?'Valves closed, peak '+m(pkv(),1)+' bar, below design':'Peak '+m(pkv(),1)+' bar: design pressure exceeded'):'Reset: line returned to normal';
L(tx,x0,y1+24,12,pkv()>DP&&S.ph==2?'#dc2626':'#1a2333','left',1);
mk(1,30,110);mk(2,200,112);mk(3,404,92);mk(4,128,40);mk(5,560,112);mk(6,616,112);mk(7,x1-8,y1-12);}
"""
