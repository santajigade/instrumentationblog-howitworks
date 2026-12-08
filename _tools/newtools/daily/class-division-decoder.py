from tools_logic import CSS
import json
# NEC Table 500.8(C) identification numbers (Article 500), max surface temperature C and F
TC=[('T1',450,842),('T2',300,572),('T2A',280,536),('T2B',260,500),('T2C',230,446),('T2D',215,419),('T3',200,392),('T3A',180,356),('T3B',165,329),('T3C',160,320),('T4',135,275),('T4A',120,248),('T5',100,212),('T6',85,185)]
CL={'I':'Class I: flammable gases, flammable liquid produced vapors or combustible liquid produced vapors that are or may be present in quantities enough to make explosive or ignitable mixtures',
'II':'Class II: locations made hazardous by combustible dust',
'III':'Class III: locations made hazardous by easily ignitable fibers or flyings that are not normally in suspension in the air in quantities enough to make ignitable mixtures'}
DV={'1':'Division 1: the hazard can exist in normal operation (continuously, intermittently or periodically), or during repair and maintenance, or because a breakdown releases the material and causes an electrical fault at the same time',
'2':'Division 2: the hazard is present only in abnormal conditions, for example the material is kept inside closed containers, pipes or vessels, or kept out by positive mechanical ventilation, or the area is next to a Division 1 location'}
GR=[('A','I','Acetylene'),('B','I','Hydrogen and gases like it (MESG 0.45 mm or less), such as butadiene and ethylene oxide'),
('C','I','Ethylene and gases like it (MESG over 0.45 mm up to 0.75 mm), such as cyclopropane and diethyl ether'),
('D','I','Propane and gases like it (MESG over 0.75 mm), such as gasoline, methane (natural gas), butane, acetone'),
('E','II','Metal dusts: conductive dusts such as aluminum, magnesium, titanium and bronze powders'),
('F','II','Carbonaceous dusts: carbon black, coal, charcoal and coke dust with more than 8 percent trapped volatiles'),
('G','II','Other combustible dusts (non conductive): wheat flour, cornstarch, grain dust, powdered sugar, cocoa, wood flour, plastic powders')]
TROWS=''.join(f'<tr data-t="{t}"><td><b>{t}</b></td><td>{c}</td><td>{f}</td></tr>' for t,c,f in TC)
GROWS=''.join(f'<tr data-g="{g}"><td><b>Group {g}</b></td><td>Class {c}</td><td>{d}</td></tr>' for g,c,d in GR)
DATA=json.dumps(dict(T=[[t,c,f] for t,c,f in TC],C=CL,D=DV,G={g:[c,d] for g,c,d in GR}))
T=dict(sec='enclosure-ratings',slug='class-division-decoder',short='NEC 500 Class, Division, Group and T code',
 title='Class and Division Decoder: NEC 500 Marking, Groups and T Codes',
 desc='Free Class and Division decoder: paste an NEC 500 hazardous location marking like Class I, Div 1, Groups B, C, D T4 and see what each part means.',
 h1='Class and Division Decoder (NEC 500)',
 intro='Paste or type a hazardous location marking from a nameplate, or use the examples. The decoder explains the Class, Division, Groups and T code, checks that the groups belong to the class, and finds the T codes allowed for a gas with a known autoignition temperature.',
 pills=['Class I, II, III','Division 1 and 2','Groups A to G','T codes T1 to T6'],
 test="document.getElementById('cd2-t').textContent.trim()==='135 °C (275 °F)' && document.getElementById('cd2-min').textContent.trim()==='T2' && document.querySelectorAll('#cd2-tt tbody tr.ok').length===13",
 css=CSS+'''
.ibuc .cd2-t tr.cur td{background:#fff4e0;font-weight:700}
.ibuc .cd2-t tr.ok td:first-child{background:#e6f4ea}
.ibuc .cd2-t tr.no td:first-child{background:#fde8e8;color:#9b1c1c}
.ibuc .cd2-warn{color:#9b1c1c;font-weight:700}
.ibuc .cd2-list{margin:6px 0 12px;padding-left:20px}
.ibuc .cd2-list li{margin:4px 0}''',
 tool='''<div class="tl-row"><label for="cd2-in" style="font-weight:700">Marking</label><input type="text" id="cd2-in" value="Class I, Div 1, Groups B, C, D T4" autocomplete="off" spellcheck="false" aria-label="Hazardous location marking"></div>
<div class="tl-ex">Examples: <button type="button">Class I, Div 1, Groups B, C, D T4</button><button type="button">Class II, Div 1, Groups E, F, G T4</button><button type="button">Class I, Division 2, Group D T3A</button><button type="button">Class III, Div 2</button><button type="button">Class II, Div 2, Group G T3B</button></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Maximum surface temperature</span><b id="cd2-t"></b></div><div class="ibuc-o"><span>Class</span><b id="cd2-c"></b></div><div class="ibuc-o"><span>Division</span><b id="cd2-d"></b></div><div class="ibuc-o"><span>Groups</span><b id="cd2-g"></b></div></div>
<ul class="cd2-list" id="cd2-exp"></ul>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="cd2-steps"></ol></div>
<h3>T code check for a Class I gas</h3>
<div class="tl-row"><label for="cd2-ait" style="font-weight:700">Gas autoignition temperature (°C)</label><input type="number" id="cd2-ait" value="305" min="0" step="any" style="width:110px"></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Lowest acceptable T code</span><b id="cd2-min"></b></div><div class="ibuc-o"><span>Marked T code</span><b id="cd2-ok"></b></div></div>
<div class="ibuc-tw"><table class="ibuc-t cd2-t" id="cd2-tt"><thead><tr><th>T code</th><th>Max surface °C</th><th>Max surface °F</th></tr></thead><tbody>'''+TROWS+'''</tbody></table></div>
<h3>Gas and dust groups</h3>
<div class="ibuc-tw"><table class="ibuc-t cd2-t" id="cd2-gt"><thead><tr><th>Group</th><th>Class</th><th>Typical materials</th></tr></thead><tbody>'''+GROWS+'''</tbody></table></div>''',
 how='''<h2>How to Read a Class and Division Marking</h2>
<p>In North America, equipment for hazardous (classified) locations under NEC Article 500 (NFPA 70) carries a marking such as Class I, Div 1, Groups B, C, D T4. Each part answers one question: what kind of material (Class), how often it is present (Division), which material family (Group) and how hot the equipment surface may get (T code).</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Part</th><th>Options</th><th>Meaning</th></tr></thead><tbody>
<tr><td>Class</td><td>I, II, III</td><td>Gases and vapors, combustible dust, ignitable fibers and flyings</td></tr>
<tr><td>Division</td><td>1, 2</td><td>Present in normal operation, or only in abnormal conditions</td></tr>
<tr><td>Group</td><td>A to D (Class I), E to G (Class II)</td><td>Material family, from acetylene (A) to other dusts (G)</td></tr>
<tr><td>T code</td><td>T1 to T6 with A to D steps</td><td>Highest surface temperature of the equipment</td></tr>
</tbody></table></div>
<p>NEC 500.6 gives groups only for Class I (A, B, C, D) and Class II (E, F, G). Class III fibers and flyings have no groups. Class I groups B, C and D follow the maximum experimental safe gap (MESG): 0.45 mm or less is Group B, over 0.45 up to 0.75 mm is Group C and over 0.75 mm is Group D. Group A is acetylene alone. A marking lists every group the equipment is approved for.</p>
<p>The T code comes from NEC Table 500.8(C). Article 500 uses extra steps such as T2A and T3B between the six main codes, while Article 505 and IEC 60079 use only T1 to T6.</p>
<div class="ibuc-fbox">Rule for Class I: maximum surface temperature of the T code &le; autoignition temperature (AIT) of the gas or vapor</div>
<h3>Worked example</h3>
<p>A transmitter label reads Class I, Div 1, Groups B, C, D T4. Class I means flammable gases or vapors. Division 1 means it may be installed where the gas can be present in normal operation. Groups B, C, D cover hydrogen, ethylene and propane type gases but not acetylene (Group A). T4 means the surface stays at or below 135 °C (275 °F). For acetylene, which the US Coast Guard hazardous location guide gives an AIT of 305 °C, the lowest acceptable code is T2 (300 °C), so T2 to T6 equipment meets the temperature rule; T4 passes. The tool opens with this example.</p>
<div class="ibuc-key"><b>Key insight:</b> a lower temperature code number means a hotter surface is allowed. T6 (85 °C) equipment is suitable for any gas whose AIT is 85 °C or higher, so a higher T number is the safer choice.</div>
<p>For the Zone system (Zone 0, 1, 2 and 20, 21, 22) and equipment protection methods, read the related article below. To compare enclosure ratings, use the <a href="https://www.instrumentationblog.in/tools/enclosure-ratings/nema-to-ip-converter/">NEMA to IP converter</a> or browse the <a href="https://www.instrumentationblog.in/tools/enclosure-ratings/">enclosure rating tools</a>.</p>''',
 faq=[('What does Class I, Division 1 mean?','A location where flammable gases or vapors can be present in ignitable amounts during normal operation, maintenance or a breakdown.'),
      ('What is the difference between Division 1 and Division 2?','In Division 1 the hazard can exist in normal operation. In Division 2 it is present only in abnormal conditions, such as a leak from a closed system or failed ventilation.'),
      ('What gas is Group D?','Group D covers propane and similar gases with an MESG over 0.75 mm, such as gasoline, methane (natural gas), butane and acetone.'),
      ('What temperature is T4?','T4 means the maximum surface temperature is 135 °C (275 °F). T4A is 120 °C (248 °F).'),
      ('Does Class III have groups?','No. NEC Article 500 gives groups only for Class I gases (A to D) and Class II dusts (E to G).')],
 ymal=('hazardous-area-classification-zone','Hazardous Area Classification: Zone 0, Zone 1, Zone 2'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},D='''+DATA+r''';
function rows(id){return Array.prototype.slice.call(document.querySelectorAll('#'+id+' tbody tr'))}
function run(){var s=' '+$('cd2-in').value.toUpperCase().replace(/[,;\/]/g,' ')+' ',st=[],exp=[],cl='',dv='',gs=[],tc='',m,warn=[];
 m=s.match(/CLASS\s+(III|II|I|3|2|1)\b/)||s.match(/\bCL\.?\s*(III|II|I|3|2|1)\b/);if(m)cl={'1':'I','2':'II','3':'III'}[m[1]]||m[1];
 m=s.match(/\bDIV(?:ISION)?\.?\s*([12])\b/)||s.match(/\bD([12])\b/);if(m)dv=m[1];
 m=s.match(/\b(?:GR(?:OUP)?S?|GPS?)\b\.?([A-G\s]*)/);if(m){m[1].replace(/\b([A-G])\b/g,function(x,g){if(gs.indexOf(g)<0)gs.push(g)})}
 m=s.match(/\bT(1|2[A-D]?|3[A-C]?|4A?|5|6)\b/);if(m)tc='T'+m[1];
 st.push('Read from the marking: Class '+(cl||'not found')+', Division '+(dv||'not found')+', Groups '+(gs.join(', ')||'none')+', T code '+(tc||'none'));
 if(cl){exp.push(D.C[cl])}
 if(dv){exp.push(D.D[dv])}
 gs.forEach(function(g){exp.push('Group '+g+' (Class '+D.G[g][0]+'): '+D.G[g][1]);if(cl&&D.G[g][0]!==cl)warn.push('Group '+g+' belongs to Class '+D.G[g][0]+', not Class '+cl)});
 if(cl==='III'&&gs.length)warn.push('Class III has no groups');
 if(cl&&cl!=='III'&&!gs.length)st.push('No group found: Class '+cl+' equipment must also be marked with the groups it is approved for');
 var tr=null;D.T.forEach(function(r){if(r[0]===tc)tr=r});
 if(tr){exp.push(tc+': the hottest surface stays at or below '+tr[1]+' °C ('+tr[2]+' °F), NEC Table 500.8(C)');st.push(tc+' in NEC Table 500.8(C) = '+tr[1]+' °C ('+tr[2]+' °F)')}
 warn.forEach(function(w){st.push('<span class="cd2-warn">Check: '+w+'</span>')});
 $('cd2-c').textContent=cl?'Class '+cl:'not found';$('cd2-d').textContent=dv?'Division '+dv:'not found';$('cd2-g').textContent=gs.length?gs.join(', '):(cl==='III'?'none (Class III)':'none');
 $('cd2-t').textContent=tr?tr[1]+' °C ('+tr[2]+' °F)':'no T code';
 $('cd2-exp').innerHTML=exp.map(function(x){return '<li>'+x+'</li>'}).join('');
 rows('cd2-gt').forEach(function(r){r.className=gs.indexOf(r.getAttribute('data-g'))>=0?'cur':''});
 var a=+$('cd2-ait').value,ok=$('cd2-ait').value!==''&&a>0,low='';
 rows('cd2-tt').forEach(function(r,i){var t=D.T[i],c=[];if(ok){c.push(t[1]<=a?'ok':'no');if(t[1]<=a&&!low)low=t[0]}if(t[0]===tc)c.push('cur');r.className=c.join(' ')});
 $('cd2-min').textContent=ok?(low||'none, AIT below 85 °C'):'enter an AIT';
 if(ok){st.push('Allowed T codes have a maximum surface temperature at or below the AIT of '+a+' °C');st.push('Lowest acceptable code: '+(low?low+' ('+D.T.filter(function(t){return t[0]===low})[0][1]+' °C)':'none'))}
 if(ok&&tr&&cl&&cl!=='I'){$('cd2-ok').textContent='check is for Class I';st.push('The AIT rule above is for Class I gases; Class II dust equipment has its own temperature limits in NEC 500.8')}
 else if(ok&&tr){var pass=tr[1]<=a;$('cd2-ok').textContent=tc+(pass?' passes':' too hot');st.push('Marked '+tc+' ('+tr[1]+' °C) '+(pass?'is at or below':'is above')+' '+a+' °C, so it '+(pass?'meets':'does not meet')+' the temperature rule'+(cl&&cl!=='I'?' (rule shown is for Class I gases)':''))}
 else $('cd2-ok').textContent=tr?'enter an AIT':'no T code';
 $('cd2-steps').innerHTML=st.map(function(x){return '<li>'+x+'</li>'}).join('')}
['cd2-in','cd2-ait'].forEach(function(i){$(i).addEventListener('input',run)});
Array.prototype.forEach.call(document.querySelectorAll('.tl-ex button'),function(b){b.addEventListener('click',function(){$('cd2-in').value=b.textContent;run()})});
run();})();''')
