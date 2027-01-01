from tools_logic import CSS
import json
# Temperature classes and ignition ranges: Draeger "Explosion protection" guide (Att1BBD.tmp.pdf), per IEC 60079.
TC=[('T1',450),('T2',300),('T3',200),('T4',135),('T5',100),('T6',85)]
# Autoignition temperatures in °C: Draeger guide, "Safety characteristics of gases and vapours (extract) acc. to
# IEC 60079-20-1:2010" plus its example list of gases per temperature class.
G=[('Acetaldehyde',155),('Acetone',539),('Acetylene',305),('Acrolein',217),('Acrylonitrile',480),('Ammonia',630),
('Benzene',498),('1,3 Butadiene',420),('i Butane',460),('n Butane',372),('n Butanol',343),('n Butene',345),
('n Butyl acetate',390),('n Butyl acrylate',268),('Carbon disulphide',90),('Chlorobenzene',593),('Cyclohexane',244),
('Cyclopentane',320),('Diethyl ether',175),('Dimethyl ether',240),('1,4 Dioxane',375),('Epichlorohydrin',385),
('Ethanol',400),('Ethyl acetate',470),('Ethyl benzene',431),('Ethylene (ethene)',440),('Ethylene oxide',429),
('Ethyl glycol',235),('n Heptane',204),('n Hexane',225),('Hydrogen',560),('Hydrogen cyanide',538),('Hydrogen sulphide',260),
('Kerosene',210),('Methane',600),('Methanol',440),('Methyl chloride',625),('Methyl ethyl ketone',404),
('Methyl methacrylate',430),('n Nonane',205),('n Octane',206),('n Pentane',243),('Propane',450),('i Propanol',399),
('Propene',455),('Propionaldehyde',188),('Propylene oxide',430),('Styrene',490),('Tetrahydrofuran',230),('Toluene',530),
('Triethylamine',215),('Trimethylamine',190),('Vinyl chloride',415),('o Xylene',470)]
def req(ait):
    for c,t in TC:
        if t<ait: return c
    return None
# correctness gate: classes from the Draeger ignition ranges
assert req(450)=='T2' and req(451)=='T1' and req(300)=='T3' and req(175)=='T4' and req(90)=='T6' and req(85) is None
exp={'Hydrogen':'T1','Propane':'T2','Acetylene':'T2','n Hexane':'T3','Diethyl ether':'T4','Acetaldehyde':'T4','Carbon disulphide':'T6','Methane':'T1','Kerosene':'T3'}
for n,a in G:
    if n in exp: assert req(a)==exp[n],(n,a)
