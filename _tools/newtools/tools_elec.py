from tools_logic import CSS
DATA=r'''var SZ=['14','12','10','8','6','4','3','2','1','1/0','2/0','3/0','4/0','250','300','350','400','500'];
var THHN=[0.0097,0.0133,0.0211,0.0366,0.0507,0.0824,0.0973,0.1158,0.1562,0.1855,0.2223,0.2679,0.3237,0.3970,0.4608,0.5242,0.5863,0.7073];
var TS=['1/2','3/4','1','1 1/4','1 1/2','2','2 1/2','3','3 1/2','4'];
var CON={EMT:[0.304,0.533,0.864,1.496,2.036,3.356,5.858,8.846,11.545,14.753],PVC40:[0.285,0.508,0.832,1.453,1.986,3.291,4.695,7.268,9.737,12.554],RMC:[0.314,0.549,0.887,1.526,2.071,3.408,4.866,7.499,10.010,12.882]};
var CONN={EMT:'EMT',PVC40:'PVC Schedule 40',RMC:'Rigid metal conduit (RMC)'};'''
CONDUIT=dict(sec='electrical-selection',slug='conduit-fill-calculator',short='NEC Chapter 9, EMT, PVC and RMC',
 title='Conduit Fill Calculator (NEC): EMT, PVC and RMC Wire Fill',
 desc='Free conduit fill calculator to NEC Chapter 9: add THHN wires of any size, get fill percent for EMT, PVC Schedule 40 and RMC and the smallest legal size.',
 h1='Conduit Fill Calculator (NEC Chapter 9)',
 intro='Add the wires you plan to pull, pick the conduit type and get the fill percentage for every trade size, the smallest size that meets the NEC limit and the maximum wire count.',
 pills=['NEC Chapter 9 Tables 1, 4, 5','EMT, PVC 40, RMC','Mixed wire sizes','Max wires per size'],
 css=CSS+'''
.ibuc .cf-w{display:grid;grid-template-columns:1fr 110px 44px;gap:8px;margin:0 0 8px;align-items:center}
.ibuc .cf-w select,.ibuc .cf-w input{width:100%}
.ibuc .cf-x{background:#fff;border:1.5px solid var(--b);border-radius:10px;height:44px;cursor:pointer;font-size:18px;color:#b02a52}
.ibuc tr.cf-ok td{background:#e6f4ea}.ibuc tr.cf-bad td{color:#9aa3b2}
.ibuc tr.cf-pick td{background:#d2efdc;font-weight:700}''',
 tool='''<div class="tl-row"><label for="cf-t" style="font-weight:700">Conduit type</label><select id="cf-t" style="width:auto"><option value="EMT">EMT</option><option value="PVC40">PVC Schedule 40</option><option value="RMC">Rigid metal conduit (RMC)</option></select>
<label style="font-size:14px"><input type="checkbox" id="cf-nip"> Nipple 24 in or shorter (60%)</label></div>
<div style="font-weight:700;margin:6px 0">Conductors (THHN and THWN copper)</div>
<div id="cf-list"></div>
<div class="tl-row"><button type="button" class="tl-btn" id="cf-add">Add wire size</button></div>
<div class="ibuc-out" id="cf-out"></div>
<div class="ibuc-steps-box"><b>How this result was calculated</b><ol id="cf-steps"></ol></div>
<div id="cf-tab"></div>''',
 how='''<h2>How Conduit Fill Is Calculated</h2>
<p>NEC Chapter 9 limits how much of a conduit's cross section can be filled with conductors so the wires can be pulled without damage and can shed heat. You add up the area of every conductor (Table 5), divide by the internal area of the conduit (Table 4) and compare with the limit in Table 1.</p>
<div class="ibuc-fbox">Fill % = Σ (number of wires × wire area) ÷ conduit area × 100<br>1 conductor: 53% · 2 conductors: 31% · 3 or more: 40%<br>Nipples 24 in or shorter: 60%</div>
<h3>Worked example</h3>
<p>Four 10 AWG THHN wires and one 12 AWG ground in EMT: 4 × 0.0211 + 0.0133 = 0.0977 in². 1/2 in EMT has 0.304 in², so fill = 32.1%, under the 40% limit. 1/2 in EMT is acceptable.</p>
<h3>Wire areas used (NEC Chapter 9 Table 5, THHN and THWN)</h3>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Size</th><th>Area in²</th><th>Size</th><th>Area in²</th><th>Size</th><th>Area in²</th></tr></thead><tbody><tr><td>14 AWG</td><td>0.0097</td><td>3 AWG</td><td>0.0973</td><td>3/0</td><td>0.2679</td></tr><tr><td>12 AWG</td><td>0.0133</td><td>2 AWG</td><td>0.1158</td><td>4/0</td><td>0.3237</td></tr><tr><td>10 AWG</td><td>0.0211</td><td>1 AWG</td><td>0.1562</td><td>250 kcmil</td><td>0.3970</td></tr><tr><td>8 AWG</td><td>0.0366</td><td>1/0</td><td>0.1855</td><td>350 kcmil</td><td>0.5242</td></tr><tr><td>6 AWG</td><td>0.0507</td><td>2/0</td><td>0.2223</td><td>500 kcmil</td><td>0.7073</td></tr><tr><td>4 AWG</td><td>0.0824</td><td></td><td></td><td></td><td></td></tr></tbody></table></div>
<div class="ibuc-key"><b>Key insight:</b> fill is only one check. Many conductors in one conduit also need ampacity adjustment (NEC 310.15(C)(1)), which often forces a bigger wire before the conduit is full. Always confirm with the edition of the NEC adopted locally.</div>''',
 faq=[('What is the maximum conduit fill?','For three or more conductors the NEC allows 40% of the conduit area. One conductor may fill 53% and two conductors 31%.'),
      ('Do I count the ground wire in conduit fill?','Yes. Equipment grounding conductors, insulated or bare, count toward fill using their actual area.'),
      ('Why is the limit for two wires lower than for three?','Two round wires side by side can jam across the conduit during a pull, so the NEC uses a lower 31% limit.'),
      ('What is the 60% nipple rule?','A conduit nipple 24 inches or shorter between boxes may be filled to 60%, and ampacity adjustment for bundling does not apply to it.'),
      ('Is this calculator valid for IEC cable systems?','No. It uses NEC Chapter 9 tables for North American conduit. IEC installations size conduit and trunking by the cable maker\'s outer diameter and the space factor in local rules.')],
 ymal=('instrument-cable-schedule','Instrument cable schedule guide'),
 js=DATA+r'''
(function(){var $=function(i){return document.getElementById(i)},rows=[{s:2,n:4},{s:1,n:1}];
function f(x,d){return x.toFixed(d)}
function draw(){$('cf-list').innerHTML=rows.map(function(r,i){return '<div class="cf-w"><select data-i="'+i+'" class="cf-s" aria-label="Wire size">'+SZ.map(function(s,k){return '<option value="'+k+'"'+(k===r.s?' selected':'')+'>'+s+(k<13?' AWG':' kcmil')+' THHN</option>'}).join('')+'</select><input data-i="'+i+'" class="cf-n" type="number" min="0" step="1" value="'+r.n+'" aria-label="Number of wires"><button type="button" class="cf-x" data-i="'+i+'" aria-label="Remove">×</button></div>'}).join('');
 document.querySelectorAll('#cf-list .cf-s').forEach(function(e){e.addEventListener('change',function(){rows[+e.dataset.i].s=+e.value;calc()})});
 document.querySelectorAll('#cf-list .cf-n').forEach(function(e){e.addEventListener('input',function(){rows[+e.dataset.i].n=Math.max(0,Math.floor(+e.value||0));calc()})});
 document.querySelectorAll('#cf-list .cf-x').forEach(function(e){e.addEventListener('click',function(){rows.splice(+e.dataset.i,1);draw()})});calc()}
function calc(){var t=$('cf-t').value,A=CON[t],cnt=0,area=0,parts=[];rows.forEach(function(r){if(r.n>0){cnt+=r.n;area+=r.n*THHN[r.s];parts.push(r.n+' × '+THHN[r.s]+' ('+SZ[r.s]+')')}});
 var lim=$('cf-nip').checked?60:(cnt===1?53:cnt===2?31:40),pick=-1;
 for(var i=0;i<A.length;i++)if(cnt&&area/A[i]*100<=lim){pick=i;break}
 $('cf-out').innerHTML='<div class="ibuc-o main"><span>Smallest '+CONN[t]+'</span><b>'+(cnt?(pick<0?'Larger than 4 in':TS[pick]+' in'):'Add wires')+'</b></div><div class="ibuc-o"><span>Total conductor area</span><b>'+f(area,4)+' in²</b></div><div class="ibuc-o"><span>Conductors</span><b>'+cnt+'</b></div><div class="ibuc-o"><span>Fill limit</span><b>'+lim+'%</b></div>'+(pick>=0?'<div class="ibuc-o"><span>Fill in '+TS[pick]+' in</span><b>'+f(area/A[pick]*100,1)+'%</b></div>':'');
 $('cf-steps').innerHTML=cnt?['Wire area (NEC Chapter 9 Table 5): '+parts.join(' + ')+' = '+f(area,4)+' in²','Number of conductors = '+cnt+', so the fill limit is '+lim+'% (Table 1'+($('cf-nip').checked?', nipple rule':'')+')',
  pick>=0?TS[pick]+' in '+CONN[t]+' has '+A[pick]+' in² (Table 4): '+f(area,4)+' ÷ '+A[pick]+' = '+f(area/A[pick]*100,1)+'% ≤ '+lim+'%':'Even 4 in conduit is over the limit: split the run or use a larger raceway'].map(function(x){return '<li>'+x+'</li>'}).join(''):'<li>Add at least one wire.</li>';
 var h='<h3 style="margin-top:18px">Fill by trade size</h3><div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Trade size</th><th>Area in²</th><th>Allowed in² at '+lim+'%</th><th>Your fill</th><th>Result</th></tr></thead><tbody>';
 A.forEach(function(a,i){var p=cnt?area/a*100:0,ok=cnt&&p<=lim;h+='<tr class="'+(i===pick?'cf-pick':ok?'cf-ok':'cf-bad')+'"><td>'+TS[i]+' in</td><td>'+a+'</td><td>'+f(a*lim/100,3)+'</td><td>'+f(p,1)+'%</td><td>'+(ok?'OK':'Over')+'</td></tr>'});
 h+='</tbody></table></div>';
 var s=rows.length?rows[0].s:2;h+='<h3 style="margin-top:18px">Maximum '+SZ[s]+(s<13?' AWG':' kcmil')+' THHN wires of one size</h3><div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Trade size</th><th>Max wires (40%)</th></tr></thead><tbody>';
 A.forEach(function(a){var q=a*0.40/THHN[s],n=Math.floor(q);if(q-n>=0.8)n++;if(n<3){n=a*0.53>=THHN[s]?(a*0.31>=2*THHN[s]?2:1):0}h+='<tr><td>'+TS[A.indexOf(a)]+' in</td><td>'+n+'</td></tr>'});
 $('cf-tab').innerHTML=h+'</tbody></table></div><p class="tl-small">Counts use NEC Chapter 9 Table 1 Note 7: a decimal of 0.8 or more rounds up when all conductors are the same size.</p>'}
$('cf-t').addEventListener('change',calc);$('cf-nip').addEventListener('change',calc);
$('cf-add').addEventListener('click',function(){rows.push({s:0,n:1});draw()});draw();})();''')

