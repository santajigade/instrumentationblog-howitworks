from tools_logic import CSS
EX=CSS+'''
.ibuc .g2{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:12px}
.ibuc tr.pk td{background:#d2efdc;font-weight:700}
.ibuc .gc-ok{background:#e6f4ea !important;color:#14532d}.ibuc .gc-w{background:#fff4e0 !important;color:#7c4a03}.ibuc .gc-b{background:#fde2e2 !important;color:#8a1c1c}
.ibuc .gc-m td{font-size:12px;text-align:center;padding:4px 3px}'''

GAL_DATA=[("Gold, gold platinum alloy",0.00),("Rhodium plated on silver plated copper",0.05),("Silver, Monel, high nickel copper alloys",0.15),("Nickel, titanium and its alloys",0.30),
("Copper, low brass and bronze, silver solder, nickel chromium alloys",0.35),("Brass and bronze",0.40),("High brass and bronze",0.45),("18% chromium stainless steel (300 series)",0.50),
("Chromium plating, tin plating, 12% chromium stainless steel (400 series)",0.60),("Tin plate, tin lead solder",0.65),("Lead and high lead alloys",0.70),("2000 series wrought aluminium",0.75),
("Carbon steel, low alloy steel, wrought and cast iron",0.85),("Aluminium wrought alloys (except 2000 series), silicon type cast aluminium",0.90),("Cast aluminium (non silicon), cadmium plating",0.95),
("Hot dip galvanized steel",1.20),("Zinc, zinc die castings, zinc plating",1.25),("Magnesium and its alloys",1.75),("Beryllium",1.85)]
import json
GAL=dict(sec='mechanical-charts',slug='galvanic-corrosion-chart',short='Anodic index, Metal pair checker',
 title='Galvanic Corrosion Chart: Anodic Index and Metal Pair Checker',
 desc='Galvanic corrosion chart with the anodic index of common metals and a checker that shows if two metals are safe together outdoors or indoors.',
 h1='Galvanic Corrosion Chart and Metal Pair Checker',
 intro='Pick two metals that will touch, such as stainless steel bolts on an aluminium bracket, and see the anodic index difference, which one corrodes and whether the pair is acceptable for your environment.',
 pills=['Anodic index (V)','Harsh, normal, controlled','Which metal corrodes','Full compatibility matrix'],
 css=EX,
 tool='''<div class="g2"><div class="ibuc-field"><label for="gc-a">Metal 1</label><select id="gc-a"></select></div><div class="ibuc-field"><label for="gc-b">Metal 2</label><select id="gc-b"></select></div>
<div class="ibuc-field"><label for="gc-e">Environment</label><select id="gc-e"><option value="0.15">Harsh: outdoors, humid, salt (0.15 V)</option><option value="0.25" selected>Normal: indoor, not climate controlled (0.25 V)</option><option value="0.50">Controlled: air conditioned (0.50 V)</option></select></div></div>
<div class="ibuc-out" id="gc-out"></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="gc-steps"></ol></div>
<div id="gc-tab"></div>''',
 how='''<h2>How Galvanic Corrosion Works</h2>
<p>Galvanic corrosion needs three things: two different metals, an electrical contact between them and an electrolyte such as rain, condensation or sea spray. The more active metal (higher anodic index) becomes the anode and corrodes faster, while the more noble metal is protected.</p>
<div class="ibuc-fbox">Difference = |anodic index 1 − anodic index 2|<br>Harsh environments: keep it at 0.15 V or less<br>Normal environments: 0.25 V or less<br>Controlled environments: 0.50 V or less</div>
<h3>Worked example</h3>
<p>A 316 stainless steel bolt (0.50 V) in a 6061 aluminium plate (0.90 V) gives 0.40 V. That passes only in a controlled environment. Outdoors the aluminium around the bolt will corrode, so use an isolating washer and sleeve or switch to zinc plated steel.</p>
<h3>Ways to reduce galvanic corrosion</h3>
<ol><li>Choose metals close together in the anodic index.</li><li>Insulate the joint with nylon washers, sleeves or gaskets.</li><li>Keep the anode (corroding metal) large and the cathode small, never the other way round.</li><li>Paint or seal the joint so no electrolyte can bridge it, coating the cathode as well.</li><li>Use a plating that sits between the two metals.</li></ol>
<div class="ibuc-key"><b>Key insight:</b> area ratio matters as much as the voltage. A small aluminium rivet in a large stainless sheet fails quickly; a small stainless screw in a large aluminium panel corrodes slowly.</div>''',
 faq=[('What is the anodic index?','The voltage of a metal measured against gold in seawater. The bigger the difference between two metals, the stronger the galvanic corrosion between them.'),
      ('Can stainless steel touch aluminium?','Only in dry, controlled conditions. The difference is about 0.40 V, above the 0.15 V harsh and 0.25 V normal limits, so outdoors the aluminium needs isolation.'),
      ('Which metal corrodes in a galvanic couple?','The one with the higher anodic index, the more active metal. It acts as the anode and is consumed.'),
      ('Is galvanized steel compatible with copper?','No. Zinc (1.20 V) and copper (0.35 V) are 0.85 V apart, so the zinc coating corrodes quickly where they touch in wet conditions.'),
      ('Does this chart apply to every environment?','The anodic index is based on seawater. Actual rates depend on the electrolyte, temperature and area ratio, so use it as a screening guide.')],
 ymal=('types-of-thermowells','Types of thermowells and material selection'),
 js='var GD='+json.dumps(GAL_DATA)+r''';
(function(){var $=function(i){return document.getElementById(i)};
var opt=GD.map(function(g,i){return '<option value="'+i+'">'+g[0]+' ('+g[1].toFixed(2)+' V)</option>'}).join('');$('gc-a').innerHTML=opt;$('gc-b').innerHTML=opt;$('gc-a').value=7;$('gc-b').value=13;
function cls(d,l){return d<=l?'gc-ok':d<=l+0.15?'gc-w':'gc-b'}
function calc(){var a=+$('gc-a').value,b=+$('gc-b').value,l=+$('gc-e').value,A=GD[a],B=GD[b],d=Math.abs(A[1]-B[1]),an=A[1]>=B[1]?A:B,ca=an===A?B:A;
 $('gc-out').innerHTML='<div class="ibuc-o main '+cls(d,l)+'"><span>Result</span><b>'+(d<=l?'Acceptable':'Not recommended')+'</b></div><div class="ibuc-o"><span>Anodic index difference</span><b>'+d.toFixed(2)+' V</b></div><div class="ibuc-o"><span>Limit for this environment</span><b>'+l.toFixed(2)+' V</b></div><div class="ibuc-o"><span>Metal that corrodes (anode)</span><b>'+(d===0?'None, same group':an[0])+'</b></div>';
 $('gc-steps').innerHTML=['Anodic index of metal 1: '+A[1].toFixed(2)+' V; metal 2: '+B[1].toFixed(2)+' V','Difference = |'+A[1].toFixed(2)+' − '+B[1].toFixed(2)+'| = '+d.toFixed(2)+' V','Allowed for this environment: '+l.toFixed(2)+' V, so the pair is '+(d<=l?'acceptable':'not recommended without isolation or coating'),d?an[0]+' has the higher index, so it is the anode and corrodes; '+ca[0]+' is protected':'Both metals are in the same group'].map(function(x){return '<li>'+x+'</li>'}).join('');
 var h='<h3 style="margin-top:18px">Anodic index chart</h3><div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Metal or finish</th><th>Anodic index (V)</th><th>Difference to metal 1</th></tr></thead><tbody>';
 GD.forEach(function(g,i){var dd=Math.abs(g[1]-A[1]);h+='<tr'+(i===a||i===b?' class="pk"':'')+'><td>'+g[0]+'</td><td>'+g[1].toFixed(2)+'</td><td class="'+cls(dd,l)+'">'+dd.toFixed(2)+'</td></tr>'});
 $('gc-tab').innerHTML=h+'</tbody></table></div><p class="tl-small">Green: within the limit. Amber: up to 0.15 V over. Red: further apart. Most noble at the top, most active at the bottom.</p>'}
['gc-a','gc-b','gc-e'].forEach(function(i){$(i).addEventListener('change',calc)});calc();})();''')

