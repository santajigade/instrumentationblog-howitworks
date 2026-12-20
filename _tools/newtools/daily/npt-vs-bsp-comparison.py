from tools_logic import CSS
import json
# Sources opened 2026-12-20:
# NPT TPI and pipe OD (inch): Zoro NPT size chart (per ASME B1.20.1); mm OD and TPI also in valvesonline.com.au threads page.
# BSP TPI and major diameter (mm): Tameson BSP thread page Table 1 (ISO 228 / ISO 7) and valvesonline.com.au (agree row by row).
# Angle 60 vs 55, 1:16 taper, flat vs rounded crests, ASME B1.20.1, ISO 7 1, ISO 228 1, EN 10226, BS 21: projectmaterials NPT vs BSPT,
# Tameson, ajax.systems pipe thread compatibility. All say NPT and BSP are not interchangeable, including 1/2 and 3/4 (both 14 TPI).
R=[('1/16',27,0.3125,28,7.723),('1/8',27,0.405,28,9.728),('1/4',18,0.540,19,13.157),('3/8',18,0.675,19,16.662),
   ('1/2',14,0.840,14,20.955),('3/4',14,1.050,14,26.441),('1',11.5,1.315,11,33.249),('1 1/4',11.5,1.660,11,41.910),
   ('1 1/2',11.5,1.900,11,47.803),('2',11.5,2.375,11,59.614),('2 1/2',8,2.875,11,75.184),('3',8,3.500,11,87.884),('4',8,4.500,11,113.030)]
ROWS=[dict(s=s,nt=nt,nod=round(od*25.4,3),bt=bt,bd=bd,np=round(25.4/nt,3),bp=round(25.4/bt,3)) for s,nt,od,bt,bd in R]
# correctness gate: published mm values (valvesonline NPT OD mm, 25.4/TPI pitch)
pub={'1/8':10.29,'1/4':13.72,'3/8':17.15,'1/2':21.34,'3/4':26.67,'1':33.4,'1 1/4':42.16,'1 1/2':48.26,'2':60.33,'2 1/2':73.03,'3':88.9,'4':114.3}
for r in ROWS:
    if r['s'] in pub: assert abs(r['nod']-pub[r['s']])<0.02,(r['s'],r['nod'])
d={r['s']:r for r in ROWS}
assert d['1/2']['np']==1.814 and d['1/2']['bp']==1.814 and round(d['1/2']['nod']-d['1/2']['bd'],2)==0.38
assert d['1/4']['np']==1.411 and d['1/4']['bp']==1.337 and round((d['1/4']['np']-d['1/4']['bp'])*10,2)==0.74
assert d['2']['np']==2.209 and d['2']['bp']==2.309
D=json.dumps(ROWS)
ROWH=''.join(f'<tr data-s="{r["s"]}"><td>{r["s"]}</td><td>{r["nt"]:g}</td><td>{r["bt"]}</td><td>{r["np"]:.3f}</td><td>{r["bp"]:.3f}</td><td>{r["nod"]:.2f}</td><td>{r["bd"]:.3f}</td><td>{"same TPI" if r["nt"]==r["bt"] else "different"}</td></tr>' for r in ROWS)
OPTS=''.join(f'<option value="{r["s"]}"{" selected" if r["s"]=="1/2" else ""}>{r["s"]} in</option>' for r in ROWS)

