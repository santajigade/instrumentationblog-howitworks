PAGE = dict(
    slug="safety-relief-valve", grp="Safety", name="Safety Relief Valve", kw="How a Safety Relief Valve Works",
    title="How a Safety Relief Valve Works: Animated Diagram and Formula",
    desc="How a safety relief valve works, animated: vessel pressure lifts the disc against the spring at set pressure, gas vents, and the valve reseats after blowdown.",
    h1="How a Safety Relief Valve Works",
    hero="Change the set pressure, the blowdown and the gas flow coming into the vessel. Watch the disc pop open at set pressure, vent the gas and reseat lower down, and see what happens when the inflow is more than the valve can pass.",
    quick="A safety relief valve is a spring loaded valve that opens by itself when the pressure under its disc reaches the set pressure. It vents fluid until the pressure falls to the reseat pressure, then the spring closes it again, so the protected equipment never goes far above its design pressure.",
    intro=["Pressure vessels, pipelines and boilers can be overpressured by a blocked outlet, a failed control valve or a fire. The safety relief valve, often called a PSV, is the last mechanical layer of protection and needs no power or signal to work.",
           "Inside the valve a spring holds the disc on the nozzle seat. When pressure times the seat area exceeds the spring force, the disc lifts; on gas service a huddling chamber around the disc makes it pop to full lift quickly.",
           "The valve stays open until the pressure falls by the blowdown, set by an adjusting ring, and then reseats. API 520 and API 526 cover sizing and dimensions, and the ASME pressure vessel code limits how far the pressure may rise above set while the valve relieves."],
    sliders=[("ps", "Set pressure", 2, 40, 10, 0.5, 1, "barg"), ("bd", "Blowdown", 3, 15, 7, 1, 0, "%"), ("fin", "Gas inflow, as % of valve capacity", 20, 120, 60, 5, 0, "%")],
    outs=[("f", "Spring force at set (20 mm seat)"), ("rs", "Reseat pressure"), ("mx", "Allowed with 10% accumulation"), ("pk", "Highest pressure in the cycle")],
    legend=["Protected vessel with gas coming in", "Inlet nozzle and seat", "Disc lifted by the pressure", "Spring holding the disc down", "Adjusting screw that sets the spring", "Outlet to flare or safe location", "Vessel pressure trend", "Pressure force against spring force"],
    steps=["Below set pressure the spring force is larger than the pressure force on the disc, so the valve stays tightly closed.",
           "As the vessel pressure rises to the set pressure, the pressure force P × A equals the spring force and the disc starts to lift.",
           "On gas, the escaping flow spreads into the huddling chamber under the disc holder, the force jumps and the disc pops to full lift.",
           "Gas vents through the outlet to the flare, and the vessel pressure falls as long as the valve can pass more than the inflow.",
           "When the pressure has fallen by the blowdown, the spring pushes the disc back onto the seat and the valve closes until the next rise."],
    formula=["Lift starts when P set × A seat = F spring", "Reseat pressure = P set × (1 − blowdown ÷ 100)",
             "Allowed relieving pressure for a single valve, non fire case = 1.10 × MAWP; with set = MAWP this is P set + 10%",
             "Gas flow through the open valve at critical flow rises in proportion to the absolute inlet pressure, so if inflow is larger than capacity the pressure keeps climbing above 110%",
             "Example: P set = 10 barg = 1.0 N/mm², seat 20 mm, A = 314.2 mm², F = 1.0 × 314.2 = 314 N; reseat = 10 × 0.93 = 9.3 barg; allowed = 11.0 barg; inflow 60% of capacity, so the peak stays at 10.0 barg"],
    parts=[("Nozzle and seat", "Inlet passage whose seat area A sets the force balance and the flow capacity"),
           ("Disc and disc holder", "Closes on the seat; the holder forms the huddling chamber that gives the pop action on gas"),
           ("Spring", "Provides the closing force; its range must suit the set pressure"),
           ("Adjusting screw", "Compresses the spring to set the opening pressure, then is locked and sealed"),
           ("Blowdown ring", "Adjusts the huddling chamber and so the pressure at which the valve reseats"),
           ("Bonnet and outlet", "Houses the spring and carries the discharge to the flare header or a safe location")],
    uses=[("Pressure vessels and separators", "Protect against blocked outlet, gas blow by and control valve failure."),
          ("Boilers and steam headers", "Relieve steam when firing exceeds demand or a steam valve closes."),
          ("Compressor and pump discharge", "Protect piping when a downstream valve is closed against a positive displacement machine."),
          ("Storage and heat exchangers", "Relieve thermal expansion or a tube rupture into the low pressure side.")],
    pros=["Works with no power, air or control signal", "Opens and recloses automatically, so the process can keep running", "Proven, standardised design covered by API and ASME"],
    cons=["Can leak or simmer if operating pressure is kept too close to set", "Back pressure from the outlet header can change set pressure and capacity on a conventional valve", "Chatters and damages the seat if oversized or if inlet pressure loss is too high"],
    tips=["Keep normal operating pressure at least about 10% below set pressure to avoid simmering and seat leakage.",
          "Check the inlet line pressure loss; a long or small inlet pipe makes the valve chatter. A common rule is to keep it below 3% of set pressure.",
          "Never isolate a PSV with a closed block valve unless a car seal or lock and a written procedure control it.",
          "Record the pop and reseat pressures on every bench test and compare them with the datasheet."],
    faq=[("What is the difference between a safety valve and a relief valve?", "A safety valve pops fully open and is used on gas and steam. A relief valve opens gradually in proportion to the overpressure and is used on liquids; a safety relief valve can do either."),
         ("What is blowdown on a PSV?", "Blowdown is the difference between the set pressure and the reseat pressure, usually stated as a percentage of set. It is adjusted with the blowdown ring."),
         ("What is accumulation?", "It is the pressure rise above the maximum allowable working pressure while the valve is relieving. For a single valve in a non fire case it is limited to 10% of MAWP."),
         ("Why does a relief valve chatter?", "Chatter is rapid opening and closing, usually caused by an oversized valve, high inlet pressure loss or high built up back pressure. It damages the seat and the disc quickly.")],
    cal=[("pressure/relief-valve-sizing-gas-calculator", "Relief Valve Sizing Gas Calculator"), ("pressure/relief-valve-sizing-liquid-calculator", "Relief Valve Sizing Liquid Calculator"), ("pressure/pressure-force-calculator", "Pressure Force Calculator")],
    glo=[("set-pressure", "Set Pressure"), ("blowdown", "Blowdown"), ("accumulation", "Accumulation"), ("back-pressure", "Back Pressure")],
    cmp=[],
    tool=[("downloads/templates/relief-valve-test-record", "Relief Valve Test Record"), ("downloads/excel-calculators/relief-valve-sizing-excel", "Relief Valve Sizing Excel")],
    blog=("safety-relief-valve-psv-sizing", "Safety relief valve PSV sizing"))

