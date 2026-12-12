from tools_logic import CSS
T=dict(sec='digital-logic',slug='twos-complement-calculator',short='Signed binary 4 to 32 bits, Range, Overflow',
 title='Twos Complement Calculator: Signed Binary, Hex and Decimal',
 desc='Free twos complement calculator: convert signed decimal to binary and hex or back for 4 to 32 bits, with invert and add 1 steps, range and overflow check.',
 h1='Twos Complement Calculator',
 intro='Type a signed decimal number, a binary pattern or a hex value and pick the word size. The tool shows the twos complement binary, hex, signed and unsigned values, the invert and add 1 steps and warns when the number does not fit.',
 pills=['4, 8, 12, 16, 24, 32 bits','Decimal, binary or hex input','Invert and add 1 steps','Range and overflow'],
 test="document.getElementById('tc-bin').textContent.trim()==='1101 0011' && document.getElementById('tc-hex').textContent.trim()==='0xD3' && document.getElementById('tc-uns').textContent.trim()==='211'",
 css=CSS+'''
.ibuc .tc-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:12px;margin-bottom:12px}
.ibuc .tc-bits{display:flex;flex-wrap:wrap;gap:4px;margin:6px 0 14px}
.ibuc .tc-bits span{display:inline-flex;flex-direction:column;align-items:center;min-width:30px;border:1.5px solid #9fb2d6;border-radius:8px;padding:3px 2px;font:700 16px Consolas,Menlo,monospace;color:#13275e;background:#fff}
.ibuc .tc-bits span small{font:400 10px Arial,sans-serif;color:#8a94a6}
.ibuc .tc-bits span.on{background:#eaf2fe}.ibuc .tc-bits span.sg{border-color:#b02a52}
.ibuc .tc-bits span.sg small{color:#b02a52}
.ibuc #tc-tab td,.ibuc #tc-tab th{white-space:nowrap}''',
 tool='''<div class="tl-ex"><span>Examples:</span><button type="button" data-v="dec|-45|8">-45, 8 bit</button><button type="button" data-v="dec|-1|16">-1, 16 bit</button><button type="button" data-v="dec|-128|8">-128, 8 bit</button><button type="button" data-v="bin|1000|4">1000, 4 bit</button><button type="button" data-v="hex|FFFE|16">FFFE, 16 bit</button></div>
<div class="tc-g"><div class="ibuc-field"><label for="tc-m">Input type</label><select id="tc-m"><option value="dec">Signed decimal</option><option value="bin">Binary pattern</option><option value="hex">Hex pattern</option></select></div>
<div class="ibuc-field"><label for="tc-v">Value</label><input id="tc-v" type="text" value="-45" spellcheck="false" autocomplete="off"></div>
<div class="ibuc-field"><label for="tc-w">Word size</label><select id="tc-w"><option value="4">4 bit</option><option value="8" selected>8 bit</option><option value="12">12 bit</option><option value="16">16 bit</option><option value="24">24 bit</option><option value="32">32 bit</option></select></div></div>
<div class="ibuc-status ibuc-warn" id="tc-e" style="display:none"></div>
<div class="tc-bits" id="tc-bits"></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Twos complement binary</span><b class="tl-res" id="tc-bin"></b></div><div class="ibuc-o"><span>Hex</span><b class="tl-res" id="tc-hex"></b></div><div class="ibuc-o"><span>Signed decimal</span><b id="tc-dec"></b></div><div class="ibuc-o"><span>Unsigned decimal</span><b id="tc-uns"></b></div><div class="ibuc-o"><span>Signed range</span><b id="tc-rng"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="tc-steps"></ol></div>
<p class="tl-small">Twos complement range by word size. The row in use is highlighted.</p>
<div class="ibuc-tw"><table class="ibuc-t" id="tc-tab"><thead><tr><th>Bits</th><th>Minimum</th><th>Maximum</th><th>Minimum in hex</th><th>Typical use</th></tr></thead><tbody></tbody></table></div>''',
 how='''<h2>How Twos Complement Works</h2>
<p>Twos complement is the way almost every PLC, microcontroller and computer stores signed integers. The most significant bit (MSB) is the sign bit: 0 for zero and positive numbers, 1 for negative numbers. Unlike sign and magnitude, there is only one zero, and the same adder circuit handles both addition and subtraction.</p>
<div class="ibuc-fbox">Negative value: invert every bit of |N|, then add 1<br>Value of a pattern = −b<sub>n−1</sub>·2<sup>n−1</sup> + Σ b<sub>i</sub>·2<sup>i</sup><br>Range for n bits: −2<sup>n−1</sup> to 2<sup>n−1</sup> − 1</div>
<h3>Worked example</h3>
<p>Convert −45 to 8 bit twos complement. Write +45 in binary: 0010 1101. Invert every bit: 1101 0010. Add 1: 1101 0011. So −45 is 1101 0011, which is 0xD3 in hex and 211 when read as an unsigned byte. Check: 211 − 256 = −45. The tool loads with this example.</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Decimal</th><th>4 bit</th><th>8 bit</th><th>16 bit hex</th></tr></thead><tbody>
<tr><td>7</td><td>0111</td><td>0000 0111</td><td>0x0007</td></tr>
<tr><td>1</td><td>0001</td><td>0000 0001</td><td>0x0001</td></tr>
<tr><td>0</td><td>0000</td><td>0000 0000</td><td>0x0000</td></tr>
<tr><td>−1</td><td>1111</td><td>1111 1111</td><td>0xFFFF</td></tr>
<tr><td>−2</td><td>1110</td><td>1111 1110</td><td>0xFFFE</td></tr>
<tr><td>−8</td><td>1000</td><td>1111 1000</td><td>0xFFF8</td></tr>
</tbody></table></div>
<h3>Reading a pattern back</h3>
<p>If the sign bit is 0, read the pattern as normal binary. If it is 1, subtract 2<sup>n</sup> from the unsigned value, or invert and add 1 to find the magnitude. For example the 16 bit word 0xFFFE is 65534 unsigned, and 65534 − 65536 = −2.</p>
<h3>Overflow</h3>
<p>A number outside the range cannot be stored in that word size. Adding two positive numbers that gives a result with the sign bit set (for example 100 + 50 in 8 bits gives 1001 0110, read as −106) is an overflow. In a PLC this shows up when a signed INT (16 bit, −32768 to 32767) wraps around.</p>
<div class="ibuc-key"><b>Key insight:</b> the most negative value has no positive partner. In 8 bits −128 is 1000 0000, and inverting and adding 1 gives 1000 0000 again, because +128 does not fit.</div>
<p>To convert between number bases use the <a href="https://www.instrumentationblog.in/tools/digital-logic/seven-segment-display-decoder/">seven segment display decoder</a> for BCD digits, and build logic from these bits with the <a href="https://www.instrumentationblog.in/tools/digital-logic/logic-gates-truth-table/">logic gates truth table</a>. PLC scaling of raw counts is covered in the <a href="https://www.instrumentationblog.in/calculators/plc-signal/">PLC signal calculators</a>.</p>''',
 faq=[('How do you find the twos complement of a number?','Write the positive number in binary with the full word size, invert every bit, then add 1. The result is the negative number in twos complement.'),
      ('What is the range of an 8 bit twos complement number?','From −128 to +127. In general an n bit word holds −2 to the power n−1 up to 2 to the power n−1 minus 1.'),
      ('What is −1 in twos complement?','All bits set to 1: 1111 1111 in 8 bits, 0xFFFF in 16 bits and 0xFFFFFFFF in 32 bits.'),
      ('How do I tell if a twos complement number is negative?','Look at the most significant bit. If it is 1 the number is negative; if it is 0 the number is zero or positive.'),
      ('What is the range of a PLC INT and DINT?','A 16 bit INT holds −32768 to 32767 and a 32 bit DINT holds −2147483648 to 2147483647, both in twos complement.')],
 ymal=('2s-complement','2s complement formula and solved example'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)};
