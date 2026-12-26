from tools_more import EX
# Sources opened 2026-12-26:
# IEC 60364 5 52 Annex G via cabledatasheet.com (maximum value of voltage drop iec 60364 5 52):
#   u = b (rho1 L/S cos phi + lambda L sin phi) Ib, b = 1 three phase (u phase to neutral), 2 single phase,
#   rho1 = 1.25 x rho20 = 0.0225 ohm mm2/m copper, 0.036 aluminium, lambda = 0.08 mohm/m, du% = 100 u/U0;
#   Table G.52.1 limits: type A (public LV) lighting 3 %, other 5 %; type B (private supply) 6 % and 8 %.
# Schneider Electrical Installation Guide (electrical-installation.org, Calculation of voltage drop in steady load conditions):
#   single phase dU = 2 Ib (R cos + X sin) L, three phase dU = sqrt3 Ib (R cos + X sin) L (phase to phase),
#   R = 23.7 ohm mm2/km copper, 37.6 aluminium (CENELEC TR 50480), X = 0.08 ohm/km;
#   examples: 70 mm2 Cu 3 phase 150 A 50 m = 4.4 V, 2.5 mm2 Cu single phase 20 A 20 m = 7.6 V (this tool: 4.40 V and 7.58 V).
T=dict(sec='electrical-selection',slug='cable-voltage-drop-calculator',short='1 phase, 3 phase and DC, copper and aluminium, mV/A/m and %',
 title='Cable Voltage Drop Calculator: 1 Phase, 3 Phase and DC (IEC)',
 desc='Free cable voltage drop calculator: single phase, three phase or DC, copper or aluminium. Get volts, percent and mV/A/m per IEC 60364 5 52 Annex G.',
 h1='Cable Voltage Drop Calculator',
 intro='Enter the supply, load current, cable length, conductor size and power factor. The cable voltage drop calculator gives the drop in volts and percent, the mV/A/m value, and a table of every size showing which ones meet your limit.',
 pills=['1 phase, 3 phase, DC','Copper and aluminium','IEC 60364 5 52 Annex G','Smallest size that passes'],
 test="document.getElementById('vd-v').textContent==='8.39 V' && document.getElementById('vd-p').textContent==='2.10 %'",
 css=EX+'''
.ibuc .vd-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:12px}
.ibuc #vd-tab td{text-align:center;white-space:nowrap}
.ibuc #vd-tab tr.vd-cur td{outline:2px solid #1e63b8;outline-offset:-2px;font-weight:700}
.ibuc .vd-w{display:none;background:#fff4e0;color:#7c4a03;border-radius:10px;padding:10px 12px;margin:10px 0;font-weight:600}''',
 tool='''<div class="tl-ex">Examples: <button type="button" data-x="3,400,30,50,m,cu,6,0.85,a,5">30 A motor feeder 400 V</button><button type="button" data-x="1,230,16,30,m,cu,2.5,1,a,3">16 A lighting 230 V</button><button type="button" data-x="dc,24,2,100,m,cu,1.5,1,a,5">24 V DC field device</button><button type="button" data-x="3,400,200,120,m,al,95,0.8,a,5">200 A aluminium feeder</button><button type="button" data-x="1,120,15,100,ft,cu,2.5,1,a,3">120 V 100 ft run</button></div>
<div class="vd-g"><div class="ibuc-field"><label for="vd-ph">Supply</label><select id="vd-ph"><option value="1">Single phase AC</option><option value="3" selected>Three phase AC</option><option value="dc">DC (2 wire)</option></select></div>
<div class="ibuc-field"><label for="vd-u" id="vd-ul">Voltage (V)</label><input type="number" id="vd-u" value="400" min="1" step="any"></div>
<div class="ibuc-field"><label for="vd-i">Load current (A)</label><input type="number" id="vd-i" value="30" min="0" step="any"></div>
<div class="ibuc-field"><label for="vd-l">Cable length (one way)</label><input type="number" id="vd-l" value="50" min="0" step="any"></div>
<div class="ibuc-field"><label for="vd-lu">Length unit</label><select id="vd-lu"><option value="m" selected>metres</option><option value="ft">feet</option></select></div>
<div class="ibuc-field"><label for="vd-m">Conductor</label><select id="vd-m"><option value="cu" selected>Copper</option><option value="al">Aluminium</option></select></div>
<div class="ibuc-field"><label for="vd-s">Size (mm²)</label><select id="vd-s"></select></div>
<div class="ibuc-field" id="vd-pfw"><label for="vd-pf">Power factor cos φ</label><input type="number" id="vd-pf" value="0.85" min="0" max="1" step="0.01"></div>
<div class="ibuc-field"><label for="vd-rb">Resistivity basis</label><select id="vd-rb"><option value="a" selected>IEC 60364 5 52 Annex G</option><option value="t">CENELEC TR 50480</option></select></div>
<div class="ibuc-field"><label for="vd-lim">Limit (%)</label><input type="number" id="vd-lim" value="5" min="0.1" step="any"></div></div>
<div class="vd-w" id="vd-w"></div>
<div class="ibuc-out" id="vd-out"><div class="ibuc-o main"><span>Voltage drop</span><b id="vd-v"></b></div><div class="ibuc-o"><span>Percent drop</span><b id="vd-p"></b></div><div class="ibuc-o"><span>Voltage at load</span><b id="vd-e"></b></div><div class="ibuc-o"><span>mV/A/m</span><b id="vd-mv"></b></div><div class="ibuc-o"><span>Smallest size within limit</span><b id="vd-min"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="vd-steps"></ol></div>
<div class="ibuc-tw"><table class="ibuc-t" id="vd-tab"><thead><tr><th>Size (mm²)</th><th>mV/A/m</th><th>Drop (V)</th><th>Drop (%)</th><th>Result</th></tr></thead><tbody></tbody></table></div>
<p class="tl-small">Green rows meet the limit, red rows do not; the blue outline is the size you picked. Three phase drop is line to line and the percent is of the line voltage (the same percent as phase to neutral). Reactance is taken as 0.08 mΩ/m for AC. The cable must also carry the current (ampacity) and clear faults in time; this tool checks voltage drop only.</p>''',
 how='''<h2>How Cable Voltage Drop Is Calculated</h2>
<p>Every conductor has resistance, so the voltage at the load is lower than at the supply. Too much drop makes motors run hot and stall at start, lamps dim and 24 V instruments reset. IEC 60364 5 52 Annex G gives a simple formula that this calculator uses.</p>
<div class="ibuc-fbox">u = b &times; ( &rho;1 &times; L &divide; S &times; cos &phi; + &lambda; &times; L &times; sin &phi; ) &times; Ib<br>&Delta;u % = 100 &times; u &divide; U0<br>b = 2 for single phase and DC, b = 1 for three phase (u is then phase to neutral)<br>Three phase line drop = &radic;3 &times; u</div>
<p>&rho;1 is the resistivity in normal service, taken as 1.25 times the value at 20 °C: 0.0225 Ω mm²/m for copper and 0.036 Ω mm²/m for aluminium. L is the one way length in metres, S the cross section in mm², Ib the load current and &lambda; the reactance per metre, 0.08 mΩ/m when no other data is known. For DC there is no reactance and cos &phi; = 1. The Schneider Electrical Installation Guide uses the same formula with 23.7 and 37.6 Ω mm²/km from CENELEC TR 50480, which you can pick as the resistivity basis.</p>
<h3>Recommended limits</h3>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Installation (IEC 60364 5 52 Table G.52.1)</th><th>Lighting</th><th>Other uses</th></tr></thead><tbody>
<tr><td>A: supplied directly from a public LV network</td><td>3 %</td><td>5 %</td></tr>
<tr><td>B: supplied from a private LV supply</td><td>6 %</td><td>8 %</td></tr>
</tbody></table></div>
<p>Beyond 100 m of main wiring the limit may rise by 0.005 percent per metre, up to 0.5 percent extra. Motor starting current gives a larger temporary drop, so check starting separately.</p>
<h3>Worked example</h3>
<p>A three phase 400 V motor feeder carries 30 A over 50 m of 6 mm² copper at cos &phi; = 0.85 (sin &phi; = 0.5268). Resistance per metre: 0.0225 &divide; 6 = 3.75 mΩ/m. Per metre term: 3.75 &times; 0.85 + 0.08 &times; 0.5268 = 3.2296 mΩ/m. Phase to neutral drop u = 1 &times; 3.2296 &times; 50 &times; 30 &divide; 1000 = 4.844 V, which is 4.844 &divide; 230.9 = 2.10 percent. The line to line drop is &radic;3 &times; 4.844 = 8.39 V, also 2.10 percent of 400 V, inside the 5 percent limit. The calculator shows 8.39 V and 2.10 % by default.</p>
<div class="ibuc-key"><b>Key insight:</b> the mV/A/m value lets you check any run in your head: drop in volts = mV/A/m &times; amps &times; metres &divide; 1000. For 2.5 mm² copper single phase it is 18 mV/A/m, so 16 A over 30 m drops 8.64 V.</div>
<p>To pick the size by current, use the <a href="https://www.instrumentationblog.in/tools/electrical-selection/wire-gauge-calculator/">wire gauge calculator</a>, and for the protective device the <a href="https://www.instrumentationblog.in/tools/electrical-selection/circuit-breaker-size-calculator/">circuit breaker size calculator</a>. More sizing tools are in the <a href="https://www.instrumentationblog.in/calculators/electrical/">electrical calculators</a>.</p>''',
 faq=[('What is the formula for voltage drop in a three phase cable?','Line drop = √3 × Ib × L × (R cos φ + X sin φ), with R and X per metre. Per IEC 60364 5 52, R = 0.0225 ÷ S Ω/m for copper and X = 0.08 mΩ/m.'),
      ('What is the maximum allowed voltage drop?','IEC 60364 5 52 recommends 3 % for lighting and 5 % for other loads when supplied from the public LV network, and 6 % and 8 % from a private supply.'),
      ('How do I calculate single phase voltage drop?','Drop = 2 × Ib × L × (R cos φ + X sin φ). The factor 2 counts the line and the neutral conductor.'),
      ('What is mV/A/m?','Millivolts of drop per amp per metre of cable. Multiply it by the current and the length and divide by 1000 to get the drop in volts.'),
      ('Why does aluminium cable have more voltage drop than copper?','Aluminium resistivity is about 1.6 times that of copper (0.036 against 0.0225 Ω mm²/m), so for the same size the drop is about 60 % higher.')],
 ymal=('voltage-drop-calculation','Voltage Drop Calculation for Long Cable Runs: Formula, Examples and Calculator'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)};
