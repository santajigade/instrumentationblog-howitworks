from tools_logic import CSS
import json
# AS568 actual ID and cross section (in). Transcribed from Apple Rubber quick reference (applerubber.com quickref.pdf) and
# checked row by row against Greene Tweed AS568 sizing PDF (gtweed.com): 345 of 345 shared rows agree except -391, where G-T prints
# 21.995 and Apple 21.955; 21.955 kept (matches the .955 pattern of -388 to -390 and -471). -001 to -050 and -102 to -114 also match eFunda.
A0={'001':(.029,.040),'001 1/2':(.070,.040),'002':(.042,.050),'003':(.056,.060)}
S0=[.070,.101,.114,.145,.176,.208,.239,.301,.364,.426,.489,.551,.614,.676,.739,.801,.864,.926,.989,1.051,1.114,1.176,1.239,1.301,1.364,1.489,1.614,1.739,1.864,1.989,2.114,2.239,2.364,2.489,2.614,2.739,2.864,2.989,3.239,3.489,3.739,3.989,4.239,4.489,4.739,4.989,5.239] # 004-050
S1=[.049,.081,.112,.143,.174,.206,.237,.299,.362,.424,.487,.549,.612,.674,.737,.799,.862,.924,.987,1.049,1.112,1.174,1.237,1.299,1.362,1.424,1.487,1.549,1.612,1.674,1.737,1.799,1.862,1.925,1.987,2.050,2.112,2.175,2.237,2.300,2.362,2.425,2.487,2.550,2.612,2.675,2.737,2.800,2.862,2.987,3.237,3.487,3.737,3.987,4.237,4.487,4.737,4.987,5.237,5.487,5.737,5.987,6.237,6.487,6.737,6.987,7.237,7.487,7.737,7.987,8.237,8.487,8.737,8.987,9.237,9.487,9.737] # 102-178
S2=[.171,.234,.296,.359,.421,.484,.546,.609,.671,.734,.796,.859,.921,.984,1.046,1.109,1.171,1.234,1.296,1.359,1.421,1.484,1.609,1.734,1.859,1.984,2.109,2.234,2.359,2.484,2.609,2.734,2.859,2.984,3.109,3.234,3.359,3.484,3.609,3.734,3.859,3.984,4.109,4.234,4.359,4.484,4.609,4.734,4.859,4.984,5.109,5.234,5.359,5.484,5.609,5.734,5.859,5.984,6.234,6.484,6.734,6.984,7.234,7.484,7.734,7.984,8.234,8.484,8.734,8.984,9.234,9.484,9.734,9.984,10.484,10.984,11.484,11.984,12.984,13.984,14.984,15.955,16.955,17.955] # 201-284
S3=[.412,.475,.537,.600,.662,.725,.787,.850,.912,.975,1.037,1.100,1.162,1.225,1.287,1.350,1.475,1.600,1.725,1.850,1.975,2.100,2.225,2.350,2.475,2.600,2.725,2.850,2.975,3.100,3.225,3.350,3.475,3.600,3.725,3.850,3.975,4.100,4.225,4.350,4.475,4.600,4.725,4.850,4.975,5.100,5.225,5.350,5.475,5.600,5.725,5.850,5.975,6.225,6.475,6.725,6.975,7.225,7.475,7.725,7.975,8.225,8.475,8.725,8.975,9.225,9.475,9.725,9.975,10.475,10.975,11.475,11.975,12.975,13.975,14.975,15.955,16.955,17.955,18.955,19.955,20.955,21.955,22.940,23.940,24.940,25.940] # 309-395
S4=[4.475,4.600,4.725,4.850,4.975,5.100,5.225,5.350,5.475,5.600,5.725,5.850,5.975,6.225,6.475,6.725,6.975,7.225,7.475,7.725,7.975,8.475,8.975,9.475,9.975,10.475,10.975,11.475,11.975,12.475,12.975,13.475,13.975,14.475,14.975,15.475,15.955,16.455,16.955,17.455,17.955,18.455,18.955,19.455,19.955,20.955,21.955,22.940,23.940,24.940,25.940] # 425-475
R=[[k,v[0],v[1]] for k,v in A0.items()]
for s,st,cs in [(S0,4,.070),(S1,102,.103),(S2,201,.139),(S3,309,.210),(S4,425,.275)]:
    R+=[['%03d'%(st+i),v,cs] for i,v in enumerate(s)]
