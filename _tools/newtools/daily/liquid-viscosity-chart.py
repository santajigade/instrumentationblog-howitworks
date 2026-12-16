from tools_more import EX
import json
# Sources opened 2026-12-16:
#  A = Engineering ToolBox "Liquids - Dynamic Viscosities" d_1259 (dynamic viscosity at 300 K = 26.85 C, cP)
#  B = Engineering ToolBox "Liquids - Kinematic Viscosities" d_397 (kinematic viscosity, cSt, at stated temperatures)
#  C = HyperPhysics viscosity tables (liquids at 20 C in poise; water 2 to 80 C in cP, cSt and g/cm3)
# Water rows checked against IAPWS 95 / IAPWS 2008 viscosity (python iapws) at 0.101325 MPa: all agree to 0.0001.
# Cross checks: ethanol B 1.52 cSt x SG 0.789 = 1.20 cP = C 1.2 cP; acetone B 0.41 x 0.792 = 0.325 cP vs C 0.32 cP;
#  mercury B 0.118 cSt x 13.55 = 1.60 cP = C 1.6 cP. Left out where the sources disagree: glycerine 100% (A, B, C differ),
#  milk (A and B differ by 2.6x), sea water (no temperature), SAE motor oils (old grade limits), diesel D grades (old spec).
# SG values used for conversion come from the site's specific gravity chart (Engineering ToolBox d_294 / d_336).
# row: liquid, temp C, kind ('mu' cP or 'nu' cSt), low, high, src
W=[(5,1.5182,1.5182,1.0000),(10,1.3059,1.3063,0.9997),(15,1.1375,1.1386,0.9991),(20,1.0016,1.0034,0.9982),(25,0.89,0.8926,0.997),
 (30,0.7972,0.8007,0.9956),(40,0.6527,0.6579,0.9922),(50,0.5465,0.5531,0.988),(60,0.466,0.474,0.9832),(70,0.4035,0.4127,0.9778),(80,0.354,0.3643,0.9718)]
