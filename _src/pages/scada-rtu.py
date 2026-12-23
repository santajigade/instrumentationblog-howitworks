PAGE = dict(
    slug="scada-rtu", grp="SCADA", name="SCADA RTU Architecture", kw="How a SCADA RTU Works",
    title="How a SCADA RTU Works: Architecture Animated Diagram",
    desc="How a SCADA RTU works, animated: field I/O, CPU with time stamps, event buffer, radio link and battery backup feeding the SCADA master station.",
    h1="How a SCADA RTU Works",
    hero="Set the event rate, the size of the event buffer and the battery capacity. Watch the RTU time stamp each field change, store events while the radio link is down and send them to the master when it returns.",
    quick="A SCADA RTU (remote terminal unit) is a rugged controller at a remote site that reads field signals, time stamps changes and runs local logic. It stores data in memory and sends it to the SCADA master over radio, cellular, fibre or copper links when the master polls it.",
    intro=["Pipelines, wells, pumping stations and substations are often many kilometres from the control room. At each site an RTU collects the local signals and acts as the field end of the SCADA system.",
           "Inside, an RTU looks much like a small PLC: power supply, CPU, communication module and digital and analog I/O cards. What sets it apart is its focus on wide area communication, accurate time stamping and keeping data safe when the link fails.",
           "RTUs usually talk to the master with protocols such as DNP3, IEC 60870 5 101 and 104, or Modbus. Many remote sites have no mains power, so the RTU and its radio run from a battery charged by solar panels or a small mains charger."],
    sliders=[("ev", "Events generated at the site", 1, 60, 10, 1, 0, "per min"), ("buf", "Event buffer size", 500, 10000, 2000, 500, 0, "events"), ("ah", "Battery capacity", 7, 100, 24, 1, 0, "Ah")],
    outs=[("bt", "Link outage the buffer can ride through"), ("q1", "Events queued after a 1 hour outage"), ("bat", "Battery backup at 1.0 A load"), ("lim", "Limit reached first")],
    legend=["Field devices and I/O wiring", "I/O modules: DI, AI, DO", "CPU with real time clock", "Event buffer (store and forward)", "Communication module and radio", "Power supply and battery", "SCADA master and HMI"],
    steps=["Field devices such as pump contacts, level transmitters and valve solenoids are wired to the RTU digital and analog I/O modules.",
           "The CPU scans the inputs, runs any local logic such as pump control or alarm checks, and writes the outputs.",
           "Each change of a digital input, or an analog change bigger than its deadband, is stored as an event with a time stamp from the RTU clock.",
           "When the master polls, the communication module sends the current values and the buffered events over the radio or other link.",
           "If the link is down the events stay in the buffer and are sent later in order, so the master still sees the true time each change happened."],
    formula=["Buffer ride through time = buffer size ÷ event rate",
             "Events queued after an outage = event rate × outage time",
             "Battery backup time = battery capacity (Ah) × usable fraction ÷ average load (A)",
             "Example: 2000 events ÷ 10 events per min = 200 min = 3.33 h, and a 1 hour outage queues 10 × 60 = 600 events",
             "With a 24 Ah battery, 80 % usable and an assumed 1.0 A average load: 24 × 0.8 ÷ 1.0 = 19.2 h of backup"],
    parts=[("I/O modules", "Digital inputs, analog inputs and digital outputs wired to field devices, often with surge protection"),
           ("CPU", "Scans I/O, runs local logic, keeps a real time clock and builds time stamped events"),
           ("Event buffer", "Non volatile memory that keeps events until the master confirms it has received them"),
           ("Communication module", "Serial or Ethernet port linked to a radio, cellular modem or fibre, running the SCADA protocol"),
           ("Power system", "Power supply, charger and battery, often with a solar panel at remote sites")],
    uses=[("Oil and gas pipelines", "Pressure, flow and valve status at block valve stations along the line."),
          ("Water and wastewater", "Reservoir levels and pump stations spread across a city or district."),
          ("Electrical substations", "Breaker status, alarms and measurements sent to the grid control centre."),
          ("Wellheads and remote tanks", "Well pressure, tank level and shutdown status at unmanned sites.")],
    pros=["Keeps working and logging events when the communication link fails", "Time stamps at the source give a true sequence of events", "Low power design suits sites with solar or battery supply"],
    cons=["Narrow band radio links limit how much data can be sent per poll", "Clocks must be kept in sync, or time stamps from different sites will not line up", "Many remote sites to maintain, often with long travel times"],
    tips=["Check that the RTU clock is synchronised from the master or a GPS receiver; wrong time stamps make event analysis useless.",
          "Size the event buffer for the longest link outage you expect, using the real event rate during a plant upset, not a quiet day.",
          "Test the battery by switching off the charger and logging how long the RTU and radio really run.",
          "Use deadbands on analog inputs so that noise does not fill the event buffer with meaningless changes."],
    faq=[("What is the difference between an RTU and a PLC?", "Both read I/O and run logic. An RTU is built for remote sites with wide area communication, time stamped event buffering and low power use, while a PLC is aimed at fast local machine and process control."),
         ("What happens to data when the RTU loses communication?", "The RTU keeps scanning and stores changes as time stamped events in its buffer. When the link returns, it sends them to the master, oldest first."),
         ("Which protocols do RTUs use?", "Common ones are DNP3 and IEC 60870 5 101 and 104 in utilities and pipelines, and Modbus RTU or Modbus TCP in many smaller systems."),
         ("Why is time stamping at the RTU important?", "Messages arrive at the master later than the events happened, especially after an outage. A time stamp from the RTU shows the true order and time of each change.")],
    cal=[("electrical/battery-backup-time-calculator", "Battery Backup Time Calculator")],
    glo=[("modbus-rtu", "Modbus RTU"), ("rs-485", "RS 485"), ("alarm-management", "Alarm Management")],
    cmp=[],
    tool=[("tools/communication-protocols/industrial-protocol-comparison", "Industrial Protocol Comparison"), ("tools/troubleshooting/modbus-communication-fault-finder", "Modbus Communication Fault Finder")],
    blog=("scada-rtu-remote-terminal-unit-architecture-communication", "SCADA RTU remote terminal unit architecture and communication"))

