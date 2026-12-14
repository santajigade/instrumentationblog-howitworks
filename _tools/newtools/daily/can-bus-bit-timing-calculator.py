from tools_logic import CSS
# Sources opened 2026-12-14: Bosch "The Configuration of the CAN Bit Timing" (6th iCC; segment ranges,
# 8 to 25 tq, tq = BRP / fsys, SJW rule, IPT up to 2 tq, BTR0 and BTR1 formulas), Microchip SAM9X60
# "CAN Bit Timing Configuration" (sample point at the end of Phase Seg1, IPT 2 tq, 48 MHz example) and
# ST community "CAN (bxCAN) bit time configuration on STM32 MCUs" (BS1 1 to 16, BS2 1 to 8,
# recommended sample point 87.5 %). Reference cases recomputed in Python (16, 8, 45, 48, 36 MHz).
B='https://www.instrumentationblog.in/tools/communication-protocols/'
T=dict(sec='communication-protocols',slug='can-bus-bit-timing-calculator',short='Prescaler, segments, sample point',
 title='CAN Bus Bit Timing Calculator: Prescaler, TSEG1, Sample Point',
 desc='Free CAN bus bit timing calculator: enter the CAN clock and bit rate to get the prescaler, time quanta, TSEG1, TSEG2, SJW and sample point for each option.',
 h1='CAN Bus Bit Timing Calculator',
 intro='Enter the CAN controller clock, the bit rate and the sample point you want. The calculator lists every prescaler that gives the exact bit rate with 8 to 25 time quanta, picks the setting closest to your sample point and shows the segment lengths, SJW and register values.',
 pills=['8 to 25 time quanta','Sample point match','TSEG1, TSEG2, SJW','STM32 BS1 and BS2'],
 test="document.getElementById('cb-best').textContent==='BRP 2, 16 tq, sample point 87.5 %' && document.getElementById('cb-seg').textContent==='TSEG1 13 (Prop 8 + Phase1 5), TSEG2 2' && document.getElementById('cb-reg').textContent==='BTR0 0x41, BTR1 0x1C' && document.querySelectorAll('#cb-tab tbody tr').length===2",
 css=CSS+'''
.ibuc .cb-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:12px}
.ibuc tr.cb-top td{background:#e6f4ea;font-weight:700}
.ibuc .cb-bar{display:flex;height:34px;border-radius:8px;overflow:hidden;margin:10px 0 4px;font:700 12px Consolas,Menlo,monospace;color:#fff}
.ibuc .cb-bar div{display:flex;min-width:52px !important;align-items:center;justify-content:center;min-width:0;overflow:hidden;white-space:nowrap}
.ibuc .cb-sp{font-size:13px;color:var(--m)}''',
 tool='''<div class="tl-ex">Examples: <button type="button" data-v="16,500,87.5">16 MHz, 500 kbit/s</button><button type="button" data-v="8,125,87.5">8 MHz, 125 kbit/s</button><button type="button" data-v="45,500,87.5">45 MHz, 500 kbit/s</button><button type="button" data-v="48,1000,87.5">48 MHz, 1 Mbit/s</button></div>
<div class="cb-g"><div class="ibuc-field"><label for="cb-f">CAN clock (MHz)</label><input type="number" id="cb-f" value="16" min="0.1" step="any"></div>
<div class="ibuc-field"><label for="cb-b">Bit rate (kbit/s)</label><input type="number" id="cb-b" value="500" min="1" step="any"></div>
<div class="ibuc-field"><label for="cb-s">Target sample point (%)</label><input type="number" id="cb-s" value="87.5" min="50" max="95" step="any"></div>
<div class="ibuc-field"><label for="cb-m">Maximum prescaler (BRP)</label><input type="number" id="cb-m" value="64" min="1" max="1024" step="1"></div>
<div class="ibuc-field"><label for="cb-i">Minimum TSEG2 (IPT, tq)</label><select id="cb-i"><option value="1">1</option><option value="2" selected>2</option></select></div></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Best setting</span><b id="cb-best"></b></div><div class="ibuc-o main"><span>Segments</span><b id="cb-seg"></b></div><div class="ibuc-o"><span>Time quantum and SJW</span><b id="cb-tq"></b></div><div class="ibuc-o"><span>STM32 bxCAN</span><b id="cb-st"></b></div><div class="ibuc-o"><span>Register values (Bosch formula)</span><b id="cb-reg"></b></div></div>
<div class="cb-bar" id="cb-bar"></div><div class="cb-sp" id="cb-spt"></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="cb-steps"></ol></div>
<h3 style="margin-top:18px">All valid prescaler options</h3>
<div class="ibuc-tw"><table class="ibuc-t" id="cb-tab"></table></div>
<p class="tl-small">Enter the clock that feeds the CAN bit timing logic (the system clock fsys). Some controllers divide the oscillator by 2 first; check your data sheet.</p>''',
 how='''<h2>How CAN Bit Timing Works</h2>
<p>Every CAN node must sample each bit at the same moment, so the bit time is cut into small equal slices called time quanta (tq). The CAN controller makes one time quantum by dividing its clock with the baud rate prescaler (BRP). The Bosch paper "The Configuration of the CAN Bit Timing" sets the rules that ISO 11898 controllers follow.</p>
<div class="ibuc-fbox">tq = BRP &divide; fsys<br>Bit time = (1 + TSEG1 + TSEG2) &times; tq, with 8 to 25 tq per bit<br>Sample point (%) = (1 + TSEG1) &divide; (1 + TSEG1 + TSEG2) &times; 100</div>
<h3>The four segments</h3>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Segment</th><th>Length (tq)</th><th>Purpose</th></tr></thead><tbody>
<tr><td>Sync_Seg</td><td>1, fixed</td><td>Edges are expected here; synchronizes the nodes</td></tr>
<tr><td>Prop_Seg</td><td>1 to 8</td><td>Covers the bus, transceiver and comparator delays</td></tr>
<tr><td>Phase_Seg1</td><td>1 to 8</td><td>Before the sample point; may be lengthened by resynchronization</td></tr>
<tr><td>Phase_Seg2</td><td>up to 8, at least the information processing time</td><td>After the sample point; may be shortened by resynchronization</td></tr>
<tr><td>SJW</td><td>1 to 4</td><td>Largest correction per resynchronization, never longer than a phase segment</td></tr>
</tbody></table></div>
<p>Many data sheets join Prop_Seg and Phase_Seg1 into one value, TSEG1 (STM32 calls it BS1, range 1 to 16) and call Phase_Seg2 TSEG2 (BS2, range 1 to 8). The sample point sits at the end of Phase_Seg1. ST recommends 87.5 % for all common bit rates, with 75 to 90 % valid at 800 kbit/s and 1 Mbit/s and 85 to 90 % below that.</p>
<h3>Worked example</h3>
<p>A controller runs from a 16 MHz CAN clock and the bus runs at 500 kbit/s. One bit lasts 2 &micro;s, which is 32 clock periods. A prescaler of 1 would give 32 tq, more than the 25 allowed. BRP = 2 gives tq = 125 ns and 16 tq per bit. For 87.5 %, (1 + TSEG1) &divide; 16 = 0.875, so TSEG1 = 13 and TSEG2 = 16 &minus; 1 &minus; 13 = 2. Prop_Seg is limited to 8, so Phase_Seg1 = 5. SJW is set to its maximum, the smaller of 4 and the phase segments, which is 2. The Bosch register formula gives BTR0 = (2 &minus; 1) &times; 64 + (2 &minus; 1) = 0x41 and BTR1 = (2 &minus; 1) &times; 16 + (13 &minus; 1) = 0x1C. BRP = 4 also works (8 tq) but cannot reach better than 75 %.</p>
<div class="ibuc-key"><b>Key insight:</b> pick the smallest prescaler that works. More time quanta per bit let you place the sample point more exactly, and every node on the bus should use nearly the same sample point.</div>
<h3>Choosing between options</h3>
<p>The calculator only keeps settings where the clock divides exactly into the bit rate, so the bit rate error is zero. When no exact setting exists, change the clock, because an oscillator error adds to the tolerance budget. The Bosch paper shows that with Prop_Seg = 1 and both phase segments and SJW at 4, the oscillator tolerance can reach 1.58 %, but only up to 125 kbit/s. The Prop_Seg must still be long enough for twice the bus and transceiver delay, so on long buses check it against your cable length.</p>
<p>For other bus maths see the <a href="'''+B+'''crc-calculator/">CRC calculator</a>, the <a href="'''+B+'''industrial-protocol-comparison/">industrial protocol comparison</a> and the <a href="'''+B+'''rs485-cable-length-calculator/">RS485 cable length calculator</a>.</p>''',
 faq=[('How many time quanta are in a CAN bit?','Between 8 and 25. One is the sync segment; the rest are split between TSEG1 (Prop_Seg plus Phase_Seg1) and TSEG2 (Phase_Seg2).'),
      ('What is the best CAN sample point?','87.5 % is the usual recommendation. ST lists it as recommended for 10 kbit/s to 1 Mbit/s, with 75 to 90 % valid at the highest rates.'),
      ('How do you calculate the CAN time quantum?','Divide the prescaler by the CAN clock: tq = BRP / fsys. With a 16 MHz clock and BRP 2, tq is 125 ns.'),
      ('What is SJW in CAN bit timing?','The synchronization jump width, 1 to 4 tq. It is the most a node may lengthen Phase_Seg1 or shorten Phase_Seg2 to resynchronize, and it may not exceed either phase segment.'),
      ('What are BS1 and BS2 on STM32?','BS1 is Prop_Seg plus Phase_Seg1 (1 to 16 tq) and BS2 is Phase_Seg2 (1 to 8 tq). The register fields hold the value minus 1.')],
 ymal=('can-bus-canopen-industrial','CAN Bus and CANopen: 7 Essential Facts for Engineers'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)};
