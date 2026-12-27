from tools_logic import CSS
import json
B='https://www.instrumentationblog.in/tools/'
# Symptom: (name, quick tests, [(cause, how to check, fix)]) in order of likelihood.
# Sources checked 2026-12-27: Emerson 475 Field Communicator user manual, "Troubleshooting HART loops"
# (minimum 250 ohm, at least 4 mA and 12 V DC, voltage table 1 V at 4 mA to 5 V at 20 mA, noise 500 Hz to 10 kHz,
# shield grounded at one end, Poll by Address); Siemens AG012712 "Working with HART networks" (RC below 65 us,
# 250 ohm for runs under 100 m, ripple 0.2 V p p, noise 1.2 mV rms, addresses 0 to 15 for HART 5 and 0 to 63 for HART 7,
# one primary and one secondary master, about 8 multidrop devices in practice, device status bits);
# Yokogawa FAQ "Polling address 0" (troubleshooting order, burst mode, multiple masters, address range);
# Emerson AMS Trex user guide (burst mode, DD revision, do not put a resistor in parallel with the HART terminals).
S=[
('No device found',
 ['Measure the loop current and the voltage across the loop resistance with a meter',
  'Divide that voltage by the current: the result must be 250 ohm or more',
  'Check the communicator polls the address the device is set to (0 for a single device)'],
 [('Loop resistance below 250 ohm','Voltage across the resistance is below 1 V at 4 mA, 3 V at 12 mA or 5 V at 20 mA','Add a 250 ohm resistor in series with the loop, or use the communicator internal resistor'),
  ('Device not powered properly','Loop current below 4 mA or less than about 12 V DC at the device terminals','Fix the supply, fuse, barrier or wiring so the device gets at least 4 mA and its minimum voltage'),
  ('Leads on the wrong terminals or loose','Leads across the supply only, or on both HART and HART plus power terminals','Clip across the resistor or the device terminals, never on both terminal pairs at once'),
  ('Polling address not searched','Device address is not 0 and the communicator polls address 0 only','Use Poll by Address or scan the full range 0 to 15 (HART 5) or 0 to 63 (HART 6 and 7)'),
  ('Open circuit, short or multiple grounds in the loop','Continuity test, insulation test, look for a second ground','Repair the wiring and remove the extra ground'),
  ('Device in burst mode','Communicator reports HART detected but cannot talk','Turn burst mode off during troubleshooting'),
  ('More than one primary or secondary master','A second handheld, PC modem or asset system on the same loop','Remove the extra secondary master; HART allows one primary and one secondary')]),
('Intermittent communication',
 ['Note whether errors come with a pump, VFD or welder starting nearby',
  'Check how the cable shield is grounded along the whole run',
  'Look at the loop with an isolated or differential oscilloscope if one is available'],
 [('Electrical noise near the HART frequencies','Noise between 500 Hz and 10 kHz on the loop (HART uses 1200 and 2200 Hz)','Separate the cable from power cables, find and remove the noise source'),
  ('Power supply too noisy','Ripple above 0.2 V p p (47 to 125 Hz) or noise above 1.2 mV rms (500 Hz to 10 kHz)','Use a supply rated for HART or add filtering'),
  ('Shield grounded at more than one point','Shield also tied at the field end or the junction box','Ground the shield at one end, normally the control system end, unless the site follows an equipotential grid design'),
  ('Cable RC too high on a long run','Total loop resistance times total cable capacitance above 65 microseconds','Use low capacitance shielded twisted pair, lower the loop resistance, shorten the run'),
  ('Loose terminal or corroded junction','Errors change when the cable is moved','Retighten and clean terminals'),
  ('Two hosts polling at the same time','Asset system and handheld both connected','Disconnect one secondary master')]),
('Wrong or duplicate address in multidrop',
 ['List every device on the pair with its polling address',
  'Disconnect all devices except one and scan again',
  'Check the HART revision of each device and the address range the communicator scans'],
 [('Two devices with the same address','Scan finds fewer devices than are wired, or answers clash','Give every device a unique address, one device at a time'),
  ('Address above 15 on a HART 5 device or loop','HART 5 only permits 0 to 15; devices may appear at several addresses','Keep addresses in the range 0 to 15 on mixed loops'),
  ('Communicator scanning the wrong range','Scan stops at 0 or at 15','Set the polling option to scan the full range used on the loop'),
  ('Too many devices on one pair','More than about 8 devices; each update slows (2 to 3 messages per second total)','Split the multidrop segment'),
  ('Too much loop resistance for all devices','Devices start and then drop out when current rises','Reduce the series resistance so every device keeps its minimum voltage')]),
('Works on the bench, not in the loop',
 ['Measure the voltage at the device terminals in the installed loop',
  'Compare the loop resistance in the field with the bench setup',
  'Check what else is connected in the loop: barriers, isolators, indicators'],
 [('Not enough voltage left at the device','Barrier, indicator and resistor drops leave the device below its minimum','Raise the supply or remove series load; check the device lift off voltage'),
  ('Loop resistance below 250 ohm in the field','Bench had 250 ohm, the field card has less','Add series resistance where the card allows it'),
  ('Resistor fitted in parallel with the device','Extra resistor across the HART terminals','Remove it; a parallel resistor can stop communication'),
  ('Noise in the field cable','Bench clean, field noisy','See the intermittent communication checks')]),
('Generic or limited menus',
 ['Read the device manufacturer, type and revision shown by the communicator',
  'Look for that device revision in the communicator device description list'],
 [('Device description (DD) not installed','Communicator opens the generic HART menus only','Install the matching DD for the device type and revision'),
  ('DD revision older than the device revision','Device updated, communicator not','Update the communicator DD library'),
  ('Device not a HART device or wrong protocol selected','No identity data at all','Confirm the device protocol on the nameplate')]),
('Device answers with status errors',
 ['Read the device status byte and any additional status',
  'Note whether the loop current is fixed or saturated'],
 [('Loop current fixed (status 0x08)','Loop test or fixed current mode is active','Exit loop test or fixed current mode if analog output is needed'),
  ('Loop current saturated (status 0x04)','Output stuck at its low or high limit','Check the process value and the range settings'),
  ('Primary variable out of limits (status 0x01)','PV beyond the sensor limits','Check the sensor, process conditions and range'),
  ('Device malfunction (status 0x80)','Device reports an internal fault','Read the device diagnostics, repair or replace')])]
