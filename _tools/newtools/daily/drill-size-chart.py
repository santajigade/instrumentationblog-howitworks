from tools_logic import CSS
import json
from fractions import Fraction
# Number (wire gauge) 1 to 80 and letter A to Z drill diameters in inch, copied from Wikipedia "Drill bit sizes"
# gauge table (ASME B94.11M series). Fractional 1/64 to 1 in by 64ths (ANSI B94.11M jobber range).
# Metric twist drill series per BS 328 rules quoted on the same page: 1.0 to 2.95 mm in 0.05 mm, 3.0 to 13.9 mm in 0.1 mm,
# 14 to 25 mm in 0.25 mm.
NUM=[.228,.221,.213,.209,.2055,.204,.201,.199,.196,.1935,.191,.189,.185,.182,.180,.177,.173,.1695,.166,.161,
.159,.157,.154,.152,.1495,.147,.144,.1405,.136,.1285,.120,.116,.113,.111,.110,.1065,.104,.1015,.0995,.098,
.096,.0935,.089,.086,.082,.081,.0785,.076,.073,.070,.067,.0635,.0595,.055,.052,.0465,.043,.042,.041,.040,
.039,.038,.037,.036,.035,.033,.032,.031,.0292,.028,.026,.025,.024,.0225,.021,.020,.018,.016,.0145,.0135]
LET=[.234,.238,.242,.246,.250,.257,.261,.266,.272,.277,.281,.290,.295,.302,.316,.323,.332,.339,.348,.358,.368,.377,.386,.397,.404,.413]
assert len(NUM)==80 and len(LET)==26
assert all(NUM[i]>NUM[i+1] for i in range(79)) and all(LET[i]<LET[i+1] for i in range(25))
R=[]  # [name, type, inch]
for i,v in enumerate(NUM): R.append(['No. %d'%(i+1),'Number',v])
for i,v in enumerate(LET): R.append([chr(65+i),'Letter',v])
for k in range(1,65):
    f=Fraction(k,64); n='1' if f==1 else '%d/%d'%(f.numerator,f.denominator)
    R.append([n+' in','Fraction',k/64])
mets=[x/100 for x in range(100,300,5)]+[x/10 for x in range(30,140)]+[x/100 for x in range(1400,2501,25)]
for m in mets: R.append([('%g'%m)+' mm','Metric',m/25.4])
R.sort(key=lambda r:(r[2],r[1]))
DATA=json.dumps([[r[0],r[1],round(r[2],6)] for r in R])

