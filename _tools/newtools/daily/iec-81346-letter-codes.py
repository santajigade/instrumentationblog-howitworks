from tools_logic import CSS
import json
# IEC 81346-2:2019 Table 1 entry classes (code, class name, definition in short) as read from the published sample of the standard
C1=[('B','Sensing object','Picks up information and provides a representation of it'),
('C','Storing object','Stores something (energy, matter or information) for later retrieval'),
('E','Emitting object','Emits energy, for example heat or light'),
('F','Protecting object','Protects against dangerous or undesirable conditions'),
('G','Generating object','Provides a controllable flow (energy, matter or signals)'),
('H','Matter processing object','Treats matter'),
('K','Information processing object','Treats input signals and gives an appropriate output'),
('M','Driving object','Provides mechanical movement or force'),
('N','Covering object','Encloses another object partly or fully'),
('P','Presenting object','Provides perceptible information'),
('Q','Controlling object','Controls access or flow'),
('R','Restricting object','Restricts or stabilises'),
('S','Human interaction object','Detects a human action and gives an appropriate response'),
('T','Transforming object','Transforms energy, matter or signals'),
('U','Holding object','Holds other objects in place'),
('W','Guiding object','Leads something from one place to another'),
('X','Interfacing object','Interfaces an object to another')]
# Table 2 subclasses for B and C (code, preferred term, examples where given)
C2=[('BA','Electric potential sensing object',''),('BB','Resistivity sensing object',''),('BC','Electric current sensing object',''),
('BD','Density sensing object',''),('BE','Field sensing object',''),('BF','Flow sensing object','Flow sensor, flow switch, flow transmitter'),
('BG','Physical dimension sensing object','Position sensor, end stop, rotary encoder, laser distance sensor, radar'),
('BH','Energy sensing object',''),('BJ','Power sensing object',''),('BK','Time sensing object',''),
('BL','Level sensing object','Level sensor, level switch, level transmitter'),('BM','Humidity sensing object',''),
('BP','Pressure sensing object','Absolute, differential and relative pressure sensor, switch or transmitter, manometer'),
('BQ','Concentration sensing object','Gas detector, smoke detector, turbidity sensor, CO and CO2 sensor'),
('BR','Radiation sensing object',''),('BS','Time rating object','Speed sensor, tachometer, frequency transmitter, accelerometer, seismic switch'),
('BT','Temperature sensing object','Temperature detector, sensor, switch or transmitter'),('BU','Multi quantity sensing object',''),
('BW','Force sensing object',''),('BX','Audio visual sensing object',''),('BY','Information sensing object',''),('BZ','Incident sensing object',''),
('CA','Capacitive storing object',''),('CB','Inductive storing object',''),('CC','Electrochemical storing object',''),
('CF','Information storing object',''),('CL','Open stationary storing object',''),('CM','Enclosed stationary storing object','Box, cabinet, cupboard, tank'),
('CN','Moveable storing object',''),('CP','Thermal energy storing object',''),('CQ','Mechanical energy storing object','')]
NOTUSED='AIO'; RES='DJLVYZ'
ROWS=''.join(f'<tr data-c="{c}"><td><b>{c}</b></td><td>{n}</td><td>{d}</td></tr>' for c,n,d in C1)
ROWS2=''.join(f'<tr data-c="{c}"><td><b>{c}</b></td><td>{n}</td><td>{e or "See the standard"}</td></tr>' for c,n,e in C2)
DATA=json.dumps(dict(M={c:[n,d] for c,n,d in C1},S={c:[n,e] for c,n,e in C2},NU=NOTUSED,RS=RES))
T=dict(sec='instrument-tags',slug='iec-81346-letter-codes',short='IEC 81346 2 class codes, BT, BP, BL, CM',
 title='IEC 81346 Letter Codes: Class Code Decoder and Table (2019)',
 desc='Free IEC 81346 letter codes decoder: type a code like BT1 or CM and see its 81346 2 class, subclass, examples and the full 2019 class letter table.',
 h1='IEC 81346 Letter Codes',
 intro='Type a reference designation letter code such as BT1, BP or CM2, or click a class letter. The decoder shows the IEC 81346 2:2019 class and subclass, the typical objects in that class and highlights the row in the tables below.',
 pills=['IEC 81346 2:2019','17 entry classes','B and C subclasses','Searchable table'],
 test="document.getElementById('ic-main').textContent.trim()==='Sensing object' && document.getElementById('ic-sub').textContent.trim()==='Temperature sensing object' && document.getElementById('ic-num').textContent.trim()==='1' && document.querySelectorAll('#ic-t1 tbody tr').length===17",
 css=CSS+'''
.ibuc .ic-keys{display:flex;gap:6px;flex-wrap:wrap;margin:0 0 12px}
.ibuc .ic-keys button{width:40px;border:1px solid #9fb2d6;border-radius:8px;background:#f4f7fc;padding:6px 0;font:700 15px Consolas,Menlo,monospace;cursor:pointer;color:#13275e}
.ibuc .ic-keys button.on{background:#1e63b8;border-color:#1e63b8;color:#fff}
.ibuc .ic-t tr.cur td{background:#fff4e0;font-weight:700}
.ibuc .ic-t tr.hid{display:none}''',
 tool='''<div class="tl-row"><label for="ic-in" style="font-weight:700">Letter code</label><input type="text" id="ic-in" value="BT1" maxlength="20" autocomplete="off" spellcheck="false" aria-label="IEC 81346 letter code"></div>
<div class="tl-ex">Examples: <button type="button">BT1</button><button type="button">BP2</button><button type="button">BL3</button><button type="button">BQ1</button><button type="button">CM1</button><button type="button">Q5</button><button type="button">MA1</button></div>
<div class="ic-keys" id="ic-keys"></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Entry class</span><b id="ic-main"></b></div><div class="ibuc-o"><span>Subclass</span><b id="ic-sub"></b></div><div class="ibuc-o"><span>Number</span><b id="ic-num"></b></div><div class="ibuc-o"><span>Typical objects</span><b id="ic-ex" style="font-size:15px"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="ic-steps"></ol></div>
<div class="tl-row"><label for="ic-q" style="font-weight:700">Search tables</label><input type="text" id="ic-q" value="" placeholder="for example pressure, tank, motor" autocomplete="off" aria-label="Search the class tables"></div>
<h3>Table 1: entry classes (first letter)</h3>
<div class="ibuc-tw"><table class="ibuc-t ic-t" id="ic-t1"><thead><tr><th>Code</th><th>Class</th><th>Definition (short)</th></tr></thead><tbody>'''+ROWS+'''</tbody></table></div>
<h3>Table 2: subclasses of B and C (second letter)</h3>
<div class="ibuc-tw"><table class="ibuc-t ic-t" id="ic-t2"><thead><tr><th>Code</th><th>Subclass</th><th>Examples</th></tr></thead><tbody>'''+ROWS2+'''</tbody></table></div>''',
 how='''<h2>How IEC 81346 Letter Codes Work</h2>
<p>IEC 81346 is the international series for structuring plants and building reference designations. Part 2 (IEC 81346 2:2019, edition 2) defines the letter codes that say what kind of object a designation points to. The letter code is chosen from the purpose or task of the object, not from how it is built: the standard says a class is defined by its definition only, and users should not rely on the class name or the examples alone.</p>
<p>A code has a first letter for the entry class (Table 1 of the standard) and can have a second letter for the subclass (Table 2). A number follows to tell identical objects apart, so BT1 and BT2 are two temperature sensing objects. The rules for joining codes into a full reference designation, including the prefix signs for each aspect, are in IEC 81346 1.</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Part of code</th><th>Example in BT1</th><th>Meaning</th></tr></thead><tbody>
<tr><td>First letter (entry class)</td><td>B</td><td>Sensing object</td></tr>
<tr><td>Second letter (subclass)</td><td>T</td><td>Temperature sensing object</td></tr>
<tr><td>Number</td><td>1</td><td>First object of that kind in the same parent</td></tr>
</tbody></table></div>
<p>In the 2019 edition the letters A, I and O shall not be used as class codes, and D, J, L, V, Y and Z are reserved for future standardization. This is different from the older 2009 edition, so old drawings can use letters in another way. Always check which edition a project specification names.</p>
<h3>Worked example</h3>
<p>The code BT1 is split into B, T and the number 1. B is the entry class sensing object, which picks up information and gives a representation of it. BT is the subclass temperature sensing object, which covers temperature detectors, sensors, switches and transmitters. So BT1 is the first temperature sensor or transmitter in that part of the plant. The tool opens with this example.</p>
<p>For instrumentation the B subclasses are the most used: BF for flow, BL for level, BP for pressure, BT for temperature, BQ for gas and smoke detectors and BG for position sensors and encoders. A tank or cabinet that encloses and stores matter is CM.</p>
<div class="ibuc-key"><b>Key insight:</b> pick the class from what the object does in the system. A thermostat that switches heating on and off still senses temperature, so it belongs in class B (BT), not in a switching class.</div>
<p>Process plants often use the ISA 5.1 tag style instead; decode those with the instrument tag tools in the <a href="https://www.instrumentationblog.in/tools/">free tools hub</a>. Power plants that use KKS identification can decode their codes with the <a href="https://www.instrumentationblog.in/tools/instrument-tags/kks-code-decoder/">KKS code decoder</a>.</p>''',
 faq=[('What is IEC 81346?','An international standard series for structuring systems and for giving every object a reference designation. Part 1 gives the rules and Part 2 gives the class letter codes.'),
      ('What does BT mean in IEC 81346?','BT is a temperature sensing object, such as a temperature sensor, switch or transmitter, in IEC 81346 2:2019.'),
      ('What does B mean in IEC 81346 2?','B is the entry class sensing object: an object that picks up information and provides a representation of it.'),
      ('Which letters are not used in IEC 81346 2:2019?','A, I and O shall not be used as class codes. D, J, L, V, Y and Z are reserved for future standardization.'),
      ('Is IEC 81346 2:2019 the same as the 2009 edition?','No. Edition 2 from 2019 replaced the 2009 edition and changed the class structure, so check which edition your project uses.')],
 ymal=('instrument-tag-numbering-isa-5-1','Instrument Tag Numbering: ISA 5.1 Letter Table and Examples'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},D='''+DATA+r''';
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function hl(code){Array.prototype.forEach.call(document.querySelectorAll('.ic-t tbody tr'),function(r){var c=r.getAttribute('data-c');r.className=(c===code||(code&&code.length===2&&c===code.charAt(0)))?'cur':''});filt()}
function filt(){var q=$('ic-q').value.trim().toLowerCase();Array.prototype.forEach.call(document.querySelectorAll('.ic-t tbody tr'),function(r){var h=q&&r.textContent.toLowerCase().indexOf(q)<0;if(h)r.className+=' hid';else r.className=r.className.replace(/\s*hid/g,'')})}
function run(){var raw=$('ic-in').value,v=raw.toUpperCase().replace(/^[^A-Z]+/,''),m=v.match(/^([A-Z]{1,2})(\d*)/),st=[],main='',sub='',ex='',num='';
 if(!m){$('ic-main').textContent='Enter a letter code';$('ic-sub').textContent='';$('ic-num').textContent='';$('ic-ex').textContent='';$('ic-steps').innerHTML='<li>Type one or two letters, for example BT1</li>';hl('');keys('');return}
 var L=m[1],f=L.charAt(0),s2=L.length===2?L:'';num=m[2]||'none';
 st.push('Input '+esc(raw.trim())+' gives letters '+L+(m[2]?' and number '+m[2]:' and no number'));
 if(D.NU.indexOf(f)>=0){main='Not used';st.push('The letter '+f+' shall not be used as a class code in IEC 81346 2:2019')}
 else if(D.RS.indexOf(f)>=0){main='Reserved';st.push('The letter '+f+' is reserved for future standardization in IEC 81346 2:2019')}
 else{main=D.M[f][0];st.push('First letter '+f+' = entry class '+main+': '+D.M[f][1].toLowerCase())}
 if(s2&&D.M[f]){if(D.S[s2]){sub=D.S[s2][0];ex=D.S[s2][1];st.push('Second letter gives subclass '+s2+' = '+sub)}else if(f==='B'||f==='C'){sub='Not a listed subclass';st.push(s2+' is not in the Table 2 list for class '+f)}else{sub='See Table 2 of the standard';st.push('Subclass '+s2+' is defined in Table 2 of the standard; this tool lists the B and C subclasses')}}
 else if(!s2){sub='none (entry class only)';st.push('Only one letter, so the code names the entry class')}
 if(m[2])st.push('The number '+m[2]+' tells apart objects of the same class in the same parent object');
 $('ic-main').textContent=main;$('ic-sub').textContent=sub||'not applicable';$('ic-num').textContent=num;$('ic-ex').textContent=ex||(D.M[f]&&!s2?'Any object whose task is: '+D.M[f][1].toLowerCase():'See the standard');
 $('ic-steps').innerHTML=st.map(function(x){return '<li>'+x+'</li>'}).join('');hl(D.S[s2]?s2:(D.M[f]?f:''));keys(f)}
function keys(f){var ks='BCEFGHKMNPQRSTUWX'.split('');$('ic-keys').innerHTML=ks.map(function(k){return '<button type="button" class="'+(k===f?'on':'')+'">'+k+'</button>'}).join('');
 Array.prototype.forEach.call($('ic-keys').querySelectorAll('button'),function(b){b.addEventListener('click',function(){$('ic-in').value=b.textContent;run()})})}
$('ic-in').addEventListener('input',run);$('ic-q').addEventListener('input',function(){run()});
Array.prototype.forEach.call(document.querySelectorAll('.tl-ex button'),function(b){b.addEventListener('click',function(){$('ic-in').value=b.textContent;run()})});
run();})();''')
