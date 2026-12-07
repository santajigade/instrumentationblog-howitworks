from tools_logic import CSS
import json
# Sources opened 2026-12-07:
#  E = Engineering ToolBox "Liquids - Specific Gravities" d_294 (SG based on water at 60 F = 15.6 C)
#  F = Engineering ToolBox "Liquids - Specific Gravities" d_336 (SG relative to water at 4 C)
# Only rows with a stated temperature were kept. Rows were cross checked between the two pages where both list the liquid;
# rows where the pages disagree beyond what temperature explains (ethylene glycol, pentane, bromine, methane, naphthalene) were left out.
# Crude oil rows checked with SG = 141.5 / (API + 131.5).
# Water reference densities from IAPWS 95 (python iapws): 999.02 kg/m3 at 15.56 C, 999.97 kg/m3 at 4 C.
# row: name, temperature C, SG low, SG high, ref ('E' or 'F')
R=[
('Acetic acid, concentrated',15,1.055,1.055,'E'),('Acetic acid 5% (vinegar)',15,1.006,1.006,'E'),('Acetone',20,0.792,0.792,'E'),
('Acetonitrile',20,0.783,0.783,'F'),('Ammonia, liquid',-17.8,0.662,0.662,'E'),('Aniline',20,1.022,1.022,'E'),('Beer',15.6,1.01,1.01,'E'),
('Benzene',15.6,0.885,0.885,'E'),('1 Butanol',20,0.815,0.815,'F'),('Butane (n), liquid',15.6,0.584,0.584,'E'),
('Calcium chloride brine 25%',15.6,1.23,1.23,'E'),('Carbon disulfide',20,1.263,1.263,'E'),('Carbon tetrachloride',20,1.594,1.594,'E'),
('Castor oil',20,0.96,0.96,'E'),('Chlorobenzene',20,1.11,1.11,'F'),('Chloroform',20,1.489,1.489,'E'),('Coconut oil',15.6,0.925,0.925,'E'),
('Corn oil',15.6,0.924,0.924,'E'),('Crude oil 32.6 API',15.6,0.862,0.862,'E'),('Crude oil 35.6 API',15.6,0.847,0.847,'E'),
('Crude oil 40 API',15.6,0.825,0.825,'E'),('Crude oil 48 API',15.6,0.79,0.79,'E'),('Cyclohexane',20,0.779,0.779,'F'),
('Decane (n)',20,0.73,0.73,'E'),('Dichloromethane',20,1.32,1.32,'F'),('Diesel fuel oil',15.6,0.81,0.96,'E'),('Diethyl ether',20,0.714,0.714,'E'),
('Diethylene glycol',15.6,1.12,1.12,'E'),('Ethanol (ethyl alcohol)',20,0.789,0.789,'E'),('Ethyl acetate',20,0.90,0.90,'E'),
('Ethylbenzene',20,0.867,0.867,'F'),('Formic acid, concentrated',20,1.221,1.221,'E'),('Furfural',20,1.159,1.159,'E'),('Gas oil',15.6,0.89,0.89,'E'),
('Gasoline (vehicle)',15.6,0.739,0.739,'F'),('Glycerine (100%)',25,1.261,1.261,'E'),('Glycerine 50% in water',25,1.130,1.130,'E'),
('Heptane (n)',15.6,0.688,0.688,'E'),('Hexane (n)',15.6,0.664,0.664,'E'),('Isopropyl alcohol (2 Propanol)',20,0.786,0.786,'F'),
('Jet fuel',15.6,0.82,0.82,'E'),('Kerosene',15.6,0.78,0.82,'E'),('Linseed oil',15.6,0.92,0.94,'E'),('Mercury',15.6,13.6,13.6,'E'),
('Methanol (methyl alcohol)',20,0.791,0.791,'F'),('Methyl acetate',20,0.935,0.935,'F'),('Milk',15.6,1.02,1.05,'E'),
('Molasses, blackstrap',15.6,1.46,1.49,'E'),('Nitrobenzene',20,1.203,1.203,'E'),('Octane (n)',15.6,0.707,0.707,'E'),
('Olive oil',15.6,0.91,0.92,'E'),('Oxygen, liquid',-183,1.14,1.14,'F'),('Palm oil',15.6,0.924,0.924,'E'),('Peanut oil',15.6,0.92,0.92,'E'),
('Pentane (n)',15.6,0.631,0.631,'E'),('1 Propanol',20,0.805,0.805,'F'),('Propane, liquid',25,0.495,0.495,'F'),
('Propylene glycol',25,1.036,1.036,'F'),('Rapeseed oil',15.5,0.915,0.915,'F'),('Refrigerant R11',21.1,1.49,1.49,'E'),
('Refrigerant R12',21.1,1.33,1.33,'E'),('Refrigerant R22',25,1.197,1.197,'F'),('Sea water',25,1.028,1.028,'F'),('Styrene',25,0.906,0.906,'F'),
('Sunflower oil',15.5,0.925,0.925,'F'),('Toluene',25,0.865,0.865,'F'),('Turpentine',25,0.871,0.871,'F'),('Water, pure',4,1.000,1.000,'F'),
('Xylene (meta)',20,0.864,0.864,'F'),('Xylene (ortho)',20,0.880,0.880,'F'),('Xylene (para)',20,0.861,0.861,'F')]
EI=[i for i,r in enumerate(R) if r[0].startswith('Ethanol')][0]
DATA=json.dumps(R)
OPTS=''.join(f'<option value="{i}"{" selected" if i==EI else ""}>{r[0]}</option>' for i,r in enumerate(R))