T=dict(sec='thread-charts',slug='drill-size-chart',short='Number, letter, fractional and metric drills with decimal finder',
 title='Drill Size Chart: Number, Letter, Fractional, Metric Decimal',
 desc='Free drill size chart: number 1 to 80, letter A to Z, fractional and metric drills with decimal inch and mm, plus a finder for the closest drill size.',
 h1='Drill Size Chart (Number, Letter, Fractional, Metric)',
 intro='Type any drill size, such as No. 7, F, 17/64 or 6.5 mm, to get its decimal inch and mm diameter. Enter a dimension you need to drill and the finder lists the closest number, letter, fractional and metric drills. The full drill size chart below is sorted by diameter and searchable.',
 pills=['80 number drills','26 letter drills','Fractional and metric','Closest drill finder'],
 test="document.getElementById('dr-in').textContent==='0.2010 in' && document.getElementById('dr-mm').textContent==='5.105 mm' && document.getElementById('dr-best').textContent.indexOf('F ')===0 && document.getElementById('dr-bm').textContent.indexOf('6.5 mm')===0 && document.querySelector('#dr-tab tr.pk td').textContent==='No. 7'",
 css=CSS+'''
.ibuc .dr-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:12px}
.ibuc #dr-tab td,.ibuc #dr-tab th{white-space:nowrap;text-align:center}
.ibuc #dr-tab tr.pk td{background:#d2efdc;font-weight:700}
.ibuc #dr-tab tr.nb td{background:#fff4e0}
.ibuc #dr-tab tbody tr{cursor:pointer}
.ibuc .dr-sc{max-height:460px;overflow:auto}
.ibuc #dr-tab thead th{position:sticky;top:0;z-index:1}
.ibuc .dr-h{font-weight:700;margin:16px 0 6px}''',
 tool='''<div class="tl-ex">Examples: <button type="button" data-d="7">No. 7</button><button type="button" data-d="F">F</button><button type="button" data-d="29">No. 29</button><button type="button" data-d="17/64">17/64</button><button type="button" data-d="8.5 mm">8.5 mm</button></div>
<div class="dr-g"><div class="ibuc-field"><label for="dr-d">Drill size (number, letter, fraction or mm)</label><input type="text" id="dr-d" value="No. 7" autocomplete="off" placeholder="for example 7, F, 1/4, 6.5 mm"></div></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Decimal inch</span><b id="dr-in"></b></div><div class="ibuc-o main"><span>Millimetres</span><b id="dr-mm"></b></div><div class="ibuc-o"><span>Series</span><b id="dr-se"></b></div><div class="ibuc-o"><span>Next size down and up</span><b id="dr-nx"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="dr-steps"></ol></div>
<p class="dr-h">Find the closest drill to a dimension</p>
<div class="dr-g"><div class="ibuc-field"><label for="dr-u">Unit</label><select id="dr-u"><option value="mm" selected>mm</option><option value="in">inch</option></select></div>
<div class="ibuc-field"><label for="dr-v">Hole diameter needed</label><input type="number" id="dr-v" value="6.5" min="0" step="any"></div></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Closest inch series drill</span><b id="dr-best"></b></div><div class="ibuc-o main"><span>Closest metric drill</span><b id="dr-bm"></b></div><div class="ibuc-o"><span>Other close sizes</span><b id="dr-alt"></b></div></div>
<div class="ibuc-field"><label for="dr-q">Search the table (size name, inch or mm)</label><input type="text" id="dr-q" placeholder="for example 0.25 or 6.3" autocomplete="off"></div>
<div class="ibuc-tw dr-sc"><table class="ibuc-t" id="dr-tab"><thead><tr><th>Drill</th><th>Series</th><th>Inch</th><th>mm</th></tr></thead><tbody></tbody></table></div>
<p class="tl-small">Nominal diameters, sorted smallest to largest. Click a row to load it. mm = inch x 25.4. Metric list follows the BS 328 twist drill steps from 1 to 25 mm. A drilled hole is usually a little larger than the drill.</p>''',
 how='''<h2>How the Drill Size Chart Works</h2>
<p>Four drill size systems are in daily use. Number (wire gauge) drills run from No. 1, the largest at 0.228 in, down to No. 80 at 0.0135 in. Letter drills run the other way, from A at 0.234 in up to Z at 0.413 in. Fractional drills step in 1/64 in from 1/64 to 1 in, and metric drills are sized directly in millimetres. The number and letter series fill the gaps between fractional sizes, which is why a shop drill index often has all of them.</p>
<p>The number and letter diameters come from the inch twist drill standard ASME B94.11M, which also sets the jobber length fractional range of 1/64 to 1 in in 1/64 in steps. Metric twist drills follow British Standard BS 328: 0.05 mm steps from 1.0 to 2.95 mm, 0.1 mm steps from 3.0 to 13.9 mm and 0.25 mm steps from 14 to 25 mm.</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Series</th><th>Range</th><th>Inch</th><th>mm</th><th>Step</th></tr></thead><tbody>
<tr><td>Number</td><td>No. 80 to No. 1</td><td>0.0135 to 0.228</td><td>0.343 to 5.791</td><td>uneven, bigger number is smaller</td></tr>
<tr><td>Letter</td><td>A to Z</td><td>0.234 to 0.413</td><td>5.944 to 10.49</td><td>uneven, Z is largest</td></tr>
<tr><td>Fractional</td><td>1/64 to 1 in</td><td>0.0156 to 1.000</td><td>0.397 to 25.400</td><td>1/64 in</td></tr>
<tr><td>Metric (BS 328)</td><td>1 to 25 mm</td><td>0.0394 to 0.984</td><td>1.00 to 25.00</td><td>0.05, 0.1 or 0.25 mm</td></tr>
</tbody></table></div>
<div class="ibuc-fbox">mm = inch x 25.4<br>inch = mm / 25.4<br>fraction to decimal: 17/64 = 17 / 64 = 0.2656 in</div>
<h3>Worked example</h3>
<p>Look up a No. 7 drill. The number series table gives 0.2010 in. Converting, 0.201 x 25.4 = 5.105 mm. The next smaller inch series drill is No. 8 at 0.1990 in and the next larger is 13/64 in at 0.2031 in, so No. 7 sits between two fractional sizes, which is exactly the gap number drills exist to fill.</p>
<p>Now say a drawing calls for a 6.5 mm hole and you only have inch drills. 6.5 / 25.4 = 0.2559 in. The closest inch series drill is letter F at 0.2570 in (6.528 mm), only 0.028 mm larger, while 1/4 in (6.350 mm) would be 0.150 mm small. In a metric shop you would simply use the 6.5 mm drill. The tool above shows both results by default.</p>
<div class="ibuc-key"><b>Key insight:</b> overlaps are real. Letter E and 1/4 in are both exactly 0.250 in, and 1/16 in (0.0625 in) is almost the same as No. 52 (0.0635 in). When a drawing gives a decimal size, pick the drill by its decimal value, not by the series you happen to have open.</div>
<h3>Choosing a drill for a thread or a fitting</h3>
<p>Tap drills and clearance holes are usually given as a number, letter or fraction, so you often need this chart and a thread chart together. Check the thread first in the <a href="https://www.instrumentationblog.in/tools/thread-charts/unc-unf-thread-chart/">UNC UNF thread chart</a> or the <a href="https://www.instrumentationblog.in/tools/thread-charts/metric-thread-chart/">metric thread chart</a>, then use the finder here to see the decimal size and the nearest drill you have on the shelf. For pipe threads on instrument fittings see the <a href="https://www.instrumentationblog.in/tools/thread-charts/npt-thread-chart/">NPT thread chart</a>.</p>
<p>Remember that a twist drill usually cuts a hole slightly oversize, more so in soft material or with a worn or badly sharpened point. For a precise fit, drill undersize and ream to the final diameter.</p>''',
 faq=[('What size is a No. 7 drill?','0.2010 in, which is 5.105 mm. It sits between No. 8 (0.1990 in) and 13/64 in (0.2031 in).'),
      ('Which drill is bigger, No. 1 or No. 80?','No. 1. Number drills get smaller as the number rises: No. 1 is 0.228 in and No. 80 is 0.0135 in.'),
      ('What is the size of an F drill?','Letter F is 0.257 in, which is 6.528 mm. It is the closest inch series drill to 6.5 mm.'),
      ('Is a letter E drill the same as 1/4 inch?','Yes. Letter E and 1/4 in are both 0.250 in (6.350 mm).'),
      ('How do I convert a fractional drill size to mm?','Divide the fraction to get inches, then multiply by 25.4. For 17/64: 17 / 64 = 0.2656 in, and 0.2656 x 25.4 = 6.747 mm.')],
 ymal=('material-take-off-mto-guide','Material Take Off Guide: 7 Essential MTO Components'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},R='''+DATA+r''';
function i4(x){return x.toFixed(4)}function mm(x){return (Math.round(x*25400)/1000).toFixed(3)}
function key(s){s=String(s).trim().replace(/\s+/g,' ');var u=s.toUpperCase().replace(/^(NO\.?|#)\s*/,'');
 if(/^\d{1,2}$/.test(u)&&+u>=1&&+u<=80)return 'No. '+(+u);
 if(/^[A-Z]$/.test(u))return u;
 var m=u.match(/^(\d+(?:\.\d+)?)\s*MM$/);if(m)return (+m[1])+' mm';
 m=u.match(/^(\d+)\s*\/\s*(\d+)(\s*(IN|INCH|"))?$/);if(m){var a=+m[1],b=+m[2],g=function(x,y){return y?g(y,x%y):x},k=g(a,b);return (b/k===1?(a/k)+'':(a/k)+'/'+(b/k))+' in'}
 if(/^1(\s*(IN|INCH|"))?$/.test(u))return '1 in';
 return s}
function find(k){for(var i=0;i<R.length;i++)if(R[i][0]===k)return i;return -1}
var cur=-1,nb={};
function show(){var k=key($('dr-d').value),i=find(k),st=[];cur=i;
 if(i<0){['dr-in','dr-mm','dr-se','dr-nx'].forEach(function(x){$(x).textContent='n/a'});$('dr-steps').innerHTML='<li>No drill called '+k+' in the chart. Try No. 1 to No. 80, A to Z, a fraction such as 17/64, or a metric size such as 6.5 mm.</li>';table();return}
 var r=R[i];$('dr-in').textContent=i4(r[2])+' in';$('dr-mm').textContent=mm(r[2])+' mm';$('dr-se').textContent=r[1]+' series';
 var met=r[1]==='Metric',dn=null,up=null,j;for(j=i-1;j>=0;j--)if((R[j][1]==='Metric')===met){dn=R[j];break}for(j=i+1;j<R.length;j++)if((R[j][1]==='Metric')===met){up=R[j];break}$('dr-nx').textContent=(dn?dn[0]+' ('+i4(dn[2])+')':'none')+' / '+(up?up[0]+' ('+i4(up[2])+')':'none');
 if(r[1]==='Metric'){st.push(r[0]+' is a metric drill: diameter '+r[0]);st.push('Inch = '+r[0].replace(' mm','')+' / 25.4 = '+i4(r[2])+' in')}
 else if(r[1]==='Fraction'){st.push(r[0]+' as a decimal: '+r[0].replace(' in','')+' = '+i4(r[2])+' in');st.push('mm = '+i4(r[2])+' x 25.4 = '+mm(r[2])+' mm')}
 else{st.push(r[0]+' from the '+r[1].toLowerCase()+' drill table (ASME B94.11M): '+i4(r[2])+' in');st.push('mm = '+i4(r[2])+' x 25.4 = '+mm(r[2])+' mm')}
 st.push('Next '+(met?'metric':'inch series')+' sizes down and up: '+$('dr-nx').textContent);
 $('dr-steps').innerHTML=st.map(function(x){return '<li>'+x+'</li>'}).join('');table();
 var pk=document.querySelector('#dr-tab tr.pk'),bx=document.querySelector('#tl-app .dr-sc');if(pk&&bx)bx.scrollTop=Math.max(0,pk.offsetTop-120)}
function lab(r){return r[0]+' ('+i4(r[2])+' in, '+mm(r[2])+' mm)'}
function match(){var u=$('dr-u').value,v=+$('dr-v').value,x=u==='mm'?v/25.4:v;nb={};
 if(!(x>0)){$('dr-best').textContent='Enter a diameter';$('dr-bm').textContent='';$('dr-alt').textContent='';table();return}
 var s=R.map(function(r,i){return {i:i,e:Math.abs(r[2]-x)}}).sort(function(a,b){return a.e-b.e});
 var inch=s.filter(function(o){return R[o.i][1]!=='Metric'}),met=s.filter(function(o){return R[o.i][1]==='Metric'});
 $('dr-best').textContent=lab(R[inch[0].i]);$('dr-bm').textContent=lab(R[met[0].i]);
 $('dr-alt').textContent=inch.slice(1,3).map(function(o){return R[o.i][0]+' ('+i4(R[o.i][2])+')'}).join(', ');
 [inch[0],met[0]].forEach(function(o){nb[o.i]=1});table()}
function table(){var q=$('dr-q').value.trim().toLowerCase(),h='';
 R.forEach(function(r,i){if(q&&r[0].toLowerCase().indexOf(q)<0&&i4(r[2]).indexOf(q)<0&&mm(r[2]).indexOf(q)<0)return;
  h+='<tr data-i="'+i+'"'+(i===cur?' class="pk"':(nb[i]?' class="nb"':''))+'><td>'+r[0]+'</td><td>'+r[1]+'</td><td>'+i4(r[2])+'</td><td>'+mm(r[2])+'</td></tr>'});
 $('dr-tab').tBodies[0].innerHTML=h||'<tr><td colspan="4">No size matches</td></tr>'}
$('dr-d').addEventListener('input',show);$('dr-q').addEventListener('input',table);
['dr-u','dr-v'].forEach(function(k){$(k).addEventListener('input',match);$(k).addEventListener('change',match)});
[].forEach.call(document.querySelectorAll('#tl-app .tl-ex button'),function(b){b.addEventListener('click',function(){$('dr-d').value=b.getAttribute('data-d');show()})});
$('dr-tab').addEventListener('click',function(e){var tr=e.target.closest('tr');if(tr&&tr.getAttribute('data-i')){$('dr-d').value=R[+tr.getAttribute('data-i')][0];show()}});
match();show();})();''')
