from tools_more import EX
T=dict(sec='process-tools',slug='air-density-calculator',short='CIPM 2007 moist air, Temperature, Pressure, RH',
 title='Air Density Calculator: Temperature, Pressure and Humidity',
 desc='Free air density calculator using the CIPM 2007 moist air formula: enter temperature, pressure and relative humidity to get density in kg/m3 and lb/ft3.',
 h1='Air Density Calculator',
 intro='Enter the air temperature, the absolute pressure and the relative humidity. The tool applies the CIPM 2007 moist air equation used by mass calibration labs and shows the density, the dry air value and every intermediate step.',
 pills=['CIPM 2007 equation','Humidity included','kg/m³ and lb/ft³','Step by step'],
 test="document.getElementById('ad-rho').textContent.trim()==='1.1993 kg/m³' && document.getElementById('ad-dry').textContent.trim()==='1.2046 kg/m³'",
 css=EX+'''
.ibuc .ad-u{display:flex;gap:6px}.ibuc .ad-u input{flex:1 1 auto;min-width:0}.ibuc .ad-u select{flex:0 0 auto;width:auto}''',
 tool='''<div class="tl-ex"><span>Examples:</span><button type="button" data-p="20,101.325,50">20 °C, 1 atm, 50 % RH</button><button type="button" data-p="15,101.325,0">ISA sea level, dry</button><button type="button" data-p="25,90,80">25 °C, 90 kPa, 80 % RH</button><button type="button" data-p="0,101.325,0">0 °C, dry</button></div>
<div class="g2"><div class="ibuc-field"><label for="ad-t">Air temperature</label><div class="ad-u"><input id="ad-t" type="number" value="20" step="any"><select id="ad-tu" aria-label="Temperature unit"><option value="C">°C</option><option value="F">°F</option></select></div></div>
<div class="ibuc-field"><label for="ad-p">Absolute pressure</label><div class="ad-u"><input id="ad-p" type="number" value="101.325" step="any"><select id="ad-pu" aria-label="Pressure unit"><option value="1000">kPa</option><option value="100">hPa (mbar)</option><option value="100000">bar</option><option value="6894.757">psia</option><option value="133.322">mmHg</option></select></div></div>
<div class="ibuc-field"><label for="ad-h">Relative humidity (%)</label><input id="ad-h" type="number" value="50" min="0" max="100" step="any"></div></div>
<div class="ibuc-status ibuc-warn" id="ad-w" style="display:none"></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Moist air density</span><b id="ad-rho"></b></div><div class="ibuc-o"><span>In lb/ft³</span><b id="ad-lb"></b></div><div class="ibuc-o"><span>Dry air at same T and p</span><b id="ad-dry"></b></div><div class="ibuc-o"><span>Specific volume</span><b id="ad-v"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="ad-steps"></ol></div>
<p class="tl-small">Density of dry air at 1 atm (101.325 kPa) from the same equation. Click a row to load it.</p>
<div class="ibuc-tw"><table class="ibuc-t" id="ad-tab"><thead><tr><th>Temperature (°C)</th><th>Dry air (kg/m³)</th><th>50 % RH (kg/m³)</th><th>Dry air (lb/ft³)</th></tr></thead><tbody></tbody></table></div>''',
 how='''<h2>How the Air Density Calculator Works</h2>
<p>Air density changes with temperature, pressure and the amount of water vapour in the air. Gas flow meters, pressure balances, fan and burner calculations and weighing all need it. This tool uses the CIPM 2007 equation for the density of moist air, published by Picard, Davis, Gläser and Fujii in Metrologia 45 (2008) and published by NIST among others.</p>
<div class="ibuc-fbox">ρ = p · Ma / (Z · R · T) · [1 − xv · (1 − Mv / Ma)]</div>
<p>Here p is the absolute pressure in Pa, T the temperature in kelvin (t + 273.15), R = 8.314472 J/(mol·K), Ma = 28.96546 g/mol for air with 400 ppm CO2, Mv = 18.01528 g/mol for water, xv the mole fraction of water vapour and Z the compressibility factor.</p>
<h3>The four steps</h3>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Step</th><th>Equation</th><th>Meaning</th></tr></thead><tbody>
<tr><td>1. Saturation vapour pressure</td><td>psv = exp(A·T² + B·T + C + D/T)</td><td>A = 1.2378847e−5, B = −1.9121316e−2, C = 33.93711047, D = −6343.1645</td></tr>
<tr><td>2. Enhancement factor</td><td>f = 1.00062 + 3.14e−8·p + 5.6e−7·t²</td><td>Corrects for water vapour in air, not pure vapour</td></tr>
<tr><td>3. Mole fraction of vapour</td><td>xv = h · f · psv / p</td><td>h is relative humidity as a fraction</td></tr>
<tr><td>4. Compressibility</td><td>Z = 1 − (p/T)·[a0 + a1·t + a2·t² + (b0 + b1·t)·xv + (c0 + c1·t)·xv²] + (p/T)²·(d + e·xv²)</td><td>Z is about 0.9996 near room conditions</td></tr>
</tbody></table></div>
<h3>Worked example</h3>
<p>Air at 20 °C, 101.325 kPa and 50 % relative humidity: T = 293.15 K, psv = 2339.16 Pa, f = 1.004026, so xv = 0.5 × 1.004026 × 2339.16 / 101325 = 0.011589. Z works out to 0.999615. The density is then 1.1993 kg/m³. Dry air at the same temperature and pressure is 1.2046 kg/m³, so the humid air is about 0.44 % lighter. The tool loads with this example.</p>
<p>The dry air values in the table agree with the Engineering ToolBox air density table at 1 atm (1.292 kg/m³ at 0 °C, 1.225 at 15 °C, 1.204 at 20 °C, 1.127 at 40 °C) to within 0.1 %.</p>
<div class="ibuc-key"><b>Key insight:</b> humid air is lighter than dry air, because a water molecule (18 g/mol) is lighter than the average air molecule (29 g/mol). Ignoring humidity at 30 °C and 100 % RH overstates density by about 1.6 %.</div>
<h3>Range of validity</h3>
<p>CIPM 2007 is specified for 15 °C to 27 °C and 600 hPa to 1100 hPa, the conditions of a mass calibration lab. Outside that range the same equation still gives sound engineering values, which the tool shows with a note. Always enter absolute pressure, not gauge pressure.</p>
<p>For volume and mass flow use the <a href="https://www.instrumentationblog.in/tools/process-tools/flow-rate-calculator/">flow rate calculator</a>, and for dew point, wet bulb and enthalpy use the <a href="https://www.instrumentationblog.in/tools/process-tools/psychrometric-calculator/">psychrometric calculator</a>. More process tools are in the <a href="https://www.instrumentationblog.in/calculators/flow/">flow calculators</a> section.</p>''',
 faq=[('What is the density of air at 20 °C?','Dry air at 20 °C and 101.325 kPa is about 1.204 kg/m³. At 50 % relative humidity it falls to about 1.199 kg/m³.'),
      ('What is the density of air at sea level?','At the ISA standard sea level condition of 15 °C and 101.325 kPa, dry air is 1.225 kg/m³ (0.0765 lb/ft³).'),
      ('Does humidity increase or decrease air density?','Humidity decreases it. Water vapour has a lower molar mass than dry air, so moist air at the same temperature and pressure is lighter.'),
      ('Which formula do calibration labs use for air density?','The CIPM 2007 equation for the density of moist air (Picard et al., Metrologia 2008), which replaced the earlier CIPM 81/91 equation.'),
      ('Should I use gauge or absolute pressure?','Absolute pressure. Add the local atmospheric pressure to a gauge reading before entering it.')],
 ymal=('temperature-and-pressure-compensation','Temperature and pressure compensation in flow measurement'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)};
