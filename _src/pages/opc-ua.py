PAGE = dict(
    slug="opc-ua", grp="SCADA", name="OPC UA Client Server", kw="How OPC UA Client Server Works",
    title="How OPC UA Client Server Works: Animated Subscription Diagram",
    desc="How OPC UA client server works, animated: secure channel, session, subscription and the sampling and publishing intervals that bring data to SCADA.",
    h1="How OPC UA Client Server Works",
    hero="Set the publishing interval, the sampling interval and the number of tags. Watch the server sample its tags and send grouped notifications, and see how the two intervals set the load and the delay.",
    quick="An OPC UA server exposes plant data as nodes in an address space, and an OPC UA client connects to it to read, write or subscribe. After a secure channel and a session are opened, the client creates a subscription, the server samples each monitored item and sends the changes back in Publish responses.",
    intro=["OPC UA (Open Platform Communications Unified Architecture, IEC 62541) is a vendor neutral way for SCADA, historians and MES to exchange data with PLCs, DCS and gateways. It runs over TCP, usually on port 4840, and works the same on Windows, Linux and embedded devices.",
           "The server is the data source, for example a PLC or a gateway, and the client is the application that wants the data, for example an HMI. The client first opens a secure channel, then a session, and only then reads values or creates subscriptions.",
           "Most SCADA systems do not poll every tag. They create a subscription, and the server reports only changed values at the publishing interval, which keeps network load low even with thousands of tags."],
    sliders=[("pub", "Publishing interval", 100, 5000, 1000, 100, 0, "ms"), ("smp", "Sampling interval", 50, 2000, 250, 50, 0, "ms"),
             ("n", "Monitored items (tags)", 1, 50, 10, 1, 0, "")],
    outs=[("sps", "Server samples per second"), ("pps", "Publish responses per second (values changing)"), ("spp", "Samples per item in one publishing interval"), ("lat", "Longest wait for a change, about")],
    legend=["OPC UA client (SCADA HMI)", "OPC UA server (PLC or gateway)", "Address space with tag nodes", "Secure channel and session on opc.tcp port 4840", "Subscription with monitored items", "Timeline of sampling and publishing"],
    steps=["Discovery: the client calls GetEndpoints and picks an endpoint with a security mode (None, Sign or SignAndEncrypt) and a security policy.",
           "Secure channel: OpenSecureChannel exchanges certificates and keys so every message can be signed and encrypted.",
           "Session: CreateSession and ActivateSession tie the connection to a user, for example by user name and password or a certificate.",
           "Subscription: the client calls CreateSubscription with a publishing interval, then CreateMonitoredItems for each node with a sampling interval, queue size and optional deadband.",
           "Publishing: the server samples each item, queues changes, and answers the pending Publish requests of the client once per publishing interval; with no changes it sends only keep alive messages."],
    formula=["Server samples per second = monitored items × 1000 ÷ sampling interval (ms)",
             "Publish responses per second (when values change) = 1000 ÷ publishing interval (ms)",
             "Samples per item per publishing interval = publishing interval ÷ sampling interval; with queue size 1 only the latest is sent",
             "Longest wait for a change ≈ sampling interval + publishing interval (plus network time)",
             "Example: 10 items, 250 ms sampling and 1000 ms publishing give 10 × 4 = 40 samples per second, 1 Publish response per second, 4 samples per item per interval and about 1250 ms longest wait"],
    parts=[("Address space", "Tree of nodes (objects, variables, methods) that the server exposes, each with a NodeId"),
           ("Endpoint", "Network address such as opc.tcp://host:4840 with its security mode and policy"),
           ("Secure channel", "Encrypted and signed connection built with X.509 application certificates"),
           ("Session", "Logical connection for one user that survives short network breaks"),
           ("Subscription and monitored items", "Server side objects that sample nodes and send grouped change notifications")],
    uses=[("SCADA to PLC", "HMI and SCADA read and write PLC tags over one standard interface instead of a driver per vendor."),
          ("Historian collection", "A historian subscribes to thousands of tags and stores only reported changes."),
          ("MES and IT link", "Production data moves from the control layer to MES and cloud systems through OPC UA gateways."),
          ("Information models", "Companion specifications describe devices such as pumps or robots with a common structure.")],
    pros=["Vendor and platform neutral, defined in IEC 62541", "Built in security with certificates, signing, encryption and user authentication", "Subscriptions send only changes, so network load stays low"],
    cons=["Certificate management adds commissioning and maintenance work", "Very short intervals on many tags can overload a small embedded server", "Not all servers support every optional feature, so profiles must be checked"],
    tips=["If a client cannot connect, check the certificate first: many servers put a new client certificate in a rejected folder until it is trusted.",
          "Set the sampling interval no shorter than the rate the data really changes in the PLC; the server may revise your requested values.",
          "Use a deadband on noisy analog tags so small changes do not fill the network.",
          "Avoid security mode None on plant networks; use SignAndEncrypt and open only port 4840 through the firewall."],
    faq=[("What is the difference between OPC DA and OPC UA?", "Classic OPC DA uses Microsoft DCOM and runs only on Windows. OPC UA uses its own TCP protocol with built in security and runs on any platform."),
         ("What is the default OPC UA port?", "The registered port is 4840 for opc.tcp. Many servers allow another port to be configured, so check the endpoint URL."),
         ("What is the difference between sampling interval and publishing interval?", "The sampling interval is how often the server checks a value. The publishing interval is how often it sends the collected changes to the client."),
         ("Is OPC UA only client server?", "No. Client server is the most common model, but OPC UA also defines PubSub, where publishers send data to many subscribers over UDP or a broker such as MQTT.")],
    cal=[],
    glo=[("modbus-tcp", "Modbus TCP")],
    cmp=[],
    tool=[("tools/communication-protocols/industrial-protocol-comparison", "Industrial Protocol Comparison"), ("tools/communication-protocols/ip-subnet-calculator", "IP Subnet Calculator")],
    blog=("opc-ua-explained", "OPC UA explained"))