assert len(R)==350
DATA=json.dumps(R)
T=dict(sec='mechanical-charts',slug='o-ring-size-chart',short='AS568 dash 001 to 475, ID, CS, OD in inch and mm, size finder',
 title='O Ring Size Chart (AS568): Dash Number, ID, Cross Section, mm',
 desc='Free O ring size chart: all 350 AS568 dash sizes with ID, cross section and OD in inch and mm, plus a finder that matches a measured O ring.',
 h1='O Ring Size Chart (AS568)',
 intro='Look up any AS568 O ring by dash number to get its inside diameter, cross section and outside diameter in inch and mm, or enter the size you measured and the finder lists the closest standard O rings. The full table below is searchable.',
 pills=['350 AS568 sizes','Inch and mm','Measured size finder','Searchable table'],
 test="document.getElementById('or-id').textContent==='0.984 in (24.99 mm)' && document.getElementById('or-cs').textContent==='0.139 in (3.53 mm)' && document.getElementById('or-od').textContent==='1.262 in (32.05 mm)' && document.getElementById('or-best').textContent.indexOf('-214')===0 && document.querySelector('#or-tab tr.pk td').textContent==='-214'",
 css=CSS+'''
.ibuc .or-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:12px}
.ibuc #or-tab td,.ibuc #or-tab th{white-space:nowrap;text-align:center}
.ibuc #or-tab tr.pk td{background:#d2efdc;font-weight:700}
.ibuc #or-tab tbody tr{cursor:pointer}
.ibuc .or-sc{max-height:460px;overflow:auto}
.ibuc #or-tab thead th{position:sticky;top:0;z-index:1}
.ibuc .or-h{font-weight:700;margin:16px 0 6px}''',
 tool='''<div class="tl-ex">Examples: <button type="button" data-d="010">-010</button><button type="button" data-d="116">-116</button><button type="button" data-d="214">-214</button><button type="button" data-d="325">-325</button><button type="button" data-d="433">-433</button></div>
<div class="or-g"><div class="ibuc-field"><label for="or-d">AS568 dash number</label><input type="text" id="or-d" value="214" autocomplete="off" placeholder="for example 214"></div></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Inside diameter (ID)</span><b id="or-id"></b></div><div class="ibuc-o main"><span>Cross section (CS)</span><b id="or-cs"></b></div><div class="ibuc-o"><span>Outside diameter (OD)</span><b id="or-od"></b></div><div class="ibuc-o"><span>Series</span><b id="or-se"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="or-steps"></ol></div>
<p class="or-h">Identify a measured O ring</p>
<div class="or-g"><div class="ibuc-field"><label for="or-u">Unit</label><select id="or-u"><option value="mm" selected>mm</option><option value="in">inch</option></select></div>
<div class="ibuc-field"><label for="or-mi">Measured ID</label><input type="number" id="or-mi" value="25" min="0" step="any"></div>
<div class="ibuc-field"><label for="or-mc">Measured cross section</label><input type="number" id="or-mc" value="3.5" min="0" step="any"></div></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Closest AS568 size</span><b id="or-best"></b></div><div class="ibuc-o"><span>Other close sizes</span><b id="or-alt"></b></div></div>
<div class="ibuc-field"><label for="or-q">Search the table (dash number or ID in inch or mm)</label><input type="text" id="or-q" placeholder="for example 2 or 24.99" autocomplete="off"></div>
<div class="ibuc-tw or-sc"><table class="ibuc-t" id="or-tab"><thead><tr><th>Dash</th><th>ID (in)</th><th>CS (in)</th><th>OD (in)</th><th>ID (mm)</th><th>CS (mm)</th><th>OD (mm)</th></tr></thead><tbody></tbody></table></div>
<p class="tl-small">Nominal actual sizes, no tolerances. Click a row to load it. OD = ID + 2 x CS. mm = inch x 25.4, rounded to 0.01 mm. Measure a used O ring with care: it swells or takes a set in service.</p>''',
 how='''<h2>How the AS568 O Ring Size Chart Works</h2>
<p>AS568 is the SAE aerospace size standard that almost every inch O ring follows, in industry as well as aircraft. Each size has a three digit dash number. The first digit tells you the cross section, and the number rises with the inside diameter inside each series. The same dash number means the same size in any rubber compound, so an AS568 214 in nitrile and an AS568 214 in Viton fit the same groove.</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Series</th><th>Cross section (in)</th><th>Cross section (mm)</th><th>ID range (in)</th></tr></thead><tbody>
<tr><td>001 to 050</td><td>0.070 (001 to 003 smaller)</td><td>1.78</td><td>0.029 to 5.239</td></tr>
<tr><td>102 to 178</td><td>0.103</td><td>2.62</td><td>0.049 to 9.737</td></tr>
<tr><td>201 to 284</td><td>0.139</td><td>3.53</td><td>0.171 to 17.955</td></tr>
<tr><td>309 to 395</td><td>0.210</td><td>5.33</td><td>0.412 to 25.940</td></tr>
<tr><td>425 to 475</td><td>0.275</td><td>6.99</td><td>4.475 to 25.940</td></tr>
</tbody></table></div>
<p>The values in this chart are the nominal actual sizes published by O ring makers (the Apple Rubber and Greene Tweed AS568 charts, checked against each other row by row). Dash 001, 001 1/2, 002 and 003 have the small 0.040, 0.050 and 0.060 in sections. Numbers between the series, such as 051 to 101, are not used.</p>
<div class="ibuc-fbox">OD = ID + 2 &times; CS<br>mm = inch &times; 25.4</div>
<h3>Worked example</h3>
<p>Look up AS568 214. The chart gives ID = 0.984 in and CS = 0.139 in, so OD = 0.984 + 2 &times; 0.139 = 1.262 in. In metric: 0.984 &times; 25.4 = 24.99 mm, 0.139 &times; 25.4 = 3.53 mm and 1.262 &times; 25.4 = 32.05 mm. A measured ring of 25 mm ID and 3.5 mm section is therefore an AS568 214, which the finder above shows by default.</p>
<h3>Identifying an unknown O ring</h3>
<p>Measure the cross section first with a caliper, pressing lightly. It tells you the series: about 1.8 mm is the 0 series, 2.6 mm the 1 series, 3.5 mm the 2 series, 5.3 mm the 3 series and 7 mm the 4 series. Then measure the ID, or measure the groove, which is more reliable than a stretched or swollen old ring. If no AS568 size is close, the ring may be metric (ISO 3601 or JIS), so check the metric chart from the seal maker.</p>
<div class="ibuc-key"><b>Key insight:</b> the dash number fixes only the size. Pressure rating, temperature and chemical resistance come from the compound and durometer, so always quote both, for example AS568 214 NBR 70.</div>
<p>For the threads of the fittings that carry these O rings see the <a href="https://www.instrumentationblog.in/tools/thread-charts/hydraulic-fitting-identifier/">hydraulic fitting identifier</a> and the <a href="https://www.instrumentationblog.in/tools/thread-charts/unc-unf-thread-chart/">UNC and UNF thread chart</a>. For tightening the flange or cover that squeezes the ring use the <a href="https://www.instrumentationblog.in/tools/mechanical-charts/bolt-torque-chart/">bolt torque chart</a>.</p>''',
 faq=[('What size is an AS568 214 O ring?','ID 0.984 in (24.99 mm), cross section 0.139 in (3.53 mm) and OD 1.262 in (32.05 mm).'),
      ('What does the first digit of an AS568 dash number mean?','It gives the cross section: 0 series 0.070 in, 1 series 0.103 in, 2 series 0.139 in, 3 series 0.210 in and 4 series 0.275 in.'),
      ('How many AS568 O ring sizes are there?','The standard series 001 to 475 have 350 sizes, including 001 1/2. The 900 series for tube fitting bosses is separate.'),
      ('How do I measure an O ring to find its size?','Measure the cross section with a caliper, then the inside diameter, and match both to the chart. The cross section tells you the series.'),
      ('Are AS568 O rings the same as metric O rings?','No. AS568 sizes are inch based. Some come close to metric sizes, for example 214 is about 25 x 3.5 mm, but ISO 3601 metric rings are a different list.')],
 ymal=('control-valve-packing-low-emission','Valve Packing: 5 Essential Types for Safe, Leak Free Stems'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},R='''+DATA+r''';
function d3(x){return x.toFixed(3)}function mm(x){return (Math.round(x*2540)/100).toFixed(2)}
function lab(r){return '-'+r[0]}
function norm(s){s=String(s).replace(/^\s*-/,'').trim();if(/^\d{1,3}$/.test(s))s=('00'+s).slice(-3);return s}
function find(d){for(var i=0;i<R.length;i++)if(R[i][0]===d)return i;return -1}
var SER={'0':'0 series, 0.070 in section','1':'1 series, 0.103 in section','2':'2 series, 0.139 in section','3':'3 series, 0.210 in section','4':'4 series, 0.275 in section'};
var cur=-1;
function show(){var d=norm($('or-d').value),i=find(d),st=[];cur=i;
 if(i<0){['or-id','or-cs','or-od','or-se'].forEach(function(k){$(k).textContent='n/a'});$('or-steps').innerHTML='<li>No AS568 size '+d+' in the chart. Valid ranges: 001 to 050, 102 to 178, 201 to 284, 309 to 395, 425 to 475.</li>';table();return}
 var r=R[i],od=Math.round((r[1]+2*r[2])*1000)/1000;
 $('or-id').textContent=d3(r[1])+' in ('+mm(r[1])+' mm)';$('or-cs').textContent=d3(r[2])+' in ('+mm(r[2])+' mm)';$('or-od').textContent=d3(od)+' in ('+mm(od)+' mm)';
 $('or-se').textContent=r[2]<0.07?'small sizes 001 to 003':SER[r[0].charAt(0)];
 st.push('AS568 '+r[0]+' from the chart: ID '+d3(r[1])+' in, CS '+d3(r[2])+' in');
 st.push('OD = '+d3(r[1])+' + 2 x '+d3(r[2])+' = '+d3(od)+' in');
 st.push('Metric: '+d3(r[1])+' x 25.4 = '+mm(r[1])+' mm, '+d3(r[2])+' x 25.4 = '+mm(r[2])+' mm, '+d3(od)+' x 25.4 = '+mm(od)+' mm');
 $('or-steps').innerHTML=st.map(function(x){return '<li>'+x+'</li>'}).join('');table();var pk=document.querySelector('#or-tab tr.pk'),bx=document.querySelector('#tl-app .or-sc');if(pk&&bx)bx.scrollTop=Math.max(0,pk.offsetTop-120)}
function match(){var u=$('or-u').value,f=u==='mm'?25.4:1,mi=+$('or-mi').value/f,mc=+$('or-mc').value/f;
 if(!(mi>0&&mc>0)){$('or-best').textContent='Enter ID and section';$('or-alt').textContent='';return}
 var s=R.map(function(r,i){return {i:i,e:Math.abs(r[2]-mc)*5+Math.abs(r[1]-mi)}}).sort(function(a,b){return a.e-b.e});
 var b=R[s[0].i];$('or-best').textContent=lab(b)+' ('+mm(b[1])+' x '+mm(b[2])+' mm)';
 $('or-alt').textContent=s.slice(1,4).map(function(x){var r=R[x.i];return lab(r)+' ('+mm(r[1])+' x '+mm(r[2])+')'}).join(', ')}
function table(){var q=$('or-q').value.trim().replace(/^-/,''),h='';
 R.forEach(function(r,i){var od=r[1]+2*r[2];if(q&&r[0].indexOf(q)!==0&&d3(r[1]).indexOf(q)!==0&&mm(r[1]).indexOf(q)!==0)return;
  h+='<tr data-i="'+i+'"'+(i===cur?' class="pk"':'')+'><td>'+lab(r)+'</td><td>'+d3(r[1])+'</td><td>'+d3(r[2])+'</td><td>'+d3(od)+'</td><td>'+mm(r[1])+'</td><td>'+mm(r[2])+'</td><td>'+mm(od)+'</td></tr>'});
 $('or-tab').tBodies[0].innerHTML=h||'<tr><td colspan="7">No size matches</td></tr>'}
$('or-d').addEventListener('input',show);$('or-q').addEventListener('input',table);
['or-u','or-mi','or-mc'].forEach(function(k){$(k).addEventListener('input',match);$(k).addEventListener('change',match)});
[].forEach.call(document.querySelectorAll('#tl-app .tl-ex button'),function(b){b.addEventListener('click',function(){$('or-d').value=b.getAttribute('data-d');show()})});
$('or-tab').addEventListener('click',function(e){var tr=e.target.closest('tr');if(tr&&tr.getAttribute('data-i')){$('or-d').value=R[+tr.getAttribute('data-i')][0];show()}});
show();match();})();''')
