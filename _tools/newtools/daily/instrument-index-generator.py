from tools_logic import CSS
T=dict(sec='instrument-tags',slug='instrument-index-generator',short='ISA 5.1 tags to index table, CSV export',
 title='Instrument Index Generator: Tag List to Index Table and CSV',
 desc='Free instrument index generator: paste ISA 5.1 tags with service, P&ID and line numbers, get a sorted instrument index with decoded types and export CSV.',
 h1='Instrument Index Generator',
 intro='Paste one instrument per line: the tag, then optional service, P&ID number and line or equipment number separated by commas. The tool decodes each ISA 5.1 tag, sorts by loop, flags duplicates and exports the instrument index as CSV.',
 pills=['ISA 5.1 tag decoding','Sorted by loop','Duplicate check','CSV export'],
 test="document.querySelectorAll('#ii-tab tbody tr').length===12 && document.getElementById('ii-n').textContent.trim()==='12' && document.getElementById('ii-tab').textContent.indexOf('Pressure differential transmitter')>=0 && document.getElementById('ii-tab').textContent.indexOf('Level switch low low')>=0 && document.getElementById('ii-loops').textContent.trim()==='8'",
 css=CSS+'''
.ibuc .ii-ta{width:100%;min-height:200px;box-sizing:border-box;font:14px/1.5 Consolas,Menlo,monospace;border:1.5px solid var(--b);border-radius:10px;padding:10px;resize:vertical}
.ibuc .ii-t td,.ibuc .ii-t th{font-size:13px;white-space:nowrap}
.ibuc .ii-t td.ii-tag{font:700 14px Consolas,Menlo,monospace;color:#13275e}
.ibuc .ii-t tr.ii-bad td{background:#fde2e2}.ibuc .ii-t tr.ii-dup td{background:#fff4e0}
.ibuc .ii-b{display:inline-block;border-radius:999px;padding:1px 8px;font-size:12px;font-weight:700}
.ibuc .ii-b.ok{background:#e6f4ea;color:#14532d}.ibuc .ii-b.w{background:#fff4e0;color:#7c4a03}.ibuc .ii-b.x{background:#fde2e2;color:#8a1c1c}''',
 tool='''<div class="ibuc-field"><label for="ii-in">Tag list (TAG, service, P&amp;ID number, line or equipment number)</label>
<textarea id="ii-in" class="ii-ta" spellcheck="false">FT 101, Reactor feed flow, P&amp;ID 1001, Line P1001
FIC 101, Reactor feed flow control, P&amp;ID 1001, Line P1001
FV 101, Reactor feed control valve, P&amp;ID 1001, Line P1001
PT 102, Reactor pressure, P&amp;ID 1001, R101
PDT 103, Feed filter differential pressure, P&amp;ID 1001, F101
LT 201, Separator level, P&amp;ID 1002, V201
LSLL 202, Separator level low low trip, P&amp;ID 1002, V201
TT 301, Reactor outlet temperature, P&amp;ID 1003, Line P1003
TIC 301, Reactor outlet temperature control, P&amp;ID 1003, Line P1003
TV 301, Cooling water valve, P&amp;ID 1003, Line CW3001
PSV 401, Reactor relief valve, P&amp;ID 1001, R101
10 PT 205A, Pump discharge pressure, P&amp;ID 1004, P205A</textarea></div>
<div class="tl-row"><button type="button" class="tl-btn" id="ii-csv">Download CSV</button><button type="button" class="tl-btn" id="ii-cp">Copy as CSV</button><button type="button" class="tl-btn" id="ii-clr">Clear</button>
<label for="ii-s" style="font-weight:700">Sort</label><select id="ii-s" style="width:auto"><option value="loop">By loop number</option><option value="tag">By tag</option><option value="in">As entered</option></select>
<input id="ii-f" type="text" placeholder="Filter the index" aria-label="Filter the index" style="flex:1 1 160px;font-size:15px"></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Instruments</span><b id="ii-n"></b></div><div class="ibuc-o"><span>Loops</span><b id="ii-loops"></b></div><div class="ibuc-o"><span>Duplicates</span><b id="ii-dup"></b></div><div class="ibuc-o"><span>Tags to check</span><b id="ii-bad"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="ii-steps"></ol></div>
<div class="ibuc-tw"><table class="ibuc-t ii-t" id="ii-tab"><thead><tr><th>No.</th><th>Tag</th><th>Instrument type</th><th>Service</th><th>Area</th><th>Loop</th><th>P&amp;ID</th><th>Line or equipment</th><th>Status</th></tr></thead><tbody></tbody></table></div>
<p class="tl-small">Nothing is uploaded: the list is processed in your browser.</p>''',
 how='''<h2>What an Instrument Index Is</h2>
<p>An instrument index is the master list of every instrument on a project, arranged loop by loop from the P&amp;IDs. It is started at the beginning of detail design and kept as a living document, revised whenever a P&amp;ID changes. The I/O list, datasheets, loop drawings, hook up drawings and cable schedules are all cross referenced from it.</p>
<p>Typical columns are the tag number, instrument type, service description, P&amp;ID number, line or equipment number, location, datasheet or specification number, I/O type, control system, range and set point, manufacturer and model, hook up drawing, layout drawing and loop drawing numbers. This generator builds the first set of columns from your tag list; export the CSV and add the rest in a spreadsheet as the design develops.</p>
<h3>How each tag is decoded (ISA 5.1)</h3>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Part</th><th>Example in 10 PT 205A</th><th>Meaning</th></tr></thead><tbody>
<tr><td>Area prefix (optional)</td><td>10</td><td>Plant area or unit</td></tr>
<tr><td>First letter</td><td>P</td><td>Measured variable: pressure</td></tr>
<tr><td>Modifier (optional)</td><td>none</td><td>D differential, Q total, S safety and others</td></tr>
<tr><td>Succeeding letters</td><td>T</td><td>Function: transmit</td></tr>
<tr><td>Loop number</td><td>205</td><td>The loop the instrument belongs to</td></tr>
<tr><td>Suffix (optional)</td><td>A</td><td>Second instrument of the same kind in one loop</td></tr>
</tbody></table></div>
<p>First letters follow ISA 5.1: A analysis, B burner or combustion, E voltage, F flow, H hand, I current, J power, K time, L level, P pressure, Q quantity, R radiation, S speed, T temperature, U multivariable, V vibration, W weight or force, Y event or state, Z position. Succeeding letters give the function: A alarm, C controller, E element, G glass or gauge, I indicator, K control station, L light, O orifice, P test point, R recorder, S switch, T transmitter, V valve, W well, Y relay or converter, Z driver or actuator. H, L and M after an alarm or switch letter mean high, low and middle.</p>
<h3>Worked example</h3>
<p>The default list has 12 tags in 8 loops: 101 (FT, FIC and FV), 102, 103, 201, 202, 301 (TT, TIC and TV), 401 and loop 205 in area 10. PDT 103 decodes as P pressure, D differential modifier, T transmitter: pressure differential transmitter. LSLL 202 decodes as level switch low low, a typical trip input to a safety system. PSV 401 is read as pressure safety valve, because S followed by V is the safety modifier.</p>
<div class="ibuc-key"><b>Key insight:</b> the first letter is always the measured variable, not the device. A control valve in a flow loop is FV, not CV, and a level switch is LS even if it is a float or a radar.</div>
<p>To decode or build a single tag use the <a href="https://www.instrumentationblog.in/tools/instrument-tags/instrument-tag-decoder/">instrument tag decoder</a> and the <a href="https://www.instrumentationblog.in/tools/instrument-tags/instrument-tag-builder/">instrument tag builder</a>, and look up any letter in the <a href="https://www.instrumentationblog.in/tools/instrument-tags/isa-instrument-letter-codes/">ISA instrument letter codes</a> chart.</p>''',
 faq=[('What is an instrument index?','A master list of all instruments in a project, organised loop by loop from the P&IDs, giving each tag with its type, service, P&ID and line or equipment number and links to other documents.'),
      ('What columns does an instrument index have?','Tag number, instrument type, service, P&ID number, line or equipment number, location, datasheet number, I/O type, control system, range, manufacturer and model, and hook up, layout and loop drawing numbers.'),
      ('What is the difference between an instrument index and an I/O list?','The index covers every instrument, including local gauges and relief valves. The I/O list holds only the instruments wired to the control system, with their signal types.'),
      ('Who prepares the instrument index?','The instrumentation and control design team, at the start of detail design. It is revised with every P&ID change and each revision is dated and approved.'),
      ('What does PDT mean in an instrument tag?','Pressure differential transmitter: P is pressure, D is the differential modifier and T is transmit.')],
 ymal=('instrument-index-document-guide','Instrument index document guide'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)};
