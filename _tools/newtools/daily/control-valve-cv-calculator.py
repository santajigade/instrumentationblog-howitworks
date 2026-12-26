from tools_more import EX
# Sources opened 2026-12-26:
# Fisher Control Valve Handbook / Catalog 12 Section 2 (emerson.com cat12_s2.pdf): ISA 75.01 / IEC 60534 2 1 equations,
#   Table 2 constants N1 = 1.00 (gpm, psia), 0.865 (m3/h, bar); N7 = 1360 (scfh, psia, R, 60 F), 394 (m3/h normal 0 C, bar, K);
#   Kv = 0.865 Cv; Y = 1 - x/(3 Fk xT), Fk = k/1.40, choked at x >= Fk xT, Y never below 0.667;
#   dPmax = FL^2 (P1 - FF Pv); FF = 0.96 - 0.28 sqrt(Pv/Pc).
# Baumann, Control Valve Primer ch. 5 (isa.org): Cv = q sqrt(Gf/dP); gas Cv = q/(1360 P1 Y sqrt(x/(Gg T1 Z))).
# fluids library control_valve.py (fluids.readthedocs.io): FF = 0.96 - 0.28*sqrt(Psat/Pc); FL 0.8 to 0.9 typical full open;
#   water Pc example 22.12 MPa. All reference cases below were also checked against fluids.size_control_valve_l/_g
#   (agreement 0.0 % liquid, within 0.4 % gas, the gap is constant rounding).
# Water vapour pressure at 20 C from IAPWS IF97 region 4: 2.339 kPa = 0.0234 bar = 0.339 psia.
T=dict(sec='process-tools',slug='control-valve-cv-calculator',short='Liquid and gas Cv and Kv, ISA 75.01, choked flow check',
 title='Control Valve Cv Calculator: Liquid and Gas Cv and Kv (ISA 75.01)',
 desc='Free control valve Cv calculator for liquid and gas per ISA 75.01 and IEC 60534: US or SI units, Cv and Kv, choked flow check and every step shown.',
 h1='Control Valve Cv Calculator (Liquid and Gas)',
 intro='Enter the flow, the inlet and outlet pressure and the fluid data. The control valve Cv calculator gives the required Cv and Kv using the ISA 75.01.01 (IEC 60534 2 1) sizing equations, checks for choked flow and shows each step.',
 pills=['Liquid and gas','US and SI units','Cv and Kv','Choked flow check'],
 test="document.getElementById('cv-cv').textContent==='20.00' && document.getElementById('cv-kv').textContent==='17.30'",
 css=EX+'''
.ibuc .cv-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:12px}
.ibuc #cv-st{font-weight:700}
.ibuc .cv-w{display:none;background:#fff4e0;color:#7c4a03;border-radius:10px;padding:10px 12px;margin:10px 0;font-weight:600}''',
 tool='''<div class="tl-ex">Examples: <button type="button" data-x="l,us,100,100,75,1,0.339,3208,0.9">Water 100 gpm</button><button type="button" data-x="l,si,50,6,4,1,0.0234,221.2,0.9">Water 50 m³/h</button><button type="button" data-x="l,us,300,150,10,1,0.339,3208,0.9">Choked water</button><button type="button" data-x="g,us,50000,114.7,94.7,0.6,60,1.31,0.7,1">Natural gas 50,000 scfh</button><button type="button" data-x="g,si,1000,6,4.5,1,20,1.4,0.7,1">Air 1,000 Nm³/h</button></div>
<div class="cv-g"><div class="ibuc-field"><label for="cv-f">Fluid</label><select id="cv-f"><option value="l" selected>Liquid</option><option value="g">Gas or vapour</option></select></div>
<div class="ibuc-field"><label for="cv-u">Units</label><select id="cv-u"><option value="us" selected>US (gpm, scfh, psia, °F)</option><option value="si">SI (m³/h, Nm³/h, bar a, °C)</option></select></div>
<div class="ibuc-field"><label for="cv-q" id="cv-ql">Flow</label><input type="number" id="cv-q" value="100" min="0" step="any"></div>
<div class="ibuc-field"><label for="cv-p1" id="cv-p1l">Inlet pressure P1</label><input type="number" id="cv-p1" value="100" min="0" step="any"></div>
<div class="ibuc-field"><label for="cv-p2" id="cv-p2l">Outlet pressure P2</label><input type="number" id="cv-p2" value="75" min="0" step="any"></div>
<div class="ibuc-field"><label for="cv-sg" id="cv-sgl">Specific gravity</label><input type="number" id="cv-sg" value="1" min="0" step="any"></div>
<div class="ibuc-field cv-l"><label for="cv-pv" id="cv-pvl">Vapour pressure Pv</label><input type="number" id="cv-pv" value="0.339" min="0" step="any"></div>
<div class="ibuc-field cv-l"><label for="cv-pc" id="cv-pcl">Critical pressure Pc</label><input type="number" id="cv-pc" value="3208" min="0" step="any"></div>
<div class="ibuc-field cv-l"><label for="cv-fl">Valve FL</label><input type="number" id="cv-fl" value="0.9" min="0.1" max="1" step="0.01"></div>
<div class="ibuc-field cv-gg"><label for="cv-t" id="cv-tl">Inlet temperature</label><input type="number" id="cv-t" value="60" step="any"></div>
<div class="ibuc-field cv-gg"><label for="cv-k">Specific heat ratio k</label><input type="number" id="cv-k" value="1.31" min="1" max="2" step="0.01"></div>
<div class="ibuc-field cv-gg"><label for="cv-xt">Valve xT</label><input type="number" id="cv-xt" value="0.7" min="0.05" max="1" step="0.01"></div>
<div class="ibuc-field cv-gg"><label for="cv-z">Compressibility Z</label><input type="number" id="cv-z" value="1" min="0.1" max="2" step="0.01"></div></div>
<div class="cv-w" id="cv-w"></div>
<div class="ibuc-out" id="cv-out"><div class="ibuc-o main"><span>Required Cv</span><b id="cv-cv"></b></div><div class="ibuc-o"><span>Required Kv</span><b id="cv-kv"></b></div><div class="ibuc-o"><span id="cv-xl">Pressure drop used</span><b id="cv-dp"></b></div><div class="ibuc-o"><span>Flow regime</span><b id="cv-st"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="cv-steps"></ol></div>
<p class="tl-small">Pressures are absolute. FL and xT come from the valve maker's table for the valve style and opening. The result has no piping geometry factor (Fp = 1, valve the same size as the line) and assumes turbulent flow. Pick a valve whose rated Cv puts this duty at about 20 to 80 percent of travel.</p>''',
 how='''<h2>How the Control Valve Cv Is Calculated</h2>
<p>Cv is the flow coefficient of a valve: the number of US gallons per minute of water at 60 °F that pass with a 1 psi pressure drop. Kv is the metric version: cubic metres per hour of water with a 1 bar drop. They are linked by Kv = 0.865 × Cv, so Cv = 1.156 × Kv. This calculator uses the sizing equations of ANSI/ISA 75.01.01, which is the same method as IEC 60534 2 1, in the form printed in the Fisher Control Valve Handbook.</p>
<h3>Liquid sizing</h3>
<div class="ibuc-fbox">Cv = q &divide; ( N1 &times; &radic;(&Delta;P &divide; G) )<br>Choked limit: &Delta;Pmax = FL&sup2; &times; (P1 &minus; FF &times; Pv)<br>FF = 0.96 &minus; 0.28 &times; &radic;(Pv &divide; Pc)<br>If &Delta;P is above &Delta;Pmax, &Delta;Pmax is used instead</div>
<p>q is the liquid flow, &Delta;P = P1 &minus; P2 and G the specific gravity (water = 1). When the outlet pressure falls far enough, vapour bubbles form at the vena contracta and the flow stops rising with more pressure drop. This is choked flow, and it means cavitation or flashing. Sizing with the full &Delta;P would give a valve that is too small, so the calculator caps the drop at &Delta;Pmax and warns you.</p>
<h3>Gas and vapour sizing</h3>
<div class="ibuc-fbox">x = (P1 &minus; P2) &divide; P1, &nbsp; Fk = k &divide; 1.40<br>Y = 1 &minus; x &divide; (3 &times; Fk &times; xT), never below 0.667<br>Cv = q &divide; ( N7 &times; P1 &times; Y &times; &radic;( x &divide; (Gg &times; T1 &times; Z) ) )<br>Choked when x &ge; Fk &times; xT: then x = Fk &times; xT and Y = 0.667</div>
<p>Gg is the gas specific gravity relative to air (natural gas about 0.6), T1 the absolute inlet temperature, k the ratio of specific heats and Z the compressibility factor. The expansion factor Y accounts for the gas density falling as it accelerates through the valve.</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Constant</th><th>Units</th><th>Value</th></tr></thead><tbody>
<tr><td>N1</td><td>q in gpm, &Delta;P in psi</td><td>1.00</td></tr>
<tr><td>N1</td><td>q in m³/h, &Delta;P in bar</td><td>0.865</td></tr>
<tr><td>N7</td><td>q in scfh (14.7 psia, 60 °F), P in psia, T in °R</td><td>1360</td></tr>
<tr><td>N7</td><td>q in Nm³/h (1.013 bar, 0 °C), P in bar a, T in K</td><td>394</td></tr>
</tbody></table></div>
<h3>Worked example</h3>
<p>Water at 100 gpm, P1 = 100 psia, P2 = 75 psia, G = 1, Pv = 0.339 psia (20 °C), Pc = 3208 psia and FL = 0.9. &Delta;P = 25 psi. FF = 0.96 &minus; 0.28 &times; &radic;(0.339 &divide; 3208) = 0.957, so &Delta;Pmax = 0.81 &times; (100 &minus; 0.957 &times; 0.339) = 80.74 psi. The flow is not choked. Cv = 100 &divide; &radic;(25 &divide; 1) = 20.00 and Kv = 0.865 &times; 20 = 17.30, which is what the calculator shows by default.</p>
<p>For the natural gas example (50,000 scfh, P1 = 114.7 psia, P2 = 94.7 psia, Gg = 0.6, 60 °F, k = 1.31, xT = 0.7): x = 0.1744, Fk = 0.936, Y = 0.911 and Cv = 14.87.</p>
<div class="ibuc-key"><b>Key insight:</b> FL and xT depend on the valve style and opening. A globe valve is often near FL 0.9, while ball and butterfly valves are lower, so they choke at a smaller pressure drop. Always take FL and xT from the maker's coefficient table for the valve you are checking.</div>
<p>To convert the line flow first, use the <a href="https://www.instrumentationblog.in/tools/process-tools/flow-rate-calculator/">flow rate calculator</a>; for the liquid specific gravity see the <a href="https://www.instrumentationblog.in/tools/process-tools/specific-gravity-chart/">specific gravity chart</a>, and for steam conditions the <a href="https://www.instrumentationblog.in/tools/process-tools/steam-table-calculator/">steam table calculator</a>. More valve tools are in the <a href="https://www.instrumentationblog.in/calculators/control-valve/">control valve calculators</a>.</p>''',
 faq=[('What is the Cv of a control valve?','Cv is the flow in US gallons per minute of 60 °F water that passes through the valve with a 1 psi pressure drop. A bigger Cv means a bigger flow capacity.'),
      ('How do I convert Kv to Cv?','Cv = 1.156 × Kv, and Kv = 0.865 × Cv. A valve with Kv 17.3 has a Cv of about 20.'),
      ('What is the Cv formula for liquids?','Cv = q × √(G ÷ ΔP), with q in gpm, ΔP in psi and G the specific gravity. In SI units Cv = q ÷ (0.865 × √(ΔP ÷ G)) with q in m³/h and ΔP in bar.'),
      ('What is choked flow in a control valve?','Choked flow is the point where more pressure drop gives no more flow. For liquids it starts at ΔP = FL² × (P1 − FF × Pv); for gases when x = ΔP ÷ P1 reaches Fk × xT.'),
      ('Which standard is used for control valve sizing?','ANSI/ISA 75.01.01, which matches IEC 60534 2 1. It gives the liquid, gas and choked flow equations used in this calculator.')],
 ymal=('control-valve-flow-coefficient','Control Valve Flow Coefficient (Cv and Kv): What It Is and How to Calculate It'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)};
