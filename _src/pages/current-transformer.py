PAGE = dict(
    slug="current-transformer", grp="Electrical", name="Current Transformer", kw="How a Current Transformer Works",
    title="How a Current Transformer Works: Animated Diagram and Formula",
    desc="How a current transformer works, animated: the busbar current magnetises the core and the secondary winding drives a scaled 5 A current through the meter.",
    h1="How a Current Transformer Works",
    hero="Set the primary current, the CT rated primary and the burden resistance of the meter, relay and leads. Watch the primary and secondary currents swing together and see the secondary current, voltage and burden update.",
    quick="A current transformer has the power conductor as its primary and a secondary winding of many turns on a closed iron core. The core forces the secondary ampere turns to balance the primary ampere turns, so a 500/5 A CT gives 5 A out when 500 A flows in the busbar.",
    intro=["Meters and protection relays cannot be wired straight into a busbar carrying hundreds or thousands of amperes at high voltage. A current transformer, or CT, scales that current down to a standard 1 A or 5 A and isolates the measuring circuit from the primary voltage.",
           "In the common ring or bar primary type the busbar or cable simply passes through the hole of a toroidal core, so the primary is one turn. The secondary winding on the core has as many turns as the ratio, 100 turns for a 500/5 A CT.",
           "A CT works as a current source, not a voltage source. Its secondary must always be closed through the burden or a shorting link, because an open secondary lets the core flux and the terminal voltage rise to dangerous levels."],
    sliders=[("ip", "Primary current Ip", 0, 2000, 400, 10, 0, "A"), ("ipn", "CT rated primary Ipn (secondary 5 A)", 50, 2000, 500, 50, 0, "A"), ("r", "External burden resistance R_b", 0.1, 2, 0.4, 0.05, 2, "Ω")],
    outs=[("is", "Secondary current Is = Ip × 5 ÷ Ipn"), ("pct", "Primary current as % of CT rating"), ("vs", "Secondary terminal voltage Vs = Is × R_b"), ("va", "Burden at rated 5 A = 5² × R_b")],
    legend=["Primary conductor (busbar), terminals P1 and P2", "Toroidal iron core", "Secondary winding, Ns turns", "Terminal block S1 and S2 with shorting link", "Ammeter in the secondary loop", "Protection relay in the secondary loop"],
    steps=["Alternating current in the busbar sets up an alternating magnetic flux in the toroidal core around it.",
           "The changing flux induces a voltage in every turn of the secondary winding.",
           "Because the secondary is closed through the meter and relay, a current flows whose ampere turns oppose the primary ampere turns.",
           "The core only needs a small magnetising current, so Is × Ns almost equals Ip × Np and the secondary current is a scaled copy of the primary current.",
           "The ammeter scale and the relay settings use the CT ratio to turn the 0 to 5 A secondary current back into primary amperes."],
    formula=["Ip × Np = Is × Ns (ampere turn balance), so Is = Ip × Np ÷ Ns = Ip × Isn ÷ Ipn",
             "For a bar primary CT Np = 1 and Ns = Ipn ÷ Isn, so a 500/5 A CT has 100 secondary turns",
             "Secondary terminal voltage Vs = Is × R_b, where R_b is meter + relay + lead resistance",
             "Burden at rated current in VA = Isn² × R_b; it must not exceed the rated burden on the CT nameplate",
             "Example: Ip 400 A, 500/5 A CT, R_b 0.40 Ω: Is = 400 × 5 ÷ 500 = 4.00 A, 80% of rating, Vs = 1.60 V, burden at 5 A = 10.0 VA"],
    parts=[("Primary conductor", "The busbar or cable passing through the core; P1 faces the supply side"),
           ("Iron core", "Closed toroid of grain oriented silicon steel or nickel iron that carries the flux"),
           ("Secondary winding", "Many turns of insulated copper wire wound evenly around the core"),
           ("Terminals and shorting link", "S1 and S2 brought to a test or shorting terminal block for safe maintenance"),
           ("Burden", "Ammeter, energy meter, transducer or relay connected in series in the secondary loop")],
    uses=[("Energy metering", "Metering class CTs feed kWh meters on HT and LT feeders and incomers."),
          ("Protection relays", "Protection class CTs drive overcurrent, earth fault and differential relays."),
          ("Motor feeders", "Feed ammeters and motor protection relays in the motor control centre."),
          ("Power monitoring", "Feed multifunction meters and transducers that send kW and A to the PLC or SCADA.")],
    pros=["Isolates meters and relays from the primary voltage", "Standard 1 A or 5 A secondary for any primary current", "Ring type fits over a cable or busbar without breaking the primary circuit"],
    cons=["An open secondary under load produces dangerous voltages and overheats the core", "Accuracy depends on the connected burden and falls when the core saturates", "Works only on alternating current; a DC primary current saturates the core"],
    tips=["Always short S1 and S2 at the test terminal block before removing a meter or relay, and remove the link only after the circuit is closed again.",
          "Earth the secondary at one point only, usually at S2 in the panel, so a primary to secondary fault cannot raise the secondary to line voltage.",
          "Fit the CT with P1 towards the supply; reversed polarity shows as negative kW on a power meter or a wrong trip on a directional or differential relay.",
          "Add up meter, relay and lead burden at rated current; on long cable runs a 1 A secondary keeps lead burden 25 times lower than 5 A for the same cable."],
    faq=[("Why must a CT secondary never be left open?", "The primary current keeps flowing whatever the secondary does. With no secondary ampere turns to oppose it the core saturates and the induced voltage at the open terminals can reach a level that injures people and breaks down insulation."),
         ("What is the difference between a metering CT and a protection CT?", "A metering CT, for example class 0.5, is accurate around rated current and saturates early to protect the meter. A protection CT, for example 5P10 to IEC 61869, keeps its composite error within 5% up to 10 times rated current so the relay sees the fault current."),
         ("What does CT burden mean?", "Burden is the load on the secondary, stated in VA at rated secondary current. It is the sum of the meter, relay and lead impedances, and it must stay within the rated burden for the CT to meet its accuracy class."),
         ("Should I choose a 1 A or a 5 A secondary?", "For short connections inside a panel either works. For long runs to a remote relay room 1 A is better, because lead burden is I² × R and falls 25 times compared with 5 A.")],
    cal=[("electrical/transformer-current-calculator", "Transformer Current Calculator"), ("electrical/amps-to-kw-calculator", "Amps to kW Calculator")],
    glo=[],
    cmp=[],
    dl=("downloads/cheat-sheets/electrical-formulas-cheat-sheet", "Electrical Formulas Cheat Sheet"),
    blog=("current-transformer-working-principle", "Current transformer working principle"))

