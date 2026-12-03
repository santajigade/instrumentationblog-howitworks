from tools_logic import CSS
T=dict(sec='digital-logic',slug='seven-segment-display-decoder',short='BCD and hex, Common anode and cathode',
 title='7 Segment Display Decoder: BCD Truth Table and Hex Codes',
 desc='Free 7 segment display decoder: set the BCD inputs and see the live digit, segments a to g, hex codes for common cathode and common anode and the truth table.',
 h1='7 Segment Display Decoder',
 intro='Click the BCD input switches D C B A or a digit button. The live display, the segment outputs a to g, the byte codes for common cathode and common anode displays and the full decoder truth table update at once.',
 pills=['BCD or hex mode','Common cathode and anode','Segment byte codes','Live display'],
 test="document.getElementById('ss-hex').textContent.trim()==='0x6D' && document.getElementById('ss-seg').textContent.trim()==='1011011' && document.querySelectorAll('#ss-tab tbody tr').length===16",
 css=CSS+'''
.ibuc .ss-wrap{display:flex;gap:18px;flex-wrap:wrap;align-items:center;margin:8px 0 14px}
.ibuc .ss-sw{display:flex;gap:8px;flex-wrap:wrap}
.ibuc .ss-sw button{min-width:64px;border:2px solid #9fb2d6;border-radius:12px;background:#fff;padding:8px 10px;font:700 16px Consolas,Menlo,monospace;cursor:pointer;color:#13275e}
.ibuc .ss-sw button.on{background:#1e63b8;border-color:#1e63b8;color:#fff}
.ibuc .ss-svg{width:120px;height:auto;background:#1a1d24;border-radius:12px;padding:8px}
.ibuc .ss-keys{display:flex;gap:6px;flex-wrap:wrap;margin:0 0 12px}
.ibuc .ss-keys button{width:40px;border:1px solid #9fb2d6;border-radius:8px;background:#f4f7fc;padding:6px 0;font:700 15px Consolas,Menlo,monospace;cursor:pointer;color:#13275e}
.ibuc .ss-tt tr.cur td{background:#fff4e0;font-weight:700}
.ibuc .ss-tt td{font-family:Consolas,Menlo,monospace}''',
 tool='''<div class="tl-row"><label for="ss-m" style="font-weight:700">Mode</label><select id="ss-m" style="width:auto"><option value="bcd" selected>BCD (10 to 15 blank)</option><option value="hex">Hexadecimal (0 to F)</option></select>
<label for="ss-d" style="font-weight:700">Display</label><select id="ss-d" style="width:auto"><option value="cc" selected>Common cathode</option><option value="ca">Common anode</option></select>
<label style="font-weight:700"><input type="checkbox" id="ss-tail" checked> Tails on 6 and 9</label></div>
<div class="ss-keys" id="ss-keys"></div>
<div class="ss-wrap"><div><p class="tl-small">BCD inputs (click to switch)</p><div class="ss-sw" id="ss-sw"></div></div><svg class="ss-svg" id="ss-svg" viewBox="0 0 60 100" role="img" aria-label="Seven segment display"></svg></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Displayed</span><b id="ss-ch"></b></div><div class="ibuc-o"><span>Segments a b c d e f g</span><b id="ss-seg"></b></div><div class="ibuc-o"><span>Byte code (bit 0 = a)</span><b id="ss-hex"></b></div><div class="ibuc-o"><span>Segments lit</span><b id="ss-on"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="ss-steps"></ol></div>
<div class="ibuc-tw"><table class="ibuc-t tl-tt ss-tt" id="ss-tab"></table></div>''',
 how='''<h2>How a 7 Segment Decoder Works</h2>
<p>A 7 segment display has seven LED bars named a to g. Segment a is the top bar, then b, c, d, e and f go clockwise around the digit (b upper right, c lower right, d bottom, e lower left, f upper left) and g is the middle bar. A decoder turns a 4 bit BCD input D C B A (D is the most significant bit) into the seven segment outputs.</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Display type</th><th>Common pin</th><th>Segment turns on when</th><th>Typical driver</th></tr></thead><tbody>
<tr><td>Common cathode</td><td>All cathodes to 0 V</td><td>Its output is 1 (high)</td><td>4511 type decoder with sourcing outputs</td></tr>
<tr><td>Common anode</td><td>All anodes to +V</td><td>Its output is 0 (low)</td><td>Decoder with sinking (open collector) outputs</td></tr>
</tbody></table></div>
<p>BCD only uses codes 0000 to 1001. The CD4511 BCD to 7 segment latch decoder datasheet states "readout blanking on all illegal input combinations", so codes 1010 to 1111 show nothing. Microcontrollers driving a display directly often use the hex mode instead and show A, b, C, d, E and F. Lower case b and d are used so they do not look like 8 and 0.</p>
<div class="ibuc-fbox">Byte code = a×1 + b×2 + c×4 + d×8 + e×16 + f×32 + g×64<br>Common anode code = common cathode code XOR 0x7F</div>
<h3>Worked example</h3>
<p>Input D C B A = 0101 is decimal 5. The digit 5 lights segments a, c, d, f and g, so a b c d e f g = 1011011. The byte code is 1 + 4 + 8 + 32 + 64 = 109 = 0x6D for a common cathode display. For a common anode display every bit is inverted: 0x7F XOR 0x6D = 0x12, which is 0x92 if the decimal point bit 7 is also kept off (high).</p>
<p>Different decoder chips draw 6 and 9 slightly differently: some leave out the tail (segment a on 6 and segment d on 9). Untick the tails box to see that style and check your chip's datasheet.</p>
<div class="ibuc-key"><b>Key insight:</b> on a direct microcontroller drive, the common byte codes for 0 to 9 on a common cathode display are 0x3F, 0x06, 0x5B, 0x4F, 0x66, 0x6D, 0x7D, 0x07, 0x7F and 0x6F, with a on bit 0.</div>
<p>To design the decoder logic yourself, write each segment as a function of D C B A with the <a href="https://www.instrumentationblog.in/tools/digital-logic/truth-table-generator/">truth table generator</a> and simplify it with the <a href="https://www.instrumentationblog.in/tools/digital-logic/karnaugh-map-solver/">K map solver</a>.</p>''',
 faq=[('What is a BCD to 7 segment decoder?','A logic circuit or IC, such as the CD4511, that converts a 4 bit binary coded decimal input into the seven outputs a to g that light the correct digit.'),
      ('What is the difference between common anode and common cathode?','In a common cathode display all LED cathodes join to 0 V and a segment lights with a high output. In a common anode display all anodes join to the supply and a segment lights with a low output.'),
      ('What is the 7 segment code for 0?','For a common cathode display with a on bit 0, 0 is 0x3F (segments a, b, c, d, e and f on, g off). For common anode it is 0xC0 with the decimal point off.'),
      ('Why do inputs 10 to 15 show nothing on a BCD decoder?','They are not valid BCD digits. A decoder like the CD4511 blanks the display for these illegal inputs.'),
      ('How many segments light up for the digit 8?','All seven, a to g. That is why 8 is used as a lamp test pattern to check every segment works.')],
 ymal=('7-segment-display-decoder','7 segment display: pin diagram, truth table and decoder IC'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},v=5;
var BASE=[0x3F,0x06,0x5B,0x4F,0x66,0x6D,0x7D,0x07,0x7F,0x6F,0x77,0x7C,0x39,0x5E,0x79,0x71],NT={6:0x7C,9:0x67},CH='0123456789AbCdEF',SN='abcdefg';
function code(n){var m=$('ss-m').value,t=$('ss-tail').checked;if(m==='bcd'&&n>9)return 0;if(t)return BASE[n];return (n===6||n===9)?NT[n]:BASE[n]}
function bits(c){var s='';for(var i=0;i<7;i++)s+=(c>>i)&1;return s}
function hx(c){return '0x'+('0'+c.toString(16).toUpperCase()).slice(-2)}
function draw(){var ca=$('ss-d').value==='ca',c=code(v),out=ca?(c^0x7F)|0x80:c,b=bits(c),ob=ca?b.replace(/[01]/g,function(x){return x==='1'?'0':'1'}):b,blank=c===0,m=$('ss-m').value;
 $('ss-sw').innerHTML=['D','C','B','A'].map(function(n,i){var bit=(v>>(3-i))&1;return '<button type="button" data-b="'+(3-i)+'" class="'+(bit?'on':'')+'">'+n+' = '+bit+'</button>'}).join('');
 Array.prototype.forEach.call($('ss-sw').querySelectorAll('button'),function(btn){btn.addEventListener('click',function(){v^=1<<(+btn.getAttribute('data-b'));draw()})});
 var P={a:'M12 6h36l-5 6H17z',b:'M50 8v38l-6 -4V13z',c:'M50 54v38l-6 -5V58z',d:'M12 94h36l-5 -6H17z',e:'M10 54v38l6 -5V58z',f:'M10 8v38l6 -4V13z',g:'M12 50l5 -4h26l5 4l-5 4H17z'},s='';
 SN.split('').forEach(function(k,i){var on=(c>>i)&1;s+='<path d="'+P[k]+'" fill="'+(on?'#ff3b30':'#3a2a2a')+'"/>'});$('ss-svg').innerHTML=s;
 $('ss-ch').textContent=blank?'Blank':CH[v];$('ss-seg').textContent=ob;$('ss-hex').textContent=hx(out);
 var lit=[];for(var i=0;i<7;i++)if((c>>i)&1)lit.push(SN[i]);$('ss-on').textContent=lit.length?lit.join(', ')+' ('+lit.length+')':'none';
 var st=['Input D C B A = '+bits(v).slice(0,4).split('').reverse().join('')+' = decimal '+v];
 if(blank&&m==='bcd'&&v>9)st.push(v+' is not a valid BCD digit, so the decoder blanks all segments');
 else st.push('Digit '+CH[v]+' needs segments '+(lit.join(', ')||'none')+' lit');
 st.push('Common cathode outputs a to g = '+b+' (1 lights a segment)');
 st.push('Byte code with a on bit 0 = '+(lit.length?lit.map(function(k){return Math.pow(2,SN.indexOf(k))}).join(' + '):'0')+' = '+c+' = '+hx(c));
 if(ca)st.push('Common anode: invert every bit, a to g = '+ob+'; with the decimal point bit 7 off (high) the byte is '+hx(out));
 $('ss-steps').innerHTML=st.map(function(x){return '<li>'+x+'</li>'}).join('');
 var h='<thead><tr><th>D</th><th>C</th><th>B</th><th>A</th>'+SN.split('').map(function(k){return '<th>'+k+'</th>'}).join('')+'<th>Shows</th><th>Code</th></tr></thead><tbody>';
 for(var r=0;r<16;r++){var cc=code(r),oo=ca?(cc^0x7F)|0x80:cc,bb=bits(cc);if(ca)bb=bb.replace(/[01]/g,function(x){return x==='1'?'0':'1'});
  h+='<tr class="'+(r===v?'cur':'')+'"><td>'+((r>>3)&1)+'</td><td>'+((r>>2)&1)+'</td><td>'+((r>>1)&1)+'</td><td>'+(r&1)+'</td>'+bb.split('').map(function(x){return '<td>'+x+'</td>'}).join('')+'<td>'+(cc===0?'blank':CH[r])+'</td><td>'+hx(oo)+'</td></tr>'}
 $('ss-tab').innerHTML=h+'</tbody>'}
$('ss-keys').innerHTML=CH.split('').map(function(k,i){return '<button type="button" data-v="'+i+'">'+k+'</button>'}).join('');
Array.prototype.forEach.call($('ss-keys').querySelectorAll('button'),function(b){b.addEventListener('click',function(){v=+b.getAttribute('data-v');draw()})});
['ss-m','ss-d','ss-tail'].forEach(function(i){$(i).addEventListener('change',draw)});draw();})();''')
