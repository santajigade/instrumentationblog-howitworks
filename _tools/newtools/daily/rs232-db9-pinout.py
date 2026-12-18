from tools_logic import CSS
import json
B='https://www.instrumentationblog.in/tools/'
# DB9 pin assignment as seen from the DTE (Zytrax RS232 reference, ITU V.24 names), DB25 equivalents from the same page
PINS=[(1,'DCD','Data Carrier Detect',8,'in'),(2,'RXD','Received Data',3,'in'),(3,'TXD','Transmitted Data',2,'out'),
      (4,'DTR','Data Terminal Ready',20,'out'),(5,'GND','Signal Ground',7,'gnd'),(6,'DSR','Data Set Ready',6,'in'),
      (7,'RTS','Request To Send',4,'out'),(8,'CTS','Clear To Send',5,'in'),(9,'RI','Ring Indicator',22,'in')]
CAB={'nm':dict(n='Null modem, full handshake (DTE to DTE)',s='Cross 2 and 3, 7 and 8, 4 to 6 and 1, 5 to 5',
      r=[['2 RXD','3 TXD','Data crossed'],['3 TXD','2 RXD','Data crossed'],['4 DTR','6 DSR and 1 DCD','Each DTR drives the other end DSR and DCD'],
         ['6 DSR and 1 DCD','4 DTR','Jumpered together at each end'],['7 RTS','8 CTS','Handshake crossed'],['8 CTS','7 RTS','Handshake crossed'],
         ['5 GND','5 GND','Signal ground'],['9 RI','9 RI','Both are inputs, carries no signal']],
      u='Two DTE devices: PC to PLC programming port, PC to PC, HMI to a device with a DTE port.'),
     'st':dict(n='Straight through (DTE to DCE)',s='Pin 1 to 1, 2 to 2 and so on to 9: no crossing',
      r=[[str(p)+' '+c,str(p)+' '+c,'Same pin at both ends'] for p,c,_,_,_ in PINS],
      u='A DTE (PC) to a DCE (modem, many instruments). The DCE already has its pins reversed in direction.'),
     'd25':dict(n='DB9 DTE to DB25 DCE (PC to modem)',s='1 to 8, 2 to 3, 3 to 2, 4 to 20, 5 to 7, 6 to 6, 7 to 4, 8 to 5, 9 to 22',
      r=[[str(p)+' '+c,str(d)+' '+c,'Same signal, DB25 pin number'] for p,c,_,d,_ in PINS],
      u='A 9 pin PC port to an older 25 pin modem or printer interface.'),
     'lb':dict(n='Loopback test plug (one connector)',s='Join 2 and 3, 7 and 8, 4 to 6, 1 and 9',
      r=[['2 RXD','3 TXD','Every sent byte comes straight back'],['7 RTS','8 CTS','Handshake looped'],['4 DTR','6 DSR, 1 DCD and 9 RI','DTR drives all status inputs']],
      u='Testing a serial port with a terminal program: anything typed should echo.')}
PROWS=''.join(f'<tr><td>{p}</td><td><b>{c}</b></td><td>{n}</td><td>{d}</td></tr>' for p,c,n,d,_ in PINS)
DATA=json.dumps(dict(P=PINS,C=CAB))

