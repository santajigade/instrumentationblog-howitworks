from tools_logic import CSS
B='https://www.instrumentationblog.in/tools/communication-protocols/'
T=dict(sec='communication-protocols',slug='modbus-tcp-frame-decoder',short='MBAP header and PDU, function codes 01 to 16',
 title='Modbus TCP Frame Decoder: MBAP Header and PDU Online',
 desc='Free Modbus TCP frame decoder: paste a hex frame to split the MBAP header, check the length field and decode function codes 01 to 16 and exceptions.',
 h1='Modbus TCP Frame Decoder',
 intro='Paste a Modbus TCP frame in hex, as captured by Wireshark or a test tool. The decoder splits the MBAP header, checks the length field, and decodes the function code, addresses, quantities, data values and exception codes byte by byte.',
 pills=['MBAP header check','Function codes 01 to 06, 15, 16','Requests and responses','Exception codes'],
 test="document.getElementById('mt-fc').textContent==='03 Read Holding Registers' && document.getElementById('mt-len').textContent.indexOf('OK')===0 && document.getElementById('mt-sum').textContent.indexOf('start 107')>-1",
 css=CSS+'''
.ibuc .mt-in{width:100%;min-height:70px;font:15px/1.5 Consolas,Menlo,monospace;border:1.5px solid var(--b);border-radius:10px;padding:10px;box-sizing:border-box}
.ibuc .mt-bytes{display:flex;flex-wrap:wrap;gap:6px;margin:12px 0}
.ibuc .mt-bytes span{display:inline-block;padding:5px 7px;border-radius:8px;font:700 14px Consolas,Menlo,monospace}
.ibuc .mt-h{background:#e4f6f7;color:#0f5f63}.ibuc .mt-u{background:#fff4e0;color:#7c4a03}.ibuc .mt-f{background:#f3edfc;color:#4b2a86}.ibuc .mt-d{background:#eef1f5;color:#333}.ibuc .mt-x{background:#fde2e2;color:#8a1c1c}
.ibuc .mt-t td:first-child{font-family:Consolas,Menlo,monospace;white-space:nowrap}''',
 tool='''<div class="ibuc-field"><label for="mt-hex">Modbus TCP frame (hex bytes)</label><textarea id="mt-hex" class="mt-in" spellcheck="false">00 01 00 00 00 06 11 03 00 6B 00 03</textarea></div>
<div class="tl-row"><label for="mt-dir" style="font-weight:700">Direction</label><select id="mt-dir" style="width:auto"><option value="a" selected>Auto detect</option><option value="q">Request (client to server)</option><option value="r">Response (server to client)</option></select></div>
<div class="tl-row"><span class="tl-small">Examples:</span>
<button type="button" class="tl-btn" data-h="00 01 00 00 00 06 11 03 00 6B 00 03" data-d="a">FC03 request</button>
<button type="button" class="tl-btn" data-h="00 01 00 00 00 09 11 03 06 02 2B 00 00 00 64" data-d="a">FC03 response</button>
<button type="button" class="tl-btn" data-h="00 03 00 00 00 05 01 01 02 CD 01" data-d="r">FC01 response</button>
<button type="button" class="tl-btn" data-h="00 02 00 00 00 06 01 05 00 AC FF 00" data-d="a">FC05 write coil</button>
<button type="button" class="tl-btn" data-h="00 05 00 00 00 0B 01 10 00 01 00 02 04 00 0A 01 02" data-d="a">FC16 request</button>
<button type="button" class="tl-btn" data-h="00 04 00 00 00 03 01 83 02" data-d="a">Exception 83 02</button></div>
<div class="ibuc-status ibuc-warn" id="mt-w" style="display:none"></div>
<div class="mt-bytes" id="mt-bytes"></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Function</span><b id="mt-fc"></b></div><div class="ibuc-o main"><span>Frame type</span><b id="mt-type"></b></div><div class="ibuc-o"><span>Length field check</span><b id="mt-len"></b></div><div class="ibuc-o"><span>Summary</span><b id="mt-sum"></b></div></div>
<div class="ibuc-tw"><table class="ibuc-t mt-t" id="mt-tab"></table></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="mt-steps"></ol></div>''',
 how='''<h2>How a Modbus TCP Frame Is Built</h2>
<p>A Modbus TCP message, called the ADU, is the normal Modbus PDU (function code plus data) with a 7 byte MBAP header in front. There is no CRC: TCP already checks the data. All Modbus TCP traffic goes to the registered TCP port 502. The header is defined in the Modbus Messaging on TCP/IP Implementation Guide.</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Field</th><th>Bytes</th><th>Meaning</th><th>Set by</th></tr></thead><tbody>
<tr><td>Transaction identifier</td><td>2</td><td>Pairs a response with its request</td><td>Client; server copies it back</td></tr>
<tr><td>Protocol identifier</td><td>2</td><td>0 = Modbus protocol</td><td>Client; server copies it back</td></tr>
<tr><td>Length</td><td>2</td><td>Number of following bytes (unit identifier plus PDU)</td><td>Client in the request, server in the response</td></tr>
<tr><td>Unit identifier</td><td>1</td><td>Slave address behind a gateway; often 1, 0 or 255 for a direct TCP device</td><td>Client; server copies it back</td></tr>
<tr><td>Function code</td><td>1</td><td>What to do (03 = read holding registers)</td><td>Client; server adds 0x80 on an error</td></tr>
<tr><td>Data</td><td>0 to 252</td><td>Addresses, quantities, byte count, values</td><td>Both</td></tr>
</tbody></table></div>
<div class="ibuc-fbox">Length field = 1 (unit identifier) + PDU bytes = total frame bytes − 6<br>Exception function code = request function code + 0x80</div>
<h3>Worked example</h3>
<p>The request <code>00 01 00 00 00 06 11 03 00 6B 00 03</code> decodes as transaction 1, protocol 0, length 6, unit 17 (0x11), function 03 Read Holding Registers, start address 0x006B = 107 and quantity 3. Counting the bytes after the length field gives 1 + 5 = 6, so the length is OK. In 1 based Modicon numbering the client is reading registers 40108 to 40110.</p>
<p>The response <code>00 01 00 00 00 09 11 03 06 02 2B 00 00 00 64</code> carries the same transaction and unit, a byte count of 6 and three values: 0x022B = 555, 0 and 0x0064 = 100. The tool opens with the request; click the FC03 response example to see the values.</p>
<h3>Function codes and limits</h3>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Code</th><th>Name</th><th>Request data</th><th>Limit per request</th></tr></thead><tbody>
<tr><td>01 / 02</td><td>Read Coils / Discrete Inputs</td><td>start, quantity</td><td>2000 bits</td></tr>
<tr><td>03 / 04</td><td>Read Holding / Input Registers</td><td>start, quantity</td><td>125 registers</td></tr>
<tr><td>05</td><td>Write Single Coil</td><td>address, FF00 (on) or 0000 (off)</td><td>1 coil</td></tr>
<tr><td>06</td><td>Write Single Register</td><td>address, value</td><td>1 register</td></tr>
<tr><td>15 (0x0F)</td><td>Write Multiple Coils</td><td>start, quantity, byte count, bits</td><td>1968 coils</td></tr>
<tr><td>16 (0x10)</td><td>Write Multiple Registers</td><td>start, quantity, byte count, values</td><td>123 registers</td></tr>
</tbody></table></div>
<p>Common exception codes are 01 illegal function, 02 illegal data address, 03 illegal data value, 04 server device failure, 06 server device busy, 0A gateway path unavailable and 0B gateway target device failed to respond.</p>
<div class="ibuc-key"><b>Key insight:</b> the address in the frame is a 0 based offset. Register 40001 is sent as 0x0000, so an "off by one" reading is almost always a numbering mismatch, not a broken device. Check it with the <a href="'''+B+'''modbus-address-calculator/">Modbus address calculator</a>.</div>
<p>For serial frames with a CRC use the <a href="'''+B+'''modbus-frame-decoder/">Modbus RTU frame decoder</a> and the <a href="'''+B+'''modbus-crc-calculator/">Modbus CRC calculator</a>. To turn two registers into a real number, use the <a href="'''+B+'''ieee-754-float-converter/">IEEE 754 float converter</a>.</p>''',
 faq=[('What is the MBAP header in Modbus TCP?','The 7 byte Modbus Application Protocol header: transaction identifier (2), protocol identifier (2), length (2) and unit identifier (1). It replaces the slave address and CRC of Modbus RTU.'),
      ('What does the length field count?','The number of bytes that follow it: the unit identifier plus the function code and data. It equals the total frame length minus 6.'),
      ('What unit identifier should I use for Modbus TCP?','For a device addressed directly by IP the value is often ignored; 1, 0 or 255 are common. Behind a TCP to RTU gateway it must be the slave address of the serial device.'),
      ('Does Modbus TCP have a CRC?','No. TCP and Ethernet already check the data, so Modbus TCP frames carry no CRC.'),
      ('What does function code 0x83 mean?','It is an exception response to function 03. The next byte is the exception code, for example 02 means illegal data address.')],
 ymal=('modbus-protocol-explained','Modbus protocol explained: RTU vs TCP'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)};