function f2(x){return x>=1000?Math.round(x).toLocaleString('en-US'):x>=100?x.toFixed(1):x.toFixed(2)}
function r(x,d){return (+x.toFixed(d)).toString()}
function num(i){return $(i).value===''?NaN:+$(i).value}
function lab(){var L=$('cv-f').value==='l',us=$('cv-u').value==='us',pu=us?'psia':'bar a';
 Array.prototype.forEach.call(document.querySelectorAll('.cv-l'),function(e){e.style.display=L?'':'none'});
 Array.prototype.forEach.call(document.querySelectorAll('.cv-gg'),function(e){e.style.display=L?'none':''});
 $('cv-ql').textContent='Flow ('+(L?(us?'gpm':'m³/h'):(us?'scfh at 14.7 psia, 60 °F':'Nm³/h at 1.013 bar, 0 °C'))+')';
 $('cv-p1l').textContent='Inlet pressure P1 ('+pu+')';$('cv-p2l').textContent='Outlet pressure P2 ('+pu+')';
 $('cv-pvl').textContent='Vapour pressure Pv ('+pu+')';$('cv-pcl').textContent='Critical pressure Pc ('+pu+')';
 $('cv-sgl').textContent=L?'Specific gravity G (water = 1)':'Gas specific gravity Gg (air = 1)';$('cv-tl').textContent='Inlet temperature ('+(us?'°F':'°C')+')'}
