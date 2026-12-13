from tools_logic import CSS
import json
# code, family, principle, IEC 60079 part, gas EPL, dust EPL, note
# Sources: R. Stahl "Marking of electrical equipment", Pepperl+Fuchs "Types of Protection" (tdoct5494),
# Beckhoff "Ignition protection types" table.
R=[
 ('da','Flameproof enclosure','Enclosure withstands an internal explosion and stops it spreading to the outside','1','Ga','','Only for catalytic and portable gas sensors with free internal volume up to 5 cm³ (Pepperl+Fuchs)'),
 ('db','Flameproof enclosure','Enclosure withstands an internal explosion and stops it spreading to the outside','1','Gb','','The common Ex d level for motors, junction boxes and transmitter housings'),
 ('dc','Flameproof enclosure','Enclosure withstands an internal explosion and stops it spreading to the outside','1','Gc','','Replaced the old nC (enclosed break device) per Pepperl+Fuchs'),
 ('eb','Increased safety','Extra construction measures so no arcs, sparks or hot surfaces occur in normal and expected fault conditions','7','Gb','','Terminal boxes, motors, lighting'),
 ('ec','Increased safety','Extra construction measures so no arcs, sparks or hot surfaces occur in normal operation','7','Gc','','Replaced the old nA (non sparking) per Pepperl+Fuchs'),
 ('ia','Intrinsic safety','Energy is limited so sparks and heat cannot ignite the atmosphere, safe with 2 faults','11','Ga','Da','Common choice for zone 0 instrument loops'),
 ('ib','Intrinsic safety','Energy is limited so sparks and heat cannot ignite the atmosphere, safe with 1 fault','11','Gb','Db',''),
 ('ic','Intrinsic safety','Energy is limited so sparks and heat cannot ignite the atmosphere in normal operation','11','Gc','Dc',''),
 ('ma','Encapsulation','Parts that could ignite are cast into a compound so the atmosphere cannot reach them','18','Ga','Da',''),
 ('mb','Encapsulation','Parts that could ignite are cast into a compound so the atmosphere cannot reach them','18','Gb','Db','Solenoid valve coils are a typical example'),
 ('mc','Encapsulation','Parts that could ignite are cast into a compound so the atmosphere cannot reach them','18','Gc','Dc',''),
 ('pxb','Pressurized enclosure','Protective gas at overpressure keeps the flammable atmosphere out; px brings the inside from zone 1 to safe','2','Gb','Db','Analyser houses, large motors, control cabinets'),
 ('pyb','Pressurized enclosure','Protective gas at overpressure keeps the flammable atmosphere out; py brings the inside from zone 1 to zone 2','2','Gb','Db',''),
 ('pzc','Pressurized enclosure','Protective gas at overpressure keeps the flammable atmosphere out; pz brings the inside from zone 2 to safe','2','Gc','Dc',''),
 ('ob','Liquid immersion','Ignition sources are immersed in a protective liquid so the gas above cannot ignite','6','Gb','','Transformers and switchgear'),
 ('oc','Liquid immersion','Ignition sources are immersed in a protective liquid so the gas above cannot ignite','6','Gc','',''),
 ('qb','Powder filling','Live parts are surrounded by fine filling material that quenches any arc or flame','5','Gb','','Capacitors and electronic ballast parts'),
 ('nA','Non sparking (type n)','Equipment does not arc or spark in normal operation','15','Gc','','Older marking, now ec'),
 ('nC','Enclosed break (type n)','Sparking contacts are sealed or enclosed so an internal ignition cannot spread','15','Gc','','Older marking, now dc'),
 ('nR','Restricted breathing (type n)','Enclosure is sealed so well that gas enters only very slowly','15','Gc','',''),
 ('ta','Protection by enclosure (dust)','Dust tight enclosure with limited surface temperature','31','','Da','Replaced the old tD of IEC 61241 1'),
 ('tb','Protection by enclosure (dust)','Dust tight enclosure with limited surface temperature','31','','Db',''),
 ('tc','Protection by enclosure (dust)','Dust tight enclosure with limited surface temperature','31','','Dc',''),
 ('op is','Optical radiation, inherently safe','Optical power is limited so the beam cannot ignite the atmosphere','28','marked','marked','EPL depends on the design, read the marking'),
 ('op pr','Optical radiation, protected','Radiation is kept inside a fibre or protected path','28','Gb','Db',''),
 ('op sh','Optical radiation, interlocked','An interlock cuts the beam if the protected path breaks','28','marked','marked','EPL depends on the design, read the marking'),
]
ZONES={'0':('G',['Ga'],'1G'),'1':('G',['Ga','Gb'],'2G'),'2':('G',['Ga','Gb','Gc'],'3G'),'20':('D',['Da'],'1D'),'21':('D',['Da','Db'],'2D'),'22':('D',['Da','Db','Dc'],'3D')}
def zz(g,d):
    z=[]
    for e,zs in (('Ga','0, 1, 2'),('Gb','1, 2'),('Gc','2')):
        if g==e: z.append(zs)
    for e,zs in (('Da','20, 21, 22'),('Db','21, 22'),('Dc','22')):
        if d==e: z.append(zs)
    return ' and '.join(z) if z else 'as marked'