var FN={1:'Read Coils',2:'Read Discrete Inputs',3:'Read Holding Registers',4:'Read Input Registers',5:'Write Single Coil',6:'Write Single Register',15:'Write Multiple Coils',16:'Write Multiple Registers'};
var EX={1:'Illegal function',2:'Illegal data address',3:'Illegal data value',4:'Server device failure',5:'Acknowledge',6:'Server device busy',8:'Memory parity error',10:'Gateway path unavailable',11:'Gateway target device failed to respond'};
var BASE={1:1,2:10001,3:40001,4:30001,5:1,6:40001,15:1,16:40001},LIM={1:2000,2:2000,3:125,4:125,15:1968,16:123};
function h2(x){return ('0'+x.toString(16).toUpperCase()).slice(-2)}
function h4(x){return ('000'+x.toString(16).toUpperCase()).slice(-4)}
function fc2(f){return (f<10?'0':'')+f}
function run(){var raw=$('mt-hex').value.replace(/0x/gi,'').replace(/[^0-9a-fA-F]/g,''),w=$('mt-w'),rows=[],st=[],warn=[],cls=[];
 var clear=function(m){w.style.display='';w.textContent=m;['mt-fc','mt-type','mt-len','mt-sum'].forEach(function(i){$(i).textContent='-'});$('mt-bytes').innerHTML='';$('mt-tab').innerHTML='';$('mt-steps').innerHTML=''};
 if(raw.length%2){clear('Odd number of hex digits. Each byte needs 2 digits.');return}
 var b=[];for(var i=0;i<raw.length;i+=2)b.push(parseInt(raw.substr(i,2),16));
 if(b.length<8){clear('A Modbus TCP frame needs at least 8 bytes: 7 byte MBAP header plus a function code.');return}
 var tid=b[0]*256+b[1],pid=b[2]*256+b[3],len=b[4]*256+b[5],uid=b[6],f=b[7],p=b.slice(7),n=p.length,dir=$('mt-dir').value;
 var W=function(o){return p[o]*256+p[o+1]};
 rows.push([h2(b[0])+' '+h2(b[1]),'Transaction identifier',tid]);
 rows.push([h2(b[2])+' '+h2(b[3]),'Protocol identifier',pid+(pid===0?' (Modbus)':' (should be 0)')]);
 rows.push([h2(b[4])+' '+h2(b[5]),'Length',len+' bytes follow']);
 rows.push([h2(uid),'Unit identifier',uid]);
 if(pid!==0)warn.push('Protocol identifier is '+pid+'; Modbus TCP uses 0.');
 var lok=len===b.length-6;$('mt-len').textContent=lok?'OK, '+len+' = '+(b.length-6)+' bytes after the length field':'Mismatch: field says '+len+', frame has '+(b.length-6);
 if(!lok)warn.push('Length field does not match the bytes received.');
 st.push('Header: transaction '+tid+', protocol '+pid+', length '+len+', unit '+uid);
 st.push('Bytes after the length field: '+(b.length-6)+' (unit identifier plus '+n+' PDU bytes), so the length field is '+(lok?'correct':'wrong'));
 for(i=0;i<7;i++)cls.push(i===6?'mt-u':'mt-h');
 var type='',fcText='',sum='';
 if(f>=128){var bf=f-128,ec=p[1];fcText=h2(f)+' Exception to '+fc2(bf)+' '+(FN[bf]||'');type='Exception response';
  rows.push([h2(f),'Function code',h2(f)+' = '+h2(bf)+' + 80 (error flag)']);
  if(n>1)rows.push([h2(ec),'Exception code',h2(ec)+' '+(EX[ec]||'Unknown code')]);
  sum='Server rejected function '+fc2(bf)+': '+(EX[ec]||'unknown exception code');st.push('Function byte '+h2(f)+' has the high bit set, so it is an exception: '+h2(f)+' minus 80 = '+h2(bf));
  if(n!==2)warn.push('An exception PDU should be exactly 2 bytes.');
  cls.push('mt-x');for(i=1;i<n;i++)cls.push('mt-x')}
 else if(!FN[f]){fcText=fc2(f)+' (not decoded here)';type='Unknown';sum='Function code '+f+' is outside 01 to 06, 15, 16';rows.push([h2(f),'Function code',f]);cls.push('mt-f')}
 else{fcText=fc2(f)+' '+FN[f];rows.push([h2(f),'Function code',fc2(f)+' '+FN[f]]);cls.push('mt-f');var isReq;
  if(f<=4){if(dir==='q')isReq=true;else if(dir==='r')isReq=false;else isReq=(n===5);
   if(isReq){var s=W(1),q=W(3);type='Request';rows.push([h2(p[1])+' '+h2(p[2]),'Start address',s+' (0x'+h4(s)+'), number '+(s+BASE[f])]);rows.push([h2(p[3])+' '+h2(p[4]),'Quantity',q]);
    sum='Read '+q+(f<=2?' bits':' registers')+', start '+s+' ('+(s+BASE[f])+' to '+(s+q-1+BASE[f])+')';
    if(q<1||q>LIM[f])warn.push('Quantity '+q+' is outside 1 to '+LIM[f]+' for function '+fc2(f)+'.');if(n!==5)warn.push('A read request PDU should be 5 bytes.');
    if(dir==='a'&&f<=2&&p[1]===3)warn.push('This could also be a 3 byte response; set the direction if needed.')}
   else{var bc=p[1];type='Response';rows.push([h2(bc),'Byte count',bc]);
    if(bc!==n-2)warn.push('Byte count '+bc+' does not match the '+(n-2)+' data bytes.');
    if(f<=2){var bits=[];for(i=0;i<bc&&i+2<n;i++)for(var k=0;k<8;k++)bits.push((p[2+i]>>k)&1);
     for(i=0;i<bc&&i+2<n;i++)rows.push([h2(p[2+i]),'Bits '+(i*8)+' to '+(i*8+7)+' (LSB first)',bits.slice(i*8,i*8+8).join(' ')]);
     sum=bc+' byte(s) of status: '+bits.length+' bits, first bit = '+bits[0];st.push('Bits are packed LSB first: bit 0 of the first byte is the lowest address')}
    else{var vals=[];for(i=2;i+1<n;i+=2){var v=W(i),sv=v>32767?v-65536:v;vals.push(v);rows.push([h2(p[i])+' '+h2(p[i+1]),'Register '+((i-2)/2+1),v+(sv<0?' (signed '+sv+')':'')])}
     sum=vals.length+' register value(s): '+vals.join(', ');if(bc%2)warn.push('Register byte count should be even.')}}
   for(i=1;i<n;i++)cls.push(isReq?'mt-d':(i===1?'mt-d':'mt-d'))}
  else if(f===5||f===6){var a=W(1),v=W(3);type=dir==='r'?'Response (echo of request)':'Request or echo response (identical)';
   rows.push([h2(p[1])+' '+h2(p[2]),'Address',a+' (0x'+h4(a)+'), number '+(a+BASE[f])]);
   if(f===5){var on=v===0xFF00,off=v===0;rows.push([h2(p[3])+' '+h2(p[4]),'Value',on?'FF00 = ON':off?'0000 = OFF':h4(v)+' (invalid, must be FF00 or 0000)']);if(!on&&!off)warn.push('Coil value must be FF00 (on) or 0000 (off).');sum='Set coil '+a+' '+(on?'ON':off?'OFF':'invalid value')}
   else{rows.push([h2(p[3])+' '+h2(p[4]),'Value',v+' (0x'+h4(v)+')']);sum='Write '+v+' to register offset '+a+' ('+(a+40001)+')'}
   if(n!==5)warn.push('This PDU should be 5 bytes.');for(i=1;i<n;i++)cls.push('mt-d')}
  else{var s2=W(1),q2=W(3);isReq=dir==='q'?true:dir==='r'?false:(n>5);
   rows.push([h2(p[1])+' '+h2(p[2]),'Start address',s2+' (0x'+h4(s2)+'), number '+(s2+BASE[f])]);rows.push([h2(p[3])+' '+h2(p[4]),'Quantity',q2]);
   if(q2<1||q2>LIM[f])warn.push('Quantity '+q2+' is outside 1 to '+LIM[f]+'.');
   if(isReq){type='Request';var bc2=p[5];rows.push([h2(bc2),'Byte count',bc2]);var need=f===15?Math.ceil(q2/8):q2*2;
    if(bc2!==need)warn.push('Byte count should be '+need+' for '+q2+(f===15?' coils.':' registers.'));if(bc2!==n-6)warn.push('Byte count does not match the data bytes.');
    if(f===16){var vv=[];for(i=6;i+1<n;i+=2){vv.push(W(i));rows.push([h2(p[i])+' '+h2(p[i+1]),'Register '+((i-6)/2+1),W(i)])}sum='Write '+vv.join(', ')+' from start '+s2+' ('+(s2+40001)+')'}
    else{var cb=[];for(i=6;i<n;i++){var bb=[];for(k=0;k<8;k++)bb.push((p[i]>>k)&1);cb=cb.concat(bb);rows.push([h2(p[i]),'Coil bits (LSB first)',bb.join(' ')])}sum='Write '+q2+' coils from start '+s2+': '+cb.slice(0,q2).join(' ')}}
   else{type='Response';sum='Confirmed write of '+q2+(f===15?' coils':' registers')+' from start '+s2;if(n!==5)warn.push('The response PDU should be 5 bytes.')}
   for(i=1;i<n;i++)cls.push('mt-d')}
  st.push('Function '+fc2(f)+' is '+FN[f]+'; PDU is '+n+' bytes, read as a '+type.toLowerCase());}
 st.push('Addresses in the frame are 0 based offsets; the number shown adds the usual Modicon base');
 $('mt-fc').textContent=fcText;$('mt-type').textContent=type;$('mt-sum').textContent=sum;
 w.style.display=warn.length?'':'none';w.textContent=warn.join(' ');
 $('mt-bytes').innerHTML=b.map(function(x,i){return '<span class="'+(cls[i]||'mt-d')+'">'+h2(x)+'</span>'}).join('');
 $('mt-tab').innerHTML='<thead><tr><th>Bytes</th><th>Field</th><th>Value</th></tr></thead><tbody>'+rows.map(function(r){return '<tr><td>'+r[0]+'</td><td>'+r[1]+'</td><td>'+r[2]+'</td></tr>'}).join('')+'</tbody>';
 $('mt-steps').innerHTML=st.map(function(s){return '<li>'+s+'</li>'}).join('')}
Array.prototype.forEach.call(document.querySelectorAll('#tl-app [data-h]'),function(x){x.addEventListener('click',function(){$('mt-hex').value=x.getAttribute('data-h');$('mt-dir').value=x.getAttribute('data-d');run()})});
$('mt-hex').addEventListener('input',run);$('mt-dir').addEventListener('change',run);run();})();''')
