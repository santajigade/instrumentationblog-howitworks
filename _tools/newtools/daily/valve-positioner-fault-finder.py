from tools_logic import CSS
import json
B='https://www.instrumentationblog.in/tools/troubleshooting/'
# Symptom: (name, quick test sequence, [(cause, how to check, fix)]) in order of likelihood.
# Sources: Fisher FIELDVUE DVC6200 HW2 instruction manual (Table 6 3 and Table 1 2) and the
# cncontrolvalve.com positioner commissioning and troubleshooting guide.
S=[
('Valve does not move',
 ['Measure the real current at the positioner terminals with a meter, not the DCS display',
  'If the current is right, watch the positioner output gauge while the signal changes',
  'If the output pressure changes but the actuator does not move, look at the actuator and valve, not the positioner'],
 [('No instrument air or supply valve closed','Supply gauge reads zero or very low','Open the supply, clear or replace the filter regulator element'),
  ('No signal or wrong polarity at the terminals','Meter reads 0 mA or the loop is open','Fix wiring, polarity, loose terminals and the DCS output'),
  ('Positioner out of service, in manual or locked','Mode shown on the display or by HART','Return the positioner to In Service and the analog control mode'),
  ('Solenoid valve or trip device venting the actuator','Solenoid de energized or interlock active','Reset the trip and confirm the solenoid wiring'),
  ('Handwheel engaged or mechanical stop','Handwheel not in neutral, travel stop set','Release the handwheel, reset stops'),
  ('Actuator diaphragm or piston seal leaking','Output pressure rises but air escapes from the actuator','Repair the diaphragm or seals'),
  ('Stem, trim or packing seized','Valve does not move with full output pressure','Inspect stem, packing, guides and trim'),
  ('I/P converter or relay failed','Correct current but no output pressure','Repair or replace the I/P module or relay, then recalibrate')]),
('Valve hunts or oscillates',
 ['Put the loop in manual and give fixed position commands',
  'Stable in manual but cycling in auto: the process controller tuning or measurement is the cause',
  'Cycling in manual too: positioner tuning, friction, air supply or linkage'],
 [('Positioner gain or tuning set too high','Cycles in manual with steady supply pressure','Choose a lower tuning set or reduce gain in small steps'),
  ('Stick slip from packing friction','Valve sticks, then jumps past the target','Correct packing, then retune; auto tune cannot fix friction'),
  ('Loose feedback linkage or coupling','Play in the lever or rotary coupling','Tighten or replace the linkage and recalibrate'),
  ('Unstable air supply or faulty regulator','Supply gauge jumps during movement','Repair the regulator, check air capacity'),
  ('Booster bypass misadjusted or small actuator volume','Hunting started after adding a booster','Adjust the booster bypass, use a less aggressive tuning set'),
  ('Process controller tuning too aggressive','Stable in manual, cycles only in auto','Retune the PID loop'),
  ('Valve oversized or working near the seat','Valve works close to the seat most of the time','Review valve sizing and trim'),
  ('Dirty or damaged I/P or relay','Drive signal stays high or low, contaminated air','Clean the supply screen, replace I/P O rings or the I/P module')]),
('Wrong position or offset',
 ['Compare the real stem position with the display, feedback signal and DCS',
  'Move the valve to 0, 25, 50, 75 and 100% and record each reading',
  'Right at the ends but wrong in between points to linkage geometry'],
 [('Feedback lever or pin in the wrong position','Lever pin does not match the travel marked on the lever','Set the pin for the valve travel and recalibrate'),
  ('Travel calibration out of date','Valve does not reach 0% or 100% at 4 and 20 mA','Run the travel calibration again'),
  ('Rotary coupling slipping or shaft misaligned','Feedback jumps or drifts without movement','Realign and tighten the coupling'),
  ('Wrong travel range or direction configured','Feedback reaches 100% before full travel or moves the wrong way','Correct travel range, action and feedback direction'),
  ('Analog input not matching the loop current','Displayed input differs from the current measured with a meter','Check analog control mode, moisture in the terminal box, analog input calibration'),
  ('DCS or feedback transmitter scaling wrong','Valve is right but the DCS shows another value','Correct the engineering range and the 4 to 20 mA feedback scaling'),
  ('Backlash in linkage','Different readings going up and coming down','Remove play in the linkage')]),
('Slow or sluggish response',
 ['Time the opening and closing strokes separately',
  'Watch the supply pressure during a stroke: if it collapses, the air supply is too small',
  'If only one direction is slow, check that output path and its exhaust'],
 [('Blocked filter or undersized regulator','Supply pressure drops while the valve moves','Replace the filter element, use a larger regulator'),
  ('Small or long tubing, restriction in the line','Tubing smaller than recommended or kinked','Use larger tubing (3/8 in recommended for the DVC6200), remove restrictions'),
  ('Exhaust port or speed control restricted','Slow in the exhaust direction only','Clean the exhaust, open the speed control'),
  ('High packing friction','Output changes but the stem starts late','Adjust or replace packing'),
  ('Tuning set too slow or travel ramp limit configured','Steps are slow even with good air','Select a faster tuning set, check ramp rate settings'),
  ('Large actuator for the positioner capacity','Both directions slow with good supply','Add a volume booster or choose a higher capacity positioner'),
  ('Restricted I/P passages or relay fault','Response poor after a clean supply check','Clean the I/P screen, check the relay, recalibrate')]),
('Calibration fails',
 ['Write down the exact error message before trying again',
  'Check the valve can reach both ends when stroked by hand or by local output',
  'Confirm the feedback reading changes smoothly over the full stroke'],
 [('Wrong actuator type or action configured','Single or double acting and air to open or close set wrong','Correct the configuration, then calibrate'),
  ('Supply too low to reach the end','Valve stops short of full travel','Raise supply to at least the actuator need plus margin'),
  ('Feedback lever outside its allowed range','Travel sensor reading saturates near an end','Reposition the lever or magnet assembly within its range'),
  ('Handwheel engaged or mechanical stop','Valve hits a stop before the seat','Release the handwheel, reset stops'),
  ('Output ports wrongly connected','Valve moves the wrong way during calibration','Correct the tubing to the actuator ports'),
  ('Linkage loose, slipping or binding','Feedback changes in steps or jumps','Tighten or replace linkage and coupling'),
  ('Configuration protection or out of service state','Calibration menu refused','Set the instrument out of service and allow configuration, then restart')]),
('No HART communication',
 ['Measure the voltage at the positioner loop terminals',
  'Confirm the loop current is at least 4 mA',
  'Check the polling address and the HART resistance in the loop'],
 [('Not enough voltage available at the terminals','Voltage available below what the manual asks (10 V DC for the DVC6200)','Reduce loop load or raise the supply voltage'),
  ('Loop current below 4 mA','DCS output at minimum below 3.8 mA','Set the minimum output to at least 3.8 mA, better 4 mA'),
  ('Wrong polling address','Device found only on a scan of all addresses','Set the polling address to 0 for a point to point loop'),
  ('Controller output impedance too low','Communication lost only when connected to the DCS card','Install a HART filter after checking compliance voltage'),
  ('Cable capacitance too high or shield grounded twice','Long cable run, shield tied at both ends','Ground the shield at the control system end only, check cable limits'),
  ('Wiring polarity or terminal fault','Loop works intermittently','Check connections, polarity and terminal box continuity')]),
('Air leak or high air use',
 ['Check the normal steady state air use of this model first; many positioners bleed by design',
  'Hold the valve at mid travel and see if the output pressure settles',
  'Spray leak detection fluid on fittings, tubing and the actuator'],
 [('Leaking tubing or fittings','Bubbles at joints','Tighten or replace fittings and tubing'),
  ('Actuator diaphragm or piston seal leak','Air at the actuator vent, output never settles','Repair the actuator'),
  ('Positioner chasing a position it cannot reach','Output saturated, valve against a stop or stuck','Clear the mechanical problem or recalibrate'),
  ('Relay or internal seal damage','Continuous exhaust with the valve still','Replace the relay or seals'),
  ('Dirty or wet air','Oil or water in the filter bowl','Fix air treatment, then clean the positioner'),
  ('Supply pressure above the rating','Supply gauge above the maximum on the nameplate','Reduce the supply to the permitted value')])]
