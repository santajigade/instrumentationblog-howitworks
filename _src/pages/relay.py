PAGE = dict(
    slug="relay", grp="Electrical", name="Electromagnetic Relay", kw="How an Electromagnetic Relay Works",
    title="How an Electromagnetic Relay Works: Animated Diagram",
    desc="How an electromagnetic relay works, animated: the coil pulls the armature, the common contact moves from NC to NO, and a diode clamps the spike at switch off.",
    h1="How an Electromagnetic Relay Works",
    hero="Change the coil voltage, the coil resistance and the coil inductance. The coil switches on and off every 3 seconds so you can watch the armature pull in, the contacts change over and the diode carry the coil current at switch off.",
    quick="An electromagnetic relay is a switch operated by an electromagnet. Current in the coil magnetises an iron core that pulls a hinged armature, and the armature moves the common contact from the normally closed contact to the normally open contact.",
    intro=["Relays let a small control signal, such as a 24 V DC PLC output, switch a separate circuit that may carry a higher current or a different voltage. The coil circuit and the contact circuit are electrically isolated from each other.",
           "When the coil is energised the magnetic force pulls the armature against a return spring. When the coil current falls below the drop out level, the spring pulls the armature back and the contacts return to their normal state.",
           "A DC coil stores energy in its magnetic field. A flyback diode across the coil gives that energy a safe path at switch off, so the driving transistor or PLC output is not hit by a high voltage spike."],
    sliders=[("v", "Coil supply voltage", 12, 48, 24, 1, 0, "V DC"), ("r", "Coil resistance", 200, 2000, 600, 10, 0, "Ω"), ("l", "Coil inductance", 0.1, 2, 0.6, 0.1, 1, "H")],
    outs=[("i", "Coil current I = V ÷ R"), ("p", "Coil power P = V² ÷ R"), ("tau", "Coil time constant τ = L ÷ R"), ("st", "Relay state")],
    legend=["Coil", "Iron core and yoke", "Armature", "Return spring", "Common contact (COM)", "Normally open contact (NO)", "Normally closed contact (NC)", "Flyback diode across the coil"],
    steps=["With the coil off, the return spring holds the armature up and the common contact rests on the normally closed contact.",
           "When the control switch or PLC output energises the coil, current rises and magnetises the core and yoke.",
           "Above the pull in level the magnetic force beats the spring, the armature snaps down and COM moves from NC to NO.",
           "When the coil is switched off, the stored energy drives current around the diode loop and decays.",
           "Once the current falls below the drop out level, the spring lifts the armature and COM returns to NC."],
    formula=["Coil current I = V ÷ R and coil power P = V × I = V² ÷ R",
             "Coil time constant τ = L ÷ R; the current rises or decays to about 63% of its change in one τ",
             "At switch off the coil voltage is V = L × di/dt; without suppression this can reach hundreds of volts",
             "With a flyback diode the coil voltage is clamped to about −0.7 V and the current decays through the diode",
             "Example: 24 V across 600 Ω gives I = 40 mA and P = 24² ÷ 600 = 0.96 W; τ = 0.6 ÷ 600 = 1.0 ms"],
    parts=[("Coil", "Copper winding that creates the magnetic field; rated for a voltage such as 24 V DC or 230 V AC"),
           ("Core and yoke", "Soft iron path that concentrates the magnetic flux onto the armature"),
           ("Armature", "Hinged iron plate pulled by the core; it carries or pushes the moving contact"),
           ("Return spring", "Pulls the armature back when the coil is off, so the contacts return to normal"),
           ("Contacts COM, NO and NC", "Change over set; NO closes and NC opens when the coil is energised"),
           ("Flyback diode", "Fitted across a DC coil, cathode to positive, to absorb the switch off energy")],
    uses=[("Interposing relays", "Let a PLC output switch a motor starter coil, solenoid or alarm horn."),
          ("Signal isolation", "Pass a dry contact status to another system with no electrical connection."),
          ("Interlocks and logic", "Build hard wired permissives and latching start stop circuits."),
          ("Voltage conversion", "Use a 24 V DC control signal to switch a 230 V AC load.")],
    pros=["Full electrical isolation between coil and contacts", "Change over contacts can switch AC or DC loads", "Simple to test and replace in the field"],
    cons=["Contacts wear and bounce, so life is limited by the number of operations", "Slower than solid state switching, typically several milliseconds", "A DC coil needs suppression or it can damage the driving output"],
    tips=["Check the diode polarity on DC relays: cathode to positive, or the coil supply is shorted when the output turns on.",
          "Remember a diode slows the release; where fast drop out matters, a diode plus zener or a varistor gives a quicker decay.",
          "Measure the coil resistance with power isolated and compare it with the datasheet to find an open or shorted coil.",
          "Use the contact rating for the actual load type; inductive and DC loads need a higher rated contact than a resistive AC load."],
    faq=[("What do NO and NC mean on a relay?", "NO is normally open and NC is normally closed, both describing the state with the coil de energised. When the coil is energised, NO closes and NC opens."),
         ("Why is a diode fitted across a relay coil?", "At switch off the coil tries to keep its current flowing and creates a high reverse voltage. The diode gives the current a path and clamps the voltage to about 0.7 V."),
         ("What is the difference between pick up and drop out voltage?", "Pick up is the coil voltage at which the relay operates. Drop out is the lower voltage at which it releases, so a relay has hysteresis between on and off."),
         ("Can an AC relay be used on DC?", "Not in general. An AC coil relies on its reactance to limit current, so on the same DC voltage it draws far more current and can overheat.")],
    cal=[("electrical/ohms-law-calculator", "Ohms Law Calculator"), ("electrical/rc-time-constant-calculator", "RC Time Constant Calculator")],
    glo=[("interposing-relay", "Interposing Relay"), ("dry-contact", "Dry Contact")],
    cmp=[],
    tool=[("tools/wire-color-codes/control-panel-wiring-color-code", "Control Panel Wiring Color Code")],
    blog=("electromagnetic-relay-working-coil-suppression", "Electromagnetic relay working and coil suppression"))

