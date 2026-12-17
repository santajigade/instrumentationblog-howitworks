from tools_logic import CSS
# Sources opened 2026-12-17: Wikibooks "Digital Circuits/Flip-Flops" (characteristic and excitation tables),
# Wikipedia "Excitation table", JMU CS 228 "Sequential Circuits" notes, NISER "Study of Various Flip-Flop Circuits".
# Characteristic equations derived from those tables and checked in Python for every row.
B='https://www.instrumentationblog.in/tools/digital-logic/'
T=dict(sec='digital-logic',slug='flip-flop-truth-tables',short='SR, JK, D and T with excitation tables',
 title='Flip Flop Truth Tables: SR, JK, D and T With Excitation Tables',
 desc='Free flip flop truth tables tool: pick SR, JK, D or T, set the inputs and clock it to see Q next, the characteristic table, excitation table and equation.',
 h1='Flip Flop Truth Tables and Simulator (SR, JK, D, T)',
 intro='Pick a flip flop, set its inputs and the present state Q, then press Clock to apply one rising edge. The next state, the action (hold, set, reset or toggle), the characteristic table, the excitation table and the characteristic equation all update at once.',
 pills=['SR, JK, D and T','Clocked simulator','Characteristic table','Excitation table'],
 test="document.getElementById('ff-next').textContent==='1' && document.getElementById('ff-act').textContent==='Toggle' && document.querySelectorAll('#ff-ct tbody tr').length===8 && document.querySelector('#ff-ct tr.cur')!==null",
 css=CSS+'''
.ibuc .ff-ty{display:flex;gap:8px;flex-wrap:wrap;margin:6px 0 12px}
.ibuc .ff-ty button,.ibuc .ff-in button{min-width:70px;border:2px solid #9fb2d6;border-radius:12px;background:#fff;padding:8px 10px;font:700 15px Consolas,Menlo,monospace;cursor:pointer;color:#13275e}
.ibuc .ff-ty button.on,.ibuc .ff-in button.on{background:#1e63b8;border-color:#1e63b8;color:#fff}
.ibuc .ff-in{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin:6px 0 12px}
.ibuc .ff-in .ff-clk{background:#a8620a;border-color:#a8620a;color:#fff}
.ibuc .ff-in .ff-rst{min-width:auto}
.ibuc .ff-hist{font:14px Consolas,Menlo,monospace;color:var(--m);margin:4px 0 10px;word-break:break-word}
.ibuc .ff-two{display:grid;grid-template-columns:1fr 1fr;gap:14px}
@media(max-width:640px){.ibuc .ff-two{grid-template-columns:1fr}}
.ibuc .ff-tt tr.cur td{background:#fff4e0;font-weight:700}
.ibuc .ff-tt tr.bad td{color:#b02a52}''',
 tool='''<p class="tl-small" style="margin:0">Flip flop type</p>
<div class="ff-ty" id="ff-ty"><button type="button" data-t="SR">SR</button><button type="button" data-t="JK" class="on">JK</button><button type="button" data-t="D">D</button><button type="button" data-t="T">T</button></div>
<p class="tl-small" style="margin:0">Click an input or Q to switch it between 0 and 1, then press Clock.</p>
<div class="ff-in" id="ff-in"></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Q next (after the clock edge)</span><b id="ff-next"></b></div><div class="ibuc-o main"><span>Action</span><b id="ff-act"></b></div><div class="ibuc-o"><span>Characteristic equation</span><b class="tl-res" id="ff-eq"></b></div></div>
<div class="ff-hist" id="ff-hist"></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="ff-steps"></ol></div>
<div class="ff-two"><div><h3 style="margin:14px 0 6px">Characteristic table</h3><div class="ibuc-tw"><table class="ibuc-t tl-tt ff-tt" id="ff-ct"></table></div></div>
<div><h3 style="margin:14px 0 6px">Excitation table</h3><div class="ibuc-tw"><table class="ibuc-t tl-tt ff-tt" id="ff-et"></table></div></div></div>
<p class="tl-small">X means don't care. In the SR table S = R = 1 is not allowed, so its rows are shown in red.</p>''',
 how='''<h2>How Flip Flop Truth Tables Work</h2>
<p>A flip flop is a 1 bit memory. Its output Q changes only at the clock edge, and the new value depends on the inputs and on the present state Q. That is why a flip flop truth table, called the characteristic table, always has Q as an input column and Q next (also written Q(t+1) or Q+) as the output.</p>
<p>The reverse table is the excitation table. It starts from the change you want (Q to Q next) and tells you which inputs make it happen. You use it when you design counters and state machines.</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Type</th><th>Inputs</th><th>Hold</th><th>Reset</th><th>Set</th><th>Other</th></tr></thead><tbody>
<tr><td>SR</td><td>S, R</td><td>S = 0, R = 0</td><td>S = 0, R = 1</td><td>S = 1, R = 0</td><td>S = 1, R = 1 not allowed</td></tr>
<tr><td>JK</td><td>J, K</td><td>J = 0, K = 0</td><td>J = 0, K = 1</td><td>J = 1, K = 0</td><td>J = 1, K = 1 toggle</td></tr>
<tr><td>D</td><td>D</td><td>no clock edge</td><td>D = 0</td><td>D = 1</td><td>Q follows D</td></tr>
<tr><td>T</td><td>T</td><td>T = 0</td><td>none</td><td>none</td><td>T = 1 toggle</td></tr>
</tbody></table></div>
<h3>Characteristic equations</h3>
<p>Each table can be written as one Boolean equation. These follow directly from the tables and the tool checks them on every row.</p>
<div class="ibuc-fbox">SR: Q+ = S + R'Q, with S · R = 0<br>JK: Q+ = JQ' + K'Q<br>D: Q+ = D<br>T: Q+ = T ⊕ Q = TQ' + T'Q</div>
<h3>Worked example</h3>
<p>A JK flip flop starts with Q = 0 and both inputs high, J = 1 and K = 1. The equation gives Q+ = (1)(1) + (0)(0) = 1, so the first clock edge sets Q to 1. On the next edge Q+ = (1)(0) + (0)(1) = 0, so it goes back to 0. With J = K = 1 the output toggles on every clock edge, which divides the clock frequency by 2. This is the default state of the tool: press Clock and watch the history line.</p>
<h3>Using the excitation table</h3>
<p>Suppose a counter bit must go from 0 to 1. The JK excitation table says J = 1 and K = X. The don't care makes the next state logic smaller, which is why JK flip flops give the simplest counter equations. For a D flip flop the input is just the wanted next state, and for a T flip flop T = 1 whenever the bit must change.</p>
<div class="ibuc-key"><b>Key insight:</b> a T flip flop is a JK flip flop with J and K tied together, and a D flip flop is an SR flip flop with R fed from an inverter on S. Both tricks remove the forbidden S = R = 1 input.</div>
<p>In PLC programs the same memory behaviour comes from SET and RESET coils and from toggle logic. To design a counter from these tables use the <a href="'''+B+'''counter-designer/">counter designer</a>, and to simplify the next state logic use the <a href="'''+B+'''karnaugh-map-solver/">K map solver</a>. The basic gates are in the <a href="'''+B+'''logic-gates-truth-table/">logic gates truth table</a>.</p>
<p>Tables in this tool match the Wikibooks Digital Circuits chapter on flip flops, the Wikipedia excitation table article and university laboratory notes on flip flop circuits.</p>''',
 faq=[('What is the difference between a characteristic table and an excitation table?','A characteristic table gives the next state Q+ for each input and present state. An excitation table works backwards: for each wanted change from Q to Q+ it gives the inputs needed.'),
      ('Why is S = R = 1 not allowed in an SR flip flop?','Both set and reset are asked for at once, so the next state is undefined and the latch can go metastable when the inputs return to 0. Design logic must keep S · R = 0.'),
      ('What happens when J = K = 1 in a JK flip flop?','The output toggles on each clock edge: 0 becomes 1 and 1 becomes 0. This is how a JK flip flop divides a clock by 2.'),
      ('What is the characteristic equation of a T flip flop?','Q+ = T ⊕ Q. When T = 0 the state holds and when T = 1 it toggles.'),
      ('How do you make a T flip flop from a JK flip flop?','Tie J and K together and use the joined input as T. T = 0 gives hold and T = 1 gives toggle.')],
 ymal=('flip-flop-types-sr-jk-d-t','Flip flop types: SR, JK, D and T'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},ty='JK',Q=0,hist=[];
var IN={SR:['S','R'],JK:['J','K'],D:['D'],T:['T']},v={S:0,R:0,J:1,K:1,D:1,T:1};
var EQ={SR:"Q+ = S + R'Q (S · R = 0)",JK:"Q+ = JQ' + K'Q",D:'Q+ = D',T:'Q+ = T ⊕ Q'};
function nx(t,a,q){if(t==='SR'){if(a[0]&&a[1])return null;return a[0]?1:(a[1]?0:q)}
 if(t==='JK'){return (a[0]&&!q)||(!a[1]&&q)?1:0}if(t==='D')return a[0];return a[0]^q}
function act(t,a,q){var n=nx(t,a,q);if(n===null)return 'Not allowed';
 if(t==='D')return n?'Set':'Reset';if(t==='T')return a[0]?'Toggle':'Hold';
 if(t==='JK'&&a[0]&&a[1])return 'Toggle';if(!a[0]&&!a[1])return 'Hold';return a[0]?'Set':'Reset'}
function cur(){return IN[ty].map(function(k){return v[k]})}
function btn(lbl,on,da){return '<button type="button" '+da+' class="'+(on?'on':'')+'">'+lbl+'</button>'}
function draw(){var ks=IN[ty],a=cur(),n=nx(ty,a,Q),ac=act(ty,a,Q);
 Array.prototype.forEach.call($('ff-ty').querySelectorAll('button'),function(b){b.className=b.getAttribute('data-t')===ty?'on':''});
 $('ff-in').innerHTML=ks.map(function(k){return btn(k+' = '+v[k],v[k],'data-k="'+k+'"')}).join('')+btn('Q = '+Q,Q,'data-q="1"')+'<button type="button" class="ff-clk" id="ff-clk">Clock &#8593;</button><button type="button" class="ff-rst tl-btn" id="ff-clr">Clear history</button>';
 Array.prototype.forEach.call($('ff-in').querySelectorAll('button[data-k]'),function(b){b.addEventListener('click',function(){var k=b.getAttribute('data-k');v[k]=v[k]?0:1;draw()})});
 $('ff-in').querySelector('button[data-q]').addEventListener('click',function(){Q=Q?0:1;draw()});
 $('ff-clk').addEventListener('click',function(){var m=nx(ty,cur(),Q);if(m===null)return;hist.push(Q+' to '+m);Q=m;draw()});
 $('ff-clr').addEventListener('click',function(){hist=[];draw()});
 $('ff-next').textContent=n===null?'undefined':String(n);$('ff-act').textContent=ac;$('ff-eq').textContent=EQ[ty];
 $('ff-hist').textContent=hist.length?'Clock history (Q before to Q after): '+hist.join(', '):'Press Clock to apply a rising edge. Each edge is listed here.';
 var st=['Type '+ty+', inputs '+ks.map(function(k){return k+' = '+v[k]}).join(', ')+', present state Q = '+Q];
 if(ty==='SR'){st.push(a[0]&&a[1]?'S = R = 1 asks for set and reset together, which is not allowed (S · R must be 0)':"Q+ = S + R'Q = "+a[0]+' + '+(1-a[1])+' · '+Q+' = '+n)}
 if(ty==='JK')st.push("Q+ = JQ' + K'Q = "+a[0]+' · '+(1-Q)+' + '+(1-a[1])+' · '+Q+' = '+n);
 if(ty==='D')st.push('Q+ = D = '+n+', the output copies D at the clock edge');
 if(ty==='T')st.push('Q+ = T ⊕ Q = '+a[0]+' ⊕ '+Q+' = '+n);
 if(n!==null)st.push('Action: '+ac+', so after the edge Q = '+n+" and Q' = "+(1-n));
 $('ff-steps').innerHTML=st.map(function(x){return '<li>'+x+'</li>'}).join('');
 var h='<thead><tr>'+ks.map(function(k){return '<th>'+k+'</th>'}).join('')+'<th>Q</th><th>Q+</th><th>Action</th></tr></thead><tbody>',m=ks.length;
 for(var r=0;r<(1<<m);r++){var b=[];for(var i=m-1;i>=0;i--)b.push((r>>i)&1);for(var q=0;q<2;q++){var o=nx(ty,b,q),same=b.join()===a.join()&&q===Q;
  h+='<tr class="'+(same?'cur ':'')+(o===null?'bad':'')+'">'+b.map(function(x){return '<td>'+x+'</td>'}).join('')+'<td>'+q+'</td><td>'+(o===null?'?':o)+'</td><td>'+act(ty,b,q)+'</td></tr>'}}
 $('ff-ct').innerHTML=h+'</tbody>';
 var E={SR:[['0','X'],['1','0'],['0','1'],['X','0']],JK:[['0','X'],['1','X'],['X','1'],['X','0']],D:[['0'],['1'],['0'],['1']],T:[['0'],['1'],['1'],['0']]}[ty],tr=[[0,0],[0,1],[1,0],[1,1]];
 h='<thead><tr><th>Q</th><th>Q+</th>'+ks.map(function(k){return '<th>'+k+'</th>'}).join('')+'</tr></thead><tbody>';
 tr.forEach(function(p,i){h+='<tr class="'+(n!==null&&p[0]===Q&&p[1]===n?'cur':'')+'"><td>'+p[0]+'</td><td>'+p[1]+'</td>'+E[i].map(function(x){return '<td>'+x+'</td>'}).join('')+'</tr>'});
 $('ff-et').innerHTML=h+'</tbody>'}
Array.prototype.forEach.call($('ff-ty').querySelectorAll('button'),function(b){b.addEventListener('click',function(){ty=b.getAttribute('data-t');hist=[];draw()})});
draw();})();''')