var USE={4:'Nibble, teaching examples',8:'SINT, byte registers',12:'12 bit ADC readings',16:'PLC INT, Modbus register',24:'24 bit ADC, audio samples',32:'PLC DINT, int32'};
function P(n){return Math.pow(2,n)}
function bits(u,n){var s='';for(var i=n-1;i>=0;i--)s+=Math.floor(u/P(i))%2;return s}
function grp(s){var o='';for(var i=0;i<s.length;i++){if(i&&(s.length-i)%4===0)o+=' ';o+=s.charAt(i)}return o}
function hex(u,n){var h=u.toString(16).toUpperCase();while(h.length<Math.ceil(n/4))h='0'+h;return '0x'+h}
function inv(s){return s.replace(/[01]/g,function(c){return c==='0'?'1':'0'})}
function err(m){$('tc-e').style.display='block';$('tc-e').textContent=m;['tc-bin','tc-hex','tc-dec','tc-uns'].forEach(function(i){$(i).textContent='-'});$('tc-steps').innerHTML='';$('tc-bits').innerHTML=''}
function run(){var m=$('tc-m').value,n=+$('tc-w').value,raw=$('tc-v').value.replace(/\s|_/g,''),u,v,st=[],mn=-P(n-1),mx=P(n-1)-1;
 $('tc-rng').textContent=mn+' to '+mx;$('tc-e').style.display='none';
 Array.prototype.forEach.call($('tc-tab').tBodies[0].rows,function(r){r.className=(+r.getAttribute('data-n')===n)?'pk':''});
 if(m==='dec'){if(!/^[+-]?\d+$/.test(raw))return err('Enter a whole number, for example -45.');v=parseInt(raw,10);
  if(v<mn||v>mx)return err('Overflow: '+v+' does not fit in '+n+' bits. The signed range is '+mn+' to '+mx+'.');
  u=v<0?v+P(n):v;
  if(v>=0){st.push('The number is zero or positive, so write it in binary with '+n+' bits: '+grp(bits(v,n)));st.push('The sign bit (MSB) is 0')}
  else{var a=-v,b=bits(a%P(n),n);st.push('Write the magnitude |'+v+'| = '+a+' in '+n+' bit binary: '+grp(a===P(n-1)?'1'+bits(0,n-1):b));
   st.push('Invert every bit: '+grp(inv(a===P(n-1)?'1'+bits(0,n-1):b)));st.push('Add 1: '+grp(bits(u,n)));st.push('The sign bit (MSB) is 1, so the pattern is negative')}
  st.push('Check: unsigned value '+u+(v<0?' minus 2^'+n+' ('+P(n)+') = '+v:' = '+v))}
 else{var re=m==='bin'?/^[01]+$/:/^(0x)?[0-9a-fA-F]+$/;if(!re.test(raw))return err(m==='bin'?'Enter only 0 and 1, for example 11010011.':'Enter hex digits 0 to 9 and A to F, for example D3.');
  var s=m==='bin'?raw:raw.replace(/^0x/i,''),len=m==='bin'?s.length:s.length*4;u=parseInt(s,m==='bin'?2:16);
  if(u>=P(n))return err('The pattern has more than '+n+' significant bits. Choose a larger word size.');
  if(len<n)st.push('Pad on the left with zeros to '+n+' bits: '+grp(bits(u,n)));
  v=u>=P(n-1)?u-P(n):u;st.push('Unsigned value of the pattern = '+u);
  if(v<0){st.push('The sign bit is 1, so the number is negative: '+u+' − '+P(n)+' = '+v);st.push('Same result by invert and add 1: '+grp(inv(bits(u,n)))+' + 1 = '+grp(bits(-v,n))+' = '+(-v)+', so the value is '+v)}
  else st.push('The sign bit is 0, so the signed value equals the unsigned value: '+v)}
 var bs=bits(u,n);$('tc-bin').textContent=grp(bs);$('tc-hex').textContent=hex(u,n);$('tc-dec').textContent=String(v);$('tc-uns').textContent=String(u);
 $('tc-bits').innerHTML=bs.split('').map(function(c,i){var k=n-1-i;return '<span class="'+(c==='1'?'on ':'')+(i===0?'sg':'')+'">'+c+'<small>'+(i===0?'sign':'b'+k)+'</small></span>'}).join('');
 $('tc-steps').innerHTML=st.map(function(x){return '<li>'+x+'</li>'}).join('')}
var h='';[4,8,12,16,24,32].forEach(function(n){h+='<tr data-n="'+n+'"><td>'+n+'</td><td>'+(-P(n-1))+'</td><td>'+(P(n-1)-1)+'</td><td>'+hex(P(n-1),n)+'</td><td>'+USE[n]+'</td></tr>'});$('tc-tab').tBodies[0].innerHTML=h;
Array.prototype.forEach.call(document.querySelectorAll('#tl-app .tl-ex button'),function(b){b.addEventListener('click',function(){var a=b.getAttribute('data-v').split('|');$('tc-m').value=a[0];$('tc-v').value=a[1];$('tc-w').value=a[2];run()})});
['tc-m','tc-v','tc-w'].forEach(function(i){$(i).addEventListener('input',run);$(i).addEventListener('change',run)});run();})();''')