BOLT_JS=r'''var UNC=[['1/4 in, 20 UNC',0.25,0.0318],['5/16 in, 18 UNC',0.3125,0.0524],['3/8 in, 16 UNC',0.375,0.0775],['7/16 in, 14 UNC',0.4375,0.1063],['1/2 in, 13 UNC',0.5,0.1419],['9/16 in, 12 UNC',0.5625,0.182],['5/8 in, 11 UNC',0.625,0.226],['3/4 in, 10 UNC',0.75,0.334],['7/8 in, 9 UNC',0.875,0.462],['1 in, 8 UNC',1,0.606]];
var MET=[['M6 × 1.0',6,20.1],['M8 × 1.25',8,36.6],['M10 × 1.5',10,58.0],['M12 × 1.75',12,84.3],['M14 × 2.0',14,115],['M16 × 2.0',16,157],['M20 × 2.5',20,245],['M24 × 3.0',24,353],['M30 × 3.5',30,561]];
var GR={sae2:['SAE Grade 2',55],sae5:['SAE Grade 5',85],sae8:['SAE Grade 8',120],m88:['ISO class 8.8',580],m109:['ISO class 10.9',830],m129:['ISO class 12.9',970]};
(function(){var $=function(i){return document.getElementById(i)};
function proof(g,s){var p=GR[g][1];if(g==='sae2'&&s[1]>0.75)p=33;if(g==='m88'&&s[1]>16)p=600;return p}
function isM(g){return g[0]==='m'}
function fill(){var g=$('bt-g').value,L=isM(g)?MET:UNC,k=$('bt-s').value;$('bt-s').innerHTML=L.map(function(s,i){return '<option value="'+i+'">'+s[0]+'</option>'}).join('');$('bt-s').value=Math.min(+k||4,L.length-1)}
function calc(){var g=$('bt-g').value,L=isM(g)?MET:UNC,i=+$('bt-s').value,s=L[i],K=+$('bt-k').value,pc=(+$('bt-p').value||75)/100,out='',st=[],tab='';
 function row(s){var p=proof(g,s);if(isM(g)){var F=s[2]*p*pc/1000,T=K*F*s[1];return {F:F,T:T,p:p,u1:'kN',u2:'N·m',T2:T*0.7376,u3:'lbf·ft'}}var F=s[2]*p*1000*pc,T=K*s[1]*F/12;return {F:F,T:T,p:p,u1:'lbf',u2:'lbf·ft',T2:T*1.3558,u3:'N·m'}}
 var r=row(s);
 out='<div class="ibuc-o main"><span>Tightening torque</span><b>'+r.T.toFixed(isM(g)?1:0)+' '+r.u2+'</b></div><div class="ibuc-o"><span>Same in '+r.u3+'</span><b>'+r.T2.toFixed(1)+' '+r.u3+'</b></div><div class="ibuc-o"><span>Clamp load (preload)</span><b>'+(isM(g)?r.F.toFixed(1):Math.round(r.F).toLocaleString('en-US'))+' '+r.u1+'</b></div><div class="ibuc-o"><span>Proof strength used</span><b>'+r.p+(isM(g)?' MPa':' ksi')+'</b></div>';
 st=['Tensile stress area of '+s[0]+' = '+s[2]+(isM(g)?' mm²':' in²'),'Preload F = '+(pc*100).toFixed(0)+'% × proof strength × stress area = '+(isM(g)?r.F.toFixed(1)+' kN':Math.round(r.F).toLocaleString('en-US')+' lbf'),
  'Torque T = K × D × F = '+K+' × '+s[1]+(isM(g)?' mm × '+r.F.toFixed(1)+' kN = '+r.T.toFixed(1)+' N·m':' in × '+Math.round(r.F)+' lbf ÷ 12 = '+r.T.toFixed(0)+' lbf·ft')];
 tab='<h3 style="margin-top:18px">'+GR[g][0]+' torque chart (K = '+K+', '+(pc*100).toFixed(0)+'% of proof load)</h3><div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Size</th><th>Clamp load</th><th>Torque '+r.u2+'</th><th>Torque '+r.u3+'</th></tr></thead><tbody>'+L.map(function(x,j){var q=row(x);return '<tr'+(j===i?' class="pk"':'')+'><td>'+x[0]+'</td><td>'+(isM(g)?q.F.toFixed(1)+' kN':Math.round(q.F).toLocaleString('en-US')+' lbf')+'</td><td>'+q.T.toFixed(isM(g)?1:0)+'</td><td>'+q.T2.toFixed(1)+'</td></tr>'}).join('')+'</tbody></table></div>';
 $('bt-out').innerHTML=out;$('bt-steps').innerHTML=st.map(function(x){return '<li>'+x+'</li>'}).join('');$('bt-tab').innerHTML=tab}
$('bt-g').addEventListener('change',function(){fill();calc()});['bt-s','bt-k','bt-p'].forEach(function(x){$(x).addEventListener('input',calc);$(x).addEventListener('change',calc)});fill();calc();})();'''
BOLT=dict(sec='mechanical-charts',slug='bolt-torque-chart',short='SAE grades and metric classes, Clamp load',
 title='Bolt Torque Chart and Calculator: SAE Grade 5, 8 and Metric 8.8',
 desc='Bolt torque chart and calculator for SAE Grade 2, 5, 8 and metric 8.8, 10.9, 12.9 bolts: torque from T = K × D × F with dry or lubricated threads.',
 h1='Bolt Torque Chart and Calculator',
 intro='Get the tightening torque and clamp load for inch and metric bolts. Choose the grade, size and thread condition, and the full torque chart updates with it.',
 pills=['SAE Grade 2, 5, 8','ISO 8.8, 10.9, 12.9','Dry or lubricated','N·m and lbf·ft'],
 css=EX,
 tool='''<div class="g2"><div class="ibuc-field"><label for="bt-g">Bolt grade</label><select id="bt-g"><option value="sae2">SAE Grade 2</option><option value="sae5" selected>SAE Grade 5</option><option value="sae8">SAE Grade 8</option><option value="m88">ISO class 8.8</option><option value="m109">ISO class 10.9</option><option value="m129">ISO class 12.9</option></select></div>
<div class="ibuc-field"><label for="bt-s">Bolt size</label><select id="bt-s"></select></div>
<div class="ibuc-field"><label for="bt-k">Thread condition (nut factor K)</label><select id="bt-k"><option value="0.20" selected>Dry, plain steel (0.20)</option><option value="0.18">Zinc plated (0.18)</option><option value="0.15">Lubricated (0.15)</option><option value="0.12">Anti seize, moly paste (0.12)</option></select></div>
<div class="ibuc-field"><label for="bt-p">Target preload (% of proof load)</label><input id="bt-p" type="number" value="75" min="10" max="90" step="5"></div></div>
<div class="ibuc-out" id="bt-out"></div>
<div class="ibuc-steps-box"><b>How this result was calculated</b><ol id="bt-steps"></ol></div>
<div id="bt-tab"></div>''',
 how='''<h2>How Bolt Torque Is Calculated</h2>
<p>Torque is only a way to reach the right clamp load (preload). The common target is 75% of the bolt's proof load for reusable joints. The short form torque equation links the two through a nut factor K that covers thread and under head friction.</p>
<div class="ibuc-fbox">Preload F = % of proof × proof strength × tensile stress area<br>Torque T = K × D × F<br>Inch: T (lbf·ft) = K × D (in) × F (lbf) ÷ 12 · Metric: T (N·m) = K × D (mm) × F (kN)</div>
<h3>Worked example</h3>
<p>A 1/2 in, 13 UNC Grade 5 bolt has a stress area of 0.1419 in² and proof strength 85 ksi. 75% preload = 0.75 × 85,000 × 0.1419 = 9,046 lbf. Dry (K = 0.20): T = 0.20 × 0.5 × 9,046 ÷ 12 = 75 lbf·ft (about 102 N·m).</p>
<h3>Proof strengths used</h3>
<p>SAE J429: Grade 2 is 55 ksi up to 3/4 in and 33 ksi above, Grade 5 is 85 ksi and Grade 8 is 120 ksi (up to 1 in). ISO 898 1: class 8.8 is 580 MPa up to M16 and 600 MPa above, 10.9 is 830 MPa and 12.9 is 970 MPa.</p>
<div class="ibuc-key"><b>Key insight:</b> lubricating a thread can raise the clamp load by a third at the same torque. Always use the torque value for the actual thread condition, and follow the equipment maker's value where one is given.</div>''',
 faq=[('What is the torque for a 1/2 in Grade 5 bolt?','About 75 lbf·ft dry and 57 lbf·ft lubricated, for 75% of proof load.'),
      ('What torque for an M10 8.8 bolt?','About 50 N·m dry (K = 0.20) and 38 N·m lubricated, for 75% of proof load.'),
      ('What is the nut factor K?','An experimental factor covering friction in the threads and under the nut. About 0.20 for dry steel, 0.15 when oiled and about 0.12 with anti seize.'),
      ('Why tighten to 75% of proof load?','It keeps the joint clamped against vibration and pressure while staying safely below yield, so the bolt can be reused. Critical joints may use 90%.'),
      ('Should I use this for flange bolting?','Use it as a starting point. Gasketed flanges follow ASME PCC 1 and the gasket maker\'s stress range, with a cross pattern in several passes.')],
 ymal=('instrument-hook-up-drawing-guide','Instrument hook up drawing guide'),
 js=BOLT_JS)

