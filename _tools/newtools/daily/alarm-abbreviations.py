from tools_logic import CSS
import json
# Sources opened 2026-12-17: ISA 5.1 Table 4.1 and notes 3, 11a, 12c, 23b, 28, 29 (slideshare copy of
# ANSI/ISA 5.1 "Instrumentation Symbols and Identification"), instrumentationtools.com "Instrumentation
# abbreviations" table (PAH, PAL, LAHH, LALL, PSHH, LSLL "Level Switch Low for Level Below LSL", TSH, FAHH).
V=[('P','Pressure'),('T','Temperature'),('L','Level'),('F','Flow'),('A','Analysis'),('PD','Differential pressure'),('S','Speed'),('I','Current'),('Z','Position')]
LV=[('HH','High High','above the H setpoint, the second and more severe high point'),
    ('H','High','above the normal operating range'),
    ('HL','High and Low','one device with both a high and a low point'),
    ('L','Low','below the normal operating range'),
    ('LL','Low Low','below the L setpoint, the second and more severe low point')]
FN=[('A','Alarm'),('S','Switch')]
ROWS=''.join(f'<tr><td><b>{v}{f}{l}</b></td><td>{vn} {fn} {ln}</td><td>{vn}</td><td>{fn}</td><td>{ln}</td></tr>' for v,vn in V for f,fn in FN for l,ln,lw in LV)
DATA=json.dumps(dict(V=dict(V),L={l:[n,w] for l,n,w in LV},F=dict(FN)))
B='https://www.instrumentationblog.in/tools/instrument-tags/'
T=dict(sec='instrument-tags',slug='alarm-abbreviations',short='HH, H, L, LL alarm and switch tags to ISA 5.1',
 title='Alarm Abbreviations: HH, H, L, LL Alarm Tags (ISA 5.1)',
 desc='Free alarm abbreviations tool: build and decode ISA 5.1 alarm tags such as PAH, LAHH, TALL and PSLL, and check HH, H, L, LL setpoint order against a live value.',
 h1='Alarm Abbreviations (HH, H, L, LL)',
 intro='Pick the measured variable, alarm or switch, and the alarm level to get the ISA 5.1 tag and its meaning. Then enter your four setpoints and a process value: the tool checks the order LL, L, H, HH and shows which alarms are active.',
 pills=['ISA 5.1 letters','HH, H, HL, L, LL','Setpoint order check','90 tag chart'],
 test="document.getElementById('al-tag').textContent==='LAHH' && document.getElementById('al-act').textContent==='LAHH, LAH' && document.getElementById('al-ord').textContent==='Correct'",
 css=CSS+'''
.ibuc .al-lv{display:flex;gap:8px;flex-wrap:wrap;margin:6px 0 12px}
.ibuc .al-lv button{min-width:58px;border:2px solid #9fb2d6;border-radius:12px;background:#fff;padding:8px 10px;font:700 15px Consolas,Menlo,monospace;cursor:pointer;color:#13275e}
.ibuc .al-lv button.on{background:#1e63b8;border-color:#1e63b8;color:#fff}
.ibuc .al-sp{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:10px}
@media(max-width:640px){.ibuc .al-sp{grid-template-columns:repeat(2,minmax(0,1fr))}}
.ibuc .al-bar{margin:12px 0 4px;border:1.5px solid #c9d5ea;border-radius:12px;overflow:hidden;font:700 14px Consolas,Menlo,monospace}
.ibuc .al-bar div{display:flex;justify-content:space-between;gap:8px;padding:7px 12px;border-top:1px solid #e3e9f4}
.ibuc .al-bar div:first-child{border-top:0}
.ibuc .al-bar .z-hh{background:#fde2e2;color:#8a1c1c}.ibuc .al-bar .z-h{background:#fff1dc;color:#8a4b06}
.ibuc .al-bar .z-n{background:#e6f4ea;color:#14532d}.ibuc .al-bar .z-l{background:#fff1dc;color:#8a4b06}.ibuc .al-bar .z-ll{background:#fde2e2;color:#8a1c1c}
.ibuc .al-bar .pv{outline:3px solid #1e63b8;outline-offset:-3px}
.ibuc #al-tab td:first-child{white-space:nowrap;font-family:Consolas,Menlo,monospace}
.ibuc #al-tab{min-width:640px}''',
 tool='''<div class="tl-row"><label for="al-v" style="font-weight:700">Variable</label><select id="al-v" style="width:auto">'''+''.join(f'<option value="{v}"{" selected" if v=="L" else ""}>{v} {n}</option>' for v,n in V)+'''</select>
<label for="al-f" style="font-weight:700">Function</label><select id="al-f" style="width:auto"><option value="A" selected>A Alarm</option><option value="S">S Switch</option></select></div>
<p class="tl-small" style="margin:0">Alarm level</p>
<div class="al-lv" id="al-lv">'''+''.join(f'<button type="button" data-l="{l}"{" class=\"on\"" if l=="HH" else ""}>{l}</button>' for l,n,w in LV)+'''</div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Tag letters</span><b id="al-tag"></b></div><div class="ibuc-o"><span>Meaning</span><b id="al-mean"></b></div><div class="ibuc-o"><span>Level means</span><b id="al-when"></b></div></div>
<h3 style="margin-top:18px">Setpoint order and active alarms</h3>
<div class="al-sp"><div class="ibuc-field"><label for="al-ll">LL setpoint</label><input type="number" id="al-ll" value="10"></div>
<div class="ibuc-field"><label for="al-l">L setpoint</label><input type="number" id="al-l" value="20"></div>
<div class="ibuc-field"><label for="al-h">H setpoint</label><input type="number" id="al-h" value="80"></div>
<div class="ibuc-field"><label for="al-hh">HH setpoint</label><input type="number" id="al-hh" value="90"></div>
<div class="ibuc-field"><label for="al-pv">Process value</label><input type="number" id="al-pv" value="92"></div></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Active alarms</span><b id="al-act"></b></div><div class="ibuc-o"><span>Setpoint order</span><b id="al-ord"></b></div></div>
<div class="al-bar" id="al-bar"></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="al-steps"></ol></div>
<h3 style="margin-top:18px">Alarm and switch abbreviations chart</h3>
<div class="ibuc-field"><label for="al-q">Search the chart</label><input type="text" id="al-q" placeholder="for example PAL, low low, flow switch" autocomplete="off"></div>
<div class="ibuc-tw"><table class="ibuc-t" id="al-tab"><thead><tr><th>Tag</th><th>Meaning</th><th>Variable</th><th>Function</th><th>Level</th></tr></thead><tbody>'''+ROWS+'''</tbody></table></div>''',
 how='''<h2>How Alarm Abbreviations Are Built</h2>
<p>ISA 5.1 builds an alarm tag from letters. The first letter is the measured variable, for example P for pressure, T for temperature, L for level, F for flow and A for analysis. The succeeding letter A means alarm, and S means switch, a device that connects, disconnects or transfers a circuit. The last letters are the modifiers H for high and L for low, doubled to HH and LL for the second, more severe point.</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Letters</th><th>Meaning</th><th>Example</th></tr></thead><tbody>
<tr><td>AH</td><td>alarm high</td><td>PAH, pressure alarm high</td></tr>
<tr><td>AHH</td><td>alarm high high, above AH</td><td>LAHH, level alarm high high</td></tr>
<tr><td>AL</td><td>alarm low</td><td>FAL, flow alarm low</td></tr>
<tr><td>ALL</td><td>alarm low low, below AL</td><td>TALL, temperature alarm low low</td></tr>
<tr><td>AHL</td><td>one alarm with high and low points</td><td>PAHL</td></tr>
<tr><td>SHH, SLL</td><td>switch high high, switch low low</td><td>PSHH, LSLL</td></tr>
</tbody></table></div>
<p>A differential uses D after the variable letter, so a high differential pressure alarm is PDAH. Some older drawings write it with a small d, as PdAH. The rate of change modifier is K, as in PK or TK.</p>
<h3>Setpoint order</h3>
<p>The four points must sit in a fixed order around the normal range. LSLL is a level switch low for a level below LSL, and LSHH is a level switch high for a level above LSH. The tool checks this rule for your numbers.</p>
<div class="ibuc-fbox">LL &lt; L &lt; normal range &lt; H &lt; HH<br>Value &ge; H &rarr; AH active; value &ge; HH &rarr; AHH also active<br>Value &le; L &rarr; AL active; value &le; LL &rarr; ALL also active</div>
<h3>Worked example</h3>
<p>A tank level transmitter has LALL at 10 %, LAL at 20 %, LAH at 80 % and LAHH at 90 %. The order 10 &lt; 20 &lt; 80 &lt; 90 is correct. The level rises to 92 %. That is above 80 % so LAH is active, and above 90 % so LAHH is also active. The tool shows "LAHH, LAH", with the most severe alarm first, exactly as in its default state.</p>
<div class="ibuc-key"><b>Key insight:</b> H and L describe the process value, not the signal. ISA 5.1 note 29 says a high level alarm made from a reverse acting transmitter is still LAH, even though the signal falls.</div>
<p>On many plants H and L only warn the operator while HH and LL start an interlock or trip, but the project alarm philosophy decides this. Alarm priority and rationalization belong to ISA 18.2, not to the tag letters.</p>
<p>To decode a full tag with loop number, use the <a href="'''+B+'''instrument-tag-decoder/">instrument tag decoder</a>, see every letter in the <a href="'''+B+'''isa-instrument-letter-codes/">ISA instrument letter codes</a> chart, or list your tags in the <a href="'''+B+'''instrument-index-generator/">instrument index generator</a>.</p>
<p>Letter meanings in this tool come from ANSI/ISA 5.1 Table 4.1 and its notes, and the alarm and switch tag examples from the instrumentationtools.com abbreviation list.</p>''',
 faq=[('What does HH mean in an alarm tag?','High high. It is a second high alarm set above the H alarm, used for a more severe condition. LAHH is level alarm high high.'),
      ('What is the difference between PAH and PSH?','PAH is a pressure alarm high, an indication to the operator. PSH is a pressure switch high, a device or function that opens or closes a circuit at the high point.'),
      ('What is the correct order of alarm setpoints?','LL is lowest, then L, then the normal range, then H, and HH is highest. LL must be below L and HH must be above H.'),
      ('What does LALL stand for?','Level alarm low low: the level has fallen below the LAL setpoint to the second, more severe low point.'),
      ('Can one instrument have both high and low alarms?','Yes. ISA 5.1 allows combined modifiers such as AHL, for example PAHL, a pressure alarm with both a high and a low point.')],
 ymal=('7-types-of-alarms-in-dcs','Types of alarms in DCS'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},D='''+DATA+''',lv='HH';
function tag(){var v=$('al-v').value,f=$('al-f').value,L=D.L[lv];
 $('al-tag').textContent=v+f+lv;$('al-mean').textContent=D.V[v]+' '+D.F[f]+' '+L[0];$('al-when').textContent=L[1];
 Array.prototype.forEach.call($('al-lv').querySelectorAll('button'),function(b){b.className=b.getAttribute('data-l')===lv?'on':''});sp()}
function sp(){var v=$('al-v').value,f=$('al-f').value,g=function(i){return parseFloat($(i).value)},ll=g('al-ll'),l=g('al-l'),h=g('al-h'),hh=g('al-hh'),pv=g('al-pv'),p=v+f;
 var ok=ll<l&&l<h&&h<hh,bad=[isNaN(ll)||isNaN(l)||isNaN(h)||isNaN(hh)||isNaN(pv)];
 if(bad[0]){$('al-act').textContent='enter all values';$('al-ord').textContent='';$('al-bar').innerHTML='';$('al-steps').innerHTML='';return}
 var a=[];if(pv>=hh)a.push(p+'HH');if(pv>=h)a.push(p+'H');if(pv<=ll)a.push(p+'LL');if(pv<=l)a.push(p+'L');
 $('al-act').textContent=a.length?a.join(', '):'none, value is normal';$('al-ord').textContent=ok?'Correct':'Wrong order';
 var z=pv>=hh?'hh':pv>=h?'h':pv>l?'n':pv>ll?'l':'ll';
 $('al-bar').innerHTML=[['hh',p+'HH','at or above '+hh],['h',p+'H','from '+h+' to below '+hh],['n','Normal','between '+l+' and '+h],['l',p+'L','from '+l+' down to above '+ll],['ll',p+'LL','at or below '+ll]].map(function(r){return '<div class="z-'+r[0]+(r[0]===z?' pv':'')+'"><span>'+r[1]+(r[0]===z?' &#9664; value '+pv:'')+'</span><span>'+r[2]+'</span></div>'}).join('');
 var st=['Tag prefix '+p+': '+D.V[v]+' '+D.F[f],'Order check: '+ll+' &lt; '+l+' &lt; '+h+' &lt; '+hh+(ok?' is true, so the setpoints are in the correct order':' is false, so LL, L, H and HH must be corrected before use')];
 st.push('Value '+pv+(pv>=h?' is at or above H '+h:' is below H '+h)+(pv>=hh?' and at or above HH '+hh:''));
 st.push('Value '+pv+(pv<=l?' is at or below L '+l:' is above L '+l)+(pv<=ll?' and at or below LL '+ll:''));
 st.push('Active alarms, most severe first: '+(a.length?a.join(', '):'none'));
 $('al-steps').innerHTML=st.map(function(x){return '<li>'+x+'</li>'}).join('')}
Array.prototype.forEach.call($('al-lv').querySelectorAll('button'),function(b){b.addEventListener('click',function(){lv=b.getAttribute('data-l');tag()})});
['al-v','al-f'].forEach(function(i){$(i).addEventListener('change',tag)});
['al-ll','al-l','al-h','al-hh','al-pv'].forEach(function(i){$(i).addEventListener('input',sp)});
$('al-q').addEventListener('input',function(){var q=this.value.toLowerCase().trim();
 Array.prototype.forEach.call($('al-tab').querySelectorAll('tbody tr'),function(tr){tr.style.display=(!q||tr.textContent.toLowerCase().indexOf(q)>=0)?'':'none'})});
tag();})();''')