function calc(t,p,h){var T=t+273.15,psv=Math.exp(1.2378847e-5*T*T-1.9121316e-2*T+33.93711047-6.3431645e3/T),f=1.00062+3.14e-8*p+5.6e-7*t*t,xv=h*f*psv/p,
 Z=1-(p/T)*(1.58123e-6-2.9331e-8*t+1.1043e-10*t*t+(5.707e-6-2.051e-8*t)*xv+(1.9898e-4-2.376e-6*t)*xv*xv)+(p*p/T/T)*(1.83e-11-0.765e-8*xv*xv),
 Ma=28.96546e-3,Mv=18.01528e-3,R=8.314472;return {T:T,psv:psv,f:f,xv:xv,Z:Z,rho:p*Ma/(Z*R*T)*(1-xv*(1-Mv/Ma))}}
function fx(x,n){return x.toFixed(n)}
function run(){var tv=parseFloat($('ad-t').value),pv=parseFloat($('ad-p').value),hv=parseFloat($('ad-h').value),w=$('ad-w');
 var t=$('ad-tu').value==='F'?(tv-32)/1.8:tv,p=pv*parseFloat($('ad-pu').value),msg=[];
 if(isNaN(tv)||isNaN(pv)||isNaN(hv)||p<=0||hv<0||hv>100||t<-40||t>80){w.style.display='block';w.textContent='Enter a temperature from -40 to 80 °C, an absolute pressure above zero and a relative humidity from 0 to 100 %.';['ad-rho','ad-lb','ad-dry','ad-v'].forEach(function(i){$(i).textContent='-'});$('ad-steps').innerHTML='';return}
 var r=calc(t,p,hv/100),d=calc(t,p,0);
 if(r.xv>=1){w.style.display='block';w.textContent='The vapour pressure is above the total pressure: no air is left. Lower the humidity or raise the pressure.';return}
 if(t<15||t>27||p<60000||p>110000)msg.push('Outside the CIPM 2007 range of 15 to 27 °C and 600 to 1100 hPa: result is an engineering estimate.');
 w.style.display=msg.length?'block':'none';w.textContent=msg.join(' ');
 $('ad-rho').textContent=fx(r.rho,4)+' kg/m³';$('ad-lb').textContent=fx(r.rho*0.06242796,5)+' lb/ft³';$('ad-dry').textContent=fx(d.rho,4)+' kg/m³';$('ad-v').textContent=fx(1/r.rho,4)+' m³/kg';
 var s=['Convert inputs: t = '+fx(t,2)+' °C, T = '+fx(r.T,2)+' K, p = '+fx(p,0)+' Pa, h = '+fx(hv/100,3),
  'Saturation vapour pressure psv = '+fx(r.psv,2)+' Pa',
  'Enhancement factor f = 1.00062 + 3.14e−8 × '+fx(p,0)+' + 5.6e−7 × '+fx(t,2)+'² = '+fx(r.f,6),
  'Vapour mole fraction xv = '+fx(hv/100,3)+' × '+fx(r.f,6)+' × '+fx(r.psv,2)+' / '+fx(p,0)+' = '+fx(r.xv,6),
  'Compressibility factor Z = '+fx(r.Z,6),
  'ρ = '+fx(p,0)+' × 0.02896546 / ('+fx(r.Z,6)+' × 8.314472 × '+fx(r.T,2)+') × (1 − '+fx(r.xv,6)+' × 0.378) = '+fx(r.rho,4)+' kg/m³',
  'Dry air at the same T and p: '+fx(d.rho,4)+' kg/m³, so humidity changes density by '+fx((r.rho/d.rho-1)*100,2)+' %'];
 $('ad-steps').innerHTML=s.map(function(x){return '<li>'+x+'</li>'}).join('');
 var tc=$('ad-tu').value==='F'?null:Math.round(t);
 Array.prototype.forEach.call($('ad-tab').tBodies[0].rows,function(row){row.className=(+row.getAttribute('data-t')===tc&&Math.abs(t-tc)<1e-9)?'pk':''})}