ANSI_LIST=[(1,'Master element'),(2,'Time delay starting or closing relay'),(3,'Checking or interlocking relay'),(4,'Master contactor'),(5,'Stopping device'),(6,'Starting circuit breaker'),(7,'Rate of change relay'),(8,'Control power disconnecting device'),(9,'Reversing device'),(10,'Unit sequence switch'),(11,'Multifunction device'),(12,'Overspeed device'),(13,'Synchronous speed device'),(14,'Underspeed device'),(15,'Speed or frequency matching device'),(16,'Data communications device'),(17,'Shunting or discharge switch'),(18,'Accelerating or decelerating device'),(19,'Starting to running transition contactor'),(20,'Electrically operated valve'),(21,'Distance relay'),(22,'Equalizer circuit breaker'),(23,'Temperature control device'),(24,'Volts per hertz relay'),(25,'Synchronizing or synchronism check device'),(26,'Apparatus thermal device'),(27,'Undervoltage relay'),(28,'Flame detector'),(29,'Isolating contactor or switch'),(30,'Annunciator relay'),(31,'Separate excitation device'),(32,'Directional power relay'),(33,'Position switch'),(34,'Master sequence device'),(35,'Brush operating or slip ring short circuiting device'),(36,'Polarity or polarizing voltage device'),(37,'Undercurrent or underpower relay'),(38,'Bearing protective device'),(39,'Mechanical condition monitor'),(40,'Field (loss of excitation) relay'),(41,'Field circuit breaker'),(42,'Running circuit breaker'),(43,'Manual transfer or selector device'),(44,'Unit sequence starting relay'),(45,'Abnormal atmospheric condition monitor'),(46,'Reverse phase or phase balance (negative sequence) current relay'),(47,'Phase sequence or phase balance voltage relay'),(48,'Incomplete sequence relay'),(49,'Machine or transformer thermal relay'),(50,'Instantaneous overcurrent relay'),(51,'AC inverse time overcurrent relay'),(52,'AC circuit breaker'),(53,'Exciter or DC generator relay'),(54,'Turning gear engaging device'),(55,'Power factor relay'),(56,'Field application relay'),(57,'Short circuiting or grounding device'),(58,'Rectification failure relay'),(59,'Overvoltage relay'),(60,'Voltage or current balance relay'),(61,'Density switch or sensor'),(62,'Time delay stopping or opening relay'),(63,'Pressure switch'),(64,'Ground detector relay'),(65,'Governor'),(66,'Notching or jogging device (starts per hour)'),(67,'AC directional overcurrent relay'),(68,'Blocking or out of step relay'),(69,'Permissive control device'),(70,'Rheostat'),(71,'Liquid level switch'),(72,'DC circuit breaker'),(73,'Load resistor contactor'),(74,'Alarm relay'),(75,'Position changing mechanism'),(76,'DC overcurrent relay'),(77,'Telemetering device'),(78,'Phase angle measuring or out of step relay'),(79,'AC reclosing relay'),(80,'Liquid or gas flow switch'),(81,'Frequency relay'),(82,'DC load measuring reclosing relay'),(83,'Automatic selective control or transfer relay'),(84,'Operating mechanism'),(85,'Pilot communications (carrier) relay'),(86,'Lockout relay'),(87,'Differential protective relay'),(88,'Auxiliary motor or motor generator'),(89,'Line switch'),(90,'Regulating device'),(91,'Voltage directional relay'),(92,'Voltage and power directional relay'),(93,'Field changing contactor'),(94,'Tripping or trip free relay')]
SUF=[('N','neutral (residual) current'),('G','ground (measured through a ground CT) or generator'),('P','phase'),('Q','negative sequence'),('V','voltage controlled or voltage'),('T','transformer'),('L','line'),('B','bus'),('M','motor'),('R','restrained, or reactor'),('BF','breaker failure'),('TD','time delay'),('S','stator, or synchronizing'),('X','auxiliary'),('Y','auxiliary'),('Z','auxiliary'),('REF','restricted earth fault'),('C','capacitor, or current'),('O','over'),('U','under')]
ANSI=dict(sec='electrical-selection',slug='ansi-device-numbers',short='IEEE C37.2 relay codes, 50/51, 87T',
 title='ANSI Device Numbers: Relay Codes List and Decoder (IEEE C37.2)',
 desc='ANSI device numbers decoder and full list from IEEE C37.2: type a code like 50/51N, 87T or 64REF to see what each protection relay function means.',
 h1='ANSI Device Numbers Decoder (IEEE C37.2)',
 intro='Type any protection code from a single line diagram or relay datasheet, such as 50/51N, 87T, 27/59 or 50BF, and get the meaning of every number and letter. The full list is below.',
 pills=['Numbers 1 to 94','Suffixes N, G, T, BF','Combined codes 50/51','Searchable list'],
 css=EX,
 tool='''<div class="ibuc-field"><label for="an-q">ANSI code</label><div class="tl-row"><input id="an-q" type="text" value="50/51N" autocomplete="off" spellcheck="false"></div></div>
<div class="tl-ex">Examples: <button type="button">50/51N</button><button type="button">87T</button><button type="button">27/59</button><button type="button">50BF</button><button type="button">64REF</button><button type="button">21</button><button type="button">86</button></div>
<div class="ibuc-out" id="an-out"></div>
<div class="ibuc-field" style="margin-top:14px"><label for="an-s">Search the list</label><input id="an-s" type="search" placeholder="e.g. voltage, differential, breaker"></div>
<div id="an-tab"></div>''',
 how='''<h2>How ANSI Device Numbers Work</h2>
<p>IEEE C37.2 (often called ANSI device numbers) gives every protection, control and switching function a number from 1 to 94. Relay datasheets and single line diagrams use these numbers so engineers anywhere can read the protection scheme. Letters after the number say what the function is applied to.</p>
<div class="ibuc-fbox">50/51 = instantaneous plus time overcurrent in one relay<br>51N = time overcurrent on the neutral (residual) current<br>87T = transformer differential · 87G = generator differential<br>50BF = breaker failure protection</div>
<h3>Most used numbers in plant protection</h3>
<p>Motor feeders: 49 (thermal), 46 (unbalance), 50/51 and 66 (starts per hour). Transformers: 87T, 63 (Buchholz or sudden pressure), 49, 64REF. Generators: 87G, 32 (reverse power), 40 (loss of field), 81 (frequency). Incomers: 50/51, 67, 27/59 and 86 (lockout).</p>
<div class="ibuc-key"><b>Key insight:</b> modern numerical relays carry many functions in one box, so a datasheet may list 20 codes. Read each number with its suffix: 51N and 51G measure ground fault current in different ways.</div>''',
 faq=[('What is ANSI 50/51?','50 is the instantaneous overcurrent function and 51 is the inverse time overcurrent function. Together they protect feeders and motors against short circuits and overloads.'),
      ('What does 87 mean on a relay?','87 is differential protection. It compares current entering and leaving a zone, such as a transformer (87T) or bus (87B), and trips on any difference.'),
      ('What is 86 lockout relay?','A hand reset relay that trips breakers and stays latched until an operator resets it, so a faulted circuit is not reclosed by accident.'),
      ('What is the difference between 51N and 51G?','51N uses the residual current from the three phase CTs. 51G uses a separate core balance or neutral CT for more sensitive ground fault detection.'),
      ('Which standard defines the device numbers?','IEEE C37.2, Standard for Electrical Power System Device Function Numbers, Acronyms and Contact Designations.')],
 ymal=('idmt-relay-characteristics-tms-psm','IDMT relay characteristics, TMS and PSM'),
 js='var AL='+json.dumps(ANSI_LIST)+';var SF='+json.dumps(SUF)+r''';
(function(){var $=function(i){return document.getElementById(i)},M={};AL.forEach(function(a){M[a[0]]=a[1]});
var SFs=SF.slice().sort(function(a,b){return b[0].length-a[0].length});
function dec(code){var parts=code.toUpperCase().replace(/\s+/g,'').split(/[\/,+&]/).filter(Boolean),o=[];
 parts.forEach(function(p){var m=p.match(/^(\d{1,2})([A-Z]*)$/);if(!m){o.push(['?',p,'Not a recognised code']);return}var n=+m[1],s=m[2],txt=M[n]||'Not defined in IEEE C37.2',suf=[];
  while(s){var hit=null;for(var i=0;i<SFs.length;i++)if(s.indexOf(SFs[i][0])===0){hit=SFs[i];break}if(!hit){suf.push(s+': user or maker specific letter');break}suf.push(hit[0]+': '+hit[1]);s=s.slice(hit[0].length)}
  o.push([p,txt,suf.join('; ')])});return o}
function run(){var r=dec($('an-q').value);$('an-out').innerHTML=r.map(function(x,i){return '<div class="ibuc-o'+(i===0?' main':'')+'"><span>'+x[0]+'</span><b>'+x[1]+'</b>'+(x[2]?'<span style="font-weight:400;margin-top:4px">'+x[2]+'</span>':'')+'</div>'}).join('')}
function tab(){var q=$('an-s').value.toLowerCase();$('an-tab').innerHTML='<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>No.</th><th>Device function</th></tr></thead><tbody>'+AL.filter(function(a){return !q||(a[0]+' '+a[1]).toLowerCase().indexOf(q)>-1}).map(function(a){return '<tr><td>'+a[0]+'</td><td>'+a[1]+'</td></tr>'}).join('')+'</tbody></table></div><h3 style="margin-top:16px">Common suffix letters</h3><div class="ibuc-tw"><table class="ibuc-t"><tbody>'+SF.map(function(s){return '<tr><td><b>'+s[0]+'</b></td><td>'+s[1]+'</td></tr>'}).join('')+'</tbody></table></div>'}
$('an-q').addEventListener('input',run);$('an-s').addEventListener('input',tab);
document.querySelectorAll('#tl-app .tl-ex button').forEach(function(b){b.addEventListener('click',function(){$('an-q').value=b.textContent;run()})});run();tab();})();''')

