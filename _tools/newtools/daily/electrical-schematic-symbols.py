from tools_logic import CSS
import json
# Symbol names follow IEC 60617 as printed by the IEC graphical symbol library (S00227 make contact, S00229 break
# contact), the Siemens "Graphic symbols for electrical circuit diagrams" sheet (IEC/DIN codes 07 02 01, 07 02 03,
# 07 02 04, 07 07 02, 07 07 04, 07 15 07, 07 15 21, 06 08 01, 04 02 01, slow operating / slow releasing relay,
# "delayed action, movement from arc towards its centre") and TLC Direct's BS EN 60617 symbol tables.
# Letter codes: IEC 81346-2 classes as summarised by Industrial Monitor Direct (B, F, K, M, P, Q, S, T, X);
# capacitor C from the older IEC 750 list on the same page.
def L(x1,y1,x2,y2,d=False): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"'+(' stroke-dasharray="3 3"' if d else '')+'/>'
W=L(34,0,34,22)+L(34,48,34,70)
NO=L(34,0,34,22)+L(34,70,34,48)+L(34,48,22,24)
NC=L(34,0,34,22)+L(34,22,44,22)+L(34,70,34,48)+L(34,48,46,20)
PUSH='<polyline points="14,28 10,28 10,44 14,44"/>'
COIL='<rect x="20" y="22" width="28" height="26"/>'
S=[
('no','Make contact (normally open)','Contacts','Takes its device letter, for example K1','K','A moving blade drawn open and leaning away from the fixed contact. IEC 60617 symbol S00227, the general switch symbol.','Auxiliary contacts of relays and contactors that close when the coil is energised.',NO),
('nc','Break contact (normally closed)','Contacts','Takes its device letter, for example K1','K','The blade crosses to a short hook on the fixed contact, so the circuit is closed at rest. IEC 60617 symbol S00229.','Interlocks, fail safe trips and any circuit that must be live until the device operates.',NC),
('co','Change over contact','Contacts','Takes its device letter, for example K1','K','One moving blade and two fixed contacts: it rests on the break side and moves to the make side. Drawn as break before make.','Selecting between two circuits, such as run and fault lamps from one relay.',
 L(46,0,46,24)+L(22,0,22,26)+L(34,70,34,48)+L(34,48,47,23)),
('pbno','Push button, make contact (start)','Manual switches','S','S','A make contact with a dashed line to the push operator, drawn like a square bracket. Non latching: it springs back when released.','Start buttons and reset buttons.',NO+L(28,36,10,36,True)+PUSH),
('pbnc','Push button, break contact (stop)','Manual switches','S','S','A break contact with a dashed line to the push operator. Pressing it opens the circuit.','Stop buttons wired in series with the holding circuit.',NC+L(40,34,10,34,True)+'<polyline points="14,26 10,26 10,42 14,42"/>'),
('estop','Emergency stop push button','Manual switches','S','S','A break contact operated by a mushroom head push operator, drawn as a half circle on the operator. The head latches until it is turned or pulled to reset.','Emergency stop circuits and safety relay inputs.',NC+L(40,34,12,34,True)+'<path d="M12,24 A10,10 0 0 0 12,44 Z"/>'),
('sel','Selector switch (turn, latching)','Manual switches','S','S','A make contact with a dashed line to a turn operator, drawn as a line with its ends bent in opposite directions. It stays in the selected position.','Hand off auto and local remote selectors.',NO+L(28,36,10,36,True)+'<polyline points="6,28 10,28 10,44 14,44"/>'),
('lsno','Position (limit) switch, make contact','Sensors','B','B','A make contact with a small triangle on the blade, which shows it is moved by a cam or the machine itself, not by hand.','End of travel, door and valve position switches.',NO+'<polygon points="27,35 18,37 23,43"/>'),
('lsnc','Position (limit) switch, break contact','Sensors','B','B','A break contact with the same small triangle on the blade. It opens when the machine reaches the position.','Over travel limits that must stop a drive.',NC+'<polygon points="41,33 50,35 44,41"/>'),
('coil','Relay or contactor coil','Coils and timers','K (Q for a power contactor)','K','A rectangle, the general symbol for an operating device. Terminals A1 and A2 are marked beside it.','Relays, contactors and solenoid operated devices.',W+COIL),
('ondly','Timer coil, on delay (slow operating)','Coils and timers','K','K','A coil rectangle with a second small box carrying a cross: the relay operates after a set delay and releases at once.','Star delta change over, delayed starts and alarm delays.',
 L(36,0,36,22)+L(36,48,36,70)+'<rect x="24" y="22" width="26" height="26"/><rect x="10" y="22" width="14" height="26"/>'+L(10,22,24,48)+L(24,22,10,48)),
('offdly','Timer coil, off delay (slow releasing)','Coils and timers','K','K','A coil rectangle with a second small box filled solid: the relay operates at once and releases after a set delay.','Fan run on after stop and delayed release of brakes.',
 L(36,0,36,22)+L(36,48,36,70)+'<rect x="24" y="22" width="26" height="26"/><rect x="10" y="22" width="14" height="26" class="es-f"/>'),
('tcon','Make contact, delayed on closing','Coils and timers','K','K','A make contact with an arc (parachute) on the blade. The delay acts in the direction from the arc towards its centre, here on closing.','The delayed contact of an on delay timer.',NO+L(28,36,18,36)+'<path d="M20,27 A10,10 0 0 0 20,45"/>'),
('tcoff','Make contact, delayed on opening','Coils and timers','K','K','A make contact with the arc turned the other way, so the delay acts when the contact opens again.','The delayed contact of an off delay timer.',NO+L(28,36,12,36)+'<path d="M10,27 A10,10 0 0 1 10,45"/>'),
('kmain','Contactor main contact','Power and protection','Q (K in control circuits)','Q','A make contact with a small half circle on the fixed contact, the mark for a contactor function. Usually drawn three times for the three phases.','Switching motors, heaters and other power loads.',NO+'<path d="M29,22 A5,5 0 0 0 39,22"/>'),
('cb','Circuit breaker','Power and protection','Q (F when it is the protective device)','Q','A make contact with a small cross on the fixed contact, the circuit breaker function mark.','MCBs, MCCBs and motor protection circuit breakers.',NO+L(30,18,38,26)+L(38,18,30,26)),
('fuse','Fuse','Power and protection','F','F','A narrow rectangle with the conductor drawn straight through it.','Short circuit protection of circuits and control transformers.',L(34,0,34,70)+'<rect x="27" y="14" width="14" height="42"/>'),
('ol','Thermal overload relay (heater element)','Power and protection','F','F','A rectangle with a stepped line through it, the actuating device of a thermal relay, placed in each motor phase.','Motor overload protection after the contactor.',L(34,0,34,22)+L(34,48,34,70)+COIL+'<polyline points="34,22 34,29 27,29 27,41 34,41 34,48"/>'),
('olnc','Thermal overload contact (break)','Power and protection','F','F','A break contact linked by a dashed line to the thermal mark. It opens when the overload trips and drops out the contactor coil.','The trip contact in series with the contactor coil.',NC+L(40,34,14,34,True)+'<polyline points="6,40 6,30 14,30 14,40"/>'),
('motor','Three phase motor','Machines and supply','M','M','A circle with the letter M and 3~ for three phase alternating current. The machine general symbol uses M for motor and G for generator.','Induction motors on power circuits.',L(34,0,34,22)+'<circle cx="34" cy="40" r="18"/><text x="34" y="42" class="es-t">M</text><text x="34" y="53" class="es-s">3~</text>'),
('tr','Transformer, two windings','Machines and supply','T','T','Two overlapping circles, one for each winding.','Control transformers and voltage transformers.',L(34,0,34,14)+L(34,56,34,70)+'<circle cx="34" cy="26" r="12"/><circle cx="34" cy="44" r="12"/>'),
('lamp','Signal lamp','Machines and supply','P','P','A circle with a cross. A colour code such as RD, YE or GN may be written beside it.','Run, fault and power on indication.',L(34,0,34,23)+L(34,47,34,70)+'<circle cx="34" cy="35" r="12"/>'+L(25.5,26.5,42.5,43.5)+L(42.5,26.5,25.5,43.5)),
('earth','Earth (ground)','Machines and supply','none, marked PE or E','','A vertical line ending in three horizontal lines that get shorter.','Earth connections and reference points.',L(34,0,34,40)+L(20,40,48,40)+L(25,47,43,47)+L(30,54,38,54)),
('pe','Protective earth','Machines and supply','none, marked PE','','The earth symbol drawn inside a circle.','Connection of exposed metal parts to the protective earth conductor.',L(34,0,34,28)+'<circle cx="34" cy="44" r="16"/>'+L(24,40,44,40)+L(28,46,40,46)+L(31,52,37,52)),
('cap','Capacitor','Machines and supply','C (IEC 750 code)','C','Two short parallel plates across the conductor.','Power factor correction and motor start capacitors.',L(34,0,34,30)+L(22,30,46,30)+L(22,40,46,40)+L(34,40,34,70)),
('term','Terminal','Machines and supply','X','X','A small open circle on the conductor. A terminal strip is drawn as a row of them with the strip name, for example X1.','Field wiring terminals in a panel.',L(34,0,34,30)+L(34,40,34,70)+'<circle cx="34" cy="35" r="5"/>'),
]
assert len(S)==26 and len(set(s[0] for s in S))==26
DATA=json.dumps([dict(id=a,n=b,g=c,l=d,k=e,d=f,u=g,s=h) for a,b,c,d,e,f,g,h in S])
CATS=['All','Contacts','Manual switches','Sensors','Coils and timers','Power and protection','Machines and supply']

