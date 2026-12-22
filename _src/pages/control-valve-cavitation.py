PAGE = dict(
    slug="control-valve-cavitation", grp="Control Valve", name="Control Valve Cavitation and Flashing", kw="How Control Valve Cavitation Works",
    title="How Control Valve Cavitation Works: Flashing, Formula, Example",
    desc="How control valve cavitation works, animated: pressure dips below vapour pressure at the vena contracta, bubbles form and collapse, or the liquid flashes.",
    h1="How Control Valve Cavitation Works",
    hero="Change the inlet pressure, the outlet pressure and the pressure recovery factor FL. Watch the pressure dip at the vena contracta and see when bubbles form, collapse as cavitation or stay as flashing vapour.",
    quick="Liquid speeds up through the valve trim and its pressure falls to a minimum at the vena contracta. If that minimum drops below the vapour pressure, bubbles form; when the pressure recovers above vapour pressure they collapse violently, which is cavitation, and if the outlet pressure stays below vapour pressure the bubbles remain, which is flashing.",
    intro=["Cavitation and flashing are the two most damaging things that can happen to a liquid control valve. Both start the same way, with the local pressure inside the valve falling below the vapour pressure of the liquid.",
           "The difference lies downstream. In cavitation the pressure recovers above vapour pressure and the bubbles implode against the trim and body, while in flashing the outlet pressure stays below vapour pressure and the outlet carries a mix of liquid and vapour.",
           "Sizing standards such as IEC 60534 and ISA 75 use the pressure recovery factor FL, the vapour pressure and the pressure drop to predict both effects. Knowing these few numbers lets you choose the right trim, valve style or system pressure before the damage starts."],
    sliders=[("p1", "Inlet pressure P1", 2, 20, 6, 0.1, 1, "bar a"), ("p2", "Outlet pressure P2", 0.3, 15, 2.5, 0.1, 1, "bar a"), ("fl", "Pressure recovery factor FL", 0.5, 0.95, 0.8, 0.01, 2, "")],
    outs=[("vc", "Pressure at the vena contracta P vc"), ("ch", "Choked pressure drop ΔP choked"), ("sg", "Cavitation index σ"), ("st", "Valve condition")],
    legend=["Upstream liquid at inlet pressure P1", "Valve plug and seat (the throttling point)", "Vena contracta: smallest jet area, lowest pressure", "Vapour bubbles", "Pressure recovery zone where bubbles collapse", "Pressure profile along the valve", "Vapour pressure of the liquid, Pv"],
    steps=["Liquid enters at P1 and accelerates through the narrow gap between plug and seat.",
           "Just downstream of the gap the jet is narrowest, the velocity is highest and the pressure falls to its minimum, the vena contracta pressure.",
           "If the vena contracta pressure is below the vapour pressure Pv, the liquid boils locally and vapour bubbles form.",
           "As the jet slows and spreads in the outlet, part of the pressure recovers; a high FL valve recovers little, a low FL valve recovers a lot.",
           "If the recovered outlet pressure P2 is above Pv the bubbles implode, which is cavitation; if P2 stays at or below Pv the bubbles remain and the valve is flashing."],
    formula=["Pressure recovery factor: FL² = (P1 − P2) ÷ (P1 − P vc), so P vc = P1 − (P1 − P2) ÷ FL²",
             "Choked pressure drop (IEC 60534): ΔP choked = FL² × (P1 − FF × Pv), with FF = 0.96 − 0.28 × √(Pv ÷ Pc)",
             "Cavitation index: σ = (P1 − Pv) ÷ (P1 − P2); a lower σ means a higher risk of cavitation",
             "Cavitation when P vc < Pv and P2 > Pv; flashing when P2 ≤ Pv",
             "Example: water at 90 °C (Pv = 0.70 bar a, Pc = 221.2 bar a), P1 = 6 bar a, P2 = 2.5 bar a, FL = 0.8: P vc = 6 − 3.5 ÷ 0.64 = 0.53 bar a, below Pv, so the valve cavitates; FF = 0.944, ΔP choked = 0.64 × (6 − 0.944 × 0.70) = 3.42 bar and σ = 5.3 ÷ 3.5 = 1.51"],
    parts=[("Valve plug and seat", "Form the throttling gap where the velocity rises and the pressure falls"),
           ("Vena contracta", "Point just downstream of the gap where the jet is smallest and the pressure is lowest"),
           ("Anti cavitation trim", "Multi stage or drilled cage trim that takes the pressure drop in several small steps"),
           ("Valve body and outlet", "Region where pressure recovers and where collapsing bubbles cause pitting"),
           ("Hardened trim materials", "Stellite overlay or hardened stainless steel that resists flashing erosion")],
    uses=[("Valve sizing", "Checking ΔP against ΔP choked so the required flow is really achievable."),
          ("Trim selection", "Deciding when a standard trim must be replaced by a multi stage anti cavitation trim."),
          ("Boiler feedwater and recirculation", "High pressure drop water services where cavitation damage is common."),
          ("Flashing services", "Hot condensate and separator level valves where the outlet is below vapour pressure.")],
    pros=["Simple pressure based checks predict the risk before the valve is bought", "Staged trims can keep the vena contracta pressure above vapour pressure", "Locating the valve where P2 is higher, or splitting the drop across two valves, removes much of the problem"],
    cons=["Cavitation causes noise, vibration and pitting of the plug, seat and body", "Flashing erodes the trim and outlet with high velocity liquid and vapour mix", "Once the flow is choked, more pressure drop gives no more flow"],
    tips=["A sound like gravel passing through the valve is the classic sign of cavitation; record when it happens against valve opening and ΔP.",
          "Check the valve at its worst case, usually low flow with the highest pressure drop, not only at normal flow.",
          "For flashing service use an angle body that discharges into a larger outlet pipe and hard trim, since flashing cannot be stopped by the valve itself.",
          "Raise P2 with a downstream orifice or a second valve if the process allows; every bar of back pressure moves the vena contracta pressure up."],
    faq=[("What is the difference between cavitation and flashing?", "In both, the pressure inside the valve drops below vapour pressure and bubbles form. In cavitation the pressure recovers and the bubbles collapse, while in flashing the outlet stays below vapour pressure and the bubbles remain."),
         ("What does FL mean in a control valve?", "FL is the liquid pressure recovery factor. A value close to 1, typical of globe valves, means little pressure recovery and less tendency to cavitate; rotary valves usually have lower FL values."),
         ("What is choked flow in a liquid valve?", "When enough vapour forms at the vena contracta, the flow stops rising with more pressure drop. The ΔP at which this happens is ΔP choked = FL² × (P1 − FF × Pv)."),
         ("Can cavitation be stopped completely?", "Yes, if the pressure at every stage stays above vapour pressure, for example with a multi stage trim or a higher outlet pressure. Flashing, however, is set by the system pressures and can only be managed with materials and body design.")],
    cal=[("control-valve/cavitation-index-calculator", "Cavitation Index Calculator"), ("control-valve/valve-pressure-drop-calculator", "Valve Pressure Drop Calculator"), ("control-valve/cv-calculator-liquid", "Liquid Cv Calculator")],
    glo=[("cavitation", "Cavitation"), ("flashing", "Flashing"), ("vena-contracta", "Vena Contracta"), ("choked-flow", "Choked Flow"), ("pressure-recovery-factor", "Pressure Recovery Factor")],
    cmp=[("cavitation-vs-flashing", "Cavitation vs Flashing")],
    tool=[("tools/practice-tests/control-valve-and-pid-quiz", "Control Valve and PID Quiz")],
    blog=("control-valve-cavitation-flashing", "Control valve cavitation and flashing"))

