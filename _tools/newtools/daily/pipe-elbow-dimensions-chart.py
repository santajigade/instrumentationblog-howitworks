from tools_logic import CSS
import json
P='https://www.instrumentationblog.in/tools/pipe-flange-charts/'
# ASME B16.9 butt welding elbow dimensions in mm, as printed by wermac.org (dim_elbows_a: LR 90, LR 45, 3D 90, 3D 45;
# dim_elbows_b: SR 90 for NPS 1 to 24; dim_elbows_c: 180 degree LR return O and K), cross checked 2026-12-19 with the
# projectmaterials.com B16.9 chart (LR 90 and SR 90 agree for every size). Projectmaterials 45 degree column is not used:
# it does not match the geometry. Correctness gate in Python: LR 90 = 1.5 x NPS x 25.4, SR 90 = NPS x 25.4,
# 3D = 3 x NPS x 25.4, 45 degree = R x tan(22.5), 180 O = 2R, K = R + OD/2; all rows match from NPS 1 upward;
# NPS 1/2 and 3/4 use the fixed minimum values printed in the standard.
# NPS label, nps value, DN, OD, LR90, LR45, SR90, 3D90, 3D45, 180LR O, 180LR K
R=[('1/2',0.5,15,21.3,38,16,None,None,None,76,48),('3/4',0.75,20,26.7,38,19,None,57,24,76,51),
('1',1,25,33.4,38,22,25,76,31,76,56),('1 1/4',1.25,32,42.2,48,25,32,95,39,95,70),('1 1/2',1.5,40,48.3,57,29,38,114,47,114,83),
('2',2,50,60.3,76,35,51,152,63,152,106),('2 1/2',2.5,65,73,95,44,64,190,79,190,132),('3',3,80,88.9,114,51,76,229,95,229,159),
('3 1/2',3.5,90,101.6,133,57,89,267,111,267,184),('4',4,100,114.3,152,64,102,305,127,305,210),('5',5,125,141.3,190,79,127,381,157,381,262),
('6',6,150,168.3,229,95,152,457,189,457,313),('8',8,200,219.1,305,127,203,610,252,610,414),('10',10,250,273,381,159,254,762,316,762,518),
('12',12,300,323.8,457,190,305,914,378,914,619),('14',14,350,355.6,533,222,356,1067,441,1067,711),('16',16,400,406.4,610,254,406,1219,505,1219,813),
('18',18,450,457,686,286,457,1372,568,1372,914),('20',20,500,508,762,318,508,1524,632,1524,1016),('22',22,550,559,838,343,559,1676,694,1676,1118),
('24',24,600,610,914,381,610,1829,757,1829,1219)]
DATA=json.dumps([dict(n=r[0],dn=r[2],od=r[3],lr=r[4],l45=r[5],sr=r[6],d3=r[7],d345=r[8],o=r[9],k=r[10]) for r in R])
OPTS=''.join(f'<option value="{i}"{" selected" if r[0]=="4" else ""}>NPS {r[0]} (DN {r[2]})</option>' for i,r in enumerate(R))
EL=[('lr','90 degree long radius (1.5D)'),('l45','45 degree long radius'),('sr','90 degree short radius (1D)'),('d3','90 degree 3D'),('d345','45 degree 3D'),('none','Straight end (no elbow)')]
def esel(i): return ''.join(f'<option value="{k}"{" selected" if k=="lr" else ""}>{v}</option>' for k,v in EL)
d=lambda x:'' if x is None else str(x)
TAB='<thead><tr><th>NPS</th><th>DN</th><th>OD</th><th>LR 90 A</th><th>LR 45 B</th><th>SR 90 A</th><th>3D 90 A</th><th>3D 45 B</th><th>180 LR O</th><th>180 LR K</th></tr></thead><tbody>'+''.join(f'<tr data-i="{i}"><td><b>{r[0]}</b></td><td>{r[2]}</td><td>{r[3]}</td><td>{r[4]}</td><td>{r[5]}</td><td>{d(r[6])}</td><td>{d(r[7])}</td><td>{d(r[8])}</td><td>{r[9]}</td><td>{r[10]}</td></tr>' for i,r in enumerate(R))+'</tbody>'
T=dict(sec='pipe-flange-charts',slug='pipe-elbow-dimensions-chart',short='ASME B16.9 LR, SR and 3D centre to end',
 title='Pipe Elbow Dimensions Chart: ASME B16.9 LR, SR, 45 and 90',
 desc='Free pipe elbow dimensions chart to ASME B16.9: 90 and 45 degree long radius, short radius and 3D centre to end in mm, NPS 1/2 to 24, with cut length.',
 h1='Pipe Elbow Dimensions Chart (ASME B16.9)',
 intro='Pick a pipe size to read the ASME B16.9 centre to end dimensions of butt welding elbows: 90 and 45 degree long radius, 90 degree short radius, 3D bends and 180 degree returns, all in mm. The cut length calculator then takes the elbow dimensions off a centre to centre distance to give the pipe length to cut.',
 pills=['NPS 1/2 to 24','LR, SR and 3D','45, 90 and 180 degree','Pipe cut length'],
 test="document.getElementById('pe-lr').textContent==='152 mm' && document.getElementById('pe-l45').textContent==='64 mm' && document.getElementById('pe-cut').textContent==='696 mm' && document.querySelectorAll('#pe-tab tbody tr').length===21 && document.querySelector('#pe-tab tr.pe-on td').textContent==='4'",
 css=CSS+'''
.ibuc .pe-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:12px}
.ibuc #pe-tab tr.pe-on td{background:#fff4e0;font-weight:700}
.ibuc #pe-tab td,.ibuc #pe-tab th{text-align:center;white-space:nowrap}''',
 tool='''<div class="pe-g"><div class="ibuc-field"><label for="pe-n">Pipe size</label><select id="pe-n">'''+OPTS+'''</select></div></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>90 degree long radius, A</span><b id="pe-lr"></b></div><div class="ibuc-o main"><span>45 degree long radius, B</span><b id="pe-l45"></b></div><div class="ibuc-o"><span>90 degree short radius, A</span><b id="pe-sr"></b></div><div class="ibuc-o"><span>3D 90 / 3D 45</span><b id="pe-3d"></b></div><div class="ibuc-o"><span>Outside diameter</span><b id="pe-od"></b></div><div class="ibuc-o"><span>180 LR return O / K</span><b id="pe-180"></b></div></div>
<h3 style="margin-top:18px">Pipe cut length between two fittings</h3>
<div class="pe-g"><div class="ibuc-field"><label for="pe-cc">Centre to centre distance (mm)</label><input type="number" id="pe-cc" value="1000" min="0" step="1"></div>
<div class="ibuc-field"><label for="pe-e1">Fitting at end 1</label><select id="pe-e1">'''+esel(1)+'''</select></div>
<div class="ibuc-field"><label for="pe-e2">Fitting at end 2</label><select id="pe-e2">'''+esel(2)+'''</select></div>
<div class="ibuc-field"><label for="pe-gap">Weld root gap per joint (mm)</label><input type="number" id="pe-gap" value="0" min="0" step="0.5"></div></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Pipe cut length</span><b id="pe-cut"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="pe-steps"></ol></div>
<h3 style="margin-top:18px">ASME B16.9 elbow dimensions, mm</h3>
<div class="ibuc-tw"><table class="ibuc-t" id="pe-tab">'''+TAB+'''</table></div>
<p class="tl-small">Blank cells: size not listed for that elbow type. Click a row to select it.</p>''',
 how='''<h2>How to Read ASME B16.9 Elbow Dimensions</h2>
<p>ASME B16.9 covers factory made wrought butt welding fittings. For an elbow the key dimension is the centre to end distance: from the centre point of the bend (where the two pipe centre lines meet) to the welding end. Pipers call it the take out, because it is subtracted from the centre to centre distance on an isometric to find the length of pipe to cut.</p>
<h3>Long radius, short radius and 3D</h3>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Elbow</th><th>Bend radius</th><th>NPS 4 centre to end</th><th>Typical use</th></tr></thead><tbody>
<tr><td>90 degree long radius (LR)</td><td>1.5 &times; NPS</td><td>152 mm</td><td>Default for process piping, lower pressure drop</td></tr>
<tr><td>45 degree long radius</td><td>1.5 &times; NPS</td><td>64 mm</td><td>Offsets and gentle direction changes</td></tr>
<tr><td>90 degree short radius (SR)</td><td>1 &times; NPS</td><td>102 mm</td><td>Tight spaces, higher pressure drop</td></tr>
<tr><td>90 degree 3D</td><td>3 &times; NPS</td><td>305 mm</td><td>Pigging lines, slurry, low erosion</td></tr>
</tbody></table></div>
<p>The radius is based on nominal size in inches, so an NPS 4 long radius elbow has a centre to end of 1.5 &times; 4 = 6 in, which is 152 mm. A 45 degree elbow of the same radius is shorter: its centre to end is R &times; tan(22.5&deg;). For NPS 1/2 and 3/4 the standard keeps a fixed 38 mm long radius centre to end, so the 1.5D rule does not apply to those two sizes.</p>
<p>The values in the chart are the wermac.org reproduction of ASME B16.9 in mm, checked against the 1.5D, 1D and 3D geometry for every size. Tolerance on the LR and SR centre to end is &plusmn;2 mm up to NPS 24, and wall thickness must be at least 87.5 % of the nominal wall ordered.</p>
<h3>Worked example: pipe cut length</h3>
<p>An NPS 4 line has two 90 degree long radius elbows 1000 mm apart, centre to centre, on the isometric. Each elbow takes out 152 mm:</p>
<div class="ibuc-fbox">Cut length = centre to centre &minus; take out 1 &minus; take out 2 &minus; weld gaps<br>1000 &minus; 152 &minus; 152 &minus; 0 = 696 mm</div>
<p>If the welding procedure uses a root gap, add it to the calculator: with a 3 mm gap at each of the two joints the cut length becomes 690 mm. The calculator above opens with this example.</p>
<div class="ibuc-key"><b>Key insight:</b> the 180 degree return is not two 90 degree elbows. For a long radius return the centre to centre O is twice the bend radius, and the back to face K is the radius plus half the outside diameter, so check both when two parallel runs must line up.</div>
<h3>Related tools</h3>
<p>Find pipe wall thickness in the <a href="'''+P+'''pipe-schedule-chart/">pipe schedule chart</a>, convert sizes with the <a href="'''+P+'''nps-to-dn-converter/">NPS to DN converter</a>, and check the mating flange in the <a href="'''+P+'''flange-dimensions-chart/">flange dimensions chart</a>.</p>''',
 faq=[('What is the centre to end of a 90 degree long radius elbow?','1.5 times the nominal pipe size in inches. An NPS 4 LR elbow is 152 mm and an NPS 6 is 229 mm, to ASME B16.9.'),
      ('What is the difference between LR and SR elbows?','A long radius elbow has a bend radius of 1.5 x NPS; a short radius elbow has 1 x NPS. SR elbows save space but cause more pressure drop.'),
      ('How do you calculate the centre to end of a 45 degree elbow?','Multiply the bend radius by tan 22.5 degrees (0.414). For an NPS 4 long radius elbow, 152.4 x 0.414 = 63 mm, listed as 64 mm in B16.9.'),
      ('What is elbow take out?','The centre to end dimension that is subtracted from the centre to centre distance to find the length of pipe to cut.'),
      ('What is a 3D elbow?','An elbow with a bend radius of 3 times the nominal size, used where flow must turn gently, such as in pigging and slurry lines.')],
 ymal=('pipe-expansion-loop-in-steam-piping','Pipe Expansion Loop in Steam Piping'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},D='''+DATA+''',L={lr:'90 degree LR',l45:'45 degree LR',sr:'90 degree SR',d3:'90 degree 3D',d345:'45 degree 3D',none:'straight end'};
function mm(v){return v===null?'not listed':v+' mm'}
function draw(){var i=+$('pe-n').value,r=D[i];$('pe-lr').textContent=mm(r.lr);$('pe-l45').textContent=mm(r.l45);$('pe-sr').textContent=mm(r.sr);
 $('pe-3d').textContent=(r.d3===null?'not listed':r.d3+' / '+r.d345+' mm');$('pe-od').textContent=r.od+' mm';$('pe-180').textContent=r.o+' / '+r.k+' mm';
 Array.prototype.forEach.call(document.querySelectorAll('#pe-tab tbody tr'),function(t){t.classList.toggle('pe-on',+t.getAttribute('data-i')===i)});
 var cc=parseFloat($('pe-cc').value),g=parseFloat($('pe-gap').value)||0,k1=$('pe-e1').value,k2=$('pe-e2').value,t1=k1==='none'?0:r[k1],t2=k2==='none'?0:r[k2],st=['Size chosen: NPS '+r.n+' (DN '+r.dn+'), OD '+r.od+' mm'];
 if(t1===null||t2===null||!(cc>=0)){$('pe-cut').textContent=t1===null||t2===null?'Elbow not listed for this size':'Enter a distance';st.push('Pick an elbow type that B16.9 lists for this size');$('pe-steps').innerHTML=st.map(function(x){return '<li>'+x+'</li>'}).join('');return}
 var j=(k1==='none'?0:1)+(k2==='none'?0:1),c=cc-t1-t2-j*g;
 st.push('Take out at end 1 ('+L[k1]+'): '+t1+' mm');st.push('Take out at end 2 ('+L[k2]+'): '+t2+' mm');st.push('Weld gaps: '+j+' &times; '+g+' = '+(j*g)+' mm');
 st.push('Cut length = '+cc+' &minus; '+t1+' &minus; '+t2+' &minus; '+(j*g)+' = '+(Math.round(c*10)/10)+' mm');
 $('pe-cut').textContent=c<0?'Fittings overlap: distance too short':(Math.round(c*10)/10)+' mm';$('pe-steps').innerHTML=st.map(function(x){return '<li>'+x+'</li>'}).join('')}
Array.prototype.forEach.call(document.querySelectorAll('#pe-tab tbody tr'),function(t){t.style.cursor='pointer';t.addEventListener('click',function(){$('pe-n').value=t.getAttribute('data-i');draw()})});
['pe-n','pe-e1','pe-e2'].forEach(function(i){$(i).addEventListener('change',draw)});['pe-cc','pe-gap'].forEach(function(i){$(i).addEventListener('input',draw)});draw();})();''')
