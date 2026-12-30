from tools_more import EX
# Sources opened 2026-12-30: Engineering ToolBox "Gases - Densities" (gas-density-d_158: molecular weights and
# densities at 0 °C and 20 °C, 1 atm), CIAAW "Abridged Standard Atomic Weights 2024" (H 1.0080, He 4.0026,
# C 12.011, N 14.007, O 15.999, S 32.06, Cl 35.45, Ar 39.95). R = NA x k, both exact in the 2019 SI.
# Air molar mass 28.96546 g/mol from CIPM 2007 (as used in air-density-calculator).
A=dict(H=1.008,He=4.0026,C=12.011,N=14.007,O=15.999,S=32.06,Cl=35.45,Ar=39.95)
# name, formula, molar mass, Engineering ToolBox density at 0 °C 1 atm, at 20 °C 1 atm (None = not listed)
G=[('Air','dry air',28.96546,1.293,1.205),
   ('Nitrogen','N₂',2*A['N'],1.2506,1.165),
   ('Oxygen','O₂',2*A['O'],1.4290,1.331),
   ('Argon','Ar',A['Ar'],1.7837,1.661),
   ('Carbon dioxide','CO₂',A['C']+2*A['O'],1.977,1.842),
   ('Carbon monoxide','CO',A['C']+A['O'],1.250,1.165),
   ('Hydrogen','H₂',2*A['H'],0.0899,None),
   ('Helium','He',A['He'],0.1785,0.1664),
   ('Methane','CH₄',A['C']+4*A['H'],0.717,0.668),
   ('Ethane','C₂H₆',2*A['C']+6*A['H'],None,1.264),
   ('Ethylene','C₂H₄',2*A['C']+4*A['H'],1.260,None),
   ('Propane','C₃H₈',3*A['C']+8*A['H'],None,1.882),
   ('Butane','C₄H₁₀',4*A['C']+10*A['H'],None,2.489),
   ('Ammonia','NH₃',A['N']+3*A['H'],0.769,0.717),
   ('Hydrogen sulfide','H₂S',2*A['H']+A['S'],None,1.434),
   ('Chlorine','Cl₂',2*A['Cl'],None,2.994),
   ('Sulfur dioxide','SO₂',A['S']+2*A['O'],2.926,None)]
