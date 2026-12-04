from tools_logic import CSS
import json
COL={1:('Brown','BN','#8b5a2b','#fff'),2:('White','WH','#ffffff','#222'),3:('Blue','BU','#1e63b8','#fff'),4:('Black','BK','#111111','#fff'),5:('Grey','GY','#8c8c8c','#fff')}
W={'p3':dict(n='3 wire DC, PNP, NO output',f={1:'L+ (supply +)',3:'L− (0 V)',4:'Output, normally open (PNP)'},load='Load between pin 4 (black) and pin 3 (blue, 0 V)',sw='PNP: the output switches to L+, so current flows out of pin 4 through the load to 0 V.'),
 'n3':dict(n='3 wire DC, NPN, NO output',f={1:'L+ (supply +)',3:'L− (0 V)',4:'Output, normally open (NPN)'},load='Load between pin 4 (black) and pin 1 (brown, L+)',sw='NPN: the output switches to 0 V, so current flows from L+ through the load into pin 4.'),
 'p4':dict(n='4 wire DC, PNP, NO and NC outputs',f={1:'L+ (supply +)',2:'Output, normally closed (PNP)',3:'L− (0 V)',4:'Output, normally open (PNP)'},load='NO load between pin 4 (black) and pin 3 (blue); NC load between pin 2 (white) and pin 3 (blue)',sw='PNP: both outputs switch to L+, so each load returns to 0 V.'),
 'n4':dict(n='4 wire DC, NPN, NO and NC outputs',f={1:'L+ (supply +)',2:'Output, normally closed (NPN)',3:'L− (0 V)',4:'Output, normally open (NPN)'},load='NO load between pin 4 (black) and pin 1 (brown); NC load between pin 2 (white) and pin 1 (brown)',sw='NPN: both outputs switch to 0 V, so each load is fed from L+.')}
CODES=[('A','2, 3, 4, 5, 6, 8, 12, 17 (4 and 5 most common)','Sensors, actuators, low power and low speed data','IEC 61076 2 101'),
('B','4, 5 (5 most common)','Fieldbus such as Profibus and Interbus','IEC 61076 2 101'),
('C','2, 4, 5, 6','Sensors and AC supply power','IEC 61076 2 101'),
('D','4 only','Industrial Ethernet up to 100 Mbit/s: Profinet, EtherNet/IP, EtherCAT','IEC 61076 2 101'),
('X','8 only','Industrial Ethernet and machine vision up to 10 Gbit/s','IEC 61076 2 109'),
('S','2+PE, 3+PE (4 pin most common)','AC power up to 630 V, 12 or 16 A per contact: motors, frequency converters','IEC 61076 2 111'),
('T','2+PE, 3+PE (4 pin most common)','DC power up to 63 V, 12 or 16 A per contact: small DC motors, fieldbus power','IEC 61076 2 111'),
('K','2+PE to 4+PE (5 pin most common)','High power AC up to 800 V, 16 A per contact','IEC 61076 2 111'),
('L','2 to 4+PE (5 pin most common)','DC power up to 63 V, 12 or 16 A per contact: Profinet and Profibus device power','IEC 61076 2 111')]
CROWS=''.join(f'<tr><td><b>{c}</b></td><td>{p}</td><td>{u}</td><td>{s}</td></tr>' for c,p,u,s in CODES)
DATA=json.dumps(dict(C={str(k):v for k,v in COL.items()},W=W))

