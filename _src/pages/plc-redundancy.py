PAGE = dict(
    slug="plc-redundancy", grp="PLC", name="PLC Hot Standby Redundancy", kw="How PLC Hot Standby Redundancy Works",
    title="How PLC Hot Standby Redundancy Works: Animated Diagram",
    desc="How PLC hot standby redundancy works, animated: two CPUs sync data every scan, the standby takes over on a lost heartbeat and outputs hold steady.",
    h1="How PLC Hot Standby Redundancy Works",
    hero="Change the program scan time, the amount of data synchronised every scan and the heartbeat timeout. Watch the sync time stretch the scan and see how long the outputs hold when the primary CPU fails.",
    quick="A hot standby PLC uses two identical CPUs. The primary runs the program and controls the IO, while the standby receives the primary's data every scan over a sync link; if the heartbeat from the primary stops, the standby takes control from the last synchronised state.",
    intro=["A single PLC CPU is a single point of failure for every machine or process it runs. Hot standby redundancy adds a second CPU that is ready to take over within a fraction of a second, so the plant keeps running through a CPU, power supply or rack fault.",
           "The two CPUs run the same program, but only the primary drives the IO. At the end of each scan the primary sends the changed data, such as timers, counters and PID values, to the standby over a dedicated sync link, usually fibre.",
           "Redundancy is not free. The sync transfer adds time to every scan, and the outputs hold their last value for the detection time before the standby takes over, so both must fit the process."],
    sliders=[("prog", "Program scan time", 5, 100, 20, 1, 0, "ms"), ("kb", "Data synchronised per scan", 4, 256, 64, 4, 0, "kB"), ("hb", "Heartbeat timeout", 20, 500, 100, 10, 0, "ms")],
    outs=[("sync", "Sync time on a 100 Mbit/s link"), ("scan", "Total scan with redundancy"), ("inc", "Scan time increase"), ("hold", "Longest output hold at switchover")],
    legend=["Primary CPU running the program", "Standby CPU tracking the primary", "Redundancy sync link (fibre)", "Remote IO network shared by both CPUs", "Field output (pump) held during switchover", "Scan bar: program plus sync"],
    steps=["Both CPUs start with the same program; one becomes primary and the other standby.",
           "The primary reads inputs, executes the program and writes outputs, exactly as a single PLC does.",
           "At the end of each scan it sends the changed data to the standby over the sync link, and the standby confirms it.",
           "The CPUs exchange a heartbeat; if the standby misses it for longer than the timeout, it declares the primary failed.",
           "The standby becomes primary, continues from the last synchronised scan and takes control of the remote IO, while the outputs hold their last values."],
    formula=["Total scan = program scan + sync time",
             "Sync time = data (bytes) × 8 ÷ link speed (bit/s), ignoring protocol overhead",
             "Longest output hold ≈ heartbeat timeout + one total scan",
             "Scan increase = sync time ÷ program scan × 100 %",
             "Example: 64 kB = 65,536 bytes; 65,536 × 8 ÷ 100,000,000 = 5.24 ms; total scan 20 + 5.24 = 25.24 ms (26.2 % longer); hold ≈ 100 + 25.24 = 125.2 ms"],
    parts=[("Two identical CPUs", "Same model, firmware and program; one primary, one standby"),
           ("Sync link", "Dedicated fibre or copper link that carries data and the heartbeat between CPUs"),
           ("Remote IO network", "IO drops reachable by both CPUs, so the new primary can take over the outputs"),
           ("Redundant power supplies", "Separate supplies so one supply fault does not stop both CPUs"),
           ("Redundancy status bits", "Diagnostics that tell the HMI which CPU is primary and whether the standby is synchronised")],
    uses=[("Water and wastewater", "Pumping stations and treatment plants that must run around the clock."),
          ("Power plant auxiliaries", "Coal handling, ash handling and water systems with long run times."),
          ("Oil and gas utilities", "Compressor and tank farm control where a CPU stop means lost production."),
          ("Building and tunnel systems", "Ventilation and fire related control that must stay available.")],
    pros=["Keeps the process running through a CPU or rack failure", "CPU can be replaced or firmware updated with the process online, if the system supports it", "Switchover is automatic and needs no operator action"],
    cons=["Sync time adds to every scan and slows fast logic", "Common cause faults such as a bad program download hit both CPUs", "Costs roughly double for the CPU section, plus remote IO and fibre"],
    tips=["Check the redundancy status on the HMI daily; a standby that is not synchronised gives no protection.",
          "Keep the sync data small by avoiding huge unused data blocks, because every byte is copied every scan.",
          "Test a switchover during commissioning by pulling the primary CPU power and recording the output behaviour.",
          "Route the two sync fibres along different paths so one cable tray fire does not cut both."],
    faq=[("What is the difference between hot and cold standby?", "In hot standby the second CPU is running and synchronised, so it takes over in milliseconds. In cold standby it is powered off or not synchronised and must be started and loaded before it can take over."),
         ("Do outputs drop during a switchover?", "No, in a well designed system the IO modules hold their last values until the new primary writes to them. The hold lasts roughly the heartbeat timeout plus one scan."),
         ("Does redundancy protect against a programming mistake?", "No. Both CPUs run the same program, so a logic error or a bad download affects both at once."),
         ("Why does the scan time increase with redundancy?", "The primary must copy its changed data to the standby every scan and wait for the transfer, which adds the sync time to the program scan.")],
    cal=[("plc-signal/plc-response-time-calculator", "PLC Response Time Calculator"), ("safety/availability-calculator", "Availability Calculator"), ("plc-signal/plc-io-count-calculator", "PLC IO Count Calculator")],
    glo=[("plc-redundancy", "PLC Redundancy"), ("plc-scan-time", "PLC Scan Time")],
    cmp=[],
    tool=[("tools/practice-tests/plc-and-signals-quiz", "PLC and Signals Quiz")],
    blog=("plc-redundancy-hot-standby", "PLC redundancy and hot standby"))

