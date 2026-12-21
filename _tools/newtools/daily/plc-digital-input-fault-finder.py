from tools_more import EX
import json
# Sources opened 2026-12-21: Control.com "Troubleshooting for PLC modules and I/O devices" and "PLC input and output module
# troubleshooting techniques", DigiKey "Connecting a 2 wire proximity sensor to a PLC" (0.8 mA leakage x 11.7 k = 9.36 V;
# 4.7 k in parallel gives 2.7 V), Industrial Monitor Direct (NPN and leakage articles; pulse width = input delay + scan),
# ABB PM50xx digital inputs (type 1: 0 = below 5 V, undefined 5 to 15 V, 1 = 15 to 30 V, max 1 mA leakage), Beckhoff
# DK9222 (type 3: 5 V and 11 V limits), TI SLVAG20 (thresholds between 5 and 11 V), Schneider M241 input data,
# DigiKey switch debounce article (bounce about 1.5 ms).
B='https://www.instrumentationblog.in/tools/troubleshooting/'
S=[
('Input not seen: device is on, input LED is off',
 ['Look at the input LED on the module while the device is operated','Measure the voltage between the input terminal and its common while the device is on','Below 5 V means the signal never arrives, so work from the terminal back to the device'],
 [('Open circuit in the field wiring or a loose terminal','Voltage is present at the device but not at the input terminal; trace device by device','Repair the broken wire or tighten the terminal'),
  ('Input common not connected or on the wrong pole','A sinking input needs common at 0 V, a sourcing input needs common at +24 V','Correct the common wiring and measure again'),
  ('No supply to the sensor or switch','Meter across the sensor + and − reads far below 24 V, or its LED is dark','Check the fuse, the supply and the 0 V link between supplies'),
  ('Sensor output type does not match the input (NPN or PNP)','Sensor LED works, but the input never sees a voltage','Use PNP with a sinking input and NPN with a sourcing input'),
  ('Voltage lost on the way','Input terminal reads between 5 and 15 V with the device on','Find the drop: long thin cable, dirty contact or several 2 wire sensors in series'),
  ('Failed input channel','Correct voltage at the terminal, but no LED','Move the wire to a spare channel; replace the module if the spare works')]),
('Input always on: LED never goes off',
 ['Disconnect the field wire at the input terminal and watch the LED','LED goes off: the fault is in the field. LED stays on: the fault is in the module','Measure the terminal voltage with the device off; it must be below 5 V'],
 [('Leakage current from a 2 wire sensor or solid state switch','Off voltage at the terminal is above 5 V with the wire connected','Add a load resistor from input to common, or use a 3 wire sensor'),
  ('Contact welded or switch stuck','Isolate the supply, disconnect one wire and test the contact with a meter','Replace the switch or relay and check its load'),
  ('Signal wire shorted to the supply','Voltage stays with the device unplugged','Find and repair the damaged cable'),
  ('Normally closed contact mistaken for normally open','The input goes off when the device operates','Nothing is broken; correct the logic or the drawing after a safety check'),
  ('Failed input channel','LED stays on with the wire removed','Use a spare channel or replace the module')]),
('Sinking and sourcing mismatch: sensor LED works, input does not',
 ['Read the sensor label: PNP switches +24 V, NPN switches 0 V','Measure the input common: 0 V means a sinking input, +24 V means a sourcing input','Measure the sensor output wire with the target present and absent'],
 [('NPN sensor on a sinking input','Common is at 0 V and the sensor output pulls to 0 V, so no current can flow','Use a PNP sensor, or wire the group common to +24 V if the module is sink or source'),
  ('PNP sensor on a sourcing input','Common is at +24 V and the sensor output is also +24 V','Use an NPN sensor, or wire the group common to 0 V if the module allows it'),
  ('Mixed NPN and PNP sensors in one common group','Some channels in the group work and others never do','Keep one type per common group, or convert with an interposing relay'),
  ('Sensor supply and input supply have no shared 0 V','Voltage at the terminal drifts or reads close to zero','Link the 0 V of the two supplies if the design allows it')]),
('2 wire sensor stays on or drops out',
 ['Read the leakage current and minimum load current in the sensor data sheet','Measure the input voltage with no target; it must be below 5 V','Try the leakage check above with your own values'],
 [('Leakage current raises the off voltage','Off voltage = leakage × input resistance is above 5 V','Add a load resistor from input to common'),
  ('Input draws less than the minimum load current of the sensor','On current = (24 − sensor drop) ÷ input resistance is below the data sheet minimum','Add a load resistor so the sensor carries enough current'),
  ('Type 1 input used with a 2 wire solid state sensor','Module data sheet says type 1','Use a type 2 or type 3 input, or a 3 wire sensor'),
  ('Sensor voltage drop too high','On voltage at the terminal is under the signal 1 limit','Do not put 2 wire sensors in series; use a sensor with a lower drop')]),
('Input flickers or triggers falsely',
 ['Trend the input or use a counter to see how often it changes','Note what else switches at that moment: motors, contactors, solenoids','Check the off voltage; a value near the limit makes the input sensitive to noise'],
 [('Loose terminal or damaged cable','The LED flickers when the cable or terminal is moved','Remake the connection or replace the cable'),
  ('Electrical noise from motors, coils or solenoids','False signals line up with a load switching','Use shielded cable, route it away from power cables and suppress the coils'),
  ('Contact bounce','One operation counts several times; bounce lasts around a millisecond or more','Increase the input filter or add a debounce timer'),
  ('Voltage in the undefined band','Terminal reads between 5 V and the signal 1 limit','Remove the leakage or voltage drop that causes it'),
  ('Sensor at the edge of its range','Target distance is near the rated sensing distance','Move the sensor closer or fit one with a longer range')]),
('Short pulses are missed',
 ['Find the pulse length at the highest machine speed','Read the scan time in the PLC and the input delay in the module data','Compare: pulse length must be longer than input delay plus scan time'],
 [('Pulse shorter than input delay plus scan time','Example: 8 ms delay + 10 ms scan needs a pulse of at least 18 ms','Use a high speed counter, pulse catch or interrupt input'),
  ('Input filter set too long','Filter time is close to the pulse length','Reduce the filter, but keep it longer than the contact bounce'),
  ('Scan time has grown','Maximum scan time is far above the normal value','Shorten the task or read the input in a fast task'),
  ('Sensor switching frequency too low','Sensor data sheet limit is below the pulse rate','Fit a faster sensor or a larger target')]),
('LED is on but the program does not see it',
 ['Watch the raw input address online, not the tag used in the logic','Check the module status and the controller mode','Search the program for the address'],
 [('Wrong address or tag mapping','The raw input bit changes, the tag in the logic does not','Correct the address or alias'),
  ('Input is forced','The force indicator is on or the force table has an entry','Remove the force after a safety check'),
  ('Module fault or lost communication','Status LED on the module or adapter shows a fault','Restore the network, power or configuration of the rack'),
  ('Bit overwritten or logic not scanned','Cross reference shows the copied bit is written twice, or the routine is not called','Remove the duplicate write or call the routine')]),
('Whole group of inputs is dead',
 ['See which channels share a common; the fault usually follows the group','Measure 24 V at the field supply of the group','Check that the module status LED is healthy'],
 [('Group common wire open','All inputs on one common fail together','Repair the common wire or link'),
  ('Field supply fuse or breaker open','0 V at the supply terminals of the group','Find the short in the field first, then replace the fuse'),
  ('One shorted sensor pulls the supply down','Supply recovers when sensors are unplugged one by one','Replace the shorted sensor or cable'),
  ('Module or terminal block not seated','Status LED is off or shows a fault','Isolate the power, then reseat or replace the module')])]
