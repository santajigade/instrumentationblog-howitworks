from tools_logic import CSS
import html as H
# Answers checked 2026-12-21 against: NIST SP 800-82 section 2 (SCADA dispersed assets, DCS local plant area on a LAN, control
# server, SCADA server or MTU, RTU, HMI, data historian; security priority availability, integrity, confidentiality; DMZ),
# RT Automation DNP3 overview (class 0 static, 1 to 3 events, unsolicited messages), Shadowserver and Tenable port lists
# (Modbus 502, DNP3 20000, OPC UA 4840, IEC 104 2404), Siemens alarm management white paper with the ISA 18.2 metrics
# table (6 per hour, 80/15/5, 10 minute periods with more than 10 alarms), Emerson "Alarm management by the numbers" (chattering),
# Control.com "Going gray" (ISA 101), ISA "Modern DCS graphics", ISA "PID bumpless transfer".
Q=[
("Which system is mainly used to control assets spread over a wide area, such as pipelines and power grids?",
 ["DCS","SCADA","Safety PLC","Batch controller"],1,"NIST SP 800 82 describes SCADA as a highly distributed system for geographically dispersed assets, with central data acquisition and supervisory control."),
("A DCS is mostly used for:",
 ["Reading electricity meters across a city","Office accounting","Tracking vehicles by satellite","Continuous process control inside one plant or factory area"],3,"DCS controlled systems usually sit within a confined plant area and communicate over local area networks."),
("What does RTU stand for in a SCADA system?",
 ["Remote terminal unit","Real time utility","Redundant transfer unit","Relay test unit"],0,"RTU is a remote terminal unit, also called a remote telemetry unit: a data acquisition and control unit at a remote station."),
("What is the job of the master terminal unit (MTU)?",
 ["To power the field transmitters","To convert 4 to 20 mA to HART","To act as the master, or SCADA server, that communicates with the RTUs","To print shift reports only"],2,"The SCADA server, or MTU, acts as the master in a SCADA system. RTUs and PLCs at the remote sites act as slaves."),
("Which component is a central database that logs process data for trends and analysis?",
 ["HMI","Data historian","Engineering station","I/O server card"],1,"The data historian is a centralized database that logs process information for later trends, reports and analysis."),
("What is the HMI in a control system?",
 ["The hardware and software operators use to monitor and control the process","A field instrument protocol","A type of input card","A backup power supply"],0,"HMI means human machine interface. It shows the process state and lets operators change set points and act on alarms."),
("Which TCP port is registered for Modbus TCP?",
 ["80","4840","20000","502"],3,"Modbus TCP uses port 502. Port 4840 is OPC UA and port 20000 is DNP3."),
("Which TCP port does an OPC UA server normally use?",
 ["102","2404","4840","44818"],2,"OPC UA binary uses port 4840. Port 2404 is IEC 60870 5 104, 102 is Siemens S7 and 44818 is EtherNet/IP."),
("In DNP3, what does a class 0 poll return?",
 ["Only alarms","The current static value of the points","Only high priority events","The device firmware"],1,"Class 0 is static data: the present value of each point, changed or not. Classes 1, 2 and 3 hold buffered events."),
("What is an unsolicited response in DNP3?",
 ["An outstation reports an event without waiting to be polled","A reply with a bad checksum","A message from an unknown device","A repeated poll from the master"],0,"Unsolicited messaging lets an outstation send events on its own, which saves bandwidth and time on slow links."),
("Under ISA 18.2 guidance, what average alarm rate per operator is very likely to be acceptable?",
 ["About 60 per hour","About 30 per hour","About 6 per hour","About 100 per hour"],2,"About 6 alarms per hour, or 1 every 10 minutes, is very likely to be acceptable. About 12 per hour is the maximum manageable."),
("Which priority split is recommended for a system with three alarm priorities?",
 ["33 % low, 33 % medium, 33 % high","5 % low, 15 % medium, 80 % high","50 % low, 25 % medium, 25 % high","80 % low, 15 % medium, 5 % high"],3,"The usual target is about 80 % low, 15 % medium and 5 % high, so that a high priority alarm stays rare and gets attention."),
("What is an alarm flood commonly defined as?",
 ["More than 10 alarms in 10 minutes for one operator","2 alarms in one hour","Any high level alarm in a tank","One alarm that stays active for a day"],0,"More than 10 new alarms in 10 minutes for one operator is the common limit. An alarm active for more than 24 hours is a stale alarm."),
("How should colour be used on a high performance HMI that follows ISA 101 ideas?",
 ["A bright colour for every pipe and vessel","Sparingly, for alarms and abnormal conditions on a mostly gray screen","Never, the screen must be black and white","Red for every running motor"],1,"Muted gray graphics keep normal conditions quiet, so colour stands out when something needs attention."),
("What does bumpless transfer mean when a loop is switched from manual to auto?",
 ["The valve closes first","The set point is reset to zero","The controller output does not jump at the switch","The controller restarts"],2,"The controller output starts from its last manual value, so the valve does not get a sudden step when the mode changes."),
]
assert len(Q)==15 and all(len(o)==4 and 0<=c<4 for _,o,c,_ in Q)
def qhtml():
    out=[]
    for i,(q,o,c,e) in enumerate(Q):
        labs=''.join(f'<label><input type="radio" name="mq{i}" value="{j}">{H.escape(t)}</label>' for j,t in enumerate(o))
        out.append(f'<div class="mq-q" data-c="{c}"><h3>{i+1}. {H.escape(q)}</h3>{labs}<div class="mq-ex"><b>Answer:</b> {H.escape(o[c])}. {H.escape(e)}</div></div>')
    return ''.join(out)
