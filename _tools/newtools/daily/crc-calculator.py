from tools_logic import CSS
import json
# (key, display name, aliases, width, poly, init, refin, refout, xorout, check) from the CRC RevEng catalogue
P=[('smbus','CRC8/SMBUS','CRC8',8,0x07,0x00,0,0,0x00,0xf4),
('maxim8','CRC8/MAXIM DOW','1 Wire, DOW CRC',8,0x31,0x00,1,1,0x00,0xa1),
('autosar8','CRC8/AUTOSAR','',8,0x2f,0xff,0,0,0xff,0xdf),
('cdma','CRC8/CDMA2000','',8,0x9b,0xff,0,0,0x00,0xda),
('itu8','CRC8/ITU (I.432.1)','ATM HEC',8,0x07,0x00,0,0,0x55,0xa1),
('arc','CRC16/ARC','CRC16, LHA, CRC IBM',16,0x8005,0x0000,1,1,0x0000,0xbb3d),
('modbus','CRC16/MODBUS','Modbus RTU',16,0x8005,0xffff,1,1,0x0000,0x4b37),
('ccittf','CRC16/IBM 3740','CCITT FALSE, AUTOSAR',16,0x1021,0xffff,0,0,0x0000,0x29b1),
('xmodem','CRC16/XMODEM','ZMODEM, ACORN, LTE',16,0x1021,0x0000,0,0,0x0000,0x31c3),
('kermit','CRC16/KERMIT','CCITT, CCITT TRUE, Bluetooth',16,0x1021,0x0000,1,1,0x0000,0x2189),
('usb','CRC16/USB','',16,0x8005,0xffff,1,1,0xffff,0xb4c8),
('dnp','CRC16/DNP','DNP3',16,0x3d65,0x0000,1,1,0xffff,0xea82),
('x25','CRC16/IBM SDLC','X.25, ISO HDLC, CRC B',16,0x1021,0xffff,1,1,0xffff,0x906e),
('profibus','CRC16/PROFIBUS','IEC 61158 2',16,0x1dcf,0xffff,0,0,0xffff,0xa819),
('maxim16','CRC16/MAXIM DOW','CRC16/MAXIM',16,0x8005,0x0000,1,1,0xffff,0x44c2),
('crc32','CRC32/ISO HDLC','CRC32, Ethernet, ZIP, PNG',32,0x04c11db7,0xffffffff,1,1,0xffffffff,0xcbf43926),
('crc32c','CRC32/ISCSI','CRC32C, Castagnoli',32,0x1edc6f41,0xffffffff,1,1,0xffffffff,0xe3069283),
('bzip2','CRC32/BZIP2','AAL5',32,0x04c11db7,0xffffffff,0,0,0xffffffff,0xfc891918),
('mpeg2','CRC32/MPEG 2','',32,0x04c11db7,0xffffffff,0,0,0x00000000,0x0376e6e7),
('cksum','CRC32/CKSUM','POSIX cksum',32,0x04c11db7,0x00000000,0,0,0xffffffff,0x765e7680)]
hx=lambda v,w:'0x'+format(v,'0%dX'%(w//4))
ROWS=''.join(f'<tr data-k="{k}"><td>{n}</td><td>{w}</td><td>{hx(p,w)}</td><td>{hx(i,w)}</td><td>{"true" if ri else "false"}</td><td>{"true" if ro else "false"}</td><td>{hx(x,w)}</td><td>{hx(c,w)}</td><td>{a}</td></tr>' for k,n,a,w,p,i,ri,ro,x,c in P)
OPTS=''.join(f'<option value="{k}"{" selected" if k=="modbus" else ""}>{n}</option>' for k,n,*_ in P)+'<option value="custom">Custom parameters</option>'
DATA=json.dumps({k:dict(n=n,w=w,p=p,i=i,ri=ri,ro=ro,x=x,c=c) for k,n,a,w,p,i,ri,ro,x,c in P})
B='https://www.instrumentationblog.in/tools/communication-protocols/'
T=dict(sec='communication-protocols',slug='crc-calculator',short='CRC8, CRC16 and CRC32 with 20 verified presets',
 title='CRC Calculator: CRC8, CRC16 and CRC32 Checksum Online',
 desc='Free CRC calculator for CRC8, CRC16 and CRC32: hex or text input, 20 presets such as Modbus, CCITT, XMODEM and CRC32, each tested against its check value.',
 h1='CRC Calculator (CRC8, CRC16, CRC32)',
 intro='Type text or hex bytes, pick a CRC algorithm and get the checksum at once, with the bytes in the order they are sent. Every preset is tested against its published check value, and you can set your own width, polynomial, initial value, reflection and final XOR.',
 pills=['20 presets','Hex or ASCII input','Custom parameters','Byte order shown'],
 test="document.getElementById('crc-hex').textContent==='0x0A84' && document.getElementById('crc-le').textContent==='84 0A' && document.getElementById('crc-chk').textContent.indexOf('0x4B37')===0",
 css=CSS+'''
.ibuc .crc-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:12px}
.ibuc .crc-g input{min-width:0;font-family:Consolas,Menlo,monospace}
.ibuc #crc-d{width:100%;box-sizing:border-box;font-family:Consolas,Menlo,monospace;font-size:16px;min-height:70px}
.ibuc .ibuc-o b{font-family:Consolas,Menlo,monospace;overflow-wrap:anywhere}
.ibuc #crc-tab td{font-family:Consolas,Menlo,monospace;font-size:13px;white-space:nowrap}
.ibuc #crc-tab td:first-child,.ibuc #crc-tab td:last-child{font-family:inherit}
.ibuc tr.crc-cur td{background:#f3edfc;font-weight:700}''',
 tool='''<div class="ibuc-field"><label for="crc-d">Data</label><textarea id="crc-d" spellcheck="false">01 03 00 00 00 01</textarea></div>
<div class="crc-g">
<div class="ibuc-field"><label for="crc-f">Input format</label><select id="crc-f"><option value="hex" selected>Hex bytes</option><option value="txt">ASCII text</option></select></div>
<div class="ibuc-field" style="grid-column:span 2"><label for="crc-p">Algorithm</label><select id="crc-p">'''+OPTS+'''</select></div>
</div>
<div class="crc-g" style="margin-top:10px">
<div class="ibuc-field"><label for="crc-w">Width (bits)</label><select id="crc-w"><option>8</option><option selected>16</option><option>32</option></select></div>
<div class="ibuc-field"><label for="crc-poly">Polynomial (hex)</label><input id="crc-poly" type="text" value="8005"></div>
<div class="ibuc-field"><label for="crc-init">Initial value (hex)</label><input id="crc-init" type="text" value="FFFF"></div>
<div class="ibuc-field"><label for="crc-xo">Final XOR (hex)</label><input id="crc-xo" type="text" value="0000"></div>
<div class="ibuc-field"><label for="crc-ri">Reflect input</label><select id="crc-ri"><option value="1" selected>true</option><option value="0">false</option></select></div>
<div class="ibuc-field"><label for="crc-ro">Reflect output</label><select id="crc-ro"><option value="1" selected>true</option><option value="0">false</option></select></div>
</div>
<div class="tl-row" style="margin-top:10px"><span class="tl-small">Examples:</span><button type="button" class="tl-btn" data-d="01 03 00 00 00 01" data-f="hex" data-p="modbus">Modbus read 1 register</button><button type="button" class="tl-btn" data-d="123456789" data-f="txt" data-p="crc32">Check string, CRC32</button><button type="button" class="tl-btn" data-d="123456789" data-f="txt" data-p="ccittf">Check string, CCITT FALSE</button></div>
<div class="ibuc-status ibuc-warn" id="crc-e" style="display:none"></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>CRC (hex)</span><b id="crc-hex"></b></div><div class="ibuc-o"><span>CRC (decimal)</span><b id="crc-dec"></b></div><div class="ibuc-o"><span>Bytes, high byte first</span><b id="crc-be"></b></div><div class="ibuc-o"><span>Bytes, low byte first</span><b id="crc-le"></b></div><div class="ibuc-o"><span>Check value of "123456789"</span><b id="crc-chk"></b></div><div class="ibuc-o"><span>Data length</span><b id="crc-n"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="crc-steps"></ol></div>
<h3 style="margin-top:18px">CRC presets (RevEng catalogue parameters)</h3>
<div class="ibuc-field"><label for="crc-q">Search presets</label><input type="text" id="crc-q" placeholder="for example Modbus, 1021, Ethernet" autocomplete="off"></div>
<div class="ibuc-tw"><table class="ibuc-t" id="crc-tab"><thead><tr><th>Name</th><th>Width</th><th>Poly</th><th>Init</th><th>RefIn</th><th>RefOut</th><th>XorOut</th><th>Check</th><th>Also called</th></tr></thead><tbody>'''+ROWS+'''</tbody></table></div>''',
 how='''<h2>How a CRC Calculation Works</h2>
<p>A cyclic redundancy check (CRC) is a short checksum added to a message so the receiver can detect transmission errors. The sender divides the message, treated as one long binary number, by a fixed generator polynomial using modulo 2 arithmetic (XOR instead of subtraction). The remainder is the CRC. The receiver repeats the division; if its result differs, the frame is rejected.</p>
<p>Two CRCs of the same width can give different answers, because an algorithm is defined by six parameters. This tool uses the Rocksoft model as used by the CRC RevEng catalogue, the reference list of named CRC algorithms.</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Parameter</th><th>Meaning</th></tr></thead><tbody>
<tr><td>Width</td><td>Number of bits in the CRC: 8, 16 or 32</td></tr>
<tr><td>Poly</td><td>Generator polynomial, top bit left out (0x8005 means x<sup>16</sup> + x<sup>15</sup> + x<sup>2</sup> + 1)</td></tr>
<tr><td>Init</td><td>Value loaded into the register before the first byte</td></tr>
<tr><td>RefIn</td><td>If true, each input byte is processed least significant bit first</td></tr>
<tr><td>RefOut</td><td>If true, the final register is bit reversed</td></tr>
<tr><td>XorOut</td><td>Value XORed with the result at the end</td></tr>
<tr><td>Check</td><td>The CRC of the ASCII text 123456789, used to test an implementation</td></tr>
</tbody></table></div>
<div class="ibuc-fbox">For each byte: reg = reg XOR (byte shifted to the top), then 8 times: if top bit is 1, reg = (reg shifted left 1) XOR poly, else reg = reg shifted left 1<br>CRC = (RefOut ? reverse(reg) : reg) XOR XorOut</div>
<h3>Worked example: Modbus RTU</h3>
<p>A Modbus master reads one holding register from slave 1 starting at address 0. The frame is 01 03 00 00 00 01. CRC16/MODBUS uses poly 0x8005, init 0xFFFF, reflected input and output and no final XOR. The CRC is 0x0A84. Modbus sends the low byte first, so the full frame on the wire is 01 03 00 00 00 01 84 0A. This is the default in the tool above, and the check value 0x4B37 confirms the algorithm.</p>
<div class="ibuc-key"><b>Key insight:</b> if your CRC does not match a device, test the algorithm first with the text 123456789 and compare with the check value in the table. If the check matches but the frame does not, the problem is the byte order or which bytes are included, not the CRC itself.</div>
<h3>Which CRC is used where</h3>
<p>Modbus RTU uses CRC16/MODBUS. DNP3 uses CRC16/DNP on every block. Ethernet, ZIP and PNG use CRC32/ISO HDLC, the one most people mean by CRC32. XMODEM and many embedded bootloaders use CRC16/XMODEM, and the name CCITT is applied to several different 0x1021 variants, so always check the init value and reflection. For Modbus frames see the <a href="'''+B+'''modbus-crc-calculator/">Modbus CRC calculator</a> and the <a href="'''+B+'''modbus-frame-decoder/">Modbus frame decoder</a>. To convert data before you paste it, use the <a href="'''+B+'''hex-binary-ascii-converter/">hex, binary and ASCII converter</a>.</p>''',
 faq=[('What is the CRC16 Modbus check value?','The CRC16/MODBUS of the ASCII text 123456789 is 0x4B37. The algorithm uses poly 0x8005, init 0xFFFF, reflected input and output and no final XOR.'),
      ('What is the standard CRC32 check value?','The common CRC32 (ISO HDLC, used in Ethernet and ZIP) of 123456789 is 0xCBF43926.'),
      ('What is the difference between CRC16 CCITT FALSE and XMODEM?','Both use poly 0x1021 without reflection. CCITT FALSE (IBM 3740) starts with 0xFFFF and gives check 0x29B1; XMODEM starts with 0x0000 and gives 0x31C3.'),
      ('Why does Modbus send the CRC low byte first?','The Modbus RTU specification transmits the CRC low order byte first, so a CRC of 0x0A84 appears on the wire as 84 0A.'),
      ('Can a CRC correct errors?','No. A CRC only detects errors. The receiver discards a bad frame and the master sends the request again.')],
 ymal=('modbus-crc-calculation','Modbus CRC Calculation: How CRC16 Is Built for an RTU Frame'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},P='''+DATA+r''';
function hx(v,w){var s=(v>>>0).toString(16).toUpperCase();while(s.length<w/4)s='0'+s;return '0x'+s}
function rf(v,n){var r=0;for(var i=0;i<n;i++){r=(r*2)+(v&1);v=v>>>1}return r>>>0}
function crc(d,w,p,init,ri,ro,xo){var m=w===32?0xFFFFFFFF:(1<<w)-1,top=w===32?0x80000000:1<<(w-1),c=init>>>0;
 for(var j=0;j<d.length;j++){var b=ri?rf(d[j],8):d[j];c=(c^(w===8?b:(b*Math.pow(2,w-8))))>>>0;
  for(var k=0;k<8;k++){c=((c&top)!==0)?(((c<<1)^p)&m)>>>0:((c<<1)&m)>>>0}}
 if(ro)c=rf(c,w);return ((c^xo)&m)>>>0}
function bytes(v,w){var a=[];for(var i=w/8-1;i>=0;i--){var x=Math.floor(v/Math.pow(2,8*i))&255;a.push((x<16?'0':'')+x.toString(16).toUpperCase())}return a}
function ph(s,w){s=s.replace(/^0x/i,'').trim();if(!/^[0-9a-fA-F]{1,8}$/.test(s))return null;var v=parseInt(s,16);return v>Math.pow(2,w)-1?null:v}
function setp(k){var x=P[k];if(!x)return;$('crc-w').value=String(x.w);$('crc-poly').value=hx(x.p,x.w).slice(2);$('crc-init').value=hx(x.i,x.w).slice(2);$('crc-xo').value=hx(x.x,x.w).slice(2);$('crc-ri').value=x.ri?'1':'0';$('crc-ro').value=x.ro?'1':'0'}
function data(){var s=$('crc-d').value,f=$('crc-f').value,d=[];
 if(f==='txt'){for(var i=0;i<s.length;i++){var c=s.charCodeAt(i);if(c>255)return 'Only ASCII and Latin 1 characters can be used in text mode.';d.push(c)}return d}
 s=s.replace(/0x/gi,'').replace(/[\s,;:]+/g,'');if(!/^[0-9a-fA-F]*$/.test(s))return 'Hex input may contain only 0 to 9, A to F, spaces and commas.';if(s.length%2)return 'Hex input needs an even number of digits (two per byte).';
 for(var j=0;j<s.length;j+=2)d.push(parseInt(s.substr(j,2),16));return d}
function run(){var e=$('crc-e'),w=+$('crc-w').value,p=ph($('crc-poly').value,w),init=ph($('crc-init').value,w),xo=ph($('crc-xo').value,w),ri=$('crc-ri').value==='1',ro=$('crc-ro').value==='1',d=data(),k=$('crc-p').value;
 var clr=function(msg){e.style.display='';e.textContent=msg;['hex','dec','be','le','chk','n'].forEach(function(i){$('crc-'+i).textContent='-'});$('crc-steps').innerHTML=''};
 if(typeof d==='string')return clr(d);if(p===null||init===null||xo===null)return clr('Polynomial, initial value and final XOR must be hex numbers that fit in '+w+' bits.');
 e.style.display='none';var v=crc(d,w,p,init,ri,ro,xo),be=bytes(v,w),chk=crc([49,50,51,52,53,54,55,56,57],w,p,init,ri,ro,xo),x=P[k];
 $('crc-hex').textContent=hx(v,w);$('crc-dec').textContent=String(v);$('crc-be').textContent=be.join(' ');$('crc-le').textContent=be.slice().reverse().join(' ');$('crc-n').textContent=d.length+' bytes';
 $('crc-chk').textContent=hx(chk,w)+(x?(chk===x.c?', matches':' (does NOT match '+hx(x.c,w)+')'):' (custom)');
 var st=['Algorithm: '+(x?x.n:'custom')+'; width '+w+', poly '+hx(p,w)+', init '+hx(init,w)+', reflect in '+ri+', reflect out '+ro+', final XOR '+hx(xo,w)];
 st.push('Data: '+d.length+' bytes'+(d.length?' ('+d.slice(0,16).map(function(b){return (b<16?'0':'')+b.toString(16).toUpperCase()}).join(' ')+(d.length>16?' ...':'')+')':''));
 st.push('Register starts at '+hx(init,w)+'; each byte'+(ri?' is bit reversed, then':'')+' is XORed into the top of the register and shifted 8 times, XORing the poly when the top bit is 1');
 st.push('Register after the last byte'+(ro?' is bit reversed and':'')+' is XORed with '+hx(xo,w)+' to give '+hx(v,w));
 st.push('Sent high byte first: '+be.join(' ')+'; low byte first (Modbus RTU): '+be.slice().reverse().join(' '));
 st.push('Self test: CRC of "123456789" = '+hx(chk,w)+(x?', catalogue check '+hx(x.c,w):''));
 $('crc-steps').innerHTML=st.map(function(s){return '<li>'+s+'</li>'}).join('');
 Array.prototype.forEach.call(document.querySelectorAll('#crc-tab tbody tr'),function(r){r.className=r.getAttribute('data-k')===k?'crc-cur':''})}
$('crc-p').addEventListener('change',function(){setp(this.value);run()});
['crc-w','crc-poly','crc-init','crc-xo','crc-ri','crc-ro'].forEach(function(i){$(i).addEventListener('input',function(){$('crc-p').value='custom';run()});$(i).addEventListener('change',function(){$('crc-p').value='custom';run()})});
['crc-d','crc-f'].forEach(function(i){$(i).addEventListener('input',run);$(i).addEventListener('change',run)});
Array.prototype.forEach.call(document.querySelectorAll('#tl-app [data-p]'),function(b){b.addEventListener('click',function(){$('crc-d').value=b.getAttribute('data-d');$('crc-f').value=b.getAttribute('data-f');$('crc-p').value=b.getAttribute('data-p');setp(b.getAttribute('data-p'));run()})});
Array.prototype.forEach.call(document.querySelectorAll('#crc-tab tbody tr'),function(r){r.style.cursor='pointer';r.addEventListener('click',function(){var k=r.getAttribute('data-k');$('crc-p').value=k;setp(k);run()})});
$('crc-q').addEventListener('input',function(){var q=this.value.toLowerCase().trim();Array.prototype.forEach.call(document.querySelectorAll('#crc-tab tbody tr'),function(r){r.style.display=(!q||r.textContent.toLowerCase().indexOf(q)>=0)?'':'none'})});
setp('modbus');run();})();''')
