from tools_more import EX
import json
# Sources opened 2026-12-16:
#  W = Weidmueller "Which grid types are there?" (letter meanings, pros, cons, uses of TN C, TN S, TN C S, TT, IT)
#  K = kyawminthu20 "IEC Earthing System Types" training note (letter meanings, PME, protection per system, typical use)
#  S = Schneider Electric Electrical Installation Guide wiki, "TT system Principle" (I delta n <= 50 / RA, 25 V for
#      temporary supplies and agricultural premises, Fig F12 max electrode resistance per RCD rating) and
#      "TT system Practical aspects" (Fig F13 max disconnection times for TT final circuits, other circuits 1 s)
#  V = Voltimum "TT system, what are the requirements" (200 ohm electrode guidance, 100 or 300 mA time delayed RCDs)
SYS={
'TNS':dict(n='TN S',l=['T','N','S'],src='Neutral solidly earthed at the transformer',exp='Connected to a separate PE conductor that runs back to the source earth',cond='L1, L2, L3, N and PE, five separate conductors all the way',flt='Metallic path through the PE conductor, low impedance, high fault current',prot='Overcurrent devices (MCB, fuse); RCDs work normally',pro='Clean separation of N and PE, good for EMC, easy fault finding',con='Extra conductor makes it costly, especially to retrofit',use='Industrial plants, data centres, hospitals, new installations'),
'TNC':dict(n='TN C',l=['T','N','C'],src='Neutral solidly earthed at the transformer',exp='Connected to the combined PEN conductor',cond='L1, L2, L3 and PEN, four conductors',flt='Metallic path through the PEN conductor, low impedance',prot='Overcurrent devices only; RCD protection is not possible',pro='Saves one conductor',con='A broken PEN puts a dangerous voltage on enclosures; no RCD use; poor EMC',use='Older installations; new construction no longer allowed and not recommended inside buildings'),
'TNCS':dict(n='TN C S',l=['T','N','C','S'],src='Neutral solidly earthed at the transformer',exp='Connected to PE, which is split from the PEN at a defined point',cond='PEN from the source to the split point, then separate N and PE',flt='Metallic path through PE and PEN, low impedance',prot='Overcurrent devices; RCDs downstream of the split point',pro='Cheap supply network with separate N and PE inside the installation',con='A PEN break upstream of the split can make metalwork live; stray currents',use='Very common public supply arrangement, also called PME'),
'TT':dict(n='TT',l=['T','T'],src='Neutral solidly earthed at the transformer',exp='Connected to a local earth electrode, independent of the source earth',cond='L1, L2, L3 and N, plus a local PE to the electrode',flt='Through the soil between the two electrodes, high impedance, small fault current',prot='RCD essential, because the fault current is too small for fuses or MCBs',pro='No dependence on the supply PEN; trips on the first fault',con='Needs a good electrode and RCDs; touch voltage depends on electrode resistance',use='Rural and standalone buildings, some hospital areas, sensitive industrial processes'),
'IT':dict(n='IT',l=['I','T'],src='Isolated from earth or earthed through a high impedance',exp='Connected to a local earth electrode',cond='L1, L2, L3 (neutral optional), plus local PE',flt='First fault gives only a tiny capacitive current; a second fault on another phase is a short circuit',prot='Insulation monitoring device (IMD) to alarm the first fault; overcurrent or RCD for the second',pro='Supply continues after the first earth fault',con='Fault finding takes time; insulation must be monitored; costly',use='Operating theatres and ICUs, mines, critical process plants')}
LET=dict(T='First letter T: one point of the source (usually the neutral) is connected directly to earth.',I='First letter I: the source is isolated from earth, or connected through a high impedance.',
 T2='Second letter T: exposed metal parts go to a local earth electrode, independent of the source earth.',N='Second letter N: exposed metal parts are connected to the earthed point of the source through the protective conductor.',
 S='Letter S: neutral and protective functions use separate conductors (N and PE).',C='Letter C: neutral and protective functions are combined in one conductor (PEN).')