PSY=dict(sec='process-tools',slug='psychrometric-calculator',short='Dew point, wet bulb, enthalpy, Chart',
 title='Psychrometric Calculator and Chart: Dew Point, Wet Bulb, Enthalpy',
 desc='Psychrometric calculator with a live chart: enter dry bulb and relative humidity, wet bulb or dew point to get humidity ratio, enthalpy and specific volume.',
 h1='Psychrometric Calculator and Chart',
 intro='Enter the dry bulb temperature and one humidity value to get every moist air property, with the state point plotted on a psychrometric chart. Altitude correction included.',
 pills=['RH, wet bulb or dew point input','Enthalpy, humidity ratio','Specific volume','Live chart, altitude'],
 css=EX+'''
.ibuc .ps-svg{width:100%;height:auto;background:#fff;border:1px solid var(--b);border-radius:12px;margin-top:12px}''',
 tool='''<div class="g2"><div class="ibuc-field"><label for="ps-t">Dry bulb temperature (°C)</label><input id="ps-t" type="number" value="30" step="any"></div>
<div class="ibuc-field"><label for="ps-m">Second property</label><select id="ps-m"><option value="rh">Relative humidity (%)</option><option value="wb">Wet bulb (°C)</option><option value="dp">Dew point (°C)</option></select></div>
<div class="ibuc-field"><label for="ps-x">Value</label><input id="ps-x" type="number" value="60" step="any"></div>
<div class="ibuc-field"><label for="ps-z">Altitude (m)</label><input id="ps-z" type="number" value="0" step="any"></div></div>
<div class="ibuc-status ibuc-warn" id="ps-w" style="display:none"></div>
<div class="ibuc-out" id="ps-out"></div>
<div class="ibuc-steps-box"><b>How this result was calculated</b><ol id="ps-steps"></ol></div>
<svg class="ps-svg" id="ps-svg" viewBox="0 0 640 400" role="img" aria-label="Psychrometric chart with the state point"></svg>''',
 how='''<h2>How Moist Air Properties Are Calculated</h2>
<p>A psychrometric chart shows the properties of moist air at one pressure. Two independent properties fix the state point, and every other property follows. This tool uses the ASHRAE Fundamentals equations for humidity ratio, enthalpy and specific volume, with a saturation pressure correlation accurate to better than 0.1% between −40 and 60 °C.</p>
<div class="ibuc-fbox">Humidity ratio W = 0.621945 × pw ÷ (p − pw)<br>Enthalpy h = 1.006 t + W (2501 + 1.86 t) kJ/kg dry air<br>Specific volume v = 0.287042 (t + 273.15)(1 + 1.607858 W) ÷ p<br>Pressure at altitude p = 101.325 (1 − 2.25577 × 10⁻⁵ Z)^5.2559 kPa</div>
<h3>Worked example</h3>
<p>Air at 30 °C and 60% RH at sea level: saturation pressure 4.25 kPa, vapour pressure 2.55 kPa, humidity ratio 16.0 g/kg, dew point 21.4 °C, wet bulb about 23.8 °C and enthalpy about 71 kJ/kg dry air.</p>
<div class="ibuc-key"><b>Key insight:</b> any surface colder than the dew point will collect condensation. Check the dew point before specifying instrument enclosures, cable glands and cold process lines in humid plants.</div>''',
 faq=[('How do I read a psychrometric chart?','Dry bulb runs along the bottom, humidity ratio up the right side and relative humidity as curves. Find where two known values cross, then read the others at that point.'),
      ('What is the difference between wet bulb and dew point?','Wet bulb is the temperature a wetted thermometer reaches by evaporation. Dew point is where the air would start to condense if cooled. Dew point is always at or below wet bulb.'),
      ('What is enthalpy of moist air?','The heat content of the air and its water vapour per kg of dry air. The difference in enthalpy across a cooling coil gives the cooling load.'),
      ('Why does altitude matter?','Lower air pressure at altitude means more water vapour per kg of dry air at the same RH, so the humidity ratio and enthalpy change.'),
      ('What units does the tool use?','SI: °C, kPa, g/kg and kJ/kg. Multiply humidity ratio in g/kg by 7 to get grains per pound.')],
 ymal=('temperature-measurement-errors','Temperature measurement errors and how to avoid them'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)};
