from tools_logic import CSS
import json
# ASME B1.5 General Purpose Acme threads, preferred sizes and TPI.
# Sources opened 2026-12-29: torqbolt.com "unified acme threads dimensions specifications" (ASME B1.5-1997 table:
# TPI, P, h = P/2, t = P/2, F = 0.3707P, D2 = D - P/2, D1 = D - P) and Bornemann "ACME Thread Table, ANSI / ASME B1.5"
# (d, d2, pitch, d1 for the same 23 sizes, identical values). amesweb.info states 29 deg, h = P/2, D2 = D - 0.5P, D1 = D - P.
S=[('1/4',0.25,16),('5/16',0.3125,14),('3/8',0.375,12),('7/16',0.4375,12),('1/2',0.5,10),('5/8',0.625,8),('3/4',0.75,6),
('7/8',0.875,6),('1',1.0,5),('1 1/8',1.125,5),('1 1/4',1.25,5),('1 3/8',1.375,4),('1 1/2',1.5,4),('1 3/4',1.75,4),('2',2.0,4),
('2 1/4',2.25,3),('2 1/2',2.5,3),('2 3/4',2.75,3),('3',3.0,2),('3 1/2',3.5,2),('4',4.0,2),('4 1/2',4.5,2),('5',5.0,2)]
# published basic pitch and minor diameters (torqbolt and Bornemann tables, 4 decimals)
PUB={'1/4':(0.2188,0.1875),'5/16':(0.2768,0.2411),'3/8':(0.3333,0.2917),'7/16':(0.3958,0.3542),'1/2':(0.45,0.4),'5/8':(0.5625,0.5),
'3/4':(0.6667,0.5833),'7/8':(0.7917,0.7083),'1':(0.9,0.8),'1 1/8':(1.025,0.925),'1 1/4':(1.15,1.05),'1 3/8':(1.25,1.125),
'1 1/2':(1.375,1.25),'1 3/4':(1.625,1.5),'2':(1.875,1.75),'2 1/4':(2.0833,1.9167),'2 1/2':(2.3333,2.1667),'2 3/4':(2.5833,2.4167),
'3':(2.75,2.5),'3 1/2':(3.25,3.0),'4':(3.75,3.5),'4 1/2':(4.25,4.0),'5':(4.75,4.5)}
for n,d,t in S:
    p=1/t; a,b=PUB[n]
    assert abs(round(d-p/2,4)-a)<1e-9 and abs(round(d-p,4)-b)<1e-9,(n,d-p/2,d-p)
assert round(0.3707*0.0625,4)==0.0232  # published F for 1/4 in 16
assert len(S)==23
D=json.dumps(S)

