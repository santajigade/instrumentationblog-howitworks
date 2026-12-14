from tools_logic import CSS
import json
B='https://www.instrumentationblog.in/tools/troubleshooting/'
# Sources opened 2026-12-14: Tameson "Understanding the deadband of a pressure switch" (definition,
# chattering, mechanical deadband typically 10 to 30 % of setpoint, setpoint 10 reset 7 to 9),
# Fluke "Manual approach to pressure switch testing" (rising setpoint, falling reset, deadband test),
# Whitman Controls "How to Reduce Nuisance Trips in Industrial Automation" (narrow deadband, time delay
# of 2 to 3 s, snubber, vibration, VFD noise, thermal drift, sloshing), R.C. Worst "Pressure switch
# troubleshooting and maintenance" (debris in the nipple, contacts, screws, 40/60 switch) and GSI
# "The Pressure Switch Field Guide" (blocked or cracked sensing hose, condensate, diaphragm fatigue,
# pitted or burnt contacts, setpoint drift on older units, check the process before the switch).
S=[
('Switch does not trip at the setpoint',
 ['Read the real process pressure at the switch tapping with a test gauge or manometer',
  'Check the isolation valve is open and the sensing line or hose is clear and not cracked',
  'Test the switch on a hand pump: raise pressure slowly and note where the contact changes'],
 [('Pressure never reaches the setpoint (process fault, not the switch)','Test gauge at the tapping reads below the setpoint','Fix the process cause; do not lower the setpoint to make it trip'),
  ('Blocked port, sensing line or nipple','Debris, sludge or condensate in the port; isolation valve shut','Isolate and depressurize, clean the port and line, open the valve'),
  ('Cracked or loose sensing hose','Hose hardened, split or off the barb, switch sees atmosphere','Replace the hose and fittings'),
  ('Setpoint set too high or wrong switch fitted','Setpoint on the scale or label differs from the trip schedule','Set to the trip schedule; fit the exact replacement model'),
  ('Contacts pitted, burnt or spring fatigued','No continuity change on the hand pump even above setpoint','Replace the microswitch or the switch'),
  ('Diaphragm or bellows damaged','Switch does not respond on the hand pump; fluid in the housing','Replace the sensing element or the switch'),
  ('Wiring on the wrong contact (NO and NC swapped)','Continuity is opposite to the drawing','Rewire to the common and the correct NO or NC terminal')]),
('Chattering or rapid cycling',
 ['Watch the test gauge near the setpoint: does the pressure swing by more than the deadband?',
  'Calculate the deadband (enter the trip and reset values above)',
  'Check for pulsation from a pump or compressor, and for vibration at the mounting'],
 [('Deadband narrower than the normal pressure fluctuation','Pressure swing is larger than the trip minus reset difference','Widen the deadband or choose a switch with an adjustable deadband'),
  ('Pressure pulsation or spikes','Gauge needle shakes near the setpoint','Fit a snubber in the sensing line; add a PLC on delay of about 2 to 3 s'),
  ('Vibration at the mounting','Switch mounted on a pump or vibrating pipe','Remote mount on a bracket with a capillary or tube; consider a piston type switch'),
  ('Loose terminal screws or dirty contacts','Intermittent signal, screws not tight','Tighten all screws, clean or replace the contacts'),
  ('Diaphragm fatigue','Older switch, intermittent proving at the same pressure','Replace the switch and retest'),
  ('Electrical noise on long cables near drives','Input flickers with no pressure change, VFD nearby','Use shielded twisted pair, ground the shield at one end, separate from power cables')]),
('Trips at the wrong pressure (setpoint drift)',
 ['Calibrate on a hand pump: record the rising setpoint and the falling reset against a reference gauge',
  'Compare with the trip schedule and the value stamped on the switch',
  'Note the ambient and process temperature during the test'],
 [('Setpoint drift from age and spring wear','Trip point moved compared with the last calibration record','Recalibrate; replace the switch if it keeps drifting'),
  ('Temperature effect on the sensing element','Trip point changes as the plant warms up','Shield from heat, use a temperature compensated or stainless steel switch'),
  ('Wrong range switch fitted','Setpoint near the end of the adjustable range','Fit a switch whose range puts the setpoint mid range'),
  ('Adjusting screw moved by vibration or tampering','Lock nut loose, seal broken','Reset, tighten the lock nut and seal the adjustment'),
  ('Test made against a faulty gauge','Reference gauge out of calibration','Use a calibrated reference gauge or calibrator')]),
('Does not reset after the pressure returns',
 ['Check the switch is not a manual reset type (reset button on the housing)',
  'Compare the process pressure with the reset point, not with the setpoint',
  'Calculate the deadband: a wide deadband needs a large pressure change to reset'],
 [('Pressure has not passed the reset point yet','Pressure between the setpoint and the reset point','Wait for the process, or reduce the deadband if it is wider than the process needs'),
  ('Manual reset switch','Reset button or lever on the housing','Find the cause of the trip, then press the reset'),
  ('Deadband adjusted too wide','Trip minus reset is large compared with the setpoint','Reset the deadband to the value on the data sheet or trip schedule'),
  ('Mechanism sticking or contacts welded','Hand pump test shows no change on the way down','Replace the switch; check the load current against the contact rating')]),
('Nuisance trips with no real process fault',
 ['Log every trip with the time and the trend of the process pressure',
  'Look for spikes, water hammer or sloshing at the moment of the trip',
  'Check what changed: new drives, new pumps, seasons'],
 [('Short pressure spikes','Trend shows a sharp spike at the trip time','Fit a snubber; add a short time delay in the PLC'),
  ('Deadband too narrow','Trips close to normal operating pressure','Widen the deadband or move the setpoint away from normal operation'),
  ('Vibration','Trips when nearby machines start','Remote mount the switch, use a piston type element'),
  ('Electrical noise','Trips when a VFD or large motor starts','Shielded cable, single point ground, route away from power cables'),
  ('Switch near the end of its life','Trip frequency rising with no process change','Replace the switch')]),
('No output signal or always ON',
 ['Measure continuity between common and NO, then common and NC, with the switch isolated',
  'Measure the voltage at the PLC input card with the switch made and broken',
  'Check the load current against the contact rating on the data sheet'],
 [('Wiring fault or blown fuse','No voltage at the switch terminals','Repair the wiring and replace the fuse'),
  ('Contacts burnt open or pitted','No continuity in either state','Replace the switch or microswitch'),
  ('Contacts welded closed','Continuity never changes, always ON','Replace; use an interposing relay if the load exceeds the rating'),
  ('Wrong contact used (NO and NC)','Signal inverted compared with the drawing','Move the wire to the correct terminal'),
  ('PLC input fault','Voltage present but the input LED does not change','Test or replace the input channel')]),
('Leaking at the connection or housing',
 ['Isolate and depressurize before touching the fitting',
  'Check the thread, seal and hose at the process connection',
  'Look for process fluid inside the housing'],
 [('Loose or damaged fitting or seal','Leak at the thread or the hose barb','Refit with a new seal and the right thread sealant'),
  ('Hardened or cracked hose','Hose split at the barb','Replace the hose'),
  ('Ruptured diaphragm or bellows','Fluid inside the housing','Replace the switch at once, check the pressure rating and overpressure')])]
