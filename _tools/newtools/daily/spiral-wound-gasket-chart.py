from tools_logic import CSS
import json
# ASME B16.20 spiral wound gaskets (style CG / CGI) for ASME B16.5 flanges, inches.
# Source 1: Flexitallic Spiral Wound Gasket Brochure, "Dimensions to ASME B16.20 to suit ASME B16.5 Flanges".
# Source 2: piping-designer.com datasheets "Gasket, Spiral Wound, for ANSI Class 150 ... 2500, B16.5 (in)".
# Every cell of classes 150, 300, 600, 900, 1500, 2500 agrees between the two sources (one typo on the
# second source, Class 300 NPS 12 inner ring 2.50, is 12.50 in source 1 and in Class 150). Class 400 left out
# (single source). Columns per class order 150,300,400,600,900,1500,2500; '-' means no such gasket.
N=['1/2','3/4','1','1 1/4','1 1/2','2','2 1/2','3','4','5','6','8','10','12','14','16','18','20','24']
def p(s): return [None if x=='-' else float(x) for x in s.split()]
FX_SEID=[p(r) for r in '''0.75 0.75 - 0.75 - 0.75 0.75
1.00 1.00 - 1.00 - 1.00 1.00
1.25 1.25 - 1.25 - 1.25 1.25
1.88 1.88 - 1.88 - 1.56 1.56
2.13 2.13 - 2.13 - 1.88 1.88
2.75 2.75 - 2.75 - 2.31 2.31
3.25 3.25 - 3.25 - 2.75 2.75
4.00 4.00 - 4.00 3.75 3.63 3.63
5.00 5.00 4.75 4.75 4.75 4.63 4.63
6.13 6.13 5.81 5.81 5.81 5.63 5.63
7.19 7.19 6.88 6.88 6.88 6.75 6.75
9.19 9.19 8.88 8.88 8.75 8.50 8.50
11.31 11.31 10.81 10.81 10.88 10.50 10.63
13.38 13.38 12.88 12.88 12.75 12.75 12.50
14.63 14.63 14.25 14.25 14.00 14.25 -
16.63 16.63 16.25 16.25 16.25 16.00 -
18.69 18.69 18.50 18.50 18.25 18.25 -
20.69 20.69 20.50 20.50 20.50 20.25 -
24.75 24.75 24.75 24.75 24.75 24.25 -'''.splitlines()]
FX_SEOD=[p(r) for r in '''1.25 1.25 1.25 1.25 1.25 1.25 1.25
1.56 1.56 1.56 1.56 1.56 1.56 1.56
1.88 1.88 1.88 1.88 1.88 1.88 1.88
2.38 2.38 2.38 2.38 2.38 2.38 2.38
2.75 2.75 2.75 2.75 2.75 2.75 2.75
3.38 3.38 3.38 3.38 3.38 3.38 3.38
3.88 3.88 3.88 3.88 3.88 3.88 3.88
4.75 4.75 4.75 4.75 4.75 4.75 4.75
5.88 5.88 5.88 5.88 5.88 5.88 5.88
7.00 7.00 7.00 7.00 7.00 7.00 7.00
8.25 8.25 8.25 8.25 8.25 8.25 8.25
10.38 10.38 10.38 10.38 10.13 10.13 10.13
12.50 12.50 12.50 12.50 12.25 12.25 12.25
14.75 14.75 14.75 14.75 14.50 14.50 14.50
16.00 16.00 16.00 16.00 15.75 15.75 -
18.25 18.25 18.25 18.25 18.00 18.00 -
20.75 20.75 20.75 20.75 20.50 20.50 -
22.75 22.75 22.75 22.75 22.50 22.50 -
27.00 27.00 27.00 27.00 26.75 26.75 -'''.splitlines()]
FX_CR=[p(r) for r in '''1.88 2.13 - 2.13 - 2.50 2.75
2.25 2.63 - 2.63 - 2.75 3.00
2.63 2.88 - 2.88 - 3.13 3.38
3.00 3.25 - 3.25 - 3.50 4.13
3.38 3.75 - 3.75 - 3.88 4.63
4.13 4.38 - 4.38 - 5.63 5.75
4.88 5.13 - 5.13 - 6.50 6.63
5.38 5.88 - 5.88 6.63 6.88 7.75
6.88 7.13 7.00 7.63 8.13 8.25 9.25
7.75 8.50 8.38 9.50 9.75 10.00 11.00
8.75 9.88 9.75 10.50 11.38 11.13 12.50
11.00 12.13 12.00 12.63 14.13 13.88 15.25
13.38 14.25 14.13 15.75 17.13 17.13 18.75
16.13 16.63 16.50 18.00 19.63 20.50 21.63
17.75 19.13 19.00 19.38 20.50 22.75 -
20.25 21.25 21.13 22.25 22.63 25.25 -
21.63 23.50 23.38 24.13 25.13 27.75 -
23.88 25.75 25.50 26.88 27.50 29.75 -
28.25 30.50 30.25 31.13 33.00 35.50 -'''.splitlines()]
FX_IR=[p(r) for r in '''0.56 0.56 - 0.56 - 0.56 0.56
0.81 0.81 - 0.81 - 0.81 0.81
1.06 1.06 - 1.06 - 1.06 1.06
1.50 1.50 - 1.50 - 1.31 1.31
1.75 1.75 - 1.75 - 1.63 1.63
2.19 2.19 - 2.19 - 2.06 2.06
2.62 2.62 - 2.62 - 2.50 2.50
3.19 3.19 - 3.19 3.10 3.10 3.10
4.19 4.19 4.04 4.04 4.04 3.85 3.85
5.19 5.19 5.05 5.05 5.05 4.90 4.90
6.19 6.19 6.10 6.10 6.10 5.80 5.80
8.50 8.50 8.10 8.10 7.75 7.75 7.75
10.56 10.56 10.05 10.05 9.69 9.69 9.69
12.50 12.50 12.10 12.10 11.50 11.50 11.50
13.75 13.75 13.50 13.50 12.63 12.63 -
15.75 15.75 15.35 15.35 14.75 14.50 -
17.69 17.69 17.25 17.25 16.75 16.75 -
19.69 19.69 19.25 19.25 19.00 18.75 -
23.75 23.75 23.25 23.25 23.25 22.75 -'''.splitlines()]
CL=['150','300','600','900','1500','2500']; CI={'150':0,'300':1,'600':3,'900':4,'1500':5,'2500':6}
D={}
for c in CL:
    k=CI[c]; rows=[]
    for i in range(19):
        ir,a,b,cr=FX_IR[i][k],FX_SEID[i][k],FX_SEOD[i][k],FX_CR[i][k]
        if c=='900' and i<7: ir=a=cr=None   # no Class 900 flanges NPS 1/2 to 2 1/2 (use Class 1500)
        if cr is None: rows.append(None)
        else: rows.append([ir,a,b,cr])
    D[c]=rows
