PAGE = dict(
    slug="earth-leakage-relay", grp="Electrical", name="Earth Leakage Relay with CBCT", kw="How an Earth Leakage Relay Works",
    title="How an Earth Leakage Relay Works: CBCT Animated Diagram",
    desc="How an earth leakage relay works, animated: a CBCT around all phases and neutral senses the residual current and trips the breaker after the set time delay.",
    h1="How an Earth Leakage Relay Works",
    hero="Change the fault resistance to earth, the relay setting and the time delay. Watch the leakage current bypass the CBCT, the relay compare it with the setting and the contactor open after the delay.",
    quick="An earth leakage relay measures the residual current, the vector sum of all phase and neutral currents, using a core balance current transformer (CBCT). When some current returns through earth instead of the conductors, the sum is no longer zero, and the relay trips the breaker once it exceeds the set value for longer than the set delay.",
    intro=["In a healthy circuit every ampere that goes out on the phases comes back on the other phases or the neutral. If all these conductors pass through one ring shaped current transformer, their magnetic fields cancel and the CBCT secondary sees nothing.",
           "When insulation fails and current leaks from a live part to the earthed frame, that current returns to the source through the earth path, outside the CBCT. The balance is lost, the CBCT secondary produces a signal and the relay measures it as the residual current IΔ.",
           "An earth leakage relay with a separate CBCT is used where a standard residual current circuit breaker is not suitable, for example large feeders, motor control centres or where the trip setting and time delay must be adjusted. Its output contact drives the shunt trip of a breaker or drops out a contactor."],
    sliders=[("rf", "Fault resistance to earth", 0.2, 20, 2, 0.1, 1, "kΩ"), ("in", "Relay setting IΔn", 30, 1000, 100, 10, 0, "mA"), ("td", "Time delay", 0, 1000, 100, 20, 0, "ms")],
    outs=[("il", "Residual current IΔ = 230 V ÷ R"), ("k", "Residual current as multiple of setting"), ("st", "Relay action"), ("tt", "Time from fault to trip command")],
    legend=["Core balance CT around L1, L2, L3 and N", "Phase and neutral conductors (earth conductor stays outside)", "Earth leakage relay with setting and delay", "Contactor or breaker tripped by the relay", "Insulation fault from live part to motor frame", "Earth return path to the earthed star point"],
    steps=["All phase conductors and the neutral pass through the CBCT window; the protective earth conductor is kept outside it.",
           "In normal running the currents add to zero, so the CBCT core has no net flux and its secondary output is zero.",
           "An insulation fault lets current flow from a phase to the earthed frame and back to the source through earth, bypassing the CBCT.",
           "The unbalance induces a secondary current proportional to the residual current IΔ, which the relay compares with its setting IΔn.",
           "If IΔ stays above IΔn for longer than the set delay, the relay output operates the breaker shunt trip or drops the contactor, disconnecting the faulty circuit."],
    formula=["IΔ = IL1 + IL2 + IL3 + IN (phasor sum) = current returning through earth",
             "For a fault of resistance R from phase to earth: IΔ ≈ U0 ÷ R, with U0 = 230 V phase to earth",
             "Trip when IΔ ≥ IΔn for longer than the set time delay",
             "Example: R = 2.0 kΩ gives IΔ = 230 ÷ 2000 = 0.115 A = 115 mA",
             "With IΔn = 100 mA, IΔ = 1.15 × IΔn, so the relay trips after the 100 ms delay"],
    parts=[("Core balance CT (CBCT)", "Toroidal current transformer that carries all live conductors through its window and senses only their unbalance"), ("Relay measuring unit", "Filters and compares the CBCT signal with the IΔn setting"),
           ("Time delay setting", "Allows coordination with downstream devices and rides through short transients"), ("Output contact", "Operates the breaker shunt trip coil or interrupts the contactor coil supply"),
           ("Test and reset buttons", "Inject a test current to prove the relay and reset it after a trip")],
    uses=[("Motor feeders in MCCs", "Detects winding insulation breakdown before it becomes a full earth fault."), ("Main incomers and large feeders", "Gives adjustable, time graded earth leakage protection above the range of standard RCCBs."),
          ("Wet areas and pump houses", "Trips quickly on leakage where people may touch wet metal parts."), ("Fire risk protection", "Low settings stop sustained leakage currents that could heat insulation and start a fire.")],
    pros=["Adjustable setting and time delay for coordination", "One CBCT can be used on any feeder size it fits around", "Separates sensing from the switching device, so large breakers can be used"],
    cons=["Wrong installation, such as the earth conductor passing through the CBCT, can blind the relay", "Standing leakage from long cables or filters can cause nuisance trips at low settings", "Needs a healthy auxiliary supply and trip circuit, which should be monitored"],
    tips=["Pass every phase and the neutral through the CBCT, never the protective earth; if an armoured cable screen is earthed on the load side, route its earth lead back through the CBCT.", "Keep the conductors centred in the CBCT window so high load currents do not create a false residual signal.",
          "Measure the standing leakage of the circuit and keep it well below half of the chosen setting to avoid nuisance trips.", "Press the test button at regular intervals and check that the breaker actually opens, not just that the relay flag drops."],
    faq=[("What is the difference between an ELR and an RCCB?", "An RCCB has the sensor, relay and switching contacts in one device with a fixed setting. An ELR is a separate relay used with a CBCT and a breaker or contactor, with adjustable setting and delay."),
         ("Why must the earth conductor stay outside the CBCT?", "The fault current returns through the earth conductor. If that conductor also passes through the CBCT, its current cancels the unbalance and the relay sees no residual current."),
         ("What setting is used for protection of people?", "Additional protection against electric shock commonly uses 30 mA with no added delay. Higher settings such as 100 mA, 300 mA or more are used for equipment and fire protection."),
         ("Why use a time delay?", "A delay lets a downstream device with a lower setting clear the fault first, so only the faulty circuit is disconnected. It also prevents trips from short switching transients.")],
    cal=[("electrical/earth-fault-loop-impedance-calculator", "Earth Fault Loop Impedance Calculator"), ("electrical/ohms-law-calculator", "Ohms Law Calculator")],
    glo=[],
    cmp=[],
    blog=("earth-leakage-relay-elr-cbct", "Earth leakage relay with CBCT"))

