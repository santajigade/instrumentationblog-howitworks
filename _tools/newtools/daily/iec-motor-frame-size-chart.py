from tools_logic import CSS
import json
# Sources opened 2026-12-20:
# Dimensions A, B, C, H and shaft D x E, frames 56 to 200L: ABB General Purpose Motors catalogue GB 12 2004 RevA (dimension drawings),
#   agreeing with ABB catalogue 09 2003, Kollmorgen IEC frame size page and inverterdrive.com motor frame vs shaft.
# Frames 100L to 280M: Siemens SIMOTICS 1LE0 catalogue (dimensions "assigned in DIN EN 50347"); 2 pole vs 4 pole shaft split from the same
#   catalogue, ABB IEC poster and inverterdrive.com (4 pole: 225 60x140, 250 65x140, 280 75x140).
# Rated kW at 50 Hz by poles: ABB aluminium basic design rating tables (56 to 280), Siemens 1LE0 rating tables (100L to 280M, incl. 280M 6 pole 55 kW).
F=[# frame, H, A, B, C, shaft 2 pole, shaft 4 to 8 pole, kW 2p, 4p, 6p, 8p
 ('56',56,90,71,36,'9 x 20','9 x 20',[0.09,0.12],[0.06,0.09],[],[]),
 ('63',63,100,80,40,'11 x 23','11 x 23',[0.18,0.25],[0.12,0.18],[0.09,0.12],[0.055]),
 ('71',71,112,90,45,'14 x 30','14 x 30',[0.37,0.55],[0.25,0.37],[0.18,0.25],[0.09,0.12]),
 ('80',80,125,100,50,'19 x 40','19 x 40',[0.75,1.1],[0.55,0.75],[0.37,0.55],[0.18,0.25]),
 ('90S',90,140,100,56,'24 x 50','24 x 50',[1.5],[1.1],[0.75],[0.37]),
 ('90L',90,140,125,56,'24 x 50','24 x 50',[1.5,2.2],[1.1,1.5],[1.1],[0.55]),
 ('100L',100,160,140,63,'28 x 60','28 x 60',[3],[1.5,2.2,3],[1.5],[0.75,1.1]),
 ('112M',112,190,140,70,'28 x 60','28 x 60',[4],[3,4],[2.2],[1.5]),
 ('132S',132,216,140,89,'38 x 80','38 x 80',[5.5,7.5],[5.5],[3],[2.2]),
 ('132M',132,216,178,89,'38 x 80','38 x 80',[],[7.5],[4,5.5],[3]),
 ('160M',160,254,210,108,'42 x 110','42 x 110',[11,15],[11],[7.5],[4,5.5]),
 ('160L',160,254,254,108,'42 x 110','42 x 110',[18.5],[15],[11],[7.5]),
 ('180M',180,279,241,121,'48 x 110','48 x 110',[22],[18.5],[],[]),
 ('180L',180,279,279,121,'48 x 110','48 x 110',[],[22],[15],[11]),
 ('200L',200,318,305,133,'55 x 110','55 x 110',[30,37],[30],[18.5,22],[15]),
 ('225S',225,356,286,149,'','60 x 140',[],[37],[],[18.5]),
 ('225M',225,356,311,149,'55 x 110','60 x 140',[45],[45],[30],[22]),
 ('250M',250,406,349,168,'60 x 140','65 x 140',[55],[55],[37],[30]),
 ('280S',280,457,368,190,'65 x 140','75 x 140',[75],[75],[45],[37]),
 ('280M',280,457,419,190,'65 x 140','75 x 140',[90],[90],[55],[])]
P={2:7,4:8,6:9,8:10}
def find(kw,p):
    for r in F:
        if kw in r[P[p]]: return r[0],kw
    best=None
    for r in F:
        for k in r[P[p]]:
            if k>=kw and (best is None or k<best[1]): best=(r[0],k)
    return best