DATA=json.dumps(S)
ALL='<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Symptom</th><th>Most likely cause</th><th>Next most likely</th></tr></thead><tbody>'+''.join(f'<tr><td>{n}</td><td>{rows[0][0]}</td><td>{rows[1][0]}</td></tr>' for n,_,rows in S)+'</tbody></table></div>'
OPTS=''.join(f'<option value="{i}"{" selected" if i==0 else ""}>{s[0]}</option>' for i,s in enumerate(S))
T=dict(sec='troubleshooting',slug='hart-communication-fault-finder',short='No device found, noise, multidrop address, 250 ohm check',
 title='HART Communication Fault Finder: No Device Found, 250 Ohm',
 desc='Free HART communication fault finder: pick a symptom such as no device found or noise, check the 250 ohm loop resistance and get likely causes and fixes.',
 h1='HART Communication Fault Finder',
 intro='Pick what the HART link is doing. The finder lists the likely causes in order, how to check each one and the fix. The 250 ohm check below turns a meter reading into the loop resistance and tells you if HART can work.',
 pills=['6 common symptoms','Causes in order','250 ohm check','Multidrop addresses'],
 test="document.getElementById('hc-c').textContent==='Loop resistance below 250 ohm' && document.querySelectorAll('#hc-tab tbody tr').length===7 && document.getElementById('hc-r').textContent==='200 ohm' && document.getElementById('hc-v').textContent.indexOf('Too low')===0",
 css=CSS+'''
.ibuc .hc-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:12px}
.ibuc tr.hc-top td{background:#fde9de;font-weight:700}''',
 tool='''<div class="hc-g"><div class="ibuc-field"><label for="hc-s">What is the HART link doing?</label><select id="hc-s">'''+OPTS+'''</select></div></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Most likely cause</span><b id="hc-c"></b></div><div class="ibuc-o main"><span>First check</span><b id="hc-k"></b></div><div class="ibuc-o"><span>Fix</span><b id="hc-f"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="hc-steps"></ol></div>
<h3 style="margin-top:18px">Causes in order of likelihood</h3>
<div class="ibuc-tw"><table class="ibuc-t" id="hc-tab"></table></div>
<h3 style="margin-top:18px">250 ohm loop resistance check</h3>
<div class="hc-g"><div class="ibuc-field"><label for="hc-i">Loop current (mA)</label><input id="hc-i" type="number" step="0.01" min="0.1" value="12"></div>
<div class="ibuc-field"><label for="hc-u">Voltage across the loop resistance (V)</label><input id="hc-u" type="number" step="0.01" min="0" value="2.4"></div></div>
<div class="tl-row"><button type="button" class="tl-btn" data-hc="12,2.4">12 mA, 2.4 V</button><button type="button" class="tl-btn" data-hc="4,1.2">4 mA, 1.2 V</button><button type="button" class="tl-btn" data-hc="20,5">20 mA, 5 V</button></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Loop resistance</span><b id="hc-r"></b></div><div class="ibuc-o"><span>Minimum voltage for 250 ohm</span><b id="hc-m"></b></div><div class="ibuc-o main"><span>Verdict</span><b id="hc-v"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="hc-st2"></ol></div>''',
 how='''<h2>How to Troubleshoot HART Communication</h2>
<p>HART puts a small digital signal on top of the 4 to 20 mA current. The signal is a frequency shift: 1200 Hz for a 1 and 2200 Hz for a 0. The device changes its current by a small amount and the communicator reads that change as a voltage across the loop resistance. That is why almost every HART problem comes down to three things: enough resistance, enough voltage and a clean signal.</p>
<h3>Three quick tests</h3>
<p><b>Resistance test.</b> Measure the loop current and the voltage across the loop resistor. Resistance = voltage &divide; current. It must be at least 250 ohm or the communicator sees too small a signal.</p>
<p><b>Power test.</b> Most devices need at least 4 mA and about 12 V DC at their terminals to work properly. Too much resistance can let a device start at low current and then drop out when the current rises.</p>
<p><b>Address test.</b> A single device normally sits at address 0. In multidrop every device needs its own address, and the communicator must scan the range the devices use.</p>
<h3>HART limits to remember</h3>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Item</th><th>Value</th><th>Source</th></tr></thead><tbody>
<tr><td>Minimum loop resistance</td><td>250 ohm</td><td>Emerson 475 manual, Siemens AG012712</td></tr>
<tr><td>Device needs</td><td>At least 4 mA and 12 V DC (most devices)</td><td>Emerson 475 manual</td></tr>
<tr><td>Cable RC time constant</td><td>Below 65 microseconds</td><td>Siemens AG012712</td></tr>
<tr><td>Supply ripple, 47 to 125 Hz</td><td>0.2 V p p maximum</td><td>Siemens AG012712</td></tr>
<tr><td>Supply noise, 500 Hz to 10 kHz</td><td>1.2 mV rms maximum</td><td>Siemens AG012712</td></tr>
<tr><td>Polling addresses</td><td>0 to 15 (HART 5), 0 to 63 (HART 6 and 7)</td><td>Siemens AG012712</td></tr>
<tr><td>Masters</td><td>One primary and one secondary</td><td>Siemens AG012712</td></tr>
</tbody></table></div>
<h3>Worked example</h3>
<p>A transmitter cannot be found by the handheld. The meter shows 12 mA in the loop and 2.4 V across the input resistor of the control system card.</p>
<div class="ibuc-fbox">R = V &divide; I = 2.4 V &divide; 0.012 A = 200 ohm<br>Minimum voltage for 250 ohm at 12 mA = 0.012 &times; 250 = 3 V</div>
<p>200 ohm is below 250 ohm, and 2.4 V is below the 3 V the Emerson table gives for 12 mA. Adding a 250 ohm resistor in series raises the total to 450 ohm and the handheld finds the device. The check above reproduces this example by default.</p>
<div class="ibuc-key"><b>Key insight:</b> never add a resistor in parallel with the device or the HART terminals. It must go in series with the loop, and the communicator clips across the resistor or across the device.</div>
<p>For the analog side of the same loop, use the <a href="'''+B+'''troubleshooting/4-20-ma-loop-fault-finder/">4 to 20 mA loop fault finder</a>. Look up command numbers in the <a href="'''+B+'''communication-protocols/hart-command-list/">HART command list</a>, and test yourself with the <a href="'''+B+'''practice-tests/hart-and-modbus-quiz/">HART and Modbus quiz</a>.</p>
<h2>HART Communication Fault Finder: Top Causes by Symptom</h2>'''+ALL,
 faq=[('Why does my HART communicator say no device found?','The most common causes are loop resistance below 250 ohm, a device without enough current or voltage, leads on the wrong terminals, a polling address the communicator does not scan, burst mode or a second master on the loop.'),
      ('Why does HART need a 250 ohm resistor?','The device signals by changing its current slightly. The communicator reads that as a voltage across the loop resistance, so it needs at least 250 ohm to get a large enough signal.'),
      ('Can I put the 250 ohm resistor in parallel?','No. The resistor goes in series with the loop. A resistor in parallel with the device or the HART terminals can stop communication.'),
      ('What polling address should a HART device have?','Address 0 for a single point to point device. In multidrop each device needs a unique address: 0 to 15 for HART 5 and 0 to 63 for HART 6 and 7.'),
      ('Why is my HART communication intermittent?','Usually noise between 500 Hz and 10 kHz from nearby power cables or a noisy supply, a shield grounded at both ends, a loose terminal, or too high cable RC on a long run.')],
 ymal=('hart-loop-resistor-in-hart-communication','How a HART loop resistor improves HART communication'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},S='''+DATA+''';
function draw(){var s=S[+$('hc-s').value],r=s[2];$('hc-c').textContent=r[0][0];$('hc-k').textContent=r[0][1];$('hc-f').textContent=r[0][2];
 var st=['Symptom chosen: '+s[0]].concat(s[1].map(function(x,i){return 'Quick test '+(i+1)+': '+x})).concat(['Causes below are ordered from most to least likely; check the top one first']);
 $('hc-steps').innerHTML=st.map(function(x){return '<li>'+x+'</li>'}).join('');
 $('hc-tab').innerHTML='<thead><tr><th>#</th><th>Likely cause</th><th>How to check</th><th>Fix</th></tr></thead><tbody>'+r.map(function(x,i){return '<tr'+(i===0?' class="hc-top"':'')+'><td>'+(i+1)+'</td><td>'+x[0]+'</td><td>'+x[1]+'</td><td>'+x[2]+'</td></tr>'}).join('')+'</tbody>'}
function fm(x){return String(Math.round(x*100000)/100000)}
function calc(){var I=parseFloat($('hc-i').value),U=parseFloat($('hc-u').value);
 if(!(I>0)||!(U>=0)){$('hc-r').textContent='Enter values';$('hc-m').textContent='';$('hc-v').textContent='';$('hc-st2').innerHTML='';return}
 var R=U/(I/1000),m=I/1000*250,ok=R>=250;
 $('hc-r').textContent=Math.round(R)+' ohm';$('hc-m').textContent=fm(m)+' V';
 $('hc-v').textContent=ok?'OK, 250 ohm or more':'Too low, add series resistance';
 $('hc-st2').innerHTML='<li>Current = '+fm(I)+' mA = '+fm(I/1000)+' A</li><li>R = '+fm(U)+' V &divide; '+fm(I/1000)+' A = '+Math.round(R)+' ohm</li><li>Minimum voltage for 250 ohm = '+fm(I/1000)+' &times; 250 = '+fm(m)+' V</li><li>'+(ok?'R is at least 250 ohm, so resistance is not the problem':'R is below 250 ohm: add about '+Math.ceil(250-R)+' ohm or more in series (a 250 ohm resistor is usual)')+'</li>'}
$('hc-s').addEventListener('change',draw);$('hc-i').addEventListener('input',calc);$('hc-u').addEventListener('input',calc);
[].forEach.call(document.querySelectorAll('[data-hc]'),function(b){b.addEventListener('click',function(){var v=b.getAttribute('data-hc').split(',');$('hc-i').value=v[0];$('hc-u').value=v[1];calc()})});
draw();calc();})();''')