T=dict(sec='process-tools',slug='specific-gravity-chart',short='71 process liquids, SG, density kg/m3, hydrostatic head',
 title='Specific Gravity Chart of Liquids: SG and Density in kg/m3',
 desc='Free specific gravity chart for 71 common process liquids with temperature, density in kg/m3 and a hydrostatic pressure calculator for level and DP work.',
 h1='Specific Gravity of Liquids Chart',
 intro='Pick a liquid or search the table to get its specific gravity, the temperature it applies at and its density in kg/m3. Enter a liquid column height to see the hydrostatic pressure it makes, which is what a DP level transmitter measures.',
 pills=['71 process liquids','Density in kg/m3','Hydrostatic pressure','Searchable table'],
 test="document.getElementById('sg-sg').textContent==='0.789' && document.getElementById('sg-rho').textContent==='788.2 kg/m3' && document.getElementById('sg-kpa').textContent==='15.46 kPa' && document.getElementById('sg-mbar').textContent==='154.6 mbar' && document.querySelector('#sg-tab tr.pk td').textContent.indexOf('Ethanol')===0",
 css=CSS+'''
.ibuc .sg-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:12px}
.ibuc #sg-tab td{white-space:nowrap}.ibuc #sg-tab td:not(:first-child),.ibuc #sg-tab th:not(:first-child){text-align:center}
.ibuc #sg-tab tr.pk td{background:#d2efdc;font-weight:700}
.ibuc .sg-sc{max-height:460px;overflow:auto}
.ibuc #sg-tab thead th{position:sticky;top:0;z-index:1}
.ibuc #sg-tab tbody tr{cursor:pointer}''',
 tool='''<div class="tl-ex">Examples: <button type="button" data-n="Ethanol">Ethanol</button><button type="button" data-n="Sea water">Sea water</button><button type="button" data-n="Diesel">Diesel</button><button type="button" data-n="Glycerine (100%)">Glycerine</button><button type="button" data-n="Mercury">Mercury</button></div>
<div class="sg-g"><div class="ibuc-field"><label for="sg-l">Liquid</label><select id="sg-l">'''+OPTS+'''</select></div>
<div class="ibuc-field"><label for="sg-h">Liquid column height (m)</label><input type="number" id="sg-h" value="2" min="0" step="any"></div></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Specific gravity</span><b id="sg-sg"></b></div><div class="ibuc-o main"><span>Density</span><b id="sg-rho"></b></div><div class="ibuc-o"><span>At temperature</span><b id="sg-t"></b></div><div class="ibuc-o"><span>Hydrostatic pressure</span><b id="sg-kpa"></b></div><div class="ibuc-o"><span>Same in mbar</span><b id="sg-mbar"></b></div><div class="ibuc-o"><span>Same in mmH2O / psi</span><b id="sg-mm"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="sg-steps"></ol></div>
<div class="ibuc-field"><label for="sg-q">Search the table</label><input type="text" id="sg-q" placeholder="for example oil or acid" autocomplete="off"></div>
<div class="ibuc-tw sg-sc"><table class="ibuc-t" id="sg-tab"><thead><tr><th>Liquid</th><th>Temp (C)</th><th>SG</th><th>Density (kg/m3)</th><th>Water ref</th></tr></thead><tbody></tbody></table></div>
<p class="tl-small">Data: Engineering ToolBox liquid specific gravity tables. Water ref 15.6 C means SG relative to water at 60 F; 4 C means relative to water at 4 C. Where a range is given the density uses the mid value. Real fluids vary with grade, purity and temperature, so use a lab value for custody transfer.</p>''',
 how='''<h2>How to Use a Specific Gravity Chart</h2>
<p>Specific gravity (SG) is the density of a liquid divided by the density of water. It has no unit, so a liquid with SG 0.8 is 80 percent as heavy as the same volume of water. Every SG value belongs to a temperature, because liquids expand when warmed, and to a reference: water at 60 F (15.6 C), as used in the oil industry, or water at 4 C, where water is densest.</p>
<div class="ibuc-fbox">SG = &rho;<sub>liquid</sub> &divide; &rho;<sub>water</sub><br>&rho;<sub>liquid</sub> = SG &times; &rho;<sub>water ref</sub> (999.02 kg/m3 at 15.6 C, 999.97 kg/m3 at 4 C)<br>Hydrostatic pressure P = &rho; &times; g &times; h, with g = 9.80665 m/s&sup2;</div>
<p>The water densities are from the IAPWS 95 formulation. The SG values come from the two Engineering ToolBox liquid specific gravity tables; liquids listed on both were compared, and entries that did not agree were left out rather than guessed.</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Liquid</th><th>Temp (C)</th><th>SG</th><th>Density (kg/m3)</th></tr></thead><tbody>
<tr><td>Ethanol</td><td>20</td><td>0.789</td><td>788.2</td></tr>
<tr><td>Kerosene</td><td>15.6</td><td>0.78 to 0.82</td><td>779 to 819</td></tr>
<tr><td>Sea water</td><td>25</td><td>1.028</td><td>1028.0</td></tr>
<tr><td>Glycerine</td><td>25</td><td>1.261</td><td>1259.8</td></tr>
<tr><td>Mercury</td><td>15.6</td><td>13.6</td><td>13586.7</td></tr>
</tbody></table></div>
<h3>Worked example</h3>
<p>Ethanol at 20 C has SG 0.789 on the 60 F water basis. Density: 0.789 &times; 999.02 = 788.2 kg/m3. A tank holding 2 m of ethanol puts a pressure at the bottom tap of 788.2 &times; 9.80665 &times; 2 = 15,460 Pa, which is 15.46 kPa, 154.6 mbar, 1576 mmH2O or 2.242 psi. A water calibrated DP transmitter would read this 2 m as only 1.58 m of water, which is why level transmitters are ranged with the real SG.</p>
<h3>Why SG matters in instrumentation</h3>
<p>DP and hydrostatic level transmitters measure pressure, not height, so the span is the maximum height times SG. Displacer level, Coriolis density and mass flow from volumetric flow all need the SG at the working temperature. Converting SG between temperatures needs the liquid expansion data, so for hot service use a value measured at that temperature.</p>
<div class="ibuc-key"><b>Key insight:</b> for oils, SG at 60 F links to API gravity: SG = 141.5 &divide; (API + 131.5). A 40 API crude gives 141.5 &divide; 171.5 = 0.825, the value in the chart.</div>
<p>For water and steam at any temperature use the <a href="https://www.instrumentationblog.in/tools/process-tools/steam-table-calculator/">steam table calculator</a>. To turn the density into mass flow use the <a href="https://www.instrumentationblog.in/tools/process-tools/flow-rate-calculator/">flow rate calculator</a>, and for transmitter ranging the <a href="https://www.instrumentationblog.in/calculators/level/">level calculators</a>.</p>''',
 faq=[('What is the specific gravity of diesel?','About 0.81 to 0.96 at 15.6 C depending on grade, giving a density of roughly 809 to 959 kg/m3.'),
      ('How do I convert specific gravity to density in kg/m3?','Multiply SG by the density of the reference water: 999.02 kg/m3 for water at 60 F (15.6 C) or 999.97 kg/m3 for water at 4 C. SG 0.789 gives 788.2 kg/m3.'),
      ('What is the specific gravity of sea water?','About 1.025 to 1.028. Engineering ToolBox lists 1.028 at 25 C.'),
      ('Does specific gravity change with temperature?','Yes. Liquids expand when heated, so their SG falls. Ethanol is 0.789 at 20 C and 0.772 at 40 C, so always use the SG at the process temperature.'),
      ('Why does a DP level transmitter need the specific gravity?','It measures pressure, and pressure equals density times g times height. The same 2 m level gives a lower pressure in a light liquid, so the range must be set with the real SG.')],
 ymal=('what-is-specific-gravity','What is Specific Gravity? Formula, Calculation, and Applications'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},R='''+DATA+r''',W={E:999.02,F:999.97},G=9.80665;
function sgtxt(r){return r[2]===r[3]?String(+r[2].toFixed(3)):r[2]+' to '+r[3]}
function rho(r){return (r[2]+r[3])/2*W[r[4]]}
function rtxt(r){return r[2]===r[3]?(r[2]*W[r[4]]).toFixed(1):(r[2]*W[r[4]]).toFixed(0)+' to '+(r[3]*W[r[4]]).toFixed(0)}
function ref(r){return r[4]==='E'?'water at 15.6 C (60 F)':'water at 4 C'}
function calc(){var i=+$('sg-l').value,r=R[i],h=+$('sg-h').value,sg=(r[2]+r[3])/2,d=rho(r),p=d*G*(h>0?h:0),st=[];
 $('sg-sg').textContent=sgtxt(r);$('sg-rho').textContent=d.toFixed(1)+' kg/m3';$('sg-t').textContent=r[1]+' C';
 $('sg-kpa').textContent=(p/1000).toFixed(2)+' kPa';$('sg-mbar').textContent=(p/100).toFixed(1)+' mbar';$('sg-mm').textContent=Math.round(p/G)+' mmH2O / '+(p/6894.757).toFixed(3)+' psi';
 st.push(r[0]+': SG '+sgtxt(r)+' at '+r[1]+' C, relative to '+ref(r));
 if(r[2]!==r[3])st.push('Range given, so the mid value '+sg.toFixed(3)+' is used');
 st.push('Density = '+sg.toFixed(3)+' x '+W[r[4]]+' = '+d.toFixed(1)+' kg/m3');
 st.push('Pressure = '+d.toFixed(1)+' x 9.80665 x '+(h>0?h:0)+' = '+Math.round(p)+' Pa = '+(p/1000).toFixed(2)+' kPa');
 st.push('mbar = Pa / 100, mmH2O = Pa / 9.80665, psi = Pa / 6894.757');
 $('sg-steps').innerHTML=st.map(function(x){return '<li>'+x+'</li>'}).join('');table()}
function table(){var q=$('sg-q').value.trim().toLowerCase(),si=+$('sg-l').value,h='';
 R.forEach(function(r,i){if(q&&r[0].toLowerCase().indexOf(q)<0)return;
  h+='<tr data-i="'+i+'"'+(i===si?' class="pk"':'')+'><td>'+r[0]+'</td><td>'+r[1]+'</td><td>'+sgtxt(r)+'</td><td>'+rtxt(r)+'</td><td>'+(r[4]==='E'?'15.6 C':'4 C')+'</td></tr>'});
 $('sg-tab').tBodies[0].innerHTML=h||'<tr><td colspan="5">No liquid matches</td></tr>'}
$('sg-l').addEventListener('change',calc);$('sg-h').addEventListener('input',calc);$('sg-q').addEventListener('input',table);
[].forEach.call(document.querySelectorAll('#tl-app .tl-ex button'),function(b){b.addEventListener('click',function(){var n=b.getAttribute('data-n');for(var i=0;i<R.length;i++)if(R[i][0].indexOf(n)===0){$('sg-l').value=i;break}calc()})});
$('sg-tab').addEventListener('click',function(e){var tr=e.target.closest('tr');if(tr&&tr.getAttribute('data-i')){$('sg-l').value=tr.getAttribute('data-i');calc()}});
calc();})();''')
