ENGINE=open('logic.js').read().replace("if(typeof module!=='undefined')module.exports=LG;","")
CSS='''.ibuc .tl-row{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:0 0 12px}
.ibuc .tl-row input[type=text]{flex:1 1 260px;min-width:0;font-family:Consolas,Menlo,monospace;font-size:17px}
.ibuc .tl-btn{background:#fff;border:1.5px solid var(--b);border-radius:10px;padding:8px 14px;font-weight:700;font-size:14px;cursor:pointer;color:var(--n)}
.ibuc .tl-btn:hover{border-color:#1e63b8;color:#1e63b8}
.ibuc .tl-ex{display:flex;gap:6px;flex-wrap:wrap;margin:0 0 12px;font-size:13px;color:var(--m)}
.ibuc .tl-ex button{background:var(--l);border:1px solid var(--b);border-radius:999px;padding:3px 10px;font:13px Consolas,Menlo,monospace;cursor:pointer;color:var(--n)}
.ibuc .tl-res{font-family:Consolas,Menlo,monospace;font-size:17px !important;font-weight:700;color:#13275e;word-break:break-word}
.ibuc .tl-tt td,.ibuc .tl-tt th{text-align:center;font-family:Consolas,Menlo,monospace}
.ibuc .tl-tt tr.one td:last-child{background:#e6f4ea;font-weight:700}
.ibuc .km{border-collapse:collapse;margin:8px auto 4px;font-family:Consolas,Menlo,monospace}
.ibuc .km th{padding:6px 10px;color:var(--m);font-weight:700;font-size:14px}
.ibuc .km td{width:64px;height:58px;border:2px solid #9fb2d6;text-align:center;cursor:pointer;position:relative;font-size:22px;font-weight:700;user-select:none;background:#fff}
.ibuc .km td.v1{background:#eaf2fe;color:#13275e}.ibuc .km td.vx{background:#fff8e6;color:#a8620a}
.ibuc .km td small{position:absolute;left:4px;top:2px;font-size:10px;color:#8a94a6;font-weight:400}
.ibuc .km td .gb{position:absolute;left:4px;right:4px;bottom:3px;display:flex;gap:2px;height:6px}
.ibuc .km td .gb i{flex:1;border-radius:3px}
.ibuc .km-corner{font-size:12px;color:var(--m)}
.ibuc .tl-terms{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0}
.ibuc .tl-terms span{border-radius:8px;padding:4px 10px;font:700 15px Consolas,Menlo,monospace;color:#fff}
.ibuc .tl-small{font-size:14px;color:var(--m)}'''
COLORS="['#1e63b8','#1d7a46','#a8620a','#b02a52','#6b3fb0','#0f7b80','#5a7d12','#3b4bb0','#c2410c','#475569']"

