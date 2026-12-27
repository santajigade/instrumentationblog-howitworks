PAGE = dict(
    slug="mqtt-publish-subscribe", grp="SCADA", name="MQTT Publish Subscribe", kw="How MQTT Publish Subscribe Works",
    title="How MQTT Publish Subscribe Works: Animated Diagram, Formula",
    desc="How MQTT publish subscribe works, animated: devices publish to topics, the broker matches subscriptions and forwards each message with QoS handshakes.",
    h1="How MQTT Publish Subscribe Works",
    hero="Set the number of publishing devices, the publish interval and the QoS level. Watch messages flow to the broker, get copied to every matching subscriber and see the acknowledgement packets that QoS adds.",
    quick="In MQTT, devices never talk to each other directly. A publisher sends a message with a topic name to a broker, and the broker forwards a copy to every client that has subscribed to a matching topic filter.",
    intro=["MQTT is a lightweight messaging protocol that runs over TCP, normally on port 1883, or 8883 when TLS is used. It is standardised by OASIS and ISO and is widely used to move plant data from edge gateways to SCADA, historians and cloud platforms.",
           "Instead of a master polling each slave, MQTT uses a publish subscribe model built around a central server called the broker. Publishers and subscribers only need to know the broker address and the topic names, so new consumers can be added without touching the field devices.",
           "Each message carries a topic such as plant/area1/TT101 and a payload that holds the value. The quality of service level, 0, 1 or 2, decides how many packets are exchanged to confirm delivery on each link."],
    sliders=[("n", "Publishing devices", 1, 12, 6, 1, 0, ""), ("iv", "Publish interval", 1, 30, 5, 1, 0, "s"), ("q", "Quality of service (QoS)", 0, 2, 1, 1, 0, "")],
    outs=[("in", "Messages into the broker per minute = N × 60 ÷ interval"), ("out", "Messages out per minute = in × 3 subscribers"), ("pk", "Packets per message on each link"), ("tot", "Total packets through the broker per minute")],
    legend=["Publisher: field device or edge gateway", "PUBLISH packet carrying topic and payload", "Broker matching topics to subscriptions", "Acknowledgement packets added by QoS 1 and 2", "Subscriber clients: SCADA, historian, dashboard", "Subscription topic filter with wildcard"],
    steps=["Every client opens a TCP connection to the broker and sends CONNECT; the broker replies with CONNACK.",
           "Subscribers send SUBSCRIBE with a topic filter such as plant/# and the QoS they want.",
           "A publisher sends PUBLISH with a topic, a payload and a QoS level whenever it has new data.",
           "The broker compares the topic with every subscription and sends a copy to each matching client.",
           "Depending on QoS, PUBACK or the PUBREC, PUBREL and PUBCOMP exchange confirms each delivery on each link."],
    formula=["Messages into broker per minute = N × 60 ÷ publish interval (s)",
             "Messages out per minute = messages in × number of matching subscribers",
             "Packets per message on one link: QoS 0 = 1, QoS 1 = 2, QoS 2 = 4",
             "Total packets per minute = (messages in + messages out) × packets per message",
             "Example: 6 devices every 5 s give 72 in and 216 out per minute; at QoS 1 that is 288 × 2 = 576 packets"],
    parts=[("Broker", "Server that accepts connections, keeps subscriptions and routes every message"), ("Publisher", "Client that sends data to a topic, such as a gateway reading Modbus devices"),
           ("Subscriber", "Client that receives data for the topic filters it subscribed to"), ("Topic", "Hierarchical name like plant/area1/TT101; + matches one level and # matches all lower levels"),
           ("Session features", "Retained messages, last will and keep alive help clients see the latest value and detect a lost device")],
    uses=[("Edge to SCADA", "Gateways publish field values that SCADA and historians subscribe to."), ("Remote sites", "Low bandwidth cellular links send data only when it changes."),
          ("Cloud analytics", "Plant data reaches cloud platforms without opening inbound firewall ports at site."), ("Unified namespace", "One topic tree for the whole plant that any authorised application can read.")],
    pros=["Publishers and subscribers are decoupled, so adding a consumer needs no change in the field", "Small packet overhead suits slow and costly links", "Outbound connections from site make firewall design simpler"],
    cons=["The broker is a single point of failure unless it is made redundant", "Payload format is not defined by MQTT, so both ends must agree on it", "Higher QoS levels add packets and delay on every link"],
    tips=["Agree on a topic naming scheme before commissioning; renaming topics later breaks every subscriber.", "Use QoS 1 for most process values and keep QoS 2 for messages that must not be duplicated, such as counters or commands.",
          "Set a last will message so SCADA can show a device as offline when its connection drops.", "Always use TLS on port 8883 and user credentials when the broker is reachable from outside the plant network."],
    faq=[("What is an MQTT broker?", "It is the server at the centre of an MQTT system. It receives every published message and forwards it to the clients whose subscriptions match the topic."),
         ("What is the difference between QoS 0, 1 and 2?", "QoS 0 sends the message once with no confirmation. QoS 1 repeats until a PUBACK arrives, so duplicates are possible, and QoS 2 uses a four packet handshake so the message is delivered exactly once."),
         ("What does a retained message do?", "The broker stores the last retained message on a topic. A client that subscribes later receives that value immediately instead of waiting for the next update."),
         ("How is MQTT different from Modbus TCP?", "Modbus TCP is a request response protocol where a client polls registers in a server. MQTT is event driven publish subscribe through a broker, so data is pushed only when it is published.")],
    cal=[],
    glo=[("modbus-tcp", "Modbus TCP")],
    cmp=[],
    tool=[("tools/communication-protocols/industrial-protocol-comparison", "Industrial Protocol Comparison"), ("tools/communication-protocols/ip-subnet-calculator", "IP Subnet Calculator")],
    blog=("mqtt-protocol-for-industrial-iot", "MQTT protocol for industrial IoT"))

