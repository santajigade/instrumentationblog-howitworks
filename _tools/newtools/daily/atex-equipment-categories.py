from tools_logic import CSS
import json
# Sources opened 2026-12-17: Phoenix Contact "Explosion protection" (zone, category, EPL table and
# "Very high: safe with two independent faults / High: single independent fault / Normal"),
# HBM S02121 "Explosion protection" (M1 Ma, M2 Mb "until the device is turned off", 1G..3D with rare,
# foreseeable errors, normal operation; marking "II (1) 2G Ex d [ia Ga] IIC T4 Gb"; T classes),
# Beckhoff "Explosion protection" (groups I, II, IIIA fibres, IIIB non conductive, IIIC conductive dust),
# R. STAHL "Technical principles" (categories 1, 2, 3 for all areas except mines susceptible to firedamp; G and D).
# cat, group, atmosphere, EPL, zones, level wording (Phoenix), safety assured (HBM)
C=[('M1','I','Mines (methane, coal dust)','Ma','Mines susceptible to firedamp','Very high','Safe even with rare faults'),
   ('M2','I','Mines (methane, coal dust)','Mb','Mines susceptible to firedamp','High','Safe until the device is switched off'),
   ('1G','II','Gas, vapour, mist','Ga','Zone 0, 1, 2','Very high: safe with two independent faults','Safe even with rare faults'),
   ('2G','II','Gas, vapour, mist','Gb','Zone 1, 2','High: safe with a single independent fault','Safe with foreseeable faults'),
   ('3G','II','Gas, vapour, mist','Gc','Zone 2','Normal: not failsafe','Safe in normal operation'),
   ('1D','II','Combustible dust','Da','Zone 20, 21, 22','Very high: safe with two independent faults','Safe even with rare faults'),
   ('2D','II','Combustible dust','Db','Zone 21, 22','High: safe with a single independent fault','Safe with foreseeable faults'),
   ('3D','II','Combustible dust','Dc','Zone 22','Normal: not failsafe','Safe in normal operation')]
ZT={'M1':'Mines','M2':'Mines','1G':'Zone 0, Zone 1 and Zone 2','2G':'Zone 1 and Zone 2','3G':'Zone 2','1D':'Zone 20, Zone 21 and Zone 22','2D':'Zone 21 and Zone 22','3D':'Zone 22'}
CODES={'M':['db','eb','ia','ib','ma','mb'],
       'G':['da','db','dc','eb','ec','ia','ib','ic','ma','mb','mc','pxb','pyb','pzc','ob','oc','qb'],
       'D':['ia','ib','ic','ma','mb','mc','ta','tb','tc']}
