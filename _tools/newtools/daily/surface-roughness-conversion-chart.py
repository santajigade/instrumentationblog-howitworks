from tools_logic import CSS
import json
# ISO 1302 N grades, Ra in µm and nominal µin: Keyence "Surface finish symbols and chart" and Werk24 "N grades" (identical).
N=[(1,0.025,1),(2,0.05,2),(3,0.1,4),(4,0.2,8),(5,0.4,16),(6,0.8,32),(7,1.6,63),(8,3.2,125),(9,6.3,250),(10,12.5,500),(11,25,1000),(12,50,2000)]
# Typical processes by N grade range: Werk24 rules of thumb
P=[(10,12,'as cast or flame cut'),(7,9,'general turning and milling'),(6,7,'finish machining, fine boring'),(5,6,'grinding'),(1,4,'honing, lapping, polishing')]
K=39.37   # µin per µm (Keyence)
RQ=1.11   # Rq (RMS) about 1.11 x Ra for a sinusoidal profile (Keyence)
for n,um,ui in N: assert abs(um*K-ui)/ui<0.02,(n,um*K,ui)   # nominal µin within 2 %
def grade(um):
    for n,g,ui in N:
        if g>=um-1e-9: return n
    return None
def procs(n): return [t for a,b,t in P if a<=n<=b]
# correctness gate
assert round(125/K,3)==3.175 and grade(125/K)==8 and procs(8)==['general turning and milling']
assert round(1.6*K,1)==63.0 and grade(1.6)==7
assert grade(0.5)==6 and round(0.5*K,1)==19.7
assert grade(50)==12 and grade(60) is None and grade(0.02)==1
assert round(125/K*RQ,2)==3.52
ROWS=''.join(f'<tr data-n="{n}"><td><b>N{n}</b></td><td>{um:g}</td><td>{ui:,}</td><td>{", ".join(procs(n))}</td></tr>' for n,um,ui in reversed(N))
DATA=json.dumps(dict(N=N,P=P))
B='https://www.instrumentationblog.in/tools/mechanical-charts/'
T=dict(sec='mechanical-charts',slug='surface-roughness-conversion-chart',short='Ra in µm and µin, ISO N grades and typical processes',
 title='Surface Roughness Conversion Chart: Ra µm, µin and N Grades',
 desc='Free surface roughness conversion chart: convert Ra between micrometre and microinch, find the ISO 1302 N grade, approximate RMS and typical process.',
 h1='Surface Roughness Conversion Chart (Ra, N Grade)',
 intro='Enter a surface roughness as Ra in micrometres, Ra in microinches or an ISO N grade. The tool converts it, finds the N grade the surface meets, estimates the RMS value and names the usual machining process. The matching row of the N grade chart is highlighted below.',
 pills=['Ra µm and µin','ISO 1302 N1 to N12','Approximate RMS (Rq)','Typical processes'],
 test="document.getElementById('sr-um').textContent==='3.175' && document.getElementById('sr-n').textContent==='N8' && document.getElementById('sr-rq').textContent==='3.52 µm' && document.querySelector('#sr-tab tr.sr-pk td').textContent==='N8'",
 css=CSS+'''
.ibuc .sr-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:12px}
.ibuc #sr-tab tr.sr-pk td{background:#d2efdc;font-weight:700}
.ibuc #sr-tab td:nth-child(-n+3),.ibuc #sr-tab th{white-space:nowrap}
.ibuc #sr-tab{min-width:560px}''',
 tool='''<div class="tl-ex">Examples: <button type="button" data-u="ui" data-v="125">125 µin</button><button type="button" data-u="um" data-v="1.6">1.6 µm</button><button type="button" data-u="um" data-v="0.5">0.5 µm</button><button type="button" data-u="n" data-v="6">N6</button><button type="button" data-u="ui" data-v="32">32 µin</button></div>
<div class="sr-g"><div class="ibuc-field"><label for="sr-u">Input is</label><select id="sr-u"><option value="um">Ra in micrometres (µm)</option><option value="ui" selected>Ra in microinches (µin)</option><option value="n">ISO N grade (1 to 12)</option></select></div>
<div class="ibuc-field"><label for="sr-v">Value</label><input type="number" id="sr-v" value="125" step="any" min="0"></div></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Ra (µm)</span><b id="sr-um"></b></div><div class="ibuc-o main"><span>Ra (µin)</span><b id="sr-ui"></b></div><div class="ibuc-o main"><span>N grade met</span><b id="sr-n"></b></div><div class="ibuc-o"><span>Approx RMS (Rq)</span><b id="sr-rq"></b></div><div class="ibuc-o"><span>Typical process</span><b id="sr-p"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="sr-steps"></ol></div>
<h3 style="margin-top:18px">N grade chart (ISO 1302)</h3>
<div class="ibuc-tw"><table class="ibuc-t" id="sr-tab"><thead><tr><th>N grade</th><th>Ra (µm)</th><th>Ra (µin)</th><th>Typical process</th></tr></thead><tbody>'''+ROWS+'''</tbody></table></div>
<p class="tl-small">N grades and Ra values from Keyence and Werk24 (ISO 1302). Microinch values in the chart are the rounded figures used on drawings. Process ranges are rules of thumb from Werk24, not a standard.</p>''',
 how='''<h2>How Surface Roughness Is Converted</h2>
<p>Ra is the arithmetic average of the profile heights measured along a surface, and it is the roughness value most drawings give. Metric drawings state Ra in micrometres (µm), while American drawings often state it in microinches (µin). Older ISO drawings and many shop charts use N grades instead, a number from N1 (finest) to N12 (roughest).</p>
<p>Converting units is a fixed factor: 1 µm is 39.37 µin. Each N grade is a step in the preferred Ra series, and each grade is about double the one below it.</p>
<div class="ibuc-fbox">Ra (µin) = Ra (µm) x 39.37<br>Ra (µm) = Ra (µin) / 39.37<br>Rq (RMS) &asymp; 1.11 x Ra (sinusoidal profile)</div>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>N grade</th><th>Ra (µm)</th><th>Ra (µin)</th></tr></thead><tbody>
<tr><td>N5</td><td>0.4</td><td>16</td></tr><tr><td>N6</td><td>0.8</td><td>32</td></tr><tr><td>N7</td><td>1.6</td><td>63</td></tr><tr><td>N8</td><td>3.2</td><td>125</td></tr><tr><td>N9</td><td>6.3</td><td>250</td></tr>
</tbody></table></div>
<p>The N grade shown by the tool is the finest grade whose Ra value is not smaller than your value. A surface of Ra 0.5 µm is rougher than N5 (0.4 µm) but meets N6 (0.8 µm), so the tool shows N6.</p>
<h3>Worked example</h3>
<p>A US drawing of a valve part calls for 125 µin Ra. In micrometres that is 125 / 39.37 = 3.175 µm. The finest grade at or above 3.175 µm is N8 (3.2 µm), so the surface meets N8, which is usual for general turning and milling. The RMS value is about 1.11 x 3.175 = 3.52 µm. This is the default result of the tool above.</p>
<div class="ibuc-key"><b>Key insight:</b> the chart uses rounded microinch values, so 1.6 µm is written as 63 µin (the exact figure is 62.99) and 3.2 µm as 125 µin (exact 126). Use the exact converted value when you check a measurement against a limit, and the rounded value only for the drawing callout.</div>
<h3>Ra is not Rz</h3>
<p>Rz is the average peak to valley height and is always larger than Ra. There is no exact ratio between them, because it depends on the shape of the profile, and different published charts give different factors. If a drawing specifies Rz, measure Rz rather than converting from Ra. The same is true of RMS: the 1.11 factor holds only for a regular, sine like profile.</p>
<h3>Typical processes</h3>
<p>As a rule of thumb from Werk24, as cast or flame cut surfaces fall in N10 to N12, general turning and milling in N7 to N9, finish machining and fine boring in N6 to N7, grinding in N5 to N6, and honing, lapping and polishing at N4 or finer. Actual results depend on the tool, feed and material.</p>
<p>For other shop conversions see the <a href="'''+B+'''hardness-conversion-chart/">hardness conversion chart</a> and the <a href="'''+B+'''iso-tolerance-fits-calculator/">ISO tolerance and fits calculator</a>. Sealing surfaces for O Rings are covered in the <a href="'''+B+'''o-ring-size-chart/">O Ring size chart</a>.</p>''',
 faq=[('How do I convert Ra from µm to µin?','Multiply by 39.37. For example 0.8 µm Ra is about 31.5 µin, written as 32 µin on charts.'),
      ('What is N8 surface finish?','N8 is Ra 3.2 µm, or 125 µin. It is a common finish for general turned and milled surfaces.'),
      ('What Ra is N6?','N6 is Ra 0.8 µm, which is 32 µin on most charts.'),
      ('What is the difference between Ra and RMS?','Ra is the arithmetic average of the profile heights; RMS (Rq) is the root mean square. For a sine shaped profile RMS is about 1.11 times Ra.'),
      ('Which standard defines N grades?','N grades come from ISO 1302, which sets N1 as Ra 0.025 µm up to N12 as Ra 50 µm.')],
 ymal=('flush-connections-in-sanitary-measurement','4 Reasons Why Flush Connections Are Critical in Sanitary Pressure Measurement Systems'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},D='''+DATA+r''',N=D.N,P=D.P,K=39.37,RQ=1.11;
function f3(x){return String(+x.toPrecision(3))}
function fm(x){var d=x<0.1?4:(x<10?3:(x<100?2:1));return String(+x.toFixed(d))}
function procs(n){return P.filter(function(p){return p[0]<=n&&n<=p[1]}).map(function(p){return p[2]}).join(', ')}
function run(){var u=$('sr-u').value,v=+$('sr-v').value,st=[],um=null,g=null;
 if($('sr-v').value===''||!isFinite(v)||v<=0){st.push('Enter a value above zero')}
 else if(u==='n'){if(v%1!==0||v<1||v>12)st.push('N grades run from 1 to 12 in whole numbers');else{var r=N[v-1];um=r[1];g=v;st.push('N'+v+' is Ra '+r[1]+' µm ('+r[2]+' µin on charts) per ISO 1302')}}
 else{um=u==='um'?v:v/K;if(u==='ui')st.push('Ra (µm) = '+v+' / 39.37 = '+fm(um)+' µm');else st.push('Ra (µin) = '+v+' x 39.37 = '+fm(v*K)+' µin');
  for(var i=0;i<N.length;i++)if(N[i][1]>=um-1e-9){g=N[i][0];break}
  if(g!==null)st.push('The finest N grade with Ra at or above '+fm(um)+' µm is N'+g+' ('+N[g-1][1]+' µm), so the surface meets N'+g);
  else st.push(fm(um)+' µm is rougher than N12 (50 µm), outside the N grade range')}
 var pk=null;
 if(um===null){['sr-um','sr-ui','sr-n','sr-rq','sr-p'].forEach(function(i){$(i).textContent='n/a'})}
 else{$('sr-um').textContent=fm(um);$('sr-ui').textContent=fm(um*K);$('sr-n').textContent=g===null?'coarser than N12':'N'+g;
  $('sr-rq').textContent=f3(um*RQ)+' µm';st.push('Rq (RMS) is about 1.11 x '+fm(um)+' = '+f3(um*RQ)+' µm, valid for a sine like profile');
  $('sr-p').textContent=g===null?'rough cast or cut':procs(g);if(g!==null){st.push('Typical process for N'+g+': '+procs(g));pk=g}}
 $('sr-steps').innerHTML=st.map(function(x){return '<li>'+x+'</li>'}).join('');
 [].forEach.call($('sr-tab').tBodies[0].rows,function(tr){tr.className=(+tr.getAttribute('data-n')===pk)?'sr-pk':''})}
$('sr-u').addEventListener('change',run);$('sr-v').addEventListener('input',run);
[].forEach.call(document.querySelectorAll('#tl-app .tl-ex button'),function(b){b.addEventListener('click',function(){$('sr-u').value=b.getAttribute('data-u');$('sr-v').value=b.getAttribute('data-v');run()})});
run();})();''')