KMAP=dict(sec='digital-logic',slug='karnaugh-map-solver',short='2, 3 and 4 variables, Don\'t cares',
 title='Karnaugh Map Solver: K Map for 2, 3 and 4 Variables (SOP, POS)',
 desc='Free Karnaugh map solver: click cells or enter minterms and don\'t cares to get the minimal SOP and POS with every group shown on a 2, 3 or 4 variable K map.',
 h1='Karnaugh Map Solver (K Map)',
 intro='Click the cells of a 2, 3 or 4 variable Karnaugh map, or type minterms and don\'t cares, and get the minimal SOP and POS expressions with each group highlighted.',
 pills=['2 to 4 variables','Don\'t care (X) cells','Minimal SOP and POS','Groups shown on the map'],
 css=CSS,
 tool='''<div class="tl-row"><label for="km-n" style="font-weight:700">Variables</label><select id="km-n" style="width:auto"><option value="2">2 (A, B)</option><option value="3">3 (A, B, C)</option><option value="4" selected>4 (A, B, C, D)</option></select>
<button type="button" class="tl-btn" id="km-clr">Clear map</button><button type="button" class="tl-btn" id="km-all">Example</button></div>
<div class="ibuc-field"><label for="km-m">Minterms (cells that are 1), for example 0, 2, 5, 7</label><div class="tl-row"><input id="km-m" type="text" autocomplete="off" spellcheck="false"></div></div>
<div class="ibuc-field"><label for="km-d">Don't cares (X), optional</label><div class="tl-row"><input id="km-d" type="text" autocomplete="off" spellcheck="false"></div></div>
<p class="tl-small">Tip: click a cell to cycle 0, 1 and X. The small number in each cell is its minterm index.</p>
<div id="km-map"></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Minimal SOP (sum of products)</span><b class="tl-res" id="km-sop">0</b></div><div class="ibuc-o main"><span>Minimal POS (product of sums)</span><b class="tl-res" id="km-pos">0</b></div></div>
<div class="tl-terms" id="km-terms"></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="km-steps"></ol></div>''',
 how='''<h2>How to Solve a Karnaugh Map</h2>
<p>A Karnaugh map is a truth table drawn as a grid. The rows and columns follow Gray code order (00, 01, 11, 10), so any two cells side by side differ in only one variable. That is why neighbouring 1s can be grouped and the changing variable drops out.</p>
<div class="ibuc-fbox">Group size: 1, 2, 4, 8 or 16 cells (a power of 2)<br>A group of 2<sup>k</sup> cells removes k variables<br>Edges wrap around: the left column touches the right column, the top row touches the bottom row</div>
<h3>Grouping rules</h3>
<ol><li>Group only 1s (and X cells when they help). Never include a 0.</li><li>Make every group as large as possible: 8 beats 4, 4 beats 2.</li><li>Groups must be rectangles whose size is a power of 2. Wrap around edges and corners is allowed.</li><li>Use the fewest groups that cover every 1. Overlapping is fine.</li><li>Don't care cells (X) can be used as 1 or left out, whichever gives a simpler answer.</li></ol>
<h3>Worked example</h3>
<p>F(A, B, C, D) = Σm(0, 1, 2, 5, 6, 7, 8, 9, 10, 14). Cells 0, 1, 8 and 9 (the top and bottom rows wrap around) form the group B'C'. The whole CD = 10 column (2, 6, 14, 10) forms CD'. Cells 5 and 7 pair up as A'BD. Result: F = B'C' + CD' + A'BD, three terms instead of ten.</p>
<p>For the POS form the solver groups the 0 cells the same way and writes each group as a sum term, so you can check both answers and pick the cheaper circuit.</p>
<div class="ibuc-key"><b>Key insight:</b> the solver uses the Quine McCluskey method behind the map, so the answer is guaranteed minimal for 2, 3 and 4 variables, including the corner and edge groups that are easy to miss by hand.</div>''',
 faq=[('What is a Karnaugh map used for?','A Karnaugh map (K map) simplifies a Boolean function to the fewest terms and literals, which means fewer logic gates or simpler PLC ladder rungs.'),
      ('Why does the K map use 00, 01, 11, 10 order?','That is Gray code. Adjacent cells differ in one variable only, so grouping them removes that variable from the term.'),
      ('What does a don\'t care (X) mean?','An input combination that never happens or whose output does not matter. The solver uses an X as 1 only when it makes a group bigger.'),
      ('How do I get the POS form from a K map?','Group the 0 cells instead of the 1 cells, then write each group as a sum term with the variables complemented. This tool shows SOP and POS together.'),
      ('Can a K map have more than 4 variables?','Yes, 5 and 6 variable maps use two or four 4 variable maps side by side, but they get hard to read. For more inputs use the Boolean algebra calculator.')],
 ymal=('karnaugh-map-explained','Karnaugh map explained with grouping rules'),
 js=ENGINE+r'''
(function(){var $=function(i){return document.getElementById(i)},C='''+COLORS+r''',st=[];
var G={2:[[0,1],[0,1]],3:[[0,1],[0,1,3,2]],4:[[0,1,3,2],[0,1,3,2]]};
function N(){return +$('km-n').value}
function V(){return 'ABCD'.slice(0,N()).split('')}
function idx(r,c){var n=N();if(n===2)return (G[2][0][r]<<1)|G[2][1][c];if(n===3)return (G[3][0][r]<<2)|G[3][1][c];return (G[4][0][r]<<2)|G[4][1][c]}
function lab(n,b){return n.toString(2).padStart(b,'0')}
function parseList(s){var o=[];String(s).split(/[\s,;]+/).forEach(function(x){if(x!==''&&/^\d+$/.test(x)){var v=+x;if(v<(1<<N())&&o.indexOf(v)<0)o.push(v)}});return o.sort(function(a,b){return a-b})}
function fromText(){var t=1<<N();st=[];for(var i=0;i<t;i++)st[i]=0;parseList($('km-d').value).forEach(function(m){st[m]=2});parseList($('km-m').value).forEach(function(m){st[m]=1});}
function toText(){var o=[],d=[];st.forEach(function(v,i){if(v===1)o.push(i);if(v===2)d.push(i)});$('km-m').value=o.join(', ');$('km-d').value=d.join(', ')}
function solve(){var n=N(),Vv=V(),ones=[],dc=[];st.forEach(function(v,i){if(v===1)ones.push(i);if(v===2)dc.push(i)});
 var r=LG.minimize(Vv,ones,dc);$('km-sop').textContent='F = '+r.sop;$('km-pos').textContent='F = '+r.pos;
 var cov={};r.C.forEach(function(p,gi){p.ms.forEach(function(m){(cov[m]=cov[m]||[]).push(C[gi%C.length])})});
 if(!ones.length||r.sop==='1')cov={};
 var rows=G[n][0],cols=G[n][1],rb=n===2?1:(n===3?1:2),cb=n===2?1:2;
 var rv=n===2?'A':(n===3?'A':'AB'),cv=n===2?'B':(n===3?'BC':'CD');
 var h='<table class="km"><tr><th class="km-corner">'+rv+' \\ '+cv+'</th>'+cols.map(function(c){return '<th>'+lab(c,cb)+'</th>'}).join('')+'</tr>';
 rows.forEach(function(rr,ri){h+='<tr><th>'+lab(rr,rb)+'</th>';cols.forEach(function(cc,ci){var m=idx(ri,ci),v=st[m];
   h+='<td data-m="'+m+'" class="'+(v===1?'v1':v===2?'vx':'')+'"><small>'+m+'</small>'+(v===1?'1':v===2?'X':'0')+'<span class="gb">'+(cov[m]||[]).map(function(c){return '<i style="background:'+c+'"></i>'}).join('')+'</span></td>'});h+='</tr>'});
 $('km-map').innerHTML=h+'</table>';
 $('km-terms').innerHTML=(ones.length&&r.sop!=='1')?r.C.map(function(p,gi){return '<span style="background:'+C[gi%C.length]+'">'+LG.term(p,Vv,false)+' : m('+p.ms.join(',')+')</span>'}).join(''):'';
 var s=[];s.push('Minterms with output 1: '+(ones.length?ones.join(', '):'none')+(dc.length?'; don\'t cares: '+dc.join(', '):''));
 s.push('Prime implicants found: '+r.PI.length+(r.PI.length?' ('+r.PI.map(function(p){return LG.term(p,Vv,false)}).join(', ')+')':''));
 var es=r.C.filter(function(p){return p.ess});if(es.length)s.push('Essential groups (only group covering some 1): '+es.map(function(p){return LG.term(p,Vv,false)}).join(', '));
 s.push('Minimal cover: '+r.C.length+' group'+(r.C.length===1?'':'s')+', giving F = '+r.sop);
 s.push('Grouping the 0 cells the same way gives the POS form F = '+r.pos);
 $('km-steps').innerHTML=s.map(function(x){return '<li>'+x+'</li>'}).join('');
 document.querySelectorAll('#km-map td').forEach(function(td){td.addEventListener('click',function(){var m=+td.getAttribute('data-m');st[m]=(st[m]+1)%3;toText();solve()})});}
$('km-n').addEventListener('change',function(){fromText();toText();solve()});
['km-m','km-d'].forEach(function(i){$(i).addEventListener('input',function(){fromText();solve()})});
$('km-clr').addEventListener('click',function(){$('km-m').value='';$('km-d').value='';fromText();solve()});
$('km-all').addEventListener('click',function(){$('km-n').value='4';$('km-m').value='0, 1, 2, 5, 6, 7, 8, 9, 10, 14';$('km-d').value='';fromText();solve()});
$('km-m').value='0, 1, 2, 5, 6, 7, 8, 9, 10, 14';fromText();solve();})();''')