function ps(t){var T=t+273.15;if(t>=0){return Math.exp(-5.8002206e3/T+1.3914993-4.8640239e-2*T+4.1764768e-5*T*T-1.4452093e-8*T*T*T+6.5459673*Math.log(T))/1000}return Math.exp(-5.6745359e3/T+6.3925247-9.677843e-3*T+6.2215701e-7*T*T+2.0747825e-9*T*T*T-9.484024e-13*T*T*T*T+4.1635019*Math.log(T))/1000}
function Wf(pw,p){return 0.621945*pw/(p-pw)}
function Wwb(t,wb,p){var Ws=Wf(ps(wb),p);return ((2501-2.326*wb)*Ws-1.006*(t-wb))/(2501+1.86*t-4.186*wb)}
function dpFromPw(pw){var lo=-60,hi=100;for(var i=0;i<80;i++){var m=(lo+hi)/2;if(ps(m)>pw)hi=m;else lo=m}return (lo+hi)/2}
function wbFrom(t,W,p){var lo=-60,hi=t;for(var i=0;i<80;i++){var m=(lo+hi)/2;if(Wwb(t,m,p)>W)hi=m;else lo=m}return (lo+hi)/2}
function f(x,d){return (x<0?'−':'')+Math.abs(x).toFixed(d)}
function calc(){var t=+$('ps-t').value,m=$('ps-m').value,x=+$('ps-x').value,Z=+$('ps-z').value||0,p=101.325*Math.pow(1-2.25577e-5*Z,5.2559),w=$('ps-w');w.style.display='none';
 var pws=ps(t),pw,W;
 if(m==='rh'){if(x<0||x>100){w.textContent='Relative humidity must be 0 to 100%';w.style.display='';return}pw=x/100*pws;W=Wf(pw,p)}
 else if(m==='wb'){if(x>t){w.textContent='Wet bulb cannot be above dry bulb';w.style.display='';return}W=Wwb(t,x,p);pw=p*W/(0.621945+W)}
 else{if(x>t){w.textContent='Dew point cannot be above dry bulb';w.style.display='';return}pw=ps(x);W=Wf(pw,p)}
 if(W<0){w.textContent='These values give a negative humidity ratio. Check the inputs.';w.style.display='';return}
 var rh=pw/pws*100,dp=dpFromPw(pw),wb=wbFrom(t,W,p),h=1.006*t+W*(2501+1.86*t),v=0.287042*(t+273.15)*(1+1.607858*W)/p,rho=(1+W)/v;
 $('ps-out').innerHTML='<div class="ibuc-o main"><span>Relative humidity</span><b>'+f(rh,1)+'%</b></div><div class="ibuc-o main"><span>Dew point</span><b>'+f(dp,1)+' °C</b></div><div class="ibuc-o"><span>Wet bulb</span><b>'+f(wb,1)+' °C</b></div><div class="ibuc-o"><span>Humidity ratio</span><b>'+f(W*1000,2)+' g/kg</b></div><div class="ibuc-o"><span>Enthalpy</span><b>'+f(h,1)+' kJ/kg</b></div><div class="ibuc-o"><span>Specific volume</span><b>'+f(v,3)+' m³/kg</b></div><div class="ibuc-o"><span>Density of moist air</span><b>'+f(rho,3)+' kg/m³</b></div><div class="ibuc-o"><span>Vapour pressure</span><b>'+f(pw,3)+' kPa</b></div>';
 $('ps-steps').innerHTML=['Atmospheric pressure at '+Z+' m = '+f(p,3)+' kPa','Saturation pressure at '+t+' °C = '+f(pws,3)+' kPa','Vapour pressure pw = '+f(pw,3)+' kPa, so RH = pw ÷ pws = '+f(rh,1)+'%','W = 0.621945 × '+f(pw,3)+' ÷ ('+f(p,3)+' − '+f(pw,3)+') = '+f(W*1000,2)+' g/kg','h = 1.006 × '+t+' + '+f(W,5)+' × (2501 + 1.86 × '+t+') = '+f(h,1)+' kJ/kg'].map(function(s){return '<li>'+s+'</li>'}).join('');
 // chart
 var X0=60,Y0=360,W1=540,H1=330,tm=50,wm=30;function px(t){return X0+t/tm*W1}function py(w){return Y0-w/wm*H1}var s='';
 for(var g=0;g<=tm;g+=5)s+='<line x1="'+px(g)+'" y1="'+Y0+'" x2="'+px(g)+'" y2="'+(Y0-H1)+'" stroke="#eef1f6"/><text x="'+px(g)+'" y="'+(Y0+16)+'" font-size="11" text-anchor="middle" fill="#5b6576">'+g+'</text>';
 for(var g2=0;g2<=wm;g2+=5)s+='<line x1="'+X0+'" y1="'+py(g2)+'" x2="'+(X0+W1)+'" y2="'+py(g2)+'" stroke="#eef1f6"/><text x="'+(X0+W1+6)+'" y="'+(py(g2)+4)+'" font-size="11" fill="#5b6576">'+g2+'</text>';
 [10,20,30,40,50,60,70,80,90,100].forEach(function(r){var d='',ok=false;for(var tt=0;tt<=tm;tt+=0.5){var ww=Wf(r/100*ps(tt),p)*1000;if(ww>wm){break}d+=(d?'L':'M')+px(tt).toFixed(1)+' '+py(ww).toFixed(1)+' ';}
   s+='<path d="'+d+'" fill="none" stroke="'+(r===100?'#1e63b8':'#9fb2d6')+'" stroke-width="'+(r===100?2:1)+'"/>';var lt=Math.min(tm,r===100?28:45);var lw=Wf(r/100*ps(lt),p)*1000;if(lw<wm&&r%20===0)s+='<text x="'+(px(lt)-4)+'" y="'+(py(lw)-3)+'" font-size="10" fill="#5b6576" text-anchor="end">'+r+'%</text>'});
 if(t>=0&&t<=tm&&W*1000<=wm)s+='<line x1="'+px(dp)+'" y1="'+py(W*1000)+'" x2="'+px(t)+'" y2="'+py(W*1000)+'" stroke="#d9622b" stroke-dasharray="4 3"/><circle cx="'+px(t)+'" cy="'+py(W*1000)+'" r="6" fill="#d9622b"/><text x="'+(px(t)+8)+'" y="'+(py(W*1000)-8)+'" font-size="12" font-weight="700" fill="#d9622b">'+f(t,1)+' °C, '+f(rh,0)+'%</text>';
 s+='<text x="'+(X0+W1/2)+'" y="'+(Y0+34)+'" font-size="12" text-anchor="middle" fill="#1a2333">Dry bulb temperature (°C)</text><text x="630" y="'+(Y0-H1/2)+'" font-size="12" text-anchor="middle" fill="#1a2333" transform="rotate(90 630 '+(Y0-H1/2)+')">Humidity ratio (g/kg)</text>';
 $('ps-svg').innerHTML=s}
