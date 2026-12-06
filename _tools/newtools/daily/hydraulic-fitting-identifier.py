from tools_logic import CSS
import json
# Thread sizes by dash number. Sources that agree row by row: Brennan thread identification guide,
# Titan Fittings and Hydraulics Direct thread charts, ContiTech hydraulic thread ID manual.
# Male thread OD = nominal thread diameter. mm values are inch x 25.4.
# fam key: (name, standard, seal text)
FAM={'JIC':('JIC 37° flare','SAE J514','37° flare: the male cone seats on the female 37° cone, metal to metal'),
     'SAE45':('SAE 45° flare','SAE J512','45° flare: metal to metal on a 45° seat, mostly low pressure and refrigeration lines'),
     'ORFS':('ORFS (O ring face seal)','SAE J1453','flat face: an O ring in a groove on the male face seals against the flat female face'),
     'ORB':('SAE O ring boss (ORB)','SAE J1926','straight thread port: an O ring at the base of the male thread seals in the port chamfer')}
L=[('JIC',-2,'5/16',24),('JIC',-3,'3/8',24),('JIC',-4,'7/16',20),('JIC',-5,'1/2',20),('JIC',-6,'9/16',18),('JIC',-8,'3/4',16),('JIC',-10,'7/8',14),('JIC',-12,'1 1/16',12),('JIC',-14,'1 3/16',12),('JIC',-16,'1 5/16',12),('JIC',-20,'1 5/8',12),('JIC',-24,'1 7/8',12),('JIC',-32,'2 1/2',12),
   ('ORB',-2,'5/16',24),('ORB',-3,'3/8',24),('ORB',-4,'7/16',20),('ORB',-5,'1/2',20),('ORB',-6,'9/16',18),('ORB',-8,'3/4',16),('ORB',-10,'7/8',14),('ORB',-12,'1 1/16',12),('ORB',-14,'1 3/16',12),('ORB',-16,'1 5/16',12),('ORB',-20,'1 5/8',12),('ORB',-24,'1 7/8',12),('ORB',-32,'2 1/2',12),
   ('ORFS',-4,'9/16',18),('ORFS',-6,'11/16',16),('ORFS',-8,'13/16',16),('ORFS',-10,'1',14),('ORFS',-12,'1 3/16',12),('ORFS',-16,'1 7/16',12),('ORFS',-20,'1 11/16',12),('ORFS',-24,'2',12),
   ('SAE45',-2,'5/16',24),('SAE45',-3,'3/8',24),('SAE45',-4,'7/16',20),('SAE45',-5,'1/2',20),('SAE45',-6,'5/8',18),('SAE45',-8,'3/4',16),('SAE45',-10,'7/8',14),('SAE45',-12,'1 1/16',14)]
def fr(s):
    t=0
    for p in s.split():
        if '/' in p: a,b=p.split('/'); t+=int(a)/int(b)
        else: t+=int(p)
    return t
ROWS=[dict(f=f,d=d,t=t,p=p,od=round(fr(t),4)) for f,d,t,p in L]
ROWH=''.join(f'<tr><td>{FAM[r["f"]][0]}</td><td>{r["d"]}</td><td>{r["t"]} x {r["p"]}</td><td>{r["od"]:.3f}</td><td>{r["od"]*25.4:.1f}</td></tr>' for r in ROWS)
DATA=json.dumps(dict(F=FAM,R=ROWS),ensure_ascii=False)

