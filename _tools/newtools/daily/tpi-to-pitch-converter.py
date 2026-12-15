from tools_logic import CSS
import json
# Pitch (mm) = 25.4 / TPI (gewinde-normen.de TPI table, zytrax threads page).
# ISO metric pitches: distinct coarse and fine pitches of the ISO 261 preferred sizes M1 to M64 (Wikipedia ISO metric screw thread table).
# UNC and UNF threads per inch: Engineering ToolBox "Unified Screw Threads UNC UNF" (ASME B1.1 sizes).
ISO=[0.2,0.25,0.3,0.35,0.4,0.45,0.5,0.6,0.7,0.75,0.8,1,1.25,1.5,1.75,2,2.5,3,3.5,4,4.5,5,5.5,6]
UNC=[('#1',64),('#2',56),('#3',48),('#4',40),('#5',40),('#6',32),('#8',32),('#10',24),('#12',24),('1/4',20),('5/16',18),('3/8',16),
('7/16',14),('1/2',13),('9/16',12),('5/8',11),('3/4',10),('7/8',9),('1',8),('1 1/8',7),('1 1/4',7),('1 3/8',6),('1 1/2',6)]
UNF=[('#0',80),('#1',72),('#2',64),('#3',56),('#4',48),('#5',44),('#6',40),('#8',36),('#10',32),('#12',28),('1/4',28),('5/16',24),
('3/8',24),('7/16',20),('1/2',20),('9/16',18),('5/8',18),('3/4',16),('7/8',14),('1',12),('1 1/8',12),('1 1/4',12),('1 3/8',12),('1 1/2',12)]
TPIS=sorted(set([t for _,t in UNC]+[t for _,t in UNF]))
def near(p): return min(ISO,key=lambda q:(abs(q-p),q))
# correctness gate: published values from the gewinde-normen table
for t,mm in [(20,1.270),(13,1.954),(8,3.175),(80,0.318),(32,0.794),(6,4.233)]:
    assert round(25.4/t,3)==mm,(t,25.4/t)
assert near(25.4/20)==1.25 and near(25.4/16)==1.5 and near(25.4/40)==0.6
D=json.dumps(dict(iso=ISO,unc=UNC,unf=UNF,tpis=TPIS))