['ps-t','ps-m','ps-x','ps-z'].forEach(function(i){$(i).addEventListener('input',calc);$(i).addEventListener('change',calc)});
$('ps-m').addEventListener('change',function(){$('ps-x').value={rh:60,wb:24,dp:21}[$('ps-m').value];calc()});calc();})();''')

FLOW=dict(sec='process-tools',slug='flow-rate-calculator',short='Q = A × v, Volume, Mass flow',
 title='Flow Rate Calculator: Pipe Velocity, Volume and Mass Flow',
 desc='Flow rate calculator for pipes: volumetric flow from velocity and pipe diameter, volume and time, or mass flow and density, in m³/h, L/min and GPM.',
 h1='Flow Rate Calculator',
 intro='Work out the flow rate in a pipe from velocity and inside diameter, from a measured volume over time, or from mass flow and density, with the answer in every common unit.',
 pills=['Q = A × v','Volume over time','Mass flow and density','m³/h, L/min, GPM, CFM'],
 css=EX,
 tool='''<div class="ibuc-tabs"><button type="button" class="ibuc-tab on" data-m="v">Velocity and diameter</button><button type="button" class="ibuc-tab" data-m="t">Volume and time</button><button type="button" class="ibuc-tab" data-m="m">Mass flow and density</button></div>
