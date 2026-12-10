from tools_logic import CSS
import json
# NPS, DN and outside diameter for steel pipe. Sources opened 2026-12-10:
# projectmaterials.com "DN to NPS conversion chart" (ASME B36.10M and B36.19M for NPS, ISO 6708 for DN,
# OD in inch and mm for NPS 1/8 to 24) and Engineering ToolBox "NPS and DN" (ISO 6708, EN 10255 and
# ASME columns, used for NPS 28 to 48 and to cross check). Above NPS 14 the OD in inches equals the NPS
# (projectmaterials). OD mm for NPS 28 to 48 is the whole mm value listed in the ASME column.
R=[('1/8',6,'0.405','10.3'),('1/4',8,'0.540','13.7'),('3/8',10,'0.675','17.1'),('1/2',15,'0.840','21.3'),('3/4',20,'1.050','26.7'),
('1',25,'1.315','33.4'),('1 1/4',32,'1.660','42.2'),('1 1/2',40,'1.900','48.3'),('2',50,'2.375','60.3'),('2 1/2',65,'2.875','73.0'),
('3',80,'3.500','88.9'),('3 1/2',90,'4.000','101.6'),('4',100,'4.500','114.3'),('5',125,'5.563','141.3'),('6',150,'6.625','168.3'),
('8',200,'8.625','219.1'),('10',250,'10.750','273.1'),('12',300,'12.750','323.9'),('14',350,'14.000','355.6'),('16',400,'16.000','406.4'),
('18',450,'18.000','457.2'),('20',500,'20.000','508.0'),('22',550,'22.000','559.0'),('24',600,'24.000','610.0'),('28',700,'28.000','711'),
('32',800,'32.000','813'),('36',900,'36.000','914'),('40',1000,'40.000','1016'),('48',1200,'48.000','1219')]
for n,d,i,m in R: assert abs(float(i)*25.4-float(m))<0.5,(n,i,m)
K=[r[0] for r in R].index('4')
NO=''.join(f'<option value="{k}"{" selected" if k==K else ""}>NPS {r[0]}</option>' for k,r in enumerate(R))
DO=''.join(f'<option value="{k}"{" selected" if k==K else ""}>DN {r[1]}</option>' for k,r in enumerate(R))
DATA=json.dumps(R)
T=dict(sec='pipe-flange-charts',slug='nps-to-dn-converter',short='NPS 1/8 to 48, DN and pipe OD in inch and mm',
 title='NPS to DN Converter: Pipe Size Chart with OD in mm and inch',
 desc='Free NPS to DN converter: pick a nominal pipe size or DN to get the matching size and pipe outside diameter in inch and mm, NPS 1/8 to 48, ASME B36.10M.',
 h1='NPS to DN Converter',
 intro='Pick a nominal pipe size (NPS) or a metric nominal diameter (DN) and get the matching size plus the real outside diameter in inches and millimetres. The searchable chart below covers NPS 1/8 to 48 to ASME B36.10M and ISO 6708.',
 pills=['NPS 1/8 to 48','NPS and DN both ways','OD in inch and mm','Searchable chart'],
 test="document.getElementById('nd-dn').textContent==='DN 100' && document.getElementById('nd-in').textContent==='4.500 in' && document.getElementById('nd-mm').textContent==='114.3 mm' && document.querySelector('#nd-tab tr.pk td').textContent==='4' && document.querySelectorAll('#nd-tab tbody tr').length===29",
 css=CSS+'''
.ibuc .nd-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:12px}
.ibuc #nd-tab tr.pk td{background:#d2efdc;font-weight:700}
.ibuc #nd-tab td,.ibuc #nd-tab th{white-space:nowrap;text-align:center}
.ibuc #nd-tab tbody tr{cursor:pointer}''',
 tool='''<div class="nd-g"><div class="ibuc-field"><label for="nd-n">Nominal pipe size (NPS)</label><select id="nd-n">'''+NO+'''</select></div>
<div class="ibuc-field"><label for="nd-d">or metric size (DN)</label><select id="nd-d">'''+DO+'''</select></div></div>
<div class="tl-ex">Examples: <button type="button" data-k="3">NPS 1/2</button><button type="button" data-k="8">NPS 2</button><button type="button" data-k="12">NPS 4</button><button type="button" data-k="16">NPS 8</button><button type="button" data-k="23">NPS 24</button></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>NPS</span><b id="nd-nps"></b></div><div class="ibuc-o main"><span>DN</span><b id="nd-dn"></b></div><div class="ibuc-o"><span>Outside diameter (inch)</span><b id="nd-in"></b></div><div class="ibuc-o"><span>Outside diameter (mm)</span><b id="nd-mm"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="nd-steps"></ol></div>
<div class="ibuc-field"><label for="nd-q">Search the chart (NPS, DN or OD)</label><input type="text" id="nd-q" placeholder="for example 150 or 168" autocomplete="off"></div>
<div class="ibuc-tw"><table class="ibuc-t" id="nd-tab"><thead><tr><th>NPS (in)</th><th>DN (mm)</th><th>OD (in)</th><th>OD (mm)</th></tr></thead><tbody></tbody></table></div>
<p class="tl-small">Steel pipe to ASME B36.10M and B36.19M. Click a row to load it. The OD is the same for every schedule of one size; only the wall thickness changes.</p>''',
 how='''<h2>How NPS and DN Pipe Sizes Match</h2>
<p>NPS (Nominal Pipe Size) is the North American size name used in ASME B36.10M for carbon steel and B36.19M for stainless steel. DN (diam&egrave;tre nominal) is the metric name defined in ISO 6708. Both are size labels, not measurements: a DN 100 pipe and an NPS 4 pipe are the same pipe, with an outside diameter of 114.3 mm, not 100 mm and not 4 inches.</p>
<p>For sizes below NPS 14 the NPS number is only a designator and does not match the real outside or inside diameter. From NPS 14 upward the NPS in inches equals the outside diameter, so an NPS 16 pipe is 16.000 in (406.4 mm) outside.</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>NPS</th><th>DN</th><th>OD (in)</th><th>OD (mm)</th></tr></thead><tbody>
<tr><td>1/2</td><td>15</td><td>0.840</td><td>21.3</td></tr>
<tr><td>1</td><td>25</td><td>1.315</td><td>33.4</td></tr>
<tr><td>2</td><td>50</td><td>2.375</td><td>60.3</td></tr>
<tr><td>4</td><td>100</td><td>4.500</td><td>114.3</td></tr>
<tr><td>6</td><td>150</td><td>6.625</td><td>168.3</td></tr>
<tr><td>8</td><td>200</td><td>8.625</td><td>219.1</td></tr>
</tbody></table></div>
<p>From NPS 4 upward the DN is roughly 25 times the NPS (NPS 8 is DN 200, NPS 24 is DN 600), which is an easy way to remember most pairs. Smaller sizes do not follow that pattern, so use the chart.</p>
<p>Some sizes are rare in plant piping. NPS 1/8, 1/4 and 3/8 appear mostly on instrument and sample connections, while NPS 3 1/2 (DN 90) and NPS 5 (DN 125) are listed in the standard but seldom stocked, so many projects skip them. Sizes such as NPS 22 and NPS 28 to 48 are mainly found on large water, cooling and transfer lines. Whatever the size, the outside diameter stays fixed for every schedule, so fittings, flanges and clamps are selected from the OD shown here.</p>
<div class="ibuc-fbox">OD (mm) = OD (in) &times; 25.4<br>NPS 4: 4.500 &times; 25.4 = 114.3 mm</div>
<h3>Worked example</h3>
<p>A data sheet asks for a DN 100 thermowell connection on an existing NPS 4 line. Pick NPS 4 in the tool: it gives DN 100 and an outside diameter of 4.500 in. Multiply by 25.4 to get 114.3 mm, which matches the metric OD on the drawing, so the sizes are the same pipe. For very large sizes ASME lists the metric OD rounded to the whole millimetre, for example 711 mm for NPS 28.</p>
<div class="ibuc-key"><b>Key insight:</b> European tube standards such as EN 10220 list some sizes with slightly different outside diameters (for example 26.9 mm and 33.7 mm instead of 26.7 mm and 33.4 mm). Check which standard the pipe follows before matching fittings across the two systems.</div>
<p>For wall thickness by schedule use the <a href="https://www.instrumentationblog.in/tools/pipe-flange-charts/pipe-schedule-chart/">pipe schedule chart</a>, for flange sizes the <a href="https://www.instrumentationblog.in/tools/pipe-flange-charts/flange-dimensions-chart/">flange dimensions chart</a> and for bolting the <a href="https://www.instrumentationblog.in/tools/pipe-flange-charts/flange-bolt-chart/">flange bolt chart</a>.</p>''',
 faq=[('What is DN 100 in NPS?','DN 100 is NPS 4. Its outside diameter is 4.500 in, which is 114.3 mm.'),
      ('What is the difference between NPS and DN?','NPS is the inch based size name from ASME B36.10M and B36.19M; DN is the metric size name from ISO 6708. They label the same pipes and neither is an exact measured diameter.'),
      ('Is a 2 inch pipe 50 mm?','A 2 inch pipe is NPS 2, called DN 50, but its outside diameter is 2.375 in or 60.3 mm.'),
      ('When does the NPS equal the pipe outside diameter?','From NPS 14 upward the outside diameter in inches equals the NPS. Below NPS 14 the NPS is only a size name.'),
      ('Does pipe schedule change the outside diameter?','No. All schedules of one NPS have the same outside diameter; a higher schedule has a thicker wall and a smaller bore.')],
 ymal=('pipe-flow-velocity-calculation','Pipe flow velocity calculator, formula and solved example'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},R='''+DATA+r''';
function table(k){var q=$('nd-q').value.trim().toLowerCase(),h='';
 R.forEach(function(r,i){var s=('nps '+r[0]+' dn '+r[1]+' '+r[2]+' '+r[3]).toLowerCase();if(q&&s.indexOf(q)<0)return;h+='<tr data-k="'+i+'"'+(i===k?' class="pk"':'')+'><td>'+r[0]+'</td><td>'+r[1]+'</td><td>'+r[2]+'</td><td>'+r[3]+'</td></tr>'});
 $('nd-tab').tBodies[0].innerHTML=h||'<tr><td colspan="4">No size matches</td></tr>'}
function show(k){var r=R[k];$('nd-n').value=k;$('nd-d').value=k;$('nd-nps').textContent='NPS '+r[0];$('nd-dn').textContent='DN '+r[1];$('nd-in').textContent=r[2]+' in';$('nd-mm').textContent=r[3]+' mm';
 var big=parseFloat(r[2])>=14;
 $('nd-steps').innerHTML=['Size row from ASME B36.10M with ISO 6708 DN: NPS '+r[0]+' = DN '+r[1],
  'Outside diameter from the chart: '+r[2]+' in',
  'Metric: '+r[2]+' x 25.4 = '+(Math.round(parseFloat(r[2])*254)/10).toFixed(1)+' mm; chart value '+r[3]+' mm',
  big?'NPS 14 and up: the OD in inches equals the NPS':'Below NPS 14 the NPS is a size name, not the real diameter'].map(function(x){return '<li>'+x+'</li>'}).join('');
 table(k)}
$('nd-n').addEventListener('change',function(){show(+this.value)});$('nd-d').addEventListener('change',function(){show(+this.value)});
$('nd-q').addEventListener('input',function(){table(+$('nd-n').value)});
[].forEach.call(document.querySelectorAll('#tl-app .tl-ex button'),function(b){b.addEventListener('click',function(){show(+b.getAttribute('data-k'))})});
$('nd-tab').addEventListener('click',function(e){var tr=e.target.closest('tr');if(tr&&tr.getAttribute('data-k'))show(+tr.getAttribute('data-k'))});
show(+$('nd-n').value);})();''')