SCENE = r"""
var PV=0.70,PCR=221.2,FF=0.96-0.28*Math.sqrt(PV/PCR),R=24,CY=120,pts=[],bub=[],brs=[],acc=0;
for(var i=0;i<80;i++)pts.push({x:20+Math.random()*600,o:Math.random()*2-1});
function dp(){return Math.max(0,P.p1-P.p2);}
function pvc(){return P.p1-dp()/(P.fl*P.fl);}
function dpc(){return P.fl*P.fl*(P.p1-FF*PV);}
function st(){if(P.p2>=P.p1)return 0;if(P.p2<=PV)return 2;if(pvc()<PV)return 1;return 3;}
function hw(x){if(x<236||x>384)return R;if(x<262)return R-(x-236)/26*(R-7);if(x<300)return 7;if(x<312)return 7-(x-300)/12*2;return 5+(x-312)/72*(R-5);}
function vel(x){var vb=dp()>0?18+22*Math.sqrt(dp()):0;return Math.min(vb*R/hw(x),420);}
function upd(){var s=st(),v=pvc();
o('vc',dp()<=0?'no flow':(v<0?'below 0 bar a in theory, held near Pv':m(v,2)+' bar a'+(v<PV?', below Pv':', above Pv')));
o('ch',m(dpc(),2)+' bar'+(dp()<=0?'':dp()>=dpc()?', flow is choked':', not choked'));
o('sg',dp()>0?m((P.p1-PV)/dp(),2):'no flow');
o('st',['No flow: P2 is not below P1','Cavitation','Flashing','No cavitation'][s]);}
function step(dt){var s=st();pts.forEach(function(p){p.x+=vel(p.x)*dt;if(p.x>620){p.x=20;p.o=Math.random()*2-1;}});
if(s==1||s==2){var sev=s==2?1:clamp((PV-pvc())/3,0.15,1);acc+=dt*(14+46*sev);while(acc>1){acc-=1;bub.push({x:304+Math.random()*10,o:Math.random()*1.6-0.8,r:1,mx:2.5+3*sev,fl:s==2});}}
bub.forEach(function(b){b.x+=vel(b.x)*dt*0.9;if(b.fl){b.r=Math.min(b.mx+2,b.r+dt*8);}else if(b.x<338){b.r=Math.min(b.mx,b.r+dt*14);}else{b.r-=dt*(10+(b.x-338)*0.25);}
if(!b.fl&&b.r<0.6){brs.push({x:b.x,y:CY+b.o*hw(b.x),t:0});b.dead=1;}if(b.x>620)b.dead=1;});
bub=bub.filter(function(b){return !b.dead;});brs.forEach(function(b){b.t+=dt;});brs=brs.filter(function(b){return b.t<0.3;});}
function draw(){var s=st(),v=pvc(),g=0.5+0.5*Math.sin(T*6);
L('Bubble size and collapse drawn for illustration',20,22,11,'#5b6576','left');
pipe(20,620,CY,R);
C.fillStyle='#64748b';C.beginPath();C.moveTo(236,CY-R);C.lineTo(262,CY-7);C.lineTo(262,CY-R);C.closePath();C.fill();
C.beginPath();C.moveTo(236,CY+R);C.lineTo(262,CY+7);C.lineTo(262,CY+R);C.closePath();C.fill();
rc(262,CY+7,38,R-7,'#64748b');
ln(281,58,281,CY-R,'#334155',5);rc(262,CY-R,38,R-7,'#475569');
C.fillStyle='#1a2333';C.beginPath();C.ellipse(281,44,30,12,0,0,Math.PI*2);C.fill();L('Actuator',281,44,11,'#fff','center',1);
C.fillStyle='#1e63b8';pts.forEach(function(p){if(dp()<=0)return;var y=CY+p.o*hw(p.x)*0.85;C.fillRect(p.x-1.5,y-1.5,3,3);});
bub.forEach(function(b){ci(b.x,CY+b.o*hw(b.x),Math.max(0.6,b.r),'rgba(255,255,255,0.85)','#1e63b8',1);});
brs.forEach(function(b){var k=b.t/0.3,r1=2+8*k,r2=4+12*k;for(var j=0;j<6;j++){var a=j*Math.PI/3+0.4;ln(b.x+r1*Math.cos(a),b.y+r1*Math.sin(a),b.x+r2*Math.cos(a),b.y+r2*Math.sin(a),'#d9622b',1.6);}});
if(dp()>0)ar(30,CY,70,CY,'#1a2333',2);
L('Inlet P1 '+m(P.p1,1)+' bar a',20,172,11,'#334155','left',1);L('Outlet P2 '+m(P.p2,1)+' bar a',620,172,11,'#334155','right',1);
var sc=['#64748b','#b91c1c','#a8620a','#1d7a46'][s],tx=[['NO FLOW','P2 must be below P1'],['CAVITATION','Bubbles collapse as pressure recovers'],['FLASHING','Outlet at or below Pv, vapour remains'],['NO CAVITATION','Lowest pressure stays above Pv']][s];
rc(404,34,216,40,'#fff','#cbd5e1',8);L(tx[0],512,47,14,sc,'center',1);L(tx[1],512,64,11,'#5b6576','center');
var gx0=20,gx1=620,gy0=222,gy1=330,pm=Math.max(P.p1,2)*1.1,Y=function(p){return gy1-clamp(p,0,pm)/pm*(gy1-gy0);};
L('Pressure along the valve, bar a',20,210,11,'#5b6576','left',1);rc(gx0,gy0,gx1-gx0,gy1-gy0,'#f8fafc','#e2e8f0');
var pmin=dp()>0?v:P.p1,p2=dp()>0?P.p2:P.p1;function pp(x){if(x<240)return P.p1;if(x<312){var u=(x-240)/72;return P.p1+(pmin-P.p1)*u*u*(3-2*u);}if(x<420){var u=(x-312)/108;return pmin+(p2-pmin)*u*u*(3-2*u);}return p2;}
ln(gx0,Y(PV),gx1,Y(PV),'#dc2626',1.5,[5,4]);L('Vapour pressure Pv '+m(PV,2),430,Y(PV)-9,11,'#dc2626','left',1);
C.strokeStyle='#1e63b8';C.lineWidth=2.5;C.beginPath();for(var x=gx0;x<=gx1;x+=4){var yy=Y(pp(x));if(x==gx0)C.moveTo(x,yy);else C.lineTo(x,yy);}C.stroke();
var dx=gx0+((T*120)%(gx1-gx0));ci(dx,Y(pp(dx)),4+g,'#1e63b8','#fff',2);
L('P1 '+m(P.p1,2),24,Y(P.p1)+12,11,'#1e63b8','left',1);L('P2 '+m(p2,2),616,Y(p2)-10,11,'#1e63b8','right',1);
if(dp()>0)L('P vc '+m(v,2),318,Math.min(Y(v)+12,gy1+14),11,v<PV?'#b91c1c':'#1e63b8','left',1);
mk(1,60,70);mk(2,240,72);mk(3,312,184);mk(4,340,70);mk(5,402,184);mk(6,180,265);mk(7,410,Y(PV));}
"""