var SZ={cu:[1,1.5,2.5,4,6,10,16,25,35,50,70,95,120,150,185,240,300],al:[16,25,35,50,70,95,120,150,185,240,300]},RHO={a:{cu:0.0225,al:0.036},t:{cu:0.0237,al:0.0376}},LAM=0.00008;
function num(i){return $(i).value===''?NaN:+$(i).value}
function sizes(keep){var m=$('vd-m').value,c=keep||$('vd-s').value;$('vd-s').innerHTML=SZ[m].map(function(s){return '<option value="'+s+'">'+s+'</option>'}).join('');
 if(SZ[m].indexOf(+c)>=0)$('vd-s').value=String(+c);else $('vd-s').value=String(SZ[m][0])}
function drop(ph,U,I,L,S,pf,rho){var sn=Math.sqrt(Math.max(0,1-pf*pf)),dc=ph==='dc',per=(rho/S*(dc?1:pf)+(dc?0:LAM*sn)),b=ph==='3'?1:2,u=b*per*L*I,U0=ph==='3'?U/Math.sqrt(3):U,
 line=ph==='3'?u*Math.sqrt(3):u,mv=(ph==='3'?Math.sqrt(3):2)*per*1000;return {per:per,u:u,line:line,pc:100*u/U0,mv:mv,U0:U0}}