DATA=json.dumps(S,ensure_ascii=False)
ALL='<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Symptom</th><th>Most likely cause</th><th>Next most likely</th></tr></thead><tbody>'+''.join(f'<tr><td>{n}</td><td>{r[0][0]}</td><td>{r[1][0]}</td></tr>' for n,_,r in S)+'</tbody></table></div>'
OPTS=''.join(f'<option value="{i}"{" selected" if i==0 else ""}>{s[0]}</option>' for i,s in enumerate(S))
T=dict(sec='troubleshooting',slug='plc-digital-input-fault-finder',short='Input not seen, always on, NPN and PNP mismatch',
 title='PLC Digital Input Fault Finder: Not Seen, Always On, NPN PNP',
 desc='Free PLC digital input fault finder: pick a symptom such as input not seen, always on or sinking and sourcing mismatch to get causes, checks and fixes.',
 h1='PLC Digital Input Fault Finder',
 intro='Pick what the 24 V DC input is doing. The finder lists the likely causes in order with a check and a fix for each, tells you if the voltage you measured is a valid 0 or 1, and works out if sensor leakage current is holding the input on.',
 pills=['8 symptoms','Causes in order','0 or 1 voltage check','Leakage resistor check'],
 test="document.getElementById('di-c').textContent.indexOf('Open circuit')===0 && document.querySelectorAll('#di-tab tbody tr').length===6 && document.getElementById('di-v').textContent.indexOf('Signal 1')===0 && document.getElementById('di-k').textContent==='9.36 V without resistor, 2.68 V with it'",
 css=EX+'''
.ibuc tr.di-top td{background:#fde9de;font-weight:700}''',
 tool='''<div class="ibuc-field"><label for="di-s">What is the input doing?</label><select id="di-s">'''+OPTS+'''</select></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Most likely cause</span><b id="di-c"></b></div><div class="ibuc-o"><span>First check</span><b id="di-h"></b></div><div class="ibuc-o"><span>Fix</span><b id="di-f"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="di-steps"></ol></div>
<h3 style="margin-top:18px">Causes in order of likelihood</h3>
<div class="ibuc-tw"><table class="ibuc-t" id="di-tab"></table></div>
<h3 style="margin-top:18px">Voltage and leakage check</h3>
<div class="g2"><div class="ibuc-field"><label for="di-t">Input type (IEC 61131 part 2)</label><select id="di-t"><option value="15" selected>Type 1 (signal 1 from 15 V)</option><option value="11">Type 3 (signal 1 from 11 V)</option></select></div>
<div class="ibuc-field"><label for="di-m">Volts between input and common</label><input type="number" id="di-m" value="21" step="any"></div>
<div class="ibuc-field"><label for="di-l">Sensor leakage current (mA)</label><input type="number" id="di-l" value="0.8" min="0" step="any"></div>
<div class="ibuc-field"><label for="di-r">Input resistance (kΩ)</label><input type="number" id="di-r" value="11.7" min="0" step="any"></div>
<div class="ibuc-field"><label for="di-p">Added load resistor (kΩ)</label><input type="number" id="di-p" value="4.7" min="0" step="any"></div></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Measured voltage means</span><b id="di-v"></b></div><div class="ibuc-o main"><span>Off voltage caused by leakage</span><b id="di-k"></b></div><div class="ibuc-o"><span>Leakage verdict</span><b id="di-j"></b></div></div>
<div class="ibuc-steps-box"><b>How the voltage check works</b><ol id="di-st2"></ol></div>
<p class="tl-small">For 24 V DC inputs. Always confirm the limits in the data sheet of your own module. Follow your site rules before working on live panels or removing forces.</p>''',
 how='''<h2>How to Troubleshoot a PLC Digital Input</h2>
<p>A digital input has only two answers, so the fault can be split quickly. Look at the input LED, measure the voltage between the terminal and its common, then look at the raw bit in the program. Those three readings tell you if the fault is in the field, in the module or in the logic.</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Terminal voltage</th><th>Input LED</th><th>Program bit</th><th>Look here</th></tr></thead><tbody>
<tr><td>Wrong</td><td>Matches the voltage</td><td>Matches the LED</td><td>Field device, wiring or supply</td></tr>
<tr><td>Correct</td><td>Wrong</td><td>Wrong</td><td>Common wiring or input channel</td></tr>
<tr><td>Correct</td><td>Correct</td><td>Wrong</td><td>Address, force, module status or logic</td></tr>
</tbody></table></div>
<h3>Which voltage counts as 0 or 1</h3>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>24 V DC input</th><th>Signal 0</th><th>Undefined</th><th>Signal 1</th></tr></thead><tbody>
<tr><td>Type 1</td><td>below 5 V</td><td>5 to 15 V</td><td>15 to 30 V</td></tr>
<tr><td>Type 3</td><td>below 5 V</td><td>5 to 11 V</td><td>11 to 30 V</td></tr>
</tbody></table></div>
<p>The ABB PM50xx data sheet lists the type 1 limits exactly this way, and also allows no more than 1 mA of leakage from a 2 wire proximity switch. A voltage in the undefined band may read as 0 today and 1 tomorrow, which explains many faults that come and go.</p>
<h3>Sinking and sourcing in one minute</h3>
<p>A sinking input has its common at 0 V and waits for +24 V, so it needs a PNP sensor. A sourcing input has its common at +24 V and waits for a path to 0 V, so it needs an NPN sensor. With the wrong pair the sensor LED still works, but no current can flow through the input. Many modules accept both types, one per common group, by wiring the common to 0 V or to +24 V.</p>
<h3>Worked example: leakage current</h3>
<p>DigiKey describes a 2 wire sensor with 0.8 mA leakage on an input of 11.7 kΩ. With no target the leakage alone gives 0.8 × 11.7 = 9.36 V, well above the 5 V limit. A 4.7 kΩ resistor from input to common makes the total 3.35 kΩ, and the off voltage falls to 0.8 × 3.35 = 2.68 V, a clean 0.</p>
<div class="ibuc-fbox">Off voltage (V) = leakage (mA) × input resistance (kΩ)<br>With a resistor: R total = Rin × Rp ÷ (Rin + Rp)<br>Shortest pulse seen = input delay + scan time</div>
<p>The resistor also helps the sensor reach its minimum load current. Check its heat: at 24 V a 4.7 kΩ resistor dissipates 24² ÷ 4700 = 0.12 W, so a 0.25 W part is the smallest sensible size.</p>
<div class="ibuc-key"><b>Key insight:</b> swap the wire to a spare channel before you replace a module. If the fault moves with the wire, the module is healthy and the problem is in the field.</div>
<h3>Related tools</h3>
<p>For 4 to 20 mA cards use the <a href="'''+B+'''plc-analog-input-fault-finder/">PLC analog input fault finder</a>. For the device itself see the <a href="'''+B+'''pressure-switch-fault-finder/">pressure switch fault finder</a>, and check the timing with the <a href="https://www.instrumentationblog.in/calculators/plc-signal/plc-response-time-calculator/">PLC response time calculator</a>.</p>
<h2>Top Causes by Symptom</h2>'''+ALL,
 faq=[('Why is my PLC digital input not turning on?','Usually an open wire, a common that is missing or on the wrong pole, no sensor supply, or an NPN and PNP mismatch. Measure the voltage between the input and its common with the device on.'),
      ('Why does a PLC input stay on all the time?','Common causes are leakage current from a 2 wire sensor, a welded contact or a wire shorted to +24 V. Remove the field wire: if the LED goes off, the fault is in the field.'),
      ('Does a sinking input need an NPN or a PNP sensor?','A sinking input needs a PNP sensor, which switches +24 V to the input. A sourcing input needs an NPN sensor, which switches the input to 0 V.'),
      ('What voltage is a logic 1 on a 24 V PLC input?','For IEC 61131 part 2 inputs, type 1 needs at least 15 V and type 3 at least 11 V. Both read 0 below 5 V, and the band between is undefined.'),
      ('How do I stop leakage current turning on a PLC input?','Fit a load resistor between the input and its common so the off voltage falls below 5 V, use a sensor with lower leakage, or change to a 3 wire sensor.')],
 ymal=('npn-and-pnp-proximity-sensors','NPN and PNP proximity sensors'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},S='''+DATA+r''';
function li(a){return a.map(function(x){return '<li>'+x+'</li>'}).join('')}
function draw(){var s=S[+$('di-s').value],r=s[2];$('di-c').textContent=r[0][0];$('di-h').textContent=r[0][1];$('di-f').textContent=r[0][2];
 $('di-steps').innerHTML=li(['Symptom chosen: '+s[0]].concat(s[1].map(function(x,i){return 'Quick test '+(i+1)+': '+x})).concat(['Causes below are ordered from most to least likely; check the top one first']));
 $('di-tab').innerHTML='<thead><tr><th>#</th><th>Likely cause</th><th>How to check</th><th>Fix</th></tr></thead><tbody>'+r.map(function(x,i){return '<tr'+(i===0?' class="di-top"':'')+'><td>'+(i+1)+'</td><td>'+x[0]+'</td><td>'+x[1]+'</td><td>'+x[2]+'</td></tr>'}).join('')+'</tbody>'}
function num(i){return $(i).value===''?NaN:+$(i).value}
function volt(){var on=+$('di-t').value,m=Math.abs(num('di-m')),l=num('di-l'),r=num('di-r'),p=num('di-p'),st=['Limits for this input type: signal 0 below 5 V, undefined 5 to '+on+' V, signal 1 from '+on+' to 30 V'];
 function state(v){return v<5?'Signal 0':v<on?'Undefined':v<=30?'Signal 1':'Above 30 V'}
 if(isNaN(m))$('di-v').textContent='Enter the measured voltage';else{var z=state(m);$('di-v').textContent=z+({'Signal 0':': valid off','Undefined':': can read 0 or 1','Signal 1':': valid on','Above 30 V':': over the limit, check the supply'}[z]);st.push('Your reading of '+m+' V falls in the band: '+z)}
 if(!(l>=0)||!(r>0)){$('di-k').textContent='Enter leakage and input resistance';$('di-j').textContent='';$('di-st2').innerHTML=li(st);return}
 var a=Math.min(l*r,24),has=p>0,t=has?r*p/(r+p):r,b=Math.min(l*t,24);
 st.push('Without resistor: '+l+' mA × '+r+' kΩ = '+(l*r).toFixed(2)+' V'+(l*r>24?', limited to the 24 V supply':''));
 if(has){st.push('With resistor: '+r+' × '+p+' ÷ ('+r+' + '+p+') = '+t.toFixed(2)+' kΩ, so '+l+' mA × '+t.toFixed(2)+' kΩ = '+b.toFixed(2)+' V');st.push('Resistor heat at 24 V: 24² ÷ '+(p*1000).toFixed(0)+' = '+(576/(p*1000)).toFixed(2)+' W; choose a rating at least twice this')}
 $('di-k').textContent=has?a.toFixed(2)+' V without resistor, '+b.toFixed(2)+' V with it':a.toFixed(2)+' V';
 $('di-j').textContent=a<5?'Below 5 V, no resistor needed':has?(b<5?'Resistor needed, and this one works':'Still 5 V or more, use a lower resistance'):'5 V or more, add a load resistor';
 $('di-st2').innerHTML=li(st)}
$('di-s').addEventListener('change',draw);$('di-t').addEventListener('change',volt);['di-m','di-l','di-r','di-p'].forEach(function(k){$(k).addEventListener('input',volt)});draw();volt();})();''')
