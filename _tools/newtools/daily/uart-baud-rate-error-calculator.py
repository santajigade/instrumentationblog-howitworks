from tools_logic import CSS
import json
B='https://www.instrumentationblog.in/tools/communication-protocols/'
# Microchip ATmega8A datasheet, 24.8.3 Asynchronous Operational Range, Tables 24-2 (U2X=0) and 24-3 (U2X=1)
# D: [recommended max receiver error, max total error +, max total error -]
R16={5:[3.0,6.67,-6.8],6:[2.5,5.79,-5.88],7:[2.0,5.11,-5.19],8:[2.0,4.58,-4.54],9:[1.5,4.14,-4.19],10:[1.5,3.78,-3.83]}
R8={5:[2.5,5.66,-5.88],6:[2.0,4.92,-5.08],7:[1.5,4.35,-4.48],8:[1.5,3.90,-4.00],9:[1.5,3.53,-3.61],10:[1.0,3.23,-3.30]}
DATA=json.dumps({'16':R16,'8':R8})
BAUDS=[1200,2400,4800,9600,14400,19200,28800,38400,57600,76800,115200,230400]
T=dict(sec='communication-protocols',slug='uart-baud-rate-error-calculator',short='Divisor, actual baud and percent error for any clock',
 title='UART Baud Rate Error Calculator: Divisor, UBRR and Error %',
 desc='Free UART baud rate error calculator: enter the clock and baud rate to get the divisor, UBRR, actual baud and percent error, checked against receiver limits.',
 h1='UART Baud Rate Error Calculator',
 intro='Enter the microcontroller or UART clock, the baud rate and the sampling mode. The calculator gives the nearest divisor, the baud rate you really get, the percent error and whether a receiver will still read the frame reliably.',
 pills=['16x and 8x sampling','UBRR register value','Receiver error limits','Full baud rate table'],
 test="document.getElementById('ub-err').textContent==='-3.55 %' && document.getElementById('ub-n').textContent==='8' && document.querySelector('#ub-tab tr.ub-cur td:nth-child(3)').textContent==='-3.55'",
 css=CSS+'''
.ibuc .ub-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:12px}
.ibuc .ub-g input{flex:1;min-width:0}
.ibuc tr.ub-cur td{background:#f3edfc;font-weight:700}
.ibuc .ub-ok{color:#1d7a35;font-weight:700}.ibuc .ub-mid{color:#a86400;font-weight:700}.ibuc .ub-bad{color:#b3261e;font-weight:700}''',
 tool='''<div class="ub-g">
<div class="ibuc-field"><label for="ub-f">Clock frequency (MHz)</label><input id="ub-f" type="number" value="16" step="any" min="0"></div>
<div class="ibuc-field"><label for="ub-b">Baud rate</label><input id="ub-b" type="number" value="115200" step="1" min="1" list="ub-bl"><datalist id="ub-bl">'''+''.join(f'<option value="{b}">' for b in BAUDS)+'''</datalist></div>
<div class="ibuc-field"><label for="ub-s">Sampling</label><select id="ub-s"><option value="16" selected>16x, normal speed (U2X = 0)</option><option value="8">8x, double speed (U2X = 1)</option></select></div>
<div class="ibuc-field"><label for="ub-d">Data plus parity bits</label><select id="ub-d"><option>5</option><option>6</option><option>7</option><option selected>8</option><option>9</option><option>10</option></select></div>
</div>
<div class="tl-row" style="margin-top:10px"><span class="tl-small">Examples:</span><button type="button" class="tl-btn" data-f="16" data-b="115200">16 MHz, 115200</button><button type="button" class="tl-btn" data-f="16" data-b="9600">16 MHz, 9600</button><button type="button" class="tl-btn" data-f="14.7456" data-b="115200">14.7456 MHz, 115200</button><button type="button" class="tl-btn" data-f="1" data-b="9600">1 MHz, 9600</button></div>
<div class="ibuc-status ibuc-warn" id="ub-w" style="display:none"></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Baud rate error</span><b id="ub-err"></b></div><div class="ibuc-o main"><span>UBRR register value</span><b id="ub-n"></b></div><div class="ibuc-o"><span>Divisor</span><b id="ub-div"></b></div><div class="ibuc-o"><span>Actual baud rate</span><b id="ub-act"></b></div><div class="ibuc-o"><span>Verdict</span><b id="ub-v"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="ub-steps"></ol></div>
<h3 style="margin-top:18px">Standard baud rates at this clock</h3>
<div class="ibuc-tw"><table class="ibuc-t" id="ub-tab"></table></div>''',
 how='''<h2>How UART Baud Rate Error Is Calculated</h2>
<p>A UART does not have a free choice of baud rate. It divides its clock by a whole number, then samples each bit several times: 16 samples per bit in normal mode, 8 in double speed mode on AVR and many other chips. Because the divisor must be an integer, the baud rate you get is usually a little off the one you asked for. That difference is the baud rate error.</p>
<div class="ibuc-fbox">Divisor = round(f<sub>clk</sub> &divide; (S &times; baud)), UBRR = Divisor &minus; 1<br>Actual baud = f<sub>clk</sub> &divide; (S &times; Divisor)<br>Error % = (Actual baud &divide; baud &minus; 1) &times; 100, S = 16 or 8</div>
<p>The error formula is the one in the Microchip ATmega datasheet. The datasheet tables list the same results rounded to one decimal: at 16 MHz, 9600 baud gives UBRR 103 and 0.2 %, 57600 gives UBRR 16 and 2.1 %, and 115200 gives UBRR 8 and &minus;3.5 %.</p>
<h3>How much error is acceptable</h3>
<p>The receiver resynchronises on every start bit, so the error builds up only across one frame. Longer frames tolerate less. The datasheet gives these limits, assuming the transmitter and receiver share the total error equally.</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Data + parity bits</th><th>Recommended max receiver error, 16x</th><th>Max total error, 16x</th><th>Recommended max receiver error, 8x</th></tr></thead><tbody>'''+''.join(f'<tr><td>{d}</td><td>&plusmn;{R16[d][0]:.1f} %</td><td>+{R16[d][1]} / {R16[d][2]} %</td><td>&plusmn;{R8[d][0]:.1f} %</td></tr>' for d in range(5,11))+'''</tbody></table></div>
<p>The common 8N1 frame counts as 8 bits. With a parity bit it counts as 9.</p>
<h3>Worked example</h3>
<p>An Arduino Uno class board runs at 16 MHz and must talk at 115200 baud with 16x sampling. 16,000,000 &divide; (16 &times; 115200) = 8.68, so the divisor rounds to 9 and UBRR = 8. The actual rate is 16,000,000 &divide; (16 &times; 9) = 111111 baud, an error of &minus;3.55 %. That is outside the recommended &plusmn;2.0 % for 8 bits, but inside the maximum total error of &minus;4.54 %, so it only works when the other end is almost exact. The tool opens with this case.</p>
<p>Double speed gives divisor 17, UBRR 16 and +2.12 %, still above the &plusmn;1.5 % recommended in that mode. The clean fix is a baud rate crystal such as 14.7456 MHz or 11.0592 MHz, which gives 0.00 % at every standard rate.</p>
<div class="ibuc-key"><b>Key insight:</b> a ceramic resonator can drift by 2 % or more on its own, so keep the divisor error well below the limit when the clock is not a crystal. For Modbus RTU links the character timing also depends on the baud rate: see the <a href="'''+B+'''modbus-rtu-timing-calculator/">Modbus RTU timing calculator</a>.</div>
<p>For CAN networks the same idea of clock division sets the bit time: use the <a href="'''+B+'''can-bus-bit-timing-calculator/">CAN bus bit timing calculator</a>. To check a frame checksum use the <a href="'''+B+'''crc-calculator/">CRC calculator</a>.</p>''',
 faq=[('What is an acceptable UART baud rate error?','For an 8 bit frame with 16x sampling, the Microchip datasheet recommends within &plusmn;2.0 % at the receiver. The datasheet marks settings under 0.5 % as the best choices.'),
      ('Why does 115200 baud not work at 16 MHz?','The nearest divisor gives 111111 baud, an error of &minus;3.5 %, which is outside the recommended &plusmn;2 % for 8 bits.'),
      ('What crystal gives 0 % baud rate error?','Baud rate crystals such as 1.8432, 7.3728, 11.0592 and 14.7456 MHz divide exactly into all standard rates.'),
      ('What is UBRR?','The USART Baud Rate Register on AVR microcontrollers. It holds the divisor minus 1: UBRR = f &divide; (16 &times; baud) &minus; 1 in normal mode.'),
      ('Does double speed mode reduce baud rate error?','It halves the samples per bit, which gives a finer divisor and sometimes a smaller error, but the receiver tolerates less error in that mode.')],
 ymal=('uart-communication-frame-baud-rate','UART Communication: 5 Frame Parts and Baud Rate Made Easy'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},L='''+DATA+r''',BA='''+json.dumps(BAUDS)+r''';
function one(f,b,s){var d=Math.round(f/(s*b));if(d<1)d=1;var a=f/(s*d);return {d:d,n:d-1,a:a,e:(a/b-1)*100}}
function fe(e){var t=e.toFixed(2);return t==='-0.00'?'0.00':t}
function calc(){var f=+$('ub-f').value*1e6,b=+$('ub-b').value,s=$('ub-s').value,D=$('ub-d').value,w=$('ub-w'),lim=L[s][D];
 if(!(f>0)||!(b>0)){w.style.display='';w.textContent='Enter a clock and a baud rate greater than zero.';['err','n','div','act','v'].forEach(function(k){$('ub-'+k).textContent='-'});$('ub-steps').innerHTML='';$('ub-tab').innerHTML='';return}
 var r=one(f,b,+s),raw=f/(+s*b);w.style.display=raw<0.5?'':'none';if(raw<0.5)w.textContent='The clock is too slow for this baud rate: even a divisor of 1 is far off.';
 var e=r.e,v,cl;if(Math.abs(e)<=lim[0]){v='OK';var vx='within the recommended &plusmn;'+lim[0].toFixed(1)+' %';cl='ub-ok'}else if(e<=lim[1]&&e>=lim[2]){v='Marginal';vx='outside the recommended &plusmn;'+lim[0].toFixed(1)+' % but inside the maximum total error, so it works only if the other end is exact';cl='ub-mid'}else{v='Fails';vx='beyond the maximum total error, frames will be misread';cl='ub-bad'}
 $('ub-err').textContent=fe(e)+' %';$('ub-n').textContent=r.n;$('ub-div').textContent=r.d;$('ub-act').textContent=(Math.round(r.a*10)/10)+' baud';$('ub-v').textContent=v;$('ub-v').className=cl;
 var st=['Clock '+(f/1e6)+' MHz, target '+b+' baud, '+s+' samples per bit, '+D+' data plus parity bits'];
 st.push('Exact divisor = '+(f/1e6)+' MHz &divide; ('+s+' &times; '+b+') = '+raw.toFixed(3));
 st.push('Rounded to the nearest whole number: '+r.d+', so UBRR = '+r.d+' &minus; 1 = '+r.n);
 st.push('Actual baud = '+(f/1e6)+' MHz &divide; ('+s+' &times; '+r.d+') = '+(Math.round(r.a*10)/10));
 st.push('Error = ('+(Math.round(r.a*10)/10)+' &divide; '+b+' &minus; 1) &times; 100 = '+fe(e)+' %');
 st.push('Limit for '+D+' bits at '+s+'x: recommended &plusmn;'+lim[0].toFixed(1)+' %, maximum total +'+lim[1]+' / '+lim[2]+' %. Verdict: '+v+', '+vx+(r.n>4095?'. Note: UBRR above 4095 does not fit a 12 bit AVR register':''));
 $('ub-steps').innerHTML=st.map(function(x){return '<li>'+x+'</li>'}).join('');
 var h='<thead><tr><th>Baud</th><th>UBRR 16x</th><th>Error 16x %</th><th>UBRR 8x</th><th>Error 8x %</th></tr></thead><tbody>',list=BA.slice();if(list.indexOf(b)<0){list.push(b);list.sort(function(x,y){return x-y})}
 list.forEach(function(x){var a=one(f,x,16),c=one(f,x,8);h+='<tr class="'+(x===b?'ub-cur':'')+'"><td>'+x+'</td><td>'+a.n+'</td><td>'+fe(a.e)+'</td><td>'+c.n+'</td><td>'+fe(c.e)+'</td></tr>'});
 $('ub-tab').innerHTML=h+'</tbody>'}
Array.prototype.forEach.call(document.querySelectorAll('#tl-app [data-f]'),function(btn){btn.addEventListener('click',function(){$('ub-f').value=btn.getAttribute('data-f');$('ub-b').value=btn.getAttribute('data-b');calc()})});
['ub-f','ub-b','ub-s','ub-d'].forEach(function(i){$(i).addEventListener('input',calc);$(i).addEventListener('change',calc)});calc();})();''')