assert len(G)==len(set(n for n,a in G))
ROWS=''.join(f'<tr data-a="{a}"><td>{n}</td><td>{a}</td><td><b>{req(a)}</b></td></tr>' for n,a in sorted(G))
OPTS=''.join(f'<option value="{a}"{" selected" if n=="Propane" else ""}>{n} ({a} °C)</option>' for n,a in sorted(G))
TROWS=''.join(f'<tr id="tc-r{c}"><td><b>{c}</b></td><td>{t}</td><td>{("above "+str(t)) if i==0 else ("above "+str(t)+" up to "+str(TC[i-1][1]))}</td></tr>' for i,(c,t) in enumerate(TC))
DATA=json.dumps(TC)
B='https://www.instrumentationblog.in/tools/enclosure-ratings/'
T=dict(sec='enclosure-ratings',slug='temperature-class-chart',short='T1 to T6 surface limits with 54 gases and a T class finder',
 title='Temperature Class Chart: Ex T1 to T6 and Gas Ignition Temperature',
 desc='Free Ex temperature class chart (T1 to T6) to IEC 60079: pick a gas or enter its autoignition temperature to find the T class your equipment needs.',
 h1='Ex Temperature Class Chart (T1 to T6)',
 intro='Pick a gas or vapour, or type its autoignition temperature. The tool finds the temperature class your Ex equipment needs, the maximum surface temperature that class allows and every class that is also safe. The searchable chart below lists 54 gases with their ignition temperature and class.',
 pills=['IEC 60079 T1 to T6','54 gases and vapours','IEC 60079 20 1 ignition data','Searchable chart'],
 test="document.getElementById('tc-cls').textContent==='T2' && document.getElementById('tc-max').textContent==='300 °C' && document.getElementById('tc-ok').textContent==='T2, T3, T4, T5, T6' && document.querySelector('#tc-tt tr.tc-pk td').textContent==='T2'",
 css=CSS+'''
.ibuc .tc-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:12px}
.ibuc #tc-tt tr.tc-pk td{background:#d2efdc;font-weight:700}
.ibuc #tc-tt tr.tc-no td{color:#8a94a6}
.ibuc #tc-gt tr.tc-pk td{background:#d2efdc;font-weight:700}
.ibuc .tc-sc{max-height:420px;overflow:auto}
.ibuc .tc-sc thead th{position:sticky;top:0;z-index:1}
.ibuc #tc-gt td,.ibuc #tc-tt td{white-space:nowrap}''',
 tool='''<div class="tl-ex">Examples: <button type="button" data-a="450">Propane</button><button type="button" data-a="560">Hydrogen</button><button type="button" data-a="175">Diethyl ether</button><button type="button" data-a="90">Carbon disulphide</button></div>
<div class="tc-g"><div class="ibuc-field"><label for="tc-gas">Gas or vapour</label><select id="tc-gas"><option value="">Other (type the temperature)</option>'''+OPTS+'''</select></div>
<div class="ibuc-field"><label for="tc-ait">Autoignition temperature (°C)</label><input type="number" id="tc-ait" value="450" step="any"></div></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Temperature class needed</span><b id="tc-cls"></b></div><div class="ibuc-o main"><span>Max surface temperature</span><b id="tc-max"></b></div><div class="ibuc-o"><span>Classes also suitable</span><b id="tc-ok"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="tc-steps"></ol></div>
<h3 style="margin-top:18px">Temperature classes (IEC 60079)</h3>
<div class="ibuc-tw"><table class="ibuc-t" id="tc-tt"><thead><tr><th>Class</th><th>Max surface temperature (°C)</th><th>For gases igniting at (°C)</th></tr></thead><tbody>'''+TROWS+'''</tbody></table></div>
<h3 style="margin-top:18px">Gas ignition temperatures and T class</h3>
<div class="ibuc-field"><label for="tc-q">Search gases</label><input type="text" id="tc-q" placeholder="for example butane, T4, hydrogen" autocomplete="off"></div>
<div class="ibuc-tw tc-sc"><table class="ibuc-t" id="tc-gt"><thead><tr><th>Gas or vapour</th><th>Autoignition (°C)</th><th>T class</th></tr></thead><tbody>'''+ROWS+'''</tbody></table></div>
<p class="tl-small">Ignition temperatures from the Dräger explosion protection guide, extract of IEC 60079 20 1. Surface temperature limits hold within the rated ambient range on the marking. Always check the current data sheet of the substance.</p>''',
 how='''<h2>How the Ex Temperature Class Is Chosen</h2>
<p>Every flammable gas or vapour has an autoignition temperature: the lowest temperature of a hot surface that can ignite it without a spark. Ex equipment in a hazardous area must never get hotter than that. The temperature class on the Ex marking tells you the highest surface temperature the equipment can reach, at its rated ambient temperature, anywhere a gas can touch it.</p>
<p>IEC 60079 defines six classes. T1 allows the hottest surfaces and T6 the coolest, so a T6 device is also fine wherever T1 to T5 is asked for. As the Dräger guide puts it, T6 equipment covers any gas or vapour.</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Class</th><th>Max surface (°C)</th><th>Example gases</th></tr></thead><tbody>
<tr><td>T1</td><td>450</td><td>hydrogen, methane, ammonia, acetone</td></tr>
<tr><td>T2</td><td>300</td><td>propane, acetylene, ethylene, ethanol</td></tr>
<tr><td>T3</td><td>200</td><td>n hexane, kerosene, hydrogen sulphide</td></tr>
<tr><td>T4</td><td>135</td><td>diethyl ether, acetaldehyde</td></tr>
<tr><td>T5</td><td>100</td><td>no common gas listed by Dräger</td></tr>
<tr><td>T6</td><td>85</td><td>carbon disulphide</td></tr>
</tbody></table></div>
<p>The rule is simple: the maximum surface temperature of the class must be lower than the autoignition temperature of every gas that can be present. The tool finds the first class, starting from T1, whose limit is below the ignition temperature.</p>
<div class="ibuc-fbox">Class needed = first of T1, T2, ... T6 with T max &lt; autoignition temperature<br>T max: T1 450, T2 300, T3 200, T4 135, T5 100, T6 85 °C</div>
<h3>Worked example</h3>
<p>A transmitter will sit on a propane line. Propane ignites at 450 °C. T1 allows 450 °C, which is not below 450 °C, so T1 is not enough. T2 allows 300 °C, which is below 450 °C, so the equipment needs T2 or better: T2, T3, T4, T5 or T6. This is the default result of the tool. For diethyl ether at 175 °C the same test gives T4, and for carbon disulphide at 90 °C only T6 will do.</p>
<div class="ibuc-key"><b>Key insight:</b> temperature class and gas group are two separate checks. Hydrogen is in group IIC but ignites at 560 °C, so it only needs T1. Carbon disulphide needs T6. Where several gases may be present, design for the lowest ignition temperature and the highest gas group.</div>
<h3>Ambient temperature and dust</h3>
<p>The class on the marking is valid only within the equipment rated ambient range, shown on the marking or data sheet. A hotter ambient or process heat conducted into the housing can push the surface above the class limit. Dust equipment does not use T classes: it is marked with a maximum surface temperature such as T85 °C, which is compared with the ignition temperature of the dust cloud and layer.</p>
<p>To read the rest of an Ex label, use the <a href="'''+B+'''ex-marking-decoder/">Ex marking decoder</a>. The <a href="'''+B+'''ex-protection-types-chart/">Ex protection types chart</a> shows which protection codes suit each zone, and the <a href="'''+B+'''hazardous-area-zones/">hazardous area zones</a> guide explains zone 0, 1 and 2.</p>''',
 faq=[('What is the temperature class T4?','T4 means the equipment surface never exceeds 135 °C at its rated ambient, so it can be used with gases whose autoignition temperature is above 135 °C, such as diethyl ether at 175 °C.'),
      ('Which temperature class is hydrogen?','Hydrogen ignites at 560 °C, so T1 equipment (450 °C maximum) is enough. Hydrogen is still demanding because it is in gas group IIC.'),
      ('Which temperature class is propane?','Propane ignites at 450 °C. T1 allows up to 450 °C, which is not below the ignition temperature, so propane needs T2 or better.'),
      ('Can T6 equipment be used for a T3 gas?','Yes. T6 allows only 85 °C, so it is safe for every gas in T1 to T6. A lower class number is never allowed where a higher one is required.'),
      ('What are the maximum surface temperatures of T1 to T6?','T1 450 °C, T2 300 °C, T3 200 °C, T4 135 °C, T5 100 °C and T6 85 °C, per IEC 60079.')],
 ymal=('temperature-classes-in-hazardous-areas','Temperature Classes in Hazardous Areas: T1 to T6 Explained with Examples'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},TC='''+DATA+r''';
function run(){var v=$('tc-ait').value,a=+v,st=[],cls=null,ok=[],rows=$('tc-tt').tBodies[0].rows;
 if(v===''||!isFinite(a)){$('tc-cls').textContent='enter a temperature';$('tc-max').textContent='';$('tc-ok').textContent='';$('tc-steps').innerHTML='<li>Enter the autoignition temperature in °C</li>';mark(null);return}
 st.push('Autoignition temperature: '+a+' °C'+($('tc-gas').value!==''?' ('+$('tc-gas').options[$('tc-gas').selectedIndex].text.replace(/ \(.*$/,'')+')':''));
 for(var i=0;i<TC.length;i++){var c=TC[i][0],t=TC[i][1];
  if(cls===null){if(t<a){cls=i;st.push(c+' allows '+t+' °C, which is below '+a+' °C, so '+c+' is suitable')}else st.push(c+' allows '+t+' °C, which is not below '+a+' °C, so '+c+' is not allowed')}
  if(t<a)ok.push(c)}
 if(cls===null){$('tc-cls').textContent='none';$('tc-max').textContent='below 85 °C needed';$('tc-ok').textContent='none';st.push('Even T6 (85 °C) is not below '+a+' °C. No standard class is enough: use equipment with a lower stated surface temperature or keep it out of the area')}
 else{$('tc-cls').textContent=TC[cls][0];$('tc-max').textContent=TC[cls][1]+' °C';$('tc-ok').textContent=ok.join(', ');st.push('Result: '+TC[cls][0]+' or better ('+ok.join(', ')+'), margin '+(Math.round((a-TC[cls][1])*10)/10)+' °C to the ignition temperature')}
 $('tc-steps').innerHTML=st.map(function(x){return '<li>'+x+'</li>'}).join('');mark(cls)}
function mark(cls){var rows=$('tc-tt').tBodies[0].rows;for(var i=0;i<rows.length;i++)rows[i].className=cls===null?'tc-no':(i===cls?'tc-pk':(i<cls?'tc-no':''));
 var a=+$('tc-ait').value,g=$('tc-gt').tBodies[0].rows;for(var j=0;j<g.length;j++)g[j].className=(+g[j].getAttribute('data-a')===a)?'tc-pk':''}
$('tc-gas').addEventListener('change',function(){if(this.value!=='')$('tc-ait').value=this.value;run()});
$('tc-ait').addEventListener('input',function(){var s=$('tc-gas');if(s.value!==''&&s.value!==this.value)s.value='';run()});
[].forEach.call(document.querySelectorAll('#tl-app .tl-ex button'),function(b){b.addEventListener('click',function(){var a=b.getAttribute('data-a'),s=$('tc-gas');$('tc-ait').value=a;
 for(var i=0;i<s.options.length;i++)if(s.options[i].text.indexOf(b.textContent)===0){s.selectedIndex=i;break}run()})});
$('tc-q').addEventListener('input',function(){var q=this.value.toLowerCase().trim();[].forEach.call($('tc-gt').tBodies[0].rows,function(tr){tr.style.display=(!q||tr.textContent.toLowerCase().indexOf(q)>=0)?'':'none'})});
run();})();''')
