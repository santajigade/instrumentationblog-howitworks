from tools_logic import CSS
T=dict(sec='digital-logic',slug='counter-designer',short='Ring, Johnson and Mod N, Timing diagram',
 title='Counter Designer: Ring, Johnson and Mod N Counter Sequences',
 desc='Free counter designer: pick a ring, Johnson or mod N counter and get the flip flop count, state sequence, unused states, reset gate and timing diagram.',
 h1='Counter Designer (Ring, Johnson, Mod N)',
 intro='Choose the counter type and size. The tool gives the number of flip flops, the number of states, the unused states, the reset or decode condition, the full state sequence and a timing diagram at once.',
 pills=['Ring counter','Johnson counter','Mod N binary counter','Timing diagram'],
 test="document.getElementById('cd-ff').textContent.trim()==='4' && document.getElementById('cd-mod').textContent.trim()==='8' && document.getElementById('cd-un').textContent.trim()==='8' && document.querySelectorAll('#cd-tab tbody tr').length===8 && document.querySelectorAll('#cd-tab tbody tr')[3].textContent.indexOf('1110')>=0",
 css=CSS+'''
.ibuc .cd-svgw{overflow-x:auto;margin:10px 0 14px;border:1px solid var(--b);border-radius:12px;background:#fff;padding:8px}
.ibuc .cd-svgw svg{display:block;min-width:520px;width:100%;height:auto}
.ibuc .cd-tt td{font-family:Consolas,Menlo,monospace}
.ibuc .cd-tt tr.cd-rs td{background:#fff4e0}''',
 tool='''<div class="tl-row"><label for="cd-type" style="font-weight:700">Counter type</label><select id="cd-type" style="width:auto"><option value="ring">Ring counter</option><option value="john" selected>Johnson (twisted ring) counter</option><option value="mod">Mod N binary counter</option></select>
<label for="cd-n" id="cd-nl" style="font-weight:700">Flip flops</label><input type="number" id="cd-n" value="4" min="2" max="8" step="1" style="width:90px">
<label for="cd-f" style="font-weight:700">Clock (Hz)</label><input type="number" id="cd-f" value="1000" min="0" step="any" style="width:120px"></div>
<div class="tl-ex">Examples: <button type="button" data-t="john" data-n="4">Johnson 4 bit</button><button type="button" data-t="ring" data-n="4">Ring 4 bit</button><button type="button" data-t="mod" data-n="10">Mod 10 decade</button><button type="button" data-t="mod" data-n="6">Mod 6</button><button type="button" data-t="john" data-n="5">Johnson 5 bit</button></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>States (modulus)</span><b id="cd-mod"></b></div><div class="ibuc-o"><span>Flip flops needed</span><b id="cd-ff"></b></div><div class="ibuc-o"><span>Unused states</span><b id="cd-un"></b></div><div class="ibuc-o"><span>Output frequency</span><b id="cd-fo"></b></div><div class="ibuc-o"><span>Feedback or reset</span><b id="cd-fb" style="font-size:15px"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="cd-steps"></ol></div>
<p class="tl-small">Timing diagram (one full cycle plus one clock)</p>
<div class="cd-svgw"><svg id="cd-svg" role="img" aria-label="Counter timing diagram"></svg></div>
<div class="ibuc-tw"><table class="ibuc-t tl-tt cd-tt" id="cd-tab"></table></div>''',
 how='''<h2>How Ring, Johnson and Mod N Counters Work</h2>
<p>A counter is a chain of flip flops that steps through a fixed list of states, one state per clock pulse. The number of different states before the list repeats is the modulus. The three most common designs differ in how the flip flops are connected and in how many states they give for the same number of flip flops.</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Counter</th><th>Connection</th><th>States with n flip flops</th><th>Unused states</th></tr></thead><tbody>
<tr><td>Ring</td><td>Shift register, Q of the last flip flop back to D of the first</td><td>n</td><td>2<sup>n</sup> minus n</td></tr>
<tr><td>Johnson (twisted ring)</td><td>Shift register, inverted output of the last flip flop back to the first</td><td>2n</td><td>2<sup>n</sup> minus 2n</td></tr>
<tr><td>Mod N binary</td><td>Binary counter cleared to 0000 when the count reaches N</td><td>N (needs 2<sup>n</sup> at least N)</td><td>2<sup>n</sup> minus N</td></tr>
</tbody></table></div>
<p>A straight ring counter circulates a single 1 (one hot code): 1000, 0100, 0010, 0001. A Johnson counter feeds back the complement of the last output, so a stream of ones fills the register and then a stream of zeros follows: 0000, 1000, 1100, 1110, 1111, 0111, 0011, 0001. Only one bit changes between neighbouring Johnson states, and each state can be decoded with one gate. These sequences match the tables in the ring counter references and the IIT counter notes used to check this tool.</p>
<div class="ibuc-fbox">Ring: modulus = n &nbsp; Johnson: modulus = 2n &nbsp; Mod N: flip flops n = smallest n with 2<sup>n</sup> &ge; N<br>Unused states = 2<sup>n</sup> minus modulus &nbsp; Output frequency of each stage = clock &divide; modulus</div>
<h3>Mod N counter reset gate</h3>
<p>A binary ripple counter with n flip flops counts 0 to 2<sup>n</sup> minus 1. To stop at N states, a NAND gate watches the outputs that are 1 in the binary value of N and pulls the CLR input of every flip flop low when they are all 1. For a mod 10 (decade) counter, 10 = 1010, so Q3 and Q1 feed the NAND gate. The counter shows 1010 for a very short time after the tenth pulse and is then cleared to 0000, which is why ripple counters can show short decoding glitches.</p>
<h3>Worked example</h3>
<p>A 4 bit Johnson counter has n = 4 flip flops, so it has 2 &times; 4 = 8 states. Four flip flops can hold 2<sup>4</sup> = 16 codes, so 16 minus 8 = 8 codes are unused. The fourth state is 1110. With a 1000 Hz clock every output is a square wave of 1000 &divide; 8 = 125 Hz. The tool opens with this example.</p>
<div class="ibuc-key"><b>Key insight:</b> ring and Johnson counters do not leave their sequence by themselves, but noise can drop them into an unused state where they stay. Add a power on preset (load 1000 into a ring counter or clear a Johnson counter to 0000) or self correcting feedback.</div>
<p>To design the decode or reset logic, write it out with the <a href="https://www.instrumentationblog.in/tools/digital-logic/truth-table-generator/">truth table generator</a>, simplify it with the <a href="https://www.instrumentationblog.in/tools/digital-logic/karnaugh-map-solver/">K map solver</a>, and check the gates in the <a href="https://www.instrumentationblog.in/tools/digital-logic/logic-gates-truth-table/">logic gates truth table</a>. A decade counter output usually drives a <a href="https://www.instrumentationblog.in/tools/digital-logic/seven-segment-display-decoder/">7 segment decoder</a>.</p>''',
 faq=[('How many states does a Johnson counter have?','A Johnson counter with n flip flops has 2n states, so a 4 bit Johnson counter counts 8 states.'),
      ('How many states does a ring counter have?','A straight ring counter with n flip flops has n states. A 4 bit ring counter has 4 states, each with a single 1.'),
      ('How many flip flops are needed for a mod 10 counter?','Four, because 2 to the power 3 is 8, which is less than 10, while 2 to the power 4 is 16, which is enough.'),
      ('Which outputs reset a mod 10 ripple counter?','Q3 and Q1, since 10 is 1010 in binary. They feed a NAND gate whose output drives the CLR input of all flip flops.'),
      ('What is the difference between a ring counter and a Johnson counter?','A ring counter feeds the true output of the last flip flop back to the first, while a Johnson counter feeds back the inverted output, which doubles the number of states.')],
 ymal=('johnson-counter-working-truth-table','Johnson Counter Working, Truth Table and Calculator'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)};