SCENE = r"""
var ph=0,hist=[];for(var k=0;k<200;k++)hist.push((k-199)*0.02*2*Math.PI*0.7);
function upd(){var is=P.ip*5/P.ipn;o('is',m(is,2)+' A');o('pct',m(P.ip/P.ipn*100,0)+' %');o('vs',m(is*P.r,2)+' V');o('va',m(25*P.r,1)+' VA');}
function step(dt){ph+=dt*2*Math.PI*0.7;hist.push(ph);while(hist.length>200)hist.shift();}
function draw(){var is=P.ip*5/P.ipn,s=Math.sin(ph),ns=Math.round(P.ipn/5),ov=P.ip>1.2*P.ipn;
L('50 Hz shown slowed down to under 1 Hz',20,22,11,'#5b6576','left');
// busbar
rc(20,128,320,26,'#d97706','#92400e',4);L('P1',30,118,11,'#92400e','left',1);L('P2',330,118,11,'#92400e','right',1);
L('Ip '+m(P.ip,0)+' A',90,170,12,'#92400e','center',1);
var sp=P.ip/Math.max(P.ipn,1);for(var k=0;k<9;k++){var x=20+((k*36+Math.cos(ph)*16*Math.min(sp,1.5))%320+320)%320;ci(x,141,3.2,'#fff7ed');}
// core
var cx=190,cy=141;C.strokeStyle='#475569';C.lineWidth=16;C.beginPath();C.ellipse(cx,cy,34,62,0,0,Math.PI*2);C.stroke();C.strokeStyle='#94a3b8';C.lineWidth=2;C.beginPath();C.ellipse(cx,cy,34,62,0,0,Math.PI*2);C.stroke();
rc(20,128,320,26,null,null);rc(cx-6,128,12,26,'#d97706');ci(cx,141,3,'#fff7ed');
// flux arrows on core
var fa=Math.abs(s)*Math.min(sp,1.2);C.globalAlpha=0.25+0.75*fa;for(var k=0;k<4;k++){var a=(k/4)*Math.PI*2+(s>=0?1:-1)*T*1.5;ci(cx+34*Math.cos(a),cy+62*Math.sin(a),3.5,'#7c3aed');}C.globalAlpha=1;
L('Flux',cx+52,cy-58,11,'#7c3aed','left',1);
// secondary winding on lower right of the core
for(var k=0;k<7;k++){var a=0.25+k*0.16,x=cx+34*Math.cos(a),y=cy+62*Math.sin(a);C.strokeStyle='#b45309';C.lineWidth=3;C.beginPath();C.ellipse(x,y,11,4,a,0,Math.PI*2);C.stroke();}
L('Ns = '+ns+' turns',cx+46,cy+70,11,'#b45309','left',1);
// leads to terminal block
var tx=160,ty=236;ln(cx+20,cy+56,cx+20,ty,'#b45309',2);ln(cx-10,cy+60,cx-10,ty,'#b45309',2);
rc(tx,ty,70,30,'#f1f5f9','#64748b',5);L('S1',tx+12,ty+15,11,'#1a2333','center',1);L('S2',tx+58,ty+15,11,'#1a2333','center',1);ln(tx+22,ty+8,tx+48,ty+8,'#16a34a',2,[3,3]);
// loop: S1 -> ammeter -> relay -> S2
var ly=320;ln(tx+12,ty+30,tx+12,ly,'#b45309',2);ln(tx+58,ty+30,tx+58,ly,'#b45309',2);ln(70,ly,tx+12,ly,'#b45309',2);ln(tx+58,ly,300,ly,'#b45309',2);ln(70,ly,70,286,'#b45309',2);ln(300,ly,300,300,'#b45309',2);
// ammeter
var ax=70,ay=264;ci(ax,ay,24,'#fff','#334155',2);var na=-Math.PI*0.85+Math.PI*0.7*clamp(P.ip/P.ipn,0,1.2)/1.2*1.2;for(var k=0;k<=4;k++){var a=-Math.PI*0.85+Math.PI*0.7*k/4;ln(ax+18*Math.cos(a),ay+18*Math.sin(a),ax+22*Math.cos(a),ay+22*Math.sin(a),'#64748b',1);}
na=-Math.PI*0.85+Math.PI*0.7*clamp(P.ip/P.ipn,0,1.1);ln(ax,ay+6,ax+19*Math.cos(na),ay+6+19*Math.sin(na),'#dc2626',2);L('A',ax,ay+12,11,'#1a2333','center',1);L('0 to '+m(P.ipn,0)+' A',ax,ay-34,11,'#1a2333','center');
// relay
rc(268,272,64,30,'#eff6ff','#1e63b8',6);L('Relay',300,287,11,'#1e63b8','center',1);
// secondary current dots (opposite direction to primary)
var path=[[tx+12,ty+30],[tx+12,ly],[70,ly],[70,286]],path2=[[300,300],[300,ly],[tx+58,ly],[tx+58,ty+30]];
function dots(pp,dir){for(var k=0;k<4;k++){var f=((k/4+dir*Math.sin(ph)*0.08*Math.min(is/5,1.5))%1+1)%1,tot=0,seg=[];for(var j=0;j<pp.length-1;j++){var d=Math.hypot(pp[j+1][0]-pp[j][0],pp[j+1][1]-pp[j][1]);seg.push(d);tot+=d;}var t=f*tot;for(var j=0;j<seg.length;j++){if(t<=seg[j]){var u=t/seg[j];ci(pp[j][0]+(pp[j+1][0]-pp[j][0])*u,pp[j][1]+(pp[j+1][1]-pp[j][1])*u,2.8,'#f59e0b');break;}t-=seg[j];}}}
dots(path,1);dots(path2,1);
L('Is '+m(is,2)+' A',236,ly+18,12,'#b45309','center',1);
// scope
var gx=372,gw=244;rc(356,40,270,304,'#1a2333',null,8);L('Instantaneous currents',368,58,12,'#e2e8f0','left',1);
function tr(y0,amp,col,lab,val){ln(gx,y0,gx+gw,y0,'#475569',1);C.strokeStyle=col;C.lineWidth=2;C.beginPath();for(var k=0;k<hist.length;k++){var x=gx+gw-(hist.length-1-k)*gw/200,y=y0-amp*Math.sin(hist[k]);if(k)C.lineTo(x,y);else C.moveTo(x,y);}C.stroke();L(lab,368,y0-52,11,col,'left',1);L(val,gx+gw,y0-52,11,col,'right',1);}
var ai=34*clamp(P.ip/P.ipn,0,1.2);tr(140,ai,'#fbbf24','Primary Ip, peak '+m(P.ip*Math.SQRT2,0)+' A','scale '+m(P.ipn,0)+' A');
tr(236,ai,'#4ade80','Secondary Is, peak '+m(is*Math.SQRT2,2)+' A','scale 5 A');
L('Ratio '+m(P.ipn,0)+'/5 A, Np 1, Ns '+ns,368,290,11,'#cbd5e1','left',1);
L('Vs '+m(is*P.r,2)+' V, burden '+m(25*P.r,1)+' VA at 5 A',368,310,11,'#cbd5e1','left',1);
L(ov?'Above 120% of rating: check CT limits':'Is follows Ip in step, scaled by 5 ÷ '+m(P.ipn,0),368,330,11,ov?'#f87171':'#93c5fd','left',1);
mk(1,110,112);mk(2,cx+48,cy-34);mk(3,cx+52,cy+40);mk(4,tx-14,ty+14);mk(5,ax+34,ay-20);mk(6,268,264);}
"""