T=dict(sec='wire-color-codes',slug='rs232-db9-pinout',short='DTE and DCE pins, null modem and loopback wiring',
 title='RS232 DB9 Pinout: DTE, DCE, Null Modem and Loopback Wiring',
 desc='Free RS232 DB9 pinout tool: see every pin for a DTE or DCE port, signal direction, DB25 pin and the wiring of null modem, straight and loopback cables.',
 h1='RS232 DB9 Pinout and Cable Wiring',
 intro='Pick the port type and the cable. The tool shows each DB9 pin with its signal, its direction for that device and the matching DB25 pin, then the exact pin to pin wiring of the cable you need.',
 pills=['DTE and DCE directions','Null modem wiring','DB9 to DB25','Loopback plug'],
 test="document.getElementById('r2-sum').textContent==='Cross 2 and 3, 7 and 8, 4 to 6 and 1, 5 to 5' && document.querySelector('#r2-pins tbody tr:nth-child(3) td:nth-child(5)').textContent==='Output'",
 css=CSS+'''
.ibuc .r2-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:12px}
.ibuc .r2-in{color:#1e63b8;font-weight:700}.ibuc .r2-out{color:#b0421b;font-weight:700}.ibuc .r2-gnd{color:#555;font-weight:700}
.ibuc .r2-plug{display:flex;flex-wrap:wrap;gap:6px;justify-content:center;margin:12px 0;padding:10px;border:1.5px solid var(--b);border-radius:14px;background:#fff}
.ibuc .r2-plug span{display:inline-flex;flex-direction:column;align-items:center;min-width:46px;padding:4px 2px;border-radius:10px;background:#f4f6fa;font:700 13px Consolas,Menlo,monospace}
.ibuc .r2-plug span small{font:600 11px system-ui,sans-serif;color:#555}
.ibuc #r2-pins td:first-child,.ibuc #r2-pins td:nth-child(4){text-align:center}''',
 tool='''<div class="r2-g">
<div class="ibuc-field"><label for="r2-d">Port type</label><select id="r2-d"><option value="dte" selected>DTE: PC, PLC or HMI serial port</option><option value="dce">DCE: modem or converter port</option></select></div>
<div class="ibuc-field"><label for="r2-c">Cable</label><select id="r2-c"><option value="nm" selected>Null modem, full handshake</option><option value="st">Straight through</option><option value="d25">DB9 to DB25 (PC to modem)</option><option value="lb">Loopback test plug</option></select></div>
</div>
<div class="r2-plug" id="r2-plug"></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Cable wiring</span><b id="r2-sum"></b></div><div class="ibuc-o"><span>Use it for</span><b id="r2-use"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="r2-steps"></ol></div>
<h3 style="margin-top:18px">DB9 pins for the selected port</h3>
<div class="ibuc-field"><label for="r2-q">Search pins</label><input type="text" id="r2-q" placeholder="for example CTS, ground, 7" autocomplete="off"></div>
<div class="ibuc-tw"><table class="ibuc-t" id="r2-pins"></table></div>
<h3 style="margin-top:18px">Cable wiring</h3>
<div class="ibuc-tw"><table class="ibuc-t" id="r2-cab"></table></div>''',
 how='''<h2>How the RS232 DB9 Pinout Works</h2>
<p>RS232 (EIA/TIA 232, technically the same as ITU V.24 for the signal names and V.28 for the voltages) links two devices with single ended signals. Every signal is named from the point of view of the Data Terminal Equipment (DTE), such as a PC or a PLC programming port. The other end is the Data Communication Equipment (DCE), such as a modem. On a DTE pin 3 TXD is an output; on a DCE the same pin 3 is an input that receives the data.</p>
<p>The 9 pin D connector, usually called DB9 (correctly DE 9), carries the eight most used signals plus ground. The table gives the DTE view and the matching pin on the older 25 pin connector.</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>DB9 pin</th><th>Signal</th><th>DTE direction</th><th>DB25 pin</th></tr></thead><tbody>'''+''.join(f'<tr><td>{p}</td><td>{c} ({n})</td><td>{"Input" if s=="in" else "Output" if s=="out" else "Common"}</td><td>{d}</td></tr>' for p,c,n,d,s in PINS)+'''</tbody></table></div>
<h3>Voltage levels</h3>
<p>Data uses negative logic. A transmitter sends a mark (logic 1, also the idle state) as &minus;5 to &minus;15 V and a space (logic 0) as +5 to +15 V. A receiver accepts anything beyond &plusmn;3 V, which leaves a 2 V noise margin; between &minus;3 and +3 V the level is undefined. Control lines such as RTS and DTR are the other way round: ON is a positive voltage. These limits are from the Analog Devices (Maxim) article on RS232 fundamentals.</p>
<div class="ibuc-fbox">Mark, logic 1: &minus;5 to &minus;15 V sent, below &minus;3 V received<br>Space, logic 0: +5 to +15 V sent, above +3 V received<br>Null modem: 2&harr;3, 7&harr;8, 4&rarr;6+1, 5&harr;5</div>
<h3>Worked example</h3>
<p>A laptop USB serial adapter (a DTE) must talk to a PLC programming port, which is also a DTE. Both ends transmit on pin 3, so a straight cable would join two outputs. A null modem cable crosses 2 and 3 and 7 and 8, feeds DTR on pin 4 into DSR and DCD (pins 6 and 1) at the far end and carries ground pin 5 to pin 5. That is the default result in the tool above: Cross 2 and 3, 7 and 8, 4 to 6 and 1, 5 to 5.</p>
<h3>Cable length</h3>
<p>The original standard allowed 50 feet (15 m); the later revision replaced this with a maximum load of 2500 pF of cable capacitance. Lammert Bies quotes a Texas Instruments table of 50 ft at 19200 baud, 500 ft at 9600, 1000 ft at 4800 and 3000 ft at 2400 baud. For longer runs or several drops use RS485 and check it with the <a href="'''+B+'''communication-protocols/rs485-cable-length-calculator/">RS485 cable length calculator</a>.</p>
<div class="ibuc-key"><b>Key insight:</b> if nothing comes through, swap pins 2 and 3 first. Most RS232 faults are a straight cable where a null modem was needed or the reverse. A loopback plug on each end quickly shows which side is dead.</div>
<p>Related tools: the <a href="'''+B+'''wire-color-codes/m12-connector-pinout/">M12 connector pinout</a>, the <a href="'''+B+'''wire-color-codes/ethernet-rj45-color-code/">Ethernet RJ45 color code</a> and the <a href="'''+B+'''communication-protocols/modbus-frame-decoder/">Modbus frame decoder</a> for the data that often runs over RS232.</p>''',
 faq=[('What is pin 3 on an RS232 DB9 connector?','On a DTE such as a PC, pin 3 is TXD, transmitted data, an output. On a DCE such as a modem, pin 3 receives that data.'),
      ('Which pins are used for a 3 wire RS232 connection?','Pin 2 RXD, pin 3 TXD and pin 5 signal ground. Hardware handshake on pins 7 and 8 is then not used.'),
      ('What is the difference between DTE and DCE?','A DTE is the terminal end, such as a PC or PLC port, and transmits on pin 3. A DCE, such as a modem, transmits on pin 2. Signal names stay the same.'),
      ('How is a DB9 null modem cable wired?','2 to 3, 3 to 2, 7 to 8, 8 to 7, 4 to 6 and 1 at the far end, 6 and 1 back to 4, and 5 to 5.'),
      ('What voltage is RS232 logic 1?','Logic 1, the mark state, is negative: &minus;5 to &minus;15 V at the transmitter and below &minus;3 V at the receiver.')],
 ymal=('differences-between-rs232-and-rs485','What are the differences between RS232 and RS485 Communication Protocols'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},D='''+DATA+r''';
function dir(s,dce){if(s==='gnd')return 'Common';if(dce)s=s==='in'?'out':'in';return s==='in'?'Input':'Output'}
function run(){var dce=$('r2-d').value==='dce',k=$('r2-c').value,c=D.C[k],h='',rows='',cr='';
 D.P.forEach(function(p){var d=dir(p[4],dce),cl=d==='Input'?'r2-in':d==='Output'?'r2-out':'r2-gnd';
  h+='<span>'+p[0]+'<small>'+p[1]+'</small></span>';
  rows+='<tr><td>'+p[0]+'</td><td><b>'+p[1]+'</b></td><td>'+p[2]+'</td><td>'+p[3]+'</td><td class="'+cl+'">'+d+'</td></tr>'});
 $('r2-plug').innerHTML=h;
 $('r2-pins').innerHTML='<thead><tr><th>Pin</th><th>Signal</th><th>Name</th><th>DB25</th><th>Direction</th></tr></thead><tbody>'+rows+'</tbody>';
 c.r.forEach(function(r){cr+='<tr><td>'+r[0]+'</td><td>'+r[1]+'</td><td>'+r[2]+'</td></tr>'});
 $('r2-cab').innerHTML='<thead><tr><th>'+(k==='lb'?'Pin':'End A')+'</th><th>'+(k==='lb'?'Joined to':'End B')+'</th><th>Note</th></tr></thead><tbody>'+cr+'</tbody>';
 $('r2-sum').textContent=c.s;$('r2-use').textContent=c.u;
 var st=['Port: '+(dce?'DCE, so every signal direction is reversed compared with the DTE names':'DTE, signal names and directions as defined in RS232')];
 st.push(dce?'This port sends data on pin 2 (RXD) and receives on pin 3 (TXD)':'This port sends data on pin 3 (TXD) and receives on pin 2 (RXD)');
 st.push('Handshake: '+(dce?'CTS pin 8 and DSR pin 6 are outputs, RTS pin 7 and DTR pin 4 are inputs':'RTS pin 7 and DTR pin 4 are outputs, CTS pin 8 and DSR pin 6 are inputs'));
 st.push('Cable chosen: '+c.n);st.push('Wiring: '+c.s);
 $('r2-steps').innerHTML=st.map(function(x){return '<li>'+x+'</li>'}).join('');filt()}
function filt(){var q=$('r2-q').value.toLowerCase().trim();Array.prototype.forEach.call(document.querySelectorAll('#r2-pins tbody tr'),function(r){var t=r.textContent.toLowerCase(),n=r.firstChild.textContent;r.style.display=(!q||t.indexOf(q)>=0||n===q)?'':'none'})}
$('r2-d').addEventListener('change',run);$('r2-c').addEventListener('change',run);$('r2-q').addEventListener('input',filt);
run();})();''')