SCENE = r"""
var SV=['GetEndpoints','OpenSecureChannel','CreateSession','ActivateSession','CreateSubscription','CreateMonitoredItems'],HS=0.25,st=0;
var pk=[],smT=[],pbT=[],ts=0,tp=0,val=[],cvl=[],fl=[],cnt=0;for(var i=0;i<50;i++){val.push(0);cvl.push(null);fl.push(0);}
var CX=180,SX=432,Y=140;
function upd(){o('sps',m(P.n*1000/P.smp,1));o('pps',m(1000/P.pub,2));o('spp',m(P.pub/P.smp,2)+(P.pub>P.smp?' (queue size 1 sends the latest)':''));o('lat',m(P.smp+P.pub,0)+' ms');}
function pv(i){return 50+20*Math.sin(T*0.7+i*1.3)+2*Math.sin(T*5+i);}
function hsi(){return Math.floor(T/HS);}
function step(dt){if(T<SV.length*HS)return;if(!st){st=1;tp=P.pub*0.75;ts=P.smp*0.9;}ts+=dt*1000;tp+=dt*1000;
if(ts>=P.smp){ts%=P.smp;for(var i=0;i<P.n;i++){val[i]=pv(i);fl[i]=0.25;}smT.push(T);}
if(tp>=P.pub){tp%=P.pub;pk.push({f:0,d:-1,v:val.slice(0,P.n)});pbT.push(T);}
for(var i=0;i<P.n;i++)fl[i]=Math.max(0,fl[i]-dt);
for(var j=pk.length-1;j>=0;j--){var q=pk[j];q.f+=dt/0.45;if(q.f>=1){if(q.d<0){for(var k=0;k<q.v.length;k++)cvl[k]=q.v[k];cnt++;pk.push({f:0,d:1});}pk.splice(j,1);}}
while(smT.length&&T-smT[0]>4)smT.shift();while(pbT.length&&T-pbT[0]>4)pbT.shift();}
function draw(){
L('Network travel time exaggerated',20,22,11,'#5b6576','left');
rc(20,44,160,196,'#eef4fb','#1e63b8',10);L('OPC UA client',100,60,12,'#1a2333','center',1);L('SCADA HMI',100,76,11,'#1e63b8','center',1);
var rows=Math.min(P.n,5),names=['TT101','PT102','FT103','LT104','TT105'];
for(var i=0;i<rows;i++){var y=98+i*24;rc(32,y-9,136,18,'#fff','#cbd5e1',4);L(names[i],38,y,11,'#1a2333','left',1);L(cvl[i]==null?'waiting':m(cvl[i],1),160,y,11,cvl[i]==null?'#94a3b8':'#1d7a46','right',1);}
if(P.n>5)L('and '+(P.n-5)+' more tags',100,226,11,'#5b6576','center');
rc(SX,44,188,196,'#1a2333',null,10);L('OPC UA server',SX+94,60,12,'#fff','center',1);L('PLC or gateway',SX+94,76,11,'#94a3b8','center');
L('Objects',SX+14,96,11,'#fde68a','left',1);L('Boiler1',SX+26,112,11,'#fde68a','left',1);
for(var i=0;i<rows;i++){var y=128+i*16;ci(SX+42,y,4,fl[i]>0?'#4ade80':'#475569');L(names[i],SX+52,y,11,'#e2e8f0','left');}
rc(SX+104,92,78,96,'#334155','#64748b',6);L('Subscription',SX+143,104,11,'#fff','center',1);L(P.n+' items',SX+143,120,11,'#fde68a','center',1);L('pub '+P.pub+' ms',SX+143,138,11,'#cbd5e1','center');L('smp '+P.smp+' ms',SX+143,154,11,'#cbd5e1','center');
var qf=P.pub>0?tp/P.pub:0;rc(SX+113,166,60,10,'#0f172a',null,3);rc(SX+113,166,60*clamp(qf,0,1),10,'#d9622b',null,3);
L('port 4840',SX+94,224,11,'#94a3b8','center');
rc(CX,Y-12,SX-CX,24,'#f1f5f9','#94a3b8',4);L('secure channel and session',(CX+SX)/2,Y+26,11,'#5b6576','center',1);
rc(382,80,18,14,'#a8620a',null,3);C.strokeStyle='#a8620a';C.lineWidth=2.5;C.beginPath();C.arc(391,80,6,Math.PI,0);C.stroke();
var hn=hsi();for(var s=0;s<SV.length;s++){var dn=s<hn,cur=s==hn,x=192,yy=40+s*14;L((dn?'✓ ':cur?'› ':'  ')+SV[s],x,yy,11,dn?'#1d7a46':cur?'#d9622b':'#94a3b8','left',dn||cur);}
if(hn<SV.length){var f=(T%HS)/HS,fwd=f<0.5,ff=fwd?f*2:2-f*2;rc(CX+(SX-CX-30)*ff,Y-7,30,14,'#6b3fb0',null,3);}
else{L('Session active',(CX+SX)/2,Y+42,11,'#1d7a46','center',1);}
pk.forEach(function(q){if(q.d<0){var x=SX-34-(SX-CX-34)*q.f;rc(x,Y-8,34,16,'#d9622b',null,4);L(String(q.v.length),x+17,Y,11,'#fff','center',1);}else{var x2=CX+(SX-CX)*q.f;ci(x2,Y,5,'#1e63b8','#fff',1.5);}});
var x0=20,x1=620,ty=290;L('Last 4 s: sampling (blue) and Publish responses (orange)',x0,262,11,'#1a2333','left',1);ln(x0,ty,x1,ty,'#cbd5e1',1.5);
smT.forEach(function(t){var x=x1-(T-t)/4*(x1-x0);ln(x,ty-8,x,ty+8,'#1e63b8',1.5);});
pbT.forEach(function(t){var x=x1-(T-t)/4*(x1-x0);ln(x,ty-20,x,ty+20,'#d9622b',3);});
L('now',x1,ty+30,11,'#5b6576','right');L('Publish responses received: '+cnt,x0,ty+30,11,'#1a2333','left',1);
rc(250,316,26,14,'#d9622b',null,4);L('PublishResponse with values',282,323,11,'#1a2333','left');ci(470,323,5,'#1e63b8');L('Publish request',480,323,11,'#1a2333','left');
mk(1,30,52);mk(2,SX+176,52);mk(3,SX+88,98);mk(4,CX+24,Y+26);mk(5,SX+143,200);mk(6,x1-12,262);}
"""
