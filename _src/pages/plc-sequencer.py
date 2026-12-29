PAGE = dict(
    slug="plc-sequencer", grp="PLC", name="PLC Sequencer Instruction", kw="How a PLC Sequencer Instruction Works",
    title="How a PLC Sequencer Instruction Works: Animated SQO Diagram",
    desc="How a PLC sequencer instruction works, animated: a timer steps the position pointer through a file of words and the masked word drives four outputs.",
    h1="How a PLC Sequencer Instruction Works",
    hero="Set the number of steps in the sequence and the time each step lasts. Watch the timer done bit advance the pointer, see the masked word copied to the outputs and check the cycle time in the readouts.",
    quick="A sequencer output instruction holds a table of words, one word per step, and a position pointer. Each time its rung goes from false to true the pointer moves one step and the word at that step is passed through a mask to the output word.",
    intro=["Many machines repeat the same pattern of outputs in a fixed order: fill, mix, heat, drain and back to fill. Writing one rung per output per step works, but it becomes long and hard to change.",
           "The sequencer output instruction, often called SQO, replaces those rungs with a data table. Each step is one word whose bits are the output states, so changing the sequence means editing numbers, not logic.",
           "A timer or an event drives the instruction, and a mask word decides which output bits it may touch. The matching sequencer input instruction, SQI, compares field inputs with the expected pattern of the current step."],
    sliders=[("n", "Number of steps (length)", 2, 8, 4, 1, 0, ""), ("t", "Time per step (timer preset)", 1, 10, 3, 0.5, 1, "s")],
    outs=[("pos", "Current position"), ("word", "Destination word, bits 3 to 0"), ("cyc", "Time for one full sequence"), ("cph", "Sequences per hour")],
    legend=["Timer done bit that pulses the sequencer rung", "Sequencer instruction with file, mask, length and position", "Sequencer file: one word per step", "Position pointer on the active step", "Mask word: only bits set to 1 pass", "Destination output word", "Field outputs driven by the word"],
    steps=["The sequencer file is loaded with one word per step; each bit stands for one output, such as a valve, motor or heater.",
           "A repeating timer gives a short true pulse at the end of every preset time and its done bit is the condition on the sequencer rung.",
           "On each false to true transition the instruction adds one to the position and reads the word stored at that step.",
           "The word is passed through the mask: bits where the mask is 1 are copied to the destination word, bits where the mask is 0 are left untouched for other logic.",
           "After the last step the position returns to step 1, so the pattern repeats until the rung is held off or the sequencer is reset."],
    formula=["Cycle time = number of steps × time per step",
             "Destination bit = file bit when the mask bit is 1; destination bit unchanged when the mask bit is 0",
             "Next position = position + 1, and after the last step it wraps back to 1",
             "Sequences per hour = 3600 ÷ cycle time",
             "Example: 4 steps × 3 s = 12 s per sequence, which is 3600 ÷ 12 = 300 sequences per hour"],
    parts=[("Sequencer file", "Block of words in data memory; each word holds the output pattern of one step"),
           ("Position", "Integer that points to the active step; it is held in the control element of the instruction"),
           ("Length", "Number of steps in the file before the position wraps"),
           ("Mask", "Word or file that decides which destination bits the instruction may change"),
           ("Destination", "Output word, or an internal word that is mapped to outputs by later logic")],
    uses=[("Batch machines", "Fixed fill, mix, heat and drain patterns on small mixers and washers."),
          ("Traffic and signal lamps", "Repeating light patterns with a fixed time per step."),
          ("Packaging and indexing", "Steps of a cam like motion where each step sets several solenoids."),
          ("Training rigs", "Showing how a data table can replace many rungs of bit logic.")],
    pros=["One instruction replaces many rungs of output logic", "Changing the sequence means editing table values, not the program", "Mask keeps other bits of the output word free for other logic"],
    cons=["Pure time stepping does not confirm that each step really finished", "Bit patterns in a table are harder for a new technician to read than named rungs", "A wrong position after a power cut or edit can start the machine mid sequence"],
    tips=["Pair each SQO with an SQI or with feedback interlocks so the sequence only advances when the step is really done.",
          "Write the step meaning in the comments of each file word; a table of bare numbers is hard to troubleshoot at night.",
          "Reset the position to a known start step after a stop or power cycle before allowing the machine to run.",
          "Check that the trigger gives a clean single pulse; a contact that stays true will not advance the sequencer again."],
    faq=[("What is the difference between SQO and SQI?", "SQO writes the masked word of the current step to a destination. SQI reads a source word, masks it and compares it with the current step word, giving a true result when they match."),
         ("Why does the sequencer need a transition?", "The position advances only on a false to true change of the rung. A condition that stays true advances it once, so a timer done bit or a one shot is used."),
         ("What does the mask do?", "Only bits where the mask is 1 are copied to the destination. Bits where the mask is 0 keep their present state, so other logic can still use them."),
         ("What happens after the last step?", "The position returns to step 1 on the next transition and the pattern repeats. A reset instruction can force it back to the start at any time.")],
    cal=[("plc-signal/plc-timer-preset-calculator", "PLC Timer Preset Calculator"), ("plc-signal/plc-response-time-calculator", "PLC Response Time Calculator")],
    glo=[("plc-scan-time", "PLC Scan Time")],
    cmp=[],
    tool=[("tools/practice-tests/plc-and-signals-quiz", "PLC and Signals Quiz")],
    blog=("plc-sequencer-instruction-sqo-sqi", "PLC sequencer instruction SQO and SQI explained"))