T=dict(sec='thread-charts',slug='hydraulic-fitting-identifier',short='JIC, ORFS, ORB and SAE 45 by OD and TPI',
 title='Hydraulic Fitting Identifier: JIC, ORFS, ORB and SAE 45 Threads',
 desc='Free hydraulic fitting identifier: enter the male thread OD, threads per inch and seal type to find the JIC, ORFS, ORB or SAE 45 fitting and its dash size.',
 h1='Hydraulic Fitting Identifier',
 intro='Measure the male thread outside diameter with a caliper, count the threads per inch with a pitch gauge and look at how the fitting seals. The tool names the fitting family, dash size and thread, and lists the other sizes that come close.',
 pills=['JIC, ORFS, ORB, SAE 45','Inch or mm input','Dash size and thread','Close matches ranked'],
 test="document.getElementById('hf-fam').textContent==='JIC 37° flare' && document.getElementById('hf-dash').textContent==='-8' && document.getElementById('hf-th').textContent==='3/4 x 16 (19.05 mm OD)'",
 css=CSS+'''
.ibuc .hf-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:12px}
.ibuc #hf-tab td,.ibuc #hf-tab th{white-space:nowrap}
.ibuc #hf-tab tr.pk td{background:#d2efdc;font-weight:700}
.ibuc .hf-c{margin:6px 0 12px;padding-left:20px}.ibuc .hf-c li{margin:3px 0}
.ibuc .hf-w{color:#7c4a03 !important}''',
 tool='''<div class="hf-g"><div class="ibuc-field"><label for="hf-od">Measured male thread OD</label><input type="number" id="hf-od" value="0.74" step="0.001" min="0"></div>
<div class="ibuc-field"><label for="hf-u">Unit</label><select id="hf-u"><option value="in" selected>inch</option><option value="mm">mm</option></select></div>
<div class="ibuc-field"><label for="hf-p">Threads per inch (pitch gauge)</label><select id="hf-p"><option value="0">Not known</option><option value="24">24</option><option value="20">20</option><option value="18">18</option><option value="16" selected>16</option><option value="14">14</option><option value="12">12</option></select></div>
<div class="ibuc-field"><label for="hf-s">How does it seal?</label><select id="hf-s"><option value="">Not sure</option><option value="JIC" selected>37° cone (flare) seat</option><option value="SAE45">45° flare seat</option><option value="ORFS">Flat face with O ring in the face</option><option value="ORB">O ring at base of straight thread (port)</option></select></div></div>
<div class="tl-ex">Examples: <button type="button" data-v="0.74|in|16|JIC">0.74 in, 16, 37°</button><button type="button" data-v="20.5|mm|16|ORFS">20.5 mm, 16, flat face</button><button type="button" data-v="0.435|in|20|">0.435 in, 20, not sure</button><button type="button" data-v="1.055|in|14|SAE45">1.055 in, 14, 45°</button></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Fitting family</span><b id="hf-fam"></b></div><div class="ibuc-o main"><span>Dash size</span><b id="hf-dash"></b></div><div class="ibuc-o"><span>Thread (inch x TPI)</span><b id="hf-th"></b></div><div class="ibuc-o"><span>Standard</span><b id="hf-std"></b></div></div>
<p class="tl-small" id="hf-note"></p>
<b>Closest sizes</b><ol class="hf-c" id="hf-c"></ol>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="hf-steps"></ol></div>
<div class="ibuc-field"><label for="hf-q">Search the table (family, dash or thread)</label><input type="text" id="hf-q" placeholder="for example ORFS or 3/4" autocomplete="off"></div>
<div class="ibuc-tw"><table class="ibuc-t" id="hf-tab"><thead><tr><th>Family</th><th>Dash</th><th>Thread</th><th>Male OD (in)</th><th>Male OD (mm)</th></tr></thead><tbody>'''+ROWH+'''</tbody></table></div>''',
 how='''<h2>How to Identify a Hydraulic Fitting</h2>
<p>Inch hydraulic fittings are identified in three checks: the thread diameter, the thread pitch and the way the joint seals. Thread size alone is not enough, because JIC 37° and SAE O ring boss fittings use exactly the same threads, and SAE 45° flare shares most of them too.</p>
<ol><li><b>Diameter:</b> measure the outside diameter of the male thread (or the inside of the female) with a caliper.</li><li><b>Pitch:</b> hold thread pitch gauge leaves on the thread until one sits with no light under it and read the threads per inch.</li><li><b>Seal:</b> look for a cone seat (use a seat angle gauge to tell 37° from 45°), a flat face with an O ring, or an O ring at the base of a straight thread.</li></ol>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Family</th><th>Standard</th><th>How it seals</th></tr></thead><tbody>
<tr><td>JIC 37° flare</td><td>SAE J514</td><td>Male and female 37° cones, metal to metal</td></tr>
<tr><td>SAE 45° flare</td><td>SAE J512</td><td>45° flare seat, metal to metal</td></tr>
<tr><td>ORFS</td><td>SAE J1453</td><td>O ring in the male face on a flat female face</td></tr>
<tr><td>ORB</td><td>SAE J1926</td><td>O ring on the male into the port chamfer</td></tr>
</tbody></table></div>
<p>The dash number is a size in sixteenths of an inch: tube is sized by its OD and hose by its ID, so a -8 fitting suits 8/16 = 1/2 in OD tube or 1/2 in ID hose. It is not the thread size: a -8 JIC thread is 3/4 in, a -8 ORFS thread is 13/16 in.</p>
<div class="ibuc-fbox">Dash number = tube OD (or hose ID) in sixteenths of an inch<br>Inch OD = measured mm &divide; 25.4<br>Match when |measured OD &minus; nominal thread OD| &le; 1/32 in (0.031 in)</div>
<h3>Worked example</h3>
<p>A hose end has a male thread measuring 0.74 in, the 16 TPI gauge leaf fits and the nose is a 37° cone. The 16 TPI sizes are 3/4 in (JIC, ORB and SAE 45 -8), 11/16 in (ORFS -6) and 13/16 in (ORFS -8). The 0.74 in reading is 0.010 in under 3/4 in, inside the 1/32 in band, so the thread is 3/4 x 16. The 37° cone rules out ORB and SAE 45, so the fitting is a JIC -8 (3/4 x 16, 19.05 mm OD). Worn threads usually measure a little under nominal, so a reading slightly low is normal.</p>
<div class="ibuc-key"><b>Key insight:</b> JIC and SAE 45° flare threads are identical at -2, -3, -4, -5, -8 and -10. A 45° nut can thread onto a 37° male at these sizes, but the seats do not match, so the joint will not seal reliably. Always check the seat angle before you call it JIC.</div>
<p>For pipe threads on the same equipment use the <a href="https://www.instrumentationblog.in/tools/thread-charts/npt-thread-chart/">NPT thread chart</a> and the <a href="https://www.instrumentationblog.in/tools/thread-charts/bsp-thread-chart/">BSP thread chart</a>, or the general <a href="https://www.instrumentationblog.in/tools/thread-charts/thread-identifier/">thread identifier</a>. Inch screw threads are listed in the <a href="https://www.instrumentationblog.in/tools/thread-charts/unc-unf-thread-chart/">UNC and UNF thread chart</a>.</p>''',
 faq=[('How do I tell JIC from SAE 45° flare?','Measure the seat angle with a seat angle gauge. JIC has a 37° seat, SAE flare has 45°. At sizes -2, -3, -4, -5, -8 and -10 the threads are identical, so the angle is the only reliable difference.'),
      ('What thread is a -8 JIC fitting?','3/4 x 16, so the male thread measures about 0.75 in (19.05 mm). It suits 1/2 in OD tube or 1/2 in ID hose.'),
      ('Are JIC and ORB threads the same?','Yes, both use the same straight inch threads from -2 to -32. JIC seals on a 37° cone, ORB seals with an O ring in a port, so they are not interchangeable as joints.'),
      ('What thread is a -6 ORFS fitting?','11/16 x 16. ORFS threads are larger than JIC threads for the same dash size, for example -8 ORFS is 13/16 x 16 while -8 JIC is 3/4 x 16.'),
      ('What does the dash number on a hydraulic fitting mean?','It is a size in sixteenths of an inch, the tube OD or the hose ID: -4 is 1/4 in, -8 is 1/2 in, -12 is 3/4 in and -16 is 1 in.')],
 ymal=('common-leak-testing-errors','Common leak testing errors every engineer must avoid'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},X='''+DATA+r''',TOL=1/32;
function calc(){var v=parseFloat($('hf-od').value),u=$('hf-u').value,p=+$('hf-p').value,s=$('hf-s').value,st=[];
 if(!(v>0)){$('hf-fam').textContent='Enter the OD';$('hf-dash').textContent=$('hf-th').textContent=$('hf-std').textContent='';$('hf-c').innerHTML='';$('hf-steps').innerHTML='';return}
 var d=u==='mm'?v/25.4:v;st.push('Measured OD: '+(u==='mm'?v+' mm / 25.4 = '+d.toFixed(3)+' in':d.toFixed(3)+' in'));
 var c=X.R.filter(function(r){return (!p||r.p===p)&&(!s||r.f===s)});
 st.push('Sizes left after filters ('+(p?p+' TPI':'any TPI')+', '+(s?X.F[s][0]:'any seal')+'): '+c.length);
 c=c.map(function(r){return {r:r,e:Math.abs(r.od-d)}}).sort(function(a,b){return a.e-b.e||(a.r.f<b.r.f?-1:1)});
 var b=c[0],ok=b&&b.e<=TOL+1e-9;
 if(!b){$('hf-fam').textContent='No size fits these filters';$('hf-dash').textContent=$('hf-th').textContent=$('hf-std').textContent='';$('hf-note').textContent='Check the pitch reading or set seal to Not sure.';$('hf-c').innerHTML='';$('hf-steps').innerHTML=st.map(function(x){return '<li>'+x+'</li>'}).join('');return}
 var same=c.filter(function(x){return x.e===b.e}),F=X.F[b.r.f];
 $('hf-fam').textContent=same.length>1?same.map(function(x){return X.F[x.r.f][0]}).join(' or '):F[0];
 $('hf-dash').textContent=String(b.r.d);$('hf-th').textContent=b.r.t+' x '+b.r.p+' ('+(b.r.od*25.4).toFixed(2)+' mm OD)';$('hf-std').textContent=same.map(function(x){return X.F[x.r.f][1]}).join(', ');
 $('hf-note').className='tl-small'+(ok&&same.length===1?'':' hf-w');
 $('hf-note').textContent=!ok?'No size is within 1/32 in of your reading. Measure again across the thread crests or check if the fitting is metric or BSP.':same.length>1?'This thread is shared by '+same.length+' families. Check the seal type to tell them apart.':'Seal: '+F[2]+'.';
 st.push('Nearest nominal OD: '+b.r.od.toFixed(3)+' in, difference '+b.e.toFixed(3)+' in ('+(ok?'within':'outside')+' the 1/32 in = 0.031 in band)');
 st.push('Result: '+same.map(function(x){return X.F[x.r.f][0]+' '+x.r.d}).join(', ')+', thread '+b.r.t+' x '+b.r.p);
 $('hf-c').innerHTML=c.slice(0,5).map(function(x){return '<li>'+X.F[x.r.f][0]+' '+x.r.d+': '+x.r.t+' x '+x.r.p+' ('+x.r.od.toFixed(3)+' in, off by '+x.e.toFixed(3)+' in)</li>'}).join('');
 $('hf-steps').innerHTML=st.map(function(x){return '<li>'+x+'</li>'}).join('');
 [].forEach.call($('hf-tab').tBodies[0].rows,function(tr,i){var r=X.R[i];tr.className=(ok&&same.some(function(x){return x.r===r}))?'pk':''})}
function filt(){var q=$('hf-q').value.trim().toLowerCase();[].forEach.call($('hf-tab').tBodies[0].rows,function(tr){tr.style.display=!q||tr.textContent.toLowerCase().indexOf(q)>=0?'':'none'})}
['hf-od','hf-u','hf-p','hf-s'].forEach(function(k){$(k).addEventListener('input',calc);$(k).addEventListener('change',calc)});$('hf-q').addEventListener('input',filt);
[].forEach.call(document.querySelectorAll('#tl-app .tl-ex button'),function(b){b.addEventListener('click',function(){var a=b.getAttribute('data-v').split('|');$('hf-od').value=a[0];$('hf-u').value=a[1];$('hf-p').value=a[2];$('hf-s').value=a[3];calc()})});
calc();})();''')