ROWS=''.join(f'<tr data-g="{g}" data-d="{d}"><td><b>Ex {c}</b></td><td>{f}</td><td>{p}</td><td>{pt}</td><td>{" / ".join(x for x in (g,d) if x) if g!="marked" else "as marked"}</td><td>{zz(g,d)}</td><td>{n}</td></tr>' for c,f,p,pt,g,d,n in R)
DATA=json.dumps(dict(R=[dict(c=c,f=f,g=g,d=d) for c,f,p,pt,g,d,n in R],Z={k:dict(t=t,e=e,c=c) for k,(t,e,c) in ZONES.items()}))
B='https://www.instrumentationblog.in/tools/enclosure-ratings/'
T=dict(sec='enclosure-ratings',slug='ex-protection-types-chart',short='Ex d, e, i, p, m, o, q, n, t and op with EPL and zones',
 title='Ex Protection Types Chart: Ex d, e, i, p, m, t with EPL and Zones',
 desc='Free Ex protection types chart: pick a hazardous area zone to see the required EPL, ATEX category and every IEC 60079 Ex protection type allowed there.',
 h1='Ex Protection Types Chart (Ex d, e, i, p)',
 intro='Pick the zone of your hazardous area. The tool shows the equipment protection level (EPL) and ATEX category it needs and highlights every Ex protection type that may be installed there. Search the full chart of IEC 60079 protection concepts below by code or name.',
 pills=['26 protection codes','Gas and dust zones','EPL and ATEX category','Searchable chart'],
 test="document.getElementById('ex1-epl').textContent==='Gb or Ga' && document.getElementById('ex1-cat').textContent==='2G (or 1G)' && document.getElementById('ex1-n').textContent==='12' && document.querySelectorAll('#ex1-tab tbody tr.ex1-ok').length===12",
 css=CSS+'''
.ibuc .ex1-z{display:flex;gap:8px;flex-wrap:wrap;margin:6px 0 14px}
.ibuc .ex1-z button{min-width:78px;border:2px solid #9fb2d6;border-radius:12px;background:#fff;padding:8px 10px;font:700 15px Consolas,Menlo,monospace;cursor:pointer;color:#13275e}
.ibuc .ex1-z button.on{background:#1e63b8;border-color:#1e63b8;color:#fff}
.ibuc .ex1-z button.dz{border-color:#d8b46a}
.ibuc .ex1-z button.dz.on{background:#a8620a;border-color:#a8620a}
.ibuc .ex1-chips{display:flex;flex-wrap:wrap;gap:6px;margin:6px 0 0}
.ibuc .ex1-chips span{background:#e6f4ea;color:#14532d;border-radius:8px;padding:3px 9px;font:700 14px Consolas,Menlo,monospace}
.ibuc #ex1-tab tr.ex1-ok td{background:#eef7f0}
.ibuc #ex1-tab tr.ex1-no td{color:#8a94a6}
.ibuc #ex1-tab td:first-child{white-space:nowrap}
.ibuc #ex1-tab{min-width:820px}''',
 tool='''<p class="tl-small" style="margin:0">Gas zones</p>
<div class="ex1-z" id="ex1-zg"><button type="button" data-z="0">Zone 0</button><button type="button" data-z="1" class="on">Zone 1</button><button type="button" data-z="2">Zone 2</button></div>
<p class="tl-small" style="margin:0">Dust zones</p>
<div class="ex1-z" id="ex1-zd"><button type="button" data-z="20" class="dz">Zone 20</button><button type="button" data-z="21" class="dz">Zone 21</button><button type="button" data-z="22" class="dz">Zone 22</button></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Required EPL</span><b id="ex1-epl"></b></div><div class="ibuc-o main"><span>ATEX equipment category</span><b id="ex1-cat"></b></div><div class="ibuc-o"><span>Protection codes allowed</span><b id="ex1-n"></b></div></div>
<div class="ex1-chips" id="ex1-chips"></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="ex1-steps"></ol></div>
<h3 style="margin-top:18px">IEC 60079 protection types chart</h3>
<div class="ibuc-field"><label for="ex1-q">Search the chart</label><input type="text" id="ex1-q" placeholder="for example ia, flameproof, dust, zone 21" autocomplete="off"></div>
<div class="ibuc-tw"><table class="ibuc-t" id="ex1-tab"><thead><tr><th>Code</th><th>Type of protection</th><th>Principle</th><th>IEC 60079 part</th><th>EPL</th><th>Zones</th><th>Note</th></tr></thead><tbody>'''+ROWS+'''</tbody></table></div>
<p class="tl-small">Green rows are allowed in the selected zone. op is and op sh carry the EPL shown on their marking, so they are not counted.</p>''',
 how='''<h2>How Ex Protection Types, EPL and Zones Fit Together</h2>
<p>Every piece of electrical equipment for a hazardous area carries an Ex marking that names its type of protection, for example Ex db, Ex eb or Ex ia. Each type is defined in its own part of the IEC 60079 series and uses a different idea to stop ignition: contain the explosion, prevent sparks, limit energy, keep the gas out or seal the parts away.</p>
<p>The letter after the code (a, b or c) gives the level of protection, and that level sets the equipment protection level (EPL). The EPL decides which zone the equipment may be installed in. Zones themselves come from the area classification to IEC 60079 10 1 for gas and IEC 60079 10 2 for dust.</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Zone</th><th>Explosive atmosphere is</th><th>EPL needed</th><th>ATEX category</th></tr></thead><tbody>
<tr><td>0</td><td>present continuously or for long periods (gas)</td><td>Ga</td><td>1G</td></tr>
<tr><td>1</td><td>likely in normal operation (gas)</td><td>Gb or Ga</td><td>2G or 1G</td></tr>
<tr><td>2</td><td>not likely, and only briefly (gas)</td><td>Gc, Gb or Ga</td><td>3G, 2G or 1G</td></tr>
<tr><td>20</td><td>present continuously as a dust cloud</td><td>Da</td><td>1D</td></tr>
<tr><td>21</td><td>likely in normal operation (dust)</td><td>Db or Da</td><td>2D or 1D</td></tr>
<tr><td>22</td><td>not likely, and only briefly (dust)</td><td>Dc, Db or Da</td><td>3D, 2D or 1D</td></tr>
</tbody></table></div>
<div class="ibuc-fbox">Level a &rarr; EPL Ga or Da &rarr; zones 0, 1, 2 or 20, 21, 22<br>Level b &rarr; EPL Gb or Db &rarr; zones 1, 2 or 21, 22<br>Level c &rarr; EPL Gc or Dc &rarr; zone 2 or 22</div>
<h3>Worked example</h3>
<p>A pressure transmitter will be installed on a hydrocarbon line classified as zone 1. Zone 1 needs EPL Gb or better, which is ATEX category 2G. Any code with level a or b is allowed: da, db, eb, ia, ib, ma, mb, pxb, pyb, ob, qb and op pr, which is 12 codes, exactly what the tool lists for zone 1. A transmitter marked Ex db IIC T4 Gb or Ex ia IIC T4 Ga is suitable. One marked Ex ic or Ex ec is not, because level c is only for zone 2.</p>
<h3>Gas group and temperature class</h3>
<p>The type of protection is only part of the marking. The gas group (IIA such as propane, IIB such as ethylene, IIC such as hydrogen) must be equal to or higher than the gas present, and the temperature class must be below the auto ignition temperature of the gas. T1 allows surfaces up to 450 °C, T2 300 °C, T3 200 °C, T4 135 °C, T5 100 °C and T6 85 °C. Dust equipment states a maximum surface temperature such as T80 °C instead of a class.</p>
<div class="ibuc-key"><b>Key insight:</b> the old type n codes have been renamed. Pepperl+Fuchs notes that nA became ec (IEC 60079 part 7, 2015) and nC became dc (IEC 60079 part 1, 2014), so new zone 2 equipment is marked Ex ec or Ex dc, while nR is still used.</div>
<p>Data in this chart comes from the R. Stahl guide to Ex marking, the Pepperl+Fuchs types of protection guide and the Beckhoff ignition protection table, all based on the IEC 60079 series. For the matching gas classes in North America use the <a href="'''+B+'''class-division-decoder/">Class Division decoder</a>, and for enclosure sealing grades see the <a href="'''+B+'''nema-to-ip-converter/">NEMA to IP converter</a>. More safety calculators are on the <a href="https://www.instrumentationblog.in/calculators/safety/">safety calculators</a> page.</p>''',
 faq=[('What are the main types of Ex protection?','Flameproof (d), increased safety (e), intrinsic safety (i), pressurization (p), encapsulation (m), liquid immersion (o), powder filling (q), type n, protection by enclosure for dust (t) and optical radiation (op), each defined in a part of IEC 60079.'),
      ('What is the difference between Ex ia and Ex ib?','Both are intrinsic safety. Ex ia stays safe with two faults and has EPL Ga, so it is allowed in zone 0. Ex ib is safe with one fault, has EPL Gb and is limited to zones 1 and 2.'),
      ('Can Ex db equipment be used in zone 0?','No. Ex db has EPL Gb, so it is allowed in zones 1 and 2 only. Zone 0 needs EPL Ga, such as Ex ia, Ex ma or the special Ex da level for small gas sensors.'),
      ('What does EPL Gb mean?','Equipment protection level Gb is high protection for gas atmospheres. It is not a source of ignition in normal operation or with expected faults, and it matches ATEX category 2G for zone 1.'),
      ('What replaced Ex nA?','Ex ec, increased safety level c, defined in IEC 60079 part 7 since the 2015 edition. Ex nC was replaced by Ex dc.')],
 ymal=('explosion-proof-vs-intrinsically-safe-instruments','Explosion proof vs intrinsically safe instruments'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},D='''+DATA+''',cur='1';
function draw(){var z=D.Z[cur],gas=z.t==='G',ok=[],rows=$('ex1-tab').querySelectorAll('tbody tr');
 D.R.forEach(function(r,i){var e=gas?r.g:r.d,y=z.e.indexOf(e)>=0;if(y)ok.push('Ex '+r.c);rows[i].className=y?'ex1-ok':'ex1-no'});
 var best=z.e[z.e.length-1],alt=z.e.slice(0,-1).reverse();
 $('ex1-epl').textContent=best+(alt.length?' or '+alt.join(' or '):'');
 var cats={'1G':'1G','2G':'2G (or 1G)','3G':'3G (or 2G, 1G)','1D':'1D','2D':'2D (or 1D)','3D':'3D (or 2D, 1D)'};
 $('ex1-cat').textContent=cats[z.c];$('ex1-n').textContent=ok.length;
 $('ex1-chips').innerHTML=ok.map(function(c){return '<span>'+c+'</span>'}).join('');
 var lv={Ga:'a',Gb:'b',Gc:'c',Da:'a',Db:'b',Dc:'c'};
 $('ex1-steps').innerHTML=['Zone '+cur+' is a '+(gas?'gas':'dust')+' zone',
  'Zone '+cur+' needs EPL '+z.e.slice().reverse().join(' or ')+' (IEC 60079 14)',
  'Protection levels allowed: '+z.e.map(function(e){return lv[e]}).reverse().join(', '),
  ok.length+' protection codes have one of these EPLs: '+ok.join(', '),
  'Matching ATEX equipment category: '+cats[z.c]].map(function(x){return '<li>'+x+'</li>'}).join('')}
Array.prototype.forEach.call(document.querySelectorAll('.ex1-z button'),function(b){b.addEventListener('click',function(){cur=b.getAttribute('data-z');
 Array.prototype.forEach.call(document.querySelectorAll('.ex1-z button'),function(x){x.classList.toggle('on',x===b)});draw()})});
$('ex1-q').addEventListener('input',function(){var q=this.value.toLowerCase().trim();
 Array.prototype.forEach.call($('ex1-tab').querySelectorAll('tbody tr'),function(tr){tr.style.display=(!q||tr.textContent.toLowerCase().indexOf(q)>=0)?'':'none'})});
draw();})();''')