T=dict(sec='wire-color-codes',slug='m12-connector-pinout',short='A coded sensor pins, PNP and NPN wiring',
 title='M12 Connector Pinout and Wire Colors for PNP and NPN Sensors',
 desc='Free M12 connector pinout tool: pick a 3 wire or 4 wire PNP or NPN sensor and see each pin, its wire color to EN 60947 5 2 and where to connect the load.',
 h1='M12 Connector Pinout and Wire Colors',
 intro='Pick the sensor type to see the M12 A coded pin assignment, the standard wire colour of each pin and exactly where the load or PLC input connects. A table of all M12 coding types is below.',
 pills=['A coded 4 and 5 pin','EN 60947 5 2 colours','PNP and NPN load wiring','M12 coding types'],
 test="document.getElementById('m1-load').textContent==='Load between pin 4 (black) and pin 3 (blue, 0 V)' && document.querySelector('#m1-tab tbody tr:nth-child(4) td:nth-child(3)').textContent==='Black'",
 css=CSS+'''
.ibuc .m1-pins{display:flex;flex-wrap:wrap;gap:10px;margin:12px 0}
.ibuc .m1-pin{display:flex;align-items:center;gap:8px;border:1.5px solid var(--b);border-radius:12px;padding:6px 10px;background:#fff;font-size:14px}
.ibuc .m1-pin i{display:inline-block;width:26px;height:26px;border-radius:50%;border:2px solid #555;font:700 13px/22px Consolas,Menlo,monospace;text-align:center;font-style:normal}
.ibuc .m1-pin.off{opacity:.45}
.ibuc #m1-tab td:first-child{text-align:center;font-weight:700}''',
 tool='''<div class="ibuc-field"><label for="m1-t">Sensor type</label><select id="m1-t"><option value="p3" selected>3 wire DC, PNP, NO output</option><option value="n3">3 wire DC, NPN, NO output</option><option value="p4">4 wire DC, PNP, NO and NC outputs</option><option value="n4">4 wire DC, NPN, NO and NC outputs</option></select></div>
<div class="m1-pins" id="m1-pins"></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Load or PLC input connection</span><b id="m1-load"></b></div><div class="ibuc-o"><span>Output type</span><b id="m1-sw"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="m1-steps"></ol></div>
<div class="ibuc-tw"><table class="ibuc-t" id="m1-tab"></table></div>
<h3 style="margin-top:18px">M12 coding types</h3>
<div class="ibuc-field"><label for="m1-q">Search coding types</label><input type="text" id="m1-q" placeholder="for example Ethernet, power, Profibus" autocomplete="off"></div>
<div class="ibuc-tw"><table class="ibuc-t" id="m1-codes"><thead><tr><th>Code</th><th>Pins</th><th>Typical use</th><th>Standard</th></tr></thead><tbody>'''+CROWS+'''</tbody></table></div>''',
 how='''<h2>How M12 Sensor Wiring Works</h2>
<p>The M12 connector is a 12 mm threaded circular connector used on proximity switches, photoelectric sensors, pressure switches and valve plugs. Sensors use the A coded version with 4 or 5 pins, defined in IEC 61076 2 101. The wire colours of the matching cordset follow EN 60947 5 2, so a brown, blue and black cable means the same thing on every brand of sensor.</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Pin</th><th>Colour</th><th>3 wire DC sensor</th><th>4 wire DC sensor</th></tr></thead><tbody>
<tr><td>1</td><td>Brown (BN)</td><td>L+</td><td>L+</td></tr>
<tr><td>2</td><td>White (WH)</td><td>not used</td><td>NC output</td></tr>
<tr><td>3</td><td>Blue (BU)</td><td>L&minus; (0 V)</td><td>L&minus; (0 V)</td></tr>
<tr><td>4</td><td>Black (BK)</td><td>NO output</td><td>NO output</td></tr>
<tr><td>5</td><td>Grey (GY)</td><td>5 pin cordsets only</td><td>5 pin cordsets only</td></tr>
</tbody></table></div>
<h3>PNP and NPN outputs</h3>
<p>A PNP (sourcing) output switches the positive supply to the output wire, so the load or PLC input sits between the output and 0 V. An NPN (sinking) output switches the output wire to 0 V, so the load sits between L+ and the output. Check which one the PLC input card expects before ordering sensors: a sinking input card needs PNP sensors and a sourcing input card needs NPN sensors.</p>
<div class="ibuc-fbox">PNP: L+ (pin 1) &rarr; sensor &rarr; pin 4 &rarr; load &rarr; 0 V (pin 3)<br>NPN: L+ (pin 1) &rarr; load &rarr; pin 4 &rarr; sensor &rarr; 0 V (pin 3)</div>
<h3>Worked example</h3>
<p>A 3 wire PNP inductive proximity switch with a normally open output is wired to a 24 V DC PLC input. Brown (pin 1) goes to +24 V, blue (pin 3) goes to 0 V and black (pin 4) goes to the PLC input terminal. The input card's common is connected to 0 V, so the load is between pin 4 (black) and pin 3 (blue). This is the default result in the tool above.</p>
<div class="ibuc-key"><b>Key insight:</b> on a 4 wire sensor the white wire on pin 2 is the second output (NC in the complementary versions here). Always check the sensor datasheet: some devices use pin 2 for a diagnostic or teach signal instead.</div>
<p>For other colour standards see the <a href="https://www.instrumentationblog.in/tools/wire-color-codes/control-panel-wiring-color-code/">control panel wiring color code</a>, the <a href="https://www.instrumentationblog.in/tools/wire-color-codes/electrical-wire-color-codes/">electrical wire color codes</a> and the <a href="https://www.instrumentationblog.in/tools/wire-color-codes/ethernet-rj45-color-code/">Ethernet RJ45 color code</a>.</p>''',
 faq=[('What is pin 4 on an M12 sensor connector?','Pin 4 (black wire) is the switching output, normally open, on standard 3 wire and 4 wire DC sensors.'),
      ('What are the M12 wire colours?','On an A coded cordset: pin 1 brown, pin 2 white, pin 3 blue, pin 4 black and pin 5 grey. Brown is L+, blue is 0 V and black is the output.'),
      ('How do I wire a PNP sensor to a PLC?','Brown to +24 V, blue to 0 V and black to the PLC input. The PLC input must be a sinking input with its common on 0 V.'),
      ('What is the difference between A coded and D coded M12?','A coded is for sensors, actuators and low speed signals. D coded has 4 pins and carries 100 Mbit/s industrial Ethernet such as Profinet.'),
      ('Which standard defines the M12 connector?','IEC 61076 2 101 covers A, B, C and D coding. X coding is in IEC 61076 2 109 and the power codings S, T, K and L are in IEC 61076 2 111.')],
 ymal=('npn-and-pnp-proximity-sensors','NPN and PNP Proximity Sensors: Difference and Wiring Diagram'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},D='''+DATA+r''';
function run(){var k=$('m1-t').value,w=D.W[k],h='',rows='',st=[];
 for(var p=1;p<=5;p++){var c=D.C[p],f=w.f[p];h+='<span class="m1-pin'+(f?'':' off')+'"><i style="background:'+c[2]+';color:'+c[3]+'">'+p+'</i>'+c[0]+'</span>';
  rows+='<tr><td>'+p+'</td><td>'+c[1]+'</td><td>'+c[0]+'</td><td>'+(f||(p===5?'not used (5 pin cordsets only)':'not used'))+'</td></tr>'}
 $('m1-pins').innerHTML=h;$('m1-tab').innerHTML='<thead><tr><th>Pin</th><th>Code</th><th>Colour</th><th>Function</th></tr></thead><tbody>'+rows+'</tbody>';
 $('m1-load').textContent=w.load;$('m1-sw').textContent=k[0]==='p'?'PNP (sourcing)':'NPN (sinking)';
 st.push('Selected: '+w.n);st.push('Supply: pin 1 brown is L+ and pin 3 blue is 0 V (EN 60947 5 2 colours)');
 st.push(k[1]==='3'?'Output: pin 4 black, normally open':'Outputs: pin 4 black normally open and pin 2 white normally closed');
 st.push(w.sw);st.push(w.load);
 $('m1-steps').innerHTML=st.map(function(x){return '<li>'+x+'</li>'}).join('')}
$('m1-t').addEventListener('change',run);
$('m1-q').addEventListener('input',function(){var q=this.value.toLowerCase().trim();Array.prototype.forEach.call(document.querySelectorAll('#m1-codes tbody tr'),function(r){r.style.display=(!q||r.textContent.toLowerCase().indexOf(q)>=0)?'':'none'})});
run();})();''')