function warn(t){$('cv-w').textContent=t;$('cv-w').style.display='';$('cv-out').style.display='none';$('cv-steps').innerHTML=''}
function calc(){lab();var L=$('cv-f').value==='l',us=$('cv-u').value==='us',pu=us?' psia':' bar a',du=us?' psi':' bar',q=num('cv-q'),p1=num('cv-p1'),p2=num('cv-p2'),g=num('cv-sg'),st=[],cv,dp=p1-p2;
 $('cv-w').style.display='none';$('cv-out').style.display='';
 if(!(q>0)){warn('Enter a flow above zero.');return}if(!(p1>0)||!(p2>=0)){warn('Enter both pressures as absolute values.');return}
 if(!(dp>0)){warn('P2 must be lower than P1 for flow to pass.');return}if(!(g>0)){warn('Enter a specific gravity above zero.');return}
 st.push('Pressure drop ΔP = P1 − P2 = '+p1+' − '+p2+' = '+r(dp,4)+du);
 if(L){var pv=num('cv-pv'),pc=num('cv-pc'),fl=num('cv-fl'),n1=us?1:0.865;
  if(!(pv>=0)||!(pc>0)||!(fl>0&&fl<=1)){warn('Enter Pv, Pc and an FL between 0 and 1.');return}if(pv>=p1){warn('The vapour pressure is at or above P1, so the liquid is already boiling at the inlet.');return}
  var ff=0.96-0.28*Math.sqrt(pv/pc),dm=fl*fl*(p1-ff*pv),ch=dp>dm,du2=ch?dm:dp;
  st.push('FF = 0.96 − 0.28 × √('+pv+' ÷ '+pc+') = '+ff.toFixed(4));
  st.push('Choked limit ΔPmax = FL² × (P1 − FF × Pv) = '+fl+'² × ('+p1+' − '+ff.toFixed(4)+' × '+pv+') = '+r(dm,3)+du);
  st.push(ch?'ΔP is above ΔPmax, so the flow is choked (cavitation or flashing) and ΔPmax is used for sizing':'ΔP is below ΔPmax, so the flow is not choked and the full ΔP is used');
  cv=q/(n1*Math.sqrt(du2/g));st.push('Cv = q ÷ (N1 × √(ΔP ÷ G)) = '+q+' ÷ ('+n1+' × √('+r(du2,3)+' ÷ '+g+')) = '+cv.toFixed(3));
  $('cv-xl').textContent='Pressure drop used';$('cv-dp').textContent=r(du2,3)+du;$('cv-st').textContent=ch?'Choked (cavitation or flashing)':(dp>0.8*dm?'Not choked, near the limit':'Not choked');
  if(ch){$('cv-w').textContent='Choked flow: the valve will cavitate or flash. Consider anti cavitation trim, a higher outlet pressure or a valve with a higher FL.';$('cv-w').style.display=''}
  else if(p2<pv){$('cv-w').textContent='P2 is below the vapour pressure, so the liquid flashes downstream.';$('cv-w').style.display=''}}
 else{var t=num('cv-t'),k=num('cv-k'),xt=num('cv-xt'),z=num('cv-z'),n7=us?1360:394,ta=us?t+459.67:t+273.15;
  if(isNaN(t)||!(ta>0)){warn('Enter an inlet temperature above absolute zero.');return}if(!(k>=1)||!(xt>0&&xt<=1)||!(z>0)){warn('Enter k of 1 or more, xT between 0 and 1 and Z above zero.');return}
  var x=dp/p1,fk=k/1.4,xc=fk*xt,ch=x>=xc,xu=ch?xc:x,y=1-xu/(3*fk*xt);
  st.push('Pressure drop ratio x = ΔP ÷ P1 = '+r(dp,4)+' ÷ '+p1+' = '+x.toFixed(4));
  st.push('Fk = k ÷ 1.40 = '+k+' ÷ 1.40 = '+fk.toFixed(4)+', choked limit Fk × xT = '+xc.toFixed(4));
  st.push(ch?'x is at or above the limit, so the flow is choked: x = '+xc.toFixed(4)+' is used':'x is below the limit, so the flow is not choked');
  st.push('Y = 1 − x ÷ (3 × Fk × xT) = 1 − '+xu.toFixed(4)+' ÷ (3 × '+fk.toFixed(4)+' × '+xt+') = '+y.toFixed(4));
  st.push('Absolute temperature T1 = '+t+(us?' + 459.67 = '+r(ta,2)+' °R':' + 273.15 = '+r(ta,2)+' K'));
  cv=q/(n7*p1*y*Math.sqrt(xu/(g*ta*z)));st.push('Cv = q ÷ (N7 × P1 × Y × √(x ÷ (Gg × T1 × Z))) = '+q+' ÷ ('+n7+' × '+p1+' × '+y.toFixed(4)+' × √('+xu.toFixed(4)+' ÷ ('+g+' × '+r(ta,2)+' × '+z+'))) = '+cv.toFixed(3));
  $('cv-xl').textContent='Pressure drop ratio x used';$('cv-dp').textContent=xu.toFixed(4)+' (Y = '+y.toFixed(3)+')';$('cv-st').textContent=ch?'Choked (sonic)':'Not choked';
  if(ch){$('cv-w').textContent='Choked gas flow: more pressure drop will not raise the flow, and noise is likely to be high.';$('cv-w').style.display=''}}
 var kv=0.865*cv;st.push('Kv = 0.865 × Cv = 0.865 × '+cv.toFixed(3)+' = '+kv.toFixed(3));
 $('cv-cv').textContent=f2(cv);$('cv-kv').textContent=f2(kv);
 $('cv-steps').innerHTML=st.map(function(s){return '<li>'+s+'</li>'}).join('')}
