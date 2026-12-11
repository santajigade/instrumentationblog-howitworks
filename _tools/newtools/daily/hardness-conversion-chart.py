from tools_logic import CSS
import json
# ASTM E140-07 Table 1 (nonaustenitic steels, Rockwell C range): HRC, HV, HBW (3000 kgf, 10 mm carbide ball, values in
# parentheses outside the E10 recommended range, blank for 66 to 68), HRA, HR15N. Same values in E140-02.
T1=[(68,940,None,85.6,93.2),(67,900,None,85.0,92.9),(66,865,None,84.5,92.5),(65,832,-739,83.9,92.2),(64,800,-722,83.4,91.8),
(63,772,-705,82.8,91.4),(62,746,-688,82.3,91.1),(61,720,-670,81.8,90.7),(60,697,-654,81.2,90.2),(59,674,634,80.7,89.8),
(58,653,615,80.1,89.3),(57,633,595,79.6,88.9),(56,613,577,79.0,88.3),(55,595,560,78.5,87.9),(54,577,543,78.0,87.4),
(53,560,525,77.4,86.9),(52,544,512,76.8,86.4),(51,528,496,76.3,85.9),(50,513,481,75.9,85.5),(49,498,469,75.2,85.0),
(48,484,455,74.7,84.5),(47,471,443,74.1,83.9),(46,458,432,73.6,83.5),(45,446,421,73.1,83.0),(44,434,409,72.5,82.5),
(43,423,400,72.0,82.0),(42,412,390,71.5,81.5),(41,402,381,70.9,80.9),(40,392,371,70.4,80.4),(39,382,362,69.9,79.9),
(38,372,353,69.4,79.4),(37,363,344,68.9,78.8),(36,354,336,68.4,78.3),(35,345,327,67.9,77.7),(34,336,319,67.4,77.2),
(33,327,311,66.8,76.6),(32,318,301,66.3,76.1),(31,310,294,65.8,75.6),(30,302,286,65.3,75.0),(29,294,279,64.8,74.5),
(28,286,271,64.3,73.9),(27,279,264,63.8,73.3),(26,272,258,63.3,72.8),(25,266,253,62.8,72.2),(24,260,247,62.4,71.6),
(23,254,243,62.0,71.0),(22,248,237,61.5,70.5),(21,243,231,61.0,69.9),(20,238,226,60.5,69.4)]
# ASTM E140-07 Table 2 (Rockwell B range): HRB, HV, HB (3000 kgf, 10 mm ball)
HV2=[240,234,228,222,216,210,205,200,195,190,185,180,176,172,169,165,162,159,156,153,150,147,144,141,139,137,135,132,130,127,125,123,121,119,117,116,114,112,110,108,107]
T2=[(100-i,v,v) for i,v in enumerate(HV2)]
assert len(T1)==49 and len(T2)==41 and T2[-1][0]==60
for c in range(1,5):
    col=[r[c] for r in T1 if r[c] is not None]; col=[abs(x) for x in col]
    assert all(col[i]>col[i+1] for i in range(len(col)-1)),c
assert all(HV2[i]>HV2[i+1] for i in range(40))
DATA=json.dumps(dict(a=[[r[0],r[1],(abs(r[2]) if r[2] else None),(1 if (r[2] and r[2]<0) else 0),r[3],r[4]] for r in T1],b=[list(r) for r in T2]))