function warn(t){$('vd-w').textContent=t;$('vd-w').style.display='';$('vd-out').style.display='none';$('vd-steps').innerHTML=''}
function calc(){var ph=$('vd-ph').value,U=num('vd-u'),I=num('vd-i'),L0=num('vd-l'),ft=$('vd-lu').value==='ft',m=$('vd-m').value,S=+$('vd-s').value,pf=ph==='dc'?1:num('vd-pf'),rb=$('vd-rb').value,lim=num('vd-lim'),rho=RHO[rb][m],st=[];
 $('vd-pfw').style.display=ph==='dc'?'none':'';$('vd-ul').textContent=ph==='3'?'Voltage, line to line (V)':'Voltage (V)';$('vd-w').style.display='none';$('vd-out').style.display='';
 if(!(U>0)){warn('Enter a supply voltage above zero.');return}if(!(I>0)){warn('Enter a load current above zero.');return}if(!(L0>0)){warn('Enter a cable length above zero.');return}
 if(!(pf>=0&&pf<=1)){warn('Enter a power factor from 0 to 1.');return}if(!(lim>0)){warn('Enter a limit above zero.');return}
 var L=ft?L0*0.3048:L0,d=drop(ph,U,I,L,S,pf,rho),sn=Math.sqrt(1-pf*pf);
 if(ft)st.push('Length: '+L0+' ft × 0.3048 = '+(+L.toFixed(3))+' m');
 st.push('Resistance: ρ1 ÷ S = '+rho+' ÷ '+S+' = '+(rho/S*1000).toFixed(4)+' mΩ/m ('+(m==='cu'?'copper':'aluminium')+', '+(rb==='a'?'IEC 60364 5 52 Annex G':'CENELEC TR 50480')+')');
 if(ph==='dc')st.push('DC: no reactance, so the per metre term is '+(d.per*1000).toFixed(4)+' mΩ/m');
 else st.push('Per metre term: R cos φ + X sin φ = '+(rho/S*1000).toFixed(4)+' × '+pf+' + 0.08 × '+sn.toFixed(4)+' = '+(d.per*1000).toFixed(4)+' mΩ/m');
 if(ph==='3'){st.push('Phase to neutral drop u = 1 × '+(d.per*1000).toFixed(4)+' × '+(+L.toFixed(3))+' × '+I+' ÷ 1000 = '+d.u.toFixed(3)+' V');
  st.push('Percent = 100 × '+d.u.toFixed(3)+' ÷ '+d.U0.toFixed(1)+' V = '+d.pc.toFixed(2)+' %');st.push('Line to line drop = √3 × '+d.u.toFixed(3)+' = '+d.line.toFixed(2)+' V')}
 else{st.push('Drop u = 2 × '+(d.per*1000).toFixed(4)+' × '+(+L.toFixed(3))+' × '+I+' ÷ 1000 = '+d.u.toFixed(3)+' V (line and return conductor)');st.push('Percent = 100 × '+d.u.toFixed(3)+' ÷ '+U+' V = '+d.pc.toFixed(2)+' %')}
 st.push('mV/A/m = '+(ph==='3'?'√3':'2')+' × '+(d.per*1000).toFixed(4)+' = '+d.mv.toFixed(2)+', limit '+lim+' %: '+(d.pc<=lim?'passes':'fails'));
 var best='';$('vd-tab').tBodies[0].innerHTML=SZ[m].map(function(s){var x=drop(ph,U,I,L,s,pf,rho),ok=x.pc<=lim;if(ok&&!best)best=s;
  return '<tr class="'+(ok?'gc-ok':'gc-b')+(s===S?' vd-cur':'')+'"><td>'+s+'</td><td>'+x.mv.toFixed(2)+'</td><td>'+x.line.toFixed(2)+'</td><td>'+x.pc.toFixed(2)+'</td><td>'+(ok?'within limit':'too high')+'</td></tr>'}).join('');
 $('vd-v').textContent=d.line.toFixed(2)+' V';$('vd-p').textContent=d.pc.toFixed(2)+' %';$('vd-e').textContent=(U-d.line).toFixed(1)+' V';$('vd-mv').textContent=d.mv.toFixed(2);
 $('vd-min').textContent=best?best+' mm²':'none up to 300 mm²';
 if(d.pc>lim){$('vd-w').textContent='The drop is above your '+lim+' % limit. Use '+(best?best+' mm² or larger':'parallel cables or a higher voltage')+'.';$('vd-w').style.display=''}
 $('vd-steps').innerHTML=st.map(function(s){return '<li>'+s+'</li>'}).join('')}
function preset(b){var v=b.getAttribute('data-x').split(',');$('vd-ph').value=v[0];$('vd-u').value=v[1];$('vd-i').value=v[2];$('vd-l').value=v[3];$('vd-lu').value=v[4];$('vd-m').value=v[5];sizes(v[6]);$('vd-pf').value=v[7];$('vd-rb').value=v[8];$('vd-lim').value=v[9];calc()}
Array.prototype.forEach.call(document.querySelectorAll('#tl-app .tl-ex button'),function(b){b.addEventListener('click',function(){preset(b)})});
$('vd-m').addEventListener('change',function(){sizes();calc()});['vd-ph','vd-s','vd-lu','vd-rb'].forEach(function(i){$(i).addEventListener('change',calc)});
['vd-u','vd-i','vd-l','vd-pf','vd-lim'].forEach(function(i){$(i).addEventListener('input',calc)});sizes('6');calc();})();''')
