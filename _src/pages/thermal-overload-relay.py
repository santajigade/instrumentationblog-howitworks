PAGE = dict(
    slug="thermal-overload-relay", grp="Electrical", name="Thermal Overload Relay", kw="How a Thermal Overload Relay Works",
    title="How a Thermal Overload Relay Works: Animated Diagram",
    desc="How a thermal overload relay works, animated: motor current heats three bimetal strips, they bend and push a trip bar that opens the 95 96 contact.",
    h1="How a Thermal Overload Relay Works",
    hero="Set the relay current setting, the actual motor current and the trip class. Watch the heaters warm the bimetals until the trip bar opens the control contact, and see the estimated trip times on the curve.",
    quick="A thermal overload relay passes the motor current through a small heater wound on a bimetal strip in each phase. A sustained overcurrent bends the strips far enough to push a trip bar, which opens the normally closed 95 96 contact in the contactor coil circuit and stops the motor.",
    intro=["A motor running above its full load current does not fail at once; its windings heat up over minutes until the insulation is damaged. Fuses and circuit breakers clear short circuits but are too slow or too high to see this kind of overload.",
           "The thermal overload relay copies the heating of the motor with heaters and bimetal strips. A small overload takes minutes to trip, a stalled rotor current takes seconds, and the starting current of a healthy start is allowed through.",
           "The relay does not break the motor current itself. It opens an auxiliary contact that drops the contactor, and it is reset by hand or automatically once the bimetals have cooled."],
    sliders=[("ir", "Current setting Ir", 1, 100, 20, 0.5, 1, "A"), ("i", "Motor current I", 1, 200, 30, 0.5, 1, "A"), ("cl", "Trip class", 10, 30, 10, 10, 0, "")],
    outs=[("k", "Current multiple I ÷ Ir"), ("tc", "Estimated trip time from cold"), ("th", "Estimated trip time from hot (after running at Ir)"), ("t7", "Trip time at 7.2 × Ir = trip class")],
    legend=["Heater and bimetal strip in each phase", "Trip bar with differential slide", "Ambient compensation bimetal", "Control contacts 95 96 (NC) and 97 98 (NO)", "Current setting dial", "Reset button", "Contactor coil in the control circuit"],
    steps=["The motor current of each phase flows through a heater wound around a bimetal strip, so the strip warms with I².",
           "Each bimetal is two metals with different expansion bonded together, so it bends as it warms.",
           "The bent strips push the trip bar; an ambient compensation bimetal moves the latch the same way so room temperature alone does not trip the relay.",
           "When the bar travel reaches the setting on the dial the latch releases, the NC contact 95 96 opens and the NO contact 97 98 closes for an alarm.",
           "The contactor coil loses supply and stops the motor; after the bimetals cool the relay is reset by hand or automatically."],
    formula=["Heat in each heater ∝ I², so the bimetal temperature rise follows θ(t) = (I ÷ Ir)² × (1 − e^(−t ÷ τ)), in units of the rise at Ir",
             "The relay trips when θ reaches about 1.15², so from cold t_trip = τ × ln(k² ÷ (k² − 1.15²)) with k = I ÷ Ir",
             "From hot, after running at Ir: t_trip = τ × ln((k² − 1) ÷ (k² − 1.15²))",
             "τ is chosen so that the trip time at 7.2 × Ir equals the class: τ = class ÷ ln(7.2² ÷ (7.2² − 1.15²))",
             "Example: Ir 20 A, I 30 A, class 10: k = 1.50, τ = 387 s, trip from cold 343 s, from hot 115.5 s; this simplified model is for learning, use the maker's curve for settings"],
    parts=[("Heaters and bimetals", "One per phase; the heater carries the motor current and warms the bimetal strip"),
           ("Trip bar and differential slide", "Collects the bending of the three strips and trips faster when one phase is missing"),
           ("Ambient compensation bimetal", "Shifts the latch with room temperature so the trip point stays the same"),
           ("Setting dial", "Sets the current Ir, normally the motor nameplate full load current"),
           ("Auxiliary contacts and reset", "95 96 NC in the coil circuit, 97 98 NO for alarm, with manual or auto reset")],
    uses=[("DOL motor starters", "Mounted directly under the contactor to protect pumps, fans and compressors."),
          ("Star delta starters", "Placed in the winding circuit and set to FLC ÷ √3."),
          ("Conveyors and mixers", "Trip on jammed or overloaded drives before the windings overheat."),
          ("Single phasing protection", "The differential slide trips faster when one phase fuse blows.")],
    pros=["Simple, low cost and needs no auxiliary supply", "Inverse time curve that follows motor heating", "Remembers heat, so repeated starts or a hot motor trip sooner"],
    cons=["Only an approximate model of motor heating; no earth fault or stall detection logic", "Trip point drifts with ambient if compensation is poor or the panel is hot", "Fixed trip class and a narrow setting range per relay"],
    tips=["Set Ir to the motor nameplate full load current at the actual supply voltage, not to the measured running current.",
          "Choose class 10 for normal starts and class 20 or 30 for high inertia fans whose start time is longer than about 10 s.",
          "After a trip, find the cause, such as a jammed load, low voltage or a lost phase, before resetting; repeated resets cook the motor.",
          "Use manual reset on pumps and conveyors where an automatic restart could surprise someone working on the machine."],
    faq=[("What does trip class 10 mean?", "Under IEC 60947 4 1 a class 10 relay must trip within 10 s, and not faster than 4 s, at 7.2 times the setting current starting from cold. Class 20 and 30 allow up to 20 s and 30 s for motors with long starts."),
         ("Why does the relay not trip during a normal motor start?", "The starting current lasts only a few seconds and the bimetals heat slowly, so a healthy start ends before the trip point. A start longer than the class time will trip it."),
         ("How does it protect against single phasing?", "When one phase is lost, one bimetal cools while the other two heat more. The differential slide uses this difference to release the latch at a lower total current than a balanced overload."),
         ("At what current must it not trip?", "IEC 60947 4 1 requires no trip within 2 hours at 1.05 times the setting from cold, and a trip within 2 hours at 1.2 times the setting.")],
    cal=[("electrical/motor-full-load-current-calculator", "Motor Full Load Current Calculator"), ("electrical/star-delta-starter-calculator", "Star Delta Starter Calculator")],
    glo=[],
    cmp=[],
    dl=("downloads/engineering-reference-tables/motor-full-load-current-table", "Motor Full Load Current Table"),
    blog=("thermal-overload-relay-explained", "Thermal overload relay explained"))

