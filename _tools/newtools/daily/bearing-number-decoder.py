from tools_logic import CSS
import json
# Sources opened 2026-12-28:
# Coolen Bearings, bearing nomenclature (type digits, bore rules: last digit for 1 to 9 mm, 00 01 02 03 = 10 12 15 17, x5 for 20 to 480 mm, slash for 500 mm and up)
# TFL Bearing, SKF bearing designation (uncoded bore under 10 mm or 500 mm and up, 62/22 62/28 62/32 per ISO 15, suffixes 2Z 2RS1 2RSH 2RZ J M TN9 C2 CN C3 C4 C5 K K30 W33 N NR)
# Partmatch SKF suffix decoder (RS1 one side, 2 = both sides, RZ, RSH, C1 to C5, P5 P6, A 30 deg, B 40 deg, E)
# Tameson bearing part numbers (type codes incl. QJ, diameter series order 7 8 9 0 1 2 3 4, ACD 25 deg, CD 15 deg, NSK DD DU)
# NSK bearing designations (series 60 62 63 etc), Peer 6200 series PDF and igus dimension table (6200 to 6210, 62/22 62/28 62/32),
# NTN SNR deep groove catalogue (6001 to 6007, 6300 to 6305), Timken (6000, 6300), igus (6008 to 6010, 6306 to 6310), all agree.
DIM={'60':[(10,26,8),(12,28,8),(15,32,9),(17,35,10),(20,42,12),(25,47,12),(30,55,13),(35,62,14),(40,68,15),(45,75,16),(50,80,16)],
     '62':[(10,30,9),(12,32,10),(15,35,11),(17,40,12),(20,47,14),(25,52,15),(30,62,16),(35,72,17),(40,80,18),(45,85,19),(50,90,20)],
     '63':[(10,35,11),(12,37,12),(15,42,13),(17,47,14),(20,52,15),(25,62,17),(30,72,19),(35,80,21),(40,90,23),(45,100,25),(50,110,27)]}
EXTRA=[('62/22',22,50,14),('62/28',28,58,16),('62/32',32,65,17)]
ROWS=[]
for s in ('60','62','63'):
    for i,(d,D,B) in enumerate(DIM[s]): ROWS.append((s+'%02d'%i,d,D,B))
