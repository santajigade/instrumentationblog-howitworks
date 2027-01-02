from tools_logic import CSS
import json
# ASME B16.20 Type R ring joint gaskets for ASME B16.5 flanges.
# Ring dimensions, inches: TME "Style R" ring joint data sheet (cdn.shopify.com .../TME_R.pdf).
# Ring dimensions, mm: wermac.org "Type R Ring Gasket ASME B16.20" and hardhatengineer.com RTJ chart (identical).
# Ring number by NPS and class: wermac.org ring table NPS/class column, cross checked row by row with the TME sheet
# size columns (150 | 300/600 | 900 | 1500 | 2500) and the wermac B16.5 ring joint facing table (Class 150 column,
# notes: Class 400 uses Class 600 sizes to NPS 3 1/2, Class 900 uses Class 1500 sizes to NPS 2 1/2, R30 for lapped
# joints in Class 300 and 600 NPS 3).
# columns: ring, P in, A in, oval B in, oct H in, oct C in, P mm, A mm, B mm, H mm, C mm
RD='''11 1.344 0.250 0.44 0.38 0.170 34.14 6.35 11.2 9.7 4.32
12 1.563 0.313 0.56 0.50 0.206 39.7 7.95 14.2 12.7 5.23
13 1.688 0.313 0.56 0.50 0.206 42.88 7.95 14.2 12.7 5.23
14 1.750 0.313 0.56 0.50 0.206 44.45 7.95 14.2 12.7 5.23
15 1.875 0.313 0.56 0.50 0.206 47.63 7.95 14.2 12.7 5.23
16 2.000 0.313 0.56 0.50 0.206 50.8 7.95 14.2 12.7 5.23
17 2.250 0.313 0.56 0.50 0.206 57.15 7.95 14.2 12.7 5.23
18 2.375 0.313 0.56 0.50 0.206 60.33 7.95 14.2 12.7 5.23
19 2.563 0.313 0.56 0.50 0.206 65.1 7.95 14.2 12.7 5.23
20 2.688 0.313 0.56 0.50 0.206 68.28 7.95 14.2 12.7 5.23
21 2.844 0.438 0.69 0.63 0.305 72.24 11.13 17.5 16 7.75
22 3.250 0.313 0.56 0.50 0.206 82.55 7.95 14.2 12.7 5.23
23 3.250 0.438 0.69 0.63 0.305 82.55 11.13 17.5 16 7.75
24 3.750 0.438 0.69 0.63 0.305 95.25 11.13 17.5 16 7.75
25 4.000 0.313 0.56 0.50 0.206 101.6 7.95 14.2 12.7 5.23
26 4.000 0.438 0.69 0.63 0.305 101.6 11.13 17.5 16 7.75
27 4.250 0.438 0.69 0.63 0.305 107.95 11.13 17.5 16 7.75
28 4.375 0.500 0.75 0.69 0.341 111.13 12.7 19.1 17.5 8.66
29 4.500 0.313 0.56 0.50 0.206 114.3 7.95 14.2 12.7 5.23
30 4.625 0.438 0.69 0.63 0.305 117.48 11.13 17.5 16 7.75
31 4.875 0.438 0.69 0.63 0.305 123.83 11.13 17.5 16 7.75
32 5.000 0.500 0.75 0.69 0.341 127 12.7 19.1 17.5 8.66
33 5.188 0.313 0.56 0.50 0.206 131.78 7.95 14.2 12.7 5.23
34 5.188 0.438 0.69 0.63 0.305 131.78 11.13 17.5 16 7.75
35 5.375 0.438 0.69 0.63 0.305 136.53 11.13 17.5 16 7.75
36 5.875 0.313 0.56 0.50 0.206 149.23 7.95 14.2 12.7 5.23
37 5.875 0.438 0.69 0.63 0.305 149.23 11.13 17.5 16 7.75
38 6.188 0.625 0.88 0.81 0.413 157.18 15.88 22.4 20.6 10.49
39 6.375 0.438 0.69 0.63 0.305 161.93 11.13 17.5 16 7.75
40 6.750 0.313 0.56 0.50 0.206 171.45 7.95 14.2 12.7 5.23
41 7.125 0.438 0.69 0.63 0.305 180.98 11.13 17.5 16 7.75
42 7.500 0.750 1.00 0.94 0.485 190.5 19.05 25.4 23.9 12.32
43 7.625 0.313 0.56 0.50 0.206 193.68 7.95 14.2 12.7 5.23
44 7.625 0.438 0.69 0.63 0.305 193.68 11.13 17.5 16 7.75
45 8.313 0.438 0.69 0.63 0.305 211.15 11.13 17.5 16 7.75
46 8.313 0.500 0.75 0.69 0.341 211.15 12.7 19.1 17.5 8.66
47 9.000 0.750 1.00 0.94 0.485 228.6 19.05 25.4 23.9 12.32
48 9.750 0.313 0.56 0.50 0.206 247.65 7.95 14.2 12.7 5.23
49 10.625 0.438 0.69 0.63 0.305 269.88 11.13 17.5 16 7.75
50 10.625 0.625 0.88 0.81 0.413 269.88 15.88 22.4 20.6 10.49
51 11.000 0.875 1.13 1.06 0.583 279.4 22.23 28.7 26.9 14.81
52 12.000 0.313 0.56 0.50 0.206 304.8 7.95 14.2 12.7 5.23
53 12.750 0.438 0.69 0.63 0.305 323.85 11.13 17.5 16 7.75
54 12.750 0.625 0.88 0.81 0.413 323.85 15.88 22.4 20.6 10.49
55 13.500 1.125 1.44 1.38 0.780 342.9 28.58 36.6 35.1 19.81
56 15.000 0.313 0.56 0.50 0.206 381 7.95 14.2 12.7 5.23
57 15.000 0.438 0.69 0.63 0.305 381 11.13 17.5 16 7.75
58 15.000 0.875 1.13 1.06 0.583 381 22.23 28.7 26.9 14.81
59 15.625 0.313 0.56 0.50 0.206 396.88 7.95 14.2 12.7 5.23
60 16.000 1.250 1.56 1.50 0.879 406.4 31.75 39.6 38.1 22.33
61 16.500 0.438 0.69 0.63 0.305 419.1 11.13 17.5 16 7.75
62 16.500 0.625 0.88 0.81 0.413 419.1 15.88 22.4 20.6 10.49
63 16.500 1.000 1.31 1.25 0.681 419.1 25.4 33.3 31.8 17.3
64 17.875 0.313 0.56 0.50 0.206 454.03 7.95 14.2 12.7 5.23
65 18.500 0.438 0.69 0.63 0.305 469.9 11.13 17.5 16 7.75
66 18.500 0.625 0.88 0.81 0.413 469.9 15.88 22.4 20.6 10.49
67 18.500 1.125 1.44 1.38 0.780 469.9 28.58 36.6 35.1 19.81
68 20.375 0.313 0.56 0.50 0.206 517.53 7.95 14.2 12.7 5.23
69 21.000 0.438 0.69 0.63 0.305 533.4 11.13 17.5 16 7.75
70 21.000 0.750 1.00 0.94 0.485 533.4 19.05 25.4 23.9 12.32
71 21.000 1.125 1.44 1.38 0.780 533.4 28.58 36.6 35.1 19.81
72 22.000 0.313 0.56 0.50 0.206 558.8 7.95 14.2 12.7 5.23
73 23.000 0.500 0.75 0.69 0.341 584.2 12.7 19.1 17.5 8.66
74 23.000 0.750 1.00 0.94 0.485 584.2 19.05 25.4 23.9 12.32
75 23.000 1.250 1.56 1.50 0.879 584.2 31.75 39.6 38.1 22.33
76 26.500 0.313 0.56 0.50 0.206 673.1 7.95 14.2 12.7 5.23
77 27.250 0.625 0.88 0.81 0.413 692.15 15.88 22.4 20.6 10.49
78 27.250 1.000 1.31 1.25 0.681 692.15 25.4 33.3 31.8 17.3
79 27.250 1.375 1.75 1.63 0.977 692.15 34.93 44.5 41.4 24.82'''
R={}
for l in RD.splitlines():
    v=l.split(); R[v[0]]=[float(x) for x in v[1:]]
