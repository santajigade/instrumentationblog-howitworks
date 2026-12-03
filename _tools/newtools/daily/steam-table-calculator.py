R1=[(0,-2,0.14632971213167),(0,-1,-0.84548187169114),(0,0,-0.37563603672040e1),(0,1,0.33855169168385e1),(0,2,-0.95791963387872),(0,3,0.15772038513228),(0,4,-0.16616417199501e-1),(0,5,0.81214629983568e-3),(1,-9,0.28319080123804e-3),(1,-7,-0.60706301565874e-3),(1,-1,-0.18990068218419e-1),(1,0,-0.32529748770505e-1),(1,1,-0.21841717175414e-1),(1,3,-0.52838357969930e-4),(2,-3,-0.47184321073267e-3),(2,0,-0.30001780793026e-3),(2,1,0.47661393906987e-4),(2,3,-0.44141845330846e-5),(2,17,-0.72694996297594e-15),(3,-4,-0.31679644845054e-4),(3,0,-0.28270797985312e-5),(3,6,-0.85205128120103e-9),(4,-5,-0.22425281908000e-5),(4,-2,-0.65171222895601e-6),(4,10,-0.14341729937924e-12),(5,-8,-0.40516996860117e-6),(8,-11,-0.12734301741641e-8),(8,-6,-0.17424871230634e-9),(21,-29,-0.68762131295531e-18),(23,-31,0.14478307828521e-19),(29,-38,0.26335781662795e-22),(30,-39,-0.11947622640071e-22),(31,-40,0.18228094581404e-23),(32,-41,-0.93537087292458e-25)]
R20=[(0,-0.96927686500217e1),(1,0.10086655968018e2),(-5,-0.56087911283020e-2),(-4,0.71452738081455e-1),(-3,-0.40710498223928),(-2,0.14240819171444e1),(-1,-0.43839511319450e1),(2,-0.28408632460772),(3,0.21268463753307e-1)]
R2R=[(1,0,-0.17731742473213e-2),(1,1,-0.17834862292358e-1),(1,2,-0.45996013696365e-1),(1,3,-0.57581259083432e-1),(1,6,-0.50325278727930e-1),(2,1,-0.33032641670203e-4),(2,2,-0.18948987516315e-3),(2,4,-0.39392777243355e-2),(2,7,-0.43797295650573e-1),(2,36,-0.26674547914087e-4),(3,0,0.20481737692309e-7),(3,1,0.43870667284435e-6),(3,3,-0.32277677238570e-4),(3,6,-0.15033924542148e-2),(3,35,-0.40668253562649e-1),(4,1,-0.78847309559367e-9),(4,2,0.12790717852285e-7),(4,3,0.48225372718507e-6),(5,7,0.22922076337661e-5),(6,3,-0.16714766451061e-10),(6,16,-0.21171472321355e-2),(6,35,-0.23895741934104e2),(7,0,-0.59059564324270e-17),(7,11,-0.12621808899101e-5),(7,25,-0.38946842435739e-1),(8,8,0.11256211360459e-10),(8,36,-0.82311340897998e1),(9,13,0.19809712802088e-7),(10,4,0.10406965210174e-18),(10,10,-0.10234747095929e-12),(10,14,-0.10018179379511e-8),(16,29,-0.80882908646985e-10),(16,50,0.10693031879409),(18,57,-0.33662250574171),(20,20,0.89185845355421e-24),(20,35,0.30629316876232e-12),(20,48,-0.42002467698208e-5),(21,21,-0.59056029685639e-25),(22,53,0.37826947613457e-5),(23,39,-0.12768608934681e-14),(24,26,0.73087610595061e-28),(24,40,0.55414715350778e-16),(24,58,-0.94369707241210e-6)]
N4=[0,0.11670521452767e4,-0.72421316703206e6,-0.17073846940092e2,0.12020824702470e5,-0.32325550322333e7,0.14915108613530e2,-0.48232657361591e4,0.40511340542057e6,-0.23855557567849,0.65017534844798e3]
B23=[0,0.34805185628969e3,-0.11671859879975e1,0.10192970039326e-2,0.57254459862746e3,0.13918839778870e2]
import json
from tools_more import EX
T=dict(sec='process-tools',slug='steam-table-calculator',short='IAPWS IF97, Saturated and superheated',
 title='Steam Table Calculator: Saturated and Superheated Steam (IF97)',
 desc='Free steam table calculator using IAPWS IF97: saturated steam by temperature or pressure, superheated steam and compressed water with h, s, v and u.',
 h1='Steam Table Calculator (IAPWS IF97)',
 intro='Pick saturated steam by temperature, saturated steam by pressure, or enter both temperature and pressure for superheated steam or compressed water. Enthalpy, entropy, specific volume, internal energy and more appear at once, calculated with the IAPWS IF97 industrial equations.',
 pills=['Saturated by T or p','Superheated steam','Compressed water','IAPWS IF97 regions 1, 2, 4'],
 test="document.getElementById('st-ts').textContent.trim()==='179.89 °C' && document.getElementById('st-hg').textContent.trim()==='2777.1 kJ/kg'",
 css=EX+'''
.ibuc .st-reg{display:inline-block;border-radius:10px;padding:2px 10px;background:#e8eefb;color:#13275e;font-weight:700;font-size:13px}
.ibuc .st-tab td,.ibuc .st-tab th{text-align:right;white-space:nowrap}
.ibuc .st-tab td:first-child,.ibuc .st-tab th:first-child{text-align:left}''',
 tool='''<div class="tl-row"><button type="button" class="tl-btn" data-ex="p">Saturated at 10 bar</button><button type="button" class="tl-btn" data-ex="t">Saturated at 100 °C</button><button type="button" class="tl-btn" data-ex="s">Superheated 10 bar, 400 °C</button><button type="button" class="tl-btn" data-ex="c">Water 50 bar, 50 °C</button></div>
<div class="g2"><div class="ibuc-field"><label for="st-m">Steam state</label><select id="st-m"><option value="p" selected>Saturated, by pressure</option><option value="t">Saturated, by temperature</option><option value="tp">Superheated steam or compressed water (T and p)</option></select></div>
<div class="ibuc-field" id="st-tw"><label for="st-t">Temperature (°C)</label><input id="st-t" type="number" value="400" step="any"></div>
<div class="ibuc-field" id="st-pw"><label for="st-p">Pressure (absolute)</label><input id="st-p" type="number" value="10" step="any"></div>
<div class="ibuc-field"><label for="st-u">Pressure unit</label><select id="st-u"><option value="0.1" selected>bar (a)</option><option value="1">MPa (a)</option><option value="0.001">kPa (a)</option><option value="0.00689475729">psia</option></select></div></div>
<div class="ibuc-status ibuc-warn" id="st-w" style="display:none"></div>
<div class="ibuc-out" id="st-out"></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="st-steps"></ol></div>
<h3 style="margin-top:18px">Saturated steam table by temperature</h3>
<div class="tl-row"><input type="text" id="st-q" placeholder="Search a temperature, for example 120" aria-label="Search the saturated steam table"></div>
<div class="ibuc-tw"><table class="ibuc-t st-tab" id="st-tab"></table></div>
<p class="tl-small">Calculated live with IAPWS IF97. Rows nearest to your state are highlighted. Pressure in bar absolute, v in m³/kg, h in kJ/kg, s in kJ/kg K.</p>''',
 how='''<h2>How the Steam Table Calculator Works</h2>
<p>Printed steam tables are made from equations. This calculator uses the same equations that industry uses for design and performance guarantees: the IAPWS Industrial Formulation 1997 (IAPWS IF97), published by the International Association for the Properties of Water and Steam. IF97 splits the water and steam range into regions, each with its own equation.</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>IF97 region</th><th>What it covers</th><th>Used here for</th></tr></thead><tbody>
<tr><td>Region 1</td><td>Compressed (subcooled) liquid water, 0 to 350 °C</td><td>Saturated liquid (f) and compressed water</td></tr>
<tr><td>Region 2</td><td>Steam and superheated steam up to 800 °C</td><td>Saturated vapour (g) and superheated steam</td></tr>
<tr><td>Region 4</td><td>The saturation line</td><td>Saturation pressure from temperature and back</td></tr>
<tr><td>Region 3 and 5</td><td>Near the critical point, and above 800 °C</td><td>Not covered; the tool tells you when you are there</td></tr>
</tbody></table></div>
<div class="ibuc-fbox">Saturated mixture with dryness fraction x:<br>h = hf + x × hfg &nbsp; s = sf + x × sfg &nbsp; v = vf + x × (vg − vf)<br>Latent heat hfg = hg − hf</div>
<h3>Worked example</h3>
<p>Saturated steam at 10 bar (a), which is 1 MPa absolute. The region 4 equation gives a saturation temperature of 179.89 °C. Region 1 at that point gives hf = 762.7 kJ/kg and region 2 gives hg = 2777.1 kJ/kg, so the latent heat hfg = 2014.4 kJ/kg. The specific volume of the steam is 0.19435 m³/kg. These match published steam tables, which list 179.88 to 179.89 °C and hg = 2777.1 kJ/kg at 1 MPa.</p>
<p>If the same 10 bar steam is superheated to 400 °C, region 2 gives h = 3264.4 kJ/kg, s = 7.4668 kJ/kg K and v = 0.30659 m³/kg.</p>
<h3>Accuracy</h3>
<p>Every equation in this page was checked against the computer verification values printed in the IF97 release (region 1, region 2 and the saturation line), and they agree to all nine printed digits. IF97 itself agrees with the scientific IAPWS 95 formulation to well within the accuracy any plant measurement can reach, so small differences of 0.1 kJ/kg against older printed tables are normal. Use the search box above the table to jump to any temperature from 0.01 to 350 °C in 5 °C steps.</p>
<div class="ibuc-key"><b>Key insight:</b> always use absolute pressure. A pressure gauge reading 9 bar (g) at sea level is about 10 bar (a). Entering gauge pressure gives a saturation temperature several degrees too low.</div>
<p>For flow through steam lines use the <a href="https://www.instrumentationblog.in/tools/process-tools/flow-rate-calculator/">flow rate calculator</a>, and for humid air and dew point use the <a href="https://www.instrumentationblog.in/tools/process-tools/psychrometric-calculator/">psychrometric calculator</a>.</p>''',
 faq=[('What is the saturation temperature of steam at 10 bar?','At 10 bar absolute it is 179.89 °C. At 10 bar gauge (about 11 bar absolute) it is about 184 °C.'),
      ('What is IAPWS IF97?','The Industrial Formulation 1997 for the thermodynamic properties of water and steam. It is the standard used for boiler, turbine and plant calculations worldwide.'),
      ('What do hf, hfg and hg mean?','hf is the enthalpy of saturated water, hg of dry saturated steam and hfg is the latent heat needed to turn 1 kg of saturated water into steam at the same pressure.'),
      ('What is the difference between saturated and superheated steam?','Saturated steam is at the boiling temperature for its pressure. Superheated steam has been heated above that temperature at the same pressure, so it carries no water droplets.'),
      ('Why does the tool stop above 350 °C near 165 bar?','That is IF97 region 3, close to the critical point at 373.946 °C and 220.64 bar. This page covers regions 1, 2 and 4 only, so it says so instead of giving a wrong value.')],
 ymal=('condensate-pot-in-steam-applications','Condensate pot in steam applications'),
 js='var IFC='+json.dumps(dict(r1=R1,r20=R20,r2=R2R,n4=N4,b23=B23))+r''';
(function(){var $=function(i){return document.getElementById(i)},R=0.461526,C=IFC;
function r1(T,p){var pi=p/16.53,t=1386/T,a=7.1-pi,b=t-1.222,g=0,gp=0,gpp=0,gt=0,gtt=0,gpt=0;C.r1.forEach(function(x){var I=x[0],J=x[1],n=x[2];
 g+=n*Math.pow(a,I)*Math.pow(b,J);gp+=-n*I*Math.pow(a,I-1)*Math.pow(b,J);gpp+=n*I*(I-1)*Math.pow(a,I-2)*Math.pow(b,J);gt+=n*Math.pow(a,I)*J*Math.pow(b,J-1);gtt+=n*Math.pow(a,I)*J*(J-1)*Math.pow(b,J-2);gpt+=-n*I*Math.pow(a,I-1)*J*Math.pow(b,J-1)});
 return {v:R*T/p*pi*gp/1000,h:R*T*t*gt,u:R*T*(t*gt-pi*gp),s:R*(t*gt-g),cp:-R*t*t*gtt,w:Math.sqrt(1000*R*T*gp*gp/(Math.pow(gp-t*gpt,2)/(t*t*gtt)-gpp))}}
function r2(T,p){var pi=p,t=540/T,g0=Math.log(pi),g0t=0,g0tt=0,gr=0,grp=0,grpp=0,grt=0,grtt=0,grpt=0,b=t-0.5;
 C.r20.forEach(function(x){var J=x[0],n=x[1];g0+=n*Math.pow(t,J);g0t+=n*J*Math.pow(t,J-1);g0tt+=n*J*(J-1)*Math.pow(t,J-2)});
 C.r2.forEach(function(x){var I=x[0],J=x[1],n=x[2];gr+=n*Math.pow(pi,I)*Math.pow(b,J);grp+=n*I*Math.pow(pi,I-1)*Math.pow(b,J);grpp+=n*I*(I-1)*Math.pow(pi,I-2)*Math.pow(b,J);grt+=n*Math.pow(pi,I)*J*Math.pow(b,J-1);grtt+=n*Math.pow(pi,I)*J*(J-1)*Math.pow(b,J-2);grpt+=n*I*Math.pow(pi,I-1)*J*Math.pow(b,J-1)});
 var gp=1/pi+grp;return {v:R*T/p*pi*gp/1000,h:R*T*t*(g0t+grt),u:R*T*(t*(g0t+grt)-pi*gp),s:R*(t*(g0t+grt)-g0-gr),cp:-R*t*t*(g0tt+grtt),
 w:Math.sqrt(1000*R*T*(1+2*pi*grp+pi*pi*grp*grp)/((1-pi*pi*grpp)+Math.pow(1+pi*grp-t*pi*grpt,2)/(t*t*(g0tt+grtt))))}}
function ps(T){var n=C.n4,th=T+n[9]/(T-n[10]),A=th*th+n[1]*th+n[2],B=n[3]*th*th+n[4]*th+n[5],Cc=n[6]*th*th+n[7]*th+n[8];return Math.pow(2*Cc/(-B+Math.sqrt(B*B-4*A*Cc)),4)}
function ts(p){var n=C.n4,b=Math.pow(p,0.25),E=b*b+n[3]*b+n[6],F=n[1]*b*b+n[4]*b+n[7],G=n[2]*b*b+n[5]*b+n[8],D=2*G/(-F-Math.sqrt(F*F-4*E*G));return (n[10]+D-Math.sqrt(Math.pow(n[10]+D,2)-4*(n[9]+n[10]*D)))/2}
function pb23(T){var n=C.b23;return n[1]+n[2]*T+n[3]*T*T}
var PMIN=ps(273.15),PC=ps(623.15);
function f(x,d){return (x<0?'−':'')+Math.abs(x).toFixed(d)}
function o(lab,id,val,main){return '<div class="ibuc-o'+(main?' main':'')+'"><span>'+lab+'</span><b id="'+id+'">'+val+'</b></div>'}
function warn(t){$('st-w').textContent=t;$('st-w').style.display='';$('st-out').innerHTML='';$('st-steps').innerHTML=''}
var hiT=null;
function calc(){var m=$('st-m').value,u=+$('st-u').value,uN=$('st-u').options[$('st-u').selectedIndex].text,tc=+$('st-t').value,pin=+$('st-p').value,p=pin*u,T=tc+273.15,st=[];$('st-w').style.display='none';
 $('st-tw').style.display=m==='p'?'none':'';$('st-pw').style.display=m==='t'?'none':'';
 if(m==='p'||m==='t'){
  if(m==='p'){if(!(p>=PMIN&&p<=PC)){warn('For saturated steam enter a pressure between '+f(PMIN/u,u<0.01?3:5)+' and '+f(PC/u,u<0.01?1:3)+' '+uN+' (0.01 to 350 °C). Above that you are in IF97 region 3, which this page does not cover.');return}
   T=ts(p);st.push('Region 4 backward equation: saturation temperature at '+pin+' '+uN+' ('+f(p,5)+' MPa) is '+f(T-273.15,2)+' °C')}
  else{if(!(tc>=0.01&&tc<=350)){warn('For saturated steam enter a temperature from 0.01 to 350 °C.');return}
   p=ps(T);st.push('Region 4 equation: saturation pressure at '+tc+' °C is '+f(p,5)+' MPa = '+f(p*10,4)+' bar (a)')}
  var L=r1(T,p),V=r2(T,p);hiT=T-273.15;
  st.push('Saturated water (f) from the region 1 equation at T and p: hf = '+f(L.h,1)+' kJ/kg, sf = '+f(L.s,4)+' kJ/kg K');
  st.push('Saturated steam (g) from the region 2 equation at T and p: hg = '+f(V.h,1)+' kJ/kg, sg = '+f(V.s,4)+' kJ/kg K');
  st.push('Latent heat hfg = hg − hf = '+f(V.h,1)+' − '+f(L.h,1)+' = '+f(V.h-L.h,1)+' kJ/kg');
  $('st-out').innerHTML=o('Saturation temperature','st-ts',f(T-273.15,2)+' °C',1)+o('Saturation pressure','st-ps',f(p*10,4)+' bar (a), '+f(p,5)+' MPa',1)+o('Enthalpy of steam hg','st-hg',f(V.h,1)+' kJ/kg',1)+o('Enthalpy of water hf','st-hf',f(L.h,1)+' kJ/kg')+o('Latent heat hfg','st-hfg',f(V.h-L.h,1)+' kJ/kg')+o('Specific volume of steam vg','st-vg',(V.v<1?f(V.v,5):f(V.v,4))+' m³/kg')+o('Specific volume of water vf','st-vf',f(L.v,6)+' m³/kg')+o('Steam density','st-rg',f(1/V.v,4)+' kg/m³')+o('Entropy sf / sg','st-s',f(L.s,4)+' / '+f(V.s,4)+' kJ/kg K')+o('Internal energy uf / ug','st-uu',f(L.u,1)+' / '+f(V.u,1)+' kJ/kg')}
 else{if(!(tc>=0&&tc<=800)){warn('Enter a temperature from 0 to 800 °C.');return}if(!(p>0&&p<=100)){warn('Enter an absolute pressure above 0 and up to 100 MPa (1000 bar).');return}
  var reg,X;hiT=tc;
  if(T<=623.15){var pp=ps(T);if(p>=pp){reg=1;st.push('At '+tc+' °C the saturation pressure is '+f(pp,5)+' MPa. Your pressure '+f(p,5)+' MPa is higher, so the water is compressed liquid (region 1)')}else{reg=2;st.push('At '+tc+' °C the saturation pressure is '+f(pp,5)+' MPa. Your pressure '+f(p,5)+' MPa is lower, so this is superheated steam (region 2), '+f(tc-(ts(p)-273.15),1)+' °C of superheat')}}
  else{var pb=pb23(T);if(T<=863.15&&p>pb){warn('At '+tc+' °C and '+f(p,3)+' MPa you are in IF97 region 3 (near critical, dense fluid), which this page does not cover. Region 2 ends at '+f(pb,3)+' MPa for this temperature.');return}
   reg=2;st.push('Above 350 °C and below the region 2 and 3 boundary ('+(T<=863.15?f(pb,3)+' MPa':'100 MPa')+'), so this is steam in region 2'+(p<=PC?', '+f(tc-(ts(p)-273.15),1)+' °C of superheat':''))}
  X=reg===1?r1(T,p):r2(T,p);st.push('Region '+reg+' Gibbs free energy equation and its derivatives give h = '+f(X.h,1)+' kJ/kg, s = '+f(X.s,4)+' kJ/kg K, v = '+f(X.v,6)+' m³/kg');
  st.push('Internal energy u = h − p × v = '+f(X.h,1)+' − '+f(p*1000,1)+' × '+f(X.v,6)+' = '+f(X.u,1)+' kJ/kg');
  $('st-out').innerHTML=o('State','st-reg','<span class="st-reg">'+(reg===1?'Compressed water (region 1)':'Superheated steam (region 2)')+'</span>',1)+o('Enthalpy h','st-h',f(X.h,1)+' kJ/kg',1)+o('Entropy s','st-s',f(X.s,4)+' kJ/kg K',1)+o('Specific volume v','st-v',(X.v<0.01?f(X.v,6):f(X.v,5))+' m³/kg')+o('Density','st-rho',(1/X.v<10?f(1/X.v,4):f(1/X.v,2))+' kg/m³')+o('Internal energy u','st-u2',f(X.u,1)+' kJ/kg')+o('Specific heat cp','st-cp',f(X.cp,3)+' kJ/kg K')+o('Speed of sound','st-w2',f(X.w,1)+' m/s')}
 $('st-steps').innerHTML=st.map(function(x){return '<li>'+x+'</li>'}).join('');table()}
var ROWS=[0.01];for(var k=5;k<=350;k+=5)ROWS.push(k);
var TAB=ROWS.map(function(t){var T=t+273.15,p=ps(T),L=r1(T,p),V=r2(T,p);return [t,p*10,L.v,V.v,L.h,V.h-L.h,V.h,L.s,V.s]});
function table(){var q=($('st-q').value||'').trim(),h='<thead><tr><th>T (°C)</th><th>p (bar a)</th><th>vf</th><th>vg</th><th>hf</th><th>hfg</th><th>hg</th><th>sf</th><th>sg</th></tr></thead><tbody>',best=-1,bd=1e9;
 TAB.forEach(function(r,i){if(hiT!==null&&Math.abs(r[0]-hiT)<bd){bd=Math.abs(r[0]-hiT);best=i}});
 TAB.forEach(function(r,i){if(q&&String(r[0]).indexOf(q)!==0)return;h+='<tr'+(i===best?' class="pk"':'')+'><td>'+r[0]+'</td><td>'+f(r[1],r[1]<1?5:3)+'</td><td>'+f(r[2],6)+'</td><td>'+f(r[3],r[3]<1?5:3)+'</td><td>'+f(r[4],1)+'</td><td>'+f(r[5],1)+'</td><td>'+f(r[6],1)+'</td><td>'+f(r[7],4)+'</td><td>'+f(r[8],4)+'</td></tr>'});
 $('st-tab').innerHTML=h+'</tbody>'}
var EXS={p:['p',10,0,'0.1'],t:['t',0,100,'0.1'],s:['tp',10,400,'0.1'],c:['tp',50,50,'0.1']};
Array.prototype.forEach.call(document.querySelectorAll('[data-ex]'),function(b){b.addEventListener('click',function(){var e=EXS[b.getAttribute('data-ex')];$('st-m').value=e[0];$('st-u').value=e[3];if(e[1])$('st-p').value=e[1];if(e[0]!=='p')$('st-t').value=e[2];calc()})});
['st-m','st-t','st-p','st-u'].forEach(function(i){$(i).addEventListener('input',calc);$(i).addEventListener('change',calc)});$('st-q').addEventListener('input',table);calc();})();''')