SCENE = r"""
var en=false,i=0,f=0,op=false,hist=[],tt=0;
var PX=168,PY=118,LA=150,A0=-0.13,A1=0;
function tip(a){return [PX+LA*Math.cos(a),PY+LA*Math.sin(a)];}
function I(){return P.v/P.r;}
function upd(){o('i',m(I()*1000,1)+' mA');o('p',m(P.v*P.v/P.r,2)+' W');o('tau',m(P.l/P.r*1000,2)+' ms');o('st',op?'Operated: COM on NO, green lamp on':'Released: COM on NC, red lamp on');}
function step(dt){if(tt==0){while(tt<6)sim(0.02);}sim(dt);}
function sim(dt){tt+=dt;var e=(tt%6)<3;if(e!==en){en=e;upd();}var tv=0.35;i+=((en?1:0)-i)*Math.min(1,dt/tv);
var o0=op;if(!op&&i>0.7)op=true;if(op&&i<0.35)op=false;if(op!==o0)upd();f+=((op?1:0)-f)*Math.min(1,dt*18);
var vc=en?1:(i>0.03?-0.7/P.v:0);hist.push([tt,vc,i]);while(hist.length&&tt-hist[0][0]>12)hist.shift();}
function dots(pts,off,col){var acc=0;for(var k=0;k<pts.length-1;k++){var a=pts[k],b=pts[k+1],l=Math.hypot(b[0]-a[0],b[1]-a[1]);for(var s=((off-acc)%18+18)%18;s<l;s+=18){ci(a[0]+(b[0]-a[0])*s/l,a[1]+(b[1]-a[1])*s/l,2.6,col);}acc+=l;}}
function draw(){var a=A0+(A1-A0)*f,tp=tip(a),t0=tip(A0),t1=tip(A1),ncY=t0[1]-9,noY=t1[1]+9;
L('Coil switched every 3 s; current decay slowed down',20,22,11,'#5b6576','left');
rc(20,46,96,64,'#1a2333',null,8);L(m(P.v,0)+' V DC',68,62,12,'#cbd5e1','center',1);ln(40,88,56,88,'#cbd5e1',2);ln(80,88,96,88,'#cbd5e1',2);if(en)ln(56,88,80,88,'#4ade80',2.5);else ln(56,88,77,76,'#fda4af',2.5);L(en?'ON':'OFF',68,102,11,en?'#4ade80':'#fda4af','center',1);
ln(116,70,140,70,'#b91c1c',2);ln(140,70,140,160,'#b91c1c',2);ln(140,160,184,160,'#b91c1c',2);
ln(116,96,128,96,'#1e3a8a',2);ln(128,96,128,300,'#1e3a8a',2);ln(128,300,206,300,'#1e3a8a',2);ln(206,300,206,240,'#1e3a8a',2);
ln(140,200,104,200,'#475569',1.5);ln(104,200,104,215,'#475569',1.5);C.fillStyle='#475569';C.beginPath();C.moveTo(96,235);C.lineTo(112,235);C.lineTo(104,221);C.closePath();C.fill();ln(95,221,113,221,'#475569',2);ln(104,235,104,262,'#475569',1.5);ln(104,262,128,262,'#475569',1.5);
L('diode',80,228,11,'#475569','right',1);
if(en&&i>0.05)dots([[116,70],[140,70],[140,160],[184,160],[184,230],[206,240],[206,300],[128,300],[128,96],[116,96]],T*40,'#f59e0b');
else if(!en&&i>0.03)dots([[140,160],[184,160],[184,230],[206,240],[206,300],[128,300],[128,262],[104,262],[104,200],[140,200],[140,160]],T*40,'rgba(245,158,11,'+clamp(i*2,0.2,1)+')');
rc(160,118,14,140,'#64748b','#334155',2);rc(160,246,96,14,'#64748b','#334155',2);rc(200,134,22,112,'#64748b','#334155',2);
var cc=en||i>0.05?'#d97706':'#b45309';rc(186,146,50,96,cc,'#78350f',4);C.strokeStyle='rgba(255,255,255,0.45)';C.lineWidth=1;for(var y=152;y<240;y+=8){C.beginPath();C.moveTo(188,y);C.lineTo(234,y);C.stroke();}
if(i>0.1){C.strokeStyle='rgba(30,99,184,'+(0.25+0.4*i)+')';C.lineWidth=1.5;C.setLineDash([5,5]);C.lineDashOffset=-T*20;rc(166,128,46,124,null,'rgba(30,99,184,'+(0.25+0.4*i)+')',10);C.setLineDash([]);C.lineDashOffset=0;}
C.save();C.translate(PX,PY);C.rotate(a);rc(0,-4,LA,8,'#475569','#1e293b',2);C.restore();ci(PX,PY,5,'#1a2333');
var sp=tip(a);var sx=PX+90*Math.cos(a),sy=PY+90*Math.sin(a);rc(sx-20,58,40,6,'#334155');C.strokeStyle='#0f766e';C.lineWidth=2;C.beginPath();var n=7;for(var k=0;k<=n;k++){var y=64+(sy-4-64)*k/n,x=sx+(k%2?7:-7);if(k==0||k==n)x=sx;if(k)C.lineTo(x,y);else C.moveTo(x,y);}C.stroke();
ln(tp[0]-4,tp[1],tp[0]+6,tp[1],'#b45309',5);
rc(t0[0]-10,ncY-14,26,8,'#94a3b8','#475569',2);ci(tp[0],ncY-4,3.5,'#b45309');rc(t1[0]-10,noY+6,26,8,'#94a3b8','#475569',2);ci(tp[0],noY+4,3.5,'#b45309');
ci(tp[0],tp[1]-4,3.5,'#b45309');ci(tp[0],tp[1]+4,3.5,'#b45309');
ln(t0[0]+16,ncY-10,350,ncY-10,!op?'#b91c1c':'#94a3b8',2);ln(t1[0]+16,noY+10,350,noY+10,op?'#1d7a46':'#94a3b8',2);
ci(366,ncY-10,13,!op?'#f87171':'#e2e8f0','#475569',2);ci(366,noY+10,13,op?'#4ade80':'#e2e8f0','#475569',2);L('NC lamp',366,ncY-34,11,'#1a2333','center',1);L('NO lamp',366,noY+36,11,'#1a2333','center',1);
if(!op||op){var ly=op?noY+10:ncY-10;for(var k=0;k<6;k++){var aa=k*Math.PI/3+T*2;ln(366+17*Math.cos(aa),ly+17*Math.sin(aa),366+21*Math.cos(aa),ly+21*Math.sin(aa),op?'#16a34a':'#dc2626',1.5);}}

var gx=410,gw=200;rc(400,46,228,286,'#1a2333',null,8);L(op?'Relay operated':'Relay released',412,64,12,op?'#4ade80':'#fda4af','left',1);
L('Coil current '+m(i*I()*1000,1)+' mA',412,84,11,'#fbbf24','left',1);L('Pull in at 70%, drop out at 35% (demo)',412,102,11,'#cbd5e1','left');
var TX=function(t){return gx+gw-(tt-t)/12*gw;};L('Coil voltage',412,128,11,'#cbd5e1','left',1);L('last 12 s',gx+gw+6,128,11,'#94a3b8','right');
var vz=196,vs=44;ln(gx,vz,gx+gw,vz,'#475569',1,[3,3]);C.strokeStyle='#4ade80';C.lineWidth=2;C.beginPath();hist.forEach(function(h,k){var x=TX(h[0]),y=vz-(h[1]>0?h[1]*vs:h[1]*P.v*12);if(k)C.lineTo(x,y);else C.moveTo(x,y);});C.stroke();
L('+'+m(P.v,0)+' V',gx-4,vz-vs,11,'#4ade80','left');L('−0.7 V clamp',gx+gw+6,vz+18,11,'#f87171','right',1);
L('Coil current',412,232,11,'#cbd5e1','left',1);var iz=314,is=60;ln(gx,iz-0.7*is,gx+gw,iz-0.7*is,'#64748b',1,[3,3]);ln(gx,iz-0.35*is,gx+gw,iz-0.35*is,'#64748b',1,[3,3]);
C.strokeStyle='#fbbf24';C.lineWidth=2;C.beginPath();hist.forEach(function(h,k){var x=TX(h[0]),y=iz-h[2]*is;if(k)C.lineTo(x,y);else C.moveTo(x,y);});C.stroke();
mk(1,250,200);mk(2,180,272);mk(3,262,PY+28);mk(4,sx-26,84);mk(5,tp[0]+30,(ncY+noY)/2);mk(6,t1[0],noY+32);mk(7,t0[0],ncY-30);mk(8,80,250);}
"""