# inch and mm columns must agree (mm = in x 25.4 within rounding of the printed values)
for k,v in R.items():
    assert abs(v[0]*25.4-v[5])<0.03 and abs(v[1]*25.4-v[6])<0.03 and abs(v[2]*25.4-v[7])<0.15 and abs(v[3]*25.4-v[8])<0.3 and abs(v[4]*25.4-v[9])<0.03,(k,v)
N=['1/2','3/4','1','1 1/4','1 1/2','2','2 1/2','3','3 1/2','4','5','6','8','10','12','14','16','18','20','24']
# classes: 150 | 300, 400, 600 | 900 | 1500 | 2500   ('' = no ring joint flange of that class and size)
M='''- 11 12 12 13
- 13 14 14 16
15 16 16 16 18
17 18 18 18 21
19 20 20 20 23
22 23 24 24 26
25 26 27 27 28
29 31 31 35 32
33 34 - - -
36 37 37 39 38
40 41 41 44 42
43 45 45 46 47
48 49 49 50 51
52 53 53 54 55
56 57 57 58 60
59 61 62 63 -
64 65 66 67 -
68 69 70 71 -
72 73 74 75 -
76 77 78 79 -'''
G=[[None if x=='-' else x for x in l.split()] for l in M.splitlines()]
assert len(G)==len(N) and all(len(r)==5 for r in G)
assert all(x in R for r in G for x in r if x)
# every ring R11 to R79 used at least once except R30 (lapped joint alternative)
used={x for r in G for x in r if x}; assert set(R)-used=={'30'},set(R)-used
# spot checks against the wermac per ring class strings
assert G[11]==['43','45','45','46','47'] and G[7]==['29','31','31','35','32'] and G[0]==[None,'11','12','12','13'] and G[19]==['76','77','78','79',None]
DATA=json.dumps(dict(n=N,g=G,r=R),separators=(',',':'))
OPTS=''.join(f'<option value="{i}"{" selected" if n=="6" else ""}>NPS {n}</option>' for i,n in enumerate(N))