T=dict(sec='thread-charts',slug='acme-thread-chart',short='ASME B1.5 general purpose sizes, TPI and basic diameters',
 title='ACME Thread Chart: ASME B1.5 Sizes, TPI and Pitch Diameter',
 desc='Free ACME thread chart: all 23 ASME B1.5 general purpose sizes with TPI, pitch, basic pitch and minor diameter, thread height, flat and lead, in inch and mm.',
 h1='ACME Thread Chart',
 intro='Pick a general purpose Acme size to see its threads per inch, pitch, basic major, pitch and minor diameters, thread height, crest flat and lead, in inches and millimetres. The searchable ACME thread chart below lists every preferred ASME B1.5 size from 1/4 to 5 inch.',
 pills=['23 ASME B1.5 sizes','Pitch and minor diameter','Inch and mm','Lead for multi start'],
 test="document.getElementById('ac-pd').textContent==='0.9000 in' && document.getElementById('ac-md').textContent==='0.8000 in' && document.getElementById('ac-f').textContent==='0.0741 in' && document.querySelector('#ac-tab tr.pk td').textContent==='1'",
 css=CSS+'''
.ibuc .ac-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:12px}
.ibuc #ac-tab tr.pk td{background:#d2efdc;font-weight:700}
.ibuc #ac-tab td,.ibuc #ac-tab th{white-space:nowrap;text-align:center}
.ibuc #ac-tab tr{cursor:pointer}
.ibuc .ac-o small{display:block;font-weight:400;color:#555;font-size:13px}''',
 tool='''<div class="ac-g"><div class="ibuc-field"><label for="ac-s">Nominal size (inch)</label><select id="ac-s"></select></div>
<div class="ibuc-field"><label for="ac-n">Number of starts</label><select id="ac-n"><option value="1" selected>1 (single start)</option><option value="2">2</option><option value="3">3</option><option value="4">4</option></select></div></div>
<div class="tl-row" style="margin-top:10px"><span class="tl-small">Examples:</span><button type="button" class="tl-btn" data-s="1">1 in</button><button type="button" class="tl-btn" data-s="1/2">1/2 in</button><button type="button" class="tl-btn" data-s="3/4">3/4 in</button><button type="button" class="tl-btn" data-s="2">2 in</button><button type="button" class="tl-btn" data-s="3">3 in</button></div>
<div class="ibuc-out ac-o"><div class="ibuc-o main"><span>Threads per inch</span><b id="ac-tpi"></b></div><div class="ibuc-o"><span>Pitch P</span><b id="ac-p"></b><small id="ac-pm"></small></div><div class="ibuc-o"><span>Major diameter D</span><b id="ac-d"></b><small id="ac-dm"></small></div><div class="ibuc-o main"><span>Basic pitch diameter</span><b id="ac-pd"></b><small id="ac-pdm"></small></div><div class="ibuc-o main"><span>Basic minor diameter</span><b id="ac-md"></b><small id="ac-mdm"></small></div><div class="ibuc-o"><span>Thread height h</span><b id="ac-h"></b><small id="ac-hm"></small></div><div class="ibuc-o"><span>Basic flat F</span><b id="ac-f"></b><small id="ac-fm"></small></div><div class="ibuc-o"><span>Lead per turn</span><b id="ac-l"></b><small id="ac-lm"></small></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="ac-steps"></ol></div>
<div class="ibuc-field"><label for="ac-q">Search the chart (size, TPI or diameter)</label><input type="text" id="ac-q" placeholder="for example 1 1/2 or 4" autocomplete="off"></div>
<div class="ibuc-tw"><table class="ibuc-t" id="ac-tab"><thead><tr><th>Size (in)</th><th>TPI</th><th>Pitch (in)</th><th>Major D (in)</th><th>Pitch dia (in)</th><th>Minor dia (in)</th><th>Height h (in)</th><th>Flat F (in)</th><th>Major (mm)</th><th>Pitch dia (mm)</th><th>Minor (mm)</th></tr></thead><tbody></tbody></table></div>
<p class="tl-small">Basic dimensions of ASME B1.5 general purpose Acme threads. Click a row to load it. Class 2G, 3G and 4G limits add tolerances and allowances to these basic values.</p>''',
 how='''<h2>How to Read an ACME Thread Chart</h2>
<p>An Acme thread is a trapezoidal power transmission thread with a 29 degree included angle. Its wide flat crests and roots make it stronger and easier to cut than a square thread, which is why Acme threads are used on lead screws, vices, jacks, clamps and rising valve stems. In North America the dimensions are set by ASME B1.5, Acme Screw Threads.</p>
<p>A size is called out by nominal major diameter, threads per inch and class, for example 1 in 5 ACME 2G. ASME B1.5 gives three general purpose classes of fit, 2G, 3G and 4G, and 2G is the preferred choice; 4G has the least backlash. The ACME thread chart in the tool gives the basic dimensions of the 23 preferred general purpose sizes, from which the class tolerances are applied.</p>
<div class="ibuc-fbox">P = 1 &divide; TPI<br>Thread height h = P &divide; 2<br>Basic pitch diameter = D &minus; P &divide; 2<br>Basic minor diameter = D &minus; P<br>Basic flat F = 0.3707 &times; P<br>Thread thickness at pitch line t = P &divide; 2<br>Lead = number of starts &times; P</div>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Size</th><th>TPI</th><th>Pitch dia (in)</th><th>Minor dia (in)</th></tr></thead><tbody>
<tr><td>1/2 in</td><td>10</td><td>0.4500</td><td>0.4000</td></tr>
<tr><td>3/4 in</td><td>6</td><td>0.6667</td><td>0.5833</td></tr>
<tr><td>1 in</td><td>5</td><td>0.9000</td><td>0.8000</td></tr>
<tr><td>1 1/2 in</td><td>4</td><td>1.3750</td><td>1.2500</td></tr>
<tr><td>2 in</td><td>4</td><td>1.8750</td><td>1.7500</td></tr>
<tr><td>3 in</td><td>2</td><td>2.7500</td><td>2.5000</td></tr>
</tbody></table></div>
<h3>Worked example</h3>
<p>A 1 in general purpose Acme screw has 5 TPI, so the pitch is 1 &divide; 5 = 0.2000 in (5.080 mm). The thread height is 0.2 &divide; 2 = 0.1000 in. The basic pitch diameter is 1 &minus; 0.1 = 0.9000 in (22.860 mm) and the basic minor diameter is 1 &minus; 0.2 = 0.8000 in (20.320 mm). The basic flat is 0.3707 &times; 0.2 = 0.0741 in. A single start screw advances 0.2000 in per turn; a 2 start version of the same size advances 0.4000 in. The tool opens with this size.</p>
<div class="ibuc-key"><b>Key insight:</b> the chart values are basic dimensions. A real 2G nut and screw are made with an allowance on the pitch diameter and a clearance at the major and minor diameters, so do not use the basic minor diameter as a finished tap drill or bore size. Use the class limit tables of ASME B1.5 for machining.</div>
<h3>Acme compared with other threads</h3>
<p>Unified screw threads use a 60 degree form and a much finer pitch, so an Acme screw of the same diameter has far fewer threads per inch: a 1/2 in Acme has 10 TPI where 1/2 in UNC has 13. Centralizing Acme threads are a separate ASME B1.5 series with their own limits, so check the class on the drawing before using this chart.</p>
<p>To convert the TPI values to metric pitch use the <a href="https://www.instrumentationblog.in/tools/thread-charts/tpi-to-pitch-converter/">TPI to pitch converter</a>. For fastener threads see the <a href="https://www.instrumentationblog.in/tools/thread-charts/unc-unf-thread-chart/">UNC and UNF thread chart</a>, and to identify an unknown thread from a measured diameter and pitch use the <a href="https://www.instrumentationblog.in/tools/thread-charts/thread-identifier/">thread identifier</a>.</p>''',
 faq=[('What is the angle of an Acme thread?','29 degrees included angle, measured in an axial plane, as set by ASME B1.5.'),
      ('How many threads per inch is a 1 inch Acme thread?','A 1 in general purpose Acme thread has 5 TPI, a 0.2 in pitch, a 0.9 in basic pitch diameter and a 0.8 in basic minor diameter.'),
      ('How do you calculate Acme thread pitch diameter?','Basic pitch diameter = major diameter minus half the pitch. For 1/2 in 10 TPI: 0.5 minus 0.05 = 0.45 in.'),
      ('What is the thread height of an Acme thread?','The basic thread height is half the pitch. For a 5 TPI thread the pitch is 0.2 in, so the height is 0.1 in.'),
      ('What is the difference between pitch and lead on an Acme screw?','Pitch is the distance between adjacent threads. Lead is how far the nut moves in one turn, equal to the number of starts times the pitch.')],
 ymal=('valve-actuator-types-applications','11 Valve Actuator Types: Working Principles and Industrial Applications'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},S='''+D+''';
function f(x,n){return (+x+1e-9).toFixed(n)}
var sel=$('ac-s');sel.innerHTML=S.map(function(s){return '<option value="'+s[0]+'"'+(s[0]==='1'?' selected':'')+'>'+s[0]+' in, '+s[2]+' TPI</option>'}).join('');
$('ac-tab').querySelector('tbody').innerHTML=S.map(function(s){var d=s[1],p=1/s[2];
 return '<tr data-s="'+s[0]+'" data-q="'+(s[0]+' '+s[2]+' '+f(d,4)+' '+f(d-p/2,4)+' '+f(d-p,4)).toLowerCase()+'"><td>'+s[0]+'</td><td>'+s[2]+'</td><td>'+f(p,4)+'</td><td>'+f(d,4)+'</td><td>'+f(d-p/2,4)+'</td><td>'+f(d-p,4)+'</td><td>'+f(p/2,4)+'</td><td>'+f(0.3707*p,4)+'</td><td>'+f(d*25.4,3)+'</td><td>'+f((d-p/2)*25.4,3)+'</td><td>'+f((d-p)*25.4,3)+'</td></tr>'}).join('');
function get(n){for(var i=0;i<S.length;i++)if(S[i][0]===n)return S[i];return S[8]}
function put(id,v){$(id).textContent=f(v,4)+' in';$(id+'m').textContent=f(v*25.4,3)+' mm'}
function calc(){var s=get(sel.value),d=s[1],t=s[2],p=1/t,n=+$('ac-n').value,st=[];
 $('ac-tpi').textContent=t+' TPI';$('ac-p').textContent=f(p,4)+' in';$('ac-pm').textContent=f(p*25.4,3)+' mm';
 put('ac-d',d);put('ac-pd',d-p/2);put('ac-md',d-p);put('ac-h',p/2);put('ac-f',0.3707*p);put('ac-l',n*p);
 st.push('ASME B1.5 general purpose: '+s[0]+' in nominal size has '+t+' threads per inch');
 st.push('Pitch P = 1 / '+t+' = '+f(p,4)+' in = '+f(p*25.4,3)+' mm');
 st.push('Thread height h = P / 2 = '+f(p/2,4)+' in');
 st.push('Basic pitch diameter = '+f(d,4)+' minus '+f(p/2,4)+' = '+f(d-p/2,4)+' in');
 st.push('Basic minor diameter = '+f(d,4)+' minus '+f(p,4)+' = '+f(d-p,4)+' in');
 st.push('Basic flat F = 0.3707 &times; '+f(p,4)+' = '+f(0.3707*p,4)+' in');
 st.push('Lead = '+n+' start'+(n>1?'s':'')+' &times; '+f(p,4)+' = '+f(n*p,4)+' in per turn');
 $('ac-steps').innerHTML=st.map(function(x){return '<li>'+x+'</li>'}).join('');
 Array.prototype.forEach.call(document.querySelectorAll('#ac-tab tbody tr'),function(r){r.classList.toggle('pk',r.getAttribute('data-s')===s[0])})}
sel.addEventListener('change',calc);$('ac-n').addEventListener('change',calc);
Array.prototype.forEach.call(document.querySelectorAll('.tl-btn[data-s]'),function(b){b.addEventListener('click',function(){sel.value=b.getAttribute('data-s');calc()})});
Array.prototype.forEach.call(document.querySelectorAll('#ac-tab tbody tr'),function(r){r.addEventListener('click',function(){sel.value=r.getAttribute('data-s');calc()})});
$('ac-q').addEventListener('input',function(){var q=this.value.trim().toLowerCase();Array.prototype.forEach.call(document.querySelectorAll('#ac-tab tbody tr'),function(r){r.style.display=(!q||r.getAttribute('data-q').indexOf(q)>=0)?'':'none'})});
calc();})();''')