SCENE = r"""
var A=0,failT=6,dead=-1,dt0=0,pk=[],ph=0,hold=0,swCount=0,hbx=0;
function sy(){return P.kb*1024*8/1e8*1000;}
function sc(){return P.prog+sy();}
function upd(){o('sync',m(sy(),2)+' ms');o('scan',m(sc(),2)+' ms');o('inc',m(sy()/P.prog*100,1)+' %');o('hold','about '+m(P.hb+sc(),1)+' ms');}
function step(dt){ph=(ph+dt/1.6)%1;failT-=dt;
if(dead<0&&failT<=0){dead=0;hold=0;}
if(dead>=0){dead+=dt;hold+=dt;if(dead>=1.2&&dead-dt<1.2){A=1-A;swCount++;}if(dead>=4){dead=-1;failT=6+Math.random()*2;}}
if(dead<0||dead>=1.2){if(Math.random()<dt*3*(0.3+P.kb/128))pk.push(0);}
for(var i=0;i<pk.length;i++)pk[i]+=dt*0.9;pk=pk.filter(function(p){return p<1;});hbx=(hbx+dt*2)%1;}
function cpu(x,y,role,st){var c=st=='fail'?'#fee2e2':role=='Primary'?'#dcfce7':'#dbeafe',b=st=='fail'?'#dc2626':role=='Primary'?'#16a34a':'#1e63b8';
rc(x,y,150,100,c,b,10);C.lineWidth=2.5;C.strokeStyle=b;C.stroke();L('CPU '+(x<300?'A':'B'),x+75,y+20,13,'#1a2333','center',1);
L(st=='fail'?'FAILED':role,x+75,y+42,12,b,'center',1);for(var k=0;k<4;k++){var on=st!='fail'&&((Math.floor(T*4)+k)%3==0);ci(x+30+k*30,y+72,6,on?b:'#cbd5e1');}}
function draw(){var pri=A,failing=dead>=0&&dead<1.2;
var rA=pri==0?'Primary':'Standby',rB=pri==1?'Primary':'Standby',sA=(failing&&pri==0)?'fail':'',sB=(failing&&pri==1)?'fail':'';
if(dead>=1.2){if(pri==1)sA='fail';else sB='fail';rA=pri==0?'Primary':'Repair';rB=pri==1?'Primary':'Repair';}
L('Timing slowed down; failures injected for the demo',20,22,11,'#5b6576','left');
cpu(60,50,rA,sA);cpu(430,50,rB,sB);
ln(210,90,430,90,'#f59e0b',3);L('Sync link (fibre)',320,78,11,'#a8620a','center',1);
var fromX=pri==0?210:430,toX=pri==0?430:210;
for(var i=0;i<pk.length;i++){var x=fromX+(toX-fromX)*pk[i];rc(x-6,84,12,12,'#f59e0b');}
var hbOk=!failing;ln(210,112,430,112,hbOk?'#94a3b8':'#fca5a5',1.5,[4,4]);if(hbOk){var hx=210+220*hbx;ci(pri==0?hx:640-hx,112,4,'#ef4444');}
L(hbOk?'heartbeat':'heartbeat lost '+m(Math.min(dead/1.2,1)*P.hb,0)+' ms',320,128,11,hbOk?'#5b6576':'#dc2626','center',1);
ln(135,150,135,190,'#64748b',2);ln(505,150,505,190,'#64748b',2);ln(60,190,580,190,'#334155',3);L('Remote IO network',320,182,11,'#334155','center',1);
var drv=pri==0?135:505;if(!failing)ln(drv,150,drv,190,'#22c55e',3);
[180,320,460].forEach(function(x,i){rc(x-40,200,80,40,'#e2e8f0','#475569',5);L('IO drop '+(i+1),x,220,11,'#1a2333','center',1);ln(x,190,x,200,'#334155',2);});
ln(460,240,460,262,'#334155',2);ci(520,262,18,'#e2e8f0','#475569',2);var a=T*6;ln(520,262,520+12*Math.cos(a),262+12*Math.sin(a),'#1e63b8',3);ln(460,262,502,262,'#334155',2);
L(failing?'Output held':'Pump running',560,266,11,failing?'#a8620a':'#16a34a','left',1);
var bx=60,bw=400,by=300,tot=sc(),pw=bw*P.prog/tot;rc(bx,by,pw,24,'#6b3fb0');rc(bx+pw,by,bw-pw,24,'#f59e0b');
L('Program '+m(P.prog,0)+' ms',bx+pw/2,by+12,11,'#fff','center',1);if(bw-pw>60)L('Sync '+m(sy(),1),bx+pw+(bw-pw)/2,by+12,11,'#1a2333','center',1);
ar(bx+bw*ph,by+44,bx+bw*ph,by+28,'#1a2333',2);L('Total scan '+m(tot,1)+' ms',bx+bw+12,by+12,12,'#1a2333','left',1);L('Switchovers '+swCount,bx+bw+12,by+34,11,'#5b6576','left');
mk(1,48,48);mk(2,592,48);mk(3,250,66);mk(4,60,206);mk(5,548,240);mk(6,48,312);}
"""
