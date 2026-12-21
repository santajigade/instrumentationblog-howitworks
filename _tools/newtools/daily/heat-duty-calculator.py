from tools_more import EX
import json, math, os, importlib.util
# Sources opened 2026-12-21: Engineering ToolBox "Steam heating processes, load calculating" (P = m cp dT / t,
# ms = P / he; example 3 l/s water 10 to 60 C, cp 4.19: 628.5 kW, steam 9 bar abs 2030 kJ/kg: 1115 kg/h; example 2
# 50 kg water 35 to 100 C in 20 min: 11.35 kW, 19.6 kg/h at 6 bar abs), "Specific heat of common liquids",
# "Gases, specific heat" (20 C, 1 atm) and Open Exam Prep energy balance (3 kg/s x 4.18 x 24 = 301 kW).
# Latent heat of steam is computed here with IAPWS IF97 (coefficients shared with steam-table-calculator.py).
_p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'steam-table-calculator.py')
_s=importlib.util.spec_from_file_location('stc',_p); ST=importlib.util.module_from_spec(_s); _s.loader.exec_module(ST)
def _ts(p):
    n=ST.N4; b=p**.25; E=b*b+n[3]*b+n[6]; F=n[1]*b*b+n[4]*b+n[7]; G=n[2]*b*b+n[5]*b+n[8]; D=2*G/(-F-math.sqrt(F*F-4*E*G))
    return (n[10]+D-math.sqrt((n[10]+D)**2-4*(n[9]+n[10]*D)))/2
def _hf(T,p):
    t=1386/T; return .461526*T*t*sum(n*(7.1-p/16.53)**i*j*(t-1.222)**(j-1) for i,j,n in ST.R1)
def _hg(T,p):
    t=540/T; return .461526*T*t*(sum(n*j*t**(j-1) for j,n in ST.R20)+sum(n*p**i*j*(t-.5)**(j-1) for i,j,n in ST.R2R))
def sat(bar):
    p=bar/10; T=_ts(p); return T-273.15,_hg(T,p)-_hf(T,p)
