from tools_logic import CSS
import json
B='https://www.instrumentationblog.in/tools/troubleshooting/'
# Sources read 2026-12-19: Emerson Rosemount 1408H non contacting radar reference manual (00809 0100 4140):
# sections 2.2.2 (foam: "for heavy and dense foam, the device may measure the level of the foam's upper surface";
# "surface turbulence is not normally a problem unless it is excessive"), 2.3.1 (heating coils, ladders and agitators
# not within the radar beam), 3.2.1 (do not mount close to or above the inlet stream), 3.2.2 (wall distance 200 mm
# minimum, half the tank radius recommended), 3.2.3 (max 3 degree inclination), 3.2.5 (beam angle 10 degree; beam
# width 0.4 m at 2 m and 1.7 m at 10 m), nozzle table (25 mm: 100 mm high; 50: 200; 100: 400; 150: 600; smooth inside),
# 4.2.5 and 4.2.6 (14 to 35 V DC, 250 ohm minimum for HART), and its troubleshooting actions (rotate in 15 degree
# steps, inclined plate, threshold, damping, upper null zone, reference height, clean antenna).
# TIPL "Why does a radar level transmitter give false or unstable readings" (order: real process, diagnostics,
# mounting and beam path, antenna, configuration, then echo suppression; change one setting at a time).
# Emerson Smart Echo Supervision page (suppresses false reflections from internal obstructions).
S=[
('Reading stuck high or jumps to a false level',
 ['Compare the radar with a dip, sight glass or a second level device: is the real level different?',
  'Open the echo curve: is the tracked peak at the distance of a known internal object?',
  'Note if the false reading appears only at some levels or only when an agitator turns'],
 [('Object in the radar beam (agitator, ladder, heating coil)','Echo peak at the same distance as the object','Remove or move the object, rotate the transmitter in about 15 degree steps, or fit an inclined deflector plate'),
  ('Mounted close to or above the inlet stream','False level shows only while filling','Move the transmitter away from the inlet'),
  ('Nozzle too tall, narrow or rough inside','Strong echo near the top, nozzle height above the manual limit','Use a shorter or wider nozzle, grind welds, extend the antenna below the nozzle'),
  ('Too close to the tank wall','Noise echoes from the wall, mount nearer than 200 mm','Move toward half the tank radius from the wall'),
  ('False echo not suppressed or threshold too low','Disturbance peak is above the threshold curve','Record a false echo map with the tank low, or raise the threshold above the disturbance'),
  ('Double bounce (multiple reflection)','A second peak at about twice the real distance in a flat roof tank','Move the transmitter to another roof position')]),
('Lost echo or alarm current',
 ['Read the diagnostic message over HART or the display before changing anything',
  'Open the echo curve: is any surface peak above the threshold?',
  'Check if the loss happens at one level, during filling, or all the time'],
 [('Antenna dirty, coated or wet','Buildup visible, signal strength low','Clean the antenna, use antenna purge air where the model has it'),
  ('Surface echo below the threshold (weak echo)','Surface peak visible on the curve but under the threshold line','Lower the threshold carefully above the noise floor'),
  ('Heavy foam or violent turbulence absorbing the signal','Loss happens during foaming or mixing','See the foam and turbulence symptoms; consider guided wave radar'),
  ('Low dielectric constant product','Product is a hydrocarbon, solvent or powder with a weak return','Use a larger antenna or higher frequency radar, or guided wave radar'),
  ('Level inside the near zone (upper null zone)','Loss only when the tank is nearly full','Raise the overfill margin, keep 20 mA below the near zone'),
  ('Wrong configuration after a change','Tank height, units or range changed recently','Restore the saved configuration or defaults and set it up again')]),
('Reading wrong with foam',
 ['Check if foam is light and airy or heavy and dense',
  'Compare the radar with a sample or a sight glass during foaming',
  'Watch the signal strength while foam builds and collapses'],
 [('Dense foam reflecting the radar','Radar tracks the foam top, not the liquid','Accept foam top as level, add antifoam, or use guided wave radar or a DP transmitter'),
  ('Light foam weakening the echo','Echo amplitude drops, reading jumps or is lost','Lower the threshold, increase damping'),
  ('Antenna fouled by foam reaching the top','Coating on the antenna after high foam events','Clean the antenna, keep a higher freeboard')]),
('Reading unstable or jumping',
 ['Put the agitator or pump on hold for a moment if the process allows it',
  'Watch the echo curve: does the surface peak move or does a second peak take over?',
  'Compare the damping time with how fast the level really changes'],
 [('Excessive surface turbulence','Echo amplitude varies strongly while mixing','Increase damping, mount away from agitators, use a stilling well'),
  ('Agitator blades crossing the beam','Jumps repeat at the agitator speed','Move the transmitter or suppress the blade echo'),
  ('Tracking switching between two echoes','Two peaks of similar size on the curve','Raise the threshold or map out the false echo'),
  ('Damping too low or too high','Noisy output, or output lags a real level change','Set damping to suit the real fill and empty rate'),
  ('Electrical noise or loose wiring','Spikes on the loop current, not on the echo curve','Check shield, terminals and grounding')]),
('Reading stuck near full',
 ['Check if the level is truly in the top part of the tank',
  'Look at the echo curve near the antenna for a large peak',
  'Inspect the antenna and nozzle at the next opportunity'],
 [('Condensation or buildup on the antenna','Peak close to the antenna, reading jumps to full','Clean the antenna, insulate the nozzle, use purge air'),
  ('Level inside the near zone','Reading freezes or drops when the surface comes close','Check the upper null zone setting, lower the 100% point'),
  ('Nozzle ringing','Peak just past the nozzle length','Shorter nozzle, longer antenna, false echo map')]),
('Reading drops to empty near the bottom',
 ['Check the real level with a dip',
  'See if a peak at the tank bottom distance is tracked',
  'Check the tank height (reference height) in the configuration'],
 [('Transmitter locked on the tank bottom echo','Low DC product lets radar pass through to the bottom','Verify reference height and bottom offset, enable bottom echo handling'),
  ('Sloped or dished bottom scattering the echo','Reading erratic in the last part of the tank','Set the 0% point above the dished bottom'),
  ('Wrong reference height','Reading offset at every level','Measure the tank height again and correct it')]),
('Constant offset or wrong 4 to 20 mA',
 ['Compare the distance shown by the transmitter with a manual dip from the same reference',
  'Check the 4 and 20 mA range values against the tank drawing',
  'Measure the loop current with a meter and compare with the DCS'],
 [('Reference height or tank geometry wrong','Same offset at every level','Correct the reference height measured from the device reference point'),
  ('Range values do not match the real 0% and 100%','Error grows with level','Set the lower and upper range values again'),
  ('Transmitter tilted','Antenna more than 3 degrees from vertical','Level the transmitter'),
  ('DCS scaling different from the transmitter','Transmitter and DCS disagree','Match the DCS range to the transmitter range')]),
('No output or no HART communication',
 ['Measure the voltage at the transmitter terminals with the loop connected',
  'Measure the loop current with a meter',
  'Check the loop resistance and HART address'],
 [('Supply voltage too low at the terminals','Below the minimum in the manual (14 V DC for the 1408H)','Reduce loop load or raise the supply'),
  ('Loop open or wrong polarity','0 mA in the loop','Fix wiring and terminals'),
  ('HART load resistor missing','Less than 250 ohm in the loop','Add a 250 ohm resistor or connect across the right points'),
  ('Wrong polling address','Device found only on a full scan','Set the address to 0 for a point to point loop')])]
