from tools_more import EX
import json, math
# Sources opened 2026-12-22:
# Densities (kg/m3): Engineering ToolBox "Metals and Alloys, Densities" (metal-alloys-densities-d_50) and
#   Wermac "Density of metal" (both agree): steel 7850, SS 304/304L 7930, SS 316/316L 8000, aluminium 2712,
#   Al 6061 2720, brass 60/40 8520, copper 8940, phosphor bronze 8900, titanium 4500, zinc 7135, lead 11340, nickel 8908.
# Pipe weight: EPCLAND steel pipe weight chart W = 0.0246615 (D - t) t kg/m (steel 7850 kg/m3), ASME B36.10M rows
#   2 in Sch 40 60.3 x 3.91 = 5.44, 4 in Sch 40 114.3 x 6.02 = 16.07, 6 in Sch 40 168.3 x 7.11 = 28.26 kg/m;
#   projectmaterials "How to calculate pipe weight" worked example 6 in Sch 40: 28.26 kg/m, 169.6 kg per 6 m length.
M=[('Mild steel, carbon steel',7850),('Stainless steel 304, 304L',7930),('Stainless steel 316, 316L',8000),
   ('Aluminium (pure)',2712),('Aluminium alloy 6061',2720),('Brass 60/40',8520),('Copper',8940),('Phosphor bronze',8900),
   ('Titanium',4500),('Zinc',7135),('Nickel',8908),('Lead',11340)]
def kgm(shape,a,b,r):
    A={'r':math.pi/4*a*a,'s':a*a,'h':math.sqrt(3)/2*a*a,'p':math.pi*(a-b)*b,'f':a*b}[shape]
    return A*r/1e6
