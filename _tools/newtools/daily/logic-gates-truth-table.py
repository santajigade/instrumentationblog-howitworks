from tools_logic import CSS
T=dict(sec='digital-logic',slug='logic-gates-truth-table',short='AND, OR, NOT, NAND, NOR, XOR, XNOR',
 title='Logic Gates Truth Table: AND, OR, NAND, NOR, XOR, XNOR',
 desc='Free logic gates truth table tool: pick AND, OR, NOT, NAND, NOR, XOR or XNOR, flip the inputs and see the output, Boolean expression and full table.',
 h1='Logic Gates Truth Table and Simulator',
 intro='Pick a logic gate, choose 1 to 4 inputs and click the input switches. The output, the Boolean expression and the complete truth table update at once, with the row you are on highlighted.',
 pills=['7 basic gates','1 to 4 inputs','Live input switches','Boolean expression'],
 test="document.getElementById('lg-out').textContent.trim()==='1' && document.querySelectorAll('#lg-tab tbody tr').length===4",
 css=CSS+'''
.ibuc .lg-sw{display:flex;gap:10px;flex-wrap:wrap;margin:8px 0 14px}
.ibuc .lg-sw button{min-width:74px;border:2px solid #9fb2d6;border-radius:12px;background:#fff;padding:8px 10px;font:700 16px Consolas,Menlo,monospace;cursor:pointer;color:#13275e}
.ibuc .lg-sw button.on{background:#1e63b8;border-color:#1e63b8;color:#fff}
.ibuc .lg-q{display:inline-block;min-width:74px;text-align:center;border-radius:12px;padding:8px 10px;font:700 16px Consolas,Menlo,monospace;background:#fde2e2;color:#8a1c1c}
.ibuc .lg-q.on{background:#d2efdc;color:#14532d}
.ibuc .lg-tt tr.cur td{background:#fff4e0;font-weight:700}''',
 tool='''<div class="tl-row"><label for="lg-g" style="font-weight:700">Gate</label><select id="lg-g" style="width:auto">
<option value="AND">AND</option><option value="OR">OR</option><option value="NOT">NOT (inverter)</option><option value="NAND">NAND</option><option value="NOR">NOR</option><option value="XOR">XOR</option><option value="XNOR">XNOR</option><option value="BUF">Buffer</option></select>
<label for="lg-n" style="font-weight:700">Inputs</label><select id="lg-n" style="width:auto"><option value="2" selected>2</option><option value="3">3</option><option value="4">4</option></select></div>
<p class="tl-small">Click an input to switch it between 0 and 1.</p>
<div class="lg-sw" id="lg-sw"></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Output Q</span><b id="lg-out"></b></div><div class="ibuc-o"><span>Boolean expression</span><b class="tl-res" id="lg-ex"></b></div><div class="ibuc-o"><span>Output is 1 when</span><b id="lg-rule"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="lg-steps"></ol></div>
<div class="ibuc-tw"><table class="ibuc-t tl-tt lg-tt" id="lg-tab"></table></div>''',
 how='''<h2>How Logic Gates Work</h2>
<p>A logic gate takes one or more binary inputs (0 or 1) and gives one output. In a PLC or relay panel the same ideas appear as contacts: contacts in series make AND, contacts in parallel make OR and a normally closed contact makes NOT.</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Gate</th><th>Expression</th><th>Output is 1 when</th><th>Relay or PLC equivalent</th></tr></thead><tbody>
<tr><td>AND</td><td>Q = A · B</td><td>all inputs are 1</td><td>NO contacts in series</td></tr>
<tr><td>OR</td><td>Q = A + B</td><td>any input is 1</td><td>NO contacts in parallel</td></tr>
<tr><td>NOT</td><td>Q = A'</td><td>the input is 0</td><td>one NC contact</td></tr>
<tr><td>NAND</td><td>Q = (A · B)'</td><td>at least one input is 0</td><td>NC contacts in parallel</td></tr>
<tr><td>NOR</td><td>Q = (A + B)'</td><td>all inputs are 0</td><td>NC contacts in series</td></tr>
<tr><td>XOR</td><td>Q = A ⊕ B</td><td>an odd number of inputs are 1</td><td>two way (staircase) switching</td></tr>
<tr><td>XNOR</td><td>Q = (A ⊕ B)'</td><td>an even number of inputs are 1</td><td>equality check</td></tr>
</tbody></table></div>
<h3>Worked example</h3>
<p>A 3 input NAND gate with A = 1, B = 1 and C = 0: the AND part is 1 · 1 · 0 = 0, and the NAND inverts it, so Q = 1. Only the row A = B = C = 1 gives Q = 0, which is why NAND is called "not all".</p>
<div class="ibuc-fbox">Number of truth table rows = 2<sup>n</sup><br>2 inputs: 4 rows, 3 inputs: 8 rows, 4 inputs: 16 rows</div>
<h3>Universal gates</h3>
<p>NAND and NOR are universal: any logic function can be built from only NAND gates or only NOR gates. For example NOT A = A NAND A, and A AND B = (A NAND B) NAND (A NAND B). This is why early logic families and many IC designs use NAND as the basic cell.</p>
<div class="ibuc-key"><b>Key insight:</b> for more than 2 inputs, XOR means odd parity, not "only one input is 1". A 3 input XOR gives 1 for A = B = C = 1.</div>
<p>To simplify a longer expression built from these gates, use the <a href="https://www.instrumentationblog.in/tools/digital-logic/boolean-algebra-calculator/">Boolean algebra calculator</a> or the <a href="https://www.instrumentationblog.in/tools/digital-logic/karnaugh-map-solver/">K map solver</a>.</p>''',
 faq=[('What are the 7 basic logic gates?','AND, OR, NOT, NAND, NOR, XOR and XNOR. AND, OR and NOT are the basic operations; NAND and NOR are their inverted forms; XOR and XNOR compare inputs.'),
      ('Why are NAND and NOR called universal gates?','Because any logic function, including NOT, AND and OR, can be built using only NAND gates or only NOR gates.'),
      ('How many rows does a truth table have?','2 to the power of the number of inputs: 4 rows for 2 inputs, 8 for 3 and 16 for 4.'),
      ('What is the output of a 3 input XOR gate when all inputs are 1?','1. A multi input XOR is an odd parity detector, so three 1s (an odd count) give 1.'),
      ('How is an AND gate made in ladder logic?','Put normally open contacts in series. The coil turns on only when every contact is closed, which is the AND function.')],
 ymal=('logic-gates-in-plc-ladder-logic','Logic gates in PLC ladder logic'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},V=['A','B','C','D'],inp=[1,1,0,0];
var RULE={AND:'all inputs are 1',OR:'any input is 1',NOT:'the input is 0',NAND:'at least one input is 0',NOR:'all inputs are 0',XOR:'an odd number of inputs are 1',XNOR:'an even number of inputs are 1',BUF:'the input is 1'};
function f(g,a){var s=0,i;for(i=0;i<a.length;i++)s+=a[i];var all=s===a.length,any=s>0,odd=s%2===1;
 return {AND:all,OR:any,NOT:!a[0],NAND:!all,NOR:!any,XOR:odd,XNOR:!odd,BUF:!!a[0]}[g]?1:0}
function expr(g,n){var v=V.slice(0,n);if(g==='NOT')return "Q = A'";if(g==='BUF')return 'Q = A';
 var j={AND:' · ',NAND:' · ',OR:' + ',NOR:' + ',XOR:' ⊕ ',XNOR:' ⊕ '}[g],e=v.join(j);return (g==='NAND'||g==='NOR'||g==='XNOR')?'Q = ('+e+")'":'Q = '+e}
function n(){var g=$('lg-g').value;return (g==='NOT'||g==='BUF')?1:+$('lg-n').value}
function draw(){var g=$('lg-g').value,k=n();$('lg-n').disabled=(k===1);
 $('lg-sw').innerHTML=V.slice(0,k).map(function(v,i){return '<button type="button" data-i="'+i+'" class="'+(inp[i]?'on':'')+'">'+v+' = '+inp[i]+'</button>'}).join('')+'<span class="lg-q" id="lg-qb"></span>';
 Array.prototype.forEach.call($('lg-sw').querySelectorAll('button'),function(b){b.addEventListener('click',function(){var i=+b.getAttribute('data-i');inp[i]=inp[i]?0:1;draw()})});
 var a=inp.slice(0,k),q=f(g,a),s=a.reduce(function(x,y){return x+y},0);
 $('lg-out').textContent=q;$('lg-qb').textContent='Q = '+q;$('lg-qb').className='lg-q'+(q?' on':'');$('lg-ex').textContent=expr(g,k);$('lg-rule').textContent=RULE[g];
 var st=['Inputs: '+V.slice(0,k).map(function(v,i){return v+' = '+a[i]}).join(', ')+' ('+s+' of '+k+' are 1)'];
 if(g==='AND'||g==='NAND')st.push('AND part: '+a.join(' · ')+' = '+(s===k?1:0));
 if(g==='OR'||g==='NOR')st.push('OR part: '+a.join(' + ')+' = '+(s>0?1:0));
 if(g==='XOR'||g==='XNOR')st.push('Number of 1s is '+s+', which is '+(s%2?'odd':'even')+', so XOR = '+(s%2));
 if(g==='NOT')st.push('NOT inverts the input: '+a[0]+' becomes '+(1-a[0]));
 if(g==='BUF')st.push('A buffer passes the input through unchanged');
 if(g==='NAND'||g==='NOR'||g==='XNOR')st.push('The output is inverted, so Q = '+q);
 st.push('Q = '+q+' because the output is 1 only when '+RULE[g]);
 $('lg-steps').innerHTML=st.map(function(x){return '<li>'+x+'</li>'}).join('');
 var cur=a.reduce(function(x,y){return x*2+y},0),h='<thead><tr>'+V.slice(0,k).map(function(v){return '<th>'+v+'</th>'}).join('')+'<th>Q</th></tr></thead><tbody>';
 for(var r=0;r<(1<<k);r++){var bits=[];for(var b=k-1;b>=0;b--)bits.push((r>>b)&1);var o=f(g,bits);h+='<tr class="'+(o?'one ':'')+(r===cur?'cur':'')+'">'+bits.map(function(x){return '<td>'+x+'</td>'}).join('')+'<td>'+o+'</td></tr>'}
 $('lg-tab').innerHTML=h+'</tbody>'}
$('lg-g').addEventListener('change',draw);$('lg-n').addEventListener('change',draw);draw();})();''')