# spot checks against piping-designer
assert D['300'][8]==[4.19,5.00,5.88,7.13] and D['600'][8]==[4.04,4.75,5.88,7.63] and D['150'][18]==[23.75,24.75,27.00,28.25]
assert D['1500'][13]==[11.50,12.75,14.50,20.50] and D['2500'][14] is None and D['900'][3] is None and D['900'][7]==[3.10,3.75,4.75,6.63]
assert all(r is None or (r[0] is None or r[0]<r[1]) and r[1]<r[2]<r[3] for c in CL for r in D[c])
DATA=json.dumps(dict(n=N,d=D))
OPTS=''.join(f'<option value="{i}"{" selected" if n=="4" else ""}>NPS {n}</option>' for i,n in enumerate(N))

T=dict(sec='pipe-flange-charts',slug='spiral-wound-gasket-chart',short='ASME B16.20 ring sizes, Class 150 to 2500',
 title='Spiral Wound Gasket Chart: ASME B16.20 Dimensions by Class',
 desc='Free spiral wound gasket chart to ASME B16.20 for B16.5 flanges: inner ring ID, winding ID and OD, centering ring OD, Class 150 to 2500, NPS 1/2 to 24.',
 h1='Spiral Wound Gasket Chart (ASME B16.20)',
 intro='Pick the flange class and pipe size to get the four diameters of an ASME B16.20 spiral wound gasket for an ASME B16.5 flange: inner ring ID, sealing element ID and OD and centering ring OD, in inches and mm, with the winding width and thickness.',
 pills=['Class 150 to 2500','NPS 1/2 to 24','Inner and centering ring','Inch and mm'],
 test="document.getElementById('sw-ir').textContent==='4.19 in' && document.getElementById('sw-id').textContent==='5.00 in' && document.getElementById('sw-od').textContent==='5.88 in' && document.getElementById('sw-cr').textContent==='7.13 in' && document.getElementById('sw-mm').textContent==='106.4 / 127.0 / 149.4 / 181.1 mm' && document.getElementById('sw-w').textContent==='0.44 in (11.2 mm)' && document.querySelector('#sw-tab tr.pk td').textContent==='4'",
 css=CSS+'''
.ibuc .sw-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:12px}
.ibuc #sw-tab tr.pk td{background:#d2efdc;font-weight:700}
.ibuc #sw-tab td,.ibuc #sw-tab th{white-space:nowrap;text-align:center}
.ibuc #sw-tab tbody tr{cursor:pointer}
.ibuc .sw-fig{display:block;width:100%;max-width:420px;height:auto;margin:6px auto 12px}''',
 tool='''<div class="sw-g"><div class="ibuc-field"><label for="sw-c">Flange class</label><select id="sw-c"><option value="150">Class 150</option><option value="300" selected>Class 300</option><option value="600">Class 600</option><option value="900">Class 900</option><option value="1500">Class 1500</option><option value="2500">Class 2500</option></select></div>
<div class="ibuc-field"><label for="sw-s">Nominal pipe size</label><select id="sw-s">'''+OPTS+'''</select></div></div>
<div class="tl-ex">Examples: <button type="button" data-c="150" data-s="5">150 NPS 2</button><button type="button" data-c="300" data-s="8">300 NPS 4</button><button type="button" data-c="600" data-s="10">600 NPS 6</button><button type="button" data-c="1500" data-s="13">1500 NPS 12</button></div>
<div class="ibuc-out"><div class="ibuc-o"><span>Inner ring ID</span><b id="sw-ir"></b></div><div class="ibuc-o main"><span>Sealing element ID</span><b id="sw-id"></b></div><div class="ibuc-o main"><span>Sealing element OD</span><b id="sw-od"></b></div><div class="ibuc-o"><span>Centering ring OD</span><b id="sw-cr"></b></div><div class="ibuc-o"><span>Same in mm (inner / ID / OD / ring)</span><b id="sw-mm"></b></div><div class="ibuc-o"><span>Winding width</span><b id="sw-w"></b></div></div>
<svg class="sw-fig" id="sw-fig" viewBox="0 0 420 220" role="img" aria-label="Spiral wound gasket cross section with the four diameters"></svg>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="sw-steps"></ol></div>
<div class="ibuc-field"><label for="sw-q">Search the table (pipe size)</label><input type="text" id="sw-q" placeholder="for example 8" autocomplete="off"></div>
<div class="ibuc-tw"><table class="ibuc-t" id="sw-tab"><thead><tr><th>NPS</th><th>Inner ring ID (in)</th><th>Sealing element ID (in)</th><th>Sealing element OD (in)</th><th>Centering ring OD (in)</th></tr></thead><tbody></tbody></table></div>
<p class="tl-small">Standard gasket thickness 0.175 in (4.5 mm) for the winding; rings 0.117 to 0.131 in thick. mm values are converted from the inch dimensions.</p>''',
 how='''<h2>How to Read a Spiral Wound Gasket Chart</h2>
<p>A spiral wound gasket to ASME B16.20 has up to three parts. The <b>sealing element</b> is a V shaped metal strip wound together with a soft filler such as flexible graphite or PTFE; this is the part that seals. The solid metal <b>centering ring</b> outside it sits against the bolts and locates the gasket on the raised face. An optional <b>inner ring</b> fills the gap to the bore, protects the winding from the flow and stops it buckling inward.</p>
<p>The dimensions in this chart are the ASME B16.20 values for gaskets that fit ASME B16.5 flanges, as published by Flexitallic and cross checked cell by cell with the piping designer datasheets.</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Dimension</th><th>Relates to</th><th>Changes with class?</th></tr></thead><tbody>
<tr><td>Inner ring ID</td><td>flange bore</td><td>yes, smaller in high classes</td></tr>
<tr><td>Sealing element ID</td><td>flange bore and raised face</td><td>yes, from Class 600 up (Class 400 in the standard)</td></tr>
<tr><td>Sealing element OD</td><td>raised face diameter</td><td>only Class 900 and up from NPS 8</td></tr>
<tr><td>Centering ring OD</td><td>bolt circle and bolt size</td><td>yes, every class</td></tr>
</tbody></table></div>
<div class="ibuc-fbox">Winding width = (sealing element OD &minus; sealing element ID) &divide; 2<br>mm = inch &times; 25.4</div>
<h3>Worked example</h3>
<p>A Class 300, NPS 4 joint. The chart gives an inner ring ID of 4.19 in, a sealing element ID of 5.00 in, a sealing element OD of 5.88 in and a centering ring OD of 7.13 in. In mm that is 106.4, 127.0, 149.4 and 181.1 mm. The winding width is (5.88 &minus; 5.00) &divide; 2 = 0.44 in (11.2 mm). The same size in Class 150 shares the winding but has a smaller 6.88 in centering ring, so a Class 150 gasket will not center correctly in a Class 300 flange.</p>
<p>Tolerances in B16.20: sealing element OD &plusmn;0.03 in for NPS 1/2 to 8 and +0.06 / &minus;0.03 in for NPS 10 to 24; sealing element ID &plusmn;0.016 in for NPS 1/2 to 8 and &plusmn;0.03 in for NPS 10 to 24; centering ring OD &plusmn;0.03 in.</p>
<div class="ibuc-key"><b>Key insight:</b> always order the gasket by flange class, not only by pipe size. Inner rings are recommended with flexible graphite filler and required with PTFE filler, and B16.20 also makes them mandatory for some large high class sizes, so check the standard notes before ordering a gasket without one.</div>
<p>There are no Class 900 flanges from NPS 1/2 to 2 1/2 (Class 1500 dimensions are used) and no Class 2500 flanges above NPS 12, so those cells are empty. For the matching bolting use the <a href="https://www.instrumentationblog.in/tools/pipe-flange-charts/flange-bolt-chart/">flange bolt chart</a>, for flange sizes the <a href="https://www.instrumentationblog.in/tools/pipe-flange-charts/flange-dimensions-chart/">flange dimensions chart</a> and for pressure by temperature the <a href="https://www.instrumentationblog.in/tools/pipe-flange-charts/flange-pressure-rating-chart/">flange pressure rating chart</a>.</p>''',
 faq=[('What are the dimensions of a 4 inch 300 spiral wound gasket?','Inner ring ID 4.19 in, sealing element ID 5.00 in, sealing element OD 5.88 in and centering ring OD 7.13 in, 0.175 in thick, to ASME B16.20.'),
      ('What is the standard thickness of a spiral wound gasket?','0.175 in (4.5 mm) for the sealing element of gaskets for ASME B16.5 flanges. The inner and centering rings are 0.117 to 0.131 in thick.'),
      ('Is a Class 150 spiral wound gasket the same as Class 300?','No. The winding is the same for most sizes, but the centering ring OD is larger in Class 300 because the bolt circle is larger.'),
      ('When is an inner ring required on a spiral wound gasket?','Inner rings are required with PTFE filler, recommended with flexible graphite filler, and mandatory for some large sizes in high pressure classes under ASME B16.20.'),
      ('What does the centering ring do on a spiral wound gasket?','It locates the gasket centrally on the raised face by bearing against the bolts, which is why its outside diameter changes with the flange class.')],
 ymal=('orifice-flow-meter-flange-rating','Orifice flow meter flange rating'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},D='''+DATA+''';
function f2(x){return x.toFixed(2)}function m(x){return (x*25.4).toFixed(1)}
function table(){var c=$('sw-c').value;$('sw-tab').querySelector('tbody').innerHTML=D.n.map(function(n,i){var r=D.d[c][i];
 if(!r)return '<tr data-i="'+i+'" data-s="'+n+'"><td><b>'+n+'</b></td><td colspan="4">no Class '+c+' gasket in this size</td></tr>';
 return '<tr data-i="'+i+'" data-s="'+n+'"><td><b>'+n+'</b></td><td>'+(r[0]===null?'none':f2(r[0]))+'</td><td>'+(r[1]===null?'none':f2(r[1]))+'</td><td>'+f2(r[2])+'</td><td>'+f2(r[3])+'</td></tr>'}).join('');
 Array.prototype.forEach.call(document.querySelectorAll('#sw-tab tbody tr'),function(t){t.addEventListener('click',function(){$('sw-s').value=t.getAttribute('data-i');calc()})});filt()}
function fig(r){var cx=210,cy=150,sc=180/r[3],h='';
 function ring(d1,d2,fill,y){var a=d1*sc/2,b=d2*sc/2;return '<rect x="'+(cx-b)+'" y="'+y+'" width="'+(b-a)+'" height="16" fill="'+fill+'"/><rect x="'+(cx+a)+'" y="'+y+'" width="'+(b-a)+'" height="16" fill="'+fill+'"/>'}
 if(r[0]!==null)h+=ring(r[0],r[1],'#9fb2d6',103);h+=ring(r[1],r[2],'#1e63b8',100);h+=ring(r[2],r[3],'#c9d3e3',103);
 var L=[[r[3],'Centering ring OD',20],[r[2],'Sealing element OD',44],[r[1],'Sealing element ID',68]];if(r[0]!==null)L.push([r[0],'Inner ring ID',150]);
 L.forEach(function(l,k){var w=l[0]*sc/2,y=l[2],yy=y<100?y:y+20;h+='<line x1="'+(cx-w)+'" y1="'+(y<100?yy+4:yy-4)+'" x2="'+(cx-w)+'" y2="'+(y<100?100:120)+'" stroke="#8a94a6" stroke-dasharray="3 3"/><line x1="'+(cx+w)+'" y1="'+(y<100?yy+4:yy-4)+'" x2="'+(cx+w)+'" y2="'+(y<100?100:120)+'" stroke="#8a94a6" stroke-dasharray="3 3"/><line x1="'+(cx-w)+'" y1="'+(y<100?yy+4:yy-4)+'" x2="'+(cx+w)+'" y2="'+(y<100?yy+4:yy-4)+'" stroke="#13275e"/><text x="'+cx+'" y="'+(y<100?yy:yy+14)+'" text-anchor="middle" font-size="12" fill="#13275e">'+l[1]+' '+f2(l[0])+' in</text>'});
 $('sw-fig').innerHTML=h}
function calc(){var c=$('sw-c').value,i=+$('sw-s').value,n=D.n[i],r=D.d[c][i],st=[];
 Array.prototype.forEach.call(document.querySelectorAll('#sw-tab tbody tr'),function(t){t.classList.toggle('pk',+t.getAttribute('data-i')===i)});
 if(!r){['sw-ir','sw-id','sw-od','sw-cr','sw-mm','sw-w'].forEach(function(k){$(k).textContent='not made'});$('sw-fig').innerHTML='';
  $('sw-steps').innerHTML='<li>ASME B16.5 has no Class '+c+' flange in NPS '+n+(c==='900'?', so Class 1500 dimensions are used for Class 900 in NPS 1/2 to 2 1/2':', Class 2500 flanges stop at NPS 12')+'.</li>';return}
 $('sw-ir').textContent=r[0]===null?'none listed':f2(r[0])+' in';$('sw-id').textContent=f2(r[1])+' in';$('sw-od').textContent=f2(r[2])+' in';$('sw-cr').textContent=f2(r[3])+' in';
 $('sw-mm').textContent=(r[0]===null?'none':m(r[0]))+' / '+m(r[1])+' / '+m(r[2])+' / '+m(r[3])+' mm';
 var w=(r[2]-r[1])/2;$('sw-w').textContent=f2(w)+' in ('+(w*25.4).toFixed(1)+' mm)';
 st.push('ASME B16.20 table for B16.5 flanges, Class '+c+', NPS '+n);
 st.push('Inner ring ID '+(r[0]===null?'not listed':f2(r[0])+' in')+', sealing element ID '+f2(r[1])+' in, sealing element OD '+f2(r[2])+' in, centering ring OD '+f2(r[3])+' in');
 st.push('Winding width = ('+f2(r[2])+' minus '+f2(r[1])+') / 2 = '+f2(w)+' in');
 st.push('mm = inch x 25.4, for example '+f2(r[2])+' x 25.4 = '+m(r[2])+' mm');
 $('sw-steps').innerHTML=st.map(function(x){return '<li>'+x+'</li>'}).join('');fig(r)}
function filt(){var q=$('sw-q').value.trim().toLowerCase();Array.prototype.forEach.call(document.querySelectorAll('#sw-tab tbody tr'),function(t){t.style.display=(!q||t.getAttribute('data-s').indexOf(q)>=0)?'':'none'})}
$('sw-c').addEventListener('change',function(){table();calc()});$('sw-s').addEventListener('change',calc);$('sw-q').addEventListener('input',filt);
Array.prototype.forEach.call(document.querySelectorAll('.tl-ex button'),function(b){b.addEventListener('click',function(){$('sw-c').value=b.getAttribute('data-c');$('sw-s').value=b.getAttribute('data-s');table();calc()})});
table();calc();})();''')
