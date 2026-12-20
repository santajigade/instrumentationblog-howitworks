from tools_logic import CSS
import json
# Sources opened 2026-12-20:
# UNS, EN number, EN/DIN name, JIS: TWI FAQ equivalent stainless steels, titanium.com stainless cross reference, PMPA CC 107,
#   AZoM article 2874 Table 1, SAKY Steel ASTM EN DIN JIS conversion list. Only cross checked values are used.
# Composition limits (wt %): ASTM A240/A240M 16 and 18 Table 1 (identical for these rows). Single values are maxima.
# EN names are shown with spaces instead of hyphens (house style), e.g. X5CrNi18 10.
G=[# AISI, UNS, EN no, EN name, JIS, family, C, Cr, Ni, Mo, other
 ('301','S30100','1.4310','X10CrNi18 8','SUS301','Austenitic','0.15','16.0 to 18.0','6.0 to 8.0','','N 0.10 max'),
 ('304','S30400','1.4301','X5CrNi18 10','SUS304','Austenitic','0.07','17.5 to 19.5','8.0 to 10.5','','N 0.10 max'),
 ('304L','S30403','1.4307 / 1.4306','X2CrNi18 9 / X2CrNi19 11','SUS304L','Austenitic','0.030','17.5 to 19.5','8.0 to 12.0','','N 0.10 max'),
 ('310S','S31008','1.4845','X8CrNi25 21','SUS310S','Austenitic','0.08','24.0 to 26.0','19.0 to 22.0','',''),
 ('316','S31600','1.4401','X5CrNiMo17 12 2','SUS316','Austenitic','0.08','16.0 to 18.0','10.0 to 14.0','2.00 to 3.00','N 0.10 max'),
 ('316L','S31603','1.4404','X2CrNiMo17 12 2','SUS316L','Austenitic','0.030','16.0 to 18.0','10.0 to 14.0','2.00 to 3.00','N 0.10 max'),
 ('316Ti','S31635','1.4571','X6CrNiMoTi17 12 2','not listed','Austenitic','0.08','16.0 to 18.0','10.0 to 14.0','2.00 to 3.00','Ti 5 x (C + N) min, 0.70 max'),
 ('321','S32100','1.4541','X6CrNiTi18 10','SUS321','Austenitic','0.08','17.0 to 19.0','9.0 to 12.0','','Ti 5 x (C + N) min, 0.70 max'),
 ('347','S34700','1.4550','X6CrNiNb18 10','SUS347','Austenitic','0.08','17.0 to 19.0','9.0 to 13.0','','Nb 10 x C min, 1.00 max'),
 ('904L','N08904','1.4539','X1NiCrMoCu25 20 5','SUS890L','Super austenitic','0.020','19.0 to 23.0','23.0 to 28.0','4.00 to 5.00','Cu 1.00 to 2.00, N 0.10 max'),
 ('2205','S32205 / S31803','1.4462','X2CrNiMoN22 5 3','SUS329J3L','Duplex','0.030','22.0 to 23.0','4.5 to 6.5','3.0 to 3.5','N 0.14 to 0.20 (S32205)'),
 ('410','S41000','1.4006','X12Cr13','SUS410','Martensitic','0.08 to 0.15','11.5 to 13.5','0.75','',''),
 ('420','S42000','1.4021','X20Cr13','SUS420J1','Martensitic','0.15 min','12.0 to 14.0','0.75','0.50',''),
 ('430','S43000','1.4016','X6Cr17','SUS430','Ferritic','0.12','16.0 to 18.0','0.75','','')]
COLS=['a','u','en','n','j','fam','c','cr','ni','mo','o']
ROWS=[dict(zip(COLS,g)) for g in G]
def norm(s): return ''.join(ch for ch in s.lower() if ch.isalnum() or ch=='.')
def find(q):
    q=norm(q)
    if not q: return None
    for r in ROWS:  # exact match on any designation
        for k in ('a','u','en','n','j'):
            for part in r[k].split(' / '):
                if norm(part)==q or norm(part)==q.replace('aisi','').replace('sus','') or ('sus'+q)==norm(part): return r
    for r in ROWS:
        if any(q in norm(r[k]) for k in ('a','u','en','n','j')): return r
    return None