R=[]
for t,mu,nu,rho in W: R.append(['Water, pure',t,'w',mu,nu,'C',rho])
L=[('Acetone',20,'mu',0.32,0.32,'C'),('Acetone',20,'nu',0.41,0.41,'B'),('Acetone',26.85,'mu',0.316,0.316,'A'),
('Ethanol',20,'mu',1.2,1.2,'C'),('Ethanol',20,'nu',1.52,1.52,'B'),('Ethanol',26.85,'mu',1.095,1.095,'A'),('Ethanol',37.8,'nu',1.2,1.2,'B'),
('Methanol',0,'nu',1.04,1.04,'B'),('Methanol',15,'nu',0.74,0.74,'B'),('Methanol',26.85,'mu',0.56,0.56,'A'),
('1 Propanol',20,'nu',2.8,2.8,'B'),('1 Propanol',50,'nu',1.4,1.4,'B'),
('Benzene',0,'nu',1.0,1.0,'B'),('Benzene',20,'nu',0.74,0.74,'B'),('Benzene',26.85,'mu',0.601,0.601,'A'),
('Toluene',20,'nu',0.68,0.68,'B'),('Toluene',26.85,'mu',0.55,0.55,'A'),
('Hexane (n)',-17.8,'nu',0.683,0.683,'B'),('Hexane (n)',37.8,'nu',0.401,0.401,'B'),
('Heptane (n)',-17.8,'nu',0.928,0.928,'B'),('Heptane (n)',37.8,'nu',0.511,0.511,'B'),
('Octane (n)',-17.8,'nu',1.266,1.266,'B'),('Octane (n)',37.8,'nu',0.645,0.645,'B'),
('Propane, liquid',26.85,'mu',0.11,0.11,'A'),
('Gasoline (several grades)',15.6,'nu',0.46,0.88,'B'),('Gasoline (several grades)',37.8,'nu',0.40,0.71,'B'),
('Kerosene',20,'nu',2.71,2.71,'B'),('Kerosene',26.85,'mu',1.64,1.64,'A'),
('Jet fuel',-34.4,'nu',7.9,7.9,'B'),
('Fuel oil No. 1',21.1,'nu',2.39,4.28,'B'),('Fuel oil No. 2',21.1,'nu',3.0,7.4,'B'),('Fuel oil No. 2',37.8,'nu',2.11,4.28,'B'),
('Fuel oil No. 6',50,'nu',97.4,660,'B'),('Fuel oil No. 6',71.1,'nu',37.5,172,'B'),
('Gas oil',21.1,'nu',13.9,13.9,'B'),('Gas oil',37.8,'nu',7.4,7.4,'B'),
('Insulating (transformer) oil, max',21.1,'nu',24.1,24.1,'B'),('Insulating (transformer) oil, max',37.8,'nu',11.75,11.75,'B'),
('Crude oil 48 API',15.6,'nu',3.8,3.8,'B'),('Crude oil 48 API',54.4,'nu',1.6,1.6,'B'),
('Crude oil 40 API',15.6,'nu',9.7,9.7,'B'),('Crude oil 40 API',54.4,'nu',3.5,3.5,'B'),
('Crude oil 35.6 API',15.6,'nu',17.8,17.8,'B'),('Crude oil 35.6 API',54.4,'nu',4.9,4.9,'B'),
('Crude oil 32.6 API',15.6,'nu',23.2,23.2,'B'),('Crude oil 32.6 API',54.4,'nu',7.1,7.1,'B'),
('Ethylene glycol',21.1,'nu',17.8,17.8,'B'),('Ethylene glycol',26.85,'mu',16.2,16.2,'A'),
('Propylene glycol',21.1,'nu',52,52,'B'),('Propylene glycol',26.85,'mu',42,42,'A'),
('Glycerine 50% in water',20,'nu',5.29,5.29,'B'),
('Olive oil',37.8,'nu',43.2,43.2,'B'),('Olive oil',54.4,'nu',24.1,24.1,'B'),
('Castor oil',26.85,'mu',650,650,'A'),('Castor oil',37.8,'nu',259,325,'B'),('Castor oil',54.4,'nu',98,130,'B'),
('Linseed oil',26.85,'mu',33.1,33.1,'A'),
('Mercury',20,'mu',1.6,1.6,'C'),('Mercury',21.1,'nu',0.118,0.118,'B'),('Mercury',26.85,'mu',1.53,1.53,'A'),('Mercury',37.8,'nu',0.11,0.11,'B')]
for r in L: R.append(list(r)+[None])
SG={'Acetone':0.792,'Ethanol':0.789,'Methanol':0.791,'1 Propanol':0.805,'Benzene':0.885,'Toluene':0.865,'Hexane (n)':0.664,'Heptane (n)':0.688,'Octane (n)':0.707,
 'Propane, liquid':0.495,'Gasoline (several grades)':0.739,'Kerosene':0.80,'Jet fuel':0.82,'Gas oil':0.89,'Crude oil 48 API':0.79,'Crude oil 40 API':0.825,'Crude oil 35.6 API':0.847,
 'Crude oil 32.6 API':0.862,'Propylene glycol':1.036,'Glycerine 50% in water':1.130,'Olive oil':0.915,'Castor oil':0.96,'Linseed oil':0.93,'Mercury':13.6}
NAMES=[]
for r in R:
    if r[0] not in NAMES: NAMES.append(r[0])
OPTS=''.join(f'<option{" selected" if n=="Water, pure" else ""}>{n}</option>' for n in NAMES)
DATA=json.dumps(dict(R=R,SG=SG))