function hx(v){var s=v.toString(16).toUpperCase();return '0x'+(s.length<2?'0':'')+s}
function r1(x){return Math.round(x*10)/10}
function draw(){var f=+$('cb-f').value*1e6,b=+$('cb-b').value*1e3,sp=+$('cb-s').value,mx=Math.floor(+$('cb-m').value),mi=+$('cb-i').value,rows=[],i,t2;
 if(!(f>0)||!(b>0)||!(sp>0)||!(mx>=1)){$('cb-best').textContent='Enter clock, bit rate and sample point';return}
 for(i=1;i<=mx;i++){var n=f/(i*b),N=Math.round(n);if(Math.abs(n-N)>1e-9*N||N<8||N>25)continue;var bc=null;
  for(t2=mi;t2<=8;t2++){var t1=N-1-t2;if(t1<2||t1>16||t1<t2+1)continue;var s=(1+t1)/N*100,d=Math.abs(s-sp);if(!bc||d<bc.d-1e-9)bc={brp:i,n:N,t1:t1,t2:t2,s:s,d:d}}
  if(bc)rows.push(bc)}
 if(!rows.length){$('cb-best').textContent='No exact setting';$('cb-seg').textContent='Change the clock or bit rate';$('cb-tq').textContent='';$('cb-st').textContent='';$('cb-reg').textContent='';$('cb-bar').innerHTML='';$('cb-spt').textContent='';
  $('cb-steps').innerHTML='<li>Clock / bit rate = '+r1(f/b)+' clock periods per bit</li><li>No prescaler up to '+mx+' divides this into a whole number of 8 to 25 time quanta</li>';$('cb-tab').innerHTML='';return}
 var B=rows[0];rows.forEach(function(r){if(r.d<B.d-1e-9||(Math.abs(r.d-B.d)<1e-9&&r.n>B.n))B=r});
 var p1=Math.max(B.t2,B.t1-8),pr=B.t1-p1,sj=Math.min(4,B.t2,p1),tq=B.brp/f*1e9;
 $('cb-best').textContent='BRP '+B.brp+', '+B.n+' tq, sample point '+r1(B.s)+' %';
 $('cb-seg').textContent='TSEG1 '+B.t1+' (Prop '+pr+' + Phase1 '+p1+'), TSEG2 '+B.t2;
 $('cb-tq').textContent='tq '+r1(tq)+' ns, SJW '+sj+' tq';
 $('cb-st').textContent=(B.brp<=1024?'Prescaler '+B.brp+', BS1 '+B.t1+', BS2 '+B.t2+' (TS1 = '+(B.t1-1)+', TS2 = '+(B.t2-1)+')':'');
 $('cb-reg').textContent=B.brp<=64?'BTR0 '+hx((sj-1)*64+B.brp-1)+', BTR1 '+hx((B.t2-1)*16+B.t1-1):'BRP above 64 does not fit BTR0';
 var seg=[['Sync',1,'#5b6b86'],['Prop',pr,'#1e63b8'],['Ph1',p1,'#2f8f5b'],['Ph2',B.t2,'#c0632b']];
 $('cb-bar').innerHTML=seg.map(function(s){return '<div style="flex:'+s[1]+';background:'+s[2]+'" title="'+s[0]+' '+s[1]+' tq">'+s[0]+' '+s[1]+'</div>'}).join('');
 $('cb-spt').textContent='Sync, Prop, Phase1 (Ph1), Phase2 (Ph2) in tq. Sample point after '+(1+B.t1)+' of '+B.n+' tq (end of Phase1)';
 $('cb-steps').innerHTML=['Clock periods per bit = '+r1(f/1e6)+' MHz / '+r1(b/1e3)+' kbit/s = '+r1(f/b),
  'Prescalers 1 to '+mx+' that give a whole 8 to 25 tq per bit: '+rows.map(function(r){return r.brp+' ('+r.n+' tq)'}).join(', '),
  'For each, TSEG2 from '+mi+' to 8 is tried and TSEG1 = tq per bit minus 1 minus TSEG2, keeping TSEG1 at 2 to 16',
  'Closest to '+sp+' %: BRP '+B.brp+', sample point = (1 + '+B.t1+') / '+B.n+' x 100 = '+r1(B.s)+' %',
  'tq = '+B.brp+' / '+r1(f/1e6)+' MHz = '+r1(tq)+' ns; bit time = '+B.n+' x '+r1(tq)+' ns = '+r1(B.n*tq)+' ns',
  'Prop_Seg is at most 8, so Phase1 = '+p1+' and Prop = '+pr+'; SJW = smaller of 4 and the phase segments = '+sj].map(function(x){return '<li>'+x+'</li>'}).join('');
 $('cb-tab').innerHTML='<thead><tr><th>BRP</th><th>tq per bit</th><th>tq (ns)</th><th>TSEG1</th><th>TSEG2</th><th>Sample point</th></tr></thead><tbody>'+rows.map(function(r){return '<tr'+(r===B?' class="cb-top"':'')+'><td>'+r.brp+'</td><td>'+r.n+'</td><td>'+r1(r.brp/f*1e9)+'</td><td>'+r.t1+'</td><td>'+r.t2+'</td><td>'+r1(r.s)+' %</td></tr>'}).join('')+'</tbody>'}
['cb-f','cb-b','cb-s','cb-m'].forEach(function(k){$(k).addEventListener('input',draw)});$('cb-i').addEventListener('change',draw);
[].forEach.call(document.querySelectorAll('#tl-app .tl-ex button'),function(x){x.addEventListener('click',function(){var v=x.getAttribute('data-v').split(',');$('cb-f').value=v[0];$('cb-b').value=v[1];$('cb-s').value=v[2];draw()})});draw();})();''')
