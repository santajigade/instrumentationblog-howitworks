from tools_logic import CSS
import json
F1={'A':'Grid and distribution systems','B':'Power transmission and auxiliary power supply','C':'Instrumentation and control systems','D':'Instrumentation and control systems',
'E':'Conventional fuel supply and residues disposal','F':'Handling of nuclear equipment','G':'Water supply and disposal','H':'Conventional heat generation','J':'Nuclear heat generation',
'K':'Nuclear auxiliary systems','L':'Steam, water, gas cycles','M':'Main machine sets','N':'Process energy supply for external users (for example district heating)','P':'Cooling water systems',
'Q':'Auxiliary systems','R':'Gas generation and treatment','S':'Ancillary systems','T':'Blocked (not used)','U':'Structures','V':'Blocked (not used)','W':'Renewable energy plants, solar systems',
'X':'Heavy machinery (not main machine sets)','Y':'Blocked (not used)','Z':'Workshop and office equipment'}
F2={'LA':'Feedwater system','LB':'Steam system','LC':'Condensate system','LF':'Common installations for steam, water, gas cycles',
'HA':'Pressure system (boiler)','HN':'Flue gas exhaust',
'MA':'Steam turbine plant','MB':'Gas turbine plant','MK':'Generator plant','MM':'Compressor plant','MP':'Common installations for main machine sets',
'GA':'Raw water supply','GC':'Water treatment system','GH':'Water distribution system','GK':'Drinking water supply','GN':'Process drains treatment',
'PA':'Circulating (main cooling) water system','PE':'Service (secondary cooling) water system for secured area','PF':'Treatment system for service water, secured area',
'PG':'Closed cooling water system for conventional area','PH':'Treatment system for closed cooling water, conventional area','PJ':'Closed cooling water system for secured area',
'PK':'Treatment system for closed cooling water, secured area','PM':'Closed cooling water system for transformers','PS':'Cooling tower blowdown system','PU':'Common equipment for cooling water system',
'PV':'Lubricant supply (cooling water systems)','PW':'Sealing fluid supply (cooling water systems)','PX':'Fluid supply for control and protection equipment','PY':'Control and protection equipment',
'QC':'Central chemical supply','QE':'General compressed air and carrier air supply','QF':'General control air supply','QG':'Central gas supply for closed gas cycles','QH':'Auxiliary steam generating system',
'QJ':'Central gas supply, also inert gas','QK':'Chilled water system for conventional area','QL':'Feedwater, steam, condensate cycle of auxiliary steam generating system','QM':'Air humidifying system',
'QS':'Central oil supply and disposal system','QU':'Sampling system for conventional area',
'BA':'Power transmission',
'CA':'Protective interlocks','CB':'Functional group control','CE':'Annunciation','CF':'Measurement, recording','CH':'Protection','CJ':'Unit coordination level','CK':'Process computer',
'CN':'Cubicles','CR':'Control equipment','CW':'Control rooms','CY':'Communication equipment'}
F3={'LAB':'Feedwater piping','LAC':'Feedwater pump system','LAE':'HP desuperheating spray','LBA':'Main steam piping','LBB':'Hot reheat piping','LBC':'Cold reheat piping','LCB':'Condensate pump system',
'HAC':'Economizer','HAD':'Evaporator','HAH':'HP superheater','HNA':'Flue gas ducting','HNE':'Smoke stack','MKA':'Generator','MKD':'Generator bearings','MBV':'Lubricant supply system (gas turbine)',
'PAC':'Circulating water pump system','QEA':'Central compressed air generation','QFA':'Central control air generation (instrument air)'}
A1={'A':'Mechanical equipment','B':'Mechanical equipment','C':'Direct measuring circuits','D':'Closed loop control circuits','E':'Analog and binary signal conditioning','F':'Indirect measuring circuits',
'G':'Electrical equipment','H':'Subassemblies of main and heavy machinery (only with F1 = M or X)','J':'Nuclear assemblies'}
A2={'AA':'Valves, dampers and similar','AB':'Isolating elements, air locks','AC':'Heat exchangers','AE':'Turning, driving, lifting gear','AH':'Heating, cooling, air conditioning units','AN':'Compressor units, fans',
'AP':'Pump units','AT':'Cleaning, drying, filtering, separating equipment','AV':'Combustion equipment','BB':'Storage equipment (tanks)','BN':'Jet pumps, ejectors, injectors','BP':'Flow restrictors, limiters, orifices',
'BR':'Piping, ductwork, chutes','BS':'Silencers','CE':'Measuring circuit: electrical variables','CF':'Measuring circuit: flow, rate','CG':'Measuring circuit: distance, length, position','CL':'Measuring circuit: level',
'CM':'Measuring circuit: moisture, humidity','CP':'Measuring circuit: pressure','CS':'Measuring circuit: velocity, speed','CT':'Measuring circuit: temperature','CY':'Measuring circuit: vibration, expansion',
'DF':'Control loop: flow, rate','DL':'Control loop: level','DP':'Control loop: pressure','DT':'Control loop: temperature','GA':'Junction boxes and cable penetrations','GH':'Electrical and I&amp;C installation units','GS':'Switchgear equipment'}
B1={'-':'Electrical components','E':'Electrical components','K':'Mechanical components','M':'Mechanical components','Q':'Instrumentation and control components (non electrical)','X':'Signal origin','Y':'Signal application','Z':'Gated signal'}
B2={'KA':'Gate valves, globe valves, dampers, cocks, rupture disks, orifices','KB':'Gates, doors, dam boards','KP':'Pumps','KT':'Cleaning machines, dryers, separators, filters','MK':'Clutches, couplings','MM':'Engines',
'QB':'Sensors','QH':'Signalling devices','QN':'Controllers, flybolt governor','QP':'Measuring instruments, testing equipment','QR':'Instrument piping','QT':'Thermowells and pockets','ZA':'Gated signal for alarm','ZT':'Gated signal for shut down',
'-M':'Motors','-P':'Measuring instruments (electrical)'}
DATA=json.dumps(dict(F1=F1,F2=F2,F3=F3,A1=A1,A2=A2,B1=B1,B2=B2))
REF=''.join(f'<tr><td>{lv}</td><td><b>{k}</b></td><td>{v}</td></tr>' for lv,d in [('F1 main group',F1),('F1 F2 group',F2),('F1 F2 F3 subgroup',F3),('A1 equipment main group',A1),('A1 A2 equipment group',A2),('B1 component main group',B1),('B1 B2 component group',B2)] for k,v in d.items())