function pad(s,n){while(s.length<n)s='0'+s;return s}
function fmt(x){if(!isFinite(x))return '';var r=Math.round(x*1000)/1000;return String(r)}
function seq(t,n){var s=[],i,j,b;if(t==='ring'){for(i=0;i<n;i++){b='';for(j=0;j<n;j++)b+=(j===i?'1':'0');s.push(b)}}
 else if(t==='john'){for(i=0;i<2*n;i++){b='';for(j=0;j<n;j++)b+=(i<=n?(j<i?'1':'0'):(j<i-n?'0':'1'));s.push(b)}}
 else{var w=1;while(Math.pow(2,w)<n)w++;for(i=0;i<n;i++)s.push(pad(i.toString(2),w))}return s}
function draw(){var t=$('cd-type').value,n=Math.round(+$('cd-n').value),f=+$('cd-f').value,st=[];
 if(t==='mod'){$('cd-nl').textContent='Modulus N';$('cd-n').min=2;$('cd-n').max=64;if(!(n>=2))n=2;if(n>64)n=64}else{$('cd-nl').textContent='Flip flops';$('cd-n').min=2;$('cd-n').max=8;if(!(n>=2))n=2;if(n>8)n=8}
 var s=seq(t,n),m=s.length,ff=s[0].length,un=Math.pow(2,ff)-m,hdr=[],i,fb;
 for(i=0;i<ff;i++)hdr.push(t==='mod'?'Q'+(ff-1-i):'Q'+i);
 if(t==='ring'){fb='Q'+(ff-1)+' to D of Q0';st.push('Ring counter with n = '+ff+' flip flops');st.push('Modulus = n = '+m);st.push('Start state '+s[0]+' (preset), the single 1 shifts one place per clock')}
 else if(t==='john'){fb='NOT Q'+(ff-1)+' to D of Q0';st.push('Johnson counter with n = '+ff+' flip flops');st.push('Modulus = 2 × n = 2 × '+ff+' = '+m);st.push('Start state '+s[0]+', ones fill from Q0, then zeros follow')}
 else{var nb=m.toString(2),hi=[];for(i=0;i<nb.length;i++)if(nb.charAt(i)==='1')hi.push('Q'+(nb.length-1-i));
  st.push('Mod N counter with N = '+m);st.push('2^'+(ff-1)+' = '+Math.pow(2,ff-1)+(Math.pow(2,ff-1)<m?' is less than ':' is not less than ')+m+', 2^'+ff+' = '+Math.pow(2,ff)+' is enough, so '+ff+' flip flops');
  if(m===Math.pow(2,ff)){fb='None, natural binary rollover';st.push(m+' is a power of 2, so no reset gate is needed')}
  else{fb='NAND of '+hi.join(', ')+' to all CLR';st.push(m+' in binary is '+pad(nb,ff)+', the 1 bits are '+hi.join(', '));st.push('A NAND gate on '+hi.join(', ')+' clears all flip flops when the count reaches '+pad(nb,ff)+' (shown only for a moment)')}}
 st.push('Unused states = 2^'+ff+' minus '+m+' = '+Math.pow(2,ff)+' minus '+m+' = '+un);
 if(f>0)st.push('Each output repeats every '+m+' clocks: '+fmt(f)+' Hz ÷ '+m+' = '+fmt(f/m)+' Hz');
 $('cd-mod').textContent=m;$('cd-ff').textContent=ff;$('cd-un').textContent=un;$('cd-fo').textContent=f>0?fmt(f/m)+' Hz':'enter a clock';$('cd-fb').textContent=fb;
 $('cd-steps').innerHTML=st.map(function(x){return '<li>'+x+'</li>'}).join('');
 var h='<thead><tr><th>Clock</th>'+hdr.map(function(x){return '<th>'+x+'</th>'}).join('')+'<th>State</th>'+(t==='mod'?'<th>Decimal</th>':'')+'</tr></thead><tbody>';
 for(i=0;i<m;i++)h+='<tr><td>'+i+'</td>'+s[i].split('').map(function(x){return '<td>'+x+'</td>'}).join('')+'<td><b>'+s[i]+'</b></td>'+(t==='mod'?'<td>'+i+'</td>':'')+'</tr>';
 $('cd-tab').innerHTML=h+'</tbody>';
 var cyc=Math.min(m+1,33),cw=Math.max(14,Math.min(40,520/cyc)),L=44,rh=30,W=L+cyc*cw+10,H=(ff+1)*rh+10,g='',y,k,x,v,pv;
 g+='<text x="4" y="'+(rh-10)+'" font-size="12" font-family="Consolas,monospace" fill="#13275e">CLK</text>';
 var p='M'+L+' '+(rh-6);for(k=0;k<cyc;k++){x=L+k*cw;p+=' L'+x+' '+(rh-6)+' L'+x+' '+(rh-22)+' L'+(x+cw/2)+' '+(rh-22)+' L'+(x+cw/2)+' '+(rh-6)}p+=' L'+(L+cyc*cw)+' '+(rh-6);
 g+='<path d="'+p+'" fill="none" stroke="#1e63b8" stroke-width="2"/>';
 for(var b=0;b<ff;b++){y=(b+2)*rh;g+='<text x="4" y="'+(y-10)+'" font-size="12" font-family="Consolas,monospace" fill="#13275e">'+hdr[b]+'</text>';
  p='';pv=null;for(k=0;k<cyc;k++){v=+s[k%m].charAt(b);x=L+k*cw;var yy=v?y-22:y-6;if(pv===null)p='M'+x+' '+yy;else p+=' L'+x+' '+yy;p+=' L'+(x+cw)+' '+yy;pv=v}
  g+='<path d="'+p+'" fill="none" stroke="#1d7a46" stroke-width="2"/>'}
 for(k=0;k<=cyc;k++){x=L+k*cw;g+='<line x1="'+x+'" y1="'+(rh-24)+'" x2="'+x+'" y2="'+(H-4)+'" stroke="#d6deea" stroke-width="1"/>'}
 $('cd-svg').setAttribute('viewBox','0 0 '+W+' '+H);$('cd-svg').innerHTML=g}
['cd-type','cd-n','cd-f'].forEach(function(i){$(i).addEventListener('input',draw);$(i).addEventListener('change',draw)});
Array.prototype.forEach.call(document.querySelectorAll('.tl-ex button[data-t]'),function(b){b.addEventListener('click',function(){$('cd-type').value=b.getAttribute('data-t');$('cd-n').value=b.getAttribute('data-n');draw()})});
draw();})();''')