var V={A:'Analysis',B:'Burner or combustion',C:'User defined',D:'User defined',E:'Voltage',F:'Flow',G:'User defined',H:'Hand',I:'Current',J:'Power',K:'Time',L:'Level',M:'User defined',N:'User defined',O:'User defined',P:'Pressure',Q:'Quantity',R:'Radiation',S:'Speed',T:'Temperature',U:'Multivariable',V:'Vibration',W:'Weight',X:'Unclassified',Y:'Event',Z:'Position'};
var FN={A:'alarm',B:'user defined',C:'controller',E:'element',G:'gauge glass',I:'indicator',K:'control station',L:'light',N:'user defined',O:'orifice',P:'test point',R:'recorder',S:'switch',T:'transmitter',U:'multifunction',V:'valve',W:'well',X:'unclassified',Y:'relay or converter',Z:'driver or actuator'};
var MODN={H:'high',L:'low',M:'middle'},rows=[];
function cap(s){return s.charAt(0).toUpperCase()+s.slice(1)}
function decode(tag){var t=tag.toUpperCase().replace(/\s+/g,' ').trim(),m=t.match(/^(?:(\d+)[- ])?([A-Z]{1,6})[- ]?(\d+)([A-Z]?)$/);
 if(!m)return {ok:false,why:'Not in ISA form: letters then loop number'};
 var L=m[2],first=L.charAt(0),i=1,mod='',parts=[],seen='';
 var n2=L.charAt(1),n3=L.charAt(2);
 if(n2==='D'&&L.length>2){mod='differential';i=2}
 else if(n2==='F'&&first==='F'&&L.length>2){mod='ratio';i=2}
 else if(n2==='Q'&&L.length>2){mod='totalizing';i=2}
 else if(n2==='S'&&(n3==='V'||n3==='E')){mod='safety';i=2}
 else if(n2==='J'&&L.length>2){mod='scan';i=2}
 else if(n2==='K'&&L.length>2){mod='rate of change';i=2}
 for(;i<L.length;i++){var c=L.charAt(i);
  if((c==='H'||c==='M'||c==='L')&&(seen==='A'||seen==='S'||seen==='H'||seen==='L'||seen==='M')){parts.push(MODN[c]);seen=c;continue}
  if(FN[c]){parts.push(FN[c]);seen=c;continue}
  return {ok:false,why:'Letter '+c+' is not a succeeding letter in ISA 5.1'}}
 if(!parts.length)return {ok:false,why:'No function letter after the first letter'};
 if(!mod&&parts.length===1&&parts[0]==='valve')parts=['control valve'];
 var ty=V[first]+(mod?' '+mod:'')+' '+parts.join(' ');
 return {ok:true,area:m[1]||'',loop:m[3],suffix:m[4],type:cap(ty.toLowerCase()),norm:(m[1]?m[1]+'-':'')+L+'-'+m[3]+m[4]}}