SCENE = r"""
var CYC=16,DOWN=[5,11],q=[],log=[],pon=true,lvl=0.55,lastEv=0,pk=[],cnt=0,prevUp=true,pollT=0;
function up(){var c=T%CYC;return !(c>=DOWN[0]&&c<DOWN[1]);}
function clk(t){var s=Math.floor(36900+t),h=Math.floor(s/3600)%24,mi=Math.floor(s/60)%60,se=s%60;return (h<10?'0':'')+h+':'+(mi<10?'0':'')+mi+':'+(se<10?'0':'')+se;}
function upd(){var bt=P.buf/P.ev;o('bt',m(bt,0)+' min ('+m(bt/60,2)+' h)');o('q1',m(P.ev*60,0)+' events'+(P.ev*60>P.buf?', buffer overflows':''));
var bat=P.ah*0.8/1.0;o('bat',m(bat,1)+' h (80 % usable)');o('lim',bt/60<bat?'Event buffer fills first':'Battery runs out first');}
function addEv(t){cnt++;q.push({t:clk(T),s:t});}
function step(dt){var gap=clamp(60/P.ev*0.12,0.6,4);if(T-lastEv>gap){lastEv=T;var r=Math.random();if(r<0.5){pon=!pon;addEv('Pump '+(pon?'RUN':'STOP'));}else{addEv('Level '+m(lvl*100,0)+' %');}pk.push({x:0,k:r<0.5?0:1});}
lvl=0.55+0.25*Math.sin(T*0.4);
for(var i=pk.length-1;i>=0;i--){pk[i].x+=dt*1.6;if(pk[i].x>1)pk.splice(i,1);}
var u=up();pollT+=dt;if(u&&pollT>1.2&&q.length){pollT=0;var n=Math.min(3,q.length);for(var i=0;i<n;i++){log.unshift(q.shift());}while(log.length>4)log.pop();}
if(u!==prevUp){prevUp=u;}}
function draw(){var u=up(),c=T%CYC;
L('Demo: events sped up, link drops for 6 s every 16 s',20,22,11,'#5b6576','left');
rc(18,48,100,250,'#f8fafc','#cbd5e1',8);L('Field',68,62,11,'#5b6576','center',1);
ci(48,100,16,'#e2e8f0','#475569',2);for(var k=0;k<3;k++){var a=(pon?T*6:0)+k*2.094;ln(48,100,48+12*Math.cos(a),100+12*Math.sin(a),'#334155',2);}L('Pump',90,92,11,'#1a2333','center',1);L(pon?'RUN':'STOP',90,108,11,pon?'#16a34a':'#dc2626','center',1);
rc(30,150,44,70,'#ffffff','#475569',4);wave(31,73,150+70*(1-lvl),219,'#93c5fd');L('LT',94,170,11,'#1a2333','center',1);L(m(lvl*100,0)+' %',94,186,11,'#1e63b8','center',1);
C.fillStyle='#ffffff';C.strokeStyle='#334155';C.lineWidth=2;C.beginPath();C.moveTo(34,252);C.lineTo(62,272);C.lineTo(62,252);C.lineTo(34,272);C.closePath();C.fill();C.stroke();rc(40,236,16,12,'#e2e8f0','#475569',2);L('XV',90,262,11,'#1a2333','center',1);
var wy=[100,185,262];for(var i=0;i<3;i++)ln(118,wy[i],160,wy[i],'#64748b',2);
rc(150,48,262,250,'#eef2f7','#475569',10);L('RTU cabinet',281,62,12,'#1a2333','center',1);
var md=[['DI','#1e63b8'],['AI','#6b3fb0'],['DO','#1d7a46'],['CPU','#0f172a'],['COM','#a8620a'],['PSU','#64748b']];
for(var i=0;i<6;i++){var x=162+i*41;rc(x,76,36,110,md[i][1],null,4);L(md[i][0],x+18,92,11,'#fff','center',1);for(var k=0;k<4;k++)ci(x+18,114+k*17,3.5,(i<3&&Math.sin(T*3+k+i)>0.3)||(i==4&&u&&Math.sin(T*12)>0)?'#4ade80':'#334155');}
L(clk(T),285,200,11,'#1a2333','center',1);
for(var i=0;i<pk.length;i++){var p=pk[i],sx=p.k?180:180,ex=285,yy=150;ci(sx+(ex-sx)*p.x,yy+10*Math.sin(p.x*3.14),4,'#f59e0b');}
var bf=Math.min(q.length/12,1);rc(166,214,232,22,'#ffffff','#94a3b8',4);rc(167,215,230*bf,20,q.length>9?'#fca5a5':'#fcd34d',null,3);L('Event buffer: '+q.length+' waiting',282,225,11,'#1a2333','center',1);
rc(166,248,90,40,'#334155',null,5);L('Battery',211,262,11,'#fff','center',1);rc(176,272,70*0.75,8,'#4ade80');rc(176,272,70,8,null,'#94a3b8');
ln(256,268,368,268,'#94a3b8',2,[4,4]);L('Charger, solar or mains',330,282,11,'#5b6576','center');
ln(388,76,388,40,'#475569',2.5);ln(380,48,388,40,'#475569',2);ln(396,48,388,40,'#475569',2);
rc(450,92,176,170,'#0f172a',null,10);L('SCADA master',538,108,12,'#e2e8f0','center',1);rc(462,122,152,116,'#1e293b','#475569',4);
L('Events, RTU time stamp',538,134,11,'#93c5fd','center',1);for(var i=0;i<log.length;i++){L(log[i].t+'  '+log[i].s,468,154+i*20,11,i==0?'#fde68a':'#cbd5e1','left');}
ln(538,92,538,46,'#475569',2.5);ln(530,54,538,46,'#475569',2);ln(546,54,538,46,'#475569',2);
if(u){C.setLineDash([8,8]);C.lineDashOffset=-T*40;ln(394,42,532,42,'#22c55e',2.5,[8,8]);C.setLineDash([]);C.lineDashOffset=0;var ph=(T*0.8)%1;ci(394+138*ph,42,4.5,q.length?'#f59e0b':'#93c5fd');L('Link up: polling',463,30,11,'#16a34a','center',1);}
else{ln(394,42,532,42,'#fca5a5',2,[3,6]);ln(455,34,471,50,'#dc2626',3);ln(471,34,455,50,'#dc2626',3);L('Link down: storing events',463,62,11,'#dc2626','center',1);}
L(u?'Buffer sent to master in order':'RTU stores events locally',538,280,11,u?'#16a34a':'#b45309','center',1);
mk(1,30,62);mk(2,162,76);mk(3,303,176);mk(4,412,225);mk(5,355,76);mk(6,166,250);mk(7,626,100);}
"""
