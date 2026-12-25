PAGE = dict(
    slug="automatic-transfer-switch", grp="Electrical", name="Automatic Transfer Switch", kw="How an Automatic Transfer Switch Works",
    title="How an Automatic Transfer Switch Works: Animated Diagram",
    desc="How an automatic transfer switch works, animated: mains fails, the generator starts, timers run and the load moves across, then back when mains returns.",
    h1="How an Automatic Transfer Switch Works",
    hero="Set the engine start delay, the generator start time and the load. Watch the controller run its timers, start the generator, swing the contacts across and bring the load back to mains.",
    quick="An automatic transfer switch watches the voltage and frequency of the normal supply. When mains fails it starts the generator, waits until the generator is stable, then moves the load across, and it moves the load back after mains has been healthy for a set time.",
    intro=["Hospitals, data centres, process plants and control rooms cannot wait for someone to walk to the generator room. An automatic transfer switch, or ATS, does the change over by itself within seconds.",
           "It has two parts: a power switch with two sets of contacts, one for mains and one for the generator, and a controller that senses both sources and runs a set of timers. A mechanical and electrical interlock makes sure both sources are never connected together.",
           "Knowing the sequence and the timers explains how long the load stays dead, why the generator keeps running after mains returns and why a short voltage dip does not start the engine."],
    sliders=[("tdes", "Engine start delay", 0, 10, 3, 0.5, 1, "s"),
             ("gs", "Generator start and stabilise time", 2, 20, 8, 0.5, 1, "s"),
             ("kw", "Load", 10, 500, 200, 10, 0, "kW")],
    outs=[("dt", "Load dead time after mains fails"), ("i", "Load current at 415 V, pf 0.8"), ("src", "Load now fed from"), ("st", "Controller step")],
    legend=["Normal source: mains supply", "Emergency source: standby generator", "Transfer contacts with interlock (break before make)", "ATS controller: senses volts and frequency, runs timers", "Load", "Engine start signal to the generator"],
    steps=["The controller continuously senses the voltage and frequency of mains; while they are within limits the load stays on the normal contacts.",
           "When mains fails or drops out of limits, the engine start delay runs so that a short dip does not start the generator.",
           "If mains is still bad when the delay ends, the controller closes the engine start contact and waits until the generator voltage and frequency are stable.",
           "After a short transfer delay the normal contacts open and the emergency contacts close, so the load is fed by the generator.",
           "When mains returns and stays healthy for the retransfer delay, the load goes back to mains and the generator runs unloaded for a cool down period before it stops."],
    formula=["Dead time = engine start delay + generator start time + transfer delay",
             "Transfer delay in this demo = 2 s; contact travel adds a fraction of a second",
             "Load current I = P × 1000 ÷ (√3 × V × pf)",
             "Example: 3 + 8 + 2 = 13 s dead time",
             "Example: 200 × 1000 ÷ (1.732 × 415 × 0.8) = 347.8 A"],
    parts=[("Normal and emergency contacts", "Main power contacts that connect the load to mains or to the generator"),
           ("Interlock", "Mechanical and electrical lock that stops both sets of contacts closing together"),
           ("Controller", "Senses both sources and runs the start, transfer, retransfer and cool down timers"),
           ("Engine start contact", "Dry contact that tells the generator control panel to start or stop"),
           ("Operating mechanism", "Motor or solenoid that drives the contacts between the two positions")],
    uses=[("Hospitals and emergency lighting", "Restores power to critical circuits automatically after a mains failure."),
          ("Data centres and control rooms", "Feeds UPS inputs and cooling so batteries only bridge a short gap."),
          ("Process plants", "Keeps essential pumps, DCS cabinets and instrument air compressors running."),
          ("Telecom and water pumping", "Allows unmanned sites to ride through mains outages without a visit.")],
    pros=["Change over happens without an operator, even at unmanned sites", "Interlock prevents back feeding mains or paralleling the two sources", "Timers filter out short dips and avoid needless engine starts"],
    cons=["Open transition gives a short dead time that sensitive loads must ride through", "Needs regular testing under load to prove it will work", "Contacts and mechanism need maintenance after many operations"],
    tips=["Test the ATS on load at regular intervals; a test with no load does not prove the transfer contacts or the generator can carry the plant.",
          "Keep UPS batteries sized for at least the full dead time plus margin, since the load is dead until the generator is accepted.",
          "Check that the phase rotation of the generator matches mains, or motors will run backwards after transfer.",
          "Do not set the retransfer delay too short; an unstable mains can make the load bounce between sources."],
    faq=[("What is the difference between open and closed transition?", "Open transition breaks the first source before making the second, so there is a short dead time. Closed transition briefly parallels both sources, which needs synchronising and approval from the utility."),
         ("Why does the generator keep running after the load returns to mains?", "The cool down timer lets the engine run unloaded for a few minutes so it cools evenly before stopping. It also keeps it ready in case mains fails again."),
         ("Why is there an engine start delay?", "Short dips and auto reclose events on the mains last only a moment. The delay avoids starting the engine for an event that clears by itself."),
         ("Which standard covers transfer switches?", "The IEC 60947 series for low voltage switchgear has a part dedicated to transfer switching equipment. Local electrical codes add rules for emergency and standby systems.")],
    cal=[("electrical/kw-to-amps-calculator", "kW to Amps Calculator"), ("electrical/ups-sizing-calculator", "UPS Sizing Calculator"), ("electrical/battery-backup-time-calculator", "Battery Backup Time Calculator")],
    glo=[("dry-contact", "Dry Contact"), ("interposing-relay", "Interposing Relay")],
    cmp=[],
    blog=("automatic-transfer-switch-ats-explained", "Automatic transfer switch ATS explained"))