DATA=json.dumps(S)
ALL='<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Symptom</th><th>Most likely cause</th><th>Next most likely</th></tr></thead><tbody>'+''.join(f'<tr><td>{n}</td><td>{rows[0][0]}</td><td>{rows[1][0]}</td></tr>' for n,_,rows in S)+'</tbody></table></div>'
OPTS=''.join(f'<option value="{i}"{" selected" if i==0 else ""}>{s[0]}</option>' for i,s in enumerate(S))
T=dict(sec='troubleshooting',slug='radar-level-fault-finder',short='False echo, lost echo, foam, condensation',
 title='Radar Level Fault Finder: False Echo, Lost Echo, Foam',
 desc='Free radar level fault finder for non contact radar: pick false echo, lost echo, foam, condensation or unstable reading to get causes, checks and fixes.',
 h1='Non Contact Radar Level Fault Finder',
 intro='Pick what the non contact radar level transmitter is doing. The finder lists likely causes in order with a check and a fix for each, and a beam calculator shows how wide the radar beam is at any distance so you can see if a ladder, agitator or wall sits inside it.',
 pills=['8 common symptoms','Causes in order','Beam width calculator','Mounting limits'],
 test="document.getElementById('rl-c').textContent==='Object in the radar beam (agitator, ladder, heating coil)' && document.querySelectorAll('#rl-tab tbody tr').length===6 && document.getElementById('rl-w').textContent==='1.75 m' && document.getElementById('rl-in').textContent==='Inside the beam'",
 css=CSS+'''
.ibuc .rl-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:12px}
.ibuc tr.rl-top td{background:#fde9de;font-weight:700}''',
 tool='''<div class="ibuc-field"><label for="rl-s">What is the radar doing?</label><select id="rl-s">'''+OPTS+'''</select></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Most likely cause</span><b id="rl-c"></b></div><div class="ibuc-o main"><span>First check</span><b id="rl-k"></b></div><div class="ibuc-o"><span>Fix</span><b id="rl-f"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="rl-steps"></ol></div>
<h3 style="margin-top:18px">Causes in order of likelihood</h3>
<div class="ibuc-tw"><table class="ibuc-t" id="rl-tab"></table></div>
<h3 style="margin-top:18px">Is the object inside the radar beam?</h3>
<div class="rl-g"><div class="ibuc-field"><label for="rl-a">Beam angle (degrees)</label><input type="number" id="rl-a" value="10" min="1" max="60" step="0.5"></div>
<div class="ibuc-field"><label for="rl-d">Distance below the antenna (m)</label><input type="number" id="rl-d" value="10" min="0.1" step="0.1"></div>
<div class="ibuc-field"><label for="rl-o">Object offset from the antenna centre line (m)</label><input type="number" id="rl-o" value="0.6" min="0" step="0.05"></div></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Beam footprint diameter</span><b id="rl-w"></b></div><div class="ibuc-o main"><span>Object</span><b id="rl-in"></b></div><div class="ibuc-o"><span>Beam radius at that depth</span><b id="rl-r"></b></div></div>
<div class="ibuc-steps-box"><b>How the beam was found</b><ol id="rl-bsteps"></ol></div>''',
 how='''<h2>How to Troubleshoot a Non Contact Radar Level Transmitter</h2>
<p>A non contact radar sends microwaves from an antenna on the tank roof and measures the time (pulse radar) or frequency shift (FMCW radar) of the echo from the product surface. Almost every fault comes down to one question: is the transmitter tracking the real surface echo? A false echo from a ladder, nozzle or agitator gives a wrong level, and a weak echo from foam, turbulence or a low dielectric product gives a lost echo.</p>
<p>Work in this order: confirm the real level with a dip or sight glass, read the diagnostics, look at the mounting and beam path, inspect the antenna, check the configuration, and only then change echo settings. Change one setting at a time so you know which one fixed it.</p>
<h3>Mounting limits from a real manual</h3>
<p>The figures below are from the Emerson Rosemount 1408H non contacting radar reference manual. Other makes are similar, but always check your own manual.</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Item</th><th>1408H value</th></tr></thead><tbody>
<tr><td>Beam angle</td><td>10 degrees</td></tr>
<tr><td>Beam width</td><td>0.4 m at 2 m, 1.7 m at 10 m</td></tr>
<tr><td>Distance to tank wall</td><td>200 mm minimum, half the tank radius recommended</td></tr>
<tr><td>Inclination</td><td>3 degrees maximum from vertical</td></tr>
<tr><td>Nozzle 25 mm diameter</td><td>100 mm maximum height</td></tr>
<tr><td>Nozzle 50 mm diameter</td><td>200 mm maximum height</td></tr>
<tr><td>Nozzle 100 mm diameter</td><td>400 mm maximum height</td></tr>
<tr><td>Nozzle 150 mm diameter</td><td>600 mm maximum height</td></tr>
<tr><td>Supply at terminals</td><td>14 to 35 V DC, 250 ohm minimum for HART</td></tr>
</tbody></table></div>
<p>The manual also says to keep heating coils, ladders and agitators out of the beam, not to mount close to or above the inlet stream, and to keep the nozzle smooth inside with no bad welds, rust or deposits.</p>
<h3>Foam, turbulence and condensation</h3>
<p>Light, airy foam lets the radar see the liquid below it. Heavy, dense foam reflects the signal, so the transmitter reads the foam top. Surface turbulence is not normally a problem unless it is excessive; damping smooths it. Condensation and buildup on the antenna reduce the signal and can create a large echo right at the antenna that looks like a full tank.</p>
<h3>Worked example: beam footprint</h3>
<p>A radar with a 10 degree beam angle is mounted 10 m above the tank bottom. A ladder runs down the wall 0.6 m from the antenna centre line. The beam spreads by half the beam angle on each side:</p>
<div class="ibuc-fbox">Beam diameter = 2 &times; distance &times; tan(beam angle &divide; 2)<br>2 &times; 10 &times; tan(5&deg;) = 2 &times; 10 &times; 0.0875 = 1.75 m, radius 0.87 m</div>
<p>At 10 m the beam radius is 0.87 m, more than the 0.6 m offset, so the lower part of the ladder is inside the beam and can give a false echo. The result agrees with the manual's 1.7 m at 10 m. The calculator above reproduces this case by default.</p>
<div class="ibuc-key"><b>Key insight:</b> record the false echo map with the tank as empty as possible, so the real surface is not mapped out as a disturbance. A map made at a high level can hide the true surface later.</div>
<h3>Related tools</h3>
<p>For contact radar use the <a href="'''+B+'''guided-wave-radar-fault-finder/">guided wave radar fault finder</a>. For DP, displacer and other level devices see the <a href="'''+B+'''level-transmitter-fault-finder/">level transmitter fault finder</a>, and for signal faults the <a href="'''+B+'''4-20-ma-loop-fault-finder/">4 to 20 mA loop fault finder</a>. Test yourself with the <a href="https://www.instrumentationblog.in/tools/practice-tests/level-measurement-quiz/">level measurement quiz</a>.</p>
<h2>Radar Level Fault Finder: Top Causes by Symptom</h2>'''+ALL,
 faq=[('What causes a false echo in a radar level transmitter?','Objects in the beam such as ladders, agitators and heating coils, a tall or rough nozzle, mounting too close to the wall or above the inlet stream, and multiple reflections in flat roof tanks.'),
      ('Why does a radar level transmitter lose the echo?','A dirty or wet antenna, heavy foam or turbulence, a low dielectric product, a threshold set too high, or a level inside the near zone at the top of the tank.'),
      ('Can non contact radar measure through foam?','Through light, airy foam it usually measures the liquid. Heavy, dense foam reflects the signal, so the radar reads the foam top or loses the echo.'),
      ('How wide is a radar level beam?','Beam diameter = 2 x distance x tan(half the beam angle). A 10 degree beam is about 1.75 m wide at 10 m.'),
      ('Why does a radar read full when the tank is not full?','Usually condensation or buildup on the antenna, or nozzle ringing, creates a strong echo close to the antenna.')],
 ymal=('radar-level-transmitter-false-echo-handling','Radar Level Transmitter False Echo Handling'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},S='''+DATA+''';
function draw(){var s=S[+$('rl-s').value],r=s[2];$('rl-c').textContent=r[0][0];$('rl-k').textContent=r[0][1];$('rl-f').textContent=r[0][2];
 var st=['Symptom chosen: '+s[0]].concat(s[1].map(function(x,i){return 'Quick test '+(i+1)+': '+x})).concat(['Causes below are ordered from most to least likely; check the top one first']);
 $('rl-steps').innerHTML=st.map(function(x){return '<li>'+x+'</li>'}).join('');
 $('rl-tab').innerHTML='<thead><tr><th>#</th><th>Likely cause</th><th>How to check</th><th>Fix</th></tr></thead><tbody>'+r.map(function(x,i){return '<tr'+(i===0?' class="rl-top"':'')+'><td>'+(i+1)+'</td><td>'+x[0]+'</td><td>'+x[1]+'</td><td>'+x[2]+'</td></tr>'}).join('')+'</tbody>'}
function beam(){var a=parseFloat($('rl-a').value),d=parseFloat($('rl-d').value),o=parseFloat($('rl-o').value);
 if(!(a>0&&a<180&&d>0&&o>=0)){$('rl-w').textContent='Enter valid values';$('rl-in').textContent='';$('rl-r').textContent='';return}
 var t=Math.tan(a/2*Math.PI/180),w=2*d*t,r=w/2,inside=o<=r;
 $('rl-w').textContent=w.toFixed(2)+' m';$('rl-r').textContent=r.toFixed(2)+' m';$('rl-in').textContent=inside?'Inside the beam':'Outside the beam';
 $('rl-bsteps').innerHTML=['Half angle = '+a+' &divide; 2 = '+(a/2)+' degrees, tan = '+t.toFixed(4),'Beam diameter = 2 &times; '+d+' &times; '+t.toFixed(4)+' = '+w.toFixed(2)+' m','Beam radius = '+r.toFixed(2)+' m; object offset '+o+' m is '+(inside?'less than or equal to the radius, so it is inside the beam and can give a false echo':'more than the radius, so it is outside the main beam')].map(function(x){return '<li>'+x+'</li>'}).join('')}
$('rl-s').addEventListener('change',draw);['rl-a','rl-d','rl-o'].forEach(function(i){$(i).addEventListener('input',beam)});draw();beam();})();''')