# correctness gate: published ASME B36.10M steel pipe weights
for D,t,e in [(60.3,3.91,5.44),(114.3,6.02,16.07),(168.3,7.11,28.26)]: assert abs(kgm('p',D,t,7850)-e)<0.011,(D,t)
assert round(kgm('p',168.3,7.11,7850),2)==28.26 and round(kgm('p',168.3,7.11,7850)*6,2)==169.58
assert round(kgm('f',1000,10,7850),1)==78.5
def row(n,r): return f'<tr><td>{n}</td><td>{r/1000:.3f}</td><td>{r:,}</td><td>{kgm("r",25,0,r):.3f}</td><td>{r/7850:.3f}</td></tr>'
P='https://www.instrumentationblog.in/tools/pipe-flange-charts/'
Q='https://www.instrumentationblog.in/tools/mechanical-charts/'
OPT=''.join(f'<option value="{i}">{n} ({r} kg/m³)</option>' for i,(n,r) in enumerate(M))+'<option value="c">Custom density</option>'
T=dict(sec='mechanical-charts',slug='metal-weight-calculator',short='Plate, round, square, hex bar and pipe weight in 12 metals',
 title='Metal Weight Calculator: Plate, Round Bar, Hex Bar and Pipe',
 desc='Free metal weight calculator for plate, round bar, square bar, hex bar and pipe in steel, stainless steel, aluminium, brass, copper and more, in kg and lb.',
 h1='Metal Weight Calculator',
 intro='Find the weight of a plate, flat bar, round bar, square bar, hex bar or pipe in steel, stainless steel, aluminium, brass, copper and other metals. Enter the size and length and read the weight per metre, per piece and for the whole lot in kg and lb.',
 pills=['5 shapes','12 metals plus custom','kg/m, kg and lb','Matches ASME B36.10M pipe weights'],
 test="document.getElementById('mw-pm').textContent==='28.26 kg/m' && document.getElementById('mw-pc').textContent==='169.58 kg' && document.querySelectorAll('#mw-tab tbody tr').length===12",
 css=EX+'''
.ibuc .mw-tab tbody tr{cursor:pointer}''',
 tool='''<div class="tl-row"><button type="button" class="tl-btn" data-mw="0">6 inch Sch 40 steel pipe, 6 m</button><button type="button" class="tl-btn" data-mw="1">20 mm round bar, 6 m</button><button type="button" class="tl-btn" data-mw="2">SS 304 sheet 2500 x 1250 x 3</button><button type="button" class="tl-btn" data-mw="3">Brass hex 24 mm AF, 3 m</button></div>
<div class="g2"><div class="ibuc-field"><label for="mw-sh">Shape</label><select id="mw-sh"><option value="p" selected>Pipe or round tube</option><option value="r">Round bar</option><option value="s">Square bar</option><option value="h">Hex bar</option><option value="f">Plate, sheet or flat bar</option></select></div>
<div class="ibuc-field"><label for="mw-m">Metal</label><select id="mw-m">'''+OPT+'''</select></div>
<div class="ibuc-field"><label for="mw-r">Density (kg/m³)</label><input type="number" id="mw-r" value="7850" min="0" step="any"></div>
<div class="ibuc-field"><label for="mw-a" id="mw-al">Outside diameter (mm)</label><input type="number" id="mw-a" value="168.3" min="0" step="any"></div>
<div class="ibuc-field" id="mw-bw"><label for="mw-b" id="mw-bl">Wall thickness (mm)</label><input type="number" id="mw-b" value="7.11" min="0" step="any"></div>
<div class="ibuc-field"><label for="mw-l">Length</label><input type="number" id="mw-l" value="6" min="0" step="any"></div>
<div class="ibuc-field"><label for="mw-lu">Length unit</label><select id="mw-lu"><option value="m" selected>m</option><option value="mm">mm</option><option value="ft">ft</option></select></div>
<div class="ibuc-field"><label for="mw-q">Quantity (pieces)</label><input type="number" id="mw-q" value="1" min="1" step="1"></div></div>
<div class="ibuc-status ibuc-warn" id="mw-w" style="display:none"></div>
<div class="ibuc-out" id="mw-out"><div class="ibuc-o main"><span>Weight per metre</span><b id="mw-pm"></b></div><div class="ibuc-o main"><span>Weight of one piece</span><b id="mw-pc"></b></div><div class="ibuc-o"><span>Total weight</span><b id="mw-tk"></b></div><div class="ibuc-o"><span>Total in pounds</span><b id="mw-tl"></b></div><div class="ibuc-o"><span id="mw-xl">Weight per foot</span><b id="mw-x"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="mw-steps"></ol></div>
<h3 style="margin-top:18px">Metal density table</h3>
<div class="tl-row"><input type="text" id="mw-s" placeholder="Search a metal, for example brass" aria-label="Search the metal density table"></div>
<div class="ibuc-tw"><table class="ibuc-t mw-tab" id="mw-tab"><thead><tr><th>Metal</th><th>g/cm³</th><th>kg/m³</th><th>25 mm round bar (kg/m)</th><th>Weight vs steel</th></tr></thead><tbody></tbody></table></div>
<p class="tl-small">Click a row to use that metal. Densities from the Engineering ToolBox and Wermac metal density tables. Real stock varies slightly with alloy and mill tolerance.</p>''',
 how='''<h2>How to Calculate Metal Weight</h2>
<p>The weight of any bar, plate or pipe is its volume multiplied by the density of the metal. For long stock it is easiest to work per metre: find the cross section area, multiply by the density, then multiply by the length.</p>
<div class="ibuc-fbox">Weight per metre (kg/m) = A × ρ ÷ 1,000,000<br>A = cross section area in mm², ρ = density in kg/m³<br>Piece weight (kg) = kg/m × length (m)</div>
<p>The million comes from the units: 1 m of a bar with an area of 1 mm² holds 0.000001 m³ of metal.</p>
<h3>Cross section area of each shape</h3>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Shape</th><th>Area A (mm²)</th><th>Steel shortcut (kg/m)</th></tr></thead><tbody>
<tr><td>Round bar, diameter d</td><td>π ÷ 4 × d²</td><td>0.006165 × d²</td></tr>
<tr><td>Square bar, side a</td><td>a²</td><td>0.00785 × a²</td></tr>
<tr><td>Hex bar, across flats s</td><td>0.866 × s²</td><td>0.006798 × s²</td></tr>
<tr><td>Plate or flat bar, width w, thickness t</td><td>w × t</td><td>0.00785 × w × t</td></tr>
<tr><td>Pipe or tube, outside diameter D, wall t</td><td>π × (D − t) × t</td><td>0.0246615 × (D − t) × t</td></tr>
</tbody></table></div>
<p>The pipe line is the formula used for the weights in ASME B36.10M for carbon steel pipe, with steel taken as 7850 kg/m³. For any other metal, multiply a steel result by the "weight vs steel" factor in the density table, or simply pick the metal in the calculator.</p>
<h3>Worked example</h3>
<p>Find the weight of a 6 m length of 6 inch Schedule 40 carbon steel pipe. The outside diameter is 168.3 mm and the wall is 7.11 mm.</p>
<p>Weight per metre = 0.0246615 × (168.3 − 7.11) × 7.11 = 0.0246615 × 161.19 × 7.11 = 28.26 kg/m. One 6 m length weighs 28.26 × 6 = 169.58 kg, about 169.6 kg. This matches the 28.26 kg/m printed in the ASME B36.10M weight tables.</p>
<p>The same check works for 2 inch Schedule 40 (60.3 × 3.91 mm), which gives 5.44 kg/m, and 4 inch Schedule 40 (114.3 × 6.02 mm), which gives 16.08 kg/m against 16.07 in the table, a difference that comes only from rounding.</p>
<h3>Plate and sheet</h3>
<p>For plate, enter the width and thickness in mm and the length. A steel plate 1 m wide and 10 mm thick weighs 78.5 kg per metre of length, which is also 78.5 kg/m². Every millimetre of steel plate thickness adds 7.85 kg per square metre.</p>
<h3>Why the real weight can differ</h3>
<p>Mill stock is rolled to a tolerance, so a real bar or pipe can be a few percent heavier or lighter than the nominal size. Pipe weights in catalogues are plain end weights without couplings. Alloys within one family also differ a little: the density table gives 7930 kg/m³ for 304 stainless and 8000 kg/m³ for 316, so the same pipe in 316 is about 2 percent heavier than in carbon steel.</p>
<div class="ibuc-key"><b>Key insight:</b> for a quick estimate in your head, steel round bar weighs about d² ÷ 162 kg/m. A 20 mm bar is 400 ÷ 162, about 2.47 kg/m. Aluminium is roughly one third of steel, and brass and copper are about 8 to 14 percent heavier.</div>
<p>To find the outside diameter and wall for a pipe size, use the <a href="'''+P+'''pipe-schedule-chart/">pipe schedule chart</a>. For the weight of a pipe full of liquid, see the <a href="'''+P+'''pipe-volume-weight-calculator/">pipe volume and weight calculator</a>, and to choose a stainless grade use the <a href="'''+Q+'''stainless-steel-grades-chart/">stainless steel grades chart</a>.</p>''',
 faq=[('How do you calculate the weight of a steel round bar?','Weight in kg/m = 0.006165 x d squared, with d in mm. A 20 mm bar weighs about 2.47 kg/m. Multiply by the length in metres for the piece weight.'),
      ('What is the formula for steel pipe weight per metre?','W = 0.0246615 x (OD minus wall) x wall, with OD and wall in mm, gives kg/m for carbon steel at 7850 kg/m³. It is the formula behind the ASME B36.10M weight tables.'),
      ('What is the density of stainless steel?','About 7930 kg/m³ for 304 and 304L and 8000 kg/m³ for 316 and 316L, slightly more than carbon steel at 7850 kg/m³.'),
      ('How much does a 1 mm steel sheet weigh per square metre?','7.85 kg per square metre. Multiply by the thickness in mm for thicker plate, so 10 mm plate weighs 78.5 kg/m².'),
      ('Is aluminium lighter than steel?','Yes. Aluminium 6061 is 2720 kg/m³, about 35 percent of the weight of the same steel part at 7850 kg/m³.')],
 ymal=('material-take-off-mto-guide','Material Take Off Guide: 7 Essential MTO Components'),
 js='var MW='+json.dumps(M,ensure_ascii=False)+r''';
(function(){var $=function(i){return document.getElementById(i)};
function n(x,d){var s=Math.abs(x).toFixed(d).split('.');s[0]=s[0].replace(/\B(?=(\d{3})+(?!\d))/g,',');return s.join('.')}
function num(i){return $(i).value===''?NaN:+$(i).value}
var L={p:['Outside diameter (mm)','Wall thickness (mm)'],r:['Diameter (mm)',''],s:['Side (mm)',''],h:['Across flats (mm)',''],f:['Width (mm)','Thickness (mm)']};
var NM={p:'pipe',r:'round bar',s:'square bar',h:'hex bar',f:'plate'};
function warn(t){$('mw-w').textContent=t;$('mw-w').style.display='';$('mw-out').style.display='none';$('mw-steps').innerHTML=''}
function calc(){var sh=$('mw-sh').value,a=num('mw-a'),b=num('mw-b'),r=num('mw-r'),l=num('mw-l'),lu=$('mw-lu').value,q=num('mw-q'),st=[],A,af;
 $('mw-al').textContent=L[sh][0];$('mw-bw').style.display=L[sh][1]?'':'none';if(L[sh][1])$('mw-bl').textContent=L[sh][1];
 $('mw-w').style.display='none';$('mw-out').style.display='';tab();
 if(!(r>0)){warn('Enter a density above zero.');return}if(!(a>0)){warn('Enter '+L[sh][0].toLowerCase().replace(' (mm)','')+' above zero.');return}
 if(L[sh][1]&&!(b>0)){warn('Enter '+L[sh][1].toLowerCase().replace(' (mm)','')+' above zero.');return}
 if(sh==='p'&&2*b>=a){warn('The wall is too thick: twice the wall must be less than the outside diameter.');return}
 if(!(l>0)){warn('Enter a length above zero.');return}if(!(q>=1)){warn('Enter a quantity of 1 or more.');return}
 if(sh==='p'){A=Math.PI*(a-b)*b;af='π × ('+a+' − '+b+') × '+b}else if(sh==='r'){A=Math.PI/4*a*a;af='π ÷ 4 × '+a+'²'}else if(sh==='s'){A=a*a;af=a+'²'}else if(sh==='h'){A=Math.sqrt(3)/2*a*a;af='0.866 × '+a+'²'}else{A=a*b;af=a+' × '+b}
 st.push('Cross section area of the '+NM[sh]+': A = '+af+' = '+n(A,2)+' mm²');
 var pm=A*r/1e6,lm={m:l,mm:l/1000,ft:l*0.3048}[lu],pc=pm*lm,tk=pc*q;
 st.push('Weight per metre = A × ρ ÷ 1,000,000 = '+n(A,2)+' × '+r+' ÷ 1,000,000 = '+n(pm,3)+' kg/m');
 st.push('Length: '+l+' '+lu+(lu==='m'?'':' = '+(+lm.toFixed(4))+' m')+', so one piece = '+n(pm,3)+' × '+(+lm.toFixed(4))+' = '+n(pc,2)+' kg');
 if(q>1)st.push('Total for '+q+' pieces = '+n(pc,2)+' × '+q+' = '+n(tk,2)+' kg');
 st.push('In pounds: kg ÷ 0.45359237 = '+n(tk/0.45359237,2)+' lb');
 $('mw-pm').textContent=n(pm,pm>=0.1?2:4)+' kg/m';$('mw-pc').textContent=n(pc,2)+' kg';$('mw-tk').textContent=n(tk,2)+' kg';$('mw-tl').textContent=n(tk/0.45359237,2)+' lb';
 if(sh==='f'){$('mw-xl').textContent='Weight per square metre';$('mw-x').textContent=n(b*r/1000,2)+' kg/m²'}else{$('mw-xl').textContent='Weight per foot';$('mw-x').textContent=n(pm*0.3048/0.45359237,3)+' lb/ft'}
 $('mw-steps').innerHTML=st.map(function(x){return '<li>'+x+'</li>'}).join('')}
function tab(){var s=$('mw-s').value.toLowerCase(),v=$('mw-m').value,tb=$('mw-tab').tBodies[0];
 tb.innerHTML=MW.map(function(m,i){return m[0].toLowerCase().indexOf(s)<0?'':'<tr data-i="'+i+'"'+(String(i)===v?' class="pk"':'')+'><td>'+m[0]+'</td><td>'+(m[1]/1000).toFixed(3)+'</td><td>'+n(m[1],0)+'</td><td>'+(Math.PI/4*625*m[1]/1e6).toFixed(3)+'</td><td>'+(m[1]/7850).toFixed(3)+'</td></tr>'}).join('');
 Array.prototype.forEach.call(tb.rows,function(tr){tr.addEventListener('click',function(){pick(tr.getAttribute('data-i'));calc()})})}
function pick(i){$('mw-m').value=i;if(i!=='c')$('mw-r').value=MW[+i][1]}
$('mw-m').addEventListener('change',function(){pick(this.value);calc()});
$('mw-r').addEventListener('input',function(){$('mw-m').value='c';calc()});
['mw-sh','mw-lu'].forEach(function(i){$(i).addEventListener('change',calc)});['mw-a','mw-b','mw-l','mw-q'].forEach(function(i){$(i).addEventListener('input',calc)});$('mw-s').addEventListener('input',tab);
var X=[['p','0',168.3,7.11,6,'m'],['r','0',20,'',6,'m'],['f','1',1250,3,2500,'mm'],['h','5',24,'',3,'m']];
Array.prototype.forEach.call(document.querySelectorAll('[data-mw]'),function(bt){bt.addEventListener('click',function(){var x=X[+bt.getAttribute('data-mw')];$('mw-sh').value=x[0];pick(x[1]);$('mw-a').value=x[2];$('mw-b').value=x[3];$('mw-l').value=x[4];$('mw-lu').value=x[5];$('mw-q').value=1;calc()})});
calc();})();''')