T=dict(sec='thread-charts',slug='npt-vs-bsp-comparison',short='Angle, TPI, taper, sealing and fit by size',
 title='NPT vs BSP Thread Comparison: TPI, Angle, Sealing and Fit',
 desc='Free NPT vs BSP thread comparison: pick a pipe size to compare TPI, pitch, diameter, thread angle, taper and sealing, and see why NPT and BSP do not mix.',
 h1='NPT vs BSP Thread Comparison',
 intro='Pick a nominal pipe size from 1/16 to 4 in and the BSP type you are comparing with. The tool shows NPT and BSP threads per inch, pitch, diameter, the mismatch over 10 threads and whether the two can ever be joined, with the full comparison table below.',
 pills=['1/16 to 4 in sizes','NPT vs BSPT and BSPP','Pitch and diameter mismatch','ASME B1.20.1, ISO 7, ISO 228'],
 test="document.getElementById('nb-v').textContent==='Not interchangeable' && document.getElementById('nb-nt').textContent==='14 TPI (1.814 mm)' && document.getElementById('nb-bt').textContent==='14 TPI (1.814 mm)' && document.getElementById('nb-dd').textContent.indexOf('0.38 mm')===0 && document.querySelector('#nb-tab tr.pk td').textContent==='1/2'",
 css=CSS+'''
.ibuc .nb-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:12px}
.ibuc #nb-tab tr.pk td{background:#fff4e0;font-weight:700}
.ibuc #nb-tab td,.ibuc #nb-tab th{white-space:nowrap;text-align:center}
.ibuc #nb-tab tr{cursor:pointer}
.ibuc #nb-v.nb-bad{color:#8a1c1c;font-size:19px;hyphens:none;-webkit-hyphens:none;word-break:normal;overflow-wrap:normal}''',
 tool=f'''<div class="nb-g"><div class="ibuc-field"><label for="nb-s">Nominal pipe size</label><select id="nb-s">{OPTS}</select></div>
<div class="ibuc-field"><label for="nb-b">Compare NPT with</label><select id="nb-b"><option value="T" selected>BSPT (R, Rc, Rp) tapered</option><option value="P">BSPP (G) parallel</option></select></div></div>
<div class="tl-ex">Examples: <button type="button" data-s="1/2">1/2 in</button><button type="button" data-s="1/4">1/4 in</button><button type="button" data-s="3/4">3/4 in</button><button type="button" data-s="1">1 in</button><button type="button" data-s="2">2 in</button></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Can NPT and BSP be joined?</span><b id="nb-v"></b></div><div class="ibuc-o"><span>NPT threads per inch</span><b id="nb-nt"></b></div><div class="ibuc-o"><span>BSP threads per inch</span><b id="nb-bt"></b></div><div class="ibuc-o"><span>Pitch drift over 10 threads</span><b id="nb-10"></b></div><div class="ibuc-o"><span>Diameter difference</span><b id="nb-dd"></b></div><div class="ibuc-o"><span>Thread angle</span><b>NPT 60°, BSP 55°</b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="nb-steps"></ol></div>
<div class="ibuc-tw"><table class="ibuc-t" id="nb-cmp"><thead><tr><th>Feature</th><th>NPT</th><th id="nb-bh">BSPT</th></tr></thead><tbody></tbody></table></div>
<div class="ibuc-field"><label for="nb-q">Search the size table</label><input type="text" id="nb-q" placeholder="for example 3/4 or 11.5" autocomplete="off"></div>
<div class="ibuc-tw"><table class="ibuc-t" id="nb-tab"><thead><tr><th>Size (in)</th><th>NPT TPI</th><th>BSP TPI</th><th>NPT pitch (mm)</th><th>BSP pitch (mm)</th><th>NPT OD (mm)</th><th>BSP major dia (mm)</th><th>TPI</th></tr></thead><tbody>{ROWH}</tbody></table></div>
<p class="tl-small">Click a row to load it. NPT OD is the pipe outside diameter from the ASME B1.20.1 size tables; BSP major diameter is from ISO 228 1 and ISO 7 1. Pitch = 25.4 / TPI.</p>''',
 how='''<h2>NPT vs BSP: The Key Differences</h2>
<p>NPT (National Pipe Taper, ASME B1.20.1) is the North American pipe thread. BSP (British Standard Pipe) is used in the UK, Europe, India, Asia and Australia. Both are named by the same nominal pipe sizes, so a 1/2 NPT and a 1/2 BSP fitting look almost the same on the bench. They are still different threads.</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Feature</th><th>NPT</th><th>BSPT (R, Rc, Rp)</th><th>BSPP (G)</th></tr></thead><tbody>
<tr><td>Standard</td><td>ASME B1.20.1</td><td>ISO 7 1, EN 10226, BS 21</td><td>ISO 228 1</td></tr>
<tr><td>Thread angle</td><td>60°</td><td>55° (Whitworth)</td><td>55° (Whitworth)</td></tr>
<tr><td>Crests and roots</td><td>flat (truncated)</td><td>rounded</td><td>rounded</td></tr>
<tr><td>Form</td><td>tapered 1:16</td><td>tapered 1:16 (Rp female is parallel)</td><td>parallel</td></tr>
<tr><td>Where it seals</td><td>on the threads, with sealant</td><td>on the threads, with sealant</td><td>not on the threads: bonded washer, O ring or gasket</td></tr>
</tbody></table></div>
<p>The taper of 1:16 on diameter is 1/16 in per inch, or about 1° 47' included. As a tapered male is screwed into a tapered female the flanks wedge together, and the thread sealant (PTFE tape or paste) fills the small spiral gap left at the crests and roots.</p>
<div class="ibuc-fbox">Pitch (mm) = 25.4 &divide; TPI<br>Drift over n threads = n &times; (NPT pitch &minus; BSP pitch)</div>
<h3>Worked example</h3>
<p>Compare 1/2 in NPT with 1/2 in BSPT. Both have 14 TPI, so both have a pitch of 25.4 &divide; 14 = 1.814 mm and the drift over 10 threads is 0 mm. The NPT pipe OD is 0.840 in = 21.336 mm and the BSP major diameter is 20.955 mm, a difference of 0.38 mm. The thread angle is 60° against 55°, and the crests are flat against rounded, so the flanks touch only along a line and leave a spiral leak path. The result: not interchangeable.</p>
<p>At 1/4 in the mismatch is worse: NPT has 18 TPI (1.411 mm pitch) and BSP has 19 TPI (1.337 mm), so after 10 threads the two forms are 0.74 mm out of step and the joint locks after a few turns.</p>
<div class="ibuc-key"><b>Key insight:</b> 1/2 and 3/4 are the dangerous sizes. Because the TPI matches, an NPT male will screw into a BSP port by hand and may even pass a low pressure air test, then leak at hydrotest or working pressure. Identify the thread with a pitch gauge and an angle check, then use a proper adapter.</div>
<h3>How to tell them apart</h3>
<p>Count the threads per inch first: 27 against 28, 18 against 19 and 11.5 against 11 settle most sizes at once. For 1/2 and 3/4, look at the crests with a magnifier (flat on NPT, rounded on BSP) or use a 55° and 60° thread gauge. Markings help too: R, Rc and Rp are BSP tapered and parallel female, G is BSPP.</p>
<p>For full dimensions see the <a href="https://www.instrumentationblog.in/tools/thread-charts/npt-thread-chart/">NPT thread chart</a> and the <a href="https://www.instrumentationblog.in/tools/thread-charts/bsp-thread-chart/">BSP thread chart</a>. To identify an unknown thread from its diameter and pitch use the <a href="https://www.instrumentationblog.in/tools/thread-charts/thread-identifier/">thread identifier</a>, and to convert TPI to mm pitch the <a href="https://www.instrumentationblog.in/tools/thread-charts/tpi-to-pitch-converter/">TPI to pitch converter</a>.</p>''',
 faq=[('Are NPT and BSP threads interchangeable?','No. NPT has a 60° thread angle and flat crests, BSP has a 55° angle and rounded crests, and most sizes also differ in threads per inch. A mixed joint will leak or bind.'),
      ('Will 1/2 NPT fit 1/2 BSP?','Both have 14 TPI, so a 1/2 NPT male can screw into a 1/2 BSP port, but the 5° angle difference leaves a spiral leak path. It is not a pressure tight joint.'),
      ('How many threads per inch is 1/2 BSP?','14 TPI, a pitch of 1.814 mm. 1/2 NPT also has 14 TPI.'),
      ('What is the difference between BSPT and BSPP?','BSPT (R, Rc) is tapered 1:16 and seals on the threads with sealant. BSPP (G) is parallel and seals with a bonded washer, O ring or gasket, not on the threads.'),
      ('How can I identify NPT or BSP?','Measure the threads per inch with a pitch gauge: 18 means NPT and 19 means BSP at 1/4 and 3/8, 11.5 means NPT and 11 means BSP from 1 in to 2 in. For 1/2 and 3/4 check the thread angle or crest shape.')],
 ymal=('instrument-hook-up-drawing-guide','Instrument hook up drawing guide'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},D='''+D+''';
function f(x,n){return (+x+1e-9).toFixed(n)}
function g(x){return String(+(+x).toFixed(3))}
function calc(){var s=$('nb-s').value,b=$('nb-b').value,r=null,i,st=[];for(i=0;i<D.length;i++)if(D[i].s===s)r=D[i];if(!r)return;
 var dp=r.np-r.bp,dd=r.nod-r.bd,same=r.nt===r.bt,bn=b==='T'?'BSPT':'BSPP';
 $('nb-v').textContent='Not interchangeable';$('nb-v').className='nb-bad';
 $('nb-nt').textContent=g(r.nt)+' TPI ('+f(r.np,3)+' mm)';$('nb-bt').textContent=r.bt+' TPI ('+f(r.bp,3)+' mm)';
 $('nb-10').textContent=f(Math.abs(dp)*10,2)+' mm'+(same?', same pitch':'');
 $('nb-dd').textContent=f(Math.abs(dd),2)+' mm (NPT '+f(r.nod,2)+', BSP '+f(r.bd,3)+')';
 st.push('NPT pitch = 25.4 / '+g(r.nt)+' = '+f(r.np,3)+' mm; BSP pitch = 25.4 / '+r.bt+' = '+f(r.bp,3)+' mm');
 st.push(same?'The TPI is the same ('+r.bt+'), so the pitch does not drift':'Pitch difference = '+f(Math.abs(dp),3)+' mm per thread, so 10 threads drift '+f(Math.abs(dp)*10,2)+' mm and the joint binds after a few turns');
 st.push('NPT pipe OD '+f(r.nod,2)+' mm against BSP major diameter '+f(r.bd,3)+' mm: '+f(Math.abs(dd),2)+' mm apart');
 st.push('Thread angle 60° (NPT) against 55° ('+bn+') and flat against rounded crests, so the flanks cannot seal');
 st.push(b==='T'?'Both are 1:16 tapered and seal on the threads, but only with a matching thread form':'BSPP is parallel and seals on a washer or O ring, while NPT is tapered and seals on the threads');
 st.push('Result: not interchangeable. Use an NPT to '+bn+' adapter');
 $('nb-steps').innerHTML=st.map(function(x){return '<li>'+x+'</li>'}).join('');
 $('nb-bh').textContent=bn;
 var C=[['Size',s+' in NPT',s+' in '+(b==='T'?'R / Rc':'G')],['Threads per inch',g(r.nt),String(r.bt)],['Pitch',f(r.np,3)+' mm',f(r.bp,3)+' mm'],['Diameter',f(r.nod,2)+' mm pipe OD',f(r.bd,3)+' mm major'],['Thread angle','60°','55°'],['Crests and roots','flat','rounded'],['Form','tapered 1:16',b==='T'?'tapered 1:16':'parallel'],['Seals','on the threads with sealant',b==='T'?'on the threads with sealant':'washer, O ring or gasket'],['Standard','ASME B1.20.1',b==='T'?'ISO 7 1, EN 10226':'ISO 228 1']];
 $('nb-cmp').querySelector('tbody').innerHTML=C.map(function(c){return '<tr><td>'+c[0]+'</td><td>'+c[1]+'</td><td>'+c[2]+'</td></tr>'}).join('');
 Array.prototype.forEach.call(document.querySelectorAll('#nb-tab tbody tr'),function(t){t.classList.toggle('pk',t.getAttribute('data-s')===s)})}
$('nb-s').addEventListener('change',calc);$('nb-b').addEventListener('change',calc);
Array.prototype.forEach.call(document.querySelectorAll('#tl-app .tl-ex button'),function(x){x.addEventListener('click',function(){$('nb-s').value=x.getAttribute('data-s');calc()})});
Array.prototype.forEach.call(document.querySelectorAll('#nb-tab tbody tr'),function(t){t.addEventListener('click',function(){$('nb-s').value=t.getAttribute('data-s');calc()})});
$('nb-q').addEventListener('input',function(){var q=this.value.trim().toLowerCase();Array.prototype.forEach.call(document.querySelectorAll('#nb-tab tbody tr'),function(t){t.style.display=(!q||t.textContent.toLowerCase().indexOf(q)>=0)?'':'none'})});
calc();})();''')