function preset(b){var v=b.getAttribute('data-x').split(',');$('cv-f').value=v[0];$('cv-u').value=v[1];$('cv-q').value=v[2];$('cv-p1').value=v[3];$('cv-p2').value=v[4];$('cv-sg').value=v[5];
 if(v[0]==='l'){$('cv-pv').value=v[6];$('cv-pc').value=v[7];$('cv-fl').value=v[8]}else{$('cv-t').value=v[6];$('cv-k').value=v[7];$('cv-xt').value=v[8];$('cv-z').value=v[9]}calc()}
function unitSwap(){var us=$('cv-u').value==='us',L=$('cv-f').value==='l';
 if(L){$('cv-pv').value=us?0.339:0.0234;$('cv-pc').value=us?3208:221.2}calc()}
function fluidSwap(){var L=$('cv-f').value==='l',us=$('cv-u').value==='us';
 if(L){$('cv-sg').value=1;$('cv-pv').value=us?0.339:0.0234;$('cv-pc').value=us?3208:221.2}else{$('cv-sg').value=us?0.6:1;$('cv-t').value=us?60:20}calc()}
Array.prototype.forEach.call(document.querySelectorAll('#tl-app .tl-ex button'),function(b){b.addEventListener('click',function(){preset(b)})});
$('cv-u').addEventListener('change',unitSwap);$('cv-f').addEventListener('change',fluidSwap);
['cv-q','cv-p1','cv-p2','cv-sg','cv-pv','cv-pc','cv-fl','cv-t','cv-k','cv-xt','cv-z'].forEach(function(i){$(i).addEventListener('input',calc)});calc();})();''')
