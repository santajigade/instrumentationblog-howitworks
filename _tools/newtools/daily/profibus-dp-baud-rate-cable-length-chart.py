from tools_logic import CSS
import json
# Sources opened 2026-12-28:
# PI PROFIBUS DP course slides (NTNU copy): segment length per baud rate 9.6 to 12000 kbit/s incl. 45.45, 3000, 6000; 32 devices per segment;
#   126 devices per network; repeater limits (Siemens 9, some others 3); above 500 kbit/s safer to use a repeater than stubs.
# ABB AC500 help "PROFIBUS connection": same lengths, cable data 135 to 165 ohm, < 30 pF/m, >= 0.64 mm, >= 0.34 mm2, loop <= 110 ohm/km,
#   sum of subscribers and repeaters in one segment max 32, up to 126 subscribers, branch lines up to 1500 kbit/s, avoid above 500 kbit/s.
# Beckhoff BC3150 PROFIBUS cabling: same lengths, stubs under 6.6 m up to 1500 kbaud, none at 12 Mbaud, repeater counts as a device,
#   at least 3 and up to 10 repeaters depending on maker, up to 10 km with repeaters.
BAUD=[('9.6',1200),('19.2',1200),('45.45',1200),('93.75',1200),('187.5',1000),('500',400),('1500',200),('3000',100),('6000',100),('12000',100)]
def bt(b):
    us=1000.0/float(b)
    return ('%.1f'%us) if us>=10 else ('%.3f'%us)
