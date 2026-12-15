PAGE = dict(
    slug="rupture-disc", grp="Safety", name="Rupture Disc", kw="How a Rupture Disc Works",
    title="How a Rupture Disc Works: Animated Diagram and Formula",
    desc="How a rupture disc works, animated: vessel pressure domes the thin disc until it bursts at its rated pressure, gas vents and the burst sensor raises an alarm.",
    h1="How a Rupture Disc Works",
    hero="Change the marked burst pressure, the operating ratio and the back pressure on the outlet. Watch the vessel run at its operating pressure, then rise in an upset until the disc bursts inside its tolerance band.",
    quick="A rupture disc, also called a bursting disc, is a thin metal membrane clamped in a holder that bursts open when the pressure difference across it reaches its rated burst pressure. It opens fully in milliseconds and stays open, so it must be replaced after every burst.",
    intro=["A rupture disc is a non reclosing pressure relief device. It protects vessels, reactors and pipelines where a relief valve would be too slow, would leak, or would be attacked by a corrosive or sticky process fluid.",
           "The disc is formed from thin metal and held between an inlet and an outlet holder. Because it responds to the pressure difference across it, any back pressure on the outlet side raises the inlet pressure needed to burst it.",
           "Each disc is stamped with a marked burst pressure at a stated temperature and a tolerance. The ASME pressure vessel code allows ±0.14 bar (2 psi) up to 2.76 barg (40 psig) and ±5% above that."],
    sliders=[("pb", "Marked burst pressure", 2, 40, 10, 0.5, 1, "barg"), ("op", "Operating ratio (operating ÷ burst)", 50, 95, 70, 1, 0, "%"), ("bk", "Back pressure on the outlet", 0, 5, 0, 0.1, 1, "barg")],
    outs=[("tol", "Burst tolerance band"), ("mop", "Maximum operating pressure"), ("pin", "Inlet pressure that bursts the disc"), ("f", "Force on a 50 mm bore disc at burst")],
    legend=["Protected vessel", "Inlet holder", "Rupture disc (domed toward the outlet)", "Outlet holder and vent line", "Burst sensor and alarm", "Back pressure on the outlet", "Vessel pressure trend with the burst band"],
    steps=["The vessel runs at its normal pressure, which is kept well below the burst pressure by the operating ratio.",
           "In an upset such as a runaway reaction or a blocked outlet, the vessel pressure starts to rise.",
           "The pressure difference across the disc stretches the domed metal until its strength is exceeded.",
           "At the burst pressure the disc tears open in a fraction of a second and the gas vents through the outlet to a safe place.",
           "The burst sensor wire breaks and raises an alarm; the disc stays open and is replaced before restart."],
    formula=["The disc bursts when P inlet − P back ≥ P burst (it senses the pressure difference)",
             "Tolerance: ±0.14 bar up to 2.76 barg, ±5% of the marked burst pressure above 2.76 barg",
             "Maximum operating pressure = operating ratio × P burst",
             "Force on the disc F = P burst × A, with A = π d² ÷ 4",
             "Example: P burst = 10 barg so the band is 9.5 to 10.5 barg; ratio 70% gives 7.0 barg; with no back pressure it bursts at 10 barg inlet; A = 1963.5 mm², F = 1.0 N/mm² × 1963.5 = 1963 N"],
    parts=[("Rupture disc", "Thin formed metal membrane, often scored, sized to burst at the marked pressure and temperature"),
           ("Inlet and outlet holder", "Clamp the disc between flanges and fix its position and direction of flow"),
           ("Burst sensor", "A fine wire or membrane switch across the outlet that opens on burst and signals the control system"),
           ("Vacuum support", "A backing ring fitted when the vessel may go under vacuum, so the disc does not collapse the wrong way"),
           ("Outlet line", "Carries the released fluid to a flare, scrubber, catch tank or safe location")],
    uses=[("Reactors", "Fast relief of a runaway reaction where a spring loaded valve is too slow."),
          ("Corrosive or sticky service", "Protect a relief valve from the process by fitting a disc under it."),
          ("Gas cylinders and skids", "Simple, low cost protection for small vessels and packaged units."),
          ("Heat exchangers", "Relieve the low pressure side quickly after a tube rupture.")],
    pros=["Opens in milliseconds with a full, clear flow path", "No leakage before it bursts and no moving parts", "Can be made from corrosion resistant metals at modest cost"],
    cons=["Does not reclose; the process must be stopped and the disc replaced", "Operating too close to burst causes fatigue and early bursts", "Back pressure on the outlet raises the actual inlet burst pressure"],
    tips=["Check the flow arrow and the side marked inlet before fitting; a disc installed backwards can burst far from its rating.",
          "Keep the operating ratio within the datasheet limit; typical guidance is lower for simple forward acting discs and higher for reverse acting discs.",
          "Fit a pressure gauge or transmitter between a disc and a relief valve installed above it, so a pinhole leak is noticed.",
          "Use a new disc and the torque given by the holder supplier each time; never refit a disc that has been removed."],
    faq=[("What is the difference between a rupture disc and a relief valve?", "A relief valve opens and recloses on a spring. A rupture disc bursts once, opens fully and stays open until it is replaced."),
         ("What is the operating ratio of a rupture disc?", "It is the maximum operating pressure divided by the marked burst pressure. Running above the datasheet value shortens the life of the disc."),
         ("Why does back pressure matter?", "The disc responds to the difference between inlet and outlet pressure. With 2 bar of back pressure, a 10 barg disc needs about 12 barg at the inlet to burst."),
         ("Why is a disc fitted under a relief valve?", "It isolates the valve from corrosive or fouling fluid and stops leakage. The space between them needs a gauge so a leaking disc is seen.")],
    cal=[("pressure/relief-valve-sizing-gas-calculator", "Relief Valve Sizing Gas Calculator"), ("pressure/pressure-force-calculator", "Pressure Force Calculator")],
    glo=[("burst-pressure", "Burst Pressure"), ("set-pressure", "Set Pressure"), ("back-pressure", "Back Pressure")],
    cmp=[],
    tool=[("downloads/excel-calculators/relief-valve-sizing-excel", "Relief Valve Sizing Excel")],
    blog=("rupture-disc-explained", "Rupture disc explained"))