T=dict(sec='thread-charts',slug='tpi-to-pitch-converter',short='Threads per inch to mm pitch, nearest metric pitch',
 title='TPI to Thread Pitch Converter: Threads per Inch to mm',
 desc='Free TPI to thread pitch converter: turn threads per inch into pitch in mm (and back), find the nearest ISO metric pitch and see which UNC or UNF sizes use it.',
 h1='TPI to Thread Pitch Converter',
 intro='Enter threads per inch (TPI) to get the thread pitch in mm and inches, the nearest ISO metric pitch with the mismatch, and the UNC and UNF sizes that use that TPI. Switch the mode to convert a metric pitch in mm back to TPI.',
 pills=['TPI to mm and mm to TPI','Nearest ISO metric pitch','UNC and UNF sizes','Mismatch over 10 threads'],
 test="document.getElementById('tp-mm').textContent==='1.270 mm' && document.getElementById('tp-iso').textContent==='1.25 mm' && document.getElementById('tp-d').textContent.indexOf('0.020 mm')===0 && document.getElementById('tp-u').textContent.indexOf('UNC 1/4')===0 && document.querySelector('#tp-tab tr.pk td').textContent==='20'",
 css=CSS+'''
.ibuc .tp-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:12px}
.ibuc #tp-tab tr.pk td{background:#d2efdc;font-weight:700}
.ibuc #tp-tab td,.ibuc #tp-tab th{white-space:nowrap;text-align:center}
.ibuc #tp-tab tr{cursor:pointer}''',
 tool='''<div class="tp-g"><div class="ibuc-field"><label for="tp-m">Convert</label><select id="tp-m"><option value="t" selected>TPI to pitch (mm)</option><option value="p">Pitch (mm) to TPI</option></select></div>
<div class="ibuc-field"><label for="tp-v" id="tp-vl">Threads per inch (TPI)</label><input type="number" id="tp-v" value="20" min="0.5" max="400" step="any"></div></div>
<div class="tl-ex">Examples: <button type="button" data-m="t" data-v="20">20 TPI</button><button type="button" data-m="t" data-v="13">13 TPI</button><button type="button" data-m="t" data-v="8">8 TPI</button><button type="button" data-m="t" data-v="32">32 TPI</button><button type="button" data-m="p" data-v="1.5">1.5 mm</button><button type="button" data-m="p" data-v="1.25">1.25 mm</button></div>
<div class="ibuc-out"><div class="ibuc-o main"><span id="tp-l1">Thread pitch</span><b id="tp-mm"></b></div><div class="ibuc-o"><span id="tp-l2">Pitch in inches</span><b id="tp-in"></b></div><div class="ibuc-o main"><span id="tp-l3">Nearest ISO metric pitch</span><b id="tp-iso"></b></div><div class="ibuc-o"><span>Difference per thread</span><b id="tp-d"></b></div><div class="ibuc-o"><span>Drift over 10 threads</span><b id="tp-10"></b></div><div class="ibuc-o"><span id="tp-l6">Inch sizes with this TPI</span><b id="tp-u"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="tp-steps"></ol></div>
<div class="ibuc-field"><label for="tp-q">Search the table (TPI, mm or size)</label><input type="text" id="tp-q" placeholder="for example 1/2 or 1.5" autocomplete="off"></div>
<div class="ibuc-tw"><table class="ibuc-t" id="tp-tab"><thead><tr><th>TPI</th><th>Pitch (mm)</th><th>Pitch (in)</th><th>Nearest ISO pitch</th><th>Difference</th><th>UNC sizes</th><th>UNF sizes</th></tr></thead><tbody></tbody></table></div>
<p class="tl-small">Click a row to load it. All TPI values used by UNC and UNF screw sizes #0 to 1 1/2 in are listed.</p>''',
 how='''<h2>How to Convert TPI to Thread Pitch</h2>
<p>Inch threads are described by threads per inch (TPI): how many thread crests you count along one inch of the screw. Metric threads are described by pitch: the distance in millimetres from one crest to the next. Because one inch is exactly 25.4 mm, the conversion is a single division.</p>
<div class="ibuc-fbox">Pitch (mm) = 25.4 &divide; TPI<br>TPI = 25.4 &divide; pitch (mm)<br>Pitch (in) = 1 &divide; TPI</div>
<p>The nearest metric pitch in this tool is picked from the pitches used by the ISO 261 preferred metric sizes M1 to M64, coarse and fine: 0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5, 0.6, 0.7, 0.75, 0.8, 1, 1.25, 1.5, 1.75, 2, 2.5, 3, 3.5, 4, 4.5, 5, 5.5 and 6 mm. The UNC and UNF sizes come from the ASME B1.1 unified thread tables.</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>TPI</th><th>Pitch (mm)</th><th>Nearest ISO pitch</th><th>Typical UNC size</th></tr></thead><tbody>
<tr><td>40</td><td>0.635</td><td>0.6</td><td>#4 and #5</td></tr>
<tr><td>20</td><td>1.270</td><td>1.25</td><td>1/4 in</td></tr>
<tr><td>16</td><td>1.588</td><td>1.5</td><td>3/8 in</td></tr>
<tr><td>13</td><td>1.954</td><td>2</td><td>1/2 in</td></tr>
<tr><td>10</td><td>2.540</td><td>2.5</td><td>3/4 in</td></tr>
<tr><td>8</td><td>3.175</td><td>3</td><td>1 in</td></tr>
</tbody></table></div>
<h3>Worked example</h3>
<p>A 1/4 in UNC bolt has 20 TPI. Pitch = 25.4 &divide; 20 = 1.270 mm (0.05000 in). The closest ISO metric pitch is 1.25 mm, so each thread is 0.020 mm longer than a 1.25 mm thread, a 1.6 % difference. Over 10 engaged threads the two forms drift 10 &times; 0.020 = 0.20 mm apart. That is why an M6 x 1.25 nut may start on a 1/4 in 20 bolt but bind after a few turns. The same 20 TPI is also used by the 7/16 in and 1/2 in UNF sizes.</p>
<div class="ibuc-key"><b>Key insight:</b> a close pitch is not a match. Even a 1 % pitch error adds up over the length of engagement, and inch and metric sizes also differ in diameter. Use the conversion to identify a thread, never to mix inch and metric parts.</div>
<h3>Going the other way</h3>
<p>To compare a metric screw with inch taps or gauges, switch the mode to pitch in mm. For example 1.5 mm gives 25.4 &divide; 1.5 = 16.93 TPI, closest to the 16 TPI used by 3/8 in UNC and 3/4 in UNF. A thread pitch gauge with both scales is the quickest check in the field.</p>
<p>For full dimensions of each thread family see the <a href="https://www.instrumentationblog.in/tools/thread-charts/unc-unf-thread-chart/">UNC and UNF thread chart</a> and the <a href="https://www.instrumentationblog.in/tools/thread-charts/metric-thread-chart/">metric thread chart</a>. To identify an unknown thread from its measured diameter and pitch, use the <a href="https://www.instrumentationblog.in/tools/thread-charts/thread-identifier/">thread identifier</a>, and for tap drills the <a href="https://www.instrumentationblog.in/tools/thread-charts/drill-size-chart/">drill size chart</a>.</p>''',
 faq=[('How do you convert TPI to pitch in mm?','Divide 25.4 by the threads per inch. For example 20 TPI gives 25.4 / 20 = 1.27 mm pitch.'),
      ('What is 13 TPI in metric pitch?','25.4 / 13 = 1.954 mm. The nearest ISO metric pitch is 2 mm, used by M14 and M16 coarse threads.'),
      ('Is 1/4 20 the same as M6?','No. 1/4 20 UNC has a 1.27 mm pitch and a 6.35 mm major diameter, while M6 coarse has a 1 mm pitch and a 6 mm diameter. They are not interchangeable.'),
      ('How do you convert mm pitch to TPI?','Divide 25.4 by the pitch in mm. A 1.5 mm pitch is 25.4 / 1.5 = 16.93 TPI.'),
      ('How many threads per inch is a 1 inch UNC bolt?','8 TPI, which is a 3.175 mm pitch. The 1 inch UNF thread has 12 TPI (2.117 mm).')],
 ymal=('field-instrument-unit-conversion','Field instrument unit conversion'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},D='''+D+''';
function near(p){var b=D.iso[0];D.iso.forEach(function(q){if(Math.abs(q-p)<Math.abs(b-p)-1e-12)b=q});return b}
function nearT(p){var b=D.tpis[0];D.tpis.forEach(function(t){if(Math.abs(25.4/t-p)<Math.abs(25.4/b-p)-1e-12)b=t});return b}
function sizes(t){var a=[];D.unc.forEach(function(s){if(s[1]===t)a.push('UNC '+s[0])});D.unf.forEach(function(s){if(s[1]===t)a.push('UNF '+s[0])});return a}
function f(x,n){return (+x+1e-9).toFixed(n)}
function g(x){return String(+(+x).toFixed(4))}
var rows=D.tpis.slice().reverse();
$('tp-tab').querySelector('tbody').innerHTML=rows.map(function(t){var p=25.4/t,n=near(p),u=[],v=[];
 D.unc.forEach(function(s){if(s[1]===t)u.push(s[0])});D.unf.forEach(function(s){if(s[1]===t)v.push(s[0])});
 return '<tr data-t="'+t+'" data-s="'+(t+' '+f(p,3)+' '+n+' '+u.join(' ')+' '+v.join(' ')).toLowerCase()+'"><td>'+t+'</td><td>'+f(p,3)+'</td><td>'+f(1/t,5)+'</td><td>'+n+'</td><td>'+f(p-n,3)+'</td><td>'+(u.join(', ')||'none')+'</td><td>'+(v.join(', ')||'none')+'</td></tr>'}).join('');
function calc(){var m=$('tp-m').value,v=parseFloat($('tp-v').value),st=[];
 $('tp-vl').textContent=m==='t'?'Threads per inch (TPI)':'Thread pitch (mm)';
 Array.prototype.forEach.call(document.querySelectorAll('#tp-tab tbody tr'),function(r){r.classList.remove('pk')});
 if(!(v>0)){['tp-mm','tp-in','tp-iso','tp-d','tp-10','tp-u'].forEach(function(i){$(i).textContent='enter a value above 0'});$('tp-steps').innerHTML='';return}
 if(m==='t'){var p=25.4/v,n=near(p),d=p-n,s=sizes(v);
  $('tp-l1').textContent='Thread pitch';$('tp-l2').textContent='Pitch in inches';$('tp-l3').textContent='Nearest ISO metric pitch';$('tp-l6').textContent='Inch sizes with this TPI';
  $('tp-mm').textContent=f(p,3)+' mm';$('tp-in').textContent=f(1/v,5)+' in';$('tp-iso').textContent=n+' mm';
  $('tp-d').textContent=f(Math.abs(d),3)+' mm ('+f(Math.abs(d)/n*100,1)+' %)'+(Math.abs(d)<0.0005?', exact':(d>0?', inch thread is longer':', inch thread is shorter'));
  $('tp-10').textContent=f(Math.abs(d)*10,2)+' mm';$('tp-u').textContent=s.length?s.join(', '):'none in UNC or UNF #0 to 1 1/2 in';
  st.push('Pitch = 25.4 / TPI = 25.4 / '+g(v)+' = '+f(p,3)+' mm');st.push('Pitch in inches = 1 / '+g(v)+' = '+f(1/v,5)+' in');
  st.push('Closest ISO metric pitch to '+f(p,3)+' mm is '+n+' mm');st.push('Difference = '+f(p,3)+' minus '+n+' = '+f(Math.abs(d),3)+' mm per thread, so 10 threads drift '+f(Math.abs(d)*10,2)+' mm');
  st.push(s.length?'UNC and UNF sizes with '+g(v)+' TPI: '+s.join(', '):'No UNC or UNF size from #0 to 1 1/2 in uses '+g(v)+' TPI');
  var r=document.querySelector('#tp-tab tr[data-t="'+v+'"]');if(r)r.classList.add('pk')}
 else{var t=25.4/v,b=nearT(v),pb=25.4/b,d2=pb-v,s2=sizes(b);
  $('tp-l1').textContent='Threads per inch';$('tp-l2').textContent='Pitch in inches';$('tp-l3').textContent='Nearest UNC or UNF TPI';$('tp-l6').textContent='Inch sizes with that TPI';
  $('tp-mm').textContent=f(t,2)+' TPI';$('tp-in').textContent=f(v/25.4,5)+' in';$('tp-iso').textContent=b+' TPI ('+f(pb,3)+' mm)';
  $('tp-d').textContent=f(Math.abs(d2),3)+' mm ('+f(Math.abs(d2)/v*100,1)+' %)';$('tp-10').textContent=f(Math.abs(d2)*10,2)+' mm';$('tp-u').textContent=s2.join(', ');
  st.push('TPI = 25.4 / pitch = 25.4 / '+g(v)+' = '+f(t,2)+' TPI');st.push('Pitch in inches = '+g(v)+' / 25.4 = '+f(v/25.4,5)+' in');
  st.push('Closest TPI used by UNC or UNF sizes is '+b+', a pitch of 25.4 / '+b+' = '+f(pb,3)+' mm');
  st.push('Difference = '+f(Math.abs(d2),3)+' mm per thread, so 10 threads drift '+f(Math.abs(d2)*10,2)+' mm');st.push('Sizes with '+b+' TPI: '+s2.join(', '));
  var r2=document.querySelector('#tp-tab tr[data-t="'+b+'"]');if(r2)r2.classList.add('pk')}
 $('tp-steps').innerHTML=st.map(function(x){return '<li>'+x+'</li>'}).join('')}
$('tp-m').addEventListener('change',function(){$('tp-v').value=$('tp-m').value==='t'?'20':'1.5';calc()});$('tp-v').addEventListener('input',calc);
Array.prototype.forEach.call(document.querySelectorAll('.tl-ex button'),function(b){b.addEventListener('click',function(){$('tp-m').value=b.getAttribute('data-m');$('tp-v').value=b.getAttribute('data-v');calc()})});
Array.prototype.forEach.call(document.querySelectorAll('#tp-tab tbody tr'),function(r){r.addEventListener('click',function(){$('tp-m').value='t';$('tp-v').value=r.getAttribute('data-t');calc()})});
$('tp-q').addEventListener('input',function(){var q=this.value.trim().toLowerCase();Array.prototype.forEach.call(document.querySelectorAll('#tp-tab tbody tr'),function(r){r.style.display=(!q||r.getAttribute('data-s').indexOf(q)>=0)?'':'none'})});
calc();})();''')
