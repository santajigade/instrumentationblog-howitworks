from tools_logic import CSS
import json
# ASME B16.5 Class 150 and 300 bolting, raised face (1/16 in RF). Inches.
# Bolt count, bolt diameter: Engineering ToolBox, Texas Flange, DNOW and MW Components charts agree.
# Bolt circle and flange OD: Engineering ToolBox B16.5 tables (MW Components agrees except obvious text errors).
# RF stud length: Texas Flange, DNOW and MW Components bolting charts agree on every row.
# row: NPS, OD, bolts, bolt dia, bolt circle, RF stud length
D={'150':[
('1/2','3 1/2',4,'1/2','2 3/8','2 1/4'),('3/4','3 7/8',4,'1/2','2 3/4','2 1/2'),('1','4 1/4',4,'1/2','3 1/8','2 1/2'),
('1 1/4','4 5/8',4,'1/2','3 1/2','2 3/4'),('1 1/2','5',4,'1/2','3 7/8','2 3/4'),('2','6',4,'5/8','4 3/4','3 1/4'),
('2 1/2','7',4,'5/8','5 1/2','3 1/2'),('3','7 1/2',4,'5/8','6','3 1/2'),('3 1/2','8 1/2',8,'5/8','7','3 1/2'),
('4','9',8,'5/8','7 1/2','3 1/2'),('5','10',8,'3/4','8 1/2','3 3/4'),('6','11',8,'3/4','9 1/2','4'),
('8','13 1/2',8,'3/4','11 3/4','4 1/4'),('10','16',12,'7/8','14 1/4','4 1/2'),('12','19',12,'7/8','17','4 3/4'),
('14','21',12,'1','18 3/4','5 1/4'),('16','23 1/2',16,'1','21 1/4','5 1/4'),('18','25',16,'1 1/8','22 3/4','5 3/4'),
('20','27 1/2',20,'1 1/8','25','6 1/4'),('24','32',20,'1 1/4','29 1/2','6 3/4')],
'300':[
('1/2','3 3/4',4,'1/2','2 5/8','2 1/2'),('3/4','4 5/8',4,'5/8','3 1/4','3'),('1','4 7/8',4,'5/8','3 1/2','3'),
('1 1/4','5 1/4',4,'5/8','3 7/8','3 1/4'),('1 1/2','6 1/8',4,'3/4','4 1/2','3 1/2'),('2','6 1/2',8,'5/8','5','3 1/2'),
('2 1/2','7 1/2',8,'3/4','5 7/8','4'),('3','8 1/4',8,'3/4','6 5/8','4 1/4'),('3 1/2','9',8,'3/4','7 1/4','4 1/4'),
('4','10',8,'3/4','7 7/8','4 1/2'),('5','11',8,'3/4','9 1/4','4 3/4'),('6','12 1/2',12,'3/4','10 5/8','4 3/4'),
('8','15',12,'7/8','13','5 1/2'),('10','17 1/2',16,'1','15 1/4','6 1/4'),('12','20 1/2',16,'1 1/8','17 3/4','6 3/4'),
('14','23',20,'1 1/8','20 1/4','7'),('16','25 1/2',20,'1 1/4','22 1/2','7 1/2'),('18','28',24,'1 1/4','24 3/4','7 3/4'),
('20','30 1/2',24,'1 1/4','27','8'),('24','36',24,'1 1/2','32','9')]}
def fr(s):
    t=0
    for p in s.split():
        if '/' in p: a,b=p.split('/'); t+=int(a)/int(b)
        else: t+=int(p)
    return t
NPS=[r[0] for r in D['150']]
OPTS=''.join(f'<option value="{i}"{" selected" if n=="4" else ""}>NPS {n}</option>' for i,n in enumerate(NPS))
def rows(c): return ''.join(f'<tr data-i="{i}"><td><b>{r[0]}</b></td><td>{r[2]}</td><td>{r[3]}</td><td>{r[5]}</td><td>{r[4]}</td><td>{r[1]}</td></tr>' for i,r in enumerate(D[c]))
DATA=json.dumps(D)

