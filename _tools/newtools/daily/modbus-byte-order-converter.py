from tools_logic import CSS
# Sources opened 2026-12-31: Chipkin "Modbus data types byte order reference" (ABCD big endian, CDAB word swap,
# BADC byte swap, DCBA little endian; 16 bit registers; examples 0x42910000 = 72.5, 0x42CA0000 = 101.0,
# 0x447A0000 = 1000.0; try CDAB first), libmodbus modbus_set_float_cdab(3) man page (CDAB = swapped words).
# Float values checked in Python with struct (IEEE 754 single precision).
T=dict(sec='communication-protocols',slug='modbus-byte-order-converter',short='ABCD, CDAB, BADC, DCBA for float and 32 bit int',
 title='Modbus Byte Order Converter: ABCD, CDAB, BADC, DCBA Float',
 desc='Free Modbus byte order converter: enter two 16 bit registers to see the float and 32 bit integer in ABCD, CDAB, BADC and DCBA order, or encode a value.',
 h1='Modbus Byte Order Converter',
 intro='Type the two holding registers you read from a Modbus device, in hex or decimal. The Modbus byte order converter decodes them as a 32 bit float, unsigned and signed integer in all four byte orders, so you can see at once which order gives a sensible value. The second panel does the reverse and turns a value into register pairs.',
 pills=['ABCD, CDAB, BADC, DCBA','Float32, UINT32, INT32','Hex or decimal registers','Value to registers'],
 test="document.getElementById('mb-main').textContent==='123.456' && document.querySelector('#mb-tab tr[data-o=CDAB] td:nth-child(3)').textContent==='-1.883367e+25' && document.querySelector('#mb-etab tr[data-o=ABCD] td:nth-child(2)').textContent==='4291 0000' && document.querySelector('#mb-etab tr[data-o=CDAB] td:nth-child(2)').textContent==='0000 4291'",
 css=CSS+'''
.ibuc .mb-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:12px;margin-bottom:10px}
.ibuc .mb-g input{min-width:0}
.ibuc .mb-err{color:#b3261e;font-weight:700;margin:6px 0}
.ibuc .mb-h{margin:22px 0 8px;font-size:18px;color:#13275e}
.ibuc #mb-tab tr.mb-cur td,.ibuc #mb-etab tr.mb-cur td{background:#fff4e0;font-weight:700}
.ibuc #mb-tab td,.ibuc #mb-etab td{font-family:Consolas,Menlo,monospace;white-space:nowrap}''',
 tool='''<div class="mb-g">
<div class="ibuc-field"><label for="mb-r1">Register 1 (lower address)</label><input id="mb-r1" type="text" value="42F6" autocomplete="off" spellcheck="false"></div>
<div class="ibuc-field"><label for="mb-r2">Register 2 (next address)</label><input id="mb-r2" type="text" value="E979" autocomplete="off" spellcheck="false"></div>
<div class="ibuc-field"><label for="mb-f">Register format</label><select id="mb-f"><option value="hex" selected>Hex (0 to FFFF)</option><option value="dec">Decimal (0 to 65535 or signed)</option></select></div>
<div class="ibuc-field"><label for="mb-o">Device byte order</label><select id="mb-o"><option value="ABCD" selected>ABCD, big endian</option><option value="CDAB">CDAB, word swap</option><option value="BADC">BADC, byte swap</option><option value="DCBA">DCBA, little endian</option></select></div>
</div>
<div class="tl-row"><button type="button" class="tl-btn" data-p="hex,42F6,E979,ABCD">123.456 ABCD</button><button type="button" class="tl-btn" data-p="hex,0000,4291,CDAB">72.5 CDAB</button><button type="button" class="tl-btn" data-p="hex,447A,0000,ABCD">1000.0</button><button type="button" class="tl-btn" data-p="dec,1,34464,ABCD">INT32 100000</button></div>
<div class="mb-err" id="mb-err"></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Float32 value</span><b class="tl-res" id="mb-main"></b></div><div class="ibuc-o"><span>Bytes A B C D (IEEE 754)</span><b class="tl-res" id="mb-hex"></b></div><div class="ibuc-o"><span>UINT32</span><b id="mb-u"></b></div><div class="ibuc-o"><span>INT32</span><b id="mb-i"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="mb-steps"></ol></div>
<p class="tl-small">All four byte orders for the same two registers. The highlighted row is the order you picked. The right order is usually the one with a sensible value.</p>
<div class="ibuc-tw"><table class="ibuc-t" id="mb-tab"><thead><tr><th>Order</th><th>Bytes A B C D</th><th>Float32</th><th>UINT32</th><th>INT32</th></tr></thead><tbody></tbody></table></div>
<h3 class="mb-h">Value to registers</h3>
<div class="mb-g">
<div class="ibuc-field"><label for="mb-v">Value</label><input id="mb-v" type="number" value="72.5" step="any"></div>
<div class="ibuc-field"><label for="mb-t">Data type</label><select id="mb-t"><option value="f" selected>Float32 (REAL)</option><option value="u">UINT32</option><option value="i">INT32 (DINT)</option></select></div>
</div>
<div class="mb-err" id="mb-eerr"></div>
<div class="ibuc-tw"><table class="ibuc-t" id="mb-etab"><thead><tr><th>Order</th><th>Registers 1 and 2 (hex)</th><th>Registers 1 and 2 (decimal)</th></tr></thead><tbody></tbody></table></div>''',
 how='''<h2>Why Modbus Byte Order Matters</h2>
<p>Every Modbus holding or input register is 16 bits, two bytes. A 32 bit float or a 32 bit integer does not fit in one register, so a device spreads it across two neighbouring registers. Modbus itself sends each register high byte first, but it does not say which register holds the high half of a 32 bit value. Each maker chose its own order, and that is why a meter can read 123.456 on one SCADA and a huge nonsense number on another.</p>
<p>Name the four bytes of the IEEE 754 value A (most significant) to D (least significant). The four orders in use are:</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Order</th><th>Common name</th><th>Register 1</th><th>Register 2</th><th>Description</th></tr></thead><tbody>
<tr><td>ABCD</td><td>Big endian</td><td>A B</td><td>C D</td><td>High word first, high byte first</td></tr>
<tr><td>CDAB</td><td>Word swap</td><td>C D</td><td>A B</td><td>Low word first, high byte in each word</td></tr>
<tr><td>BADC</td><td>Byte swap</td><td>B A</td><td>D C</td><td>High word first, bytes reversed in each word</td></tr>
<tr><td>DCBA</td><td>Little endian</td><td>D C</td><td>B A</td><td>Everything reversed</td></tr></tbody></table></div>
<p>The names follow the Chipkin Modbus byte order reference and the libmodbus functions modbus_get_float_abcd, _cdab, _badc and _dcba. ABCD is the most common, and CDAB is the most common of the swapped orders.</p>
<div class="ibuc-fbox">Float32 = (&minus;1)<sup>sign</sup> &times; 1.mantissa &times; 2<sup>(exponent &minus; 127)</sup><br>sign = bit 31, exponent = bits 30 to 23, mantissa = bits 22 to 0 of A B C D</div>
<h3>Worked example</h3>
<p>A transmitter returns register 1 = 0x42F6 and register 2 = 0xE979. Read as ABCD, the bytes are 42 F6 E9 79. The sign bit is 0, the exponent bits are 1000 0101 = 133, so the scale is 2<sup>133 &minus; 127</sup> = 64, and the mantissa gives 1.929 for a value of 123.456. The converter opens with this example. If the SCADA wrongly uses CDAB, it builds E9 79 42 F6 and shows &minus;1.883367e+25, a clear sign of a word swap.</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Value</th><th>ABCD registers</th><th>CDAB registers</th></tr></thead><tbody>
<tr><td>72.5</td><td>4291 0000</td><td>0000 4291</td></tr><tr><td>101.0</td><td>42CA 0000</td><td>0000 42CA</td></tr><tr><td>123.456</td><td>42F6 E979</td><td>E979 42F6</td></tr><tr><td>1000.0</td><td>447A 0000</td><td>0000 447A</td></tr></tbody></table></div>
<h3>Finding the right order on site</h3>
<p>Pick a value you already know, such as a temperature shown on the device display. Read the two registers once and compare all four rows of the table above. The order that gives the displayed value is the one to set in the PLC, HMI or gateway driver. Values like 0.0, a tiny number near 1e&minus;40 or a number above 1e+20 usually point to the wrong order or the wrong start address.</p>
<div class="ibuc-key"><b>Key insight:</b> if the value is right but off by one register, the order is not the problem. Check the start address first with the Modbus address calculator, then the byte order.</div>
<p>Related tools: the <a href="https://www.instrumentationblog.in/tools/communication-protocols/ieee-754-float-converter/">IEEE 754 float converter</a> for the bit level breakdown, the <a href="https://www.instrumentationblog.in/tools/communication-protocols/modbus-address-calculator/">Modbus address calculator</a> for 40001 style addresses and the <a href="https://www.instrumentationblog.in/tools/communication-protocols/modbus-frame-decoder/">Modbus frame decoder</a> to pull the registers out of a raw RTU frame.</p>''',
 faq=[('What is CDAB byte order in Modbus?','CDAB, also called word swap, sends the low 16 bit word first and the high word second, with the high byte first inside each word. 123.456 is sent as E979 then 42F6.'),
      ('Which Modbus byte order is the default?','ABCD, big endian, is the most common: the high word is in the first register and the high byte comes first. Always confirm it in the device manual.'),
      ('How many registers does a Modbus float use?','A 32 bit float uses two 16 bit registers. A 64 bit double uses four registers.'),
      ('Why does my Modbus float show a huge or tiny number?','The byte order or the start address is wrong. Try the other three orders on the same two registers, and check that you are not one register off.'),
      ('Does the Modbus specification define 32 bit byte order?','No. Modbus defines 16 bit registers sent high byte first. How two registers combine into a 32 bit value is set by each device maker.')],
 ymal=('modbus-register-map','Modbus register map and addressing'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},OR=['ABCD','CDAB','BADC','DCBA'],NM={ABCD:'big endian',CDAB:'word swap',BADC:'byte swap',DCBA:'little endian'};
function h2(n){return ('0'+n.toString(16).toUpperCase()).slice(-2)}function h4(n){return ('000'+n.toString(16).toUpperCase()).slice(-4)}
function fmt(v){if(isNaN(v))return 'NaN';if(!isFinite(v))return v>0?'+Infinity':'-Infinity';if(v===0)return (1/v<0)?'-0':'0';var a=Math.abs(v);
 if(a>=1e7||a<1e-4){var e=v.toExponential(6).replace(/\.?0+e/,'e');return e}return String(parseFloat(v.toPrecision(7)))}
function reg(s,f){s=s.replace(/\s/g,'');if(f==='hex'){s=s.replace(/^0x/i,'');if(!/^[0-9a-fA-F]{1,4}$/.test(s))return null;return parseInt(s,16)}
 if(!/^-?\d{1,5}$/.test(s))return null;var n=+s;if(n<-32768||n>65535)return null;return n<0?n+65536:n}
function abcd(w,o){var r={};for(var i=0;i<4;i++)r[o.charAt(i)]=w[i];return [r.A,r.B,r.C,r.D]}
function dec(b){var dv=new DataView(new ArrayBuffer(4));for(var i=0;i<4;i++)dv.setUint8(i,b[i]);return {f:dv.getFloat32(0,false),u:dv.getUint32(0,false),i:dv.getInt32(0,false)}}
function calc(){var f=$('mb-f').value,r1=reg($('mb-r1').value,f),r2=reg($('mb-r2').value,f),sel=$('mb-o').value;
 if(r1===null||r2===null){$('mb-err').textContent=f==='hex'?'Enter each register as 1 to 4 hex digits (0 to FFFF).':'Enter each register as a whole number from -32768 to 65535.';['mb-main','mb-hex','mb-u','mb-i'].forEach(function(k){$(k).textContent=''});$('mb-steps').innerHTML='';$('mb-tab').tBodies[0].innerHTML='';return}
 $('mb-err').textContent='';var w=[r1>>8,r1&255,r2>>8,r2&255],h='';
 OR.forEach(function(o){var b=abcd(w,o),d=dec(b);h+='<tr data-o="'+o+'" class="'+(o===sel?'mb-cur':'')+'"><td>'+o+'</td><td>'+b.map(h2).join(' ')+'</td><td>'+fmt(d.f)+'</td><td>'+d.u+'</td><td>'+d.i+'</td></tr>'});
 $('mb-tab').tBodies[0].innerHTML=h;var b=abcd(w,sel),d=dec(b),bits='';for(var i=0;i<4;i++)bits+=('0000000'+b[i].toString(2)).slice(-8);
 var sg=+bits.charAt(0),ex=parseInt(bits.substr(1,8),2);
 $('mb-main').textContent=fmt(d.f);$('mb-hex').textContent=b.map(h2).join(' ');$('mb-u').textContent=String(d.u);$('mb-i').textContent=String(d.i);
 var st=['Register 1 = 0x'+h4(r1)+' ('+r1+'), register 2 = 0x'+h4(r2)+' ('+r2+')','Bytes in the order received: '+w.map(h2).join(' '),
  sel+' ('+NM[sel]+') means these bytes are '+sel.split('').join(' ')+', so rearranged as A B C D: '+b.map(h2).join(' '),
  'Bits: sign '+sg+', exponent '+bits.substr(1,8)+' = '+ex+(ex>0&&ex<255?', scale 2^('+ex+' - 127) = 2^'+(ex-127):(ex===255?', all ones: infinity or NaN':', zero: denormal or zero')),
  'Float32 = '+fmt(d.f)+', the same 4 bytes as UINT32 = '+d.u+' and as INT32 = '+d.i];
 $('mb-steps').innerHTML=st.map(function(t){return '<li>'+t+'</li>'}).join('')}
function enc(){var t=$('mb-t').value,s=$('mb-v').value,v=+s,dv=new DataView(new ArrayBuffer(4)),e='';
 if(s===''||isNaN(v))e='Enter a number.';else if(t==='u'&&(v<0||v>4294967295||v%1))e='UINT32 takes a whole number from 0 to 4294967295.';else if(t==='i'&&(v<-2147483648||v>2147483647||v%1))e='INT32 takes a whole number from -2147483648 to 2147483647.';
 $('mb-eerr').textContent=e;if(e){$('mb-etab').tBodies[0].innerHTML='';return}
 if(t==='f')dv.setFloat32(0,v,false);else if(t==='u')dv.setUint32(0,v,false);else dv.setInt32(0,v,false);
 var A=[0,1,2,3].map(function(i){return dv.getUint8(i)}),L={A:A[0],B:A[1],C:A[2],D:A[3]},sel=$('mb-o').value,h='';
 OR.forEach(function(o){var x=o.split('').map(function(c){return L[c]}),r1=x[0]*256+x[1],r2=x[2]*256+x[3];
  h+='<tr data-o="'+o+'" class="'+(o===sel?'mb-cur':'')+'"><td>'+o+'</td><td>'+h4(r1)+' '+h4(r2)+'</td><td>'+r1+', '+r2+'</td></tr>'});
 $('mb-etab').tBodies[0].innerHTML=h}
['mb-r1','mb-r2','mb-v'].forEach(function(k){$(k).addEventListener('input',k==='mb-v'?enc:calc)});['mb-f'].forEach(function(k){$(k).addEventListener('change',calc)});
$('mb-o').addEventListener('change',function(){calc();enc()});$('mb-t').addEventListener('change',enc);
Array.prototype.forEach.call(document.querySelectorAll('[data-p]'),function(btn){btn.addEventListener('click',function(){var p=btn.getAttribute('data-p').split(',');$('mb-f').value=p[0];$('mb-r1').value=p[1];$('mb-r2').value=p[2];$('mb-o').value=p[3];calc();enc()})});
calc();enc();})();''')