# correctness gate: lookups and cross checks against the sources above
assert find('1.4404')['a']=='316L' and find('SUS316L')['a']=='316L' and find('S31603')['a']=='316L'
assert find('1.4301')['a']=='304' and find('X5CrNiMo17-12-2')['a']=='316' and find('1.4462')['a']=='2205' and find('S31803')['a']=='2205'
assert find('304')['a']=='304' and find('1.4306')['a']=='304L' and find('SUS890L')['a']=='904L'
r=find('1.4404'); assert (r['c'],r['cr'],r['ni'],r['mo'])==('0.030','16.0 to 18.0','10.0 to 14.0','2.00 to 3.00')
assert len({r['a'] for r in ROWS})==len(ROWS)
D=json.dumps(ROWS)
ROWH=''.join(f'<tr data-a="{r["a"]}"><td>{r["a"]}</td><td>{r["u"]}</td><td>{r["en"]}</td><td>{r["n"]}</td><td>{r["j"]}</td><td>{r["fam"]}</td><td>{r["c"]}</td><td>{r["cr"]}</td><td>{r["ni"]}</td><td>{r["mo"] or "&middot;"}</td></tr>' for r in ROWS)

T=dict(sec='mechanical-charts',slug='stainless-steel-grades-chart',short='AISI, UNS, EN, DIN and JIS with composition',
 title='Stainless Steel Grades Equivalent Chart: AISI, EN, DIN, JIS',
 desc='Free stainless steel grades equivalent chart: type any AISI, UNS, EN number, DIN name or JIS grade to get its equivalents and ASTM A240 composition.',
 h1='Stainless Steel Grades Equivalent Chart',
 intro='Type any stainless steel designation, such as 316L, 1.4404, X2CrNiMo17 12 2, S31603 or SUS316L. The tool finds the grade, shows its AISI, UNS, EN, DIN and JIS equivalents, the family and the carbon, chromium, nickel and molybdenum limits from ASTM A240.',
 pills=['14 common grades','AISI, UNS, EN, DIN, JIS','ASTM A240 composition','Search any designation'],
 test="document.getElementById('ss-a').textContent==='316L' && document.getElementById('ss-u').textContent==='S31603' && document.getElementById('ss-j').textContent==='SUS316L' && document.getElementById('ss-c').textContent==='0.030 % max' && document.querySelector('#ss-tab tr.pk td').textContent==='316L'",
 css=CSS+'''
.ibuc .ss-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:12px}
.ibuc #ss-tab tr.pk td{background:#fff4e0;font-weight:700}
.ibuc #ss-tab td,.ibuc #ss-tab th{white-space:nowrap}
.ibuc #ss-tab tr{cursor:pointer}''',
 tool=f'''<div class="ss-g"><div class="ibuc-field"><label for="ss-q">Any designation (AISI, UNS, EN, DIN or JIS)</label><input type="text" id="ss-q" value="1.4404" autocomplete="off"></div></div>
<div class="tl-ex">Examples: <button type="button">1.4404</button><button type="button">304</button><button type="button">SUS316</button><button type="button">X6CrNiTi18 10</button><button type="button">S32205</button><button type="button">1.4016</button></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>AISI / ASTM grade</span><b id="ss-a"></b></div><div class="ibuc-o"><span>UNS</span><b id="ss-u"></b></div><div class="ibuc-o main"><span>EN number</span><b id="ss-en"></b></div><div class="ibuc-o"><span>EN / DIN name</span><b id="ss-n"></b></div><div class="ibuc-o"><span>JIS</span><b id="ss-j"></b></div><div class="ibuc-o"><span>Family</span><b id="ss-f"></b></div><div class="ibuc-o"><span>Carbon</span><b id="ss-c"></b></div><div class="ibuc-o"><span>Chromium</span><b id="ss-cr"></b></div><div class="ibuc-o"><span>Nickel</span><b id="ss-ni"></b></div><div class="ibuc-o"><span>Molybdenum</span><b id="ss-mo"></b></div><div class="ibuc-o"><span>Other limits</span><b id="ss-o"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="ss-steps"></ol></div>
<div class="ibuc-field"><label for="ss-f2">Filter the chart</label><input type="text" id="ss-f2" placeholder="for example duplex or 1.45" autocomplete="off"></div>
<div class="ibuc-tw"><table class="ibuc-t" id="ss-tab"><thead><tr><th>AISI</th><th>UNS</th><th>EN no.</th><th>EN / DIN name</th><th>JIS</th><th>Family</th><th>C %</th><th>Cr %</th><th>Ni %</th><th>Mo %</th></tr></thead><tbody>{ROWH}</tbody></table></div>
<p class="tl-small">Click a row to load it. Composition from ASTM A240 Table 1, weight %; a single value is a maximum unless marked min. Equivalents are close, not identical: limits in EN 10088 and JIS G4304 differ slightly.</p>''',
 how='''<h2>How Stainless Steel Grade Equivalents Work</h2>
<p>The same stainless steel has a different name in every standard. In the US it is an AISI grade with a UNS number (304, S30400). In Europe EN 10088 gives it a material number and a chemical name (1.4301, X5CrNi18 10), which replaced the old German DIN Werkstoff numbers with the same digits. In Japan JIS adds SUS in front (SUS304). On a datasheet, a valve body or a transmitter wetted parts list you may meet any of them.</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>System</th><th>Example</th><th>How to read it</th></tr></thead><tbody>
<tr><td>AISI / ASTM</td><td>316L</td><td>L means low carbon, 0.030 % max</td></tr>
<tr><td>UNS</td><td>S31603</td><td>S for stainless, AISI number, last digits for the variant</td></tr>
<tr><td>EN number</td><td>1.4404</td><td>1. means steel, the four digits identify the grade</td></tr>
<tr><td>EN name</td><td>X2CrNiMo17 12 2</td><td>X high alloy, 0.02 % C, 17 % Cr, 12 % Ni, 2 % Mo</td></tr>
<tr><td>JIS</td><td>SUS316L</td><td>SUS = steel use stainless</td></tr>
</tbody></table></div>
<div class="ibuc-fbox">EN name: X + (carbon &times; 100) + alloy symbols + nominal % of each alloy<br>X5CrNi18 10 = 0.05 % C, 18 % Cr, 10 % Ni</div>
<h3>Worked example</h3>
<p>A transmitter datasheet lists wetted parts in 1.4404. Searching 1.4404 gives AISI 316L, UNS S31603, EN name X2CrNiMo17 12 2 and JIS SUS316L, an austenitic grade. ASTM A240 limits it to 0.030 % carbon max, 16.0 to 18.0 % chromium, 10.0 to 14.0 % nickel and 2.00 to 3.00 % molybdenum. The molybdenum is what gives 316L its better pitting resistance than 304 in chloride service.</p>
<div class="ibuc-key"><b>Key insight:</b> 304L has two EN equivalents, 1.4307 and 1.4306. Sources disagree on which is the closer match: 1.4306 has a little more nickel. Check the certificate against the specification that is actually called up, not just the grade name.</div>
<h3>Choosing between grades</h3>
<p>Austenitic grades (300 series) are non magnetic when annealed, weld well and resist corrosion; the L grades avoid sensitisation after welding, and 321 and 347 are stabilised with titanium or niobium for high temperature. Duplex 2205 has higher strength and better chloride stress corrosion resistance than the 300 series. Ferritic 430 and martensitic 410 and 420 are magnetic and cheaper; 420 can be hardened for valve trim and shafts.</p>
<p>When stainless meets other metals check the <a href="https://www.instrumentationblog.in/tools/mechanical-charts/galvanic-corrosion-chart/">galvanic corrosion chart</a>. For hardened grades use the <a href="https://www.instrumentationblog.in/tools/mechanical-charts/hardness-conversion-chart/">hardness conversion chart</a>, and for stainless fasteners the <a href="https://www.instrumentationblog.in/tools/mechanical-charts/bolt-torque-chart/">bolt torque chart</a>.</p>''',
 faq=[('What is the EN equivalent of 316L?','1.4404, with the EN name X2CrNiMo17 12 2. The UNS number is S31603 and the JIS grade is SUS316L.'),
      ('What is 1.4301 stainless steel?','1.4301 is the EN number for AISI 304 (UNS S30400, JIS SUS304, X5CrNi18 10), the most common austenitic stainless steel.'),
      ('Is SUS304 the same as 304?','Yes, SUS304 is the Japanese JIS name for 304. The composition limits are very close but not word for word identical, so check the standard on the certificate.'),
      ('What is the difference between 316 and 316L?','316L has a lower carbon limit (0.030 % max against 0.08 %) which avoids carbide precipitation when welding. Chromium, nickel and molybdenum limits are the same.'),
      ('What is 1.4462?','1.4462 is duplex 2205, UNS S32205 or S31803, about 22 % Cr, 5 % Ni and 3 % Mo with nitrogen.')],
 ymal=('thermowell-guide','Thermowell material selection guide'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},D='''+D+''',K=['a','u','en','n','j'];
function norm(s){return String(s).toLowerCase().replace(/[^a-z0-9.]/g,'')}
function find(q){q=norm(q);if(!q)return null;var i,k,p,parts;
 for(i=0;i<D.length;i++)for(k=0;k<K.length;k++){parts=D[i][K[k]].split(' / ');for(p=0;p<parts.length;p++){var n=norm(parts[p]);if(n===q||n===q.replace('aisi','').replace('sus','')||n==='sus'+q)return [D[i],K[k],parts[p]]}}
 for(i=0;i<D.length;i++)for(k=0;k<K.length;k++)if(norm(D[i][K[k]]).indexOf(q)>=0)return [D[i],K[k],D[i][K[k]]];return null}
var NM={a:'AISI grade',u:'UNS number',en:'EN number',n:'EN / DIN name',j:'JIS grade'};
function pc(x){if(!x)return 'none specified';if(/ (min|max)$/.test(x))return x.replace(/ (min|max)$/,' % $1');return /to/.test(x)?x+' %':x+' % max'}
function run(){var v=$('ss-q').value,res=find(v),ids=['ss-a','ss-u','ss-en','ss-n','ss-j','ss-f','ss-c','ss-cr','ss-ni','ss-mo','ss-o'];
 Array.prototype.forEach.call(document.querySelectorAll('#ss-tab tbody tr'),function(t){t.classList.remove('pk')});
 if(!res){ids.forEach(function(i){$(i).textContent='?'});$('ss-a').textContent='not found';$('ss-steps').innerHTML='<li>No grade in this chart matches "'+v.replace(/</g,'')+'". Try the AISI number, the EN number such as 1.4301, or the JIS name such as SUS304.</li>';return}
 var r=res[0];$('ss-a').textContent=r.a;$('ss-u').textContent=r.u;$('ss-en').textContent=r.en;$('ss-n').textContent=r.n;$('ss-j').textContent=r.j;$('ss-f').textContent=r.fam;
 $('ss-c').textContent=pc(r.c);$('ss-cr').textContent=pc(r.cr);$('ss-ni').textContent=pc(r.ni);$('ss-mo').textContent=r.mo?pc(r.mo):'none specified';$('ss-o').textContent=r.o||'none';
 var st=['"'+v.replace(/</g,'')+'" matches the '+NM[res[1]]+' '+res[2]+', which is AISI '+r.a,
  'Equivalents: UNS '+r.u+', EN '+r.en+' ('+r.n+'), JIS '+r.j,
  'Family: '+r.fam,
  'ASTM A240 limits: C '+pc(r.c)+', Cr '+pc(r.cr)+', Ni '+pc(r.ni)+(r.mo?', Mo '+pc(r.mo):'')+(r.o?', '+r.o:'')];
 if(r.en.indexOf(' / ')>0)st.push('Two EN numbers are in use for this grade; check which one the specification calls up');
 $('ss-steps').innerHTML=st.map(function(x){return '<li>'+x+'</li>'}).join('');
 var t=document.querySelector('#ss-tab tr[data-a="'+r.a+'"]');if(t)t.classList.add('pk')}
$('ss-q').addEventListener('input',run);
Array.prototype.forEach.call(document.querySelectorAll('#tl-app .tl-ex button'),function(b){b.addEventListener('click',function(){$('ss-q').value=b.textContent;run()})});
Array.prototype.forEach.call(document.querySelectorAll('#ss-tab tbody tr'),function(t){t.addEventListener('click',function(){$('ss-q').value=t.getAttribute('data-a');run()})});
$('ss-f2').addEventListener('input',function(){var q=this.value.trim().toLowerCase();Array.prototype.forEach.call(document.querySelectorAll('#ss-tab tbody tr'),function(t){t.style.display=(!q||t.textContent.toLowerCase().indexOf(q)>=0)?'':'none'})});
run();})();''')