assert find(7.5,4)==('132M',7.5) and find(0.37,6)==('80',0.37) and find(45,2)==('225M',45)
assert find(5,4)==('132S',5.5) and find(90,4)==('280M',90) and find(100,4) is None and find(0.09,8)==('71',0.09)
for r in F: assert r[0].rstrip('SML')==str(r[1])  # frame number = shaft height H
D=json.dumps([dict(f=r[0],h=r[1],a=r[2],b=r[3],c=r[4],s2=r[5],s4=r[6],k={2:r[7],4:r[8],6:r[9],8:r[10]}) for r in F])
def ks(l): return ', '.join(f'{k:g}' for k in l) if l else '&middot;'
ROWH=''.join(f'<tr data-f="{r[0]}"><td>{r[0]}</td><td>{r[1]}</td><td>{r[5] or "&middot;"}</td><td>{r[6]}</td><td>{r[2]}</td><td>{r[3]}</td><td>{r[4]}</td><td>{ks(r[7])}</td><td>{ks(r[8])}</td><td>{ks(r[9])}</td><td>{ks(r[10])}</td></tr>' for r in F)
OPTS=''.join(f'<option value="{r[0]}"{" selected" if r[0]=="132M" else ""}>{r[0]}</option>' for r in F)

T=dict(sec='electrical-selection',slug='iec-motor-frame-size-chart',short='Frame, shaft height, shaft size and kW by poles',
 title='IEC Motor Frame Size Chart: Shaft, Foot Holes and kW by Poles',
 desc='Free IEC motor frame size chart: find the frame for a kW and pole count, or look up shaft height, shaft diameter, foot hole spacing and kW for frames 56 to 280.',
 h1='IEC Motor Frame Size Chart',
 intro='Enter the motor power and number of poles to find the usual IEC frame size, or pick a frame to look it up. You get the shaft height, shaft diameter and length, foot hole spacing and the standard kW ratings built in that frame, with the row highlighted in the chart.',
 pills=['Frames 56 to 280M','kW to frame finder','2, 4, 6 and 8 pole','IEC 60072 1 dimensions'],
 test="document.getElementById('mf-f').textContent==='132M' && document.getElementById('mf-h').textContent==='132 mm' && document.getElementById('mf-s').textContent==='38 x 80 mm' && document.getElementById('mf-ab').textContent==='216 x 178 mm' && document.querySelector('#mf-tab tr.pk td').textContent==='132M'",
 css=CSS+'''
.ibuc .mf-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:12px}
.ibuc #mf-tab tr.pk td{background:#fff4e0;font-weight:700}
.ibuc #mf-tab td,.ibuc #mf-tab th{white-space:nowrap;text-align:center}
.ibuc #mf-tab tr{cursor:pointer}''',
 tool=f'''<div class="mf-g"><div class="ibuc-field"><label for="mf-m">Find by</label><select id="mf-m"><option value="k" selected>Power and poles</option><option value="f">Frame size</option></select></div>
<div class="ibuc-field" id="mf-kw"><label for="mf-k">Motor power (kW)</label><input type="number" id="mf-k" value="7.5" min="0.01" step="any"></div>
<div class="ibuc-field" id="mf-fw" style="display:none"><label for="mf-fs">Frame</label><select id="mf-fs">{OPTS}</select></div>
<div class="ibuc-field"><label for="mf-p">Poles (speed at 50 Hz)</label><select id="mf-p"><option value="2">2 pole (3000 rpm)</option><option value="4" selected>4 pole (1500 rpm)</option><option value="6">6 pole (1000 rpm)</option><option value="8">8 pole (750 rpm)</option></select></div></div>
<div class="tl-ex">Examples: <button type="button" data-k="7.5" data-p="4">7.5 kW 4 pole</button><button type="button" data-k="0.75" data-p="2">0.75 kW 2 pole</button><button type="button" data-k="22" data-p="6">22 kW 6 pole</button><button type="button" data-k="45" data-p="2">45 kW 2 pole</button><button type="button" data-k="3" data-p="8">3 kW 8 pole</button></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>IEC frame size</span><b id="mf-f"></b></div><div class="ibuc-o"><span>Shaft height H</span><b id="mf-h"></b></div><div class="ibuc-o main"><span>Shaft D x E</span><b id="mf-s"></b></div><div class="ibuc-o"><span>Foot holes A x B</span><b id="mf-ab"></b></div><div class="ibuc-o"><span>Shaft shoulder to foot hole C</span><b id="mf-c"></b></div><div class="ibuc-o"><span id="mf-kl">kW in this frame</span><b id="mf-kk"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="mf-steps"></ol></div>
<div class="ibuc-field"><label for="mf-q">Search the chart (frame or kW)</label><input type="text" id="mf-q" placeholder="for example 160 or 11" autocomplete="off"></div>
<div class="ibuc-tw"><table class="ibuc-t" id="mf-tab"><thead><tr><th>Frame</th><th>H</th><th>Shaft 2 pole</th><th>Shaft 4 to 8 pole</th><th>A</th><th>B</th><th>C</th><th>kW 2 pole</th><th>kW 4 pole</th><th>kW 6 pole</th><th>kW 8 pole</th></tr></thead><tbody>{ROWH}</tbody></table></div>
<p class="tl-small">All dimensions in mm, foot mounted (IM B3). kW at 50 Hz for TEFC (IC411) motors as listed in ABB and Siemens general purpose catalogues. A dot means no standard rating in that frame. Always confirm on the maker's dimension sheet.</p>''',
 how='''<h2>How IEC Motor Frame Sizes Work</h2>
<p>IEC 60072 1 sets the mounting dimensions of foot and flange mounted motors. The frame number is the shaft height H in millimetres, measured from the bottom of the feet to the shaft centre line. A 132 frame has its shaft centre 132 mm above the feet. The letter after the number (S, M or L for short, medium, long) sets the distance B between the foot holes along the motor, so a longer, more powerful motor can share the same shaft height.</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Letter</th><th>Meaning</th><th>What changes</th></tr></thead><tbody>
<tr><td>H</td><td>shaft height</td><td>the frame number itself</td></tr>
<tr><td>A</td><td>foot hole spacing across the motor</td><td>same for S, M and L of one frame</td></tr>
<tr><td>B</td><td>foot hole spacing along the motor</td><td>grows from S to M to L</td></tr>
<tr><td>C</td><td>shaft shoulder to nearest foot hole</td><td>same for one frame number</td></tr>
<tr><td>D x E</td><td>shaft diameter x shaft length</td><td>can be smaller on 2 pole motors from 225 up</td></tr>
</tbody></table></div>
<p>EN 50347 goes one step further and assigns standard outputs to each frame for 2, 4, 6 and 8 pole motors. That is why a 7.5 kW 4 pole motor from any European maker fits the same base plate and coupling: the frame, feet and shaft are interchangeable.</p>
<div class="ibuc-fbox">Frame number = shaft height H (mm)<br>Synchronous speed = 120 &times; f &divide; poles = 3000, 1500, 1000, 750 rpm at 50 Hz</div>
<h3>Worked example</h3>
<p>A pump needs a 7.5 kW 4 pole motor. In the 4 pole column, 7.5 kW sits in frame 132M. So the shaft height is 132 mm, the shaft is 38 mm diameter by 80 mm long, the foot holes are A = 216 mm across by B = 178 mm along, and C is 89 mm. The same power at 2 pole fits a 132S frame, which has the shorter B of 140 mm.</p>
<div class="ibuc-key"><b>Key insight:</b> from frame 225 up, a 2 pole motor has a smaller shaft than a 4 pole motor of the same frame (225M: 55 x 110 mm against 60 x 140 mm) because it makes the same power at half the torque. Check the pole count before ordering a coupling.</div>
<h3>Choosing a replacement motor</h3>
<p>Match the frame, the pole count and the mounting (IM B3 foot, B5 flange or B14 face). The kW can go up within the same frame, but the shaft, feet and centre height must match. When the duty needs more power than the frame offers, the next frame changes H, so the base and coupling alignment must be redone.</p>
<p>To size the supply side use the <a href="https://www.instrumentationblog.in/tools/electrical-selection/wire-gauge-calculator/">wire gauge calculator</a>, the <a href="https://www.instrumentationblog.in/tools/electrical-selection/circuit-breaker-size-calculator/">circuit breaker size calculator</a> and the <a href="https://www.instrumentationblog.in/tools/electrical-selection/contactor-utilization-categories/">contactor utilization categories</a>. Test your motor knowledge with the <a href="https://www.instrumentationblog.in/tools/practice-tests/electrical-motors-quiz/">electrical motors quiz</a>.</p>''',
 faq=[('What does IEC motor frame size mean?','The frame number is the shaft centre height in mm above the base of the feet, set by IEC 60072 1. A 160 frame has a 160 mm shaft height.'),
      ('What frame size is a 7.5 kW 4 pole motor?','IEC frame 132M, with a 38 x 80 mm shaft. A 7.5 kW 2 pole motor is usually frame 132S.'),
      ('What do S, M and L mean in a motor frame?','Short, medium and long. They change the foot hole spacing B along the motor while the shaft height H stays the same.'),
      ('What is the shaft diameter of a 100L motor?','28 mm diameter by 60 mm long, the same as frame 112M.'),
      ('Why is the shaft smaller on a 2 pole motor?','A 2 pole motor turns at about 3000 rpm and gives half the torque of a 4 pole motor of the same power, so from frame 225 up it uses a smaller shaft.')],
 ymal=('motor-nameplate-details-explained','Motor nameplate details explained'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},D='''+D+''';
function g(x){return String(+(+x).toFixed(3))}
function kl(a){return a.length?a.map(g).join(', ')+' kW':'none'}
function find(kw,p){var i,j,b=null;for(i=0;i<D.length;i++)if(D[i].k[p].indexOf(kw)>=0)return [D[i],kw];
 for(i=0;i<D.length;i++)for(j=0;j<D[i].k[p].length;j++){var k=D[i].k[p][j];if(k>=kw&&(!b||k<b[1]))b=[D[i],k]}return b}
function show(r,p,st){var sh=p===2?r.s2:r.s4;
 $('mf-f').textContent=r.f;$('mf-h').textContent=r.h+' mm';$('mf-s').textContent=sh?sh+' mm':'no 2 pole motor in this frame';
 $('mf-ab').textContent=r.a+' x '+r.b+' mm';$('mf-c').textContent=r.c+' mm';$('mf-kl').textContent='kW in this frame, '+p+' pole';$('mf-kk').textContent=kl(r.k[p]);
 st.push('Frame '+r.f+': shaft height H = '+r.h+' mm (the frame number)');
 st.push('Shaft for '+p+' pole: '+(sh?sh+' mm (diameter D x length E)':'not built as 2 pole'));
 st.push('Foot holes A x B = '+r.a+' x '+r.b+' mm, shaft shoulder to first foot hole C = '+r.c+' mm');
 st.push(p+' pole ratings in '+r.f+': '+kl(r.k[p])+'; synchronous speed '+(6000/p)+' rpm at 50 Hz');
 $('mf-steps').innerHTML=st.map(function(x){return '<li>'+x+'</li>'}).join('');
 Array.prototype.forEach.call(document.querySelectorAll('#mf-tab tbody tr'),function(t){t.classList.toggle('pk',t.getAttribute('data-f')===r.f)})}
function clear(m){['mf-f','mf-h','mf-s','mf-ab','mf-c','mf-kk'].forEach(function(i){$(i).textContent='?'});$('mf-f').textContent=m;$('mf-steps').innerHTML='';
 Array.prototype.forEach.call(document.querySelectorAll('#mf-tab tbody tr'),function(t){t.classList.remove('pk')})}
function calc(){var m=$('mf-m').value,p=+$('mf-p').value,st=[];
 $('mf-kw').style.display=m==='k'?'':'none';$('mf-fw').style.display=m==='f'?'':'none';
 if(m==='f'){var f=$('mf-fs').value,r=null;D.forEach(function(x){if(x.f===f)r=x});show(r,p,st);return}
 var kw=parseFloat($('mf-k').value);if(!(kw>0)){clear('enter kW above 0');return}
 var res=find(kw,p);if(!res){clear('above 280M');$('mf-steps').innerHTML='<li>'+g(kw)+' kW '+p+' pole is above the largest rating in this chart (frame 280M). Check frames 315 and up in the maker catalogue.</li>';return}
 st.push(res[1]===kw?'Look up '+g(kw)+' kW in the '+p+' pole column: found in frame '+res[0].f:g(kw)+' kW is not a standard '+p+' pole rating; the next standard rating up is '+g(res[1])+' kW in frame '+res[0].f);
 show(res[0],p,st)}
['mf-m','mf-p','mf-fs'].forEach(function(i){$(i).addEventListener('change',calc)});$('mf-k').addEventListener('input',calc);
Array.prototype.forEach.call(document.querySelectorAll('#tl-app .tl-ex button'),function(b){b.addEventListener('click',function(){$('mf-m').value='k';$('mf-k').value=b.getAttribute('data-k');$('mf-p').value=b.getAttribute('data-p');calc()})});
Array.prototype.forEach.call(document.querySelectorAll('#mf-tab tbody tr'),function(t){t.addEventListener('click',function(){$('mf-m').value='f';$('mf-fs').value=t.getAttribute('data-f');calc()})});
$('mf-q').addEventListener('input',function(){var q=this.value.trim().toLowerCase();Array.prototype.forEach.call(document.querySelectorAll('#mf-tab tbody tr'),function(t){t.style.display=(!q||t.textContent.toLowerCase().indexOf(q)>=0)?'':'none'})});
calc();})();''')