<div class="g2">
<div class="ibuc-field" data-f="v"><label for="fr-v">Flow velocity</label><div class="tl-row" style="margin:0"><input id="fr-v" type="number" value="2" step="any" style="flex:1"><select id="fr-vu" style="width:auto"><option value="1">m/s</option><option value="0.3048">ft/s</option></select></div></div>
<div class="ibuc-field" data-f="v"><label for="fr-d">Pipe inside diameter</label><div class="tl-row" style="margin:0"><input id="fr-d" type="number" value="52.5" step="any" style="flex:1"><select id="fr-du" style="width:auto"><option value="0.001">mm</option><option value="0.0254">in</option></select></div></div>
<div class="ibuc-field" data-f="t" style="display:none"><label for="fr-q">Volume collected</label><div class="tl-row" style="margin:0"><input id="fr-q" type="number" value="200" step="any" style="flex:1"><select id="fr-qu" style="width:auto"><option value="0.001">L</option><option value="1">m³</option><option value="0.003785411784">US gal</option></select></div></div>
<div class="ibuc-field" data-f="t" style="display:none"><label for="fr-s">Time</label><div class="tl-row" style="margin:0"><input id="fr-s" type="number" value="60" step="any" style="flex:1"><select id="fr-su" style="width:auto"><option value="1">s</option><option value="60">min</option><option value="3600">h</option></select></div></div>
<div class="ibuc-field" data-f="m" style="display:none"><label for="fr-mf">Mass flow</label><div class="tl-row" style="margin:0"><input id="fr-mf" type="number" value="10000" step="any" style="flex:1"><select id="fr-mu" style="width:auto"><option value="0.000277777778">kg/h</option><option value="1">kg/s</option><option value="0.000125997881">lb/h</option></select></div></div>
<div class="ibuc-field" data-f="m" style="display:none"><label for="fr-r">Density (kg/m³)</label><input id="fr-r" type="number" value="998" step="any"></div>
<div class="ibuc-field" data-f="m t"><label for="fr-d2">Pipe inside diameter for velocity (mm, optional)</label><input id="fr-d2" type="number" value="52.5" step="any"></div>
</div>
<div class="ibuc-out" id="fr-out"></div>
<div class="ibuc-steps-box"><b>How this result was calculated</b><ol id="fr-steps"></ol></div>''',
 how='''<h2>How Flow Rate Is Calculated</h2>
