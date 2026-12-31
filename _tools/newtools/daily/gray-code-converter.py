from tools_logic import CSS
# Sources opened 2026-12-31: dCode Gray code page (G = B XOR (B >> 1), 1011 -> 1110, 29 -> 10011, 4 bit sequence,
# position encoders and ADCs, Frank Gray Bell Labs), MathWorld Gray Code (US patent 2632058, March 17 1953,
# reflect and prefix construction, table 0 to 15), GeeksforGeeks (MSB copy and XOR rules, 01001 -> 01101).
def _ch(i):
    if i==0: return 'start'
    return 'G%d'%((((i^(i>>1))^((i-1)^((i-1)>>1)))).bit_length()-1)
ROWS=''.join('<tr data-v="%d"><td>%d</td><td>%s</td><td>%s</td><td>%s</td></tr>'%(i,i,format(i,'04b'),format(i^(i>>1),'04b'),_ch(i)) for i in range(16))
T=dict(sec='digital-logic',slug='gray-code-converter',short='Binary to Gray and Gray to binary with steps',
 title='Gray Code Converter: Binary to Gray and Gray to Binary',
 desc='Free Gray code converter: change binary or decimal to Gray code and Gray code back to binary, with XOR steps for every bit and a highlighted 4 bit table.',
 h1='Gray Code Converter',
 intro='Type a binary number or a decimal value, pick the direction and the word size. The Gray code converter shows the result in binary, decimal and hex, works through every XOR step bit by bit and highlights the row in the 4 bit reflected Gray code table.',
 pills=['Binary to Gray','Gray to binary','Decimal or binary input','XOR steps for each bit'],
 test="document.getElementById('gc-out').textContent.trim()==='1110' && document.getElementById('gc-od').textContent.trim()==='14' && document.querySelector('#gc-tab tr.gc-cur td:nth-child(3)').textContent==='1110'",
 css=CSS+'''
.ibuc .gc-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:12px;margin-bottom:10px}
.ibuc .gc-g input{min-width:0}
.ibuc .gc-row{display:flex;flex-wrap:wrap;align-items:center;gap:4px;margin:4px 0}
.ibuc .gc-row em{font-style:normal;font-weight:700;color:#4a5878;min-width:70px;font-size:13px}
.ibuc .gc-row span{display:inline-flex;flex-direction:column;align-items:center;min-width:30px;border:1.5px solid #9fb2d6;border-radius:8px;padding:3px 2px;font:700 16px Consolas,Menlo,monospace;color:#13275e;background:#fff}
.ibuc .gc-row span small{font:400 10px Arial,sans-serif;color:#8a94a6}
.ibuc .gc-row.gc-o span{background:#eaf3ff;border-color:#1e63b8}
.ibuc .gc-err{color:#b3261e;font-weight:700;margin:6px 0}
.ibuc #gc-tab tr.gc-cur td{background:#fff4e0;font-weight:700}''',
 tool='''<div class="gc-g">
<div class="ibuc-field"><label for="gc-m">Direction</label><select id="gc-m"><option value="b2g" selected>Binary to Gray code</option><option value="g2b">Gray code to binary</option></select></div>
<div class="ibuc-field"><label for="gc-f">Input format</label><select id="gc-f"><option value="bin" selected>Binary bits</option><option value="dec">Decimal number</option></select></div>
<div class="ibuc-field"><label for="gc-in">Input value</label><input id="gc-in" type="text" value="1011" autocomplete="off" spellcheck="false"></div>
<div class="ibuc-field"><label for="gc-w">Word size</label><select id="gc-w"><option value="0" selected>Auto (fit the input)</option><option value="4">4 bits</option><option value="8">8 bits</option><option value="12">12 bits</option><option value="16">16 bits</option><option value="24">24 bits</option><option value="32">32 bits</option></select></div>
</div>
<div class="tl-row"><button type="button" class="tl-btn" data-p="b2g,bin,1011">Binary 1011</button><button type="button" class="tl-btn" data-p="b2g,dec,29">Decimal 29</button><button type="button" class="tl-btn" data-p="g2b,bin,1000">Gray 1000</button><button type="button" class="tl-btn" data-p="g2b,bin,01101">Gray 01101</button><button type="button" class="tl-btn" data-p="b2g,dec,255">255, 8 bits</button></div>
<div class="gc-err" id="gc-err"></div>
<div class="gc-row" id="gc-r1"></div><div class="gc-row gc-o" id="gc-r2"></div>
<div class="ibuc-out"><div class="ibuc-o main"><span id="gc-ol">Gray code</span><b class="tl-res" id="gc-out"></b></div><div class="ibuc-o"><span>Input as decimal</span><b id="gc-id"></b></div><div class="ibuc-o"><span id="gc-odl">Result as decimal</span><b id="gc-od"></b></div><div class="ibuc-o"><span>Result as hex</span><b class="tl-res" id="gc-oh"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="gc-steps"></ol></div>
<p class="tl-small">4 bit reflected binary Gray code. The highlighted row matches your value when it is 15 or less. The last column shows which Gray bit changes from the row above.</p>
<div class="ibuc-tw"><table class="ibuc-t" id="gc-tab"><thead><tr><th>Decimal</th><th>Binary</th><th>Gray code</th><th>Bit that changes</th></tr></thead><tbody>'''+ROWS+'''</tbody></table></div>''',
 how='''<h2>What Gray Code Is</h2>
<p>Gray code, also called reflected binary code, is a way of counting in binary where only one bit changes between any two neighbouring numbers. In plain binary, going from 7 (0111) to 8 (1000) flips all four bits at once. In Gray code the same step goes from 0100 to 1100, so only one bit moves.</p>
<p>The code is named after Frank Gray of Bell Labs, whose US patent 2,632,058 "Pulse Code Communication" was granted in 1953. It is used in absolute position encoders, analog to digital converters and Karnaugh maps, wherever a reading taken during a change must never be wildly wrong.</p>
<h3>Binary to Gray code</h3>
<p>Copy the most significant bit (MSB). Every other Gray bit is the XOR of that binary bit and the binary bit to its left. In one line, shift the binary number right by one place and XOR it with itself.</p>
<div class="ibuc-fbox">G = B XOR (B &gt;&gt; 1)<br>G(MSB) = B(MSB), G(i) = B(i+1) XOR B(i)</div>
<h3>Gray code to binary</h3>
<p>Copy the MSB again. Then work left to right: each binary bit is the XOR of the binary bit you just found and the current Gray bit. A Gray bit of 1 flips the previous binary bit, a Gray bit of 0 copies it.</p>
<div class="ibuc-fbox">B(MSB) = G(MSB), B(i) = B(i+1) XOR G(i)</div>
<h3>Worked example</h3>
<p>Convert binary 1011 (decimal 11) to Gray code. The MSB stays 1. Next, 1 XOR 0 = 1, then 0 XOR 1 = 1, then 1 XOR 1 = 0. The Gray code is 1110, which is 14 if read as a plain binary number. Check it the short way: 1011 XOR 0101 = 1110. The converter opens with this example. Going back, Gray 1110 gives 1, then 1 XOR 1 = 0, then 0 XOR 1 = 1, then 1 XOR 0 = 1, so binary 1011 again.</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Decimal</th><th>Binary</th><th>Gray code</th></tr></thead><tbody>
<tr><td>7</td><td>0111</td><td>0100</td></tr><tr><td>8</td><td>1000</td><td>1100</td></tr><tr><td>11</td><td>1011</td><td>1110</td></tr><tr><td>15</td><td>1111</td><td>1000</td></tr><tr><td>29</td><td>11101</td><td>10011</td></tr></tbody></table></div>
<h3>Why encoders use Gray code</h3>
<p>An absolute rotary encoder reads a pattern of tracks under its sensors. The tracks never switch at exactly the same instant. With plain binary, a reading taken during the 7 to 8 change could catch any mix of old and new bits, for example 1111 (15). With Gray code only one track changes, so the worst error is one count. The PLC or drive then converts the Gray value to binary before using it.</p>
<h3>How the table is built</h3>
<p>The reflected name comes from the construction: write the 1 bit list 0, 1, then write it again in reverse, put 0 in front of the first half and 1 in front of the second half. Repeating this gives 00, 01, 11, 10 and then the 3 and 4 bit lists. This is also why the last code (1000 for 4 bits) differs from the first (0000) by one bit, so the code wraps around cleanly on a full turn.</p>
<div class="ibuc-key"><b>Key insight:</b> Gray code is for counting and position, not for arithmetic. You cannot add two Gray numbers directly. Convert to binary first, do the maths, then convert back if needed.</div>
<p>To check signed binary values use the <a href="https://www.instrumentationblog.in/tools/digital-logic/twos-complement-calculator/">twos complement calculator</a>, and to see Gray ordering in action try the <a href="https://www.instrumentationblog.in/tools/digital-logic/karnaugh-map-solver/">K map solver</a>, whose rows and columns run 00, 01, 11, 10. For hex and ASCII work see the <a href="https://www.instrumentationblog.in/tools/communication-protocols/hex-binary-ascii-converter/">hex, binary and ASCII converter</a>.</p>''',
 faq=[('How do you convert binary to Gray code?','Keep the most significant bit, then XOR each pair of neighbouring binary bits. As a formula, Gray = binary XOR (binary shifted right by 1). Binary 1011 becomes 1110.'),
      ('How do you convert Gray code to binary?','Keep the most significant bit, then XOR each new Gray bit with the binary bit you just found. Gray 1110 becomes binary 1011.'),
      ('Why is Gray code used in absolute encoders?','Only one bit changes between neighbouring positions, so a reading taken while the disc moves can be off by at most one count instead of jumping to a random value.'),
      ('What is the Gray code of decimal 8?','In 4 bits, 8 is binary 1000 and its Gray code is 1100.'),
      ('Is Gray code the same as BCD?','No. BCD stores each decimal digit in 4 bits. Gray code is a reordering of binary where only one bit changes per count.')],
 ymal=('gray-code-binary-conversion','Gray code explained with easy conversions'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)};
