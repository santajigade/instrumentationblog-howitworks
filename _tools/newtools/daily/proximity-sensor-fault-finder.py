from tools_logic import CSS
import json
B='https://www.instrumentationblog.in/tools/'
# Sources opened 2026-12-30: Balluff "Inductive proximity sensor targets: material does matter" (standard target
# Fe360 1 mm square; correction factors steel 1.0, stainless 0.6 to 1.0, aluminum 0.30 to 0.45, brass 0.35 to
# 0.50, copper 0.25 to 0.45), Baumer "Working principle of inductive sensors" (Sn, Sr 90 to 110 % of Sn,
# Su, Sa up to 81 % of Sn, same factors), Pepperl+Fuchs inductive sensor fault repair FAQ (not detected:
# operating distance, NPN/PNP, NC/NO, 10 to 30 V, reduction factor, target size and speed; switching too
# early: flush or non flush, recessed mounting, second sensor too close, metal nearby, contamination),
# DigiKey "Connecting a 2 wire proximity sensor to a PLC" (3 mA minimum load, 0.8 mA leakage, 3 V residual,
# 11.7 kOhm input gives 1.8 mA and 9.36 V off state, 4.7 kOhm load resistor), Fabrico "Proximity sensor
# troubleshooting" (symptom table, IEC 60947 5 2 Sa no more than 0.81 Sn, run at about 80 % of corrected
# distance, swap test, M12 pin 4 black NO), Balluff "What is a capacitive sensor" (dielectric constant,
# sensitivity adjustment, high sensitivity influenced by temperature, humidity and dirt) and Industrial Monitor
# Direct "Capacitive sensor random triggering" (VFD noise, static on rubber belts, grounding above 2 V AC,
# shield at one end, 300 mm separation, lower sensitivity).
S=[
('Target not detected, sensor LED never changes',
 ['Check the power LED, then measure the supply at the sensor connector (most DC sensors need 10 to 30 V)',
  'Measure the gap to the target and compare it with the assured distance below for the target material',
  'Present a piece of mild steel by hand to the sensing face; if it switches, the sensor is fine and the application is the problem'],
 [('No supply or wrong supply voltage','No power LED, or the voltage at the connector is outside the data sheet range','Restore the supply, replace the fuse, repair the wiring'),
  ('Target beyond the assured operating distance','Measured gap larger than 0.81 × Sn × material factor','Move the sensor closer; aim for about 80 % of the corrected distance'),
  ('Non ferrous target (aluminum, brass, copper) cuts the range','Steel target switches by hand but the real part does not','Move closer, or fit an extended range or Factor 1 sensor'),
  ('Target smaller than the standard target or moving too fast','Target narrower than the sensing face, or passes faster than the switching frequency allows','Use a larger target or flag; check the switching frequency on the data sheet'),
  ('Broken cable or connector','Steel test fails too; continuity fails while flexing the cable','Replace the cable; use a flex rated cable in moving applications'),
  ('Sensor electronics failed','Correct supply, steel test fails, a known good identical sensor works','Replace the sensor')]),
('Sensor LED switches but the PLC input does not',
 ['Measure the voltage between the output wire and 0 V with the target present and absent',
  'Check the sensor type (PNP or NPN, NO or NC) on the label against the PLC input card type',
  'For a 2 wire sensor, compare the PLC input current with the minimum load current on the data sheet'],
 [('PNP and NPN mismatch with the input card','PNP switches +V to the output and needs a sinking input; NPN switches 0 V and needs a sourcing input','Fit the correct sensor type, or rewire the card common to suit'),
  ('Output wire on the wrong terminal or pin','On M12, pin 4 (black) is the NO output and pin 2 is the NC or second output','Move the output to the pin the drawing and data sheet give'),
  ('Input card common not connected','No voltage difference across the input when the sensor switches','Connect the card common to 0 V or +V as the card needs'),
  ('2 wire sensor below its minimum load current','A high resistance input draws less than the minimum (for example 1.8 mA against 3 mA)','Add a load resistor across the input, or use a 3 wire sensor'),
  ('PLC input channel faulty','Correct voltage at the terminal but the input LED does not change','Move to a spare channel and replace the card')]),
('Output stuck ON with no target',
 ['Look at the sensing face for chips, coolant, swarf or damage',
  'Check for metal in front of or around the face, and how far the face sits in its mount',
  'Check whether the sensor is an NC version, and for a 2 wire sensor measure the input voltage in the OFF state'],
 [('Chips or coolant buildup on the face','Swarf or a film on the face; LED goes off after cleaning','Clean with a cloth and a non abrasive cleaner; add a shield or air blast'),
  ('Metal near the face or a recessed mounting','Non flush sensor sitting inside metal, or a bracket in the field','Mount as the data sheet says (flush or non flush); remove nearby metal'),
  ('NC version where NO is expected','Label shows NC; the output is ON whenever the target is absent','Fit an NO sensor or invert the logic in the PLC'),
  ('2 wire leakage current holds the input ON','OFF state input voltage in the undefined band (for example 0.8 mA × 11.7 kΩ = 9.36 V)','Add a load resistor (for example 4.7 kΩ) or use a 3 wire sensor'),
  ('Face damaged or output transistor shorted','Output stays ON with the face clean and no metal nearby','Replace the sensor and protect it from impact')]),
('Switches too early or detects from the side',
 ['Check flush or non flush on the data sheet and compare it with how the sensor is mounted',
  'Measure the distance to the nearest other proximity sensor',
  'Look for other metal near the face and for contamination'],
 [('Non flush (unshielded) sensor mounted flush or recessed','Sensor face inside a metal bracket; the data sheet says non flush','Mount with the free zone the data sheet gives, or use a flush sensor'),
  ('Second sensor mounted too close','Problem only when the neighbouring sensor is powered','Increase the spacing to the data sheet value or use alternating frequency versions'),
  ('Other metal near the sensing face','Fixture, bolt or bracket inside the sensing field','Move the sensor or the metal'),
  ('Contamination on the face','Metal dust or film on the face','Clean and protect the face')]),
('Intermittent or flickering output',
 ['Watch the sensor LED while flexing the cable and wiggling the connector',
  'Measure the working gap and compare it with the assured distance below',
  'Note whether it happens when a drive, motor or welder starts'],
 [('Cable damage in a moving application','LED flickers when the cable is flexed','Replace with a flex rated cable and add strain relief'),
  ('Gap marginal, close to the switching point','Gap near the assured distance; target or bracket vibrates','Move closer, to about 80 % of the corrected distance, and stiffen the bracket'),
  ('Loose connector or terminal','Flicker when the connector is touched','Reseat and tighten; replace a worn connector'),
  ('Electrical noise from drives or welders','Flicker when a VFD or large motor runs, no target movement','Shielded cable, shield grounded at one end, keep about 300 mm from motor cables'),
  ('2 wire sensor near the input threshold','OFF state voltage close to the logic 0 limit; drops out with supply changes','Add a load resistor or use a 3 wire sensor')]),
('Works when cold, fails when hot',
 ['Measure the gap with the machine at running temperature',
  'Compare the ambient temperature with the sensor rating',
  'Swap with a known good identical sensor'],
 [('Gap grows with thermal expansion','Gap at running temperature larger than when cold','Set the gap at running temperature with margin'),
  ('Sensor above its temperature rating','Ambient or radiant heat above the data sheet limit','Shield the sensor or fit a high temperature version'),
  ('Ageing electronics','Old sensor, fault follows the sensor in a swap test','Replace the sensor')]),
('Capacitive sensor switches randomly',
 ['Check how far the sensitivity has been turned up',
  'Measure AC volts between the sensor body and machine earth while running (above about 2 V points to a grounding fault)',
  'Check for VFDs nearby and for a rubber belt or other source of static'],
 [('Sensitivity set too high','High sensitivity makes the sensor react to temperature, humidity and dirt','Reduce sensitivity until only the target switches it; teach again after changes'),
  ('Drive (VFD) noise coupling into the cable','Random switching when the drive runs','Shielded cable, shield at one end, keep about 300 mm from motor and drive cables, ferrite clamp'),
  ('Static buildup on a rubber belt','Belt with no drain path; random switching while running','Static dissipative belt, grounding brushes or static bars'),
  ('Poor or floating ground','Body to earth AC voltage above about 2 V','Run a dedicated earth wire and earth the 0 V of the 24 V supply'),
  ('Buildup on the face','Product or moisture film on the sensing face','Clean the face; lower the sensitivity')]),
('Capacitive sensor misses the product',
 ['Check the sensitivity setting with the real product in place',
  'Find the dielectric constant of the product (low for dry plastics and powders, high for water based products)',
  'Compare the product area with the sensing face area'],
 [('Sensitivity set too low or not taught','Product at the sensing point does not switch, grounded metal plate does','Raise sensitivity or teach with the product present'),
  ('Low dielectric constant product','Dry, light or thin material','Move closer, use a larger face sensor, or a different technology'),
  ('Target area too small for the face','Product smaller than the sensing face','Use a smaller sensor closer, or a larger target area'),
  ('Sensor face too small for the distance','Distance near the rated sensing distance','Fit a larger diameter sensor')])]