PB=[0.1,0.2,0.3,0.5,0.7,1,1.01325,1.5,2,2.5,3,3.5,4,5,6,7,8,9,10,11,12,14,16,18,20,25,30,35,40,45,50,60]
SAT=[[b,round(sat(b)[0],2),round(sat(b)[1],2)] for b in PB]
LIQ=[('Water',4.19),('Sea water (2 °C)',3.93),('Milk',3.93),('Ethylene glycol (pure)',2.36),('Propylene glycol (pure)',2.5),('Methanol (15 to 21 °C)',2.51),('Ethanol',2.43),('Acetone',2.15),('Benzene (15 °C)',1.8),('Toluene',1.72),('Hexane',2.26),('Heptane',2.24),('Glycerine',2.43),('Gasoline (petrol)',2.22),('Kerosene',2.01),('Light oil (15 °C)',1.8),('Light oil (149 °C)',2.3),('Mineral oil',1.67),('Lubricating oil',2.09),('Olive oil',1.97),('Ammonia, liquid (0 °C)',4.6)]
GAS=[('Air',1.007),('Nitrogen',1.041),('Oxygen',0.9189),('Hydrogen',14.32),('Argon',0.520),('Carbon dioxide',0.8459),('Carbon monoxide',1.02),('Methane',2.22),('Natural gas',2.34),('Ethane',1.75),('Ethylene',1.53),('Propane',1.67),('Butane',1.67),('Ammonia gas',2.16),('Sulphur dioxide',0.64),('Chlorine',0.48)]
F=[[n,c,'Liquid'] for n,c in LIQ]+[[n,c,'Gas'] for n,c in GAS]
OPT='<optgroup label="Liquids">'+''.join(f'<option value="{i}">{f[0]}</option>' for i,f in enumerate(F) if f[2]=='Liquid')+'</optgroup><optgroup label="Gases (20 °C, 1 atm)">'+''.join(f'<option value="{i}">{f[0]}</option>' for i,f in enumerate(F) if f[2]=='Gas')+'</optgroup><option value="c">Custom cp</option>'
P='https://www.instrumentationblog.in/tools/process-tools/'
C='https://www.instrumentationblog.in/calculators/temperature/'
def hr(b): r=[x for x in SAT if x[0]==b][0]; return f'<tr><td>{b:g}</td><td>{r[1]:.1f}</td><td>{r[2]:.0f}</td><td>{3600/r[2]:.2f}</td></tr>'
T=dict(sec='process-tools',slug='heat-duty-calculator',short='Q = m cp dT, steam latent heat, kW and BTU/h',
 title='Heat Duty Calculator: Q = m cp dT and Steam Latent Heat',
 desc='Free heat duty calculator: find sensible heat Q = m cp dT for liquids and gases or steam latent heat in kW, BTU/h and kcal/h, plus the steam flow needed.',
 h1='Heat Duty Calculator (Q = m cp dT)',
 intro='Find the heat needed to warm or cool a liquid or gas, or the heat released by condensing steam. Pick a fluid, enter the flow and temperatures, and read the duty in kW, BTU/h and kcal/h together with the steam flow that would supply it.',
 pills=['37 liquids and gases','Sensible and latent heat','kW, BTU/h, kcal/h, TR','Steam flow needed'],
 test="document.getElementById('hd-kw').textContent==='628.5 kW' && document.getElementById('hd-btu').textContent==='2,144,531 BTU/h' && document.getElementById('hd-st').textContent.indexOf('1,114 kg/h')===0 && document.querySelectorAll('#hd-tab tbody tr').length===37",
 css=EX+'''
.ibuc .hd-tab tbody tr{cursor:pointer}''',
 tool='''<div class="tl-row"><button type="button" class="tl-btn" data-hd="w">Water 10 to 60 °C</button><button type="button" class="tl-btn" data-hd="a">Air heater</button><button type="button" class="tl-btn" data-hd="o">Oil cooler</button><button type="button" class="tl-btn" data-hd="s">Condense 1000 kg/h steam</button></div>
<div class="g2"><div class="ibuc-field"><label for="hd-m">Type of heat</label><select id="hd-m"><option value="s" selected>Sensible: temperature change</option><option value="l">Latent: steam condensing or boiling</option></select></div>
<div class="ibuc-field hd-s"><label for="hd-f">Fluid</label><select id="hd-f">'''+OPT+'''</select></div>
<div class="ibuc-field hd-s"><label for="hd-c">Specific heat cp (kJ/kg K)</label><input type="number" id="hd-c" value="4.19" min="0" step="any"></div>
<div class="ibuc-field"><label for="hd-q">Flow</label><input type="number" id="hd-q" value="10800" min="0" step="any"></div>
<div class="ibuc-field"><label for="hd-u">Flow unit</label><select id="hd-u"><option value="kgh" selected>kg/h</option><option value="kgs">kg/s</option><option value="th">t/h (metric)</option><option value="lbh">lb/h</option><option value="m3h">m³/h (needs density)</option><option value="lpm">L/min (needs density)</option></select></div>
<div class="ibuc-field" id="hd-dw"><label for="hd-d">Density (kg/m³)</label><input type="number" id="hd-d" value="1000" min="0" step="any"></div>
<div class="ibuc-field hd-s"><label for="hd-a">Inlet temperature</label><input type="number" id="hd-a" value="10" step="any"></div>
<div class="ibuc-field hd-s"><label for="hd-b">Outlet temperature</label><input type="number" id="hd-b" value="60" step="any"></div>
<div class="ibuc-field hd-s"><label for="hd-t">Temperature unit</label><select id="hd-t"><option value="C" selected>°C</option><option value="F">°F</option></select></div>
<div class="ibuc-field"><label for="hd-p">Steam pressure, bar absolute</label><input type="number" id="hd-p" value="9" min="0.1" max="60" step="any"></div></div>
<div class="ibuc-status ibuc-warn" id="hd-w" style="display:none"></div>
<div class="ibuc-out" id="hd-out"><div class="ibuc-o main"><span id="hd-l">Heat duty</span><b id="hd-kw"></b></div><div class="ibuc-o main"><span>In BTU per hour</span><b id="hd-btu"></b></div><div class="ibuc-o"><span>In kcal per hour</span><b id="hd-kc"></b></div><div class="ibuc-o"><span>Tons of refrigeration</span><b id="hd-tr"></b></div><div class="ibuc-o"><span id="hd-sl">Steam needed</span><b id="hd-st"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="hd-steps"></ol></div>
<h3 style="margin-top:18px">Specific heat table</h3>
<div class="tl-row"><input type="text" id="hd-s" placeholder="Search a fluid, for example glycol" aria-label="Search the specific heat table"></div>
<div class="ibuc-tw"><table class="ibuc-t hd-tab" id="hd-tab"><thead><tr><th>Fluid</th><th>State</th><th>cp (kJ/kg K)</th><th>cp (BTU/lb °F)</th></tr></thead><tbody></tbody></table></div>
<p class="tl-small">Click a row to use it. Values from the Engineering ToolBox tables. Specific heat changes with temperature, so type your own cp for a final design.</p>''',
 how='''<h2>How to Calculate Heat Duty</h2>
<p>Heat duty is the rate at which heat must be added to or taken from a stream. It sizes heat exchangers, heaters, coolers and steam lines. There are two kinds of heat, and the calculator covers both.</p>
<p><b>Sensible heat</b> changes the temperature of a fluid that stays liquid or stays gas. <b>Latent heat</b> changes the state at a constant temperature, such as steam condensing to water.</p>
<div class="ibuc-fbox">Sensible: Q = m × cp × (T out − T in)<br>Latent: Q = m × hfg<br>Q in kW, m in kg/s, cp in kJ/kg K, T in °C, hfg in kJ/kg</div>
<p>Because 1 kJ/s is 1 kW, the units work out with no extra factor as long as the flow is in kg/s. That is the step most hand calculations get wrong: a flow in kg/h must first be divided by 3600.</p>
<h3>Worked example</h3>
<p>Heat 10800 kg/h of water from 10 to 60 °C. The flow is 10800 ÷ 3600 = 3 kg/s and the temperature rise is 50 °C, so Q = 3 × 4.19 × 50 = 628.5 kW, which is 2,144,531 BTU/h.</p>
<p>If steam at 9 bar absolute (8 bar gauge) supplies this heat, its latent heat is about 2030 kJ/kg. The steam flow is 628.5 ÷ 2030 × 3600, or about 1114 kg/h. Engineering ToolBox solves the same case and prints 628.5 kW and 1115 kg/h; the small gap is rounding.</p>
<h3>Latent heat of steam by pressure</h3>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Pressure (bar a)</th><th>Saturation temperature (°C)</th><th>Latent heat hfg (kJ/kg)</th><th>Steam per kW (kg/h)</th></tr></thead><tbody>'''+''.join(hr(b) for b in [1,2,3,4,6,9,11,16,21-1,40])+'''</tbody></table></div>
<p>These values come from the IAPWS IF97 equations. Latent heat falls as pressure rises, so low pressure steam gives more heat per kilogram, while high pressure steam gives a higher temperature. The tool uses the same equations at 32 pressures from 0.1 to 60 bar absolute and interpolates between them.</p>
<h3>Unit conversions used</h3>
<p>1 kW = 3412.14 BTU/h = 859.85 kcal/h, and 1 ton of refrigeration = 3.517 kW. A temperature difference in °F is divided by 1.8 to get °C. 1 lb = 0.45359 kg.</p>
<h3>What the result leaves out</h3>
<p>The duty is the heat that enters or leaves the fluid. Heat lost from the vessel and pipes comes on top, and so does the heat to warm the metal at start up. For gases, cp here is the constant pressure value at 20 °C and 1 atm, which suits a flowing gas. If a liquid starts to boil between the two temperatures, the sensible formula alone is not enough: add the latent part.</p>
<div class="ibuc-key"><b>Key insight:</b> write the heat balance for both sides of an exchanger. The duty of the hot stream should match the duty of the cold stream apart from losses. If the two differ by a lot, suspect a flowmeter or a temperature sensor before you blame the exchanger.</div>
<p>For exact steam properties use the <a href="'''+P+'''steam-table-calculator/">steam table calculator</a>, and for volume flow in a pipe the <a href="'''+P+'''flow-rate-calculator/">flow rate calculator</a>. To size a heater for a batch tank, see the <a href="'''+C+'''tank-heating-time-calculator/">tank heating time calculator</a>.</p>''',
 faq=[('What is the formula for heat duty?','For sensible heat Q = m x cp x dT, with m in kg/s, cp in kJ/kg K and dT in °C, giving Q in kW. For steam condensing or boiling Q = m x hfg.'),
      ('How do I convert heat duty from kW to BTU/h?','Multiply by 3412.14. For example 100 kW is 341,214 BTU/h.'),
      ('How much steam is needed for 1 kW of heat?','Steam flow in kg/h = 3600 / hfg. At 3 bar absolute the latent heat is about 2163 kJ/kg, so 1 kW needs about 1.66 kg/h of dry steam.'),
      ('What is the difference between sensible and latent heat?','Sensible heat changes the temperature of a fluid. Latent heat changes its state, for example steam to water, while the temperature stays the same.'),
      ('What cp should I use for water?','4.19 kJ/kg K, which equals about 1 BTU/lb °F, is accurate enough for most liquid water calculations between 0 and 100 °C.')],
 ymal=('types-of-heat-exchangers','Types of heat exchangers'),
 js='var HD='+json.dumps(dict(F=F,S=SAT),ensure_ascii=False)+r''';
(function(){var $=function(i){return document.getElementById(i)},F=HD.F,S=HD.S;
function n(x,d){var s=Math.abs(x).toFixed(d).split('.');s[0]=s[0].replace(/\B(?=(\d{3})+(?!\d))/g,',');return s.join('.')}
function sg(x){x=Math.abs(x);return n(x,x>=1000?0:x>=100?1:x>=1?2:4)}
function sat(p){for(var i=1;i<S.length;i++){if(p<=S[i][0]){var a=S[i-1],b=S[i],k=Math.log(p/a[0])/Math.log(b[0]/a[0]);return [a[1]+k*(b[1]-a[1]),a[2]+k*(b[2]-a[2])]}}return null}
function warn(t){$('hd-w').textContent=t;$('hd-w').style.display='';$('hd-out').style.display='none';$('hd-steps').innerHTML=''}
function num(i){return $(i).value===''?NaN:+$(i).value}
function calc(){var L=$('hd-m').value==='l',u=$('hd-u').value,vol=u==='m3h'||u==='lpm',q=num('hd-q'),d=num('hd-d'),p=num('hd-p'),st=[],m,Q;
 Array.prototype.forEach.call(document.querySelectorAll('.hd-s'),function(e){e.style.display=L?'none':''});$('hd-dw').style.display=vol?'':'none';$('hd-w').style.display='none';$('hd-out').style.display='';tab();
 if(!(q>0)){warn('Enter a flow above zero.');return}if(vol&&!(d>0)){warn('Enter the density in kg/m³ to use a volume flow.');return}
 if(!(p>=0.1&&p<=60)){warn('Enter a steam pressure from 0.1 to 60 bar absolute.');return}
 var s=sat(p),uN={kgh:'kg/h',kgs:'kg/s',th:'t/h',lbh:'lb/h',m3h:'m³/h',lpm:'L/min'}[u];
 m={kgh:q/3600,kgs:q,th:q/3.6,lbh:q*0.45359237/3600,m3h:q*d/3600,lpm:q*d/60000}[u];
 st.push('Mass flow: '+q+' '+uN+(vol?' at '+d+' kg/m³':'')+' = '+sg(m)+' kg/s');
 if(L){Q=m*s[1];st.push('Steam at '+p+' bar absolute boils and condenses at '+s[0].toFixed(1)+' °C, latent heat hfg = '+s[1].toFixed(0)+' kJ/kg (IAPWS IF97)');
  st.push('Q = m × hfg = '+sg(m)+' × '+s[1].toFixed(0)+' = '+n(Q,Q>=1000?0:1)+' kW');$('hd-l').textContent='Heat released (condensing) or needed (boiling)';$('hd-sl').textContent='Latent heat used';$('hd-st').textContent=s[1].toFixed(0)+' kJ/kg at '+s[0].toFixed(1)+' °C'}
 else{var c=num('hd-c'),a=num('hd-a'),b=num('hd-b'),f=$('hd-t').value==='F';if(!(c>0)){warn('Enter a specific heat above zero.');return}if(isNaN(a)||isNaN(b)){warn('Enter both temperatures.');return}
  var zero=f?-459.67:-273.15;if(a<zero||b<zero){warn('A temperature is below absolute zero.');return}
  var dt=(b-a)/(f?1.8:1),mi=dt<0?'−':'';Q=m*c*Math.abs(dt);st.push('Temperature change: '+b+' − '+(a<0?'('+a+')':a)+' = '+(b-a<0?'−':'')+(+Math.abs(b-a).toFixed(4))+' °'+(f?'F = '+mi+Math.abs(dt).toFixed(2)+' °C':'C'));
  st.push('Q = m × cp × dT = '+sg(m)+' × '+c+' × '+(+Math.abs(dt).toFixed(2))+' = '+n(Q,2)+' kW');
  $('hd-l').textContent=dt<0?'Heat to remove (cooling)':'Heat duty (heating)';$('hd-sl').textContent='Steam needed at '+p+' bar a';
  if(dt<0){$('hd-st').textContent='Not used, the fluid is cooled'}else{var ms=Q/s[1]*3600,top=f?(b-32)/1.8:b;$('hd-st').textContent=n(ms,ms>=100?0:2)+' kg/h of dry steam';st.push('Steam: hfg at '+p+' bar absolute = '+s[1].toFixed(0)+' kJ/kg, so flow = Q ÷ hfg × 3600 = '+n(ms,ms>=100?0:2)+' kg/h');
   if(top>=s[0])st.push('Warning: steam at this pressure is only '+s[0].toFixed(1)+' °C, so it cannot heat the fluid to '+top.toFixed(1)+' °C. Raise the steam pressure')}}
 $('hd-kw').textContent=n(Q,Q>=10000?0:Q>=1?1:4)+' kW';$('hd-btu').textContent=n(Q*3412.14163,Q>=1?0:2)+' BTU/h';$('hd-kc').textContent=n(Q*859.845228,Q>=1?0:2)+' kcal/h';$('hd-tr').textContent=n(Q/3.51685284,Q>=1?2:4)+' TR';
 st.push('BTU/h = kW × 3412.14 = '+n(Q*3412.14163,Q>=1?0:2));
 $('hd-steps').innerHTML=st.map(function(x){return '<li>'+x+'</li>'}).join('')}
function tab(){var q=$('hd-s').value.toLowerCase(),v=$('hd-f').value,tb=$('hd-tab').tBodies[0];
 tb.innerHTML=F.map(function(r,i){return r[0].toLowerCase().indexOf(q)<0?'':'<tr data-i="'+i+'"'+(String(i)===v?' class="pk"':'')+'><td>'+r[0]+'</td><td>'+r[2]+'</td><td>'+r[1]+'</td><td>'+(r[1]/4.1868).toFixed(3)+'</td></tr>'}).join('');
 Array.prototype.forEach.call(tb.rows,function(tr){tr.addEventListener('click',function(){pick(tr.getAttribute('data-i'));$('hd-m').value='s';calc()})})}
function pick(i){$('hd-f').value=i;if(i!=='c'){$('hd-c').value=F[+i][1];$('hd-d').value=F[+i][0]==='Water'?1000:''}}
function id(k){for(var i=0;i<F.length;i++)if(F[i][0]===k)return String(i)}
$('hd-f').addEventListener('change',function(){pick(this.value);calc()});
$('hd-c').addEventListener('input',function(){$('hd-f').value='c';calc()});
['hd-m','hd-u','hd-t'].forEach(function(i){$(i).addEventListener('change',calc)});['hd-q','hd-d','hd-a','hd-b','hd-p'].forEach(function(i){$(i).addEventListener('input',calc)});$('hd-s').addEventListener('input',tab);
var X={w:['s','Water',10800,10,60,9],a:['s','Air',5000,20,120,6],o:['s','Lubricating oil',4000,70,45,4],s:['l','Water',1000,10,60,4]};
Array.prototype.forEach.call(document.querySelectorAll('[data-hd]'),function(b){b.addEventListener('click',function(){var x=X[b.getAttribute('data-hd')];$('hd-m').value=x[0];pick(id(x[1]));$('hd-q').value=x[2];$('hd-u').value='kgh';$('hd-t').value='C';$('hd-a').value=x[3];$('hd-b').value=x[4];$('hd-p').value=x[5];calc()})});
calc();})();''')