T=dict(sec='pipe-flange-charts',slug='ring-joint-gasket-chart',short='ASME B16.20 R ring numbers and sizes',
 title='Ring Joint Gasket Chart: ASME B16.20 R Numbers by Flange Size',
 desc='Free ring joint gasket chart: ASME B16.20 R ring number for any ASME B16.5 flange, Class 150 to 2500, NPS 1/2 to 24, with pitch diameter, width and height.',
 h1='Ring Joint Gasket Chart (ASME B16.20 R Rings)',
 intro='Pick the flange class and pipe size to get the ring joint gasket number for an ASME B16.5 RTJ flange, with the ASME B16.20 ring dimensions: pitch diameter, width and height of the oval and octagonal ring, in inches and mm. Search the full R11 to R79 table by ring number or size.',
 pills=['Class 150 to 2500','NPS 1/2 to 24','R11 to R79','Oval and octagonal'],
 test="document.getElementById('rj-no').textContent==='R45' && document.getElementById('rj-p').textContent==='8.313 in (211.15 mm)' && document.getElementById('rj-a').textContent==='0.438 in (11.13 mm)' && document.getElementById('rj-h').textContent==='0.63 in (16 mm)' && document.querySelector('#rj-tab tr.pk td').textContent==='R45'",
 css=CSS+'''
.ibuc .rj-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:12px}
.ibuc .rj-tw{max-height:440px;overflow:auto}
.ibuc #rj-tab th{position:sticky;top:0;white-space:nowrap;text-align:center}
.ibuc #rj-tab tr.pk td{background:#d2efdc;font-weight:700}
.ibuc #rj-tab tbody tr{cursor:pointer}
.ibuc .rj-fig{display:block;width:100%;max-width:440px;height:auto;margin:6px auto 12px}''',
 tool='''<div class="rj-g"><div class="ibuc-field"><label for="rj-c">Flange class</label><select id="rj-c"><option value="0">Class 150</option><option value="1" selected>Class 300</option><option value="1b">Class 400</option><option value="1c">Class 600</option><option value="2">Class 900</option><option value="3">Class 1500</option><option value="4">Class 2500</option></select></div>
<div class="ibuc-field"><label for="rj-s">Nominal pipe size</label><select id="rj-s">'''+OPTS+'''</select></div></div>
<div class="tl-ex">Examples: <button type="button" data-c="0" data-s="9">150 NPS 4</button><button type="button" data-c="1" data-s="11">300 NPS 6</button><button type="button" data-c="2" data-s="12">900 NPS 8</button><button type="button" data-c="3" data-s="5">1500 NPS 2</button><button type="button" data-c="4" data-s="14">2500 NPS 12</button></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Ring number</span><b id="rj-no"></b></div><div class="ibuc-o"><span>Pitch diameter P</span><b id="rj-p"></b></div><div class="ibuc-o"><span>Ring width A</span><b id="rj-a"></b></div><div class="ibuc-o"><span>Oval ring height B</span><b id="rj-b"></b></div><div class="ibuc-o"><span>Octagonal ring height H</span><b id="rj-h"></b></div><div class="ibuc-o"><span>Octagonal flat width C</span><b id="rj-cc"></b></div></div>
<svg class="rj-fig" id="rj-fig" viewBox="0 0 440 170" role="img" aria-label="Oval and octagonal ring joint gasket cross sections with width and height"></svg>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="rj-steps"></ol></div>
<div class="ibuc-field"><label for="rj-q">Search the table (ring number or pipe size, for example R45 or 6)</label><input type="text" id="rj-q" placeholder="R45" autocomplete="off"></div>
<div class="ibuc-tw rj-tw"><table class="ibuc-t" id="rj-tab"><thead><tr><th>Ring</th><th>P (in)</th><th>A (in)</th><th>Oval B (in)</th><th>Oct H (in)</th><th>Oct C (in)</th><th>P (mm)</th><th>Used on (Class, NPS)</th></tr></thead><tbody></tbody></table></div>
<p class="tl-small">Ring dimensions to ASME B16.20 for ring joint flanges to ASME B16.5. Classes 300, 400 and 600 use the same ring number for a given size. Always confirm the R number stamped on the flange rim.</p>''',
 how='''<h2>How to Use a Ring Joint Gasket Chart</h2>
<p>A ring type joint (RTJ) flange seals with a solid metal ring that is squeezed into a groove cut in both flange faces. ASME B16.5 gives the groove number for every ring joint flange, and ASME B16.20 gives the matching ring. The ring number is the same as the groove number, so a Class 300, NPS 6 flange has an R45 groove and takes an R45 ring. The number is stamped on the flange rim, for example "R45".</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Dimension</th><th>Meaning</th></tr></thead><tbody>
<tr><td>P, pitch diameter</td><td>diameter at the centre of the ring width; it equals the groove pitch diameter</td></tr>
<tr><td>A, width</td><td>radial width of the ring section</td></tr>
<tr><td>B, oval height</td><td>height of the oval ring</td></tr>
<tr><td>H, octagonal height</td><td>height of the octagonal ring</td></tr>
<tr><td>C, flat width</td><td>width of the flat top of the octagonal ring</td></tr>
</tbody></table></div>
<div class="ibuc-fbox">Ring OD = P + A &nbsp;&nbsp; Ring ID = P &minus; A<br>mm = inch &times; 25.4</div>
<h3>Worked example</h3>
<p>A Class 300, NPS 6 RTJ flange. The chart gives ring R45. ASME B16.20 lists R45 with a pitch diameter of 8.313 in (211.15 mm) and a width of 0.438 in (11.13 mm). The oval ring is 0.69 in (17.5 mm) high, the octagonal ring 0.63 in (16 mm) high with a 0.305 in (7.75 mm) flat. So the octagonal ring measures about 8.313 + 0.438 = 8.751 in across the outside and 8.313 &minus; 0.438 = 7.875 in across the inside. Class 900 NPS 6 uses the same R45, while Class 1500 NPS 6 uses R46, which has the same pitch diameter but a wider 0.500 in section, so the two rings are not interchangeable.</p>
<div class="ibuc-key"><b>Key insight:</b> two rings can share a pitch diameter but differ in width (R45 and R46, R49 and R50, R57 and R58). Match the full R number, never just the diameter. For NPS 3 lapped joints in Class 300 and 600, B16.5 uses R30 in place of R31.</div>
<h3>Oval, octagonal, RX and BX</h3>
<p>Oval and octagonal R rings both fit the modern flat bottom octagonal groove; the octagonal ring seals better and is the usual choice. RX rings are pressure energized rings for API 6B flanges and carry the same numbers as the R grooves they suit; suppliers note the dimensions are not identical, so check the flange drawing before swapping. BX rings are only for API 6BX flanges rated 5000 to 20000 psi and do not fit R or RX grooves. Rings must be softer than the groove (about 15 to 20 HB lower) and are normally not reused.</p>
<p>There are no Class 900 flanges from NPS 1/2 to 2 1/2 (Class 1500 sizes and rings are used), no Class 400 below NPS 4 (Class 600 is used), no Class 150 ring joint flanges below NPS 1 and no Class 2500 above NPS 12. Related: the <a href="https://www.instrumentationblog.in/tools/pipe-flange-charts/spiral-wound-gasket-chart/">spiral wound gasket chart</a>, the <a href="https://www.instrumentationblog.in/tools/pipe-flange-charts/flange-bolt-chart/">flange bolt chart</a> and the <a href="https://www.instrumentationblog.in/tools/pipe-flange-charts/flange-pressure-rating-chart/">flange pressure rating chart</a>.</p>''',
 faq=[('What ring gasket is used on a 6 inch 300 RTJ flange?','R45. It has a pitch diameter of 8.313 in (211.15 mm) and a width of 0.438 in (11.13 mm). Class 600 and 900 NPS 6 flanges also use R45.'),
      ('What does the R number on a ring joint flange mean?','It is the ASME B16.5 groove number. The matching ASME B16.20 ring has the same number, for example an R45 groove takes an R45 ring.'),
      ('Can an oval ring be used in an octagonal groove?','Yes. Both oval and octagonal R rings fit the flat bottom octagonal groove. The octagonal ring gives the better seal and is usually preferred.'),
      ('Are R and RX ring gaskets interchangeable?','RX rings carry the same numbers as the R grooves they fit in API 6B flanges, but their dimensions are not identical, so suppliers advise checking the flange before swapping one for the other.'),
      ('Can a ring joint gasket be reused?','Normally no. The ring deforms plastically into the groove when it is tightened, so a new ring should be fitted each time the joint is opened.')],
 ymal=('orifice-flow-meter-flange-rating','Orifice flow meter flange rating'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},D='''+DATA+''';
var CN=['150','300, 400 and 600','900','1500','2500'],CL={'0':'150','1':'300','1b':'400','1c':'600','2':'900','3':'1500','4':'2500'};
function ci(v){return +String(v).charAt(0)}
function uses(k){var u=[];D.g.forEach(function(r,i){r.forEach(function(x,j){if(x===k)u.push(CN[j]+', NPS '+D.n[i])})});if(k==='30')u.push('300 and 600, NPS 3 lapped joint');return u.join('; ')}
function d3(x){return x.toFixed(3)}function d2(x){return x.toFixed(2)}
function table(){var h=Object.keys(D.r).sort(function(a,b){return a-b}).map(function(k){var r=D.r[k];return '<tr data-k="'+k+'" data-u="'+uses(k)+'"><td><b>R'+k+'</b></td><td>'+d3(r[0])+'</td><td>'+d3(r[1])+'</td><td>'+d2(r[2])+'</td><td>'+d2(r[3])+'</td><td>'+d3(r[4])+'</td><td>'+r[5]+'</td><td style="text-align:left">'+uses(k)+'</td></tr>'}).join('');
 $('rj-tab').querySelector('tbody').innerHTML=h;
 Array.prototype.forEach.call(document.querySelectorAll('#rj-tab tbody tr'),function(t){t.addEventListener('click',function(){var k=t.getAttribute('data-k');for(var i=0;i<D.g.length;i++)for(var j=0;j<5;j++)if(D.g[i][j]===k){$('rj-c').value=String(j);$('rj-s').value=i;calc();return}})})}
function filt(){var q=$('rj-q').value.trim().toUpperCase().replace(/^R */,'');Array.prototype.forEach.call(document.querySelectorAll('#rj-tab tbody tr'),function(t){var k=t.getAttribute('data-k'),u=t.getAttribute('data-u');
 t.style.display=(!q||k===q||(' '+u.toUpperCase()+';').indexOf('NPS '+q+';')>=0)?'':'none'})}
function fig(r){var s=60/r[1]>90/r[3]?90/r[3]:60/r[1];s=Math.min(s,140);var w=r[1]*s,hb=r[2]*s,hh=r[3]*s,c=r[4]*s,y0=130,h='',x1=110,x2=330;
 h+='<ellipse cx="'+x1+'" cy="'+(y0-hb/2)+'" rx="'+(w/2)+'" ry="'+(hb/2)+'" fill="#9fb2d6" stroke="#13275e"/>';
 var cut=(w-c)/2,ch=Math.min(cut*1.2,hh/2.5),xl=x2-w/2,xr=x2+w/2,yt=y0-hh;
 h+='<polygon points="'+[xl+cut,yt,xr-cut,yt,xr,yt+ch,xr,y0-ch,xr-cut,y0,xl+cut,y0,xl,y0-ch,xl,yt+ch].join(',')+'" fill="#1e63b8" stroke="#13275e"/>';
 h+='<text x="'+x1+'" y="160" text-anchor="middle" font-size="12" fill="#13275e">Oval: A '+d3(r[1])+', B '+d2(r[2])+' in</text>';
 h+='<text x="'+x2+'" y="160" text-anchor="middle" font-size="12" fill="#13275e">Octagonal: A '+d3(r[1])+', H '+d2(r[3])+' in</text>';
 h+='<text x="'+x2+'" y="'+(yt-6)+'" text-anchor="middle" font-size="11" fill="#13275e">C '+d3(r[4])+' in</text>';
 $('rj-fig').innerHTML=h}
function calc(){var cv=$('rj-c').value,c=ci(cv),i=+$('rj-s').value,n=D.n[i],k=D.g[i][c],cl=CL[cv],st=[];
 Array.prototype.forEach.call(document.querySelectorAll('#rj-tab tbody tr'),function(t){t.classList.toggle('pk',t.getAttribute('data-k')===k)});
 if(!k){['rj-no','rj-p','rj-a','rj-b','rj-h','rj-cc'].forEach(function(x){$(x).textContent='not made'});$('rj-fig').innerHTML='';
  $('rj-steps').innerHTML='<li>ASME B16.5 lists no Class '+cl+' ring joint flange in NPS '+n+'.</li><li>'+(c===0?'Class 150 ring joint flanges start at NPS 1.':c===4?'Class 2500 stops at NPS 12.':'NPS 3 1/2 ring joint flanges exist only in Class 150 to 600.')+'</li>';return}
 var r=D.r[k];$('rj-no').textContent='R'+k;$('rj-p').textContent=d3(r[0])+' in ('+r[5]+' mm)';$('rj-a').textContent=d3(r[1])+' in ('+r[6]+' mm)';
 $('rj-b').textContent=d2(r[2])+' in ('+r[7]+' mm)';$('rj-h').textContent=d2(r[3])+' in ('+r[8]+' mm)';$('rj-cc').textContent=d3(r[4])+' in ('+r[9]+' mm)';
 st.push('ASME B16.5 ring joint table, column Class '+CN[c]+(cl==='400'||cl==='600'||cl==='300'?' (300, 400 and 600 share one column)':'')+', row NPS '+n+': groove R'+k+'.');
 if(cl==='900'&&i<7)st.push('There is no Class 900 flange in NPS '+n+'; the Class 1500 flange and ring are used.');
 if(cl==='400'&&i<9)st.push('There is no Class 400 flange below NPS 4; the Class 600 flange is used.');
 if(k==='31'&&c===1)st.push('For a lapped joint in Class 300 and 600, R30 is used instead of R31.');
 st.push('ASME B16.20 ring R'+k+': P = '+d3(r[0])+' in, A = '+d3(r[1])+' in, oval B = '+d2(r[2])+' in, octagonal H = '+d2(r[3])+' in, C = '+d3(r[4])+' in.');
 st.push('Octagonal ring OD = P + A = '+d3(r[0]+r[1])+' in, ID = P \u2212 A = '+d3(r[0]-r[1])+' in.');
 $('rj-steps').innerHTML=st.map(function(s){return '<li>'+s+'</li>'}).join('');fig(r)}
$('rj-c').addEventListener('change',calc);$('rj-s').addEventListener('change',calc);$('rj-q').addEventListener('input',filt);
Array.prototype.forEach.call(document.querySelectorAll('.tl-ex button'),function(b){b.addEventListener('click',function(){$('rj-c').value=b.getAttribute('data-c');$('rj-s').value=b.getAttribute('data-s');calc()})});
table();calc();})();''')