function x(a,b){return a===b?'0':'1'}
function grp(s){return s.length>4?s.replace(/\B(?=(\d{4})+(?!\d))/g,' '):s}
function boxes(id,lab,s,pre){var n=s.length,h='<em>'+lab+'</em>';for(var i=0;i<n;i++)h+='<span>'+s.charAt(i)+'<small>'+pre+(n-1-i)+'</small></span>';$(id).innerHTML=h}
function calc(){var m=$('gc-m').value,f=$('gc-f').value,raw=$('gc-in').value.replace(/[\s_]/g,''),w=+$('gc-w').value,s,e='';
 if(f==='bin'){if(!/^[01]{1,32}$/.test(raw))e='Enter 1 to 32 binary digits (0 and 1 only).';else s=raw}
 else{if(!/^\d{1,10}$/.test(raw)||+raw>4294967295)e='Enter a whole decimal number from 0 to 4294967295.';else s=(+raw).toString(2)}
 if(!e&&w){if(s.replace(/^0+/,'').length>w)e='The value needs more than '+w+' bits. Pick a larger word size.';else{while(s.length<w)s='0'+s;s=s.slice(s.length-w)}}
 $('gc-err').textContent=e;if(e){['gc-out','gc-id','gc-od','gc-oh'].forEach(function(k){$(k).textContent=''});$('gc-steps').innerHTML='';$('gc-r1').innerHTML='';$('gc-r2').innerHTML='';return}
 var n=s.length,o=s.charAt(0),st=[],g2b=m==='g2b',ip=g2b?'G':'B',op=g2b?'B':'G';
 st.push((g2b?'Gray input':'Binary input')+': '+grp(s)+' ('+n+' bits)');
 st.push(op+(n-1)+' = '+ip+(n-1)+' = '+o+' (the MSB is copied)');
 for(var i=1;i<n;i++){var c=s.charAt(i),p=g2b?o.charAt(i-1):s.charAt(i-1),r=x(p,c),k=n-1-i;o+=r;
  st.push(op+k+' = '+(g2b?op+(k+1):ip+(k+1))+' XOR '+ip+k+' = '+p+' XOR '+c+' = '+r)}
 var iv=parseInt(s,2),ov=parseInt(o,2);
 if(!g2b)st.push('Check: '+grp(s)+' XOR '+grp(('0'+s).slice(0,n))+' = '+grp(o));
 st.push('Result: '+grp(o)+' = '+ov+' in decimal');
 $('gc-ol').textContent=g2b?'Binary result':'Gray code';$('gc-odl').textContent=g2b?'Binary result as decimal':'Gray code read as decimal';
 $('gc-out').textContent=grp(o);$('gc-id').textContent=String(iv);$('gc-od').textContent=String(ov);$('gc-oh').textContent='0x'+ov.toString(16).toUpperCase();
 boxes('gc-r1',g2b?'Gray':'Binary',s,ip);boxes('gc-r2',g2b?'Binary':'Gray',o,op);
 $('gc-steps').innerHTML=st.map(function(t){return '<li>'+t+'</li>'}).join('');
 var bv=g2b?ov:iv;Array.prototype.forEach.call(document.querySelectorAll('#gc-tab tbody tr'),function(tr){tr.className=(+tr.getAttribute('data-v')===bv)?'gc-cur':''})}
['gc-m','gc-f','gc-w'].forEach(function(k){$(k).addEventListener('change',calc)});$('gc-in').addEventListener('input',calc);
Array.prototype.forEach.call(document.querySelectorAll('[data-p]'),function(b){b.addEventListener('click',function(){var p=b.getAttribute('data-p').split(',');$('gc-m').value=p[0];$('gc-f').value=p[1];$('gc-in').value=p[2];$('gc-w').value=p[2]==='255'?'8':'0';calc()})});
calc();})();''')
