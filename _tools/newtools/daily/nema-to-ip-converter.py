from tools_logic import CSS
import json
# NEMA Type -> IP code it meets (NEMA 250 to IEC 60529 comparison as published by Engineering ToolBox), place, protects against
NT=[('1','IP10','Indoor','Falling dirt; protects people from contact with live parts'),
('2','IP11','Indoor','Falling dirt, dripping and light splashing of water'),
('3','IP54','Indoor or outdoor','Falling dirt, windblown dust, rain, sleet and snow; undamaged by external ice'),
('3R','IP14','Indoor or outdoor','Falling dirt, rain, sleet and snow (not windblown dust); undamaged by external ice'),
('3S','IP54','Indoor or outdoor','As Type 3, and external mechanisms stay operable when covered with ice'),
('4','IP56','Indoor or outdoor','Windblown dust, rain, sleet, snow, splashing and hose directed water; undamaged by external ice'),
('4X','IP56','Indoor or outdoor','As Type 4, plus corrosion protection'),
('5','IP52','Indoor','Falling dirt, settling airborne dust, lint, fibers and flyings, dripping and light splashing'),
('6','IP67','Indoor or outdoor','Falling dirt, hose directed water and temporary submersion at a limited depth; undamaged by external ice'),
('6P','IP67','Indoor or outdoor','As Type 6, with prolonged submersion at a limited depth and corrosion protection'),
('12','IP52','Indoor','Falling dirt, circulating dust, lint, fibers and flyings, dripping and light splashing; built without knockouts'),
('12K','IP52','Indoor','As Type 12, but built with knockouts'),
('13','IP54','Indoor','As Type 12, plus spraying, splashing and seepage of oil and non corrosive coolants')]
D1=['No protection','Solid objects over 50 mm (back of hand)','Solid objects over 12.5 mm (finger)','Solid objects over 2.5 mm (tool)','Solid objects over 1.0 mm (wire)','Dust protected','Dust tight']
D2=['No protection','Vertically dripping water','Dripping water, enclosure tilted 15 degrees','Spraying water','Splashing water','Water jets','Powerful water jets','Temporary immersion','Continuous immersion']
ROWS=''.join(f'<tr data-t="{t}"><td><b>Type {t}</b></td><td><b>{ip}</b></td><td>{pl}</td><td>{d}</td></tr>' for t,ip,pl,d in NT)
OPTS=''.join(f'<option value="{t}"{" selected" if t=="4X" else ""}>NEMA Type {t}</option>' for t,ip,pl,d in NT)
DATA=json.dumps(dict(N={t:[ip,pl,d] for t,ip,pl,d in NT},D1=D1,D2=D2))