DATA=json.dumps(S)
ALL='<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Symptom</th><th>Most likely cause</th><th>Next most likely</th></tr></thead><tbody>'+''.join(f'<tr><td>{n}</td><td>{rows[0][0]}</td><td>{rows[1][0]}</td></tr>' for n,_,rows in S)+'</tbody></table></div>'
OPTS=''.join(f'<option value="{i}"{" selected" if i==0 else ""}>{s[0]}</option>' for i,s in enumerate(S))
T=dict(sec='troubleshooting',slug='pressure-switch-fault-finder',short='Not tripping, chattering, drift, deadband',
 title='Pressure Switch Fault Finder: Not Tripping, Chattering, Deadband',
 desc='Free pressure switch fault finder: pick a symptom such as not tripping, chattering or setpoint drift to get causes, checks and fixes, plus a deadband check.',
 h1='Pressure Switch Fault Finder',
 intro='Pick what the pressure switch is doing. The finder lists the likely causes in order with how to check and fix each one. Enter the trip and reset pressures to check the deadband, the most common reason for chattering and for a switch that will not reset.',
 pills=['7 common symptoms','Causes in order','Checks and fixes','Deadband check'],
 test="document.getElementById('ps-c').textContent==='Pressure never reaches the setpoint (process fault, not the switch)' && document.querySelectorAll('#ps-tab tbody tr').length===7 && document.getElementById('ps-d').textContent==='2 bar = 20 % of setpoint'",
 css=CSS+'''
.ibuc .ps-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:12px}
.ibuc tr.ps-top td{background:#fde9de;font-weight:700}''',
 tool='''<div class="ps-g"><div class="ibuc-field" style="grid-column:1/-1"><label for="ps-s">What is the switch doing?</label><select id="ps-s">'''+OPTS+'''</select></div>
<div class="ibuc-field"><label for="ps-t">Setpoint (trip pressure)</label><input type="number" id="ps-t" value="10" step="any"></div>
<div class="ibuc-field"><label for="ps-r">Reset pressure</label><input type="number" id="ps-r" value="8" step="any"></div>
<div class="ibuc-field"><label for="ps-u">Unit</label><select id="ps-u"><option>bar</option><option>psi</option><option>kPa</option><option>MPa</option></select></div></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Most likely cause</span><b id="ps-c"></b></div><div class="ibuc-o main"><span>First check</span><b id="ps-k"></b></div><div class="ibuc-o"><span>Fix</span><b id="ps-f"></b></div><div class="ibuc-o"><span>Deadband</span><b id="ps-d"></b></div><div class="ibuc-o"><span>Deadband check</span><b id="ps-dv"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="ps-steps"></ol></div>
<h3 style="margin-top:18px">Causes in order of likelihood</h3>
<div class="ibuc-tw"><table class="ibuc-t" id="ps-tab"></table></div>
<p class="tl-small">The 10 to 30 % band is the typical mechanical deadband quoted by Tameson. Your switch data sheet gives the actual fixed or adjustable range.</p>''',
 how='''<h2>How to Troubleshoot a Pressure Switch</h2>
<p>A pressure switch changes a contact when the process pressure crosses a setpoint, and changes it back at the reset point. Most faults fall into four groups: the pressure really is not where you think it is, the sensing line is blocked or leaking, the setpoint or deadband is wrong for the process, or the contacts and wiring have failed. Always confirm the real pressure with a test gauge before blaming the switch; field guides note the switch itself is rarely the first cause.</p>
<h3>Setpoint, reset and deadband</h3>
<p>The setpoint is the pressure where the contact changes. The reset point is where it changes back. The difference is the deadband, also called differential or hysteresis. It exists to stop the switch chattering when the pressure hovers near the setpoint. Tameson gives a typical mechanical deadband of 10 to 30 % of the setpoint: a switch set at 10 resets somewhere between 7 and 9.</p>
<div class="ibuc-fbox">Deadband = | setpoint &minus; reset point |<br>Deadband (% of setpoint) = deadband &divide; setpoint &times; 100</div>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Deadband</th><th>What to expect</th><th>Typical use</th></tr></thead><tbody>
<tr><td>Narrow (below about 10 %)</td><td>Fast response, risk of chattering if the pressure fluctuates</td><td>Alarms and safety trips</td></tr>
<tr><td>Typical mechanical (10 to 30 %)</td><td>Stable switching</td><td>General use</td></tr>
<tr><td>Wide (above 30 %)</td><td>Long time before reset, fewer pump or compressor starts</td><td>On off control of pumps and compressors</td></tr>
</tbody></table></div>
<h3>Testing on a hand pump</h3>
<p>Isolate the switch, connect a meter across common and NO, and connect a hand pump with a reference gauge. Raise the pressure slowly until the meter shows the contact change: that is the rising setpoint. Then lower it slowly until it changes back: that is the falling reset. Fluke describes this as the way to find errors in both the setpoint and the deadband. A pump switch marked 40/60, for example, should close at 40 psi and open at 60 psi.</p>
<h3>Worked example</h3>
<p>A high pressure switch on a compressor is set to trip at 10 bar and resets at 8 bar. The deadband is 10 &minus; 8 = 2 bar, which is 2 &divide; 10 &times; 100 = 20 % of the setpoint, inside the typical mechanical band. If the normal pressure ripple were 3 bar, the switch would still chatter, so the fix would be a snubber or a wider deadband, not a new switch.</p>
<div class="ibuc-key"><b>Key insight:</b> chattering is usually a deadband or pulsation problem, and a switch that will not reset is often working exactly as set. Check the deadband against the real pressure swing before replacing anything.</div>
<h3>Related tools</h3>
<p>If the signal comes from a transmitter instead, use the <a href="'''+B+'''pressure-transmitter-fault-finder/">pressure transmitter fault finder</a>. For the PLC side see the <a href="'''+B+'''plc-analog-input-fault-finder/">PLC analog input fault finder</a>, and for the valve the switch trips use the <a href="'''+B+'''solenoid-valve-fault-finder/">solenoid valve fault finder</a>.</p>
<h2>Pressure Switch Fault Finder: Top Causes by Symptom</h2>'''+ALL,
 faq=[('Why is my pressure switch not tripping?','First check the real pressure at the tapping with a test gauge. Then look for a blocked port or sensing line, a cracked hose, a wrong setpoint, burnt contacts or a damaged diaphragm.'),
      ('What causes a pressure switch to chatter?','A deadband narrower than the normal pressure swing, pressure pulsation, vibration, loose screws or dirty contacts. A snubber, a short PLC time delay or a wider deadband usually cures it.'),
      ('What is deadband in a pressure switch?','The difference between the setpoint, where the contact changes, and the reset point, where it changes back. Mechanical switches typically have 10 to 30 % of the setpoint.'),
      ('How do you test a pressure switch?','Isolate it, connect a meter across common and NO, then use a hand pump and reference gauge. Record the rising setpoint and the falling reset and compare with the trip schedule.'),
      ('Why does a pressure switch not reset?','The pressure may not have passed the reset point yet, the deadband may be set too wide, it may be a manual reset type, or the mechanism or contacts may be stuck.')],
 ymal=('pressure-switch-troubleshooting','Pressure Switch Troubleshooting: Fault Table and Calculator'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},S='''+DATA+''';
function r(x){return Math.round(x*1000)/1000}
function db(){var t=+$('ps-t').value,s=+$('ps-r').value,u=$('ps-u').value;if($('ps-t').value===''||$('ps-r').value===''||!(t>0)){$('ps-d').textContent='Enter setpoint and reset';$('ps-dv').textContent='';return []}
 var d=Math.abs(t-s),p=Math.round(d/t*1000)/10,v=d===0?'Zero deadband: the switch will chatter':p<10?'Narrow: chattering risk if the pressure fluctuates':p<=30?'Within the typical 10 to 30 % mechanical band':'Wide: slow to reset';
 $('ps-d').textContent=r(d)+' '+u+' = '+p+' % of setpoint';$('ps-dv').textContent=v;
 return ['Deadband = | '+t+' - '+s+' | = '+r(d)+' '+u,'Deadband % = '+r(d)+' / '+t+' x 100 = '+p+' %: '+v]}
function draw(){var s=S[+$('ps-s').value],x=s[2];$('ps-c').textContent=x[0][0];$('ps-k').textContent=x[0][1];$('ps-f').textContent=x[0][2];
 var st=['Symptom chosen: '+s[0]].concat(s[1].map(function(y,i){return 'Quick test '+(i+1)+': '+y}),db());st.push('Causes below are ordered from most to least likely; check the top one first');
 $('ps-steps').innerHTML=st.map(function(y){return '<li>'+y+'</li>'}).join('');
 $('ps-tab').innerHTML='<thead><tr><th>#</th><th>Likely cause</th><th>How to check</th><th>Fix</th></tr></thead><tbody>'+x.map(function(y,i){return '<tr'+(i===0?' class="ps-top"':'')+'><td>'+(i+1)+'</td><td>'+y[0]+'</td><td>'+y[1]+'</td><td>'+y[2]+'</td></tr>'}).join('')+'</tbody>'}
$('ps-s').addEventListener('change',draw);$('ps-u').addEventListener('change',draw);['ps-t','ps-r'].forEach(function(k){$(k).addEventListener('input',draw)});draw();})();''')