SCENE = r"""
var F=[[1,0,0,0],[1,1,0,0],[0,1,1,0],[0,0,0,1],[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]],MK=[1,1,1,1],NM=['Fill valve','Mixer','Heater','Drain valve'],pos=1,el=0,dn=0,dst=F[0].slice();
function upd(){if(pos>P.n){pos=1;dst=F[0].slice();}o('pos','Step '+pos+' of '+P.n);o('word',dst.join(' '));var c=P.n*P.t;o('cyc',m(c,1)+' s');o('cph',m(3600/c,0));}
function step(dt){el+=dt;if(dn>0)dn-=dt;if(el>=P.t){el=0;dn=0.35;pos=pos>=P.n?1:pos+1;for(var b=0;b<4;b++)if(MK[b])dst[b]=F[pos-1][b];upd();}}
function cell(x,y,v,hi){rc(x,y,22,18,v?(hi?'#22c55e':'#bbf7d0'):'#f1f5f9','#94a3b8',3);L(String(v),x+11,y+10,11,'#1a2333','center',1);}
function draw(){var on=dn>0;
L('Timer runs in real time; outputs are bits 3 to 0 of one word',30,22,11,'#5b6576','left');
ln(20,40,20,110,'#334155',3);ln(20,75,60,75,on?'#22c55e':'#334155',2.5);ln(60,63,60,87,on?'#16a34a':'#334155',2.5);ln(72,63,72,87,on?'#16a34a':'#334155',2.5);L('Timer DN',66,52,11,'#1a2333','center',1);ln(72,75,120,75,on?'#22c55e':'#334155',2.5);
rc(120,42,190,68,'#ffffff','#475569',6);L('SQO  Sequencer Output',215,54,11,'#1a2333','center',1);L('File  #SEQ[0]',130,72,11,'#334155','left');L('Mask  1111',130,88,11,'#334155','left');L('Length '+P.n,225,72,11,'#334155','left');L('Position '+pos,225,88,11,'#d9622b','left',1);L('Dest  OUT word',130,102,10,'#5b6576','left');
var bx=340,bw=270;L('Step timer: '+m(el,1)+' of '+m(P.t,1)+' s',bx,52,11,'#5b6576','left');rc(bx,62,bw,16,'#e2e8f0','#cbd5e1',4);rc(bx,62,bw*clamp(el/P.t,0,1),16,'#1e63b8',null,4);ci(bx+bw+12,70,6,on?'#22c55e':'#cbd5e1','#94a3b8');
var tx=70,ty=150;L('Sequencer file',tx,132,12,'#1a2333','left',1);['3','2','1','0'].forEach(function(h,i){L('b'+h,tx+60+i*26+11,ty-6,10,'#5b6576','center');});
for(var s=0;s<8;s++){var y=ty+s*23,act=s<P.n,cur=s+1==pos;if(cur)rc(tx-6,y-2,176,22,'#fff1e9','#d9622b',4);L('Step '+(s+1),tx,y+9,11,act?'#1a2333':'#cbd5e1','left',cur);for(var b=0;b<4;b++){if(act)cell(tx+60+b*26,y,F[s][b],cur);else{rc(tx+60+b*26,y,22,18,'#f8fafc','#e2e8f0',3);}}}
var py=ty+(pos-1)*23+9;ar(tx-40,py,tx-10,py,'#d9622b',2.5);
L('Mask',300,170,11,'#1a2333','left',1);for(var b=0;b<4;b++)cell(340+b*26,161,MK[b],false);
L('Dest',300,214,11,'#1a2333','left',1);for(var b=0;b<4;b++)cell(340+b*26,205,dst[b],dst[b]);
var fl=on?((0.35-dn)/0.35):1;ar(246,py,246+(330-246)*fl,py+(214-py)*fl,on?'#d9622b':'#cbd5e1',2);
ln(446,214,470,214,'#334155',2);ln(470,150,470,294,'#334155',2);
for(var b=0;b<4;b++){var oy=150+b*48,lit=dst[b];ln(470,oy,500,oy,lit?'#22c55e':'#94a3b8',2);ci(512,oy,11,lit?'#fde047':'#e2e8f0','#475569',2);if(lit){var a=T*4+b;ln(512+15*Math.cos(a),oy+15*Math.sin(a),512+20*Math.cos(a),oy+20*Math.sin(a),'#f59e0b',2);ln(512-15*Math.cos(a),oy-15*Math.sin(a),512-20*Math.cos(a),oy-20*Math.sin(a),'#f59e0b',2);}L('b'+(3-b)+' '+NM[b],530,oy,11,'#1a2333','left',1);}
mk(1,92,95);mk(2,320,44);mk(3,tx+184,132);mk(4,tx-52,py);mk(5,456,170);mk(6,456,236);mk(7,512,324);}
"""