SCENE = r"""
var cy=-1,ang=0,rot=0,lastSt='';
function ph(){var a=P.tdes,g=P.gs,d=2,seq=[['Mains healthy, load on mains',5,'N',1,0,0],['Mains failed, engine start delay',a,'0',0,0,0],['Generator starting and stabilising',g,'0',0,1,0],['Generator ready, transfer delay',d,'0',0,1,1],['Load on generator',4,'E',0,1,1],['Mains back, retransfer delay',5,'E',1,1,1],['Back on mains, generator cool down',4,'N',1,1,1]];var t=cy,i=0;while(i<seq.length-1&&t>=seq[i][1]){t-=seq[i][1];i++;}var s=seq[i];return{n:s[0],dur:s[1],t:Math.min(t,s[1]),pos:s[2],mains:s[3],run:s[4],volts:s[5],tot:seq.reduce(function(x,y){return x+y[1];},0)};}
function upd(){var p=ph();o('dt',m(P.tdes+P.gs+2,1)+' s');o('i',m(P.kw*1000/(Math.sqrt(3)*415*0.8),1)+' A');o('src',p.pos=='N'?'Mains':(p.pos=='E'?'Generator':'Nothing (dead time)'));o('st',p.n);}
function step(dt){if(cy<0)cy=P.tdes+P.gs+5.8;cy+=dt;var p=ph();if(cy>=p.tot){cy-=p.tot;p=ph();}var tg=p.pos=='N'?-1:(p.pos=='E'?1:0);ang+=(tg-ang)*Math.min(1,dt*6);if(p.run)rot+=dt*(p.volts?12:6);if(p.n!=lastSt){lastSt=p.n;upd();}}
function flow(path,on,col){if(!on)return;var acc=0,off=T*60;for(var k=0;k<path.length-1;k++){var a=path[k],b=path[k+1],l=Math.hypot(b[0]-a[0],b[1]-a[1]);for(var s=((off-acc)%18+18)%18;s<l;s+=18)ci(a[0]+(b[0]-a[0])*s/l,a[1]+(b[1]-a[1])*s/l,2.6,col);acc+=l;}}
function draw(){var p=ph(),fedN=p.pos=='N'&&ang<-0.9,fedE=p.pos=='E'&&ang>0.9,fed=fedN||fedE;
rc(280,74,150,190,'#f8fafc','#475569',10);L('Timers shortened: real retransfer and cool down delays are minutes',20,22,11,'#5b6576','left');
ci(70,84,15,null,'#334155',2);ci(70,104,15,null,'#334155',2);L('Mains',70,56,12,'#1a2333','center',1);ci(110,128,7,p.mains?'#22c55e':'#ef4444','#475569');L(p.mains?'Healthy':'Failed',122,128,11,p.mains?'#1d7a46':'#b91c1c','left',1);
var mc=p.mains?'#1e63b8':'#94a3b8';ln(85,94,240,94,mc,3);ln(240,94,240,120,mc,3);ln(240,120,326,120,mc,3);if(!p.mains){ln(160,84,176,104,'#ef4444',3);ln(176,84,160,104,'#ef4444',3);}
var gc=p.volts?'#a8620a':'#94a3b8';ci(80,240,28,p.run?'#fef3c7':'#f1f5f9','#334155',2);L('G',80,240,16,'#1a2333','center',1);for(var k=0;k<3;k++){var a=rot+k*2.094;ln(80+16*Math.cos(a),240+16*Math.sin(a),80+24*Math.cos(a),240+24*Math.sin(a),p.run?'#d9622b':'#94a3b8',3);}
L('Generator',80,284,12,'#1a2333','center',1);L(p.run?(p.volts?'Running, ready':'Cranking'):'Stopped',80,300,11,p.run?'#a8620a':'#5b6576','center',1);
ln(108,240,240,240,gc,3);ln(240,240,240,220,gc,3);ln(240,220,326,220,gc,3);
L('Transfer switch',355,88,12,'#1a2333','center',1);
ci(326,120,5,'#334155');ci(326,220,5,'#334155');L('N',314,138,11,'#1e63b8','center',1);L('E',314,204,11,'#a8620a','center',1);
var px=400,py=170,th=Math.PI-ang*0.594;var bx=px+89*Math.cos(th),by=py+89*Math.sin(th);ln(px,py,bx,by,'#1a2333',5);ci(px,py,6,'#1a2333');
rc(346,160,20,20,'#e2e8f0','#64748b',3);L('IL',356,170,10,'#334155','center',1);
var lc=fed?(fedN?'#1e63b8':'#a8620a'):'#94a3b8';ln(400,170,500,170,lc,3);
flow([[85,94],[240,94],[240,120],[322,120]],p.mains,'#1e63b8');flow([[108,240],[240,240],[240,220],[322,220]],p.volts,'#d9622b');flow([[400,170],[500,170]],fed,fedN?'#1e63b8':'#d9622b');
rc(500,110,110,120,'#ffffff','#475569',8);L('Load '+m(P.kw,0)+' kW',555,124,11,'#1a2333','center',1);
var fl=fed?(0.75+0.25*Math.sin(T*9)):0;ci(530,152,11,fed?'rgba(253,224,71,'+fl+')':'#e2e8f0','#475569');ci(580,152,11,fed?'rgba(253,224,71,'+fl+')':'#e2e8f0','#475569');
ci(555,198,18,'#f1f5f9','#475569');var fr=fed?T*8:0;for(var k=0;k<3;k++){var a=fr+k*2.094;ln(555,198,555+14*Math.cos(a),198+14*Math.sin(a),'#334155',3);}
L(fed?(fedN?'Fed from mains':'Fed from generator'):'No supply',555,246,11,fed?'#1d7a46':'#b91c1c','center',1);
rc(180,300,300,52,'#1a2333',null,8);L('Controller: '+p.n,192,316,11,'#e2e8f0','left',1);rc(192,330,200,10,'#334155',null,3);rc(192,330,200*(p.dur?p.t/p.dur:1),10,'#4ade80',null,3);L(m(p.t,1)+' of '+m(p.dur,1)+' s',400,335,11,'#4ade80','left',1);
var sc=p.run?'#d9622b':'#94a3b8';C.setLineDash([5,4]);C.lineDashOffset=p.run?-T*30:0;C.strokeStyle=sc;C.lineWidth=2;C.beginPath();C.moveTo(180,326);C.lineTo(130,326);C.lineTo(130,262);C.lineTo(104,256);C.stroke();C.setLineDash([]);C.lineDashOffset=0;
mk(1,46,84);mk(2,40,212);mk(3,372,134);mk(4,484,296);mk(5,612,110);mk(6,152,326);}
"""
