PAGE = dict(
    slug="plc-one-shot", grp="PLC", name="PLC One Shot Instruction", kw="How a PLC One Shot Instruction Works",
    title="How a PLC One Shot Instruction Works: Animated Example",
    desc="How a PLC one shot instruction works, animated: a button held for many scans gives a pulse of exactly one scan, so an ADD runs once per press.",
    h1="How a PLC One Shot Instruction Works",
    hero="Change the PLC scan time and how long the button is held. Compare the two rungs and watch one counter add 1 per press while the other adds once every scan.",
    quick="A one shot instruction turns on its output for exactly one PLC scan when its input changes from off to on. It is used so that an action runs once per event, not once per scan while the input stays on.",
    intro=["A PLC runs its program hundreds of times per second, so a push button held for a fraction of a second is true for many scans. Any instruction that acts on every true scan, such as ADD or MOVE, will run many times for one press.",
           "The one shot, also called a rising edge or positive transition instruction, solves this. It remembers the input state from the previous scan in a memory bit and passes power only in the scan where the input has just become true.",
           "In IEC 61131 3 this is the R_TRIG function block for a rising edge and F_TRIG for a falling edge. Many PLC families also offer edge contacts or one shot instructions that work the same way."],
    sliders=[("scan", "PLC scan time", 5, 50, 10, 1, 0, "ms"), ("pw", "Button held for", 50, 1000, 300, 10, 0, "ms")],
    outs=[("n", "Scans that see the button"), ("ons", "One shot output is ON for"), ("a", "Count_A (with one shot) per press"), ("b", "Count_B (no one shot) per press")],
    legend=["Push button input contact", "One shot (rising edge) instruction with its memory bit", "ADD after the one shot: Count_A", "ADD without one shot: Count_B", "Timing chart: button, input image and one shot output", "PLC scans (one tick per scan)"],
    steps=["At the start of each scan the PLC reads the button into the input image.",
           "The one shot compares the input with its memory bit, which holds the state from the previous scan.",
           "If the input is true now and the memory bit is false, the output is true for this scan only.",
           "The memory bit is then set equal to the input, so in the next scan the output goes false even though the button is still pressed.",
           "When the button is released the memory bit clears, and the one shot is ready for the next press."],
    formula=["Q = Input AND NOT Memory, then Memory = Input", "Scans while pressed ≈ press time ÷ scan time", "One shot output width = one scan time",
             "Example: 300 ms press ÷ 10 ms scan ≈ 30 scans, so ADD without a one shot adds about 30 per press",
             "With a one shot the same ADD adds exactly 1 per press"],
    parts=[("Input contact", "The condition to detect, here a push button"), ("Memory bit", "A unique bit that stores the input state from the previous scan"),
           ("One shot instruction", "Passes power for one scan on the off to on change"), ("Following instruction", "ADD, MOVE, counter or sequence step that must run once per event"),
           ("Falling edge version", "F_TRIG style one shot that pulses when the input goes from on to off")],
    uses=[("Counting events", "Adding 1 to a total each time a product passes or a button is pressed."), ("Toggle buttons", "One button that starts and stops a motor on alternate presses."),
          ("Sequence steps", "Moving a sequencer or recipe step forward once per command."), ("Data capture", "Copying a value into a log or FIFO once at the moment of an event.")],
    pros=["Makes an action run exactly once per event", "Simple to use and understand in ladder logic", "Works for both rising and falling edges"],
    cons=["Each one shot needs its own unique memory bit; reusing one causes missed pulses", "A one shot inside a subroutine or skipped section may not see the input change", "Input changes shorter than one scan can still be missed"],
    tips=["Give every one shot its own memory bit and never write to that bit anywhere else in the program.",
          "If a counter seems to count too fast, check whether a MOVE or ADD is running every scan without a one shot.",
          "Place the one shot in a routine that runs every scan; a conditionally called routine can miss the edge.",
          "Use a high speed counter or interrupt input when pulses are shorter than the scan time."],
    faq=[("What does a one shot do in a PLC?", "It gives an output that is true for only one scan when its input goes from false to true, even if the input stays true for a long time."),
         ("What is the difference between a rising and falling edge one shot?", "A rising edge one shot pulses when the input turns on. A falling edge one shot pulses when the input turns off."),
         ("Do counter instructions need a one shot?", "Most counter instructions already count only on a false to true change of their rung. Math and move instructions run every true scan and usually need a one shot."),
         ("Why does my one shot not work?", "The usual causes are a memory bit shared with other logic or another one shot, or the instruction being placed in a routine that is not scanned every cycle.")],
    cal=[("plc-signal/plc-response-time-calculator", "PLC Response Time Calculator")],
    glo=[("plc-scan-time", "PLC Scan Time"), ("signals-plc-terms", "Signals and PLC Terms")],
    cmp=[],
    tool=[("tools/practice-tests/plc-and-signals-quiz", "PLC and Signals Quiz")],
    blog=("plc-one-shot-ons-osr-osf", "PLC one shot instructions ONS, OSR and OSF"))

