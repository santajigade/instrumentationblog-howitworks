PAGE = dict(
    slug="plc-high-speed-counter", grp="PLC", name="PLC High Speed Counter with Encoder", kw="How a PLC High Speed Counter Works",
    title="How a PLC High Speed Counter Works: Encoder Animation",
    desc="How a PLC high speed counter works, animated: encoder A and B pulses are counted in hardware while the program reads the total once per scan.",
    h1="How a PLC High Speed Counter Works",
    hero="Set the shaft speed, the encoder pulses per revolution and the PLC scan time. Watch the counter register climb in hardware while the program only reads it once per scan.",
    quick="A PLC high speed counter is a hardware counter on the input module or CPU that counts every pulse as it arrives, independent of the scan. The program reads the accumulated count once per scan, so no pulse is lost even when the pulses are far faster than the scan.",
    intro=["A normal PLC input is read once per scan, so it can only follow pulses that stay high and low for longer than one scan. An encoder on a motor shaft can easily give thousands of pulses per second, far too fast for that.",
           "A high speed counter, often called HSC, solves this by counting in dedicated hardware. The count keeps running between scans, and the program simply reads the total and acts on it.",
           "With a two channel encoder the counter also sees direction from the phase between channel A and channel B. It can count up and down and give position, speed or length."],
    sliders=[("rpm", "Shaft speed", 10, 3000, 600, 10, 0, "rpm"), ("ppr", "Encoder pulses per revolution", 100, 2000, 500, 100, 0, "PPR"), ("scan", "PLC scan time", 5, 50, 10, 1, 0, "ms")],
    outs=[("f", "Pulse frequency on channel A"), ("ps", "Pulses counted during one scan"), ("std", "Highest frequency a normal input can follow"), ("x4", "Counts per revolution with ×4 decoding")],
    legend=["Encoder disc on the shaft", "Light source and receivers for A and B", "Channel A and B pulses, 90° apart", "High speed counter register in hardware", "PLC scan", "Count read by the program each scan"],
    steps=["The slotted disc of the incremental encoder turns with the shaft and interrupts a light beam, so each slot gives one pulse per channel.",
           "Channel B is shifted 90° from channel A; whichever channel leads tells the direction of rotation.",
           "The high speed counter input decodes A and B in hardware and adds or subtracts one count on each pulse or edge, without waiting for the scan.",
           "Once per scan the program reads the counter value, for example to work out position or the change since the last scan.",
           "Preset and compare functions in the counter can switch an output in hardware the moment the count reaches a target."],
    formula=["f = (RPM ÷ 60) × PPR", "Pulses per scan = f × scan time",
             "Normal input limit ≈ 1 ÷ (2 × scan time), before any input filter",
             "Counts per revolution = PPR for ×1, 2 × PPR for ×2, 4 × PPR for ×4 decoding",
             "Example: 600 rpm and 500 PPR give 10 rev/s × 500 = 5000 Hz; with a 10 ms scan the counter adds 50 pulses per scan, while a normal input could follow only about 50 Hz"],
    parts=[("Incremental encoder", "Slotted disc with optical or magnetic sensing that gives A, B and often a once per turn Z pulse"),
           ("Output driver", "Push pull or open collector at 24 V, or differential line driver at 5 V; it must match the counter input"),
           ("Counter input", "Fast input with short filter time and a quadrature decoder"),
           ("Counter register", "Holds the running count, with preset, reset and compare values"),
           ("Program", "Reads the count every scan to calculate position, speed or length")],
    uses=[("Cut to length", "Counts encoder pulses on a measuring wheel and cuts the material at a set length."),
          ("Motor speed", "Converts counts per time into rpm for display or for a speed loop."),
          ("Positioning", "Tracks the position of a table or hoist and stops it at a target count."),
          ("Flow totalising", "Counts pulses from a flow meter pulse output faster than a normal input could.")],
    pros=["No missed pulses, whatever the scan time", "Direction and position from a simple A and B encoder", "Hardware compare can switch outputs faster than the scan"],
    cons=["Limited number of counter channels on each CPU or module", "Encoder signal type and voltage must match the input", "Incremental count is lost at power off unless a homing or reference routine is used"],
    tips=["Use shielded twisted pair cable and earth the screen at one end to stop noise counting as pulses.",
          "Check the counter input maximum frequency against f = RPM ÷ 60 × PPR at the highest speed, with margin.",
          "If the count runs the wrong way, swap A and B or change the direction setting rather than rewiring the motor.",
          "Set the input filter of the counter channel short enough for the pulse rate, but no shorter than needed for noise."],
    faq=[("Why can a normal input not count encoder pulses?", "A normal input is read once per scan. If several pulses happen between two reads, the program sees at most one change and loses the rest."),
         ("What is ×4 quadrature counting?", "The counter counts every rising and falling edge of both A and B. That gives four counts per encoder pulse and four times the resolution."),
         ("What is the Z or index pulse?", "It is one pulse per revolution, used to reset or reference the count at a known shaft position."),
         ("How is speed worked out from an HSC?", "Read the count at fixed intervals and divide the change by the interval and by the counts per revolution, then multiply by 60 for rpm.")],
    cal=[("plc-signal/encoder-rpm-calculator", "Encoder RPM Calculator"), ("instrumentation-signal/pulse-output-scaling-calculator", "Pulse Output Scaling Calculator"), ("plc-signal/plc-response-time-calculator", "PLC Response Time Calculator")],
    glo=[("encoder", "Encoder"), ("pulse-output", "Pulse Output"), ("plc-scan-time", "PLC Scan Time")],
    cmp=[],
    tool=[("tools/practice-tests/plc-and-signals-quiz", "PLC and Signals Quiz")],
    blog=("plc-high-speed-counter-encoder", "PLC high speed counter with encoder"))

