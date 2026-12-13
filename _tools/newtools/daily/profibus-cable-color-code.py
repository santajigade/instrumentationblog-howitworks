from tools_logic import CSS
import json
# Sources: Beckhoff Infosys (CX2500, BC3150 PROFIBUS connection), ABB AC500 help "PROFIBUS connection"
# (pinout, Type A cable, segment lengths), NTNU PROFIBUS DP course (segment lengths, 390/220/390 network,
# B line positive at idle), TI SN65HVD1176 datasheet and E2E (220 ohm across A B, 390 ohm on A and B, 1.1 V idle),
# ABB NDC110 / NPC cable datasheet 10/63-6.47 (sheath and core colours), Lapp Unitronic BUS PA, ABB AC 800M manual (PA cable, FISCO).
BAUD=[('9.6',1200),('19.2',1200),('45.45',1200),('93.75',1200),('187.5',1000),('500',400),('1500',200),('3000',100),('6000',100),('12000',100)]
PIN=[(1,'Shield','Cable shield, protective earth',''),(2,'not used','',''),(3,'RxD/TxD P','Data line B (positive)','Red'),(4,'CNTR P','Repeater direction control, optional',''),
 (5,'DGND','Data ground, reference for the 5 V supply',''),(6,'VP','+5 V supply for the bus terminating resistors',''),(7,'not used','',''),(8,'RxD/TxD N','Data line A (negative)','Green'),(9,'CNTR N','Repeater control, optional','')]