T=dict(sec='enclosure-ratings',slug='nema-to-ip-converter',short='NEMA 250 Type to IP code, One way rule',
 title='NEMA to IP Converter: NEMA 250 Type to IEC 60529 IP Code',
 desc='Free NEMA to IP converter: pick a NEMA 250 enclosure type and see the IEC 60529 IP code it meets, what it protects against and if it meets your required IP.',
 h1='NEMA to IP Converter',
 intro='Pick a NEMA enclosure Type to see the IP code it meets under IEC 60529, what each digit means and what the NEMA rating covers that IP does not. Enter the IP code your specification asks for to check whether the NEMA rating alone proves it.',
 pills=['13 NEMA Types','IP digit meanings','Required IP check','One way rule explained'],
 test="document.getElementById('nm-ip').textContent==='IP56' && document.getElementById('nm-chk').textContent.indexOf('Not proven')===0 && document.querySelector('#nm-tab tr.pk td').textContent==='Type 4X'",
 css=CSS+'''
.ibuc .nm-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:12px}
.ibuc .nm-ok{color:#14532d !important}.ibuc .nm-no{color:#8a1c1c !important}.ibuc .nm-w{color:#7c4a03 !important}
.ibuc #nm-tab tr.pk td{background:#d2efdc;font-weight:700}
.ibuc #nm-tab td:first-child,.ibuc #nm-tab td:nth-child(2){white-space:nowrap}''',
 tool='''<div class="nm-g"><div class="ibuc-field"><label for="nm-t">NEMA enclosure Type</label><select id="nm-t">'''+OPTS+'''</select></div>
<div class="ibuc-field"><label for="nm-r">Required IP code (optional)</label><input type="text" id="nm-r" value="IP65" maxlength="5" autocomplete="off" placeholder="for example IP65"></div></div>
<div class="tl-ex">Examples: <button type="button" data-t="4X" data-r="IP65">4X vs IP65</button><button type="button" data-t="4" data-r="IP55">4 vs IP55</button><button type="button" data-t="12" data-r="IP54">12 vs IP54</button><button type="button" data-t="6P" data-r="IP66">6P vs IP66</button><button type="button" data-t="3R" data-r="IP34">3R vs IP34</button></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Meets IP code</span><b id="nm-ip"></b></div><div class="ibuc-o"><span>Location</span><b id="nm-pl"></b></div><div class="ibuc-o"><span>Against required IP</span><b id="nm-chk"></b></div></div>
<p class="tl-small" id="nm-desc"></p>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="nm-steps"></ol></div>
<div class="ibuc-tw"><table class="ibuc-t" id="nm-tab"><thead><tr><th>NEMA Type</th><th>Meets IP</th><th>Location</th><th>Protects against</th></tr></thead><tbody>'''+ROWS+'''</tbody></table></div>''',
 how='''<h2>How NEMA Types Relate to IP Codes</h2>
<p>NEMA 250 enclosure Types are used in North America, while IEC 60529 IP codes are used almost everywhere else. Both describe protection against solid objects and water, but NEMA also tests things that IEC 60529 does not cover at all: corrosion, external icing, oil and coolant, and construction details such as gaskets and hinges.</p>
<p>Because the NEMA tests are wider, a NEMA Type rated enclosure meets or exceeds the IP code shown in the table. The reverse is not true. NEMA states that its comparison table cannot be used to convert IP codes into NEMA Types, and the NEC (110.28) says IP ratings are not a substitute for enclosure Type ratings.</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>NEMA Type</th><th>IP code it meets</th><th>What IP does not cover</th></tr></thead><tbody>
<tr><td>1, 2</td><td>IP10, IP11</td><td>NEMA construction tests</td></tr>
<tr><td>3, 3S, 13</td><td>IP54</td><td>ice (3, 3S), oil and coolant (13)</td></tr>
<tr><td>4, 4X</td><td>IP56</td><td>ice, corrosion (4X)</td></tr>
<tr><td>5, 12, 12K</td><td>IP52</td><td>oil and coolant seepage (12, 12K)</td></tr>
<tr><td>6, 6P</td><td>IP67</td><td>ice, hose directed water, corrosion (6P)</td></tr>
</tbody></table></div>
<div class="ibuc-fbox">NEMA Type meets IP code: allowed (one way)<br>IP code to NEMA Type: not allowed<br>Required IP met when: first digit &ge; required first digit and second digit &ge; required second digit (with the immersion rule below)</div>
<h3>Worked example</h3>
<p>A specification asks for IP65 and the vendor offers a NEMA 4X stainless box. The table gives Type 4X as IP56. The first digit 5 (dust protected) is lower than 6 (dust tight), so the NEMA 4X rating alone does not prove IP65, even though the water digit 6 is better than 5. Ask the vendor for an IP66 test report or marking, which many 4X enclosures carry. This is the default result in the tool above.</p>
<h3>The immersion rule</h3>
<p>In IEC 60529 a second digit of 7 or 8 (immersion) does not automatically cover jets (5 or 6). An enclosure that is tested for both is dual marked, for example IP66/IP67. NEMA Type 6 and 6P include a hose test, but the IP code from the comparison is IP67, so the tool flags a jet requirement on these Types as one to check.</p>
<div class="ibuc-key"><b>Key insight:</b> many manufacturer charts list Type 4 and 4X as IP66 and Type 6P as IP68. Those values come from extra IEC testing of a specific product, not from the NEMA Type itself. Use the conservative value unless the datasheet shows the IP test.</div>
<p>To decode each IP digit in detail, use the <a href="https://www.instrumentationblog.in/tools/enclosure-ratings/ip-rating-decoder/">IP rating decoder</a>. For the full description of each Type see <a href="https://www.instrumentationblog.in/tools/enclosure-ratings/nema-enclosure-types/">NEMA enclosure types</a>, and for impact ratings the <a href="https://www.instrumentationblog.in/tools/enclosure-ratings/ik-rating-decoder/">IK rating decoder</a>.</p>''',
 faq=[('What IP rating is NEMA 4X equivalent to?','NEMA 4X meets at least IP56 under the NEMA 250 to IEC 60529 comparison. Many 4X enclosures are also tested and marked IP66, but that needs the IEC test.'),
      ('Can an IP rating be converted to a NEMA Type?','No. NEMA Types include tests for corrosion, ice, oil and construction that IEC 60529 does not have, so an IP code can never prove a NEMA Type.'),
      ('What is the IP equivalent of NEMA 12?','NEMA 12 and 12K meet IP52: dust protected and protected against dripping water with the enclosure tilted 15 degrees.'),
      ('Is NEMA 6P the same as IP68?','Not by itself. The comparison gives NEMA 6P as IP67. Some products are also tested to IP68, and the depth and time for IP68 are set by the manufacturer.'),
      ('What IP rating is NEMA 3R?','NEMA 3R meets IP14. It keeps out rain and snow but has no windblown dust test, so its first digit is low.')],
 ymal=('ip-rating-explained','IP Rating Explained: 4 Essential Codes Decoded'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},D='''+DATA+r''';
function run(){var t=$('nm-t').value,n=D.N[t],ip=n[0],a=+ip[2],b=+ip[3],st=[],r=$('nm-r').value.toUpperCase().replace(/\s/g,''),m=/^(?:IP)?([0-6X])([0-8X])$/.exec(r);
 $('nm-ip').textContent=ip;$('nm-pl').textContent=n[1];$('nm-desc').textContent='Type '+t+' protects against: '+n[2]+'.';
 st.push('NEMA Type '+t+' is found in the NEMA 250 to IEC 60529 comparison: it meets '+ip);
 st.push('First digit '+a+': '+D.D1[a]);st.push('Second digit '+b+': '+D.D2[b]);
 var c=$('nm-chk');c.className='';
 if(!r){c.textContent='No required IP entered'}
 else if(!m){c.textContent='Enter an IP code such as IP65';c.className='nm-w'}
 else{var ra=m[1]==='X'?-1:+m[1],rb=m[2]==='X'?-1:+m[2],ok1=a>=ra,ok2,w=false;
  if(rb<0)ok2=true;else if(rb<=6){if(b>=7){ok2=false;w=true}else ok2=b>=rb}else ok2=b>=rb;
  st.push('Required IP'+m[1]+m[2]+': solids '+(ra<0?'not specified':a+' against '+ra+(ok1?' (met)':' (not met)'))+', water '+(rb<0?'not specified':b+' against '+rb+(ok2?' (met)':(w?' (immersion digit does not cover jets)':' (not met)'))));
  if(ok1&&ok2){c.textContent='Meets IP'+m[1]+m[2];c.className='nm-ok'}
  else if(ok1&&w){c.textContent='Check: ask for a dual marking such as IP'+m[1]+m[2]+'/'+ip.slice(2);c.className='nm-w'}
  else{c.textContent='Not proven by the NEMA Type alone';c.className='nm-no'}}
 st.push('The comparison works one way only: a NEMA Type meets an IP code, an IP code never proves a NEMA Type');
 $('nm-steps').innerHTML=st.map(function(x){return '<li>'+x+'</li>'}).join('');
 Array.prototype.forEach.call(document.querySelectorAll('#nm-tab tbody tr'),function(tr){tr.className=tr.getAttribute('data-t')===t?'pk':''})}
$('nm-t').addEventListener('change',run);$('nm-r').addEventListener('input',run);
Array.prototype.forEach.call(document.querySelectorAll('.tl-ex button[data-t]'),function(x){x.addEventListener('click',function(){$('nm-t').value=x.getAttribute('data-t');$('nm-r').value=x.getAttribute('data-r');run()})});
run();})();''')