BOOL=dict(sec='digital-logic',slug='boolean-algebra-calculator',short='Simplify to SOP and POS, Up to 6 variables',
 title='Boolean Algebra Calculator: Simplify Expressions to SOP and POS',
 desc='Boolean algebra calculator that simplifies any logic expression with up to 6 variables to minimal SOP and POS, with minterms, maxterms and prime implicants.',
 h1='Boolean Algebra Calculator and Simplifier',
 intro='Type a Boolean expression such as A\'B + AB\' + AB and get the simplest SOP and POS form, the minterm and maxterm lists and the prime implicants behind the answer.',
 pills=['Up to 6 variables','Minimal SOP and POS','Σm and ΠM lists','Equivalence check'],
 css=CSS,
 tool='''<div class="ibuc-field"><label for="bl-e">Boolean expression</label><div class="tl-row"><input id="bl-e" type="text" autocomplete="off" spellcheck="false" value="A'B'C + A'BC + AB'C + ABC + ABC'"></div></div>
<div class="tl-ex">Examples: <button type="button">A'B + AB' + AB</button><button type="button">(A + B)(A + C)</button><button type="button">A(B + C) + A'BC</button><button type="button">!(A &amp; B) | C</button><button type="button">A ^ B ^ C</button></div>
<div class="ibuc-field"><label for="bl-e2">Compare with a second expression (optional)</label><div class="tl-row"><input id="bl-e2" type="text" autocomplete="off" spellcheck="false" placeholder="e.g. C + AB"></div></div>
<p class="tl-small">Write NOT as A', !A or ~A. AND as AB, A*B, A.B or A&amp;B. OR as A + B or A|B. XOR as A ^ B. Variables are single letters.</p>
<div class="ibuc-status ibuc-warn" id="bl-w" style="display:none"></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Simplified SOP</span><b class="tl-res" id="bl-sop"></b></div><div class="ibuc-o main"><span>Simplified POS</span><b class="tl-res" id="bl-pos"></b></div><div class="ibuc-o"><span>Minterms</span><b id="bl-m"></b></div><div class="ibuc-o"><span>Maxterms</span><b id="bl-M"></b></div><div class="ibuc-o" id="bl-eqw" style="display:none"><span>Equivalence</span><b id="bl-eq"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was calculated</b><ol id="bl-steps"></ol></div>''',
 how='''<h2>How the Simplifier Works</h2>
<p>The calculator builds the full truth table of your expression, lists the minterms where the output is 1, then runs the Quine McCluskey method: it merges minterms that differ in one bit until no more merges are possible. The remaining terms are the prime implicants, and the smallest set that covers every minterm is the simplified answer.</p>
<div class="ibuc-fbox">Absorption: A + AB = A<br>Combining: AB + AB' = A<br>Consensus: AB + A'C + BC = AB + A'C<br>De Morgan: (AB)' = A' + B' and (A + B)' = A'B'</div>
<h3>Worked example</h3>
<p>F = A'B'C + A'BC + AB'C + ABC + ABC'. The first four terms all contain C and cover every combination of A and B, so they reduce to C. ABC' combines with ABC to give AB. Result: F = C + AB. The POS form is F = (A + C)(B + C).</p>
<h3>Operator precedence</h3>
<p>NOT is applied first, then AND, then XOR, then OR, the same order used in textbooks and in PLC structured text. Use brackets whenever you are unsure.</p>
<div class="ibuc-key"><b>Key insight:</b> fewer literals means fewer gates or fewer contacts in a ladder rung. Always check both SOP and POS: one of them is often shorter.</div>''',
 faq=[('How do I simplify a Boolean expression?','Apply the Boolean laws (absorption, combining, De Morgan) by hand, or let this calculator list the minterms and run the Quine McCluskey method to get the minimal form directly.'),
      ('What is the difference between SOP and POS?','SOP (sum of products) is an OR of AND terms, like AB + C. POS (product of sums) is an AND of OR terms, like (A + C)(B + C). Both describe the same function.'),
      ('What are minterms and maxterms?','A minterm is an input combination where the output is 1, written Σm. A maxterm is a combination where the output is 0, written ΠM.'),
      ('How many variables can it handle?','Up to 6 single letter variables (64 rows), enough for most digital electronics and PLC interlock logic.'),
      ('Can it check if two expressions are equal?','Yes. Enter a second expression and the tool compares both truth tables row by row.')],
 ymal=('quine-mccluskey-method-explained','Quine McCluskey method explained'),
 js=ENGINE+r'''
(function(){var $=function(i){return document.getElementById(i)};
function run(){var w=$('bl-w');w.style.display='none';
 try{var p=LG.parse($('bl-e').value);if(p.vars.length>6)throw new Error('Use at most 6 variables');
  var V=p.vars.length?p.vars:['A'],t=p.vars.length?LG.table(p):[LG.table(p)[0]],ones=[],zer=[];t.forEach(function(v,i){(v?ones:zer).push(i)});
  if(!p.vars.length){$('bl-sop').textContent='F = '+t[0];$('bl-pos').textContent='F = '+t[0];$('bl-m').textContent='constant';$('bl-M').textContent='constant';$('bl-steps').innerHTML='<li>The expression has no variables, so it is the constant '+t[0]+'.</li>';return}
  var r=LG.minimize(V,ones,[]);$('bl-sop').textContent='F = '+r.sop;$('bl-pos').textContent='F = '+r.pos;
  $('bl-m').textContent='Σm('+(ones.join(', ')||'none')+')';$('bl-M').textContent='ΠM('+(zer.join(', ')||'none')+')';
  var s=['Variables found: '+V.join(', ')+' ('+(1<<V.length)+' rows in the truth table)','Output is 1 for minterms '+(ones.join(', ')||'none'),
   'Prime implicants by Quine McCluskey: '+(r.PI.map(function(q){return LG.term(q,V,false)+(q.ess?' (essential)':'')}).join(', ')||'none'),
   'Minimal cover: F = '+r.sop+' ('+(r.sop.match(/[A-Z]/g)||[]).length+' literals)','Same function in POS form: F = '+r.pos+' ('+(r.pos.match(/[A-Z]/g)||[]).length+' literals)'];
  $('bl-steps').innerHTML=s.map(function(x){return '<li>'+x+'</li>'}).join('');
  var e2=$('bl-e2').value.trim();$('bl-eqw').style.display=e2?'':'none';
  if(e2){var q=LG.parse(e2),all=V.concat(q.vars.filter(function(x){return V.indexOf(x)<0})).sort(),diff=-1,n=all.length;
   function ev(tr,env){return (function e(x){if('c' in x)return x.c;if(x.v)return env[x.v];if(x.o==='!')return 1-e(x.a);var a=e(x.a),b=e(x.b);return x.o==='+'?(a|b):x.o==='*'?(a&b):(a^b)})(tr)}
   for(var m=0;m<(1<<n)&&diff<0;m++){var env={};all.forEach(function(v,i){env[v]=(m>>(n-1-i))&1});if(ev(p.tree,env)!==ev(q.tree,env))diff=m}
   $('bl-eq').textContent=diff<0?'Equivalent: both expressions give the same output for every input':'Not equivalent: they differ at '+all.map(function(v,i){return v+'='+((diff>>(n-1-i))&1)}).join(', ')}
 }catch(e){w.textContent=e.message;w.style.display='';}}
['bl-e','bl-e2'].forEach(function(i){$(i).addEventListener('input',run)});
document.querySelectorAll('#tl-app .tl-ex button').forEach(function(b){b.addEventListener('click',function(){$('bl-e').value=b.textContent;run()})});run();})();''')

