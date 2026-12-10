from tools_logic import CSS
import json
B='https://www.instrumentationblog.in/tools/troubleshooting/'
# Symptom: (name, quick test sequence, [(cause, how to check, fix)]) in order of likelihood.
# Sources opened 2026-12-10: Tameson "Common solenoid valve issues and fixes", InstrumentationTools
# "Solenoid valve troubleshooting", Valves Online "Troubleshooting solenoid valves" (servo assisted,
# direct acting and coupled diaphragm check lists) and the ROSS solenoid troubleshooting checklist
# published by Power and Motion (coil class 105 C, overheating causes).
S=[
('Valve does not open (NC valve energized)',
 ['Check whether the valve is normally closed or normally open before testing anything',
  'Measure the voltage at the coil with a multimeter and compare it with the voltage moulded on the coil',
  'Hold a screwdriver near the coil or lift it very slightly to feel the magnetic pull; never pull a powered coil off its tube'],
 [('No power at the coil','Meter reads 0 V at the coil plug, LED off','Check relay contacts, wiring, fuses and the PLC output'),
  ('Wrong voltage or frequency','Supply differs from the coil rating (AC or DC, 24 V, 110 V, 230 V)','Fit the correct coil or correct the supply'),
  ('Coil burnt or open circuit','Infinite resistance with the coil disconnected','Replace the coil, then find why it burnt'),
  ('Pressure differential too low for a pilot (servo assisted) valve','Inlet pressure below the minimum on the valve label','Raise the pressure or use a direct or semi direct operated valve that works from 0 bar'),
  ('Pressure differential too high','Two gauges show more than the maximum on the valve specification','Reduce the inlet pressure or choose a valve rated for it'),
  ('Dirt on the diaphragm or blocked bleed or pilot orifice','Valve worked before, fluid is dirty','Clean or replace the diaphragm, clean the bleed galleries and pilot orifice'),
  ('Manual override not reset','Override screw or lever not in the normal position','Return the manual override to its normal position'),
  ('Parts missing or wrongly assembled after service','Diaphragm upside down or spring missing','Reassemble with all parts the right way up')]),
('Valve does not close (NC valve de energized)',
 ['Confirm the coil is really de energized: remove the plug and see if the valve closes',
  'Check the fluid enters the port marked as inlet and the flow arrow points the right way',
  'Look for dirt or damage on the seat and diaphragm'],
 [('Coil still energized','Valve closes when the plug is removed','Fix the control output, a stuck relay or a wiring fault'),
  ('Valve fitted backwards','Flow arrow on the body points against the flow','Refit the valve in the right direction'),
  ('Dirt in the seat or on the diaphragm','Fluid passes even with the coil removed','Strip, clean the seat and diaphragm, replace damaged parts'),
  ('Blocked bleed hole in a pilot valve','Diaphragm cannot load and seal','Clean the bleed galleries and the pilot orifice'),
  ('Manual override left open','Override not in its normal position','Reset the manual override'),
  ('Plunger sticking in the armature tube','Plunger does not drop when the coil is removed','Clean or replace the plunger, replace a bent armature tube'),
  ('Damaged seat or diaphragm','Valve leaks even after cleaning','Replace the seat seal or diaphragm, or the valve')]),
('Valve opens only partly or flow is low',
 ['Read the minimum pressure differential on the valve label or data sheet',
  'Measure inlet and outlet pressure while the valve is energized',
  'Inspect strainers and fittings for dirt'],
 [('Pressure too low for a pilot operated valve','Differential below the minimum on the label','Use a valve that operates from 0 bar, such as a semi direct type or an electric ball valve'),
  ('Dirt in the seat, valve or fittings','Low flow with full pressure available','Clean the valve and fittings, fit an upstream strainer'),
  ('Dirt on the diaphragm','Diaphragm does not lift fully','Clean or replace the diaphragm'),
  ('Bent or damaged armature tube','Plunger rubs or sticks part way','Replace the valve or the armature tube assembly'),
  ('Corrosion inside the valve','Rust or deposits on internal parts','Replace corroded parts, check material suits the fluid'),
  ('Missing or broken parts','Spring or seal missing after repair','Fit the missing parts')]),
('Humming or buzzing',
 ['Note whether the coil is AC or DC; AC coils hum by nature',
  'Feel nearby pipes and brackets for vibration at the same frequency',
  'Check the plunger seats fully when energized'],
 [('Normal AC coil hum made louder by resonance','Nearby parts vibrate with the coil','Fix loose parts and pipes securely'),
  ('AC coil hum with the valve working normally','Hum is the only symptom','Fit a rectifier such as a power saver module'),
  ('Dirt or damage keeping the plunger from seating','Loud buzz and the coil runs hot','Clean the plunger and armature tube, replace damaged parts'),
  ('Pressure differential too high or pulsating','Noise changes with line pressure','Check the valve specification, pressure and flow, reduce pressure')]),
('Coil burnt or overheating',
 ['Measure the supply voltage, ideally over a full day, and compare it with the coil rating',
  'Check the plunger moves freely and is not blocked open',
  'Check ambient and fluid temperature, and how often the valve cycles'],
 [('Wrong voltage or frequency','Supply differs from the coil specification or wiring diagram','Replace the coil with the correct type'),
  ('Plunger blocked, high friction from dirt or damage','Melted bobbin: inrush current stayed high because the plunger did not close','Remove dirt, replace damaged parts, then fit a new coil'),
  ('Supply voltage too high','Coil overheats slowly without a melted bobbin','Bring the supply back within the coil rating'),
  ('Both coils of a double solenoid valve energized together','Control logic allows both outputs on','Interlock the two outputs in the program'),
  ('Medium or ambient temperature too high','Hot fluid or hot location','Move the valve to a cooler place, improve ventilation, check the valve rating'),
  ('Cycling faster than the coil can shed heat','Very high switching rate','Reduce the cycle rate or choose a coil for the duty'),
  ('Short circuit from water or fluid at the connection','Moisture in the plug or terminal box','Fix the seal, replace the coil, keep leads dry')]),
('Pulsing or chattering when operated',
 ['Check the fluid enters the correct inlet port',
  'Check the system pressure is above the minimum operating pressure',
  'Check the outlet line flows freely'],
 [('Fluid supplied to the wrong port','Flow arrow does not match the piping','Refit the valve the right way round'),
  ('Pressure below the minimum operating pressure','Gauge reading below the value on the label','Raise the pressure or choose a direct acting valve'),
  ('Outlet restricted','Outlet gallery or pipe partly blocked','Clear the outlet so it has full flow'),
  ('Dirty diaphragm or bleed galleries','Debris on the diaphragm','Clean or replace the diaphragm, clean the bleed galleries'),
  ('Armature air gap wrong','Operator air gap not as the manual shows','Reset the armature air gap as per the manual')]),
('Water hammer or loud bang on closing',
 ['Listen at the moment the valve closes',
  'Measure the line pressure and estimate the flow velocity',
  'Check for pulsation in the inlet line'],
 [('Fast closing valve on a high velocity liquid line','Bang each time the valve closes','Use a larger pipe to lower velocity, or a valve with a slower response'),
  ('Pressure too high','Gauge shows pressure near the valve maximum','Fit a pressure reducing valve upstream'),
  ('Rigid pipework transmitting the shock','Pipes shake on closing','Add a flexible hose or a buffer to damp the shock'),
  ('Pulsating inlet pressure','Gauge needle swings','Check the valve specification, pressure and flow, choose a suitable valve')])]