import json
DATA=json.dumps([[n,f,round(m,4),a,b] for n,f,m,a,b in G])
OPTS=''.join(f'<option value="{i}"{" selected" if n=="Nitrogen" else ""}>{n} ({f}), {m:.3f} g/mol</option>' for i,(n,f,m,a,b) in enumerate(G))+'<option value="c">Custom molar mass</option>'
T=dict(sec='process-tools',slug='gas-density-calculator',short='Ideal gas law, 17 gases, Z factor',
 title='Gas Density Calculator: Ideal Gas Law with Z Factor',
 desc='Free gas density calculator: pick a gas or enter its molar mass, set pressure and temperature and get density in kg/m3 and lb/ft3 with an optional Z factor.',
 h1='Gas Density Calculator',
 intro='Pick a gas or type a molar mass, enter the pressure and temperature, and the gas density calculator applies ρ = p·M / (Z·R·T). It shows the density, the specific volume, the gravity relative to air and every step, and compares the ideal result with published values.',
 pills=['17 common gases','Gauge or absolute','Optional Z factor','kg/m³ and lb/ft³'],
 test="document.getElementById('gd-rho').textContent.trim()==='1.1646 kg/m³' && document.getElementById('gd-sg').textContent.trim()==='0.9672'",
 css=EX+'''
.ibuc .gd-u{display:flex;gap:6px}.ibuc .gd-u input{flex:1 1 auto;min-width:0}.ibuc .gd-u select{flex:0 0 auto;width:auto}
.ibuc #gd-tab tr.pk td{background:#fff4e0;font-weight:700}''',
 tool='''<div class="tl-ex"><span>Examples:</span><button type="button" data-p="1,20,101.325,a,1">Nitrogen, 20 °C, 1 atm</button><button type="button" data-p="6,0,101.325,a,1">Hydrogen, 0 °C, 1 atm</button><button type="button" data-p="3,0,101.325,a,1">Argon, 0 °C, 1 atm</button><button type="button" data-p="8,15,500,g,1">Methane, 15 °C, 5 bar(g)</button></div>
<div class="g2"><div class="ibuc-field" style="grid-column:1/-1"><label for="gd-g">Gas</label><select id="gd-g">'''+OPTS+'''</select></div>
<div class="ibuc-field" id="gd-mw" style="display:none"><label for="gd-m">Molar mass (g/mol)</label><input id="gd-m" type="number" value="19.5" step="any" min="0"></div>
<div class="ibuc-field"><label for="gd-t">Temperature</label><div class="gd-u"><input id="gd-t" type="number" value="20" step="any"><select id="gd-tu" aria-label="Temperature unit"><option value="C">°C</option><option value="F">°F</option><option value="K">K</option></select></div></div>
<div class="ibuc-field"><label for="gd-p">Pressure</label><div class="gd-u"><input id="gd-p" type="number" value="101.325" step="any"><select id="gd-pu" aria-label="Pressure unit"><option value="1000">kPa</option><option value="100000">bar</option><option value="6894.757">psi</option><option value="1000000">MPa</option><option value="101325">atm</option></select></div></div>
<div class="ibuc-field"><label for="gd-pt">Pressure is</label><select id="gd-pt"><option value="a">Absolute</option><option value="g">Gauge (adds 101.325 kPa)</option></select></div>
<div class="ibuc-field"><label for="gd-z">Compressibility factor Z</label><input id="gd-z" type="number" value="1" step="any" min="0.05"></div></div>
<div class="ibuc-status ibuc-warn" id="gd-w" style="display:none"></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Gas density</span><b id="gd-rho"></b></div><div class="ibuc-o"><span>In lb/ft³</span><b id="gd-lb"></b></div><div class="ibuc-o"><span>Specific volume</span><b id="gd-v"></b></div><div class="ibuc-o"><span>Gravity relative to air</span><b id="gd-sg"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="gd-steps"></ol></div>
<p class="tl-small">Ideal gas density (Z = 1) at 1 atm compared with the measured values listed by Engineering ToolBox. Implied Z = ideal ÷ listed. Click a row to load it.</p>
<div class="ibuc-tw"><table class="ibuc-t" id="gd-tab"><thead><tr><th>Gas</th><th>M (g/mol)</th><th>Ideal 0 °C</th><th>Listed 0 °C</th><th>Ideal 20 °C</th><th>Listed 20 °C</th><th>Implied Z</th></tr></thead><tbody></tbody></table></div>''',
 how='''<h2>How the Gas Density Calculator Works</h2>
<p>Gas density changes strongly with pressure and temperature, so a flow meter, a gas detector calibration or a vessel inventory needs the density at the real operating conditions, not at a reference condition. For most gases near atmospheric pressure the ideal gas law gives the density directly from the molar mass. At higher pressure the compressibility factor Z corrects for real gas behaviour.</p>
<div class="ibuc-fbox">ρ = p · M / (Z · R · T)<br>ρ in kg/m³, p absolute in Pa, M in kg/mol, T in K, R = 8.314462618 J/(mol·K)</div>
<p>R is the molar gas constant. Since the 2019 revision of the SI it is exact, because it is the product of the Avogadro constant and the Boltzmann constant, both now fixed values. The molar masses in the tool are summed from the CIAAW 2024 abridged standard atomic weights (H 1.008, C 12.011, N 14.007, O 15.999, S 32.06, Cl 35.45, Ar 39.95, He 4.0026). Dry air uses 28.96546 g/mol, the CIPM 2007 value for air with 400 ppm CO₂.</p>
<h3>Steps</h3>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Step</th><th>What to do</th><th>Why</th></tr></thead><tbody>
<tr><td>1. Absolute pressure</td><td>p = gauge + 101.325 kPa</td><td>The gas law needs absolute pressure</td></tr>
<tr><td>2. Absolute temperature</td><td>T = t + 273.15</td><td>Kelvin, never °C</td></tr>
<tr><td>3. Molar mass</td><td>M in g/mol ÷ 1000</td><td>Gives kg/mol so ρ comes out in kg/m³</td></tr>
<tr><td>4. Density</td><td>ρ = p·M / (Z·R·T)</td><td>Z = 1 for an ideal gas</td></tr>
<tr><td>5. Gravity relative to air</td><td>G = M / 28.96546</td><td>Same T, p and Z for both gases</td></tr>
</tbody></table></div>
<h3>Worked example</h3>
<p>Nitrogen at 20 °C and 101.325 kPa absolute: M = 2 × 14.007 = 28.014 g/mol, T = 293.15 K. ρ = 101325 × 0.028014 / (1 × 8.314462618 × 293.15) = 1.1646 kg/m³. Engineering ToolBox lists 1.165 kg/m³, so the ideal gas law agrees within 0.05 %. The gravity relative to air is 28.014 ÷ 28.96546 = 0.9672. The tool loads with this example. Two more checks: hydrogen at 0 °C gives 0.0899 kg/m³ (listed 0.0899) and argon at 0 °C gives 1.7824 kg/m³ (listed 1.7837).</p>
<div class="ibuc-key"><b>Key insight:</b> the ideal gas law is within about 0.2 % for air, nitrogen, oxygen, argon, hydrogen, helium and methane at 1 atm. For heavier or polar gases such as CO₂, propane, butane, ammonia and chlorine the real density is 0.7 to 3 % higher even at 1 atm, and much more at high pressure. Enter a Z factor from a table or an equation of state for those.</div>
<h3>When Z matters</h3>
<p>The last column of the comparison table shows the Z implied by the published density at 1 atm: about 0.993 for CO₂ and 0.98 for SO₂. At process pressures of tens of bar Z moves much further from 1, so a density without Z can be several percent wrong. Get Z from the gas supplier, a generalized compressibility chart or a standard such as AGA 8 for natural gas, then type it in.</p>
<p>Natural gas has no single molar mass: choose Custom and enter the value from the gas analysis. For humid air use the <a href="https://www.instrumentationblog.in/tools/process-tools/air-density-calculator/">air density calculator</a>, for steam the <a href="https://www.instrumentationblog.in/tools/process-tools/steam-table-calculator/">steam table calculator</a>, and to turn density into mass flow the <a href="https://www.instrumentationblog.in/tools/process-tools/flow-rate-calculator/">flow rate calculator</a>. Liquid and gas gravities are listed in the <a href="https://www.instrumentationblog.in/tools/process-tools/specific-gravity-chart/">specific gravity chart</a>.</p>''',
 faq=[('How do you calculate gas density?','Use ρ = p·M / (Z·R·T) with absolute pressure in Pa, molar mass in kg/mol, temperature in kelvin and R = 8.314462618 J/(mol·K). Z is 1 for an ideal gas.'),
      ('What is the density of nitrogen at 20 °C?','About 1.165 kg/m³ at 20 °C and 1 atm. The ideal gas law gives 1.1646 kg/m³.'),
      ('Should I use gauge or absolute pressure for gas density?','Absolute pressure. Add the atmospheric pressure, 101.325 kPa at sea level, to a gauge reading.'),
      ('What is the compressibility factor Z?','The ratio of the real gas volume to the ideal gas volume at the same pressure and temperature. Z = 1 is ideal; real gases deviate more at high pressure and low temperature.'),
      ('Is CO₂ heavier than air?','Yes. Its molar mass of 44.01 g/mol gives a gravity of about 1.52 relative to air, so CO₂ collects in low points and pits.')],
 ymal=('difference-between-mass-flow-and-volumetric-flow','Difference Between Mass Flow and Volumetric Flow Explained Simply'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},G='''+DATA+''',R=8.314462618,MA=28.96546;
function fx(x,n){return x.toFixed(n)}
function rho(M,p,T,Z){return p*M/1000/(Z*R*T)}
function blank(){['gd-rho','gd-lb','gd-v','gd-sg'].forEach(function(i){$(i).textContent='-'});$('gd-steps').innerHTML=''}
function run(){var g=$('gd-g').value,cust=g==='c';$('gd-mw').style.display=cust?'block':'none';
 var M=cust?parseFloat($('gd-m').value):G[+g][2],nm=cust?'Custom gas':G[+g][0],tv=parseFloat($('gd-t').value),pv=parseFloat($('gd-p').value),Z=parseFloat($('gd-z').value),tu=$('gd-tu').value,w=$('gd-w');
 var T=tu==='K'?tv:tu==='F'?(tv-32)/1.8+273.15:tv+273.15,pin=pv*parseFloat($('gd-pu').value),gauge=$('gd-pt').value==='g',p=gauge?pin+101325:pin;
 if(isNaN(M)||isNaN(tv)||isNaN(pv)||isNaN(Z)||!(M>0)||!(T>0)||!(p>0)||!(Z>0)){w.style.display='block';w.textContent='Enter a molar mass above zero, a temperature above absolute zero, an absolute pressure above zero and a Z factor above zero.';blank();return}
 var msg=[];if(p>1e6&&Z===1)msg.push('Above 10 bar the ideal gas law can be several percent off: enter a Z factor for this gas.');
 w.style.display=msg.length?'block':'none';w.textContent=msg.join(' ');
 var r=rho(M,p,T,Z);
 $('gd-rho').textContent=fx(r,4)+' kg/m³';$('gd-lb').textContent=fx(r*0.06242796,5)+' lb/ft³';$('gd-v').textContent=fx(1/r,4)+' m³/kg';$('gd-sg').textContent=fx(M/MA,4);
 var s=['Gas: '+nm+', M = '+fx(M,3)+' g/mol = '+fx(M/1000,6)+' kg/mol',
  'Absolute temperature T = '+fx(T,2)+' K',
  gauge?'Absolute pressure p = '+fx(pin,0)+' Pa gauge + 101325 Pa = '+fx(p,0)+' Pa':'Absolute pressure p = '+fx(p,0)+' Pa',
  'ρ = '+fx(p,0)+' × '+fx(M/1000,6)+' / ('+Z+' × 8.314462618 × '+fx(T,2)+') = '+fx(r,4)+' kg/m³',
  'In lb/ft³: '+fx(r,4)+' × 0.062428 = '+fx(r*0.06242796,5)+'; specific volume = 1 / ρ = '+fx(1/r,4)+' m³/kg',
  'Gravity relative to air = '+fx(M,3)+' / 28.96546 = '+fx(M/MA,4)+(M/MA>1?' (heavier than air)':' (lighter than air)')];
 $('gd-steps').innerHTML=s.map(function(x){return '<li>'+x+'</li>'}).join('');
 Array.prototype.forEach.call($('gd-tab').tBodies[0].rows,function(row,i){row.className=(!cust&&i===+g)?'pk':''})}
var h='';G.forEach(function(x){var a=rho(x[2],101325,273.15,1),b=rho(x[2],101325,293.15,1),z=x[3]?a/x[3]:b/x[4];
 h+='<tr style="cursor:pointer"><td>'+x[0]+' ('+x[1]+')</td><td>'+fx(x[2],3)+'</td><td>'+fx(a,4)+'</td><td>'+(x[3]===null?'-':x[3])+'</td><td>'+fx(b,4)+'</td><td>'+(x[4]===null?'-':x[4])+'</td><td>'+fx(z,3)+'</td></tr>'});
$('gd-tab').tBodies[0].innerHTML=h;
Array.prototype.forEach.call($('gd-tab').tBodies[0].rows,function(row,i){row.addEventListener('click',function(){$('gd-g').value=String(i);$('gd-tu').value='C';$('gd-t').value='0';$('gd-pu').value='1000';$('gd-p').value='101.325';$('gd-pt').value='a';$('gd-z').value='1';run()})});
Array.prototype.forEach.call(document.querySelectorAll('#tl-app .tl-ex button'),function(b){b.addEventListener('click',function(){var v=b.getAttribute('data-p').split(',');$('gd-g').value=v[0];$('gd-tu').value='C';$('gd-t').value=v[1];$('gd-pu').value='1000';$('gd-p').value=v[2];$('gd-pt').value=v[3];$('gd-z').value=v[4];run()})});
['gd-g','gd-m','gd-t','gd-tu','gd-p','gd-pu','gd-pt','gd-z'].forEach(function(i){$(i).addEventListener('input',run);$(i).addEventListener('change',run)});run();})();''')