SCENE = r"""
var cy=0,PER=6,ks=-1,ca=0,cb=0;
function WN(){return P.pw*3;}
function inOn(t){return t>=P.pw&&t<2*P.pw;}
function img(k){return k>=0&&inOn(k*P.scan);}
function ons(k){return img(k)&&!img(k-1);}
function upd(){var n=P.pw/P.scan;o('n','about '+m(n,0)+' scans');o('ons',m(P.scan,0)+' ms (one scan)');o('a','adds 1 (total '+ca+')');o('b','adds about '+m(n,0)+' (total '+cb+')');}
function step(dt){cy+=dt;if(cy>=PER){cy-=PER;ks=-1;}var k=Math.floor(cy/PER*WN()/P.scan);while(ks<k){ks++;if(ons(ks))ca++;if(img(ks))cb++;}upd();}
function pw(x1,y1,x2,y2,on){if(on){C.setLineDash([6,5]);C.lineDashOffset=-T*30;ln(x1,y1,x2,y2,'#16a34a',3.5,[6,5]);C.setLineDash([]);C.lineDashOffset=0;}else ln(x1,y1,x2,y2,'#475569',2);}
function ct(x,y,on){var c=on?'#16a34a':'#475569';ln(x,y-12,x,y+12,c,2.5);ln(x+12,y-12,x+12,y+12,c,2.5);}
function box(x,y,w,h,c,on){rc(x,y,w,h,on?'#f0fdf4':'#ffffff',c,8);C.lineWidth=2.5;C.strokeStyle=on?'#16a34a':c;C.stroke();}
function draw(){var t=cy/PER*WN(),k=Math.floor(t/P.scan),I=img(k),Q=ons(k);
L('Scans slowed down for viewing',20,22,11,'#5b6576','left');
ln(30,40,30,180,'#1a2333',3);ln(610,40,610,180,'#1a2333',3);
var y=72;pw(30,y,84,y,true);ct(84,y,I);L('Button',90,y-22,11,'#1a2333','center',1);pw(96,y,170,y,I);
box(170,50,100,44,'#c2410c',Q);L('R_TRIG',220,62,12,'#1a2333','center',1);rc(186,73,68,16,I?'#bbf7d0':'#e2e8f0','#94a3b8',3);L('Mem = '+(I?1:0),220,81,11,'#1a2333','center',1);
pw(270,y,340,y,Q);box(340,48,150,48,'#1e63b8',Q);L('ADD 1 to Count_A',415,62,11,'#1a2333','center',1);L('Count_A = '+ca,415,82,12,'#1e63b8','center',1);pw(490,y,610,y,Q);
y=148;pw(30,y,84,y,true);ct(84,y,I);L('Button',90,y-22,11,'#1a2333','center',1);pw(96,y,340,y,I);L('no one shot',218,y-12,11,'#5b6576','center');
box(340,124,150,48,'#1e63b8',I);L('ADD 1 to Count_B',415,138,11,'#1a2333','center',1);L('Count_B = '+cb,415,158,12,'#1e63b8','center',1);pw(490,y,610,y,I);
var x0=130,x1=620,X=function(tt){return x0+tt/WN()*(x1-x0);};
L('Button',x0-10,205,11,'#1a2333','right',1);L('Input image',x0-10,245,11,'#1a2333','right',1);L('One shot Q',x0-10,285,11,'#1a2333','right',1);L('Scans',x0-10,312,11,'#1a2333','right',1);
C.lineWidth=2.5;C.strokeStyle='#16a34a';C.beginPath();C.moveTo(X(0),214);C.lineTo(X(P.pw),214);C.lineTo(X(P.pw),196);C.lineTo(X(2*P.pw),196);C.lineTo(X(2*P.pw),214);C.lineTo(X(WN()),214);C.stroke();
var k1=Math.ceil(P.pw/P.scan),k2=Math.ceil(2*P.pw/P.scan),a1=Math.min(WN(),k1*P.scan),a2=Math.min(WN(),k2*P.scan);
C.strokeStyle='#1e63b8';C.beginPath();C.moveTo(X(0),254);C.lineTo(X(a1),254);C.lineTo(X(a1),236);C.lineTo(X(a2),236);C.lineTo(X(a2),254);C.lineTo(X(WN()),254);C.stroke();
var q2=Math.max(X(a1)+3,X(a1+P.scan));C.strokeStyle='#c2410c';C.beginPath();C.moveTo(X(0),294);C.lineTo(X(a1),294);C.lineTo(X(a1),276);C.lineTo(q2,276);C.lineTo(q2,294);C.lineTo(X(WN()),294);C.stroke();
L('one scan wide',q2+8,278,11,'#c2410c','left',1);
var ns=WN()/P.scan,pp=(x1-x0)/ns,sd=Math.max(1,Math.ceil(4/pp));for(var s=0;s<=ns;s+=sd){var xs=X(s*P.scan);ln(xs,306,xs,318,s<=k?'#1a2333':'#94a3b8',1);}
L('Scan time '+m(P.scan,0)+' ms',x1,334,11,'#5b6576','right');L('Button held '+m(P.pw,0)+' ms',x0,334,11,'#5b6576','left');
ln(X(t),188,X(t),320,'#1a2333',2);
mk(1,48,52);mk(2,156,48);mk(3,504,50);mk(4,504,126);mk(5,26,234);mk(6,26,312);}
"""