var h='',L=[-20,-10,0,5,10,15,20,25,30,35,40,50,60,80];
L.forEach(function(t){var a=calc(t,101325,0).rho,b=calc(t,101325,0.5).rho;h+='<tr data-t="'+t+'" style="cursor:pointer"><td>'+t+'</td><td>'+fx(a,4)+'</td><td>'+fx(b,4)+'</td><td>'+fx(a*0.06242796,5)+'</td></tr>'});
$('ad-tab').tBodies[0].innerHTML=h;
Array.prototype.forEach.call($('ad-tab').tBodies[0].rows,function(row){row.addEventListener('click',function(){$('ad-tu').value='C';$('ad-t').value=row.getAttribute('data-t');$('ad-pu').value='1000';$('ad-p').value='101.325';$('ad-h').value='0';run()})});
Array.prototype.forEach.call(document.querySelectorAll('#tl-app .tl-ex button'),function(b){b.addEventListener('click',function(){var v=b.getAttribute('data-p').split(',');$('ad-tu').value='C';$('ad-pu').value='1000';$('ad-t').value=v[0];$('ad-p').value=v[1];$('ad-h').value=v[2];run()})});
['ad-t','ad-p','ad-h','ad-tu','ad-pu'].forEach(function(i){$(i).addEventListener('input',run);$(i).addEventListener('change',run)});run();})();''')