ROWS=''.join(f'<tr data-b="{b}"><td>{b} kbit/s</td><td>{m} m</td><td>{bt(b)} &micro;s</td><td>{"Short stubs allowed" if float(b)<=500 else ("Stubs under 6.6 m, avoid" if b=="1500" else "No stubs")}</td></tr>' for b,m in BAUD)
OPTS=''.join(f'<option value="{b}"{" selected" if b=="1500" else ""}>{b} kbit/s</option>' for b,m in BAUD)
DATA=json.dumps({b:m for b,m in BAUD})
B='https://www.instrumentationblog.in/tools/'
T=dict(sec='communication-protocols',slug='profibus-dp-baud-rate-cable-length-chart',short='Segment length per baud rate, repeaters and stubs',
 title='PROFIBUS DP Baud Rate and Cable Length Chart with Calculator',
 desc='Free PROFIBUS DP baud rate and cable length chart: max segment length for Type A cable at every baud rate, plus repeaters, stubs and station count.',
 h1='PROFIBUS DP Baud Rate and Cable Length Chart',
 intro='Pick the PROFIBUS DP baud rate, enter the total cable route length and the number of stations. The tool gives the maximum segment length for Type A cable, how many segments and repeaters the line needs, the bit time and the stub rule, and highlights the row in the chart.',
 pills=['9.6 kbit/s to 12 Mbit/s','Type A cable limits','Repeater count','Stub rules'],
 test="document.getElementById('pbl-max').textContent==='200 m' && document.getElementById('pbl-seg').textContent==='3' && document.getElementById('pbl-rep').textContent==='2' && document.getElementById('pbl-bt').textContent==='0.667 µs' && document.querySelector('#pbl-tab tr.pbl-cur td').textContent==='1500 kbit/s'",
 css=CSS+'''
.ibuc .pbl-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:12px}
.ibuc .pbl-g input,.ibuc .pbl-g select{width:100%}
.ibuc .pbl-pre{flex-wrap:wrap;margin-top:10px}
.ibuc #pbl-tab tr.pbl-cur td{background:#fff4e0;font-weight:700}
.ibuc .pbl-bad{color:#8a1c1c}''',
 tool='''<div class="pbl-g">
<div class="ibuc-field"><label for="pbl-r">Baud rate</label><select id="pbl-r">'''+OPTS+'''</select></div>
<div class="ibuc-field"><label for="pbl-l">Total cable route length, m</label><input id="pbl-l" type="number" value="450" min="0" step="any"></div>
<div class="ibuc-field"><label for="pbl-n">Number of stations (master and slaves)</label><input id="pbl-n" type="number" value="40" min="1" step="1"></div>
</div>
<div class="tl-row pbl-pre"><span class="tl-small">Examples:</span><button type="button" class="tl-btn" data-v="1500,450,40">1.5 Mbit/s, 450 m</button><button type="button" class="tl-btn" data-v="12000,80,20">12 Mbit/s, 80 m</button><button type="button" class="tl-btn" data-v="187.5,2500,60">187.5 kbit/s, 2.5 km</button><button type="button" class="tl-btn" data-v="45.45,900,20">45.45 kbit/s, PA coupler</button></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Max segment length (Type A)</span><b id="pbl-max"></b></div><div class="ibuc-o main"><span>Segments needed</span><b id="pbl-seg"></b></div><div class="ibuc-o main"><span>Repeaters needed</span><b id="pbl-rep"></b></div><div class="ibuc-o"><span>Bit time</span><b id="pbl-bt"></b></div><div class="ibuc-o"><span>Stubs (drop lines)</span><b id="pbl-stub"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="pbl-steps"></ol></div>
<h3 style="margin-top:18px">PROFIBUS DP segment length vs baud rate (Type A cable)</h3>
<div class="ibuc-tw"><table class="ibuc-t" id="pbl-tab"><thead><tr><th>Baud rate</th><th>Max segment length</th><th>Bit time</th><th>Stubs</th></tr></thead><tbody>'''+ROWS+'''</tbody></table></div>''',
 how='''<h2>How PROFIBUS DP Cable Length Depends on Baud Rate</h2>
<p>PROFIBUS DP (IEC 61158 and IEC 61784) uses RS 485 over a shielded twisted pair. The faster the bus, the shorter each bit is, and the less cable the signal can travel before reflections and cable capacitance distort it. That is why the allowed segment length drops from 1200 m at the slow rates to 100 m at 3 Mbit/s and above.</p>
<p>A segment is one stretch of cable between two active terminators. The table applies to Type A cable, which ABB specifies as: characteristic impedance 135 to 165 &Omega;, capacitance under 30 pF/m, core diameter at least 0.64 mm (0.34 mm&sup2;) and loop resistance at most 110 &Omega;/km. The same lengths are given by the PI PROFIBUS course, ABB and Beckhoff.</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Baud rate</th><th>Max segment length</th></tr></thead><tbody>
<tr><td>9.6, 19.2, 45.45, 93.75 kbit/s</td><td>1200 m</td></tr>
<tr><td>187.5 kbit/s</td><td>1000 m</td></tr>
<tr><td>500 kbit/s</td><td>400 m</td></tr>
<tr><td>1500 kbit/s</td><td>200 m</td></tr>
<tr><td>3000, 6000, 12000 kbit/s</td><td>100 m</td></tr>
</tbody></table></div>
<h3>Segments, repeaters and stations</h3>
<p>One segment carries at most 32 devices, and a repeater counts as a device in each segment it joins. A whole network has at most 126 stations. A longer route is split into segments joined by repeaters. How many repeaters you may put in a row depends on the maker: some allow 3, Siemens repeaters allow 9, and some have practically no limit, so check the repeater data sheet.</p>
<div class="ibuc-fbox">Segments for length = round up (route length &divide; max segment length)<br>Segments for stations = round up ((stations &minus; 2) &divide; 30)<br>Repeaters = segments &minus; 1 &nbsp;&nbsp; Bit time = 1 &divide; baud rate</div>
<p>The station formula comes from the 32 device limit: with s segments in a line and s &minus; 1 repeaters, the free places are 32s &minus; 2(s &minus; 1) = 30s + 2.</p>
<h3>Worked example</h3>
<p>A line at 1500 kbit/s runs 450 m and has 40 stations. The limit at 1500 kbit/s is 200 m, so 450 &divide; 200 = 2.25 rounds up to 3 segments. For stations, (40 &minus; 2) &divide; 30 = 1.27 rounds up to 2 segments. The larger value wins: 3 segments and 2 repeaters. The bit time is 1 &divide; 1.5 Mbit/s = 0.667 &micro;s. This is the default in the tool above.</p>
<div class="ibuc-key"><b>Key insight:</b> avoid stubs (spur lines) on DP. Beckhoff allows stubs under 6.6 m up to 1500 kbit/s and none at 12 Mbit/s, and ABB advises avoiding them above 500 kbit/s. Use connectors with an incoming and outgoing cable so every station sits on the trunk.</div>
<p>Note that a DP segment feeding a PROFIBUS PA segment coupler is often limited to 45.45 kbit/s by the coupler. For the red and green core colours, connector pins and terminator values see the <a href="'''+B+'''wire-color-codes/profibus-cable-color-code/">PROFIBUS cable color code</a>. For serial link timing see the <a href="'''+B+'''communication-protocols/uart-baud-rate-error-calculator/">UART baud rate error calculator</a> and the <a href="'''+B+'''communication-protocols/can-bus-bit-timing-calculator/">CAN bus bit timing calculator</a>.</p>''',
 faq=[('What is the maximum PROFIBUS DP cable length at 1.5 Mbit/s?','200 m per segment with Type A cable. With repeaters you can join several 200 m segments.'),
      ('What is the maximum PROFIBUS DP cable length at 12 Mbit/s?','100 m per segment with Type A cable. The same 100 m limit applies at 3 and 6 Mbit/s.'),
      ('How many devices can be on one PROFIBUS DP segment?','32, counting repeaters. A whole PROFIBUS network can have up to 126 stations.'),
      ('How many repeaters can be used in PROFIBUS DP?','It depends on the repeater maker. Some allow 3 in a row and Siemens repeaters allow 9, so check the data sheet.'),
      ('Can I use stub lines on PROFIBUS DP?','Only short ones at low speed. Beckhoff gives under 6.6 m up to 1500 kbit/s and none at 12 Mbit/s, and ABB advises avoiding stubs above 500 kbit/s.')],
 ymal=('profibus-communication-working','Profibus communication working'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},M='''+DATA+r''';
function f(x){return (Math.round(x*100)/100).toString()}
function draw(){var r=$('pbl-r').value,m=M[r],L=parseFloat($('pbl-l').value),N=parseInt($('pbl-n').value,10),b=parseFloat(r),st=[];
 var us=1000/b;$('pbl-max').textContent=m+' m';$('pbl-bt').textContent=(us>=10?us.toFixed(1):us.toFixed(3))+' µs';
 $('pbl-stub').textContent=b<=500?'Short stubs allowed':(b<=1500?'Under 6.6 m, best avoided':'Not allowed');
 st.push('Type A cable limit at '+r+' kbit/s: '+m+' m per segment');
 if(isNaN(L)||L<0||isNaN(N)||N<1){$('pbl-seg').textContent='?';$('pbl-rep').textContent='?';st.push('Enter a length and the number of stations')}
 else{var sL=Math.max(1,Math.ceil(L/m)),sN=Math.max(1,Math.ceil((N-2)/30)),s=Math.max(sL,sN);
  st.push('Length: '+f(L)+' ÷ '+m+' = '+f(L/m)+', round up to '+sL+' segment'+(sL>1?'s':''));
  st.push('Stations: ('+N+' − 2) ÷ 30 = '+f(Math.max(0,(N-2)/30))+', round up to '+sN+' segment'+(sN>1?'s':'')+' (32 devices per segment, repeaters included)');
  st.push('Use the larger: '+s+' segment'+(s>1?'s':'')+', so '+(s-1)+' repeater'+(s-1===1?'':'s'));
  $('pbl-seg').textContent=String(s);$('pbl-rep').textContent=String(s-1);$('pbl-rep').className=s-1>3?'pbl-bad':'';
  if(s-1>3)st.push('More than 3 repeaters in a row: check the repeater maker limit (Siemens 9, some others 3)');
  if(N>126){st.push('Over 126 stations: one PROFIBUS network cannot hold this, split it into two networks');$('pbl-seg').className='pbl-bad'}else $('pbl-seg').className=''}
 st.push('Bit time = 1 ÷ '+r+' kbit/s = '+$('pbl-bt').textContent);
 Array.prototype.forEach.call($('pbl-tab').querySelectorAll('tbody tr'),function(tr){tr.className=tr.getAttribute('data-b')===r?'pbl-cur':''});
 $('pbl-steps').innerHTML=st.map(function(x){return '<li>'+x+'</li>'}).join('')}
['pbl-r','pbl-l','pbl-n'].forEach(function(i){$(i).addEventListener('input',draw);$(i).addEventListener('change',draw)});
Array.prototype.forEach.call(document.querySelectorAll('.pbl-pre .tl-btn'),function(e){e.addEventListener('click',function(){var v=e.getAttribute('data-v').split(',');$('pbl-r').value=v[0];$('pbl-l').value=v[1];$('pbl-n').value=v[2];draw()})});
draw();})();''')