SCENE = r"""
var p=0,mode=0,tm=0,bp=0,bt=0,gas=[],vent=[],hist=[],init=false;for(var i=0;i<40;i++)gas.push({x:Math.random(),y:Math.random(),a:Math.random()*6.28});
function tol(){return P.pb>2.76?0.05*P.pb:0.138;}
function mop(){return P.op/100*P.pb;}
function upd(){var t=tol();o('tol',m(P.pb-t,2)+' to '+m(P.pb+t,2)+' barg');o('mop',m(mop(),2)+' barg, margin '+m(P.pb-t-mop(),2)+' bar');o('pin',m(P.pb+P.bk,2)+' barg');o('f',m(P.pb*0.1*1963.5,0)+' N');}
function newBp(){bp=P.pb+tol()*(Math.random()*1.6-0.8);}
function sim(dt,t){tm+=dt;
if(mode==0){p+=(mop()+0.015*P.pb*Math.sin(t*2.3)-p)*Math.min(1,dt*2);if(tm>4.5){mode=1;tm=0;newBp();}}
else if(mode==1){p+=0.14*P.pb*dt;if(p-P.bk>=bp){mode=2;tm=0;bt=t;}}
else{p+=(0-p)*Math.min(1,dt*1.6);if(tm>4.5){mode=0;tm=0;}}
hist.push([t,p]);while(hist.length&&t-hist[0][0]>14)hist.shift();}
var lastK='';
function step(dt){var k=P.pb+'|'+P.op+'|'+P.bk;if(k!==lastK){lastK=k;hist=[];mode=0;tm=0;p=mop();var seen2=false,j=0;while(j<1200){sim(0.02,T-24+j*0.02);j++;if(mode==2)seen2=true;if(seen2&&mode==0)break;}var sh=T-(T-24+j*0.02);hist.forEach(function(h){h[0]+=sh;});tm=0;}
sim(dt,T);
for(var i=0;i<gas.length;i++){var g=gas[i];g.a+=dt*(1+p/P.pb);g.x=(g.x+Math.cos(g.a)*dt*0.12+1)%1;g.y=(g.y+Math.sin(g.a*1.3)*dt*0.12+1)%1;}
if(mode==2&&p>0.05*P.pb&&Math.random()<0.95)vent.push({x:262,y:200+Math.random()*16-8});for(var k=vent.length-1;k>=0;k--){vent[k].x+=dt*170;if(vent[k].x>392)vent.splice(k,1);}}
function draw(){var burst=mode==2,cy=200;
L('Upset and burst shown slowed down',20,22,11,'#5b6576','left');
rc(30,140,120,180,'#e6f0fd','#475569',18);var dens=clamp(0.25+0.6*p/(1.2*P.pb),0.15,1);for(var i=0;i<gas.length;i++){var g=gas[i];ci(42+g.x*96,152+g.y*156,2.2,'rgba(30,99,184,'+dens+')');}
ci(90,262,22,'#fff','#475569',2);var ga=-Math.PI*0.75+Math.PI*1.5*clamp(p/(1.3*(P.pb+P.bk)),0,1);ln(90,262,90+16*Math.cos(ga),262+16*Math.sin(ga),'#b91c1c',2);L(m(p,1)+' barg',90,298,12,'#1a2333','center',1);L('Vessel',90,156,12,'#1a2333','center',1);
pipe(150,232,cy,12);rc(232,166,16,68,'#94a3b8','#475569',3);rc(254,166,16,68,'#94a3b8','#475569',3);pipe(270,380,cy,12);
ln(240,166,240,152,'#475569',3);ln(262,166,262,152,'#475569',3);ln(240,234,240,248,'#475569',3);ln(262,234,262,248,'#475569',3);
var bul=burst?0:clamp(4+8*(p-P.bk)/P.pb,4,13);C.strokeStyle='#b45309';C.lineWidth=3;
if(!burst){C.beginPath();C.moveTo(251,cy-13);C.quadraticCurveTo(251+bul*2,cy,251,cy+13);C.stroke();}
else{C.beginPath();C.moveTo(251,cy-13);C.lineTo(266,cy-11);C.moveTo(251,cy+13);C.lineTo(266,cy+11);C.stroke();}
C.fillStyle='rgba(148,163,184,0.9)';for(var k=0;k<vent.length;k++)C.fillRect(vent[k].x-2,vent[k].y-2,4,4);
ar(380,cy,396,cy,'#1a2333',2);L('to vent',398,cy-22,11,'#1a2333','center',1);
if(!burst)ln(276,cy-12,276,cy+12,'#0f766e',1.5);else{ln(276,cy-12,276,cy-5,'#0f766e',1.5);ln(276,cy+5,276,cy+12,'#0f766e',1.5);}
ln(276,cy-24,276,88,'#0f766e',1.5);ln(276,88,296,88,'#0f766e',1.5);var bl=burst&&(T*3%1)<0.6;rc(296,70,90,36,bl?'#b91c1c':'#1a2333',null,6);L(burst?'BURST':'Disc intact',341,88,11,'#fff','center',1);
ci(330,cy-46,14,'#fff','#475569',1.5);ln(330,cy-32,330,cy-12,'#475569',2);var gb=-Math.PI*0.75+Math.PI*1.5*clamp(P.bk/5,0,1);ln(330,cy-46,330+10*Math.cos(gb),cy-46+10*Math.sin(gb),'#b91c1c',1.5);L('back '+m(P.bk,1)+' barg',330,cy-72,11,'#1a2333','center',1);
L(burst?'Disc open: replace before restart':(mode==1?'Upset: pressure rising':'Normal operation'),170,330,12,burst?'#b91c1c':(mode==1?'#a8620a':'#1d7a46'),'left',1);
var gx=420,gw=160,gy0=56,gh=170,hi=1.25*(P.pb+tol()+P.bk);function Y(v){return gy0+gh-clamp(v,0,hi)/hi*gh;}
rc(gx,gy0,gw,gh,'#fff','#cbd5e1');L('Vessel pressure, last 14 s',gx,gy0-12,11,'#5b6576','left',1);
var t=tol();C.fillStyle='rgba(185,28,28,0.12)';C.fillRect(gx,Y(P.pb+t+P.bk),gw,Y(P.pb-t+P.bk)-Y(P.pb+t+P.bk));
ln(gx,Y(P.pb+P.bk),gx+gw,Y(P.pb+P.bk),'#b91c1c',1.5);ln(gx,Y(mop()),gx+gw,Y(mop()),'#1d7a46',1.5,[4,4]);
L('burst',gx+gw+4,Y(P.pb+P.bk)-8,11,'#b91c1c','left',1);L('band',gx+gw+4,Y(P.pb+P.bk)+8,11,'#b91c1c','left');L('max op',gx+gw+4,Y(mop())+2,11,'#1d7a46','left',1);
C.strokeStyle='#1a2333';C.lineWidth=2;C.beginPath();hist.forEach(function(h,i){var x=gx+gw-(T-h[0])/14*gw,y=Y(h[1]);if(i)C.lineTo(x,y);else C.moveTo(x,y);});C.stroke();
L('0',gx-6,Y(0),11,'#5b6576','right');L(m(hi,0),gx-6,Y(hi),11,'#5b6576','right');
var py=262;rc(gx,py,200,70,'#1a2333',null,8);L('Across the disc now',gx+10,py+14,11,'#94a3b8','left',1);L('ΔP = '+m(p,2)+' − '+m(P.bk,1)+' = '+m(Math.max(0,p-P.bk),2)+' bar',gx+10,py+34,12,'#fbbf24','left',1);L('Bursts between '+m(P.pb-t,2)+' and '+m(P.pb+t,2)+' bar',gx+10,py+54,11,'#cbd5e1','left');
mk(1,52,180);mk(2,222,150);mk(3,252,256);mk(4,330,cy+34);mk(5,282,68);mk(6,360,cy-46);mk(7,gx+gw-14,gy0+gh+16);}
"""