WIRE=dict(sec='electrical-selection',slug='wire-gauge-calculator',short='Ampacity and voltage drop, AWG and mm²',
 title='Wire Gauge Calculator: Size by Amps, Distance and Voltage Drop',
 desc='Wire gauge calculator: enter load amps, voltage and run length to get the copper AWG size by NEC 310.16 ampacity and voltage drop, with the mm² equivalent.',
 h1='Wire Gauge Calculator (Amps, Distance, Voltage Drop)',
 intro='Find the right copper wire size for a circuit. The calculator checks both NEC 310.16 ampacity and voltage drop over the run length and gives the larger of the two.',
 pills=['NEC 310.16 ampacity','Voltage drop check','Single phase, three phase, DC','AWG and mm²'],
 css=CSS+'''
.ibuc .wg-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:12px}
.ibuc tr.wg-pick td{background:#d2efdc;font-weight:700}''',
 tool='''<div class="wg-g">
<div class="ibuc-field"><label for="wg-i">Load current (A)</label><input id="wg-i" type="number" value="30" min="0" step="any"></div>
<div class="ibuc-field"><label for="wg-v">Voltage (V)</label><input id="wg-v" type="number" value="240" min="1" step="any"></div>
<div class="ibuc-field"><label for="wg-p">System</label><select id="wg-p"><option value="1">Single phase</option><option value="3">Three phase</option><option value="0">DC</option></select></div>
<div class="ibuc-field"><label for="wg-l">One way length</label><div class="tl-row" style="margin:0"><input id="wg-l" type="number" value="150" min="0" step="any" style="flex:1"><select id="wg-lu" style="width:auto"><option value="1">ft</option><option value="3.28084">m</option></select></div></div>
<div class="ibuc-field"><label for="wg-vd">Max voltage drop (%)</label><input id="wg-vd" type="number" value="3" min="0.5" step="0.5"></div>
<div class="ibuc-field"><label for="wg-t">Terminal temperature rating</label><select id="wg-t"><option value="0">60 °C</option><option value="1" selected>75 °C</option><option value="2">90 °C</option></select></div>
</div>
<label style="font-size:14px;display:block;margin:4px 0 10px"><input type="checkbox" id="wg-c"> Continuous load (3 hours or more): size for 125%</label>
<div class="ibuc-out" id="wg-out"></div>
<div class="ibuc-steps-box"><b>How this result was calculated</b><ol id="wg-steps"></ol></div>
<div id="wg-tab"></div>''',
 how='''<h2>How Wire Size Is Chosen</h2>
<p>A wire must pass two checks. First, its ampacity from NEC Table 310.16 must be at least the load current (125% of it for continuous loads). Second, the voltage drop over the run must stay within a sensible limit, commonly 3% for a branch circuit and 5% for feeder plus branch together (NEC informational notes). On long runs the voltage drop usually decides the size.</p>
<div class="ibuc-fbox">Single phase and DC: VD = 2 × I × R × L ÷ 1000<br>Three phase: VD = 1.732 × I × R × L ÷ 1000<br>R in Ω per 1000 ft (NEC Chapter 9 Table 8), L one way length in ft</div>
<h3>Worked example</h3>
<p>30 A at 240 V single phase, 150 ft one way, 75 °C terminals. Ampacity alone needs 10 AWG (35 A, protected at 30 A). Voltage drop with 10 AWG: 2 × 30 × 1.24 × 150 ÷ 1000 = 11.2 V = 4.7%, too high. 8 AWG gives 7.0 V = 2.9%, so 8 AWG is the answer.</p>
<h3>Small conductor limits</h3>
<p>NEC 240.4(D) caps overcurrent protection at 15 A for 14 AWG, 20 A for 12 AWG and 30 A for 10 AWG copper, whatever the table ampacity. The calculator applies these caps.</p>
<div class="ibuc-key"><b>Key insight:</b> most equipment terminals are rated 60 °C (circuits of 100 A or less) or 75 °C. Use the 90 °C column only as a starting point for derating, never above the terminal rating.</div>''',
 faq=[('What size wire do I need for 30 amps?','10 AWG copper on a 75 °C or 60 °C circuit, as long as the run is short. Over about 100 ft at 240 V the voltage drop pushes it to 8 AWG.'),
      ('What is the 3% voltage drop rule?','The NEC recommends (in informational notes) no more than 3% drop on a branch circuit and 5% total including the feeder, so equipment gets close to its rated voltage.'),
      ('Is the length one way or round trip?','Enter the one way distance from the panel to the load. The formula already doubles it for single phase and DC.'),
      ('What is the mm² equivalent of 10 AWG?','10 AWG is 5.26 mm². The nearest IEC sizes are 4 mm² and 6 mm²; pick the larger one when converting a design.'),
      ('Does this include derating for temperature or bundling?','No. For ambient above 30 °C or more than three current carrying conductors in a raceway, apply the NEC 310.15 correction and adjustment factors as well.')],
 ymal=('cable-derating-factors','Cable derating factors explained'),
 js=DATA+r'''
var AMP=[[15,20,30,40,55,70,85,95,110,125,145,165,195,215,240,260,280,320],[20,25,35,50,65,85,100,115,130,150,175,200,230,255,285,310,335,380],[25,30,40,55,75,95,115,130,145,170,195,225,260,290,320,350,380,430]];
var RES=[3.14,1.98,1.24,0.778,0.491,0.308,0.245,0.194,0.154,0.122,0.0967,0.0766,0.0608,0.0515,0.0429,0.0367,0.0321,0.0258];
var MM=[2.08,3.31,5.26,8.37,13.3,21.2,26.7,33.6,42.4,53.5,67.4,85.0,107,127,152,177,203,253];
var CAP=[15,20,30];
(function(){var $=function(i){return document.getElementById(i)};
function nm(k){return SZ[k]+(k<13?' AWG':' kcmil')}
function calc(){var I=+$('wg-i').value||0,V=+$('wg-v').value||0,ph=+$('wg-p').value,L=(+$('wg-l').value||0)*(+$('wg-lu').value),lim=+$('wg-vd').value||3,t=+$('wg-t').value,cont=$('wg-c').checked;
 var need=cont?I*1.25:I,k=ph===3?1.732:2;
 function amp(i){var a=AMP[t][i];return i<3?Math.min(a,CAP[i]):a}
 function vd(i){return k*I*RES[i]*L/1000}
 var ka=-1,kv=-1;for(var i=0;i<SZ.length;i++){if(ka<0&&amp(i)>=need)ka=i;if(kv<0&&V>0&&vd(i)/V*100<=lim)kv=i}
 var rec=(ka<0||kv<0)?-1:Math.max(ka,kv);
 $('wg-out').innerHTML='<div class="ibuc-o main"><span>Recommended copper size</span><b>'+(rec<0?'Over 500 kcmil: use parallel runs':nm(rec))+'</b></div>'+(rec>=0?'<div class="ibuc-o"><span>Metric equivalent</span><b>'+MM[rec]+' mm²</b></div><div class="ibuc-o"><span>Voltage drop</span><b>'+vd(rec).toFixed(2)+' V ('+(vd(rec)/V*100).toFixed(2)+'%)</b></div><div class="ibuc-o"><span>Ampacity used</span><b>'+amp(rec)+' A</b></div>':'')+'<div class="ibuc-o"><span>Size by ampacity only</span><b>'+(ka<0?'n/a':nm(ka))+'</b></div><div class="ibuc-o"><span>Size by voltage drop only</span><b>'+(kv<0?'n/a':nm(kv))+'</b></div>';
 var s=['Design current = '+I+' A'+(cont?' × 1.25 (continuous) = '+need.toFixed(1)+' A':''),
  'Ampacity check (NEC 310.16, '+['60','75','90'][t]+' °C column, 240.4(D) caps): '+(ka<0?'no size up to 500 kcmil':nm(ka)+' carries '+amp(ka)+' A ≥ '+need.toFixed(1)+' A'),
  'Voltage drop check: VD = '+k+' × '+I+' × R × '+L.toFixed(0)+' ft ÷ 1000; '+(kv<0?'no size meets '+lim+'%':nm(kv)+' (R = '+RES[kv]+' Ω/1000 ft) gives '+vd(kv).toFixed(2)+' V = '+(vd(kv)/V*100).toFixed(2)+'% ≤ '+lim+'%'),
  rec<0?'Use parallel conductors or a higher voltage':'Take the larger of the two: '+nm(rec)];
 $('wg-steps').innerHTML=s.map(function(x){return '<li>'+x+'</li>'}).join('');
 var h='<h3 style="margin-top:18px">All sizes for this circuit</h3><div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Size</th><th>mm²</th><th>Ampacity A</th><th>R Ω/1000 ft</th><th>Drop V</th><th>Drop %</th></tr></thead><tbody>';
 for(var i=0;i<SZ.length;i++){var d=vd(i);h+='<tr'+(i===rec?' class="wg-pick"':'')+'><td>'+nm(i)+'</td><td>'+MM[i]+'</td><td>'+amp(i)+'</td><td>'+RES[i]+'</td><td>'+d.toFixed(2)+'</td><td>'+(V?(d/V*100).toFixed(2):'')+'</td></tr>'}
 $('wg-tab').innerHTML=h+'</tbody></table></div><p class="tl-small">Copper conductors, ampacity from NEC Table 310.16 (not more than three current carrying conductors, 30 °C ambient), resistance from NEC Chapter 9 Table 8 (uncoated stranded copper at 75 °C).</p>'}
document.querySelectorAll('#tl-app input, #tl-app select').forEach(function(e){e.addEventListener('input',calc);e.addEventListener('change',calc)});calc();})();''')
ELEC=[CONDUIT,WIRE]