T=dict(sec='pid-symbols',slug='electrical-schematic-symbols',short='IEC 60617 contacts, coils, protection, motors',
 title='Electrical Schematic Symbols Chart (IEC 60617) with Letter Codes',
 desc='Free electrical schematic symbols chart to IEC 60617: contacts, push buttons, coils, timers, fuses, breakers, overloads and motors with IEC 81346 letter codes.',
 h1='Electrical Schematic Symbols (IEC 60617)',
 intro='Search or filter 26 common IEC 60617 control circuit symbols: contacts, push buttons, limit switches, relay and timer coils, fuses, breakers, overloads, motors, lamps and earth. Click a symbol to see how it is drawn, what it is used for and the IEC 81346 letter code it carries on a drawing.',
 pills=['26 IEC 60617 symbols','IEC 81346 letter codes','Search and filter','How each one is drawn'],
 test="document.getElementById('es-name').textContent==='Push button, break contact (stop)' && document.getElementById('es-code').textContent==='S' && document.querySelectorAll('#es-grid .es-c').length===26 && document.querySelector('#es-grid .es-c.on .es-n').textContent==='Push button, break contact (stop)'",
 css=CSS+'''
.ibuc .es-cats{display:flex;gap:6px;flex-wrap:wrap;margin:0 0 12px}
.ibuc .es-cats button{background:#fff;border:1.5px solid #c9dcf8;border-radius:999px;padding:5px 12px;font-size:13px;font-weight:700;cursor:pointer;color:#13275e}
.ibuc .es-cats button.on{background:#1e63b8;border-color:#1e63b8;color:#fff}
.ibuc .es-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(118px,1fr));gap:10px;margin:0 0 14px}
.ibuc .es-c{border:1.5px solid #d8e2f2;border-radius:12px;background:#fff;padding:8px 6px;cursor:pointer;text-align:center;font:inherit;color:#13275e}
.ibuc .es-c:hover{border-color:#1e63b8}.ibuc .es-c.on{border-color:#1e63b8;background:#eaf2fe;box-shadow:0 0 0 2px #c9dcf8}
.ibuc .es-c svg{width:56px;height:66px;display:block;margin:0 auto 4px}
.ibuc .es-n{display:block;font-size:12.5px;line-height:1.25;font-weight:700}
.ibuc .es-k{display:inline-block;margin-top:4px;font:700 12px Consolas,Menlo,monospace;background:#fff4e0;color:#a8620a;border-radius:6px;padding:1px 6px}
.ibuc .es-svg line,.ibuc .es-svg polyline,.ibuc .es-svg path,.ibuc .es-svg rect,.ibuc .es-svg circle,.ibuc .es-svg polygon{stroke:#13275e;stroke-width:2;fill:none;stroke-linecap:round}
.ibuc .es-svg .es-f{fill:#13275e}.ibuc .es-svg text{stroke:none;fill:#13275e;text-anchor:middle;font-family:Arial,sans-serif}
.ibuc .es-svg .es-t{font-size:16px;font-weight:700}.ibuc .es-svg .es-s{font-size:10px}
.ibuc .es-d{display:flex;gap:16px;align-items:flex-start;flex-wrap:wrap;border:1.5px solid #c9dcf8;border-radius:14px;padding:12px;margin:0 0 14px;background:#fbfdff}
.ibuc .es-d svg{width:110px;height:128px;flex:0 0 auto}
.ibuc .es-d .es-dt{flex:1 1 240px;min-width:0}
.ibuc .es-d h3{margin:0 0 6px;font-size:18px}
.ibuc #es-tab td{vertical-align:top}''',
 tool='''<div class="ibuc-field"><label for="es-q">Search symbols</label><input type="text" id="es-q" placeholder="for example timer, fuse, stop, K" autocomplete="off"></div>
<div class="es-cats" id="es-cats">'''+''.join(f'<button type="button" data-g="{c}"'+(' class="on"' if c=='All' else '')+f'>{c}</button>' for c in CATS)+'''</div>
<div class="es-d" id="es-d"><svg class="es-svg" id="es-big" viewBox="0 0 60 70" role="img" aria-label="Selected symbol"></svg><div class="es-dt"><h3 id="es-name"></h3>
<div class="ibuc-out"><div class="ibuc-o main"><span>Letter code (IEC 81346)</span><b id="es-code"></b></div><div class="ibuc-o"><span>Group</span><b id="es-grp"></b></div></div>
<p id="es-draw"></p><p id="es-use" class="tl-small"></p></div></div>
<div class="es-grid" id="es-grid"></div>
<p class="tl-small" id="es-cnt"></p>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="es-steps"></ol></div>
<div class="ibuc-tw"><table class="ibuc-t" id="es-tab"><thead><tr><th>Symbol</th><th>Group</th><th>Letter code</th><th>Typical use</th></tr></thead><tbody></tbody></table></div>''',
 how='''<h2>How to Read IEC Electrical Schematic Symbols</h2>
<p>IEC 60617 is the international library of graphical symbols for electrical diagrams, and most European, Indian and Asian control panel drawings use it. Symbols are drawn in the de energised, unoperated state: a make contact is shown open and a break contact is shown closed, whatever the machine is doing. In the IEC library the make contact is symbol S00227 (earlier IEC 617 number 07 02 01) and the break contact is S00229 (07 02 03).</p>
<p>Each symbol is built from a few parts. The basic element (contact, coil, circle) says what the device is. A function mark on the fixed contact says what kind of switching device it is: a half circle for a contactor, a cross for a circuit breaker. An operator joined by a dashed line says how it is moved: a bracket for a push button, a mushroom head for an emergency stop, a small triangle for a position switch, an arc for a time delay.</p>
<h3>Letter codes on the drawing</h3>
<p>Next to every symbol is a reference designation such as K1 or S2. Under IEC 81346 2 the letter is chosen by what the object does, not by what it is called:</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Letter</th><th>Class of object</th><th>Typical devices</th></tr></thead><tbody>
<tr><td>B</td><td>turns a variable into a signal</td><td>sensors, position switches, transmitters</td></tr>
<tr><td>F</td><td>direct protection</td><td>fuses, overload relays, protective breakers</td></tr>
<tr><td>K</td><td>processing signals</td><td>relays, timers, control contactors, PLCs</td></tr>
<tr><td>M</td><td>mechanical energy</td><td>motors, actuators</td></tr>
<tr><td>P</td><td>presenting information</td><td>signal lamps, meters, HMIs, horns</td></tr>
<tr><td>Q</td><td>switching energy</td><td>contactors, circuit breakers, disconnectors</td></tr>
<tr><td>S</td><td>manual operation</td><td>push buttons, selector switches</td></tr>
<tr><td>T</td><td>energy conversion</td><td>transformers, power supplies</td></tr>
<tr><td>X</td><td>connection</td><td>terminals, plugs and sockets</td></tr>
</tbody></table></div>
<p>Older drawings made to IEC 750 use similar letters, for example C for a capacitor, H for a signal lamp and K for every contactor and relay, so you will see both styles in the field.</p>
<h3>Worked example</h3>
<p>In a direct on line starter the stop button is the first item in the control circuit. Select <b>Push button, break contact (stop)</b> in the tool: it is a break contact joined by a dashed line to a push operator, drawn closed because the button is at rest, and it carries the letter S, for example S1. Pressing it opens the circuit and drops out the contactor coil K1 (or Q1 if the contactor is classed as switching power). The overload contact F2 is drawn in series with it, and the start button S2 is a make contact in parallel with the K1 holding contact.</p>
<div class="ibuc-key"><b>Key insight:</b> a contact symbol never has its own letter. It always takes the letter and number of the coil or device that moves it, so every contact marked K1 changes state when coil K1 is energised. Find the coil first, then follow its contacts.</div>
<p>For the instrument side of the same drawing set see the <a href="https://www.instrumentationblog.in/tools/pid-symbols/p-and-id-instrument-symbols/">P&amp;ID instrument symbols</a> and <a href="https://www.instrumentationblog.in/tools/pid-symbols/p-and-id-valve-symbols/">P&amp;ID valve symbols</a>. For contactor ratings use the <a href="https://www.instrumentationblog.in/tools/electrical-selection/contactor-utilization-categories/">contactor utilization categories</a>, and for North American relay numbers the <a href="https://www.instrumentationblog.in/tools/electrical-selection/ansi-device-numbers/">ANSI device numbers</a>.</p>''',
 faq=[('What is IEC 60617?','The IEC standard database of graphical symbols for electrical diagrams. It covers contacts, coils, switches, protective devices, machines and many more, each with an S number such as S00227 for the make contact.'),
      ('How is a normally closed contact drawn in IEC symbols?','As a break contact: the moving blade crosses to a short hook on the fixed contact, so it is shown closed in the de energised state.'),
      ('What letter is used for a contactor in IEC drawings?','K under IEC 750 and for control duty; under IEC 81346 2 a contactor that switches power is often given Q, for example Q1.'),
      ('What is the symbol for an on delay timer?','A coil rectangle with an extra small box carrying a cross. Its delayed contacts have an arc (parachute) on the blade showing the delayed direction.'),
      ('What does the letter S mean on a schematic?','A manually operated device such as a push button, emergency stop or selector switch, for example S1 for a stop button.')],
 ymal=('no-and-nc-contacts','NO and NC contacts: symbols and fail safe wiring'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},D='''+DATA+''',cur='pbnc',grp='All';
function sv(s,cls){return '<svg class="es-svg" viewBox="0 0 60 70" aria-hidden="true">'+s+'</svg>'}
$('es-grid').innerHTML=D.map(function(o){return '<button type="button" class="es-c" data-id="'+o.id+'" data-g="'+o.g+'" data-s="'+(o.n+' '+o.g+' '+o.l+' '+o.d+' '+o.u).toLowerCase()+'">'+sv(o.s)+'<span class="es-n">'+o.n+'</span><span class="es-k">'+(o.k||'PE')+'</span></button>'}).join('');
$('es-tab').querySelector('tbody').innerHTML=D.map(function(o){return '<tr data-id="'+o.id+'"><td><b>'+o.n+'</b></td><td>'+o.g+'</td><td>'+o.l+'</td><td>'+o.u+'</td></tr>'}).join('');
function show(){var o=D.filter(function(x){return x.id===cur})[0];$('es-big').innerHTML=o.s;$('es-name').textContent=o.n;$('es-code').textContent=o.k||'PE';$('es-grp').textContent=o.g;
 $('es-draw').textContent=o.d;$('es-use').textContent='Typical use: '+o.u;
 Array.prototype.forEach.call(document.querySelectorAll('#es-grid .es-c'),function(b){b.classList.toggle('on',b.getAttribute('data-id')===cur)});
 Array.prototype.forEach.call(document.querySelectorAll('#es-tab tbody tr'),function(r){r.style.background=r.getAttribute('data-id')===cur?'#fff4e0':''});
 var st=['Symbol chosen: '+o.n+' (group: '+o.g+')','How it is drawn: '+o.d,'Letter code on the drawing: '+o.l+(o.k?', so the first device of this kind is '+o.k+'1':'')];
 $('es-steps').innerHTML=st.map(function(x){return '<li>'+x+'</li>'}).join('')}
function filt(){var q=$('es-q').value.trim().toLowerCase(),n=0;Array.prototype.forEach.call(document.querySelectorAll('#es-grid .es-c'),function(b){var ok=(grp==='All'||b.getAttribute('data-g')===grp)&&(!q||b.getAttribute('data-s').indexOf(q)>=0);b.style.display=ok?'':'none';if(ok)n++});
 $('es-cnt').textContent='Showing '+n+' of '+D.length+' symbols'}
Array.prototype.forEach.call(document.querySelectorAll('#es-grid .es-c'),function(b){b.addEventListener('click',function(){cur=b.getAttribute('data-id');show()})});
Array.prototype.forEach.call(document.querySelectorAll('#es-tab tbody tr'),function(r){r.style.cursor='pointer';r.addEventListener('click',function(){cur=r.getAttribute('data-id');show();$('es-d').scrollIntoView({block:'nearest'})})});
Array.prototype.forEach.call(document.querySelectorAll('#es-cats button'),function(b){b.addEventListener('click',function(){grp=b.getAttribute('data-g');Array.prototype.forEach.call(document.querySelectorAll('#es-cats button'),function(x){x.classList.toggle('on',x===b)});filt()})});
$('es-q').addEventListener('input',filt);filt();show();})();''')