D='https://www.instrumentationblog.in/tools/practice-tests/'
T=dict(sec='practice-tests',slug='dcs-and-scada-quiz',short='15 questions, RTU, historian, ports, alarms, HMI',
 title='DCS and SCADA Quiz: 15 Questions with Answers',
 desc='Free DCS and SCADA quiz: 15 questions on RTU and MTU, historian, HMI, Modbus, OPC UA and DNP3, ISA 18.2 alarm rates and bumpless transfer, with instant score.',
 h1='DCS and SCADA Quiz',
 intro='Test your knowledge of distributed control systems and SCADA. 15 multiple choice questions on system types, RTU and MTU, historian, HMI design, Modbus, OPC UA and DNP3, alarm management and bumpless transfer. Press Check answers to see your score and a short reason for every answer.',
 pills=['15 questions','DCS and SCADA','Instant score','Explanation for each answer'],
 test="(function(){var Q=document.querySelectorAll('#tl-app .mq-q');if(Q.length!==15||document.getElementById('mq-score').textContent!=='0 of 15 answered')return false;for(var i=0;i<15;i++){var c=+Q[i].getAttribute('data-c');Q[i].querySelectorAll('input')[i<12?c:(c+1)%4].checked=true}document.getElementById('mq-check').click();var s=document.getElementById('mq-score').textContent;document.getElementById('mq-reset').click();return s.indexOf('Score: 12 of 15 (80 %)')===0 && document.getElementById('mq-score').textContent==='0 of 15 answered'})()",
css=CSS+'''
.ibuc .mq-q{border:1px solid #dde3ea;border-radius:12px;padding:14px 16px;margin:0 0 12px;background:#fff}
.ibuc .mq-q h3{margin:0 0 8px;font-size:16px;line-height:1.4}
.ibuc .mq-q label{display:block;padding:7px 10px;border-radius:8px;cursor:pointer;margin:3px 0;border:1px solid transparent;line-height:1.4}
.ibuc .mq-q label:hover{background:#f4f7fb}
.ibuc .mq-q input{margin-right:8px}
.ibuc .mq-q.ok{border-color:#1d6f42;background:#f2faf5}.ibuc .mq-q.bad{border-color:#b3261e;background:#fdf3f3}
.ibuc .mq-q label.right{background:#e6f4ea;border-color:#1d6f42;font-weight:600}.ibuc .mq-q label.wrong{background:#fde7e9;border-color:#b3261e}
.ibuc .mq-ex{display:none;margin-top:8px;font-size:14px;color:#3d4655}.ibuc .mq-q.done .mq-ex{display:block}
.ibuc .mq-bar{position:sticky;bottom:8px;display:flex;gap:10px;align-items:center;flex-wrap:wrap;background:#1a2333;color:#fff;border-radius:12px;padding:12px 16px;z-index:5}
.ibuc .mq-bar button{background:#f5c400;color:#1a2333;border:0;border-radius:8px;padding:9px 18px;font-weight:700;cursor:pointer;font-size:14px}
.ibuc .mq-bar button.sec{background:#fff}
.ibuc .mq-score{font-weight:700;font-size:16px}''',
 tool='''<h2>DCS and SCADA Quiz: 15 Questions</h2><p class="tl-small">Choose one answer for each question, then press <b>Check answers</b>. Explanations appear after checking.</p>
'''+qhtml()+'''
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="mq-steps"><li>Answer the questions, then press Check answers.</li></ol></div>
<div class="mq-bar"><button type="button" id="mq-check">Check answers</button><button type="button" class="sec" id="mq-reset">Try again</button><span class="mq-score" id="mq-score">0 of 15 answered</span></div>''',
 how='''<h2>What This DCS and SCADA Quiz Covers</h2>
<p>DCS and SCADA screens can look alike, yet the systems behind them were built for different jobs. A DCS runs the continuous control of one plant over a local network. SCADA supervises sites that may be hundreds of kilometres apart, over radio, cellular or leased links. The quiz covers both, plus the topics they share: operator screens, data history, protocols and alarms.</p>
<h3>DCS and SCADA side by side</h3>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Point</th><th>DCS</th><th>SCADA</th></tr></thead><tbody>
<tr><td>Area</td><td>One plant or factory</td><td>Wide area, many remote sites</td></tr>
<tr><td>Network</td><td>Local area network</td><td>Wide area: radio, cellular, satellite, leased line</td></tr>
<tr><td>Field units</td><td>Controllers with I/O cards</td><td>RTUs and PLCs</td></tr>
<tr><td>Main job</td><td>Closed loop process control</td><td>Data acquisition and supervisory control</td></tr>
<tr><td>Typical use</td><td>Refinery, chemical plant, power station</td><td>Pipeline, water network, power grid</td></tr>
</tbody></table></div>
<p>In both systems the loop should keep running if the operator screen fails, because control lives in the controller, PLC or RTU and not in the HMI. The border is also less sharp than it was: large plants mix PLCs, a DCS and SCADA software on one network.</p>
<h3>Protocol ports to remember</h3>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Protocol</th><th>TCP port</th><th>Where you meet it</th></tr></thead><tbody>
<tr><td>Modbus TCP</td><td>502</td><td>PLCs, meters, drives, gateways</td></tr>
<tr><td>IEC 60870 5 104</td><td>2404</td><td>Substations and RTUs</td></tr>
<tr><td>OPC UA</td><td>4840</td><td>Links between control systems and software</td></tr>
<tr><td>DNP3</td><td>20000</td><td>Power and water utilities</td></tr>
</tbody></table></div>
<p>These ports matter when you write firewall rules. NIST advises a DMZ so that no traffic passes directly between the office network and the control network. It also ranks the security goals of a control system as availability first, then integrity, then confidentiality.</p>
<h3>Worked example: alarm rate</h3>
<p>An operator receives 288 alarms in a 24 hour day. That is 288 &divide; 24 = 12 alarms per hour, or 2 every 10 minutes. The ISA 18.2 table calls 6 per hour very likely to be acceptable and 12 per hour the maximum manageable, so this station is at its limit. The quiz itself is scored in the same simple way:</p>
<div class="ibuc-fbox">Score (%) = correct answers &divide; 15 &times; 100<br>12 &divide; 15 &times; 100 = 80 %</div>
<p>A score of 80 % or more is rated Excellent, 60 % to 79 % is Good, and anything lower means it is worth reading the explanations and trying again.</p>
<div class="ibuc-key"><b>Key insight:</b> start alarm clean up with the ten most frequent alarms. A few badly set points often create a large share of the total, so fixing them cuts the rate fast without touching the rest.</div>
<p>For more practice take the <a href="'''+D+'''plc-and-signals-quiz/">PLC and signals quiz</a> and the <a href="'''+D+'''hart-and-modbus-quiz/">HART and Modbus quiz</a>. When a link fails, use the <a href="https://www.instrumentationblog.in/tools/troubleshooting/modbus-communication-fault-finder/">Modbus communication fault finder</a>, and look up alarm tags in the <a href="https://www.instrumentationblog.in/tools/instrument-tags/alarm-abbreviations/">alarm abbreviations list</a>.</p>''',
 faq=[('What is the main difference between DCS and SCADA?','A DCS controls a continuous process inside one plant over a local network. SCADA supervises and collects data from sites spread over a wide area, using RTUs or PLCs at each site.'),
      ('What is the difference between an RTU and a PLC?','Both read inputs and drive outputs. An RTU is built for remote sites and long distance communication, while a PLC was first designed for fast logic control in a factory. Modern PLCs are often used as RTUs.'),
      ('What does a SCADA historian do?','It stores time stamped process data in a central database so that engineers can plot trends, build reports and study events.'),
      ('Which port does DNP3 use?','DNP3 uses port 20000. Modbus TCP uses 502, OPC UA uses 4840 and IEC 60870 5 104 uses 2404.'),
      ('How many alarms per hour can one operator handle?','ISA 18.2 guidance treats an average of about 6 per hour as very likely to be acceptable and about 12 per hour as the maximum manageable.')],
 ymal=('scada-and-dcs-questions-answers','SCADA and DCS questions and answers'),
 js=r'''(function(){var A=document.getElementById('tl-app'),Qs=[].slice.call(A.querySelectorAll('.mq-q')),sc=document.getElementById('mq-score'),st=document.getElementById('mq-steps'),n=Qs.length;
function upd(){var a=Qs.filter(function(q){return q.querySelector('input:checked')}).length;if(!Qs[0].classList.contains('done'))sc.textContent=a+' of '+n+' answered'}
A.addEventListener('change',upd);
document.getElementById('mq-check').addEventListener('click',function(){var s=0,miss=[],un=0;Qs.forEach(function(q,i){var c=q.getAttribute('data-c'),ch=q.querySelector('input:checked'),L=q.querySelectorAll('label');q.classList.add('done');q.classList.remove('ok','bad');[].forEach.call(L,function(l){l.classList.remove('right','wrong')});L[c].classList.add('right');
 if(ch&&ch.value===c){s++;q.classList.add('ok')}else{q.classList.add('bad');miss.push(i+1);if(ch)L[ch.value].classList.add('wrong');else un++}});
 var p=Math.round(s/n*100),r=p>=80?'Excellent':p>=60?'Good, review the explanations':'Keep practising';sc.textContent='Score: '+s+' of '+n+' ('+p+' %) '+r;
 st.innerHTML='<li>Correct answers: '+s+' of '+n+(un?' ('+un+' left blank)':'')+'</li><li>Score = '+s+' &divide; '+n+' &times; 100 = '+p+' %</li><li>Rating: '+r+' (80 % or more Excellent, 60 % or more Good)</li>'+(miss.length?'<li>Review questions: '+miss.join(', ')+'</li>':'<li>All answers correct</li>');
 if(window.gtag)gtag('event','quiz_complete',{quiz:'dcs-and-scada-quiz',score:p})});
document.getElementById('mq-reset').addEventListener('click',function(){Qs.forEach(function(q){q.classList.remove('done','ok','bad');[].forEach.call(q.querySelectorAll('label'),function(l){l.classList.remove('right','wrong')});[].forEach.call(q.querySelectorAll('input'),function(i){i.checked=false})});st.innerHTML='<li>Answer the questions, then press Check answers.</li>';upd();if(A.scrollIntoView&&window.scrollY>A.offsetTop)A.scrollIntoView()});})();''')