<p>Volumetric flow rate is the volume of fluid passing a point per unit time. In a full pipe it equals the flow area times the average velocity. If you know the mass flow instead, divide by density.</p>
<div class="ibuc-fbox">Q = A × v, with A = π × D² ÷ 4<br>Q = V ÷ t (bucket and stopwatch)<br>Q = ṁ ÷ ρ</div>
<h3>Worked example</h3>
<p>Water at 2 m/s in a 2 in Schedule 40 pipe (inside diameter 52.5 mm): A = π × 0.0525² ÷ 4 = 0.002165 m². Q = 0.002165 × 2 = 0.00433 m³/s = 15.6 m³/h = 260 L/min = 68.6 US GPM.</p>
<h3>Typical design velocities</h3>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Service</th><th>Typical velocity</th></tr></thead><tbody><tr><td>Pump suction (water)</td><td>0.6 to 1.5 m/s</td></tr><tr><td>Pump discharge (water)</td><td>1.5 to 3 m/s</td></tr><tr><td>Gravity drain</td><td>0.5 to 1 m/s</td></tr><tr><td>Compressed air header</td><td>6 to 10 m/s</td></tr><tr><td>Saturated steam</td><td>25 to 35 m/s</td></tr></tbody></table></div>
<div class="ibuc-key"><b>Key insight:</b> always use the pipe inside diameter, not the nominal size. A 2 in Schedule 80 pipe has about 10% less flow area than Schedule 40.</div>''',
 faq=[('How do I calculate flow rate from pipe size and velocity?','Find the inside area A = π D² ÷ 4 and multiply by the average velocity: Q = A × v. Keep units consistent, for example m² and m/s for m³/s.'),
      ('How do I convert m³/h to L/min?','Multiply by 1000 and divide by 60, so 1 m³/h = 16.67 L/min.'),
      ('How do I convert mass flow to volumetric flow?','Divide mass flow by density: 10,000 kg/h of water at 998 kg/m³ is 10.02 m³/h.'),
      ('What is a good velocity for water in a pipe?','About 1 to 3 m/s for pumped water. Higher speeds raise pressure drop, noise and erosion, lower speeds let solids settle.'),
      ('What is GPM?','US gallons per minute. 1 US GPM = 3.785 L/min = 0.2271 m³/h.')],
 ymal=('actual-flow-standard-flow-normal-flow','Actual flow vs standard flow vs normal flow'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},mode='v';
function n(i){return +$(i).value||0}
function g(x){var a=Math.abs(x);return a>=1000?x.toLocaleString('en-US',{maximumFractionDigits:0}):a>=100?x.toFixed(1):a>=1?x.toFixed(2):x.toPrecision(3)}
function calc(){document.querySelectorAll('#tl-app [data-f]').forEach(function(e){e.style.display=e.getAttribute('data-f').split(' ').indexOf(mode)>-1?'':'none'});
 var Q,D,v,st=[];
 if(mode==='v'){v=n('fr-v')*n('fr-vu');D=n('fr-d')*n('fr-du');var A=Math.PI*D*D/4;Q=A*v;st=['A = π × '+g(D)+'² ÷ 4 = '+A.toExponential(4).replace('e',' × 10^')+' m²','Q = A × v = '+A.toExponential(4).replace('e',' × 10^')+' × '+g(v)+' = '+Q.toExponential(4).replace('e',' × 10^')+' m³/s']}
 else{if(mode==='t'){Q=n('fr-q')*n('fr-qu')/(n('fr-s')*n('fr-su'));st=['Q = V ÷ t = '+g(n('fr-q')*n('fr-qu'))+' m³ ÷ '+g(n('fr-s')*n('fr-su'))+' s = '+Q.toExponential(4).replace('e',' × 10^')+' m³/s']}
  else{var mf=n('fr-mf')*n('fr-mu'),r=n('fr-r');Q=r?mf/r:0;st=['Q = ṁ ÷ ρ = '+g(mf)+' kg/s ÷ '+g(r)+' kg/m³ = '+Q.toExponential(4).replace('e',' × 10^')+' m³/s']}
  D=n('fr-d2')/1000;v=D?Q/(Math.PI*D*D/4):0;if(D)st.push('Velocity in '+g(D*1000)+' mm bore = Q ÷ A = '+g(v)+' m/s')}
 if(!isFinite(Q))Q=0;
 var U=[['m³/h',3600],['L/min',60000],['L/s',1000],['US GPM',15850.3231],['ft³/min (CFM)',2118.88],['m³/s',1],['bbl/day',543439.65]];
 $('fr-out').innerHTML=U.map(function(u,i){return '<div class="ibuc-o'+(i<2?' main':'')+'"><span>'+u[0]+'</span><b>'+g(Q*u[1])+'</b></div>'}).join('')+(v?'<div class="ibuc-o"><span>Velocity</span><b>'+g(v)+' m/s ('+g(v/0.3048)+' ft/s)</b></div>':'');
 st.push('Converted: '+g(Q*3600)+' m³/h = '+g(Q*60000)+' L/min = '+g(Q*15850.3231)+' US GPM');
 $('fr-steps').innerHTML=st.map(function(s){return '<li>'+s+'</li>'}).join('')}
document.querySelectorAll('#tl-app .ibuc-tab').forEach(function(b){b.addEventListener('click',function(){mode=b.getAttribute('data-m');document.querySelectorAll('#tl-app .ibuc-tab').forEach(function(x){x.classList.toggle('on',x===b)});calc()})});
document.querySelectorAll('#tl-app input, #tl-app select').forEach(function(e){e.addEventListener('input',calc);e.addEventListener('change',calc)});calc();})();''')
MECH=[GAL,BOLT]; PROC=[PSY,FLOW]
