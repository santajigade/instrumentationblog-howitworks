PAGE = dict(
    slug="dcs-io-card", grp="DCS", name="DCS IO Card and Marshalling", kw="How DCS IO Cards and Marshalling Work",
    title="How DCS IO Cards and Marshalling Work: Animated Diagram",
    desc="How DCS IO cards and marshalling work, animated: field signals travel via junction box, trunk cable and marshalling cabinet to the IO cards in the rack.",
    h1="How DCS IO Cards and Marshalling Work",
    hero="Set the number of analog input points, the installed spare and the channels per card. Watch the signals travel from the field to the IO cards and see how many cards the rack needs.",
    quick="Field instruments are wired to junction boxes, multipair trunk cables carry the signals to a marshalling cabinet, and cross wiring there connects each signal to the right channel of an IO card. The IO card converts the signal, for example 4 to 20 mA, into a value the DCS controller uses.",
    intro=["A large plant has thousands of field signals, and each one must reach a channel on a DCS IO card. Running a separate cable from every transmitter to the control room would be slow and expensive, so the signals are grouped step by step.",
           "Instruments in one area are wired to a field junction box, and a multipair trunk cable carries their signals to the control room. There the marshalling cabinet sorts them: cross wiring links each field terminal to the channel of the right card type.",
           "IO cards are grouped by signal type: analog input, analog output, digital input and digital output. The number of cards follows from the IO count, the spare allowance and the channels per card."],
    sliders=[("n", "Analog input points", 8, 400, 120, 1, 0, ""), ("sp", "Installed spare", 0, 30, 20, 5, 0, "%"), ("ch", "Channels per AI card", 8, 32, 16, 8, 0, "")],
    outs=[("req", "Channels needed with spare"), ("cards", "AI cards in the rack"), ("inst", "Channels installed"), ("free", "Free channels after the live points")],
    legend=["Field transmitters (4 to 20 mA)", "Field junction box", "Multipair trunk cable", "Marshalling cabinet with cross wiring", "System cable to the IO card", "AI cards in the DCS rack"],
    steps=["Each transmitter is wired with a twisted pair to a terminal in the nearest field junction box.",
           "A multipair trunk cable carries the signals of the whole junction box to the control room.",
           "In the marshalling cabinet the trunk cable lands on field side terminals, and cross wiring connects each pair to its system side terminal.",
           "A prefabricated system cable takes the signals from the system side terminals to the IO card termination unit.",
           "The IO card converts each signal to a digital value and passes it on the IO bus to the controller."],
    formula=["Channels needed = IO points × (1 + spare %), rounded up",
             "Cards = channels needed ÷ channels per card, rounded up",
             "Channels installed = cards × channels per card",
             "Free channels = channels installed − IO points",
             "Example: 120 × 1.20 = 144 channels; 144 ÷ 16 = 9 cards; 9 × 16 = 144 installed; 144 − 120 = 24 free"],
    parts=[("Field junction box", "Weatherproof box with terminals that gathers signals from one plant area"),
           ("Multipair trunk cable", "Individually and overall screened pairs that carry many signals to the control room"),
           ("Marshalling cabinet", "Field side and system side terminals with cross wiring, fuses, isolators or relays where needed"),
           ("System cable and termination unit", "Prefabricated cable that connects the marshalling to the IO card"),
           ("IO card", "AI, AO, DI or DO module that converts field signals for the controller")],
    uses=[("Grassroots projects", "Sizing IO racks and marshalling cabinets from the IO list."),
          ("Plant expansions", "Using installed spares for new instruments without new cables."),
          ("Loop checking", "Tracing a signal from the transmitter to the DCS channel during commissioning."),
          ("Fault finding", "Isolating a fault to the field, the trunk cable, the marshalling or the card.")],
    pros=["Trunk cables cut the number of long cable runs to the control room", "Cross wiring lets field cables be laid before the IO assignment is final", "Installed spares make later additions quick"],
    cons=["Every terminal pair is a possible loose connection or wrong cross wire", "Marshalling cabinets need floor space in the control room", "Late IO changes mean rework of cross wiring and loop drawings"],
    tips=["Check the loop drawing tag number on both ends of every cross wire before energising.",
          "Keep the cable screen earthed at one point only, normally the control room end, to avoid ground loops.",
          "Spread the signals of redundant transmitters over different IO cards so one card failure does not take both.",
          "Label spare channels clearly in the IO list so they can be found quickly during an expansion."],
    faq=[("What is marshalling in a DCS?", "Marshalling is the sorting of field signals in a cabinet, where cross wiring links each trunk cable pair to the correct IO card channel."),
         ("Why add spare IO channels?", "Plants grow and instruments are added. Installed spare channels let new signals be connected without buying and fitting new cards."),
         ("What is the difference between field side and system side terminals?", "Field side terminals receive the trunk cables from the plant. System side terminals connect to the system cables going to the IO cards."),
         ("Can marshalling be avoided?", "Yes. Some modern systems use configurable IO channels or remote IO in the field, which reduces or removes cross wiring.")],
    cal=[("plc-signal/plc-io-count-calculator", "PLC IO Count Calculator"), ("plc-signal/analog-scaling-calculator", "Analog Scaling Calculator")],
    glo=[("marshalling-cabinet", "Marshalling Cabinet"), ("signal-isolator", "Signal Isolator"), ("interposing-relay", "Interposing Relay")],
    cmp=[("zener-barrier-vs-galvanic-isolator", "Zener Barrier vs Galvanic Isolator")],
    tool=[("downloads/excel-calculators/plc-io-count-excel", "PLC IO Count Excel")],
    blog=("dcs-io-card-types-explained", "DCS IO card types explained"))