DATA=json.dumps(S)
ALL='<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Symptom</th><th>Most likely cause</th><th>Next most likely</th></tr></thead><tbody>'+''.join(f'<tr><td>{n}</td><td>{rows[0][0]}</td><td>{rows[1][0]}</td></tr>' for n,_,rows in S)+'</tbody></table></div>'
OPTS=''.join(f'<option value="{i}"{" selected" if i==0 else ""}>{s[0]}</option>' for i,s in enumerate(S))
T=dict(sec='troubleshooting',slug='valve-positioner-fault-finder',short='No movement, hunting, wrong position, calibration',
 title='Valve Positioner Fault Finder: Hunting, No Movement, Offset',
 desc='Free valve positioner fault finder: pick a symptom such as no movement, hunting, wrong position or failed calibration to get likely causes and fixes.',
 h1='Valve Positioner Fault Finder',
 intro='Pick what the control valve and positioner are doing. The finder lists the likely causes in order, how to check each one and the fix, plus the quick tests that split a positioner fault from an air, actuator or loop fault.',
 pills=['7 common symptoms','Causes in order','Checks and fixes','Smart positioner limits'],
 test="document.getElementById('vp-c').textContent==='No instrument air or supply valve closed' && document.querySelectorAll('#vp-tab tbody tr').length===8",
 css=CSS+'''
.ibuc .vp-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:12px}
.ibuc tr.vp-top td{background:#fde9de;font-weight:700}''',
 tool='''<div class="vp-g"><div class="ibuc-field"><label for="vp-s">What is the valve doing?</label><select id="vp-s">'''+OPTS+'''</select></div></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Most likely cause</span><b id="vp-c"></b></div><div class="ibuc-o main"><span>First check</span><b id="vp-k"></b></div><div class="ibuc-o"><span>Fix</span><b id="vp-f"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="vp-steps"></ol></div>
<h3 style="margin-top:18px">Causes in order of likelihood</h3>
<div class="ibuc-tw"><table class="ibuc-t" id="vp-tab"></table></div>''',
 how='''<h2>How to Troubleshoot a Valve Positioner</h2>
<p>A positioner compares the 4 to 20 mA command with the measured stem or shaft position and drives air into the actuator until they match. Most "positioner faults" are not in the positioner at all: they are air supply, actuator, linkage, valve friction or loop problems. The finder above follows that order, so you check the cheap and common causes before you replace hardware.</p>
<h3>Three quick tests</h3>
<p><b>Signal test.</b> Measure the current at the positioner terminals with a meter. The DCS display shows what the card intends, not what reaches the field.</p>
<p><b>Output test.</b> Change the command and watch the positioner output gauge. No output change with the right current points to the positioner, its I/P or relay. Output change with no stem movement points to the actuator, the valve or a mechanical lock.</p>
<p><b>Manual test.</b> For hunting, put the loop in manual. If the valve is steady in manual but cycles in auto, retune the process controller. If it also cycles in manual, look at positioner tuning, friction and the air supply.</p>
<h3>Typical limits for a smart positioner</h3>
<p>The figures below are from the Fisher FIELDVUE DVC6200 instruction manual. Other makes are similar but always check your own manual.</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Item</th><th>DVC6200 value</th></tr></thead><tbody>
<tr><td>Minimum control current</td><td>4.0 mA</td></tr>
<tr><td>Minimum current without processor restart</td><td>3.5 mA</td></tr>
<tr><td>Voltage available at terminals</td><td>9.5 V DC for analog control, 10 V DC for HART</td></tr>
<tr><td>Equivalent input impedance</td><td>500 ohm (10 V at 20 mA)</td></tr>
<tr><td>Supply pressure, minimum recommended</td><td>0.3 bar (5 psig) above the actuator maximum requirement</td></tr>
<tr><td>Supply pressure, maximum</td><td>10.0 bar (145 psig) or the actuator rating, whichever is lower</td></tr>
<tr><td>Air quality</td><td>ISA 7.0.01: particles up to 40 µm, 5 µm filtration recommended</td></tr>
<tr><td>I/P coil resistance</td><td>1680 to 1860 ohm</td></tr>
</tbody></table></div>
<h3>Worked example</h3>
<p>A valve does not move when the operator changes the output from 20% to 60%. The meter at the terminals reads 13.6 mA, which is correct for 60%, so the signal is fine. The supply gauge reads 0 bar: the filter regulator was isolated after maintenance. Opening the supply makes the valve stroke at once. This is why the finder opens with "No instrument air or supply valve closed" as the most likely cause for a valve that does not move.</p>
<div class="ibuc-fbox">Current for a command = 4 + 16 × (command % ÷ 100) mA<br>60% command: 4 + 16 × 0.6 = 13.6 mA</div>
<div class="ibuc-key"><b>Key insight:</b> do not run auto calibration or auto tune again and again on a valve that sticks. Repeated tuning cannot fix friction or a loose coupling; fix the mechanics first, then calibrate once.</div>
<h3>Related tools</h3>
<p>For the valve body and actuator, use the <a href="'''+B+'''control-valve-fault-finder/">control valve fault finder</a>. For signal problems, the <a href="'''+B+'''4-20-ma-loop-fault-finder/">4 to 20 mA loop fault finder</a> walks through the loop, and the <a href="'''+B+'''esd-valve-fault-finder/">ESD valve fault finder</a> covers on off safety valves.</p>
<h2>Valve Positioner Fault Finder: Top Causes by Symptom</h2>'''+ALL,
 faq=[('Why does my valve positioner hunt?','Usually positioner gain set too high, stick slip from packing friction, a loose feedback linkage or an unstable air supply. If it only hunts in auto, the process controller tuning is the cause.'),
      ('Why does a control valve not move with a 4 to 20 mA signal?','Check the air supply first, then the real current at the terminals, the positioner mode, a tripped solenoid, an engaged handwheel and finally the actuator and valve for leaks or seizure.'),
      ('Why does the positioner show the wrong valve position?','The feedback lever pin may be in the wrong hole, the coupling may slip, the travel calibration may be old, or the DCS scaling may be wrong.'),
      ('What supply pressure does a positioner need?','At least the actuator maximum requirement plus a margin; the DVC6200 manual asks for 0.3 bar (5 psig) above the actuator requirement and no more than 10 bar or the actuator rating.'),
      ('Why will a HART positioner not communicate?','Common causes are too little voltage at the terminals, loop current below 4 mA, a wrong polling address, low controller impedance or a shield grounded at both ends.')],
 ymal=('valve-positioner-troubleshooting','Valve positioner troubleshooting'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},S='''+DATA+''';
function draw(){var s=S[+$('vp-s').value],r=s[2];$('vp-c').textContent=r[0][0];$('vp-k').textContent=r[0][1];$('vp-f').textContent=r[0][2];
 var st=['Symptom chosen: '+s[0]].concat(s[1].map(function(x,i){return 'Quick test '+(i+1)+': '+x})).concat(['Causes below are ordered from most to least likely; check the top one first']);
 $('vp-steps').innerHTML=st.map(function(x){return '<li>'+x+'</li>'}).join('');
 $('vp-tab').innerHTML='<thead><tr><th>#</th><th>Likely cause</th><th>How to check</th><th>Fix</th></tr></thead><tbody>'+r.map(function(x,i){return '<tr'+(i===0?' class="vp-top"':'')+'><td>'+(i+1)+'</td><td>'+x[0]+'</td><td>'+x[1]+'</td><td>'+x[2]+'</td></tr>'}).join('')+'</tbody>'}
$('vp-s').addEventListener('change',draw);draw();})();''')