T=dict(sec='pipe-flange-charts',slug='flange-bolt-chart',short='Class 150 and 300, NPS 1/2 to 24, stud length',
 title='Flange Bolt Chart: ASME B16.5 Class 150 and 300 Stud Bolts',
 desc='Free flange bolt chart for ASME B16.5 Class 150 and 300 raised face flanges: number of bolts, bolt diameter, stud bolt length, bolt circle and nuts per joint.',
 h1='Flange Bolt Chart (ASME B16.5)',
 intro='Pick the flange class and pipe size to get the number of stud bolts, bolt diameter and stud length for an ASME B16.5 raised face joint, plus the bolt circle, flange OD, nut count and the spacing between bolt holes.',
 pills=['Class 150 and 300','NPS 1/2 to 24','RF stud bolt length','Inch and mm'],
 test="document.getElementById('fb-n').textContent==='8' && document.getElementById('fb-stud').textContent==='3/4 in x 4 1/2 in' && document.getElementById('fb-mm').textContent==='19.1 mm x 114.3 mm' && document.getElementById('fb-nuts').textContent==='16' && document.getElementById('fb-sp').textContent.indexOf('3.014 in')===0 && document.querySelector('#fb-tab tr.pk td').textContent==='4'",
 css=CSS+'''
.ibuc .fb-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:12px}
.ibuc #fb-tab tr.pk td{background:#d2efdc;font-weight:700}
.ibuc #fb-tab td,.ibuc #fb-tab th{white-space:nowrap;text-align:center}''',
 tool='''<div class="fb-g"><div class="ibuc-field"><label for="fb-c">Flange class</label><select id="fb-c"><option value="150">Class 150</option><option value="300" selected>Class 300</option></select></div>
<div class="ibuc-field"><label for="fb-s">Nominal pipe size</label><select id="fb-s">'''+OPTS+'''</select></div>
<div class="ibuc-field"><label for="fb-j">Number of joints</label><input type="number" id="fb-j" value="1" min="1" max="999" step="1"></div></div>
<div class="tl-ex">Examples: <button type="button" data-c="150" data-s="5">150 NPS 2</button><button type="button" data-c="300" data-s="9">300 NPS 4</button><button type="button" data-c="150" data-s="13">150 NPS 10</button><button type="button" data-c="300" data-s="19">300 NPS 24</button></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Number of stud bolts</span><b id="fb-n"></b></div><div class="ibuc-o main"><span>Stud bolt size (diameter x length)</span><b id="fb-stud"></b></div><div class="ibuc-o"><span>Heavy hex nuts</span><b id="fb-nuts"></b></div><div class="ibuc-o"><span>In mm</span><b id="fb-mm"></b></div><div class="ibuc-o"><span>Bolt circle / flange OD</span><b id="fb-bc"></b></div><div class="ibuc-o"><span>Spacing between hole centres</span><b id="fb-sp"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="fb-steps"></ol></div>
<div class="ibuc-field"><label for="fb-q">Search the table (pipe size)</label><input type="text" id="fb-q" placeholder="for example 6" autocomplete="off"></div>
<div class="ibuc-tw"><table class="ibuc-t" id="fb-tab"><thead><tr><th>NPS</th><th>Bolts</th><th>Bolt dia (in)</th><th>RF stud length (in)</th><th>Bolt circle (in)</th><th>Flange OD (in)</th></tr></thead><tbody></tbody></table></div>
<p class="tl-small">Raised face (1/16 in) flanges, flange to flange with heavy hex nuts. Stud length includes the usual thread projection.</p>''',
 how='''<h2>How to Read a Flange Bolt Chart</h2>
<p>ASME B16.5 fixes the bolting of every standard pipe flange from NPS 1/2 to 24: how many bolts, what diameter, and the bolt circle they sit on. The stud bolt length in this chart is the standard length for a raised face (1/16 in) joint between two flanges with a normal gasket and heavy hex nuts. It already includes the thread that should project past each nut.</p>
<p>All numbers come from the ASME B16.5 dimension tables as published in the bolting charts of Engineering ToolBox, Texas Flange, DNOW and MW Components, which agree row by row.</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>NPS</th><th>Class 150</th><th>Class 300</th></tr></thead><tbody>
<tr><td>2</td><td>4 x 5/8 x 3 1/4</td><td>8 x 5/8 x 3 1/2</td></tr>
<tr><td>4</td><td>8 x 5/8 x 3 1/2</td><td>8 x 3/4 x 4 1/2</td></tr>
<tr><td>6</td><td>8 x 3/4 x 4</td><td>12 x 3/4 x 4 3/4</td></tr>
<tr><td>8</td><td>8 x 3/4 x 4 1/4</td><td>12 x 7/8 x 5 1/2</td></tr>
<tr><td>12</td><td>12 x 7/8 x 4 3/4</td><td>16 x 1 1/8 x 6 3/4</td></tr>
</tbody></table></div>
<p>Each cell reads number of studs x diameter x length, all in inches. Click any row of the table to load that size into the tool. Note that Class 300 is not just Class 150 with longer bolts: from NPS 2 up it often uses more bolts and a larger diameter on a larger bolt circle.</p>
<div class="ibuc-fbox">Nuts per joint = 2 &times; number of stud bolts<br>Spacing between hole centres = bolt circle &times; sin(180&deg; &divide; number of bolts)<br>mm = inch &times; 25.4</div>
<h3>Worked example</h3>
<p>A Class 300, NPS 4 raised face joint. The chart gives 8 stud bolts, 3/4 in diameter and 4 1/2 in long, on a 7 7/8 in bolt circle. Nuts: 2 &times; 8 = 16 heavy hex nuts. Hole spacing: 7.875 &times; sin(180 &divide; 8) = 7.875 &times; 0.38268 = 3.014 in (76.5 mm). In metric the studs are 19.1 mm by 114.3 mm, but B16.5 bolts stay inch sized, so order them in inches.</p>
<div class="ibuc-key"><b>Key insight:</b> these lengths are for a raised face joint with a standard gasket. Ring joint (RTJ) flanges, wafer valves, orifice plates, spectacle blinds or thick spacers between the flanges all need longer studs, so add the extra thickness and round up to the next 1/4 in.</div>
<p>For the flange thickness and hub dimensions use the <a href="https://www.instrumentationblog.in/tools/pipe-flange-charts/flange-dimensions-chart/">flange dimensions chart</a>, for allowable pressure by temperature the <a href="https://www.instrumentationblog.in/tools/pipe-flange-charts/flange-pressure-rating-chart/">flange pressure rating chart</a>, and for tightening values the <a href="https://www.instrumentationblog.in/tools/mechanical-charts/bolt-torque-chart/">bolt torque chart</a>.</p>''',
 faq=[('How many bolts are on a 4 inch 150 flange?','8 bolts of 5/8 in diameter on a 7 1/2 in bolt circle. The raised face stud length is 3 1/2 in.'),
      ('How many bolts are on a 4 inch 300 flange?','8 bolts of 3/4 in diameter on a 7 7/8 in bolt circle, with 4 1/2 in long studs for a raised face joint.'),
      ('Are Class 150 and Class 300 flange bolts the same?','No. Every Class 300 size sits on a larger bolt circle than the same Class 150 size, and most sizes also use more bolts or a larger bolt diameter, so the two classes do not mate.'),
      ('How do I calculate stud bolt length for a flange?','Add both flange thicknesses, the raised faces, the gasket, two nut heights and the thread projection, then round up. ASME B16.5 lists the standard result, which this chart shows.'),
      ('How many nuts do I need for a flange joint?','Two heavy hex nuts per stud bolt. A Class 300 NPS 4 joint with 8 studs needs 16 nuts.')],
 ymal=('orifice-flow-meter-flange-rating','Why an orifice flow meter flange is not recommended for 150# rating'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},D='''+DATA+r''';
function fr(s){var t=0;s.split(' ').forEach(function(p){if(p.indexOf('/')>0){var a=p.split('/');t+=a[0]/a[1]}else t+=+p});return t}
function mm(x){return (Math.round(x*254+1e-6)/10).toFixed(1)}
function table(){var c=$('fb-c').value,q=$('fb-q').value.trim(),si=+$('fb-s').value,h='';
 D[c].forEach(function(r,i){if(q&&r[0].indexOf(q)!==0)return;h+='<tr data-i="'+i+'"'+(i===si?' class="pk"':'')+'><td>'+r[0]+'</td><td>'+r[2]+'</td><td>'+r[3]+'</td><td>'+r[5]+'</td><td>'+r[4]+'</td><td>'+r[1]+'</td></tr>'});
 $('fb-tab').tBodies[0].innerHTML=h||'<tr><td colspan="6">No size matches</td></tr>'}
function calc(){var c=$('fb-c').value,i=+$('fb-s').value,r=D[c][i],j=Math.max(1,Math.round(+$('fb-j').value||1)),n=r[2],dia=fr(r[3]),L=fr(r[5]),bc=fr(r[4]),sp=bc*Math.sin(Math.PI/n);
 $('fb-n').textContent=n*j;$('fb-stud').textContent=r[3]+' in x '+r[5]+' in';$('fb-nuts').textContent=2*n*j;
 $('fb-mm').textContent=mm(dia)+' mm x '+mm(L)+' mm';$('fb-bc').textContent=r[4]+' in / '+r[1]+' in';$('fb-sp').textContent=sp.toFixed(3)+' in ('+mm(sp)+' mm)';
 $('fb-steps').innerHTML=['ASME B16.5 Class '+c+', NPS '+r[0]+': '+n+' bolts of '+r[3]+' in on a '+r[4]+' in bolt circle',
  'Raised face stud length from the chart: '+r[5]+' in',
  (j>1?'Stud bolts for '+j+' joints: '+n+' x '+j+' = '+n*j:'Stud bolts per joint: '+n),
  'Heavy hex nuts: 2 x '+(n*j)+' = '+2*n*j,
  'Hole spacing: '+bc.toFixed(3)+' x sin(180 / '+n+') = '+sp.toFixed(3)+' in',
  'Metric: '+r[3]+' in = '+mm(dia)+' mm, '+r[5]+' in = '+mm(L)+' mm (x 25.4)'].map(function(x){return '<li>'+x+'</li>'}).join('');
 table()}
['fb-c','fb-s','fb-j'].forEach(function(k){$(k).addEventListener('change',calc);$(k).addEventListener('input',calc)});$('fb-q').addEventListener('input',table);
[].forEach.call(document.querySelectorAll('#tl-app .tl-ex button'),function(b){b.addEventListener('click',function(){$('fb-c').value=b.getAttribute('data-c');$('fb-s').value=b.getAttribute('data-s');calc()})});
$('fb-tab').addEventListener('click',function(e){var tr=e.target.closest('tr');if(tr&&tr.getAttribute('data-i')){$('fb-s').value=tr.getAttribute('data-i');calc()}});
calc();})();''')