DATA=json.dumps(S)
ALL='<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Symptom</th><th>Most likely cause</th><th>Next most likely</th></tr></thead><tbody>'+''.join(f'<tr><td>{n}</td><td>{rows[0][0]}</td><td>{rows[1][0]}</td></tr>' for n,_,rows in S)+'</tbody></table></div>'
OPTS=''.join(f'<option value="{i}"{" selected" if i==0 else ""}>{s[0]}</option>' for i,s in enumerate(S))
T=dict(sec='troubleshooting',slug='solenoid-valve-fault-finder',short='Not opening, not closing, humming, burnt coil',
 title='Solenoid Valve Fault Finder: Not Opening, Humming, Burnt Coil',
 desc='Free solenoid valve fault finder: pick a symptom such as not opening, not closing, humming or a burnt coil to get likely causes, checks and fixes in order.',
 h1='Solenoid Valve Fault Finder',
 intro='Pick what the solenoid valve is doing. The finder lists the likely causes in order, how to check each one and the fix, plus the quick tests that split an electrical fault from a pressure, dirt or installation fault.',
 pills=['7 common symptoms','Causes in order','Checks and fixes','Coil and pressure tests'],
 test="document.getElementById('sv-c').textContent==='No power at the coil' && document.querySelectorAll('#sv-tab tbody tr').length===8 && document.getElementById('sv-v').textContent==='Coil voltage 21.6 V is 90 % of 24 V'",
 css=CSS+'''
.ibuc .sv-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:12px}
.ibuc tr.sv-top td{background:#fde9de;font-weight:700}''',
 tool='''<div class="sv-g"><div class="ibuc-field"><label for="sv-s">What is the valve doing?</label><select id="sv-s">'''+OPTS+'''</select></div>
<div class="ibuc-field"><label for="sv-r">Coil rated voltage (V)</label><input type="number" id="sv-r" value="24" min="1" step="any"></div>
<div class="ibuc-field"><label for="sv-m">Voltage measured at the coil (V)</label><input type="number" id="sv-m" value="21.6" min="0" step="any"></div></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Most likely cause</span><b id="sv-c"></b></div><div class="ibuc-o main"><span>First check</span><b id="sv-k"></b></div><div class="ibuc-o"><span>Fix</span><b id="sv-f"></b></div><div class="ibuc-o"><span>Coil voltage check</span><b id="sv-v"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="sv-steps"></ol></div>
<h3 style="margin-top:18px">Causes in order of likelihood</h3>
<div class="ibuc-tw"><table class="ibuc-t" id="sv-tab"></table></div>
<p class="tl-small">The coil voltage check only compares your reading with the rating. The allowed tolerance is in your coil data sheet; compare the percentage with it.</p>''',
 how='''<h2>How to Troubleshoot a Solenoid Valve</h2>
<p>A solenoid valve has two halves: an electrical coil that lifts a plunger, and a valve body with a seat, a diaphragm or a piston. Most faults sit in one of four places: the coil supply, the pressure across the valve, dirt in the valve, or the way it was installed. The finder above checks the cheap and common causes first, so you clean or rewire before you replace anything.</p>
<h3>Three quick tests</h3>
<p><b>Voltage test.</b> Measure the voltage at the coil plug, not at the panel. Compare it with the voltage moulded on the coil, and check AC or DC and the frequency. Enter both values above to see the reading as a percentage of the rating.</p>
<p><b>Magnet test.</b> With the coil energized, a screwdriver held near the coil should be pulled toward it. Do not pull a powered coil off its armature tube: without the plunger inside, an AC coil can burn out quickly.</p>
<p><b>Pressure test.</b> Pilot (servo assisted) valves use the line pressure to open and need a minimum pressure differential, printed on the label or data sheet. Direct acting and semi direct valves can work from 0 bar. A pilot valve on a low pressure line is a very common reason for a valve that will not open or opens only partly.</p>
<h3>Valve type changes the fault</h3>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Valve type</th><th>Needs line pressure?</th><th>Typical first fix</th></tr></thead><tbody>
<tr><td>Direct acting</td><td>No, works from 0 bar</td><td>Clean or replace the plunger (armature)</td></tr>
<tr><td>Servo assisted (pilot)</td><td>Yes, above the minimum on the label</td><td>Clean the diaphragm and bleed galleries</td></tr>
<tr><td>Semi direct (coupled diaphragm)</td><td>No</td><td>Clean the seat and diaphragm</td></tr>
</tbody></table></div>
<p>Valves Online notes that a servo assisted valve may open briefly when water is first applied with no power, and can take 4 to 5 seconds to charge up, especially in larger sizes.</p>
<h3>Why coils burn</h3>
<p>The ROSS troubleshooting checklist calls overheating the most common cause of solenoid failure. An AC coil draws a high inrush current until the plunger closes. If dirt or damage stops the plunger closing, the current stays high and the coil overheats; a melted bobbin is the sign. Overvoltage burns a coil more slowly, without the melted bobbin. Standard coils are insulation class 105 &deg;C (221 &deg;F), so a coil too hot to touch is not always overheated.</p>
<div class="ibuc-fbox">Coil voltage (% of rating) = measured voltage &divide; rated voltage &times; 100<br>21.6 V on a 24 V coil: 21.6 &divide; 24 &times; 100 = 90 %</div>
<h3>Worked example</h3>
<p>A normally closed 24 V DC valve on a cooling line will not open. The meter at the coil plug reads 21.6 V, which is 90 % of the rating, so power is present; compare that with the tolerance in the coil data sheet. The screwdriver is pulled toward the coil, so the coil works. The line pressure is 0.1 bar but in this example the label of the pilot valve asks for at least 0.5 bar, so the diaphragm cannot lift. Fitting a direct acting valve solves it. The finder opens with no power at the coil because that is the first thing to rule out.</p>
<div class="ibuc-key"><b>Key insight:</b> before replacing a burnt coil, find out why it burnt. A new coil on a stuck plunger, a wrong voltage or a valve cycling too fast will burn out again.</div>
<h3>Related tools</h3>
<p>Solenoid valves often trip on off safety valves, so also see the <a href="'''+B+'''esd-valve-fault-finder/">ESD valve fault finder</a>. For throttling valves use the <a href="'''+B+'''control-valve-fault-finder/">control valve fault finder</a> and the <a href="'''+B+'''valve-positioner-fault-finder/">valve positioner fault finder</a>.</p>
<h2>Solenoid Valve Fault Finder: Top Causes by Symptom</h2>'''+ALL,
 faq=[('Why is my solenoid valve not opening?','Check for power at the coil first, then the correct voltage, a burnt coil, a pressure differential too low for a pilot valve, dirt on the diaphragm or a manual override that was not reset.'),
      ('Why does a solenoid valve not close?','The coil may still be energized, the valve may be fitted backwards, dirt may hold the seat open or a pilot valve bleed hole may be blocked.'),
      ('Why does a solenoid valve hum?','AC coils hum by nature and nearby parts can make it louder by resonating. A loud buzz with a hot coil points to a plunger that does not seat fully.'),
      ('What causes a solenoid coil to burn out?','A wrong voltage or frequency, a plunger blocked by dirt so inrush current stays high, overvoltage, both coils of a double solenoid on together, high temperature, fast cycling or moisture in the connection.'),
      ('Why does a pilot operated solenoid valve need minimum pressure?','It uses the line pressure across the diaphragm to open. Below the minimum differential on the label it opens only partly or not at all; use a direct acting or semi direct valve instead.')],
 ymal=('solenoid-valve-working-principle','Solenoid valve working principle'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},S='''+DATA+''';
function vchk(){var r=+$('sv-r').value,m=+$('sv-m').value;if(!(r>0)||!(m>=0)||$('sv-m').value===''){$('sv-v').textContent='Enter rated and measured voltage';return ''}
 var p=Math.round(m/r*1000)/10;$('sv-v').textContent='Coil voltage '+m+' V is '+p+' % of '+r+' V';return 'Coil voltage: '+m+' / '+r+' x 100 = '+p+' % of rating; compare with the tolerance in the coil data sheet'}
function draw(){var s=S[+$('sv-s').value],r=s[2];$('sv-c').textContent=r[0][0];$('sv-k').textContent=r[0][1];$('sv-f').textContent=r[0][2];
 var v=vchk(),st=['Symptom chosen: '+s[0]].concat(s[1].map(function(x,i){return 'Quick test '+(i+1)+': '+x}));if(v)st.push(v);st.push('Causes below are ordered from most to least likely; check the top one first');
 $('sv-steps').innerHTML=st.map(function(x){return '<li>'+x+'</li>'}).join('');
 $('sv-tab').innerHTML='<thead><tr><th>#</th><th>Likely cause</th><th>How to check</th><th>Fix</th></tr></thead><tbody>'+r.map(function(x,i){return '<tr'+(i===0?' class="sv-top"':'')+'><td>'+(i+1)+'</td><td>'+x[0]+'</td><td>'+x[1]+'</td><td>'+x[2]+'</td></tr>'}).join('')+'</tbody>'}
$('sv-s').addEventListener('change',draw);['sv-r','sv-m'].forEach(function(k){$(k).addEventListener('input',draw)});draw();})();''')