ROWS=''.join(f'<tr data-c="{c}"><td><b>{c}</b></td><td>{g}</td><td>{a}</td><td>{e}</td><td>{z}</td><td>{l}</td><td>{s}</td></tr>' for c,g,a,e,z,l,s in C)
DATA=json.dumps(dict(C={c:dict(g=g,a=a,e=e,z=ZT[c],l=l,s=s) for c,g,a,e,z,l,s in C},K=CODES))
B='https://www.instrumentationblog.in/tools/enclosure-ratings/'
T=dict(sec='enclosure-ratings',slug='atex-equipment-categories',short='Categories M1, M2, 1, 2, 3 with zones, EPL and marking',
 title='ATEX Equipment Categories Chart: 1, 2, 3, M1, M2 With Zones',
 desc='Free ATEX equipment categories chart: pick category 1, 2, 3, M1 or M2 to see its zones, EPL and safety level, then build and check an ATEX marking.',
 h1='ATEX Equipment Categories Chart',
 intro='Pick an ATEX equipment category to see its equipment group, the zones it may be used in, the matching IEC equipment protection level (EPL) and how many faults it must survive. Then build a full marking and the tool checks that the category and the type of protection agree.',
 pills=['M1, M2, 1, 2, 3','G and D','EPL mapping','Marking builder and check'],
 test="document.getElementById('ac-epl').textContent==='Gb' && document.getElementById('ac-zn').textContent==='Zone 1 and Zone 2' && document.getElementById('ac-mark').textContent==='II 2G Ex db IIC T4 Gb' && document.getElementById('ac-chk').textContent==='Consistent'",
 css=CSS+'''
.ibuc .ac-cat{display:flex;gap:8px;flex-wrap:wrap;margin:6px 0 12px}
.ibuc .ac-cat button{min-width:58px;border:2px solid #9fb2d6;border-radius:12px;background:#fff;padding:8px 10px;font:700 15px Consolas,Menlo,monospace;cursor:pointer;color:#13275e}
.ibuc .ac-cat button.on{background:#1e63b8;border-color:#1e63b8;color:#fff}
.ibuc .ac-cat button.dz{border-color:#d8b46a}.ibuc .ac-cat button.dz.on{background:#a8620a;border-color:#a8620a}
.ibuc .ac-cat button.mz{border-color:#9aa5b5}.ibuc .ac-cat button.mz.on{background:#475569;border-color:#475569}
.ibuc #ac-tab tr.on td{background:#fff4e0;font-weight:700}
.ibuc #ac-tab{min-width:760px}
.ibuc .ac-g{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
@media(max-width:640px){.ibuc .ac-g{grid-template-columns:repeat(2,minmax(0,1fr))}}
.ibuc .ac-mk{display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin:10px 0;padding:12px 14px;border:2px solid #13275e;border-radius:12px;background:#fff;font:700 19px Consolas,Menlo,monospace;color:#13275e}
.ibuc .ac-hex{display:inline-flex;align-items:center;justify-content:center;width:44px;height:40px;background:#f2c200;color:#111;clip-path:polygon(25% 0,75% 0,100% 50%,75% 100%,25% 100%,0 50%);font:700 15px Arial,sans-serif;flex:0 0 auto}
.ibuc .ac-ok{color:#14532d}.ibuc .ac-bad{color:#8a1c1c}.ibuc .ac-warn{color:#8a4b06}''',
 tool='''<p class="tl-small" style="margin:0">ATEX equipment category</p>
<div class="ac-cat" id="ac-cat"><button type="button" data-c="M1" class="mz">M1</button><button type="button" data-c="M2" class="mz">M2</button><button type="button" data-c="1G">1G</button><button type="button" data-c="2G" class="on">2G</button><button type="button" data-c="3G">3G</button><button type="button" data-c="1D" class="dz">1D</button><button type="button" data-c="2D" class="dz">2D</button><button type="button" data-c="3D" class="dz">3D</button></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>EPL</span><b id="ac-epl"></b></div><div class="ibuc-o main"><span>May be used in</span><b id="ac-zn"></b></div><div class="ibuc-o"><span>Level of protection</span><b id="ac-lv"></b></div><div class="ibuc-o"><span>Safety is assured</span><b id="ac-sf"></b></div></div>
<h3 style="margin-top:18px">ATEX marking builder</h3>
<div class="ac-g"><div class="ibuc-field"><label for="ac-p">Type of protection</label><select id="ac-p"></select></div>
<div class="ibuc-field"><label for="ac-gg">Gas or dust group</label><select id="ac-gg"></select></div>
<div class="ibuc-field"><label for="ac-t">Temperature</label><select id="ac-t"></select></div></div>
<div class="ac-mk"><span class="ac-hex" aria-label="Ex symbol">Ex</span><span id="ac-mark"></span></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Category and protection check</span><b id="ac-chk"></b></div><div class="ibuc-o"><span>Why</span><b id="ac-why" style="font-size:15px"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="ac-steps"></ol></div>
<h3 style="margin-top:18px">ATEX equipment categories chart</h3>
<div class="ibuc-tw"><table class="ibuc-t" id="ac-tab"><thead><tr><th>Category</th><th>Group</th><th>Atmosphere</th><th>EPL</th><th>Where used</th><th>Level of protection</th><th>Safety is assured</th></tr></thead><tbody>'''+ROWS+'''</tbody></table></div>''',
 how='''<h2>How ATEX Equipment Categories Work</h2>
<p>The ATEX Directive 2014/34/EU sorts equipment for explosive atmospheres into two groups. Group I is for mines susceptible to firedamp (methane and coal dust) and uses categories M1 and M2. Group II is for every other place with an explosive atmosphere and uses categories 1, 2 and 3. A letter G (gas, vapour, mist) or D (dust) follows the category number.</p>
<p>The category says how safe the equipment stays when something goes wrong. That decides the zone where it may be installed, and each category matches one IEC 60079 0 equipment protection level (EPL).</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Category</th><th>EPL</th><th>Zones</th><th>Safety is assured</th></tr></thead><tbody>
<tr><td>M1</td><td>Ma</td><td>mines</td><td>even with rare faults</td></tr>
<tr><td>M2</td><td>Mb</td><td>mines</td><td>until the device is switched off</td></tr>
<tr><td>1G / 1D</td><td>Ga / Da</td><td>0, 1, 2 / 20, 21, 22</td><td>with two independent faults</td></tr>
<tr><td>2G / 2D</td><td>Gb / Db</td><td>1, 2 / 21, 22</td><td>with a single independent fault</td></tr>
<tr><td>3G / 3D</td><td>Gc / Dc</td><td>2 / 22</td><td>in normal operation</td></tr>
</tbody></table></div>
<p>A higher category may always be used in a lower risk zone: a 1G device can go into zone 1 or zone 2, but a 3G device may only go into zone 2.</p>
<div class="ibuc-fbox">Level a &rarr; category 1 (or M1) &rarr; EPL Ga, Da or Ma<br>Level b &rarr; category 2 (or M2) &rarr; EPL Gb, Db or Mb<br>Level c &rarr; category 3 &rarr; EPL Gc or Dc</div>
<h3>Reading an ATEX marking</h3>
<p>A typical marking is "Ex II 2G Ex db IIC T4 Gb", with the first Ex inside a hexagon. II is the equipment group, 2G the category for gas, Ex db the type of protection (flameproof, level b), IIC the gas group (hydrogen and acetylene are IIC), T4 the temperature class (maximum surface 135 °C) and Gb the EPL. Dust equipment shows a dust group (IIIA fibres, IIIB non conductive dust, IIIC conductive dust) and a maximum surface temperature such as T135 °C.</p>
<h3>Worked example</h3>
<p>A transmitter must be installed in zone 1 on a hydrogen line. Zone 1 needs category 2G or better, which is EPL Gb. A flameproof housing Ex db has level b, so it matches category 2. The marking becomes II 2G Ex db IIC T4 Gb and the tool reports "Consistent", which is its default state. If you change the protection to Ex ec, the tool reports that ec only gives EPL Gc, which is category 3G and is not enough for zone 1.</p>
<div class="ibuc-key"><b>Key insight:</b> the letter after the protection code (a, b or c) must reach the category. Ex ic, Ex ec or Ex tc can never carry a category 2 marking on their own, however good the enclosure looks.</div>
<p>To see every protection code allowed in a zone use the <a href="'''+B+'''ex-protection-types-chart/">Ex protection types chart</a>, and to read a complete label use the <a href="'''+B+'''ex-marking-decoder/">Ex marking decoder</a>. North American equivalents are in the <a href="'''+B+'''class-division-decoder/">Class Division decoder</a>.</p>
<p>Data comes from the Phoenix Contact explosion protection guide, the HBM explosion protection brochure, the Beckhoff explosion protection catalogue and R. STAHL technical principles, all based on 2014/34/EU and IEC 60079.</p>''',
 faq=[('What are the ATEX equipment categories?','Group I mining equipment has categories M1 and M2. Group II equipment for all other areas has categories 1, 2 and 3, each followed by G for gas or D for dust.'),
      ('Which ATEX category is needed for zone 1?','Category 2G or 1G. Category 2G equals EPL Gb and stays safe with a single independent fault.'),
      ('What is the difference between ATEX category 1 and category 2?','Category 1 gives a very high level of protection and stays safe with two independent faults, so it may be used in zone 0 or 20. Category 2 gives a high level, safe with one fault, for zone 1 or 21.'),
      ('What does II 3G mean on a nameplate?','Equipment group II (non mining), category 3 for gas atmospheres. It is safe in normal operation and may only be installed in zone 2, matching EPL Gc.'),
      ('What is the difference between M1 and M2?','Both are for mines. M1 (EPL Ma) stays safe even with rare faults, while M2 (EPL Mb) is designed to be switched off when an explosive atmosphere appears.')],
 ymal=('hazardous-area-classification-zone','Hazardous area classification: Zone 0, 1, 2'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},D='''+DATA+''',cat='2G';
var TG=[['T1','450 °C'],['T2','300 °C'],['T3','200 °C'],['T4','135 °C'],['T5','100 °C'],['T6','85 °C']],TD=['T85 °C','T100 °C','T135 °C','T200 °C'];
function atm(){return cat.charAt(0)==='M'?'M':cat.charAt(1)}
function fill(){var a=atm(),p=$('ac-p'),g=$('ac-gg'),t=$('ac-t'),lvl=a==='M'?{M1:'a',M2:'b'}[cat]:{'1':'a','2':'b','3':'c'}[cat.charAt(0)],pick={M:{a:'ia',b:'db'},G:{a:'ia',b:'db',c:'ec'},D:{a:'ia',b:'tb',c:'tc'}}[a][lvl];
 p.innerHTML=D.K[a].map(function(c){return '<option value="'+c+'">Ex '+c+'</option>'}).join('');p.value=pick;
 g.innerHTML=(a==='G'?['IIA','IIB','IIC']:a==='D'?['IIIA','IIIB','IIIC']:['I']).map(function(x){return '<option>'+x+'</option>'}).join('');g.value=a==='G'?'IIC':a==='D'?'IIIC':'I';
 t.innerHTML=a==='G'?TG.map(function(x){return '<option value="'+x[0]+'">'+x[0]+' ('+x[1]+')</option>'}).join(''):a==='D'?TD.map(function(x){return '<option>'+x+'</option>'}).join(''):'<option value="">not marked for group I</option>';
 t.value=a==='G'?'T4':a==='D'?'T135 °C':'';t.disabled=a==='M'}
function draw(){var c=D.C[cat],a=atm(),e=c.e,code=$('ac-p').value,lv=code.slice(-1),need={Ma:'a',Mb:'b',Ga:'a',Gb:'b',Gc:'c',Da:'a',Db:'b',Dc:'c'}[e];
 Array.prototype.forEach.call($('ac-cat').querySelectorAll('button'),function(b){b.classList.toggle('on',b.getAttribute('data-c')===cat)});
 Array.prototype.forEach.call($('ac-tab').querySelectorAll('tbody tr'),function(r){r.className=r.getAttribute('data-c')===cat?'on':''});
 $('ac-epl').textContent=e;$('ac-zn').textContent=c.z;$('ac-lv').textContent=c.l;$('ac-sf').textContent=c.s;
 var grp=c.g==='I'?'I '+cat:'II '+cat,tt=$('ac-t').value,mk=grp+' Ex '+code+' '+$('ac-gg').value+(tt?' '+tt:'')+' '+e;
 $('ac-mark').textContent=mk;
 var rank={a:1,b:2,c:3},cl=e.charAt(0)+lv,res,why,cls;
 if(lv===need){res='Consistent';cls='ac-ok';why='Ex '+code+' has level '+lv+', which gives EPL '+cl+' and matches category '+cat+'.'}
 else if(rank[lv]>rank[need]){res='Not consistent';cls='ac-bad';why='Ex '+code+' only reaches EPL '+cl+', which is below the EPL '+e+' that category '+cat+' needs.'}
 else{res='Check certificate';cls='ac-warn';why='Ex '+code+' alone supports EPL '+cl+', higher than '+e+'. A '+cat+' marking means another part of the equipment limits it to '+e+'.'}
 $('ac-chk').textContent=res;$('ac-chk').className=cls;$('ac-why').textContent=why;
 $('ac-steps').innerHTML=['Category '+cat+' belongs to equipment group '+c.g+' ('+c.a.toLowerCase()+')',
  'Category '+cat+' matches EPL '+e+', so it may be used in: '+c.z,
  'Protection Ex '+code+' ends in level '+lv+', category '+cat+' needs level '+need,
  'Marking built in the order group, category, type of protection, group, temperature, EPL: '+mk,
  'Result: '+res].map(function(x){return '<li>'+x+'</li>'}).join('')}
Array.prototype.forEach.call($('ac-cat').querySelectorAll('button'),function(b){b.addEventListener('click',function(){cat=b.getAttribute('data-c');fill();draw()})});
['ac-p','ac-gg','ac-t'].forEach(function(i){$(i).addEventListener('change',draw)});
fill();draw();})();''')