T=dict(sec='process-tools',slug='liquid-viscosity-chart',short='Water, glycols, fuels, oils and solvents in cP and cSt',
 title='Viscosity of Common Liquids Chart: cP and cSt by Temperature',
 desc='Viscosity of common liquids chart: water, glycols, fuels, crude oils and solvents in cP and cSt at several temperatures, with a cP to cSt converter by SG.',
 h1='Viscosity of Common Liquids Chart',
 intro='Pick a liquid and a temperature to get its dynamic viscosity in cP and kinematic viscosity in cSt. Where the source gives only one of them, the other is estimated from the specific gravity, which you can change. Search the full table below.',
 pills=['%d liquids'%len(NAMES),'%d data points'%len(R),'cP and cSt','Water to IAPWS'],
 test="document.getElementById('vc-mu').textContent==='1.0016 cP' && document.getElementById('vc-nu').textContent==='1.0034 cSt' && document.getElementById('vc-pas').textContent==='0.0010016 Pa s' && document.querySelector('#vc-tab tr.pk td').textContent==='Water, pure'",
 css=EX+'''
.ibuc #vc-tab td{white-space:nowrap}.ibuc #vc-tab td:not(:first-child),.ibuc #vc-tab th:not(:first-child){text-align:center}
.ibuc #vc-tab tr.pk td{background:#d2efdc;font-weight:700}
.ibuc .vc-sc{max-height:460px;overflow:auto}
.ibuc #vc-tab thead th{position:sticky;top:0;z-index:1}
.ibuc #vc-tab tbody tr{cursor:pointer}
.ibuc .vc-est{font-size:12px;color:var(--m);font-weight:400}''',
 tool='''<div class="tl-ex">Examples: <button type="button" data-n="Water, pure" data-t="20">Water 20 C</button><button type="button" data-n="Ethanol" data-t="20">Ethanol</button><button type="button" data-n="Ethylene glycol" data-t="21.1">Ethylene glycol</button><button type="button" data-n="Crude oil 35.6 API" data-t="15.6">Crude oil</button><button type="button" data-n="Castor oil" data-t="26.85">Castor oil</button></div>
<div class="g2"><div class="ibuc-field"><label for="vc-l">Liquid</label><select id="vc-l">'''+OPTS+'''</select></div>
<div class="ibuc-field"><label for="vc-t">Temperature</label><select id="vc-t"></select></div>
<div class="ibuc-field"><label for="vc-sg">Specific gravity for conversion</label><input type="number" id="vc-sg" min="0" step="any"></div></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Dynamic viscosity</span><b id="vc-mu"></b></div><div class="ibuc-o main"><span>Kinematic viscosity</span><b id="vc-nu"></b></div><div class="ibuc-o"><span>Dynamic in SI</span><b id="vc-pas"></b></div><div class="ibuc-o"><span>Kinematic in SI</span><b id="vc-m2"></b></div><div class="ibuc-o"><span>Source</span><b id="vc-src"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="vc-steps"></ol></div>
<div class="ibuc-field"><label for="vc-q">Search the table</label><input type="text" id="vc-q" placeholder="for example oil or glycol" autocomplete="off"></div>
<div class="ibuc-tw vc-sc"><table class="ibuc-t" id="vc-tab"><thead><tr><th>Liquid</th><th>Temp (C)</th><th>Dynamic (cP)</th><th>Kinematic (cSt)</th><th>Source</th></tr></thead><tbody></tbody></table></div>
<p class="tl-small">Sources: A = Engineering ToolBox dynamic viscosity table (300 K, 26.85 C), B = Engineering ToolBox kinematic viscosity table, C = HyperPhysics tables (water rows agree with IAPWS 95). 1 cP = 1 mPa s, 1 cSt = 1 mm2/s. Fuels, oils and crude vary by grade, so use a lab value for design.</p>''',
 how='''<h2>How to Read a Liquid Viscosity Chart</h2>
<p>Viscosity is a liquid's resistance to flow. Dynamic (absolute) viscosity, symbol μ, is measured in centipoise (cP), which equals mPa s. Kinematic viscosity, symbol ν, is the dynamic viscosity divided by density and is measured in centistokes (cSt), which equals mm2/s. Flowmeter sizing and Reynolds number work often needs one, while a datasheet gives the other.</p>
<div class="ibuc-fbox">ν (cSt) = μ (cP) ÷ ρ (g/cm3)<br>μ (cP) = ν (cSt) × SG (close enough, because water is about 1 g/cm3)<br>1 cP = 0.001 Pa s, 1 cSt = 0.000001 m2/s</div>
<p>Viscosity falls fast as a liquid warms, so every value belongs to a temperature. Water drops from 1.52 cP at 5 C to 0.35 cP at 80 C, and heavy oils change far more. Always use the viscosity at the process temperature, not at room temperature.</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Liquid</th><th>Temp (C)</th><th>Value</th><th>Source</th></tr></thead><tbody>
<tr><td>Water</td><td>20</td><td>1.0016 cP, 1.0034 cSt</td><td>HyperPhysics, IAPWS</td></tr>
<tr><td>Ethanol</td><td>20</td><td>1.52 cSt</td><td>Engineering ToolBox</td></tr>
<tr><td>Ethylene glycol</td><td>26.85</td><td>16.2 cP</td><td>Engineering ToolBox</td></tr>
<tr><td>Crude oil 35.6 API</td><td>15.6</td><td>17.8 cSt</td><td>Engineering ToolBox</td></tr>
<tr><td>Castor oil</td><td>26.85</td><td>650 cP</td><td>Engineering ToolBox</td></tr>
</tbody></table></div>
<h3>Worked example</h3>
<p>Water at 20 C has a dynamic viscosity of 1.0016 cP and a density of 0.9982 g/cm3. The kinematic viscosity is 1.0016 ÷ 0.9982 = 1.0034 cSt, which is 0.0010016 Pa s and 1.0034 × 10<sup>-6</sup> m2/s. For ethanol at 20 C the kinematic table gives 1.52 cSt; multiplying by SG 0.789 gives 1.20 cP, the same as the 1.2 cP listed by HyperPhysics, which is a good cross check of the two sources.</p>
<div class="ibuc-key"><b>Key insight:</b> a converted value is only as good as its SG. When the SG comes from a different temperature than the viscosity, treat the result as an estimate of a few percent.</div>
<h3>How the data in this chart was chosen</h3>
<p>Every row comes from one of three published tables and is labelled A, B or C so you can trace it. Rows from source A are dynamic values at 300 K (26.85 C); rows from source B are kinematic values at the temperature shown. Where two sources list the same liquid they were compared, for example ethanol, acetone and mercury, and liquids where the sources disagreed by more than temperature explains, such as pure glycerine and milk, were left out rather than guessed. The water rows were checked against the IAPWS formulation and agree to four decimal places.</p>
<h3>Why viscosity matters for instruments</h3>
<p>Viscosity sets the Reynolds number, which decides whether an orifice, vortex or turbine meter stays in its linear range. High viscosity also slows impulse lines, damps displacers and coats probes. Use the <a href="https://www.instrumentationblog.in/tools/process-tools/flow-rate-calculator/">flow rate calculator</a> for velocity, the <a href="https://www.instrumentationblog.in/tools/process-tools/specific-gravity-chart/">specific gravity chart</a> for density, and the <a href="https://www.instrumentationblog.in/calculators/flow/">flow calculators</a> for meter sizing.</p>''',
 faq=[('What is the viscosity of water at 20 C?','1.0016 cP (mPa s) dynamic and 1.0034 cSt (mm2/s) kinematic at atmospheric pressure, from the IAPWS formulation.'),
      ('How do you convert cP to cSt?','Divide the dynamic viscosity in cP by the density in g/cm3. For a liquid with SG 0.85, 10 cP is about 11.8 cSt.'),
      ('Is cP the same as mPa s?','Yes. One centipoise equals one millipascal second, and water at about 20 C is close to 1 cP.'),
      ('Why does viscosity decrease with temperature?','In liquids, warming weakens the attraction between molecules so they slide past each other more easily. Oils show a much larger drop than water.'),
      ('What is the viscosity of ethylene glycol?','About 16.2 cP at 26.85 C (300 K) and 17.8 cSt at 21.1 C, according to Engineering ToolBox.')],
 ymal=('viscosity-measurement-explained','Viscosity Measurement Explained: Types of Viscometers and Working Principles'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},D='''+DATA+''',SRC={A:'Engineering ToolBox (A)',B:'Engineering ToolBox (B)',C:'HyperPhysics (C)'};
function f(v){return String(v)}function e(v){return String(+v.toPrecision(v>=100?4:3))}
function rge(a,b,u){return (a===b?e(a):e(a)+' to '+e(b))+' '+u}
function rg(a,b,u){return (a===b?f(a):f(a)+' to '+f(b))+' '+u}
function rows(n){return D.R.filter(function(r){return r[0]===n})}
function fillT(t){var n=$('vc-l').value,rs=rows(n);$('vc-t').innerHTML=rs.map(function(r,i){return '<option value="'+i+'">'+r[1]+' C, '+(r[2]==='w'?'cP and cSt':(r[2]==='mu'?'cP':'cSt'))+'</option>'}).join('');
 if(t!=null)for(var i=0;i<rs.length;i++)if(rs[i][1]==t){$('vc-t').value=i;break}
 $('vc-sg').value=D.SG[n]!=null?D.SG[n]:''}
function calc(){var n=$('vc-l').value,r=rows(n)[+$('vc-t').value],sg=parseFloat($('vc-sg').value),st=[],mu,nu,ea='',eb='';
 if(!r)return;
 if(r[2]==='w'){mu=[r[3],r[3]];nu=[r[4],r[4]];$('vc-mu').textContent=f(r[3])+' cP';$('vc-nu').textContent=f(r[4])+' cSt';$('vc-sg').value=r[6];
  st.push('Water at '+r[1]+' C: dynamic viscosity '+f(r[3])+' cP and density '+r[6]+' g/cm3 from the table');st.push('Kinematic = '+f(r[3])+' ÷ '+r[6]+' = '+f(r[4])+' cSt')}
 else if(r[2]==='mu'){mu=[r[3],r[4]];$('vc-mu').textContent=rg(r[3],r[4],'cP');st.push(n+' at '+r[1]+' C: '+rg(r[3],r[4],'cP')+' from source '+r[5]);
  if(sg>0){nu=[r[3]/sg,r[4]/sg];$('vc-nu').innerHTML=rge(nu[0],nu[1],'cSt')+' <span class="vc-est">estimate</span>';st.push('Kinematic = cP ÷ SG = '+f(r[3])+' ÷ '+sg+' = '+e(nu[0])+' cSt (estimate, SG may be at another temperature)')}
  else{nu=null;$('vc-nu').textContent='Enter SG';st.push('Enter the specific gravity to estimate cSt')}}
 else{nu=[r[3],r[4]];$('vc-nu').textContent=rg(r[3],r[4],'cSt');st.push(n+' at '+r[1]+' C: '+rg(r[3],r[4],'cSt')+' from source '+r[5]);
  if(sg>0){mu=[r[3]*sg,r[4]*sg];$('vc-mu').innerHTML=rge(mu[0],mu[1],'cP')+' <span class="vc-est">estimate</span>';st.push('Dynamic = cSt × SG = '+f(r[3])+' × '+sg+' = '+e(mu[0])+' cP (estimate, SG may be at another temperature)')}
  else{mu=null;$('vc-mu').textContent='Enter SG';st.push('Enter the specific gravity to estimate cP')}}
 $('vc-pas').textContent=mu?(mu[0]===mu[1]?String(+(mu[0]/1000).toPrecision(5)):(+(mu[0]/1000).toPrecision(3))+' to '+(+(mu[1]/1000).toPrecision(3)))+' Pa s':'';
 $('vc-m2').textContent=nu?(+nu[0].toPrecision(r[2]==='w'?5:4))+(nu[0]===nu[1]?'':' to '+(+nu[1].toPrecision(4)))+' × 10⁻⁶ m2/s':'';
 $('vc-src').textContent=SRC[r[5]];
 if(mu)st.push('In SI units: 1 cP = 0.001 Pa s');
 $('vc-steps').innerHTML=st.map(function(x){return '<li>'+x+'</li>'}).join('');tab()}
function tab(){var q=$('vc-q').value.toLowerCase(),n=$('vc-l').value,ri=rows(n)[+$('vc-t').value],h='';
 D.R.forEach(function(r){if(q&&r[0].toLowerCase().indexOf(q)<0)return;var c1=r[2]==='w'?f(r[3]):(r[2]==='mu'?rg(r[3],r[4],'').trim():''),c2=r[2]==='w'?f(r[4]):(r[2]==='nu'?rg(r[3],r[4],'').trim():'');
  h+='<tr data-n="'+r[0]+'" data-t="'+r[1]+'" class="'+(r===ri?'pk':'')+'"><td>'+r[0]+'</td><td>'+r[1]+'</td><td>'+c1+'</td><td>'+c2+'</td><td>'+r[5]+'</td></tr>'});
 var tb=$('vc-tab').tBodies[0];tb.innerHTML=h;
 Array.prototype.forEach.call(tb.rows,function(tr){tr.addEventListener('click',function(){pick(tr.getAttribute('data-n'),tr.getAttribute('data-t'))})})}
function pick(n,t){$('vc-l').value=n;fillT(t);calc()}
$('vc-l').addEventListener('change',function(){fillT(null);calc()});$('vc-t').addEventListener('change',calc);$('vc-sg').addEventListener('input',calc);$('vc-q').addEventListener('input',tab);
Array.prototype.forEach.call(document.querySelectorAll('.tl-ex [data-n]'),function(b){b.addEventListener('click',function(){pick(b.getAttribute('data-n'),b.getAttribute('data-t'))})});
pick('Water, pure',20);})();''')