F=[('Mild steel (Fe360, standard target)',1.0,1.0),('Stainless steel',0.6,1.0),('Brass',0.35,0.50),('Aluminum',0.30,0.45),('Copper',0.25,0.45)]
DATA=json.dumps(S);FD=json.dumps(F)
OPTS=''.join(f'<option value="{i}"{" selected" if i==0 else ""}>{s[0]}</option>' for i,s in enumerate(S))
MOP=''.join(f'<option value="{i}">{n} ({a:g}{"" if a==b else " to "+format(b,"g")})</option>' for i,(n,a,b) in enumerate(F))
ALL='<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Symptom</th><th>Most likely cause</th><th>Next most likely</th></tr></thead><tbody>'+''.join(f'<tr><td>{n}</td><td>{rows[0][0]}</td><td>{rows[1][0]}</td></tr>' for n,_,rows in S)+'</tbody></table></div>'
T=dict(sec='troubleshooting',slug='proximity-sensor-fault-finder',short='Inductive, capacitive, PNP NPN, sensing distance',
 title='Proximity Sensor Fault Finder: Not Switching, Always On, PNP NPN',
 desc='Free proximity sensor fault finder for inductive and capacitive sensors: not switching, always on, PNP NPN mismatch, with a sensing distance and material check.',
 h1='Proximity Sensor Fault Finder',
 intro='Pick what the proximity sensor is doing. The finder lists the likely causes in order with how to check and fix each one. Enter the rated sensing distance, the target material and the real gap to see whether the target is inside the assured operating distance, the first thing to rule out.',
 pills=['8 common symptoms','Inductive and capacitive','PNP and NPN checks','Sensing distance check'],
 test="document.getElementById('px-c').textContent==='No supply or wrong supply voltage' && document.querySelectorAll('#px-tab tbody tr').length===6 && document.getElementById('px-sa').textContent==='6.48 mm' && document.getElementById('px-v').textContent.indexOf('Reliable')===0",
 css=CSS+'''
.ibuc .px-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:12px}
.ibuc tr.px-top td{background:#fde9de;font-weight:700}''',
 tool='''<div class="px-g"><div class="ibuc-field" style="grid-column:1/-1"><label for="px-s">What is the sensor doing?</label><select id="px-s">'''+OPTS+'''</select></div>
<div class="ibuc-field"><label for="px-n">Rated sensing distance Sn (mm)</label><input type="number" id="px-n" value="8" step="any" min="0"></div>
<div class="ibuc-field"><label for="px-m">Target material (inductive)</label><select id="px-m">'''+MOP+'''</select></div>
<div class="ibuc-field"><label for="px-d">Actual gap to target (mm)</label><input type="number" id="px-d" value="5" step="any" min="0"></div></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Most likely cause</span><b id="px-c"></b></div><div class="ibuc-o main"><span>First check</span><b id="px-k"></b></div><div class="ibuc-o"><span>Fix</span><b id="px-f"></b></div><div class="ibuc-o"><span>Assured distance Sa</span><b id="px-sa"></b></div><div class="ibuc-o"><span>Gap check</span><b id="px-v"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="px-steps"></ol></div>
<h3 style="margin-top:18px">Causes in order of likelihood</h3>
<div class="ibuc-tw"><table class="ibuc-t" id="px-tab"></table></div>
<p class="tl-small">Material factors are the typical ranges published by Balluff and Baumer for standard inductive sensors. Factor 1 sensors and capacitive sensors do not use them; check your data sheet.</p>''',
 how='''<h2>How to Troubleshoot a Proximity Sensor</h2>
<p>An inductive proximity sensor detects metal with a high frequency field; a capacitive sensor detects almost any material through a change in capacitance. Both give an ON or OFF output, usually as a 3 wire PNP or NPN transistor or a 2 wire sensor in series with the load. Most faults are not a dead sensor: the target is too far for its material, the sensor is mounted wrongly, the output type does not suit the PLC card, or the cable is damaged. A quick swap test with a known good identical sensor separates a sensor fault from an application fault.</p>
<h3>Sensing distance and target material</h3>
<p>The rated sensing distance Sn is measured with a standard target: a square of Fe360 mild steel, 1 mm thick. IEC 60947 5 2 defines the assured operating distance Sa as no more than 81 % of Sn, which covers the tolerance on the real distance (Sr, 90 to 110 % of Sn) and the effects of temperature and supply voltage. Other metals reduce the distance by a correction factor.</p>
<div class="ibuc-fbox">Sa = 0.81 × Sn × material factor<br>Reliable working gap: about 80 % of the corrected distance or less</div>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Target material</th><th>Typical factor</th><th>Sa for Sn = 8 mm</th></tr></thead><tbody>
<tr><td>Mild steel (Fe360)</td><td>1.0</td><td>6.48 mm</td></tr>
<tr><td>Stainless steel</td><td>0.6 to 1.0</td><td>3.89 to 6.48 mm</td></tr>
<tr><td>Brass</td><td>0.35 to 0.50</td><td>2.27 to 3.24 mm</td></tr>
<tr><td>Aluminum</td><td>0.30 to 0.45</td><td>1.94 to 2.92 mm</td></tr>
<tr><td>Copper</td><td>0.25 to 0.45</td><td>1.62 to 2.92 mm</td></tr>
</tbody></table></div>
<h3>Worked example</h3>
<p>An M18 inductive sensor rated Sn = 8 mm sees a mild steel cam 5 mm away. Sa = 0.81 × 8 × 1.0 = 6.48 mm, so a 5 mm gap is inside the assured distance and reliable. If the cam is changed to aluminum, Sa falls to 0.81 × 8 × 0.30 = 1.94 mm in the worst case, and the same 5 mm gap will never switch. The tool loads with the steel case; pick aluminum to see the change.</p>
<h3>PNP, NPN and 2 wire sensors</h3>
<p>A PNP sensor switches +V to its output and needs a sinking input card; an NPN sensor switches 0 V and needs a sourcing card. Brown is +V, blue is 0 V and black is the output on most 3 wire sensors. A 2 wire sensor is not a contact: it needs a minimum load current to run and leaks a small current when OFF. DigiKey shows a sensor with 0.8 mA leakage on an 11.7 kΩ input giving 9.36 V in the OFF state, too high to read as logic 0. A 4.7 kΩ load resistor in parallel fixes it.</p>
<div class="ibuc-key"><b>Key insight:</b> if the sensor LED changes but the PLC input does not, the sensor is working. Look at the PNP or NPN type, the input card common and the wiring, not at the sensor.</div>
<h3>Mounting</h3>
<p>Pepperl+Fuchs lists the causes of a sensor that switches too early: a non flush sensor mounted flush, a recessed mounting that pre damps the sensor, a second sensor too close, other metal nearby and dirt on the face. For capacitive sensors, sensitivity turned up too far makes the sensor react to humidity, temperature and dirt.</p>
<p>For the PLC side use the <a href="'''+B+'''troubleshooting/plc-digital-input-fault-finder/">PLC digital input fault finder</a>, and for switches on a process use the <a href="'''+B+'''troubleshooting/pressure-switch-fault-finder/">pressure switch fault finder</a>. More guides are in the <a href="'''+B+'''troubleshooting/">troubleshooting tools</a>.</p>
<h2>Proximity Sensor Fault Finder: Top Causes by Symptom</h2>'''+ALL,
 faq=[('Why is my proximity sensor not detecting the target?','Check the supply at the connector, then the gap against the assured distance for the target material. Aluminum, brass and copper cut the range of a standard inductive sensor to about a quarter to a half.'),
      ('Why does my proximity sensor LED turn on but the PLC input does not?','Usually a PNP and NPN mismatch with the input card, an output wire on the wrong pin, a missing card common or a 2 wire sensor below its minimum load current.'),
      ('Why is my inductive sensor always on?','Common causes are chips or coolant on the face, metal near a non flush sensor, an NC version used as NO, or leakage current from a 2 wire sensor holding the PLC input on.'),
      ('What is the assured sensing distance of a proximity sensor?','IEC 60947 5 2 sets the assured operating distance Sa at no more than 81 % of the rated distance Sn, for the standard mild steel target.'),
      ('Can I use a PNP sensor on an NPN input card?','Not directly. A PNP sensor needs a sinking input and an NPN sensor needs a sourcing input. Change the sensor or the card common wiring if the card allows it.')],
 ymal=('npn-and-pnp-proximity-sensors','NPN and PNP Proximity Sensors: Difference and Wiring Diagram'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},S='''+DATA+''',F='''+FD+''';
function r2(x){return (Math.round(x*100)/100).toFixed(2)}
function dist(){var n=parseFloat($('px-n').value),d=parseFloat($('px-d').value),m=F[+$('px-m').value];
 if(isNaN(n)||!(n>0)){$('px-sa').textContent='Enter Sn';$('px-v').textContent='';return []}
 var lo=0.81*n*m[1],hi=0.81*n*m[2],sa=m[1]===m[2]?r2(lo)+' mm':r2(lo)+' to '+r2(hi)+' mm',v;
 $('px-sa').textContent=sa;
 if(isNaN(d)||d<0){v='Enter the gap'}else if(d<=0.8*lo/0.81){v='Reliable: gap is within 80 % of the corrected distance'}else if(d<=lo){v='Reliable but tight: inside Sa, little margin'}else if(d<=hi){v='Marginal: switches only with a favourable alloy, move closer'}else if(d<=n*m[2]*1.1){v='Too far: beyond Sa, may switch on some sensors only'}else{v='Too far: target will not be detected'}
 $('px-v').textContent=v;
 var st=['Material: '+m[0]+', correction factor '+(m[1]===m[2]?m[1]:m[1]+' to '+m[2]),'Sa = 0.81 × '+n+' mm × '+(m[1]===m[2]?m[1]:m[1]+' to '+m[2])+' = '+sa];
 if(!isNaN(d)&&d>=0)st.push('Gap '+d+' mm compared with Sa: '+v);return st}
function draw(){var s=S[+$('px-s').value],x=s[2];$('px-c').textContent=x[0][0];$('px-k').textContent=x[0][1];$('px-f').textContent=x[0][2];
 var st=['Symptom chosen: '+s[0]].concat(s[1].map(function(y,i){return 'Quick test '+(i+1)+': '+y}),dist());st.push('Causes below are ordered from most to least likely; check the top one first');
 $('px-steps').innerHTML=st.map(function(y){return '<li>'+y+'</li>'}).join('');
 $('px-tab').innerHTML='<thead><tr><th>#</th><th>Likely cause</th><th>How to check</th><th>Fix</th></tr></thead><tbody>'+x.map(function(y,i){return '<tr'+(i===0?' class="px-top"':'')+'><td>'+(i+1)+'</td><td>'+y[0]+'</td><td>'+y[1]+'</td><td>'+y[2]+'</td></tr>'}).join('')+'</tbody>'}
$('px-s').addEventListener('change',draw);$('px-m').addEventListener('change',draw);['px-n','px-d'].forEach(function(k){$(k).addEventListener('input',draw)});draw();})();''')