RCD=[(0.03,'30 mA'),(0.1,'100 mA'),(0.3,'300 mA'),(0.5,'500 mA'),(1,'1 A'),(3,'3 A')]
DT=[('50 < Uo ≤ 120 V',0.3),('120 < Uo ≤ 230 V',0.2),('230 < Uo ≤ 400 V',0.07),('Uo > 400 V',0.04)]
DATA=json.dumps(dict(SYS=SYS,LET=LET))
BTN=''.join(f'<button type="button" class="tl-btn es-b" data-s="{k}">{v["n"]}</button>' for k,v in SYS.items())
RO=''.join(f'<option value="{v}"{" selected" if v==0.03 else ""}>{t}</option>' for v,t in RCD)
DO=''.join(f'<option value="{t}"{" selected" if t==0.2 else ""}>{n}</option>' for n,t in DT)
CMP=''.join(f'<tr><td>{v["n"]}</td><td>{v["src"]}</td><td>{v["exp"]}</td><td>{v["prot"]}</td></tr>' for v in SYS.values())

T=dict(sec='electrical-selection',slug='earthing-system-types',short='IEC 60364 TN S, TN C, TN C S, TT, IT decoded, TT RCD check',
 title='Earthing System Types: TN S, TN C S, TT and IT Explained',
 desc='Earthing system types to IEC 60364 decoded: TN S, TN C, TN C S, TT and IT with diagrams, letter meanings, protection used and a TT earth electrode RCD check.',
 h1='Earthing System Types (TN S, TN C S, TT, IT)',
 intro='Pick an earthing system to see its diagram, what each letter of the IEC 60364 code means, how an earth fault current flows and which protective device clears it. For TT systems, check your earth electrode resistance against the RCD rating.',
 pills=['IEC 60364 codes','5 systems with diagrams','TT electrode check','Disconnection times'],
 test="document.getElementById('es-name').textContent==='TN C S' && document.getElementById('es-ra').textContent==='1666 Ω' && document.getElementById('es-ut').textContent==='3.0 V' && document.getElementById('es-ok').textContent.indexOf('Pass')===0 && document.getElementById('es-dt').textContent==='0.2 s'",
 css=EX+'''
.ibuc .es-btns{display:flex;gap:8px;flex-wrap:wrap;margin:0 0 12px}
.ibuc .es-b.on{background:#1e63b8;border-color:#1e63b8;color:#fff}
.ibuc .es-svg{display:block;width:100%;height:auto;background:#fff;border:1px solid var(--b);border-radius:12px;margin:4px 0 12px}
.ibuc .es-let{margin:0 0 12px;padding-left:20px}.ibuc .es-let li{margin:3px 0}
.ibuc #es-prop td:first-child{font-weight:700;white-space:nowrap}
.ibuc .es-h3{margin:18px 0 8px;font-size:18px}''',
 tool='''<div class="es-btns" id="es-btns">'''+BTN+'''</div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Earthing system</span><b id="es-name"></b></div><div class="ibuc-o"><span>Main protection</span><b id="es-prot"></b></div></div>
<svg class="es-svg" id="es-svg" viewBox="0 0 640 260" role="img" aria-label="Earthing system diagram"></svg>
<ul class="es-let" id="es-let"></ul>
<div class="ibuc-tw"><table class="ibuc-t" id="es-prop"><tbody></tbody></table></div>
<h3 class="es-h3">TT earth electrode and RCD check</h3>
<div class="g2"><div class="ibuc-field"><label for="es-i">RCD rating IΔn</label><select id="es-i">'''+RO+'''</select></div>
<div class="ibuc-field"><label for="es-ul">Touch voltage limit UL</label><select id="es-ul"><option value="50" selected>50 V (normal locations)</option><option value="25">25 V (work sites, agricultural)</option></select></div>
<div class="ibuc-field"><label for="es-r">Measured electrode RA (Ω)</label><input type="number" id="es-r" value="100" min="0" step="any"></div>
<div class="ibuc-field"><label for="es-u">Supply Uo (phase to earth)</label><select id="es-u">'''+DO+'''</select></div></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Result</span><b id="es-ok"></b></div><div class="ibuc-o"><span>Maximum RA allowed</span><b id="es-ra"></b></div><div class="ibuc-o"><span>Touch voltage at IΔn</span><b id="es-ut"></b></div><div class="ibuc-o"><span>Max disconnection time, final circuit</span><b id="es-dt"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="es-steps"></ol></div>
<p class="tl-small">Condition from IEC 60364 4 41 as given in the Schneider Electric Electrical Installation Guide: IΔn ≤ UL / RA. Times apply to TT final circuits up to 63 A with socket outlets and 32 A fixed equipment; other circuits 1 s. Always follow your national wiring rules.</p>''',
 how='''<h2>How Earthing System Codes Work</h2>
<p>IEC 60364 names every low voltage earthing arrangement with two or three letters. The first letter says how the supply source is connected to earth. The second says how the exposed metal parts of the installation are earthed. In TN systems a third letter says whether the neutral and protective conductors are separate or combined.</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Letter</th><th>Position</th><th>Meaning</th></tr></thead><tbody>
<tr><td>T</td><td>First</td><td>Source neutral connected directly to earth</td></tr>
<tr><td>I</td><td>First</td><td>Source isolated from earth or earthed through a high impedance</td></tr>
<tr><td>T</td><td>Second</td><td>Exposed metal parts to a local earth electrode</td></tr>
<tr><td>N</td><td>Second</td><td>Exposed metal parts connected to the source neutral point</td></tr>
<tr><td>S</td><td>Third</td><td>Separate N and PE conductors</td></tr>
<tr><td>C</td><td>Third</td><td>Combined PEN conductor</td></tr>
</tbody></table></div>
<p>In TN systems a fault from a phase to an enclosure returns through metal, so the current is large and an MCB or fuse clears it. In a TT system the fault current must pass through the soil between two electrodes, so it is often too small for an MCB and an RCD is essential. In an IT system the first fault causes almost no current, so the supply keeps running while an insulation monitor raises an alarm.</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>System</th><th>Source</th><th>Exposed parts</th><th>Protection</th></tr></thead><tbody>'''+CMP+'''</tbody></table></div>
<h3>TT check formula</h3>
<div class="ibuc-fbox">IΔn ≤ UL ÷ RA, so RA max = UL ÷ IΔn<br>UL = 50 V normally, 25 V for temporary supplies and agricultural premises<br>Touch voltage at the RCD trip current = RA × IΔn</div>
<h3>Worked example</h3>
<p>A TT house supply has a 30 mA RCD and an earth electrode measured at 100 Ω. The largest electrode resistance allowed is 50 ÷ 0.03 = 1666 Ω. At the RCD trip current the electrode rises by only 100 × 0.03 = 3.0 V, far below 50 V, so the check passes. With Uo = 230 V the final circuit must disconnect within 0.2 s.</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>RCD IΔn</th><th>RA max at 50 V</th><th>RA max at 25 V</th></tr></thead><tbody>
<tr><td>30 mA</td><td>1666 Ω</td><td>833 Ω</td></tr><tr><td>300 mA</td><td>166 Ω</td><td>83 Ω</td></tr><tr><td>500 mA</td><td>100 Ω</td><td>50 Ω</td></tr><tr><td>1 A</td><td>50 Ω</td><td>25 Ω</td></tr><tr><td>3 A</td><td>16 Ω</td><td>8 Ω</td></tr>
</tbody></table></div>
<div class="ibuc-key"><b>Key insight:</b> passing the formula is not the whole story. UK guidance treats an electrode above about 200 Ω as possibly unstable, because soil dries and freezes, so aim well below the limit.</div>
<p>To size the MCB and cable for the same circuit, use the <a href="https://www.instrumentationblog.in/tools/electrical-selection/mcb-trip-curves-chart/">MCB trip curves chart</a> and the <a href="https://www.instrumentationblog.in/tools/electrical-selection/wire-gauge-calculator/">wire gauge calculator</a>. Conductor colours for N, PE and PEN are in the <a href="https://www.instrumentationblog.in/tools/wire-color-codes/electrical-wire-color-codes/">electrical wire color codes</a> tool.</p>''',
 faq=[('What does TN C S mean?','The source neutral is earthed (T), exposed parts connect to the source neutral (N), and the neutral and protective conductor are combined as PEN in the supply (C) and split into separate N and PE inside the installation (S). It is also called PME.'),
      ('Why is an RCD needed in a TT system?','The fault current flows through the soil between the installation electrode and the source electrode, so it is usually too small to trip an MCB or fuse quickly. An RCD detects the small leakage current and trips.'),
      ('What is the maximum earth resistance for a 30 mA RCD in a TT system?','RA must not exceed 50 V ÷ 0.03 A, which is about 1666 Ω, or 833 Ω where the 25 V limit applies. In practice electrodes are kept far lower.'),
      ('Which earthing system is used in hospitals?','Operating theatres and intensive care often use an IT system with insulation monitoring, so a first earth fault does not cut the supply to life support equipment.'),
      ('Can you use an RCD on a TN C system?','No. In TN C the neutral and protective conductor are one PEN conductor, so an RCD cannot separate leakage current from neutral current. RCDs are used after the PEN is split in TN C S.')],
 ymal=('earthing-aspects-in-industrial-process-plants','Earthing Aspects in Industrial Process Plants'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},D='''+DATA+''',cur='TNCS';
function earth(x,y,c){return '<line x1="'+x+'" y1="'+y+'" x2="'+x+'" y2="'+(y+14)+'" stroke="'+c+'" stroke-width="2"/><line x1="'+(x-12)+'" y1="'+(y+14)+'" x2="'+(x+12)+'" y2="'+(y+14)+'" stroke="'+c+'" stroke-width="2"/><line x1="'+(x-8)+'" y1="'+(y+19)+'" x2="'+(x+8)+'" y2="'+(y+19)+'" stroke="'+c+'" stroke-width="2"/><line x1="'+(x-4)+'" y1="'+(y+24)+'" x2="'+(x+4)+'" y2="'+(y+24)+'" stroke="'+c+'" stroke-width="2"/>'}
function ln(x1,y1,x2,y2,c,w,d){return '<line x1="'+x1+'" y1="'+y1+'" x2="'+x2+'" y2="'+y2+'" stroke="'+c+'" stroke-width="'+(w||2)+'"'+(d?' stroke-dasharray="6 4"':'')+'/>'}
function tx(x,y,t,c,a){return '<text x="'+x+'" y="'+y+'" font-size="13" font-weight="700" fill="'+(c||'#13275e')+'"'+(a?' text-anchor="'+a+'"':'')+'>'+t+'</text>'}
function svg(k){var G='#1a8a3a',B='#1e63b8',Y='#a8620a',s='',ph=['L1','L2','L3'],yy=[40,62,84];
 s+='<rect x="20" y="24" width="90" height="110" rx="8" fill="#eef3fb" stroke="#9fb2d6"/>'+tx(65,150,'Source','#13275e','middle');
 for(var i=0;i<3;i++){s+=ln(110,yy[i],600,yy[i],'#555',2)+tx(122,yy[i]-4,ph[i],'#555')}
 s+='<rect x="470" y="120" width="140" height="70" rx="6" fill="#fff8e6" stroke="'+Y+'" stroke-width="2" stroke-dasharray="5 3"/>'+tx(540,208,'Exposed metal','#a8620a','middle')+tx(540,224,'(load enclosure)','#a8620a','middle');
 var nx=95,ny=110;
 if(k==='IT'){s+='<rect x="'+(nx-8)+'" y="150" width="16" height="30" fill="#fff" stroke="#555" stroke-width="2"/>'+ln(nx,134,nx,150,'#555')+ln(nx,180,nx,196,'#555')+earth(nx,196,'#555')+tx(nx+14,172,'Z or isolated','#555')}
 else{s+=ln(nx,134,nx,196,G)+earth(nx,196,G)}
 if(k==='TNS'){s+=ln(110,106,600,106,B)+tx(122,102,'N',B)+ln(nx,170,560,170,G)+tx(200,166,'PE',G)+ln(560,170,560,190,G)}
 if(k==='TNC'){s+=ln(110,106,560,106,Y,3)+tx(122,102,'PEN',Y)+ln(560,106,560,120,Y,3)}
 if(k==='TNCS'){s+=ln(110,106,400,106,Y,3)+tx(122,102,'PEN',Y)+'<circle cx="400" cy="106" r="5" fill="'+Y+'"/>'+ln(400,106,600,106,B)+tx(520,102,'N',B)+ln(400,106,400,112,G)+ln(400,112,560,112,G)+ln(560,112,560,120,G)+tx(408,128,'PE',G)+tx(400,240,'Split point',Y,'middle')+ln(400,112,400,226,Y,1,1)}
 if(k==='TT'){s+=ln(110,106,600,106,B)+tx(122,102,'N',B)+ln(470,170,440,170,G)+ln(440,170,440,214,G)+tx(430,206,'Local electrode RA',G,'end')+earth(440,214,G)}
 if(k==='IT'){s+=ln(470,170,440,170,G)+ln(440,170,440,214,G)+tx(430,206,'Local electrode',G,'end')+earth(440,214,G)}
 return s}
function show(k){cur=k;var S=D.SYS[k];$('es-name').textContent=S.n;$('es-prot').textContent=S.prot;$('es-svg').innerHTML=svg(k);
 var L=S.l.map(function(c,i){return i===1&&c==='T'?D.LET.T2:(i===0&&c==='T'?D.LET.T:D.LET[c])});$('es-let').innerHTML=L.map(function(x){return '<li>'+x+'</li>'}).join('');
 var R=[['Source',S.src],['Exposed parts',S.exp],['Conductors',S.cond],['Earth fault path',S.flt],['Protection',S.prot],['Advantages',S.pro],['Drawbacks',S.con],['Typical use',S.use]];
 $('es-prop').tBodies[0].innerHTML=R.map(function(r){return '<tr><td>'+r[0]+'</td><td>'+r[1]+'</td></tr>'}).join('');
 Array.prototype.forEach.call(document.querySelectorAll('.es-b'),function(b){b.className='tl-btn es-b'+(b.getAttribute('data-s')===k?' on':'')})}
function tt(){var I=parseFloat($('es-i').value),U=parseFloat($('es-ul').value),R=parseFloat($('es-r').value),T=parseFloat($('es-u').value),it=$('es-i').options[$('es-i').selectedIndex].text;
 var mx=Math.floor(U/I+1e-9);$('es-ra').textContent=mx+' Ω';$('es-dt').textContent=T+' s';
 var st=['RA max = UL ÷ IΔn = '+U+' ÷ '+I+' = '+mx+' Ω'];
 if(!(R>=0)){$('es-ok').textContent='Enter RA';$('es-ut').textContent='';$('es-steps').innerHTML='<li>'+st[0]+'</li>';return}
 var ut=R*I;$('es-ut').textContent=ut.toFixed(1)+' V';
 st.push('Touch voltage at the trip current = RA × IΔn = '+R+' × '+I+' = '+ut.toFixed(1)+' V');
 var ok=R<=U/I+1e-9;$('es-ok').textContent=ok?(R>200?'Pass, but above 200 Ω guidance':'Pass'):'Fail: electrode resistance too high';
 st.push(ok?ut.toFixed(1)+' V is not more than '+U+' V, so a '+it+' RCD protects this TT installation':ut.toFixed(1)+' V is above '+U+' V: lower RA or use a more sensitive RCD');
 st.push('Uo band '+$('es-u').options[$('es-u').selectedIndex].text+' gives a maximum disconnection time of '+T+' s for TT final circuits');
 $('es-steps').innerHTML=st.map(function(x){return '<li>'+x+'</li>'}).join('')}
Array.prototype.forEach.call(document.querySelectorAll('.es-b'),function(b){b.addEventListener('click',function(){show(b.getAttribute('data-s'))})});
['es-i','es-ul','es-u'].forEach(function(i){$(i).addEventListener('change',tt)});$('es-r').addEventListener('input',tt);
show(cur);tt();})();''')