function parse(){var lines=$('ii-in').value.split(/\r?\n/),out=[],k=0;
 lines.forEach(function(l){if(!l.trim())return;var f=l.split(',').map(function(x){return x.trim()}),d=decode(f[0]);
  out.push({i:k++,tag:f[0].toUpperCase(),d:d,svc:f[1]||'',pid:f[2]||'',line:f.slice(3).join(', ')})});return out}
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;')}
function run(){rows=parse();var cnt={},loops={},bad=0,dup=0;
 rows.forEach(function(r){var key=r.d.ok?r.d.norm:r.tag;cnt[key]=(cnt[key]||0)+1;if(r.d.ok)loops[r.d.area+'|'+r.d.loop]=1;else bad++});
 rows.forEach(function(r){r.dup=cnt[r.d.ok?r.d.norm:r.tag]>1;if(r.dup)dup++});
 var s=$('ii-s').value,list=rows.slice();
 if(s==='loop')list.sort(function(a,b){var x=a.d.ok?(+a.d.loop):1e12,y=b.d.ok?(+b.d.loop):1e12;return x-y||(a.d.area||'').localeCompare(b.d.area||'')||a.tag.localeCompare(b.tag)||a.i-b.i});
 if(s==='tag')list.sort(function(a,b){return a.tag.localeCompare(b.tag)||a.i-b.i});
 var q=$('ii-f').value.trim().toLowerCase(),h='',no=0;
 list.forEach(function(r){var txt=(r.tag+' '+(r.d.type||'')+' '+r.svc+' '+r.pid+' '+r.line).toLowerCase();if(q&&txt.indexOf(q)<0)return;no++;
  var st=!r.d.ok?'<span class="ii-b x">'+esc(r.d.why)+'</span>':r.dup?'<span class="ii-b w">Duplicate tag</span>':'<span class="ii-b ok">OK</span>';
  h+='<tr class="'+(!r.d.ok?'ii-bad':r.dup?'ii-dup':'')+'"><td>'+no+'</td><td class="ii-tag">'+esc(r.tag)+'</td><td>'+esc(r.d.ok?r.d.type:'')+'</td><td>'+esc(r.svc)+'</td><td>'+esc(r.d.area||'')+'</td><td>'+esc(r.d.ok?r.d.loop+r.d.suffix:'')+'</td><td>'+esc(r.pid)+'</td><td>'+esc(r.line)+'</td><td>'+st+'</td></tr>'});
 $('ii-tab').tBodies[0].innerHTML=h||'<tr><td colspan="9">No instruments match.</td></tr>';
 var nl=Object.keys(loops).length;$('ii-n').textContent=rows.length;$('ii-loops').textContent=nl;$('ii-dup').textContent=dup;$('ii-bad').textContent=bad;
 $('ii-steps').innerHTML=['Read '+rows.length+' non empty lines; text before the first comma is the tag, then service, P&amp;ID and line or equipment',
  'Split each tag into area prefix, letters, loop number and suffix, for example 10 PT 205A gives area 10, letters PT, loop 205, suffix A',
  'First letter gives the measured variable; D, Q, J, K (and FF, SV, SE) are read as modifiers; the remaining letters give the functions, with H, L and M after A or S read as high, low and middle',
  'Found '+nl+' distinct loops, '+dup+' duplicate entries and '+bad+' tags that do not follow ISA 5.1',
  'Sorted '+(s==='loop'?'by loop number':s==='tag'?'by tag':'in the order entered')+'; the CSV export uses the same order'].map(function(x){return '<li>'+x+'</li>'}).join('')}