SCENE = r"""
var SL=50,ang=0,cnt=0,ph=0,rdv=0,prev=0,dlt=0,wo=0,blink=0;
function calc(){var f=P.rpm/60*P.ppr;return{f:f,ps:f*P.scan/1000,lim:1000/(2*P.scan)};}
function upd(){var c=calc();o('f',c.f>=1000?m(c.f/1000,2)+' kHz':m(c.f,0)+' Hz');o('ps',m(c.ps,1)+' pulses');o('std','about '+m(c.lim,0)+' Hz, '+(c.f>c.lim?'too slow: use the HSC':'enough here'));o('x4',m(4*P.ppr,0));}
function step(dt){var c=calc(),sdt=dt/SL;ang+=P.rpm/60*2*Math.PI*sdt;var a0=cnt;cnt+=c.f*sdt;if(Math.floor(cnt)>Math.floor(a0))blink=0.08;blink-=dt;wo+=dt*(20+P.rpm/15);
var vt=P.scan/1000*SL;ph+=dt/vt;if(ph>=1){ph-=1;dlt=Math.floor(cnt)-prev;prev=Math.floor(cnt);rdv=prev;}}
function draw(){var c=calc(),cx=95,cy=140,r=58;
L('Everything shown 50 times slower; disc slots and pulses not to scale',20,22,11,'#5b6576','left');
ci(cx,cy,r,'#e2e8f0','#475569',2);for(var k=0;k<24;k++){var a=ang+k*Math.PI/12;C.save();C.translate(cx,cy);C.rotate(a);rc(r-16,-3,12,6,'#1a2333');C.restore();}ci(cx,cy,10,'#64748b','#1a2333',2);
L('Encoder',cx,cy+r+16,12,'#1a2333','center',1);
rc(cx+r-24,cy-40,20,12,'#fde047','#a8620a',3);rc(cx+r-24,cy+28,20,12,'#334155',null,3);ln(cx+r-14,cy-28,cx+r-14,cy+28,'rgba(234,179,8,.6)',2,[3,3]);
var ax=200,aw=200;L('A',ax-6,90,12,'#1e63b8','right',1);L('B',ax-6,128,12,'#1d7a46','right',1);
function wf(y,col,sh){C.strokeStyle=col;C.lineWidth=2;C.beginPath();for(var x=ax;x<=ax+aw;x+=1){var u=((x-ax+wo+sh)%40+40)%40,hi=u<20;var yy=hi?y-10:y+8;if(x==ax)C.moveTo(x,yy);else C.lineTo(x,yy);}C.stroke();}
rc(ax,70,aw,74,'#f8fafc','#cbd5e1');wf(90,'#1e63b8',0);wf(128,'#1d7a46',10);L('A leads B: counting up',ax+aw/2,160,11,'#5b6576','center');
ln(cx+r-4,cy-34,ax,90,'#94a3b8',1.5);ln(cx+r-4,cy+34,ax,128,'#94a3b8',1.5);
var hx=440,hy=56;rc(hx,hy,180,100,'#1a2333',null,10);L('High speed counter',hx+90,hy+16,12,'#fff','center',1);
rc(hx+16,hy+32,148,34,'#0f172a','#4ade80',6);L(String(Math.floor(cnt)),hx+90,hy+50,18,'#4ade80','center',1);
ci(hx+30,hy+82,6,blink>0?'#4ade80':'#334155');L('counts every pulse',hx+44,hy+82,11,'#cbd5e1','left');
ar(ax+aw,108,hx,108,'#94a3b8',2);
var bx=200,bw=420,by=226;L('PLC scan: the program reads the counter once per scan',bx,by-14,11,'#5b6576','left',1);
var seg=[[0,0.15,'Read','#1e63b8'],[0.15,0.8,'Execute','#6b3fb0'],[0.8,1,'Write','#1d7a46']];seg.forEach(function(s){rc(bx+bw*s[0],by,bw*(s[1]-s[0]),24,s[3]);L(s[2],bx+bw*(s[0]+s[1])/2,by+12,11,'#fff','center',1);});
ar(bx+bw*ph,by+42,bx+bw*ph,by+28,'#1a2333',2);
ln(hx+150,hy+100,hx+150,by,'#94a3b8',1.2,[4,4]);
rc(bx,282,200,50,'#eff6ff','#1e63b8',8);L('Value read: '+rdv,bx+100,298,12,'#1a2333','center',1);L('Change since last scan: '+dlt,bx+100,318,11,'#1e63b8','center',1);
var bad=c.f>c.lim;rc(20,250,160,82,bad?'#fef2f2':'#f0fdf4',bad?'#ef4444':'#1d7a46',8);L('Normal input',100,266,12,'#1a2333','center',1);L('follows only up to',100,284,11,'#5b6576','center');L('about '+m(c.lim,0)+' Hz',100,302,12,bad?'#ef4444':'#1d7a46','center',1);L(bad?'pulses would be lost':'pulses are slow enough',100,320,11,bad?'#ef4444':'#1d7a46','center');
mk(1,cx-r-2,cy-r+6);mk(2,cx+r+8,cy-64);mk(3,ax+aw/2,62);mk(4,hx+168,hy-4);mk(5,bx-14,by+12);mk(6,bx+214,307);}
"""