SCENE = r"""
var tm=[],pk=[],gl=0,cnt=0;for(var i=0;i<12;i++)tm.push(Math.random()*2);
var BX=255,BY=110,BW=130,BH=140,SUB=[['SCADA HMI',90],['Historian',180],['Dashboard',270]];
function ny(i){var n=P.n;return 60+(i+0.5)*(280/n);}
function npk(){return [1,2,4][P.q];}
function upd(){var mi=P.n*60/P.iv,mo=mi*3,k=npk();o('in',m(mi,1));o('out',m(mo,1));o('pk',k+(P.q==0?' (PUBLISH only)':P.q==1?' (PUBLISH, PUBACK)':' (PUBLISH, PUBREC, PUBREL, PUBCOMP)'));o('tot',m((mi+mo)*k,0));}
function send(x1,y1,x2,y2,lab,leg,cb){pk.push({x1:x1,y1:y1,x2:x2,y2:y2,f:0,leg:0,legs:leg,lab:lab,cb:cb});}
function step(dt){gl+=dt;for(var i=0;i<P.n;i++){tm[i]-=dt;if(tm[i]<=0){tm[i]+=P.iv*0.25;(function(i){var y=ny(i);send(132,y,BX,BY+BH/2,'TT'+(101+i),npk(),function(){cnt++;SUB.forEach(function(s){send(BX+BW,BY+BH/2,500,s[1]+15,'TT'+(101+i),npk(),null);});});})(i);}}
for(var j=pk.length-1;j>=0;j--){var q=pk[j];q.f+=dt*1.6;if(q.f>=1){q.f=0;q.leg++;if(q.leg==1&&q.cb){q.cb();q.cb=null;}if(q.leg>=q.legs){pk.splice(j,1);}}}
while(pk.length>160)pk.shift();}
function draw(){
L('Time sped up 4 times',20,22,11,'#5b6576','left');
L('Publishers',75,44,12,'#5b6576','center',1);
for(var i=0;i<P.n;i++){var y=ny(i),h=Math.min(20,280/P.n-4),fl=tm[i]>P.iv*0.25-0.15;rc(20,y-h/2,112,h,fl?'#fff1e9':'#f8fafc',fl?'#d9622b':'#94a3b8',4);L('TT'+(101+i),48,y,11,'#1a2333','center',1);ln(132,y,BX,BY+BH/2,'#e2e8f0',1);}
rc(BX,BY,BW,BH,'#1a2333',null,10);L('MQTT broker',BX+BW/2,BY+18,12,'#fff','center',1);
L('topic tree',BX+BW/2,BY+40,11,'#94a3b8','center');L('plant/',BX+20,BY+62,11,'#fde68a','left',1);L('area1/',BX+34,BY+80,11,'#fde68a','left',1);L('TT101 ...',BX+48,BY+98,11,'#fde68a','left',1);
var bl=0.5+0.5*Math.sin(T*8);ci(BX+BW-16,BY+18,5,'rgba(74,222,128,'+bl+')');L('port 1883',BX+BW/2,BY+124,11,'#94a3b8','center');
L('Subscribers',560,44,12,'#5b6576','center',1);
SUB.forEach(function(s){ln(BX+BW,BY+BH/2,500,s[1]+15,'#e2e8f0',1);rc(500,s[1],120,52,'#eef4fb','#1e63b8',8);L(s[0],560,s[1]+16,12,'#1a2333','center',1);L('plant/#',560,s[1]+36,11,'#1e63b8','center',1);});
pk.forEach(function(q){var fw=q.leg%2==0,f=fw?q.f:1-q.f,x=q.x1+(q.x2-q.x1)*f,y=q.y1+(q.y2-q.y1)*f;if(q.leg==0){rc(x-14,y-7,28,14,'#d9622b',null,4);}else{ci(x,y,5,'#16a34a','#fff',1);}});
L('QoS '+P.q+'  ·  '+cnt+' messages delivered to broker',BX+BW/2,BY+BH+28,11,'#1a2333','center',1);
rc(470,330,12,12,'#d9622b',null,3);L('PUBLISH',488,336,11,'#1a2333','left');ci(560,336,5,'#16a34a');L('ACK',570,336,11,'#1a2333','left');
mk(1,20,ny(0)-14);mk(2,456,336);mk(3,BX+BW-4,BY-6);mk(4,610,336);mk(5,620,90);mk(6,618,270+36);}
"""