SCENE = r"""
var st=0,tm=0,hold=0,key='';
function il(){return 230/(P.rf*1000)*1000;}
function trips(){return il()>=P.in;}
function upd(){o('il',m(il(),1)+' mA');o('k',m(il()/P.in,2)+' × IΔn');o('st',trips()?(P.td>0?'Trips after the set delay':'Trips instantly'):'No trip, below setting');o('tt',trips()?'about '+m(P.td,0)+' ms plus relay and breaker operating time':'not applicable');}
function step(dt){var kk=P.rf+'|'+P.in+'|'+P.td;if(kk!==key){key=kk;st=0;tm=0;hold=0;}
if(st==0){hold+=dt;if(hold>1.2){st=1;tm=0;hold=0;}}
else if(st==1){if(trips()){tm+=dt*200;if(tm>=P.td){st=2;hold=0;}}else tm=0;}
else{hold+=dt;if(hold>2.6){st=0;hold=0;tm=0;}}}
function draw(){var flt=st==1,trp=st==2,on=!trp,ys=[170,190,210,230],nm=['L1','L2','L3','N'],cols=['#b45309','#1a2333','#64748b','#1e63b8'];
L('Currents slowed; time delay shown 5 times slower; relay resets itself for the demo',20,22,11,'#5b6576','left');
// source
rc(30,150,70,100,'#f1f5f9','#475569',8);L('415 V',65,180,11,'#1a2333','center',1);L('supply',65,196,11,'#1a2333','center',1);
ln(65,250,65,318,'#16a34a',2.5);ln(52,318,78,318,'#16a34a',2.5);ln(56,324,74,324,'#16a34a',2);ln(60,330,70,330,'#16a34a',1.5);L('earthed star point',82,342,11,'#16a34a','left');
// conductors
for(var j=0;j<4;j++){var y=ys[j];ln(100,y,310,y,cols[j],3);ln(350,y,535,y,trp?'#cbd5e1':cols[j],3);L(nm[j],108,y-8,11,cols[j],'left',1);
if(on){for(var k=0;k<5;k++){var x=130+k*85+14*Math.sin(T*3+j*2.1);if(x>300&&x<360)continue;ci(x,y,2.6,'#f59e0b');}}}
// contactor
for(var j=0;j<4;j++){var y=ys[j];ci(310,y,2.5,'#334155');ci(350,y,2.5,'#334155');if(on)ln(310,y,350,y,'#334155',3);else ln(312,y,346,y-12,'#dc2626',3);}
rc(300,150,60,94,null,'#94a3b8',6);L(trp?'OPEN':'CLOSED',330,256,11,trp?'#dc2626':'#15803d','center',1);
// CBCT ring
C.lineWidth=9;C.strokeStyle='rgba(71,85,105,0.85)';C.beginPath();C.ellipse(200,200,18,50,0,0,Math.PI*2);C.stroke();C.lineWidth=2;C.strokeStyle='#cbd5e1';C.beginPath();C.ellipse(200,200,18,50,0,0,Math.PI*2);C.stroke();
L('CBCT',200,262,11,'#1a2333','center',1);
// secondary to relay
var sg=flt&&trips()||flt?il()/P.in:0;ln(200,150,200,90,'#7c3aed',2);ln(200,90,250,90,'#7c3aed',2);if(flt){var u=(T*1.2)%1;ci(200+(u<0.55?0:(u-0.55)/0.45*50),u<0.55?150-u/0.55*60:90,3,'#7c3aed');}
// relay box
rc(250,40,224,96,'#1a2333',null,8);L('ELR',266,56,12,'#fff','left',1);L('IΔn '+m(P.in,0)+' mA, delay '+m(P.td,0)+' ms',458,56,11,'#cbd5e1','right');
var bx=266,bw=192,by=72,mx=2;rc(bx,by,bw,12,'#334155',null,3);var f=flt||trp?clamp(il()/P.in/mx,0,1):0;rc(bx,by,bw*f,12,il()>=P.in?'#f87171':'#4ade80',null,3);ln(bx+bw/mx,by-4,bx+bw/mx,by+16,'#fbbf24',2);L('IΔn',bx+bw/mx,by+26,11,'#fbbf24','center',1);
L('IΔ '+(flt||trp?m(il(),0):'0')+' mA',bx,by+26,11,'#e2e8f0','left',1);
var tf=P.td>0?clamp(tm/P.td,0,1):(trp?1:0);if(trp)tf=1;rc(bx,by+40,bw,8,'#334155',null,3);rc(bx,by+40,bw*tf,8,'#fbbf24',null,3);L(trp?'TRIPPED':flt&&trips()?'timing':'healthy',bx+bw,by+26,11,trp?'#f87171':'#cbd5e1','right',1);
// trip line to contactor
ln(330,136,330,150,trp?'#dc2626':'#94a3b8',2,[3,3]);
// motor
ci(570,200,34,'#e2e8f0','#475569',2);L('M',570,201,16,'#1a2333','center',1);L('Motor',570,150,11,'#1a2333','center',1);
// fault path
var fc=flt?'#dc2626':'#cbd5e1';ln(570,234,570,250,fc,2);C.strokeStyle=fc;C.lineWidth=2;C.beginPath();C.moveTo(570,250);for(var i=0;i<6;i++)C.lineTo(570+(i%2?8:-8),254+i*5);C.lineTo(570,284);C.stroke();L('R = '+m(P.rf,1)+' kΩ',556,268,11,'#1a2333','right',1);
ln(570,284,570,318,fc,2);ln(65,318,570,318,fc,2);
if(flt){for(var k=0;k<8;k++){var u=(T*0.5+k/8)%1;ci(570-u*505,318,2.8,'#dc2626');}}
L(flt?'leakage returns through earth, outside the CBCT':trp?'circuit disconnected':'no fault: currents balanced in CBCT',330,304,11,flt?'#dc2626':'#5b6576','center',1);
if(flt){L('fault',582,244,11,'#dc2626','left',1);}
mk(1,226,146);mk(2,140,154);mk(3,488,52);mk(4,372,256);mk(5,596,276);mk(6,40,300);}
"""