T=dict(sec='instrument-tags',slug='kks-code-decoder',short='Power plant KKS breakdown, Function keys',
 title='KKS Code Decoder: Power Plant Identification System',
 desc='Free KKS code decoder: paste a power plant KKS code and see its plant, system, equipment unit and component parts with the function and equipment key meanings.',
 h1='KKS Code Decoder',
 intro='Type or paste a KKS code from a power plant drawing, tag plate or DCS point name. The decoder splits it into the four breakdown levels and explains every letter group: function key, equipment unit key and component key.',
 pills=['4 breakdown levels','Function key letters','Equipment unit key','Component key'],
 test="document.getElementById('kk-sys').textContent.indexOf('Circulating water pump system')>=0 && document.getElementById('kk-cmp').textContent.indexOf('Motors')>=0 && document.getElementById('kk-ok').textContent==='Valid KKS format'",
 css=CSS+'''
.ibuc .kk-in{font-family:Consolas,Menlo,monospace;font-size:18px;letter-spacing:.5px}
.ibuc .kk-parts{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0 14px}
.ibuc .kk-parts span{border-radius:10px;padding:6px 10px;font:700 17px Consolas,Menlo,monospace;border:2px solid}
.ibuc .kk-l0{background:#f1f1f1;border-color:#bbb;color:#333}.ibuc .kk-l1{background:#eaf2fe;border-color:#9fb2d6;color:#13275e}
.ibuc .kk-l2{background:#e8f7ef;border-color:#9ed3b4;color:#14532d}.ibuc .kk-l3{background:#fff4e0;border-color:#f0c987;color:#7c4a03}
.ibuc .kk-parts small{display:block;font:600 11px system-ui,sans-serif;opacity:.8}
.ibuc .kk-bad{color:#8a1c1c !important}
.ibuc #kk-dec td:first-child{white-space:nowrap}''',
 tool='''<div class="ibuc-field"><label for="kk-in">KKS code</label><input type="text" id="kk-in" class="kk-in" value="1 0PAC01 AP001B -M01" autocomplete="off" spellcheck="false"></div>
<div class="tl-ex">Examples: <button type="button" data-k="1 0PAC01 AP001B -M01">1 0PAC01 AP001B -M01</button><button type="button" data-k="2 MBV10 AP005 M01">2 MBV10 AP005 M01</button><button type="button" data-k="1 LAB10 AP001 KP01">1 LAB10 AP001 KP01</button><button type="button" data-k="1 HAH10 CT001 QT01">1 HAH10 CT001 QT01</button><button type="button" data-k="QFA10 BB001">QFA10 BB001</button></div>
<div class="kk-parts" id="kk-parts"></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Format check</span><b id="kk-ok"></b></div><div class="ibuc-o"><span>System (level 1)</span><b id="kk-sys"></b></div><div class="ibuc-o"><span>Equipment unit (level 2)</span><b id="kk-eq"></b></div><div class="ibuc-o"><span>Component (level 3)</span><b id="kk-cmp"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="kk-steps"></ol></div>
<div class="ibuc-tw"><table class="ibuc-t" id="kk-dec"></table></div>
<h3 style="margin-top:18px">KKS key letter lookup</h3>
<div class="ibuc-field"><label for="kk-q">Search codes or words</label><input type="text" id="kk-q" placeholder="for example AP, pump, feedwater, CT" autocomplete="off"></div>
<div class="ibuc-tw" style="max-height:420px"><table class="ibuc-t" id="kk-ref"><thead><tr><th>Key</th><th>Code</th><th>Meaning</th></tr></thead><tbody>'''+REF+'''</tbody></table></div>''',
 how='''<h2>How a KKS Code Is Built</h2>
<p>KKS (Kraftwerk Kennzeichensystem) is the identification system for power plants published by VGB PowerTech. It is used on drawings, equipment tag plates and DCS point names in thermal, combined cycle, hydro and nuclear plants, and many Indian and Middle East power projects specify it in place of ISA style tags.</p>
<p>A process related KKS code has up to four breakdown levels, read from left to right. Letters (A) are Roman capitals except I and O, numbers (N) are Arabic digits.</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Level</th><th>Name</th><th>Data characters</th><th>Example</th></tr></thead><tbody>
<tr><td>0</td><td>Total plant</td><td>G (A or N), may be omitted</td><td>1</td></tr>
<tr><td>1</td><td>System code (function key)</td><td>F0 (N, optional prefix), F1 F2 F3 (A A A), FN (N N)</td><td>0PAC01</td></tr>
<tr><td>2</td><td>Equipment unit code</td><td>A1 A2 (A A), AN (N N N), A3 (A, optional)</td><td>AP001B</td></tr>
<tr><td>3</td><td>Component code</td><td>B1 B2 (A A, B1 may be a minus sign for electrical), BN (N N)</td><td>&minus;M01</td></tr>
</tbody></table></div>
<div class="ibuc-fbox">KKS = G &nbsp; F0 F1 F2 F3 FN FN &nbsp; A1 A2 AN AN AN A3 &nbsp; B1 B2 BN BN<br>Level 0 &nbsp;|&nbsp; Level 1 system &nbsp;|&nbsp; Level 2 equipment unit &nbsp;|&nbsp; Level 3 component</div>
<h3>Worked example</h3>
<p>Take the code <b>1 0PAC01 AP001B &minus;M01</b>. The 1 is the total plant (unit 1). In the system code, 0 is the prefix number, P is the main group Cooling water systems, PA is the circulating (main cooling) water system and PAC is the circulating water pump system, numbered 01. In the equipment unit code, A is mechanical equipment, AP is a pump unit, 001 is its number and B is the additional code (pump B). The component code &minus;M01 is electrical component M, a motor, number 01. So the code reads: unit 1, circulating water pump system 01, pump unit 001 B, motor 01. The decoder above shows exactly this as its default result.</p>
<h3>How KKS differs from ISA tags</h3>
<p>An ISA 5.1 tag such as PT 101 describes the measured variable and the function of one instrument. KKS describes where an item sits in the plant hierarchy: which system, which equipment unit and which component. A pressure transmitter in KKS is a measuring circuit (equipment unit key CP) inside a system, with its sensor as component QB or its electrical part as a minus sign component. The key letters for the measured variable (CF flow, CL level, CP pressure, CT temperature) appear at level 2.</p>
<div class="ibuc-key"><b>Key insight:</b> the same two letters can mean different things at different levels. MK at level 1 is the generator plant, while MK at level 3 is a clutch or coupling. Always read KKS by position, never by letters alone.</div>
<p>The tables here follow the VGB KKS guideline and a published manufacturer KKS key excerpt. Projects often extend the subgroup lists with their own codes, so always check the plant specific KKS key for codes that are not listed. For ISA style tags use the <a href="https://www.instrumentationblog.in/tools/instrument-tags/instrument-tag-decoder/">instrument tag decoder</a>, the <a href="https://www.instrumentationblog.in/tools/instrument-tags/isa-instrument-letter-codes/">ISA instrument letter codes</a> or the <a href="https://www.instrumentationblog.in/tools/instrument-tags/instrument-tag-builder/">instrument tag builder</a>.</p>''',
 faq=[('What does KKS stand for?','Kraftwerk Kennzeichensystem, German for power plant identification system. It is published by VGB PowerTech and used to tag systems, equipment and components in power stations.'),
      ('What are the 4 levels of a KKS code?','Level 0 total plant, level 1 system code (function key), level 2 equipment unit code and level 3 component code. Level 0 may be omitted.'),
      ('What does AP mean in a KKS code?','At the equipment unit level, AP means a pump unit. AA is a valve, AC a heat exchanger and AN a compressor or fan unit.'),
      ('What does the letter L mean in KKS?','As the first letter of the system code, L is the main group steam, water, gas cycles. LA is the feedwater system, LB the steam system and LC the condensate system.'),
      ('Why does a KKS component code start with a minus sign?','The minus sign in place of B1 marks an electrical component, for example &minus;M01 for a motor. Mechanical components use K or M and I&amp;C components use Q.')],
 ymal=('instrument-tag-numbering-isa-5-1','Instrument Tag Numbering: ISA 5.1 Letter Table and Examples'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},D='''+DATA+r''';
var RX=/^([A-Z0-9])?([0-9])?([A-Z]{3})([0-9]{2})(?:([A-Z]{2})([0-9]{3})([A-Z])?)?(?:([A-Z\-])([A-Z])([0-9]{2}))?$/,RX2=/^([A-Z0-9])?([0-9])?([A-Z]{3})([0-9]{2})(?:([A-Z]{2})([0-9]{3})([A-Z])?)?(?:([A-Z\-])?([A-Z])([0-9]{2}))?$/;
function nm(o,k){return o[k]||'not in the standard list, see the plant KKS key'}
function run(){var raw=$('kk-in').value.toUpperCase().replace(/[‐-―−]/g,'-'),s=raw.replace(/\s+/g,''),m=RX.exec(s)||RX2.exec(s),st=[],rows=[];
 if(!s){m=null}
 if(m&&(/[IO]/.test(s.replace(/[0-9\-]/g,'')))){m=null}
 if(!m){$('kk-ok').textContent='Not a valid KKS format';$('kk-ok').className='kk-bad';$('kk-sys').textContent='';$('kk-eq').textContent='';$('kk-cmp').textContent='';$('kk-parts').innerHTML='';$('kk-dec').innerHTML='';
  $('kk-steps').innerHTML='<li>Expected pattern: [G] [F0] F1F2F3 FN FN [A1A2 ANANAN [A3]] [B1B2 BNBN], for example 1 0PAC01 AP001B -M01. Letters I and O are not allowed.</li>';return}
 var G=m[1]||'',F0=m[2]||'',F=m[3],FN=m[4],A=m[5]||'',AN=m[6]||'',A3=m[7]||'',B1=m[8]||'',B2=m[9]||'',BN=m[10]||'';
 if(m[9]&&!B1)B1='-';
 var p='';if(G)p+='<span class="kk-l0">'+G+'<small>plant</small></span>';
 p+='<span class="kk-l1">'+F0+F+FN+'<small>system</small></span>';if(A)p+='<span class="kk-l2">'+A+AN+A3+'<small>equipment unit</small></span>';if(B2)p+='<span class="kk-l3">'+(B1==='-'?'&minus;':B1)+B2+BN+'<small>component</small></span>';$('kk-parts').innerHTML=p;
 if(G)rows.push(['0','G',G,'Total plant or unit '+G]);
 if(F0)rows.push(['1','F0',F0,'Prefix number for identical systems']);
 rows.push(['1','F1',F[0],nm(D.F1,F[0])]);rows.push(['1','F1 F2',F.slice(0,2),nm(D.F2,F.slice(0,2))]);rows.push(['1','F1 F2 F3',F,nm(D.F3,F)]);rows.push(['1','FN',FN,'System number '+FN]);
 if(A){rows.push(['2','A1',A[0],nm(D.A1,A[0])]);rows.push(['2','A1 A2',A,nm(D.A2,A)]);rows.push(['2','AN',AN,'Equipment unit number '+AN]);if(A3)rows.push(['2','A3',A3,'Additional code '+A3+' (for example unit A, B)'])}
 if(B2){var bk=(B1==='-'?'-':B1)+B2;rows.push(['3','B1',B1==='-'?'&minus;':B1,nm(D.B1,B1)]);rows.push(['3','B1 B2',(B1==='-'?'&minus;':B1)+B2,nm(D.B2,bk)]);rows.push(['3','BN',BN,'Component number '+BN])}
 var sysn=D.F3[F]||D.F2[F.slice(0,2)]||D.F1[F[0]];$('kk-ok').textContent='Valid KKS format';$('kk-ok').className='';
 $('kk-sys').textContent=F0+F+FN+': '+sysn.replace(/&amp;/g,'&')+(D.F3[F]?'':(D.F2[F.slice(0,2)]?' (subgroup '+F+' is plant specific)':' (group is plant specific)'));
 $('kk-eq').textContent=A?(A+AN+A3+': '+(D.A2[A]||D.A1[A[0]]||'plant specific').replace(/&amp;/g,'&')+' '+AN+(A3?' '+A3:'')):'not given';
 var bk2=(B1==='-'?'-':B1)+B2;$('kk-cmp').textContent=B2?((B1==='-'?'−':B1)+B2+BN+': '+(D.B2[bk2]||D.B1[B1]||'plant specific')+' '+BN):'not given';
 st.push('Spaces removed and the code matched to the KKS pattern: '+(G?'total plant '+G+', ':'')+'system '+F0+F+FN+(A?', equipment unit '+A+AN+A3:'')+(B2?', component '+(B1==='-'?'−':B1)+B2+BN:''));
 st.push('First letter of the system code '+F[0]+' gives the main group: '+D.F1[F[0]]);
 st.push('Letters '+F+' are looked up in the function key: '+nm(D.F3,F).replace(/&amp;/g,'&'));
 if(A)st.push('Equipment unit key '+A+': '+nm(D.A2,A).replace(/&amp;/g,'&'));
 if(B2)st.push('Component key '+(B1==='-'?'minus sign (electrical) and ':B1)+B2+': '+nm(D.B2,bk2));
 if(m[9]&&!m[8])st.push('B1 was not written, so the component is read as electrical (minus sign)');
 $('kk-steps').innerHTML=st.map(function(x){return '<li>'+x+'</li>'}).join('');
 $('kk-dec').innerHTML='<thead><tr><th>Level</th><th>Characters</th><th>Code</th><th>Meaning</th></tr></thead><tbody>'+rows.map(function(r){return '<tr><td>'+r[0]+'</td><td>'+r[1]+'</td><td><b>'+r[2]+'</b></td><td>'+r[3]+'</td></tr>'}).join('')+'</tbody>'}
$('kk-in').addEventListener('input',run);
Array.prototype.forEach.call(document.querySelectorAll('.tl-ex button[data-k]'),function(b){b.addEventListener('click',function(){$('kk-in').value=b.getAttribute('data-k');run()})});
$('kk-q').addEventListener('input',function(){var q=this.value.toLowerCase().trim();Array.prototype.forEach.call(document.querySelectorAll('#kk-ref tbody tr'),function(r){r.style.display=(!q||r.textContent.toLowerCase().indexOf(q)>=0)?'':'none'})});
run();})();''')