function csv(){var s=$('ii-s').value,list=[];Array.prototype.forEach.call($('ii-tab').tBodies[0].rows,function(tr){if(tr.cells.length>1)list.push(Array.prototype.map.call(tr.cells,function(td){return td.textContent}))});
 var head=['No.','Tag','Instrument type','Service','Area','Loop','P&ID','Line or equipment','Status'];
 return [head].concat(list).map(function(r){return r.map(function(c){c=String(c);return /[",\n]/.test(c)?'"'+c.replace(/"/g,'""')+'"':c}).join(',')}).join('\r\n')}
$('ii-csv').addEventListener('click',function(){try{var b=new Blob(['﻿'+csv()],{type:'text/csv'}),a=document.createElement('a');a.href=URL.createObjectURL(b);a.download='instrument-index.csv';document.body.appendChild(a);a.click();setTimeout(function(){URL.revokeObjectURL(a.href);a.parentNode.removeChild(a)},500)}catch(e){}});
$('ii-cp').addEventListener('click',function(){var t=csv(),btn=$('ii-cp');function done(){btn.textContent='Copied';setTimeout(function(){btn.textContent='Copy as CSV'},1500)}
 if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(t).then(done,function(){})}else{var ta=document.createElement('textarea');ta.value=t;document.body.appendChild(ta);ta.select();try{document.execCommand('copy');done()}catch(e){}document.body.removeChild(ta)}});
$('ii-clr').addEventListener('click',function(){$('ii-in').value='';run()});
['ii-in','ii-f'].forEach(function(i){$(i).addEventListener('input',run)});$('ii-s').addEventListener('change',run);run();})();''')