TT=dict(sec='digital-logic',slug='truth-table-generator',short='Any expression, Up to 6 inputs',
 title='Truth Table Generator: Boolean Expression to Truth Table Online',
 desc='Truth table generator for any Boolean expression with up to 6 inputs: full table, minterms, canonical SOP and POS, simplified form and a CSV copy.',
 h1='Truth Table Generator',
 intro='Enter a Boolean expression and get its complete truth table instantly, with the minterm list, canonical SOP and POS, and the simplified expression.',
 pills=['Up to 6 inputs','Canonical SOP and POS','Simplified form','Copy as CSV'],
 css=CSS,
 tool='''<div class="ibuc-field"><label for="tt-e">Boolean expression</label><div class="tl-row"><input id="tt-e" type="text" autocomplete="off" spellcheck="false" value="(A + B)C'"><button type="button" class="tl-btn" id="tt-csv">Copy CSV</button></div></div>
<div class="tl-ex">Examples: <button type="button">A ^ B</button><button type="button">AB + BC + AC</button><button type="button">(A + B)C'</button><button type="button">!(A | B)</button><button type="button">A'B'C + AB'C' + ABC</button></div>
<p class="tl-small">NOT: A' or !A. AND: AB, A*B or A&amp;B. OR: A + B or A|B. XOR: A ^ B.</p>
<div class="ibuc-status ibuc-warn" id="tt-w" style="display:none"></div>
<div class="ibuc-tw"><table class="ibuc-t tl-tt" id="tt-t"></table></div>
<div class="ibuc-out"><div class="ibuc-o"><span>Minterms (output 1)</span><b id="tt-m"></b></div><div class="ibuc-o"><span>Maxterms (output 0)</span><b id="tt-M"></b></div><div class="ibuc-o main"><span>Simplified SOP</span><b class="tl-res" id="tt-s"></b></div></div>
<div class="ibuc-steps-box"><b>Canonical forms</b><ol id="tt-c"></ol></div>''',
 how='''<h2>How a Truth Table Is Built</h2>
<p>A truth table lists every possible combination of the inputs and the output for each one. With n inputs there are 2<sup>n</sup> rows: 4 rows for 2 inputs, 8 for 3 and 16 for 4. The inputs count up in binary so no combination is missed.</p>
<div class="ibuc-fbox">Rows = 2<sup>n</sup><br>Canonical SOP = OR of the minterms where F = 1<br>Canonical POS = AND of the maxterms where F = 0</div>
<h3>Worked example</h3>
<p>For F = (A + B)C' the output is 1 only when C is 0 and at least one of A or B is 1, which is rows 2, 4 and 6 (ABC = 010, 100, 110). So F = Σm(2, 4, 6), canonical SOP A'BC' + AB'C' + ABC', which simplifies back to AC' + BC'.</p>
<h3>Common gate truth tables</h3>
<div class="ibuc-tw"><table class="ibuc-t tl-tt"><thead><tr><th>A</th><th>B</th><th>AND</th><th>OR</th><th>NAND</th><th>NOR</th><th>XOR</th><th>XNOR</th></tr></thead><tbody><tr><td>0</td><td>0</td><td>0</td><td>0</td><td>1</td><td>1</td><td>0</td><td>1</td></tr><tr><td>0</td><td>1</td><td>0</td><td>1</td><td>1</td><td>0</td><td>1</td><td>0</td></tr><tr><td>1</td><td>0</td><td>0</td><td>1</td><td>1</td><td>0</td><td>1</td><td>0</td></tr><tr><td>1</td><td>1</td><td>1</td><td>1</td><td>0</td><td>0</td><td>0</td><td>1</td></tr></tbody></table></div>
<div class="ibuc-key"><b>Key insight:</b> write the truth table before wiring a PLC interlock. It shows every case, including the odd combinations that cause trips in the field.</div>''',
 faq=[('How many rows does a truth table have?','2 to the power of the number of inputs: 2 inputs give 4 rows, 3 give 8, 4 give 16 and 6 give 64.'),
      ('How do I write a Boolean expression from a truth table?','Take every row where the output is 1, write it as an AND term (complement inputs that are 0) and OR the terms together. That is the canonical SOP, which you can then simplify.'),
      ('What symbols can I use?','NOT as A\' or !A, AND as AB, A*B or A&amp;B, OR as A + B or A|B, XOR as A ^ B, plus brackets and the constants 0 and 1.'),
      ('Can I export the truth table?','Yes. The Copy CSV button copies the table so you can paste it into Excel or a report.')],
 ymal=('digital-logic-gates-explained','Digital logic gates explained with truth tables'),
 js=ENGINE+r'''
(function(){var $=function(i){return document.getElementById(i)},csv='';
function run(){var w=$('tt-w');w.style.display='none';
 try{var p=LG.parse($('tt-e').value);if(p.vars.length>6)throw new Error('Use at most 6 variables');if(!p.vars.length)throw new Error('Add at least one variable, for example A');
  var V=p.vars,n=V.length,t=LG.table(p),ones=[],zer=[];t.forEach(function(v,i){(v?ones:zer).push(i)});
  var h='<thead><tr><th>#</th>'+V.map(function(v){return '<th>'+v+'</th>'}).join('')+'<th>F</th></tr></thead><tbody>';csv='Row,'+V.join(',')+',F\n';
  t.forEach(function(f,m){var b=V.map(function(v,i){return (m>>(n-1-i))&1});h+='<tr'+(f?' class="one"':'')+'><td>'+m+'</td>'+b.map(function(x){return '<td>'+x+'</td>'}).join('')+'<td>'+f+'</td></tr>';csv+=m+','+b.join(',')+','+f+'\n'});
  $('tt-t').innerHTML=h+'</tbody>';
  $('tt-m').textContent='Σm('+(ones.join(', ')||'none')+')';$('tt-M').textContent='ΠM('+(zer.join(', ')||'none')+')';
  var r=LG.minimize(V,ones,[]);$('tt-s').textContent='F = '+r.sop;
  function mt(m){return V.map(function(v,i){return v+(((m>>(n-1-i))&1)?'':"'")}).join('')}
  function Mt(m){return '('+V.map(function(v,i){return v+(((m>>(n-1-i))&1)?"'":'')}).join(' + ')+')'}
  var c=[];c.push('Canonical SOP: '+(ones.length?(ones.length>16?ones.slice(0,16).map(mt).join(' + ')+' + … ('+ones.length+' terms)':ones.map(mt).join(' + ')):'0'));
  c.push('Canonical POS: '+(zer.length?(zer.length>16?zer.slice(0,16).map(Mt).join('')+' … ('+zer.length+' terms)':zer.map(Mt).join('')):'1'));
  c.push('Simplified POS: F = '+r.pos);$('tt-c').innerHTML=c.map(function(x){return '<li>'+x+'</li>'}).join('');
 }catch(e){w.textContent=e.message;w.style.display='';}}
$('tt-e').addEventListener('input',run);
$('tt-csv').addEventListener('click',function(){try{navigator.clipboard.writeText(csv);$('tt-csv').textContent='Copied'}catch(e){}setTimeout(function(){$('tt-csv').textContent='Copy CSV'},1500)});
document.querySelectorAll('#tl-app .tl-ex button').forEach(function(b){b.addEventListener('click',function(){$('tt-e').value=b.textContent;run()})});run();})();''')
LOGIC=[KMAP,BOOL,TT]