SCENE = r"""
var sig=[];
function req(){return Math.ceil(P.n*(1+P.sp/100)-1e-9);}
function cards(){return Math.ceil(req()/P.ch-1e-9);}
function upd(){var c=cards();o('req',m(req(),0));o('cards',m(c,0)+' cards of '+m(P.ch,0));o('inst',m(c*P.ch,0));o('free',m(c*P.ch-P.n,0));}
var path=[[60,0],[150,0],[150,1],[300,1],[300,2],[380,2],[380,3],[470,3]];
function step(dt){if(Math.random()<dt*6)sig.push({t:0,i:Math.floor(Math.random()*4)});for(var k=0;k<sig.length;k++)sig[k].t+=dt*0.28;sig=sig.filter(function(s){return s.t<1;});}
function pos(s){var ys=[70,110,150,190],y0=ys[s.i],t=s.t,yk=70+s.i*40,u;
if(t<0.2)return[60+90*t/0.2,y0];if(t<0.5){u=(t-0.2)/0.3;return[150+150*u,y0+(130-y0)*Math.min(1,u*3)];}
if(t<0.7){u=(t-0.5)/0.2;return[300+80*u,130+(yk-130)*u];}u=(t-0.7)/0.3;return[380+90*u,yk+(130-yk)*Math.min(1,u*3)];}
function draw(){L('Four channels shown; signals slowed down',20,22,11,'#5b6576','left');
var ys=[70,110,150,190];ys.forEach(function(y,i){ci(36,y,12,'#e2e8f0','#475569',2);L('TT',36,y,11,'#1a2333','center',1);ln(48,y,140,y,'#94a3b8',2);});
rc(140,56,40,148,'#fef3c7','#a8620a',5);L('JB',160,46,11,'#1a2333','center',1);
C.strokeStyle='#334155';C.lineWidth=8;C.beginPath();C.moveTo(180,130);C.lineTo(290,130);C.stroke();L('Trunk cable',235,120,11,'#334155','center',1);
rc(290,40,100,180,'#f1f5f9','#475569',6);L('Marshalling',340,32,11,'#1a2333','center',1);
for(var i=0;i<4;i++){rc(298,112+i*8,14,6,'#64748b');rc(368,64+i*40,14,12,'#64748b');C.strokeStyle=['#ef4444','#22c55e','#1e63b8','#a855f7'][i];C.lineWidth=2;C.beginPath();C.moveTo(312,115+i*8);C.bezierCurveTo(340,115+i*8,340,70+i*40,368,70+i*40);C.stroke();}
C.strokeStyle='#334155';C.lineWidth=6;C.beginPath();C.moveTo(400,130);C.lineTo(470,130);C.stroke();L('System cable',435,116,11,'#334155','center',1);ln(390,190,400,130,'#334155',1);ln(390,70,400,130,'#334155',1);
for(var k=0;k<sig.length;k++){var p=pos(sig[k]);ci(p[0],p[1],4,['#ef4444','#22c55e','#1e63b8','#a855f7'][sig[k].i]);}
var c=cards(),cols=Math.min(c,12),rows=Math.ceil(c/12),cw=Math.min(12,130/Math.max(cols,1)),rx=480,ry=56;
rc(rx-8,ry-16,150,180,'#1a2333',null,8);L('DCS rack',rx+67,ry-4,11,'#fff','center',1);
var shown=Math.min(c,24),rw=Math.min(cw,10);for(var j=0;j<shown;j++){var col=j%12,row=Math.floor(j/12),x=rx+col*11,y=ry+8+row*52;rc(x,y,9,46,'#334155','#64748b',2);var bl=((Math.floor(T*5)+j)%4)==0;ci(x+4.5,y+8,2.5,bl?'#22c55e':'#14532d');}
L(m(c,0)+' AI cards'+(c>24?' (24 drawn)':''),rx+67,ry+144,11,'#fde68a','center',1);
var fill=P.n/(c*P.ch);rc(60,262,520,22,'#e2e8f0');rc(60,262,520*fill,22,'#1e63b8');rc(60+520*fill,262,520*(req()/(c*P.ch)-fill),22,'#93c5fd');
L('Live points '+m(P.n,0),66,273,11,'#fff','left',1);L('Installed channels '+m(c*P.ch,0),580,300,11,'#1a2333','right',1);L('dark: live, light: planned spare, grey: rounding up',60,300,11,'#5b6576','left');
L(m(P.n,0)+' × '+m(1+P.sp/100,2)+' = '+m(req(),0)+' channels ÷ '+m(P.ch,0)+' per card → '+m(c,0)+' cards',60,330,12,'#1a2333','left',1);
mk(1,18,52);mk(2,192,52);mk(3,235,148);mk(4,402,40);mk(5,435,154);mk(6,622,56);}
"""