SCENE = r"""
var p=0,lift=0,open=false,hist=[],pk=0,gas=[],vent=[],G=0.08;for(var i=0;i<40;i++)gas.push({x:Math.random(),y:Math.random(),a:Math.random()*6.28});
function rs(){return P.ps*(1-P.bd/100);}
function cap(){return 1.1*P.ps+1.013;}
function peak(){return Math.max(P.ps,P.fin/100*cap()-1.013);}
function upd(){o('f',m(P.ps*0.1*314.16,0)+' N');o('rs',m(rs(),2)+' barg');o('mx',m(1.1*P.ps,2)+' barg');var k=peak();o('pk',m(k,2)+' barg'+(k>1.1*P.ps+0.005?', too high':''));}
var lastPs=-1;
function sim(dt,t){if(!open&&p>=P.ps)open=true;if(open&&p<=rs())open=false;lift+=((open?1:0)-lift)*Math.min(1,dt*14);
var out=lift*(p+1.013)/cap();p+=G*P.ps*(P.fin/100-out)*dt;hist.push([t,p]);while(hist.length&&t-hist[0][0]>14)hist.shift();}
function step(dt){if(P.ps!==lastPs){p=0.85*P.ps;lastPs=P.ps;hist=[];open=false;lift=0;for(var j=0;j<500;j++)sim(0.02,T-10+j*0.02);}
sim(dt,T);
for(var i=0;i<gas.length;i++){var g=gas[i];g.a+=dt*(1+p/P.ps);g.x=(g.x+Math.cos(g.a)*dt*0.12+1)%1;g.y=(g.y+Math.sin(g.a*1.3)*dt*0.12+1)%1;}
if(lift>0.3&&Math.random()<lift*0.9)vent.push({x:345,y:226+Math.random()*10-5});for(var k=vent.length-1;k>=0;k--){vent[k].x+=dt*160;if(vent[k].x>412)vent.splice(k,1);}}
function draw(){var vx=300,seat=258,lp=lift*14,top=70;
L('Pressure cycle shown speeded up',20,22,11,'#5b6576','left');
rc(40,150,110,170,'#e6f0fd','#475569',18);var dens=clamp(0.3+0.6*p/(1.3*P.ps),0.2,1);for(var i=0;i<gas.length;i++){var g=gas[i];ci(50+g.x*90,160+g.y*150,2.2,'rgba(30,99,184,'+dens+')');}
L('Vessel',95,300,12,'#1a2333','center',1);ci(95,200,22,'#fff','#475569',2);var ga=-Math.PI*0.75+Math.PI*1.5*clamp(p/(1.4*P.ps),0,1);ln(95,200,95+16*Math.cos(ga),200+16*Math.sin(ga),'#b91c1c',2);L(m(p,1)+' barg',95,236,12,'#1a2333','center',1);
C.setLineDash([8,8]);C.lineDashOffset=-T*30*P.fin/60;ln(0,280,40,280,'#1e63b8',4);C.setLineDash([]);C.lineDashOffset=0;L('gas in',4,266,11,'#1e63b8','left',1);
rc(150,284,vx-150+10,14,'#cbd5e1','#475569');rc(vx-10,seat,20,40,'#cbd5e1','#475569');
rc(vx-40,200,80,58,'#e2e8f0','#475569',6);rc(vx+40,212,72,28,'#e2e8f0','#475569');
rc(vx-12,seat-2,24,4,'#334155');rc(vx-20,seat-12-lp,40,10,'#d9622b','#7c2d12');rc(vx-4,top+16,8,seat-12-lp-top-16,'#64748b');
rc(vx-28,96,56,104,'#f1f5f9','#475569',4);rc(vx-14,top,28,26,'#475569');rc(vx-4,top-14,8,16,'#1a2333');
var sTop=110,sBot=seat-14-lp,nC=8;C.strokeStyle='#0f766e';C.lineWidth=2.5;C.beginPath();for(var k=0;k<=nC*12;k++){var u=k/(nC*12),y=sTop+u*(sBot-sTop),x=vx+16*Math.sin(u*nC*2*Math.PI);if(k)C.lineTo(x,y);else C.moveTo(x,y);}C.stroke();rc(vx-20,sTop-6,40,6,'#334155');
C.fillStyle='rgba(148,163,184,0.85)';for(var k=0;k<vent.length;k++)C.fillRect(vent[k].x-2,vent[k].y-2,4,4);
ar(vx+112,226,vx+128,226,'#1a2333',2);L('to flare',vx+120,250,11,'#1a2333','center',1);
L(lift>0.5?'OPEN':'CLOSED',vx+40,140,12,lift>0.5?'#b91c1c':'#1d7a46','left',1);
var gx=446,gw=150,gy0=52,gh=120,lo=0.85*P.ps,hi=1.38*P.ps;function Y(v){return gy0+gh-(clamp(v,lo,hi)-lo)/(hi-lo)*gh;}
rc(gx,gy0,gw,gh,'#fff','#cbd5e1');L('Vessel pressure',gx,gy0-12,11,'#5b6576','left',1);
ln(gx,Y(1.1*P.ps),gx+gw,Y(1.1*P.ps),'#b91c1c',1.5,[4,4]);ln(gx,Y(P.ps),gx+gw,Y(P.ps),'#d9622b',1.5);ln(gx,Y(rs()),gx+gw,Y(rs()),'#1e63b8',1.5,[4,4]);
L('+10%',gx+gw+4,Y(1.1*P.ps)-7,11,'#b91c1c','left',1);L('set',gx+gw+4,Y(P.ps)-6,11,'#d9622b','left',1);L('reseat',gx+gw+4,Y(rs())+7,11,'#1e63b8','left',1);
C.strokeStyle='#1a2333';C.lineWidth=2;C.beginPath();hist.forEach(function(h,i){var x=gx+gw-(T-h[0])/14*gw,y=Y(h[1]);if(i)C.lineTo(x,y);else C.moveTo(x,y);});C.stroke();
var fy=230,fP=p*0.1*314.16,fS=P.ps*0.1*314.16*(1+lift*0.08),fm=1.45*fS,bw=96;L('Forces on the disc',gx,fy-14,11,'#5b6576','left',1);
rc(gx,fy,bw,14,'#f1f5f9','#cbd5e1');rc(gx,fy,bw*clamp(fP/fm,0,1),14,'#1e63b8');L('P × A '+m(fP,0)+' N',gx+bw+6,fy+7,11,'#1a2333','left',1);
rc(gx,fy+24,bw,14,'#f1f5f9','#cbd5e1');rc(gx,fy+24,bw*clamp(fS/fm,0,1),14,'#0f766e');L('spring '+m(fS,0)+' N',gx+bw+6,fy+31,11,'#1a2333','left',1);
mk(1,64,170);mk(2,vx+26,seat+22);mk(3,vx-38,seat-24-lp);mk(4,vx-44,150);mk(5,vx+32,top+10);mk(6,vx+92,200);mk(7,gx+gw-12,gy0+gh+16);mk(8,gx+124,fy-14);}
"""