T=dict(sec='mechanical-charts',slug='hardness-conversion-chart',short='ASTM E140 steel table with HRC, HRB, HV, HB, HRA converter',
 title='Hardness Conversion Chart: HRC, HB, HV for Steel (ASTM E140)',
 desc='Free hardness conversion chart for steel from ASTM E140: convert HRC, HRB, HV, HB and HRA, with interpolation, steps and a searchable table.',
 h1='Hardness Conversion Chart (HRC, HB, HV)',
 intro='Pick the hardness scale you measured, enter the value and get the approximate equivalent Rockwell C, Rockwell B, Vickers, Brinell, Rockwell A and 15N numbers for steel from ASTM E140. Values between table rows are interpolated, and the row you are on is highlighted in the chart below.',
 pills=['ASTM E140 Tables 1 and 2','HRC 20 to 68','HRB 60 to 100','Interpolating converter'],
 test="document.getElementById('hc-hv').textContent==='446' && document.getElementById('hc-hb').textContent==='421' && document.getElementById('hc-hra').textContent==='73.1' && document.getElementById('hc-hrb').textContent.indexOf('n/a')===0 && document.querySelector('#hc-tab tr.pk td').textContent==='45'",
 css=CSS+'''
.ibuc .hc-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:12px}
.ibuc #hc-tab td,.ibuc #hc-tab th,.ibuc #hc-tb2 td,.ibuc #hc-tb2 th{white-space:nowrap;text-align:center}
.ibuc #hc-tab tr.pk td,.ibuc #hc-tb2 tr.pk td{background:#d2efdc;font-weight:700}
.ibuc .hc-sc{max-height:420px;overflow:auto}
.ibuc .hc-sc thead th{position:sticky;top:0;z-index:1}
.ibuc .hc-h{font-weight:700;margin:16px 0 6px}''',
 tool='''<div class="tl-ex">Examples: <button type="button" data-s="HRC" data-v="45">45 HRC</button><button type="button" data-s="HRC" data-v="60">60 HRC</button><button type="button" data-s="HV" data-v="500">500 HV</button><button type="button" data-s="HB" data-v="300">300 HB</button><button type="button" data-s="HRB" data-v="85">85 HRB</button></div>
<div class="hc-g"><div class="ibuc-field"><label for="hc-s">Measured scale</label><select id="hc-s"><option value="HRC" selected>Rockwell C (HRC)</option><option value="HRB">Rockwell B (HRB)</option><option value="HV">Vickers (HV)</option><option value="HB">Brinell (HB)</option><option value="HRA">Rockwell A (HRA)</option></select></div>
<div class="ibuc-field"><label for="hc-v">Hardness value</label><input type="number" id="hc-v" value="45" step="any"></div></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Rockwell C (HRC)</span><b id="hc-hrc"></b></div><div class="ibuc-o main"><span>Vickers (HV)</span><b id="hc-hv"></b></div><div class="ibuc-o main"><span>Brinell (HB)</span><b id="hc-hb"></b></div><div class="ibuc-o"><span>Rockwell B (HRB)</span><b id="hc-hrb"></b></div><div class="ibuc-o"><span>Rockwell A (HRA)</span><b id="hc-hra"></b></div><div class="ibuc-o"><span>Superficial 15N</span><b id="hc-15n"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="hc-steps"></ol></div>
<p class="hc-h">Table 1: Rockwell C range (nonaustenitic steel)</p>
<div class="ibuc-tw hc-sc"><table class="ibuc-t" id="hc-tab"><thead><tr><th>HRC</th><th>HV</th><th>HB</th><th>HRA</th><th>HR15N</th></tr></thead><tbody></tbody></table></div>
<p class="hc-h">Table 2: Rockwell B range</p>
<div class="ibuc-tw hc-sc"><table class="ibuc-t" id="hc-tb2"><thead><tr><th>HRB</th><th>HV</th><th>HB</th></tr></thead><tbody></tbody></table></div>
<p class="tl-small">From ASTM E140 Tables 1 and 2 for nonaustenitic steels. Table 1 Brinell is 3000 kgf with a 10 mm carbide ball; values in brackets are outside the range ASTM E10 recommends; no Brinell value is given above 65 HRC. All conversions are approximate. Not for austenitic stainless steel, nonferrous metals or case hardened parts.</p>''',
 how='''<h2>How the Hardness Conversion Chart Works</h2>
<p>Each hardness test presses a different indenter into the metal with a different load, so there is no exact formula linking the scales. ASTM E140 gives conversion tables built from many paired tests on steel. This tool uses the two tables for nonaustenitic steel: Table 1 for the Rockwell C range and Table 2 for the Rockwell B range. ASTM states that all converted hardness values must be considered approximate.</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Scale</th><th>Indenter and load</th><th>Typical use</th></tr></thead><tbody>
<tr><td>Rockwell C (HRC)</td><td>diamond cone, 150 kgf</td><td>hardened and tempered steel</td></tr>
<tr><td>Rockwell B (HRB)</td><td>1/16 in ball, 100 kgf</td><td>soft steel, annealed parts</td></tr>
<tr><td>Vickers (HV)</td><td>diamond pyramid</td><td>all hardness levels, thin parts, lab work</td></tr>
<tr><td>Brinell (HB)</td><td>10 mm ball, 3000 kgf</td><td>castings, forgings, plate</td></tr>
<tr><td>Rockwell A (HRA)</td><td>diamond cone, 60 kgf</td><td>very hard steel and carbide</td></tr>
</tbody></table></div>
<p>When your value falls between two table rows, the tool interpolates in a straight line between them. ASTM E140 does not publish a formula for this; linear interpolation is simply the usual way to read between rows, and the result is no more accurate than the table itself.</p>
<div class="ibuc-fbox">Y = Y1 + (X &minus; X1) / (X2 &minus; X1) x (Y2 &minus; Y1)<br>X is your measured value, X1 and X2 the table rows on each side, Y1 and Y2 the matching values on the other scale</div>
<h3>Worked example</h3>
<p>A shaft measures 45 HRC. Table 1 row 45 gives 446 HV, 421 HB, 73.1 HRA and 83.0 HR15N. 45 HRC is far above the Rockwell B range, so no HRB value applies. This is the default result of the tool above.</p>
<p>Now a Vickers reading of 500 HV. Table 1 has 498 HV at 49 HRC and 513 HV at 50 HRC. HRC = 49 + (500 &minus; 498) / (513 &minus; 498) x (50 &minus; 49) = 49.13, shown as 49.1 HRC. Brinell is found the same way: 469 + 0.133 x (481 &minus; 469) = 470.6, so about 471 HB.</p>
<div class="ibuc-key"><b>Key insight:</b> always quote the scale you actually measured on a test report, and mark any other number as converted. Above about 60 HRC the Brinell figures sit outside the range ASTM E10 recommends, so test hard parts with Rockwell C or Vickers rather than Brinell.</div>
<h3>Where these tables apply</h3>
<p>Table 1 and Table 2 are for nonaustenitic steels: carbon, alloy and tool steel in the as forged, annealed, normalized and quenched and tempered condition, provided the material is homogeneous. They do not apply to austenitic stainless steel, aluminium or copper alloys, which have their own tables in ASTM E140 or need direct testing. Surface hardened parts can also mislead, because a light Rockwell or Vickers load measures only the case.</p>
<p>Hardness often matters for instrument parts such as valve trim, thermowells and fasteners. See the <a href="https://www.instrumentationblog.in/tools/mechanical-charts/bolt-torque-chart/">bolt torque chart</a> for fastener tightening and the <a href="https://www.instrumentationblog.in/tools/mechanical-charts/galvanic-corrosion-chart/">galvanic corrosion chart</a> when you mix metals in one assembly.</p>''',
 faq=[('What is 45 HRC in Brinell and Vickers?','About 421 HB and 446 HV, from ASTM E140 Table 1 for nonaustenitic steel.'),
      ('Can I convert HRC to HRB?','Only where the scales overlap. ASTM E140 Table 1 stops at 20 HRC (238 HV) and Table 2 covers 60 to 100 HRB (107 to 240 HV), so 20 HRC is close to 100 HRB.'),
      ('Is hardness conversion exact?','No. ASTM E140 says all converted hardness values must be considered approximate, because each test uses a different indenter and load.'),
      ('Why is there no Brinell value above 65 HRC?','ASTM E140 Table 1 gives no Brinell value for 66 to 68 HRC, and the values from 60 to 65 HRC are outside the range recommended by ASTM E10.'),
      ('Does this chart work for stainless steel?','Not for austenitic stainless steel such as 304 or 316. The tables used here are for nonaustenitic steels only.')],
 ymal=('difference-between-3-1-and-3-2-material-certificates','3.1 and 3.2 Material Certificates: What Is the Difference and When to Use Each'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},D='''+DATA+r''',A=D.a,B=D.b;
var CA={HRC:0,HV:1,HB:2,HRA:4,'15N':5},CB={HRB:0,HV:1,HB:2};
function interp(T,ci,v,co){var rows=T.filter(function(r){return r[ci]!=null&&r[co]!=null});if(!rows.length)return null;
 var hi=rows[0][ci],lo=rows[rows.length-1][ci];if(v>hi+1e-9||v<lo-1e-9)return null;
 for(var i=0;i<rows.length;i++){var r=rows[i];if(Math.abs(r[ci]-v)<1e-9)return {y:r[co],a:r,b:r,ex:1,par:r[3]};
  if(i<rows.length-1){var s=rows[i+1];if(v<r[ci]&&v>s[ci]){var y=s[co]+(v-s[ci])/(r[ci]-s[ci])*(r[co]-s[co]);return {y:y,a:s,b:r,ex:0,par:(r[3]||s[3])}}}}
 return null}
function f0(x){return String(Math.round(x))}function f1(x){return (Math.round(x*10)/10).toFixed(1)}
var pk1=-1,pk2=-1;
function bracket(T,ci,v){for(var i=0;i<T.length;i++){var r=T[i];if(r[ci]==null)continue;if(Math.abs(r[ci]-v)<1e-9)return [r,r];var n=T[i+1];if(n&&n[ci]!=null&&v<r[ci]&&v>n[ci])return [n,r]}return null}
var NM={HRC:'HRC',HV:'HV',HB:'HB',HRB:'HRB',HRA:'HRA','15N':'HR15N'};
function fm(k,x){return (k==='HV'||k==='HB')?f0(x):f1(x)}
function run(){var s=$('hc-s').value,v=+$('hc-v').value,st=[],o={HRC:null,HV:null,HB:null,HRB:null,HRA:null,'15N':null},par=0;pk1=-1;pk2=-1;
 if($('hc-v').value===''||!isFinite(v)){st.push('Enter a hardness value')}else{
 var used=[];
 if(CA[s]!==undefined){var br=bracket(A,CA[s],v);if(br){used.push(['Table 1',A,CA,br]);o[s]=v;['HRC','HV','HB','HRA','15N'].forEach(function(k){if(k===s)return;var r=interp(A,CA[s],v,CA[k]);if(r){o[k]=r.y;if(k==='HB'&&r.par)par=1}});if(br[0]===br[1])pk1=br[0][0]}}
 if(CB[s]!==undefined){var bb=bracket(B,CB[s],v);if(bb){used.push(['Table 2',B,CB,bb]);o[s]=v;['HRB','HV','HB'].forEach(function(k){if(k===s||o[k]!==null)return;var r=interp(B,CB[s],v,CB[k]);if(r)o[k]=r.y});if(bb[0]===bb[1])pk2=bb[0][0]}}
 if(!used.length)st.push(v+' '+NM[s]+' is outside ASTM E140 Tables 1 and 2 (HRC 20 to 68, HRB 60 to 100, HV 107 to 940, HB 107 to 739, HRA 60.5 to 85.6)');
 used.forEach(function(u){var lo=u[3][0],hi=u[3][1],ci=u[2][s],key=u[0]==='Table 1'?'HRC':'HRB';
  if(lo===hi){st.push(u[0]+': '+v+' '+NM[s]+' is the row '+key+' '+lo[0]+', read the other columns directly');return}
  st.push(u[0]+': '+v+' '+NM[s]+' lies between the rows '+lo[ci]+' and '+hi[ci]+' '+NM[s]+' ('+key+' '+lo[0]+' and '+hi[0]+')');
  var t=s==='HV'||s==='HB'?key:'HV',tc=u[2][t];if(lo[tc]!=null&&hi[tc]!=null&&o[t]!==null)st.push(NM[t]+' = '+lo[tc]+' + ('+v+' − '+lo[ci]+') / ('+hi[ci]+' − '+lo[ci]+') x ('+hi[tc]+' − '+lo[tc]+') = '+(Math.round(o[t]*100)/100)+', shown as '+fm(t,o[t]))});
 if(used.length){var res=[];['HRC','HV','HB','HRB','HRA','15N'].forEach(function(k){if(k!==s&&o[k]!==null)res.push(fm(k,o[k])+' '+NM[k])});st.push('Result: '+v+' '+NM[s]+' is about '+res.join(', '));
  if(par)st.push('The Brinell value is outside the range recommended by ASTM E10 (above about 60 HRC), so treat it as a guide only');
  st.push('All converted hardness values are approximate (ASTM E140)')}}
 function put(id,k){$(id).textContent=o[k]===null?'n/a (outside table)':fm(k,o[k])+(k==='HB'&&par?' (outside E10 range)':'')}
 put('hc-hrc','HRC');put('hc-hv','HV');put('hc-hb','HB');put('hc-hrb','HRB');put('hc-hra','HRA');put('hc-15n','15N');
 $('hc-steps').innerHTML=st.map(function(x){return '<li>'+x+'</li>'}).join('');tables()}
function tables(){$('hc-tab').tBodies[0].innerHTML=A.map(function(r){return '<tr'+(r[0]===pk1?' class="pk"':'')+'><td>'+r[0]+'</td><td>'+r[1]+'</td><td>'+(r[2]==null?'&nbsp;':(r[3]?'('+r[2]+')':r[2]))+'</td><td>'+r[4].toFixed(1)+'</td><td>'+r[5].toFixed(1)+'</td></tr>'}).join('');
 $('hc-tb2').tBodies[0].innerHTML=B.map(function(r){return '<tr'+(r[0]===pk2?' class="pk"':'')+'><td>'+r[0]+'</td><td>'+r[1]+'</td><td>'+r[2]+'</td></tr>'}).join('');
 [['hc-tab',pk1],['hc-tb2',pk2]].forEach(function(p){var t=$(p[0]),pk=t.querySelector('tr.pk'),bx=t.parentNode;if(pk)bx.scrollTop=Math.max(0,pk.offsetTop-120)})}
$('hc-s').addEventListener('change',run);$('hc-v').addEventListener('input',run);
[].forEach.call(document.querySelectorAll('#tl-app .tl-ex button'),function(b){b.addEventListener('click',function(){$('hc-s').value=b.getAttribute('data-s');$('hc-v').value=b.getAttribute('data-v');run()})});
run();})();''')