SCENE = r"""
var th=0,mt=0,st=0,hold=0,key='',hist=[],TH=1.3225;
function tau(){return P.cl/Math.log(51.84/(51.84-TH));}
function tcold(k){return k*k>TH?tau()*Math.log(k*k/(k*k-TH)):Infinity;}
function thot(k){return k*k>TH?tau()*Math.log(Math.max(1e-9,(k*k-1))/(k*k-TH)):Infinity;}
function fm(t){return t>=120?m(t,0)+' s ('+m(t/60,1)+' min)':m(t,1)+' s';}
function upd(){var k=P.i/P.ir;o('k',m(k,2)+' × Ir');o('tc',k*k>TH?fm(tcold(k)):'no trip, below 1.15 × Ir');o('th',k<=1?'no trip, below Ir':k*k>TH?fm(thot(k)):'no trip, below 1.15 × Ir');o('t7',m(P.cl,0)+' s (class '+m(P.cl,0)+')');}
function step(dt){var k=P.i/P.ir,kk=P.ir+'|'+P.i+'|'+P.cl;if(kk!==key){key=kk;th=0;mt=0;st=0;hist=[];}
var tt=tcold(k),A=isFinite(tt)?tt/6:tau()/3,ta=tau();
if(st==0){var d=A*dt;mt+=d;th=k*k+(th-k*k)*Math.exp(-d/ta);if(th>=TH){th=TH;st=1;hold=0;}}
else if(st==1){hold+=dt;var d=ta/2*dt;th=th*Math.exp(-d/ta);if(hold>3.5){st=0;th=0;mt=0;hist=[];}}
hist.push([T,th]);while(hist.length&&T-hist[0][0]>10)hist.shift();}
function draw(){var k=P.i/P.ir,tr=st==1,f=clamp(th/TH,0,1.2),run=!tr;
L('Heating sped up about '+m(isFinite(tcold(k))?tcold(k)/6:tau()/3,0)+' times; deflection exaggerated',20,22,11,'#5b6576','left');
rc(20,40,310,250,'#f8fafc','#64748b',10);
var xs=[70,130,190],nm=['L1','L2','L3'],hot='rgb('+Math.round(120+135*Math.min(f,1))+','+Math.round(120-60*Math.min(f,1))+',60)';
for(var j=0;j<3;j++){var x=xs[j],dx=22*f;L(nm[j],x,50,11,'#1a2333','center',1);
// bimetal strip
C.strokeStyle='#64748b';C.lineWidth=6;C.beginPath();C.moveTo(x,64);C.quadraticCurveTo(x,140,x+dx,206);C.stroke();C.strokeStyle='#b45309';C.lineWidth=3;C.beginPath();C.moveTo(x+3,64);C.quadraticCurveTo(x+3,140,x+3+dx,206);C.stroke();
// heater coil
C.strokeStyle=run?hot:'#94a3b8';C.lineWidth=2;C.beginPath();for(var s=0;s<=1;s+=0.02){var y=76+s*96,xx=x+dx*Math.pow((y-64)/142,2)+9*Math.sin(s*Math.PI*14);if(s)C.lineTo(xx,y);else C.moveTo(xx,y);}C.stroke();
if(run){for(var q=0;q<3;q++){var u=((T*0.5*Math.min(k,3)+q/3+j*0.2)%1);ci(x+9*Math.sin(u*Math.PI*14)+dx*Math.pow((u*96+12)/142,2),76+u*96,2.4,'#f59e0b');}}}
// trip bar
var bx=60+22*f;rc(bx-14,212,206,14,'#cbd5e1','#475569',4);for(var j=0;j<3;j++)ln(xs[j]+22*f,206,xs[j]+22*f,212,'#475569',2);L('Trip bar',bx+92,219,11,'#1a2333','center',1);
// ambient compensation
C.strokeStyle='#0891b2';C.lineWidth=4;C.beginPath();C.moveTo(262,150);C.quadraticCurveTo(262,180,266,206);C.stroke();L('Amb.',262,140,11,'#0891b2','center',1);
// latch and contacts
var cxp=290;L('95',cxp-14,96,11,'#1a2333','center',1);L('96',cxp+14,96,11,'#1a2333','center',1);ln(cxp-14,106,cxp-14,118,'#334155',2);ln(cxp+14,106,cxp+14,118,'#334155',2);
if(tr)ln(cxp-16,128,cxp+16,138,'#dc2626',3);else ln(cxp-16,120,cxp+16,120,'#16a34a',3);
L('97',cxp-14,154,11,'#1a2333','center',1);L('98',cxp+14,154,11,'#1a2333','center',1);ln(cxp-14,164,cxp+14,164,'#94a3b8',1);if(tr)ln(cxp-16,176,cxp+16,176,'#dc2626',3);else ln(cxp-16,186,cxp+16,176,'#94a3b8',3);
// setting dial
var dx0=60,dy0=256;ci(dx0,dy0,16,'#fff','#334155',2);var a=-Math.PI*0.75+Math.PI*1.5*clamp((P.ir-1)/99,0,1);ln(dx0,dy0,dx0+12*Math.cos(a),dy0+12*Math.sin(a),'#1e63b8',3);L('Ir '+m(P.ir,1)+' A',dx0+24,dy0,11,'#1a2333','left',1);
// reset button
var rp=tr&&hold>3?4:0;rc(220,244+rp,46,24,'#1e63b8',null,6);L('Reset',243,256+rp,11,'#fff','center',1);
// status and coil
L(tr?'TRIPPED: 95 96 open, motor stopped':'Running, I = '+m(P.i,1)+' A = '+m(k,2)+' × Ir',20,306,12,tr?'#dc2626':'#15803d','left',1);
rc(20,320,70,26,tr?'#f1f5f9':'#dcfce7',tr?'#94a3b8':'#16a34a',5);L('KM coil',55,333,11,'#1a2333','center',1);L(tr?'de energised':'energised',120,333,11,tr?'#64748b':'#15803d','left',1);
// right panel: trip curve
rc(352,40,274,304,'#1a2333',null,8);L('Trip curve, class '+m(P.cl,0)+' (simplified)',364,58,12,'#e2e8f0','left',1);
var X0=400,X1=612,Y0=190,Y1=74,lx=function(v){return X0+(Math.log10(v)/1)*(X1-X0);},ly=function(t){return Y0-(Math.log10(t)/4)*(Y0-Y1);};
ln(X0,Y0,X1,Y0,'#475569',1);ln(X0,Y0,X0,Y1,'#475569',1);[1,10,100,1000,10000].forEach(function(t){L((t>=1000?(t/1000)+'k':String(t))+' s',X0-6,ly(t),11,'#94a3b8','right');ln(X0,ly(t),X1,ly(t),'#334155',1,[2,4]);});
[1,2,5].forEach(function(v){L(String(v),lx(v),Y0+12,11,'#94a3b8','center');});L('10 × Ir',X1,Y0+12,11,'#94a3b8','right');
C.strokeStyle='#fbbf24';C.lineWidth=2;C.beginPath();var fst=true;for(var v=1.17;v<=10;v*=1.02){var t=tcold(v);if(t>10000)continue;var x=lx(v),y=ly(Math.max(t,1));if(fst){C.moveTo(x,y);fst=false;}else C.lineTo(x,y);}C.stroke();
C.strokeStyle='#fb923c';C.lineWidth=1.5;C.setLineDash([4,3]);C.beginPath();fst=true;for(var v=1.17;v<=10;v*=1.02){var t=thot(v);if(t>10000||t<1)continue;var x=lx(v),y=ly(t);if(fst){C.moveTo(x,y);fst=false;}else C.lineTo(x,y);}C.stroke();C.setLineDash([]);
L('cold',lx(4.2),ly(tcold(4.2))-12,11,'#fbbf24','center',1);L('hot',lx(2.2),ly(Math.max(1,thot(2.2)))+12,11,'#fb923c','center',1);
var tk=tcold(k);if(isFinite(tk)&&k<=10&&tk<=10000){var pr=0.6+0.4*Math.sin(T*6);ci(lx(k),ly(Math.max(tk,1)),4+2*pr,'#4ade80');}
ci(lx(7.2),ly(P.cl),3,'#f87171');L('red: 7.2 × Ir trips in '+m(P.cl,0)+' s',X1,86,11,'#f87171','right');L('green: present current',X1,102,11,'#4ade80','right');
// heating history
L('Bimetal heating θ, last 10 s',364,222,11,'#cbd5e1','left',1);var hb=330,hh=86,sc=hh/1.6;ln(364,hb,612,hb,'#475569',1);ln(364,hb-TH*sc,612,hb-TH*sc,'#f87171',1,[4,4]);L('trip level 1.15²',612,hb-TH*sc-9,11,'#f87171','right');
ln(364,hb-1*sc,612,hb-1*sc,'#64748b',1,[2,4]);L('at Ir',364,hb-1*sc-8,11,'#94a3b8','left');
C.strokeStyle='#4ade80';C.lineWidth=2;C.beginPath();hist.forEach(function(h,q){var x=612-(T-h[0])/10*248,y=hb-Math.min(h[1],1.6)*sc;if(q)C.lineTo(x,y);else C.moveTo(x,y);});C.stroke();
mk(1,xs[0]-22,130);mk(2,bx-26,219);mk(3,246,176);mk(4,cxp+26,128);mk(5,31,dy0);mk(6,280,246);mk(7,102,341);}
"""