ROWS+=EXTRA
TROWS=''.join(f'<tr data-n="{n}"><td><b>{n}</b></td><td>{d}</td><td>{D}</td><td>{B}</td></tr>' for n,d,D,B in sorted(ROWS,key=lambda r:(r[1],r[0])))
DATA=json.dumps({n:[d,D,B] for n,d,D,B in ROWS})
B_='https://www.instrumentationblog.in/tools/'
PRE=[('6205-2RS C3','6205 2RS C3'),('6305ZZ','6305 ZZ'),('608-2RSH','608 2RSH'),('62/22-2Z','62/22 2Z'),('22210 EK','22210 EK'),('NU 210 E','NU 210 E'),('7205 BEP','7205 BEP'),('51105','51105')]
PBTN=''.join(f'<button type="button" class="tl-btn" data-v="{v}">{l}</button>' for v,l in PRE)
T=dict(sec='mechanical-charts',slug='bearing-number-decoder',short='Type, series, bore code, seals and C3 clearance',
 title='Bearing Number Decoder: Bore Code, Series and Suffixes',
 desc='Free bearing number decoder: type in a bearing number like 6205 2RS C3 to get the bearing type, series, bore size, OD, width and suffix meanings.',
 h1='Bearing Number Decoder',
 intro='Type a rolling bearing number as it is printed on the ring or box. The decoder splits it into the type code, the dimension series, the bore code and the suffixes, then shows the bore, outside diameter and width for common deep groove sizes.',
 pills=['Bore code rules','Seal and shield suffixes','C2 to C5 clearance','60, 62, 63 series sizes'],
 test="document.getElementById('brg-type').textContent==='Single row deep groove ball bearing' && document.getElementById('brg-bore').textContent==='25 mm' && document.getElementById('brg-od').textContent==='52 mm' && document.getElementById('brg-w').textContent==='15 mm' && document.querySelectorAll('#brg-sx li').length===2 && document.querySelector('#brg-tab tr.brg-cur td').textContent==='6205'",
 css=CSS+'''
.ibuc .brg-in{display:flex;gap:10px;flex-wrap:wrap;align-items:flex-end}
.ibuc .brg-in .ibuc-field{flex:1 1 240px}
.ibuc .brg-in input{width:100%;font:700 18px Consolas,Menlo,monospace;letter-spacing:.5px}
.ibuc .brg-pre{flex-wrap:wrap;margin-top:10px}
.ibuc .brg-parts{display:flex;flex-wrap:wrap;gap:6px;margin:14px 0}
.ibuc .brg-parts span{border-radius:10px;padding:6px 10px;font:700 15px Consolas,Menlo,monospace;background:#e8eefb;color:#13275e}
.ibuc .brg-parts span small{display:block;font:600 11px Arial,sans-serif;color:#4a5a7a}
.ibuc .brg-parts span.brg-p2{background:#e3f4e8;color:#14532d}
.ibuc .brg-parts span.brg-p3{background:#fff1dc;color:#7a4a00}
.ibuc .brg-parts span.brg-p4{background:#f3e6fb;color:#5b2380}
.ibuc .brg-parts span.brg-bad{background:#fde2e2;color:#8a1c1c}
.ibuc #brg-sx{margin:6px 0 0 18px;padding:0}
.ibuc #brg-sx li{margin:3px 0}
.ibuc #brg-tab tr.brg-cur td{background:#fff4e0;font-weight:700}
.ibuc .brg-err{color:#8a1c1c;font-weight:700}''',
 tool='''<div class="brg-in"><div class="ibuc-field"><label for="brg-n">Bearing number</label><input id="brg-n" type="text" value="6205-2RS C3" autocomplete="off" spellcheck="false"></div></div>
<div class="tl-row brg-pre"><span class="tl-small">Examples:</span>'''+PBTN+'''</div>
<div class="brg-parts" id="brg-parts"></div>
<p class="brg-err" id="brg-err"></p>
<div class="ibuc-out"><div class="ibuc-o main"><span>Bearing type</span><b id="brg-type"></b></div><div class="ibuc-o main"><span>Bore d</span><b id="brg-bore"></b></div><div class="ibuc-o"><span>Outside diameter D</span><b id="brg-od"></b></div><div class="ibuc-o"><span>Width B</span><b id="brg-w"></b></div><div class="ibuc-o"><span>Series</span><b id="brg-ser"></b></div></div>
<div class="ibuc-steps-box"><b>Suffixes</b><ul id="brg-sx"></ul></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="brg-steps"></ol></div>
<h3 style="margin-top:18px">Deep groove ball bearing sizes, 60, 62 and 63 series (mm)</h3>
<div class="ibuc-field" style="max-width:320px"><label for="brg-q">Search the table (number or bore)</label><input id="brg-q" type="search" placeholder="for example 6304 or 25"></div>
<div class="ibuc-tw"><table class="ibuc-t" id="brg-tab"><thead><tr><th>Bearing</th><th>Bore d</th><th>OD D</th><th>Width B</th></tr></thead><tbody>'''+TROWS+'''</tbody></table></div>''',
 how='''<h2>How to Read a Bearing Number</h2>
<p>Most metric rolling bearings follow the ISO designation scheme used by SKF, NSK, FAG, NTN, Koyo and Timken. The number has three parts: a basic designation (type, dimension series and bore code), and then suffixes for seals, cage, clearance and precision. A prefix in front, such as NU or QJ, names some bearing types.</p>
<h3>1. Type code</h3>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Code</th><th>Bearing type</th><th>Example</th></tr></thead><tbody>
<tr><td>0 or 3 (4 digit 32, 33)</td><td>Double row angular contact ball</td><td>3205</td></tr>
<tr><td>1 (or 4 digit 22, 23)</td><td>Self aligning ball</td><td>1205, 2205</td></tr>
<tr><td>2</td><td>Spherical roller (and spherical roller thrust)</td><td>22210</td></tr>
<tr><td>3 (5 digit)</td><td>Tapered roller</td><td>30205</td></tr>
<tr><td>4</td><td>Double row deep groove ball</td><td>4205</td></tr>
<tr><td>5</td><td>Thrust ball</td><td>51105</td></tr>
<tr><td>6</td><td>Single row deep groove ball</td><td>6205</td></tr>
<tr><td>7</td><td>Single row angular contact ball</td><td>7205</td></tr>
<tr><td>8</td><td>Cylindrical roller thrust</td><td>81105</td></tr>
<tr><td>N, NU, NJ, NUP, NN</td><td>Cylindrical roller (flange layout differs)</td><td>NU 210</td></tr>
<tr><td>QJ</td><td>Four point contact ball</td><td>QJ 210</td></tr>
</tbody></table></div>
<h3>2. Series and bore code</h3>
<p>The digits after the type are the dimension series (width and diameter series), then two digits for the bore. The diameter series runs 7, 8, 9, 0, 1, 2, 3, 4 from the smallest to the largest outside diameter for the same bore, so a 6305 is bigger and stronger than a 6205, which is bigger than a 6005.</p>
<div class="ibuc-fbox">Bore code 00 = 10 mm, 01 = 12 mm, 02 = 15 mm, 03 = 17 mm<br>Bore code 04 to 96: bore d = code &times; 5 mm<br>Under 10 mm or 500 mm and up: bore written in mm (608 = 8 mm, 511/530 = 530 mm)<br>22, 28 and 32 mm: written after a slash (62/22 = 22 mm)</div>
<h3>Worked example</h3>
<p>Take 6205 2RS C3. The 6 is a single row deep groove ball bearing. The 2 is diameter series 2 (the 62 series). The bore code 05 gives 5 &times; 5 = 25 mm. The catalogue size of a 6205 is 25 &times; 52 &times; 15 mm. 2RS means a rubber contact seal on both sides, and C3 means internal clearance greater than normal. This is the default in the tool above.</p>
<h3>3. Common suffixes</h3>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Suffix</th><th>Meaning</th></tr></thead><tbody>
<tr><td>Z, ZZ or 2Z</td><td>Metal shield on one side, or on both sides</td></tr>
<tr><td>RS, RS1, RSH; 2RS, 2RS1, 2RSH</td><td>Rubber (NBR) contact seal on one side; a leading 2 means both sides</td></tr>
<tr><td>RZ, 2RZ</td><td>Non contact (low friction) rubber seal</td></tr>
<tr><td>DU, DD (NSK)</td><td>Contact seal on one side, both sides</td></tr>
<tr><td>C2, CN, C3, C4, C5</td><td>Internal clearance: less than normal, normal, then increasingly greater than normal</td></tr>
<tr><td>K, K30</td><td>Tapered bore, taper 1:12 or 1:30</td></tr>
<tr><td>N, NR</td><td>Snap ring groove in the outer ring; NR with the snap ring fitted</td></tr>
<tr><td>J, M, TN9 or P</td><td>Pressed steel cage, machined brass cage, glass fibre reinforced PA66 cage</td></tr>
<tr><td>B, A, ACD, CD</td><td>Angular contact angle 40, 30, 25, 15 degrees</td></tr>
<tr><td>P6, P5</td><td>Tolerance classes tighter than normal</td></tr>
</tbody></table></div>
<div class="ibuc-key"><b>Key insight:</b> C3 is the normal choice for electric motors and pumps, because a tight shaft fit and a warm inner ring both eat into clearance. When you replace a motor bearing, keep the same clearance suffix as the old one.</div>
<p>Suffix letters vary between makers, so check the maker's catalogue for anything the decoder marks as unknown. For shaft and housing fits use the <a href="'''+B_+'''mechanical-charts/iso-tolerance-fits-calculator/">ISO tolerance and fits calculator</a>, and for the housing cap screws use the <a href="'''+B_+'''mechanical-charts/bolt-torque-chart/">bolt torque chart</a>.</p>''',
 faq=[('What does 6205 mean on a bearing?','6 is a single row deep groove ball bearing, 2 is the diameter series and 05 is the bore code, 5 times 5 = 25 mm. A 6205 measures 25 mm bore, 52 mm outside diameter and 15 mm width.'),
      ('How do I find the bore size from a bearing number?','Take the last two digits of the basic number. 00 = 10 mm, 01 = 12 mm, 02 = 15 mm, 03 = 17 mm, and from 04 upward multiply by 5. Bores under 10 mm are written directly, as in 608 = 8 mm.'),
      ('What is the difference between ZZ and 2RS?','ZZ (or 2Z) has a metal shield on both sides that does not touch the inner ring. 2RS has a rubber contact seal on both sides that keeps out dust and water better but adds a little friction.'),
      ('What does C3 mean on a bearing?','C3 means the internal radial clearance is greater than normal (CN). It allows for an interference fit and heat, which is why it is common in electric motors.'),
      ('What is the difference between 6005, 6205 and 6305?','All three have a 25 mm bore. The 6005 is 47 mm OD, the 6205 is 52 mm and the 6305 is 62 mm, so load capacity rises from the 60 to the 62 to the 63 series.')],
 ymal=('vfd-motor-bearing-currents','Bearing currents in VFD motors'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},DIM='''+DATA+r''';
var TY={'0':'Double row angular contact ball bearing','1':'Self aligning ball bearing','2':'Spherical roller bearing','3':'Tapered roller bearing','4':'Double row deep groove ball bearing','5':'Thrust ball bearing','6':'Single row deep groove ball bearing','7':'Single row angular contact ball bearing','8':'Cylindrical roller thrust bearing'};
var PF={NNU:'Double row cylindrical roller bearing (NNU)',NN:'Double row cylindrical roller bearing (NN)',NUP:'Cylindrical roller bearing, NUP (ribs on outer ring, inner rib and loose flange)',NU:'Cylindrical roller bearing, NU (ribs on outer ring only)',NJ:'Cylindrical roller bearing, NJ (one rib on the inner ring)',NF:'Cylindrical roller bearing, NF (one rib on the outer ring)',N:'Cylindrical roller bearing, N (ribs on inner ring only)',QJ:'Four point contact ball bearing'};
var SX=[['TN9','cage: glass fibre reinforced PA66 (polyamide)'],['2RSH','seal: rubber (NBR) contact seals on both sides'],['2RS1','seal: rubber (NBR) contact seals on both sides'],['2RS2','seal: FKM contact seals on both sides'],['2RSL','seal: low friction rubber seals on both sides'],['K30','bore: tapered, taper 1:30'],['W33','outer ring: annular groove and 3 lubrication holes'],
['2RS','seal: rubber contact seals on both sides'],['2RZ','seal: non contact rubber seals on both sides'],['RSH','seal: rubber (NBR) contact seal on one side'],['RS1','seal: rubber (NBR) contact seal on one side'],['RS2','seal: FKM contact seal on one side'],['RSL','seal: low friction rubber seal on one side'],['ACD','contact angle 25 degrees'],
['2Z','shield: metal shields on both sides'],['ZZ','shield: metal shields on both sides'],['RS','seal: rubber contact seal on one side'],['RZ','seal: non contact rubber seal on one side'],['DD','seal: contact seals on both sides (NSK)'],['DU','seal: contact seal on one side (NSK)'],['NR','outer ring: snap ring groove with snap ring fitted'],
['C1','clearance C1: smaller than C2'],['C2','clearance C2: smaller than normal'],['C3','clearance C3: greater than normal'],['C4','clearance C4: greater than C3'],['C5','clearance C5: greater than C4'],['CN','clearance CN: normal'],['P6','tolerance class P6: tighter than normal'],['P5','tolerance class P5: tighter than P6'],['CD','contact angle 15 degrees'],
['Z','shield: metal shield on one side'],['N','outer ring: snap ring groove'],['K','bore: tapered, taper 1:12'],['J','cage: pressed steel'],['M','cage: machined brass'],['E','internal design: E, optimised or extra capacity'],['B','contact angle 40 degrees'],['A','contact angle 30 degrees'],['P','cage: glass fibre reinforced polyamide (SKF P)']];
function boreOf(code){var c=parseInt(code,10);if(code==='00')return 10;if(code==='01')return 12;if(code==='02')return 15;if(code==='03')return 17;return c*5}
function decode(raw){var s=raw.toUpperCase().replace(/^\s+|\s+$/g,''),r={parts:[],sx:[],st:[],unk:[]};
 if(!s){r.err='Enter a bearing number';return r}
 var m=s.match(/^(NNU|NN|NUP|NU|NJ|NF|N|QJ)\s*(\d{3,5})(.*)$/),pre='',dg,slash=null,rest;
 if(m){pre=m[1];dg=m[2];rest=m[3]}
 else{m=s.match(/^(\d{2,5})(?:\/(\d{1,4}))?(.*)$/);if(m&&m[1].length<3&&!m[2])m=null;if(!m){r.err='The number must start with digits or a type prefix such as NU or QJ';return r}dg=m[1];slash=m[2]||null;rest=m[3]}
 if(!pre&&dg.length>=5&&dg.substring(0,2)==='16'){r.err='16 series (narrow deep groove) numbers are not decoded here, check the maker catalogue';return r}
 var ty,ser,bore,bc='';
 if(pre){ty=PF[pre];ser=dg.substring(0,dg.length-2);bc=dg.substring(dg.length-2);bore=boreOf(bc);r.parts.push([pre,'type','']);r.st.push('Prefix '+pre+': '+ty)}
 else{ty=TY[dg.charAt(0)];if(dg.length===4&&!slash&&dg.charAt(0)==='2')ty='Self aligning ball bearing (series 22 or 23)';if(dg.length===4&&!slash&&dg.charAt(0)==='3')ty='Double row angular contact ball bearing (series 32 or 33)';if(!ty){r.err='Unknown type digit '+dg.charAt(0);return r}r.parts.push([dg.charAt(0),'type','']);r.st.push('First digit '+dg.charAt(0)+': '+ty);
  if(slash){ser=dg.substring(1);bore=parseInt(slash,10);r.st.push('Bore written after the slash: '+bore+' mm')}
  else if(dg.length===3){ser=dg.charAt(1);bore=parseInt(dg.charAt(2),10);r.st.push('3 digit number: the last digit is the bore in mm, so d = '+bore+' mm')}
  else{ser=dg.substring(1,dg.length-2);bc=dg.substring(dg.length-2)}}
 if(bc){bore=boreOf(bc);var cn=parseInt(bc,10);r.st.push(cn<4?'Bore code '+bc+' is a fixed code: d = '+bore+' mm':'Bore code '+bc+': d = '+cn+' × 5 = '+bore+' mm')}
 r.parts.push([ser,'series','brg-p2']);r.parts.push([slash?'/'+slash:(bc||String(bore)),'bore','brg-p3']);
 var ds=ser.charAt(ser.length-1);r.ser=(pre?pre:dg.charAt(0))+ser+' (diameter series '+ds+')';
 r.st.push('Series '+ser+': diameter series '+ds+(ser.length>1?', width or height series '+ser.charAt(0):'')+'; diameter series run 7, 8, 9, 0, 1, 2, 3, 4 from small to large OD');
 r.ty=ty;r.bore=bore;r.thr=!pre&&(dg.charAt(0)==='5'||dg.charAt(0)==='8'||(dg.charAt(0)==='3'&&dg.length===5));
 var key=(!pre&&dg.charAt(0)==='6')?(slash?dg+'/'+slash:dg):'';r.key=DIM[key]?key:'';
 var t=rest.replace(/[\s\-\/.]+/g,''),i=0,guard=0;
 while(i<t.length&&guard<40){guard++;var hit=null;for(var k=0;k<SX.length;k++){var c=SX[k][0];if(t.substr(i,c.length)===c){if((c==='A'||c==='B'||c==='CD'||c==='ACD')&&dg.charAt(0)!=='7'&&!pre)continue;hit=SX[k];break}}
  if(hit){r.sx.push(hit);r.parts.push([hit[0],'suffix','brg-p4']);i+=hit[0].length}else{var u=t.charAt(i);while(i+1<t.length&&/[A-Z0-9]/.test(t.charAt(i+1))&&!SX.some(function(q){return t.substr(i+1,q[0].length)===q[0]}))u+=t.charAt(++i);r.unk.push(u);r.parts.push([u,'unknown','brg-bad']);i++}}
 return r}
function draw(){var r=decode($('brg-n').value);$('brg-err').textContent=r.err||'';
 if(r.err){$('brg-parts').innerHTML='';['brg-type','brg-bore','brg-od','brg-w','brg-ser'].forEach(function(x){$(x).textContent='?'});$('brg-sx').innerHTML='';$('brg-steps').innerHTML='';mark('');return}
 $('brg-parts').innerHTML=r.parts.map(function(p){return '<span class="'+p[2]+'">'+p[0]+'<small>'+p[1]+'</small></span>'}).join('');
 $('brg-type').textContent=r.ty;$('brg-bore').textContent=r.bore+' mm';$('brg-ser').textContent=r.ser;
 var d=r.key?DIM[r.key]:null;$('brg-od').textContent=d?d[1]+' mm':'see catalogue';$('brg-w').textContent=d?d[2]+' mm':'see catalogue';
 if(d)r.st.push('Table lookup '+r.key+': '+d[0]+' × '+d[1]+' × '+d[2]+' mm (bore × OD × width)');else r.st.push('OD and width are listed here for the 60, 62 and 63 deep groove series up to 50 mm bore');
 var L=r.sx.map(function(x){return '<li><b>'+x[0]+'</b>: '+x[1]+'</li>'});if(!r.thr&&!r.sx.some(function(x){return /^C[1-5N]$/.test(x[0])}))L.push('<li>No clearance suffix: normal clearance (CN)</li>');
 r.unk.forEach(function(u){L.push('<li class="brg-err">'+u+': not in this decoder, check the maker catalogue</li>')});
 if(!L.length)L.push('<li>No suffix: standard open bearing</li>');$('brg-sx').innerHTML=L.join('');$('brg-steps').innerHTML=r.st.map(function(x){return '<li>'+x+'</li>'}).join('');mark(r.key)}
function mark(k){Array.prototype.forEach.call($('brg-tab').querySelectorAll('tbody tr'),function(tr){tr.className=tr.getAttribute('data-n')===k?'brg-cur':''})}
function filt(){var q=$('brg-q').value.replace(/\s+/g,'').toUpperCase();Array.prototype.forEach.call($('brg-tab').querySelectorAll('tbody tr'),function(tr){tr.style.display=!q||tr.getAttribute('data-n').indexOf(q)===0||tr.children[1].textContent===q?'':'none'})}
$('brg-n').addEventListener('input',draw);$('brg-q').addEventListener('input',filt);
Array.prototype.forEach.call(document.querySelectorAll('.brg-pre .tl-btn'),function(b){b.addEventListener('click',function(){$('brg-n').value=b.getAttribute('data-v');draw()})});
draw();})();''')