SW={'Red':'#d32f2f','Green':'#2e9e44','Violet':'#7b3fb0','Blue':'#1e63b8','Black':'#111111'}
PROWS=''.join(f'<tr><td><b>{n}</b></td><td>{s}</td><td>{f}</td><td>{c}</td></tr>' for n,s,f,c in PIN)
BROWS=''.join(f'<tr data-b="{b}"><td>{b} kbit/s</td><td>{m} m</td></tr>' for b,m in BAUD)
BOPTS=''.join(f'<option value="{b}"{" selected" if b=="1500" else ""}>{b} kbit/s</option>' for b,m in BAUD)
DATA=json.dumps(dict(B={b:m for b,m in BAUD},S=SW))
B='https://www.instrumentationblog.in/tools/'
T=dict(sec='wire-color-codes',slug='profibus-cable-color-code',short='DP and PA cable cores, DB9 pinout and termination',
 title='PROFIBUS Cable Color Code: DP and PA Wires, DB9 Pinout',
 desc='Free PROFIBUS cable color code tool: red and green cores for DP and PA, sheath colours, DB9 pinout, termination resistors and segment length check.',
 h1='PROFIBUS Cable Color Code',
 intro='Pick PROFIBUS DP or PA to see which core is A and which is B, the sheath colour, the connector pins and the termination network. For DP, choose the baud rate and enter your segment length to check it against the Type A cable limit.',
 pills=['DP red and green cores','9 pin D sub pinout','390, 220, 390 ohm terminator','Segment length check'],
 test="document.getElementById('pb1-max').textContent==='200 m' && document.getElementById('pb1-ok').textContent==='OK, 50 m spare' && document.getElementById('pb1-b').textContent==='Red' && document.getElementById('pb1-a').textContent==='Green'",
 css=CSS+'''
.ibuc .pb1-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:12px}
.ibuc .pb1-g input,.ibuc .pb1-g select{width:100%}
.ibuc .pb1-cab{display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin:14px 0}
.ibuc .pb1-sh{border-radius:22px;padding:10px 14px;display:flex;gap:10px;align-items:center}
.ibuc .pb1-core{display:flex;align-items:center;gap:6px;background:#fff;border-radius:16px;padding:4px 10px 4px 4px;font-weight:700;font-size:14px}
.ibuc .pb1-core i{display:inline-block;width:22px;height:22px;border-radius:50%;border:2px solid #555}
.ibuc .pb1-dp,.ibuc .pb1-pa{display:none}
.ibuc .pb1-show{display:block}
.ibuc #pb1-bt tr.pb1-cur td{background:#fff4e0;font-weight:700}
.ibuc .pb1-bad{color:#8a1c1c}''',
 tool='''<div class="pb1-g">
<div class="ibuc-field"><label for="pb1-t">Cable</label><select id="pb1-t"><option value="dp" selected>PROFIBUS DP (RS 485)</option><option value="pa">PROFIBUS PA (MBP)</option></select></div>
<div class="ibuc-field pb1-dpi"><label for="pb1-r">Baud rate</label><select id="pb1-r">'''+BOPTS+'''</select></div>
<div class="ibuc-field pb1-dpi"><label for="pb1-l">Segment length, m</label><input id="pb1-l" type="number" value="150" min="0" step="any"></div>
</div>
<div class="pb1-cab"><div class="pb1-sh" id="pb1-sh"><span class="pb1-core"><i id="pb1-bc"></i><span>B: <span id="pb1-b"></span></span></span><span class="pb1-core"><i id="pb1-ac"></i><span>A: <span id="pb1-a"></span></span></span></div><span class="tl-small" id="pb1-shn"></span></div>
<div class="ibuc-out"><div class="ibuc-o main pb1-dpi"><span>Max segment length (Type A)</span><b id="pb1-max"></b></div><div class="ibuc-o main pb1-dpi"><span>Your segment</span><b id="pb1-ok"></b></div><div class="ibuc-o"><span>Speed</span><b id="pb1-sp"></b></div><div class="ibuc-o"><span>Cable impedance</span><b id="pb1-z"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="pb1-steps"></ol></div>
<div class="pb1-dp" id="pb1-dp">
<h3 style="margin-top:18px">9 pin D sub connector pinout (DP)</h3>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Pin</th><th>Signal</th><th>Function</th><th>Core</th></tr></thead><tbody>'''+PROWS+'''</tbody></table></div>
<h3 style="margin-top:18px">Max segment length vs baud rate (Type A cable)</h3>
<div class="ibuc-tw"><table class="ibuc-t" id="pb1-bt"><thead><tr><th>Baud rate</th><th>Max segment length</th></tr></thead><tbody>'''+BROWS+'''</tbody></table></div>
</div>
<div class="pb1-pa" id="pb1-pa">
<h3 style="margin-top:18px">PROFIBUS PA cable data (IEC 61158 2, MBP)</h3>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Item</th><th>Value</th></tr></thead><tbody>
<tr><td>Cores</td><td>1 twisted pair, shielded; a core green, b core red</td></tr>
<tr><td>Sheath</td><td>Blue for intrinsically safe (Ex) areas, black for non Ex</td></tr>
<tr><td>Characteristic impedance</td><td>100 &plusmn; 20 &Omega; at 31.25 kHz</td></tr>
<tr><td>Reference conductor size</td><td>0.8 mm&sup2; (AWG 18)</td></tr>
<tr><td>Loop resistance</td><td>max 44 &Omega;/km for 0.8 mm&sup2;</td></tr>
<tr><td>Speed</td><td>31.25 kbit/s, power and data on the same pair</td></tr>
<tr><td>Terminator (FISCO model)</td><td>R between 90 and 100 &Omega; in series with C up to 2.2 &micro;F, one at each end of the trunk</td></tr>
<tr><td>Max length</td><td>Depends on supply voltage and device current, check the segment design</td></tr>
</tbody></table></div>
</div>''',
 how='''<h2>How the PROFIBUS Cable Colour Code Works</h2>
<p>PROFIBUS DP runs on RS 485 over one shielded twisted pair. The two cores are always red and green. The red core is data line B, called RxD/TxD P, on pin 3 of the 9 pin D sub. The green core is data line A, called RxD/TxD N, on pin 8. Beckhoff, ABB and most connector makers use this same assignment, and the B line is the one that goes positive at idle.</p>
<p>The sheath colour tells the cable type. A violet (purple) sheath is standard DP cable. Blue is used for cable in intrinsically safe areas. PROFIBUS PA cable also has a green core (a) and a red core (b), with a blue sheath in Ex areas and black elsewhere.</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Item</th><th>DP Type A cable</th><th>PA cable</th></tr></thead><tbody>
<tr><td>Cores</td><td>Red = B (pin 3), Green = A (pin 8)</td><td>Green = a, Red = b</td></tr>
<tr><td>Sheath</td><td>Violet; blue for IS</td><td>Black; blue for Ex</td></tr>
<tr><td>Impedance</td><td>135 to 165 &Omega;</td><td>100 &plusmn; 20 &Omega;</td></tr>
<tr><td>Capacitance</td><td>under 30 pF/m</td><td>about 60 nF/km nominal</td></tr>
<tr><td>Loop resistance</td><td>max 110 &Omega;/km</td><td>max 44 &Omega;/km (0.8 mm&sup2;)</td></tr>
<tr><td>Conductor</td><td>at least 0.64 mm diameter, 0.34 mm&sup2;</td><td>0.8 mm&sup2; reference</td></tr>
<tr><td>Speed</td><td>9.6 kbit/s to 12 Mbit/s</td><td>31.25 kbit/s</td></tr>
</tbody></table></div>
<h3>Bus termination</h3>
<p>A DP segment needs an active terminator at both ends, usually a switch in the first and last connector. It is a 390 &Omega; resistor from VP (pin 6, +5 V) to line B, 220 &Omega; across B and A, and 390 &Omega; from line A to DGND (pin 5). The 220 &Omega; matches the cable, and the two 390 &Omega; resistors hold the idle bus in a defined state. The device at each end must stay powered, because the terminator takes its 5 V from that device.</p>
<div class="ibuc-fbox">Idle voltage B to A = 5 V &times; 220 &divide; (390 + 220 + 390) = 1.1 V<br>Resistance A to B with both terminators on, power off = 220 &parallel; 220 = 110 &Omega;</div>
<h3>Worked example</h3>
<p>A DP line runs at 1500 kbit/s and the segment is 150 m long. The Type A cable table allows 200 m at 1500 kbit/s, so the segment is OK with 50 m spare. At 3000 kbit/s or above the limit drops to 100 m, so the same cable would need a repeater. Up to 32 stations fit on one segment, and repeaters each count as a station.</p>
<div class="ibuc-key"><b>Key insight:</b> swapped red and green cores are one of the most common DP faults. The bus may still work at one station and fail at the next, so check that every connector has red on B (pin 3) and green on A (pin 8).</div>
<p>Data on this page is taken from Beckhoff and ABB PROFIBUS connection manuals, the ABB and Lapp cable datasheets and the TI SN65HVD1176 RS 485 transceiver datasheet. For sensor connector colours see the <a href="'''+B+'''wire-color-codes/m12-connector-pinout/">M12 connector pinout</a>, and to check message integrity use the <a href="'''+B+'''communication-protocols/crc-calculator/">CRC calculator</a>.</p>''',
 faq=[('What are the PROFIBUS DP wire colors?','Red and green. Red is data line B (RxD/TxD P) on pin 3 of the 9 pin D sub, and green is data line A (RxD/TxD N) on pin 8. The sheath of standard DP cable is violet.'),
      ('What color is PROFIBUS PA cable?','PA cable has a blue sheath for intrinsically safe (Ex) areas and a black sheath for non Ex areas. The cores are green and red.'),
      ('What are the PROFIBUS termination resistor values?','390 ohm from VP (+5 V) to line B, 220 ohm between B and A, and 390 ohm from line A to DGND, fitted at both ends of every segment.'),
      ('What is the maximum PROFIBUS DP cable length?','With Type A cable: 1200 m up to 93.75 kbit/s, 1000 m at 187.5 kbit/s, 400 m at 500 kbit/s, 200 m at 1.5 Mbit/s and 100 m at 3 to 12 Mbit/s, per segment.'),
      ('What should I measure between A and B on a PROFIBUS cable?','With both end terminators switched on and the bus powered off, about 110 ohm, which is two 220 ohm resistors in parallel. With power on, the idle voltage is about 1.1 V.')],
 ymal=('profibus-communication-working','Profibus communication working'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},D='''+DATA+''';
function f(x){return (Math.round(x*10)/10).toString()}
function draw(){var dp=$('pb1-t').value==='dp',st=[];
 Array.prototype.forEach.call(document.querySelectorAll('.pb1-dpi'),function(e){e.style.display=dp?'':'none'});
 $('pb1-dp').className='pb1-dp'+(dp?' pb1-show':'');$('pb1-pa').className='pb1-pa'+(dp?'':' pb1-show');
 $('pb1-b').textContent='Red';$('pb1-a').textContent='Green';$('pb1-bc').style.background=D.S.Red;$('pb1-ac').style.background=D.S.Green;
 $('pb1-sh').style.background=dp?D.S.Violet:D.S.Blue;
 $('pb1-shn').textContent=dp?'Violet sheath (blue for intrinsically safe areas)':'Blue sheath for Ex areas, black for non Ex areas';
 if(dp){var r=$('pb1-r').value,m=D.B[r],L=parseFloat($('pb1-l').value);
  $('pb1-max').textContent=m+' m';$('pb1-sp').textContent=r+' kbit/s';$('pb1-z').textContent='135 to 165 Ω';
  var o=$('pb1-ok');if(isNaN(L)||L<0){o.textContent='enter a length';o.className=''}
  else if(L<=m){o.textContent='OK, '+f(m-L)+' m spare';o.className=''}
  else{o.textContent='Too long by '+f(L-m)+' m';o.className='pb1-bad'}
  Array.prototype.forEach.call($('pb1-bt').querySelectorAll('tbody tr'),function(tr){tr.className=tr.getAttribute('data-b')===r?'pb1-cur':''});
  st=['PROFIBUS DP uses RS 485: red core = line B (RxD/TxD P, pin 3), green core = line A (RxD/TxD N, pin 8)',
   'Type A cable limit at '+r+' kbit/s: '+m+' m per segment'];
  if(!isNaN(L)&&L>=0)st.push(L<=m?'Your '+f(L)+' m is within '+m+' m, so the segment is OK':'Your '+f(L)+' m is over '+m+' m: lower the baud rate or add a repeater');
  st.push('Terminate both ends: 390 Ω VP to B, 220 Ω B to A, 390 Ω A to DGND')}
 else{$('pb1-sp').textContent='31.25 kbit/s';$('pb1-z').textContent='100 ± 20 Ω';
  st=['PROFIBUS PA uses MBP (IEC 61158 2): power and data on one pair at 31.25 kbit/s','Cores: green (a) and red (b); sheath blue in Ex areas, black elsewhere','Terminate both trunk ends with an RC terminator (FISCO: 90 to 100 Ω with up to 2.2 µF)','Maximum length depends on the supply voltage and device current']}
 $('pb1-steps').innerHTML=st.map(function(x){return '<li>'+x+'</li>'}).join('')}
['pb1-t','pb1-r','pb1-l'].forEach(function(i){$(i).addEventListener('input',draw);$(i).addEventListener('change',draw)});draw();})();''')
