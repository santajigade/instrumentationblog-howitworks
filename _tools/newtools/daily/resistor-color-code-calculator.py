from tools_more import EX
# Sources opened 2026-12-26:
# Wikipedia "Electronic color code" (IEC 60062:2016 table): digits, multipliers (pink x0.001, silver x0.01, gold x0.1),
#   tolerance letters (none 20 M, silver 10 K, gold 5 J, brown 1 F, red 2 G, orange 0.05 W, yellow 0.02 P, green 0.5 D,
#   blue 0.25 C, violet 0.1 B, grey 0.01 L), TCR ppm/K (black 250 U, brown 100 S, red 50 R, orange 15 P, yellow 25 Q,
#   green 20 Z, blue 10 Z, violet 5 M, grey 1 K); example red violet green gold = 2.7 Mohm 5 %; footnotes on older grey 0.05 %
#   (EIA RS 279) and yellow/grey used for 5 %/10 % on some high voltage resistors.
# TE Connectivity "Resistor color codes": 3 band = 20 %, 4 band adds tolerance, 5 band adds a third digit, 6 band adds TCR;
#   example 1K5 5 % = brown green red gold.
T=dict(sec='wire-color-codes',slug='resistor-color-code-calculator',short='4, 5 and 6 band, IEC 60062, value to colours too',
 title='Resistor Color Code Calculator: 4, 5 and 6 Band (IEC 60062)',
 desc='Free resistor color code calculator for 3, 4, 5 and 6 band resistors per IEC 60062: pick the colours to get ohms, tolerance and tempco, or enter a value.',
 h1='Resistor Color Code Calculator',
 intro='Pick the number of bands and the colour of each band to read the resistance, tolerance, minimum and maximum value and temperature coefficient. Or type a value such as 4k7 to get the colour bands. Colours and codes follow IEC 60062.',
 pills=['3, 4, 5 and 6 band','IEC 60062:2016','Value to colours','Tolerance range'],
 test="document.getElementById('rc-v').textContent==='4.7 kΩ' && document.getElementById('rc-t').textContent==='±5 %'",
 css=EX+'''
.ibuc .rc-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:12px}
.ibuc .rc-body{position:relative;height:64px;margin:16px auto 8px;max-width:420px}
.ibuc .rc-lead{position:absolute;top:30px;left:0;right:0;height:4px;background:#9aa3ad}
.ibuc .rc-res{position:absolute;top:6px;bottom:6px;left:15%;right:15%;background:#e8d3a6;border-radius:22px;display:flex;align-items:stretch;justify-content:center;gap:9px;padding:0 22px;border:1px solid #c9b07c}
.ibuc .rc-res i{display:block;width:13px;border-left:1px solid rgba(0,0,0,.25);border-right:1px solid rgba(0,0,0,.25)}
.ibuc .rc-res i.gap{margin-left:16px}
.ibuc .rc-sw{display:inline-block;width:14px;height:14px;border:1px solid #888;border-radius:3px;vertical-align:-2px;margin-right:6px}
.ibuc #rc-tab td{white-space:nowrap}
.ibuc #rc-tab tr.pk td{background:#d2efdc}
.ibuc .rc-w{display:none;background:#fff4e0;color:#7c4a03;border-radius:10px;padding:10px 12px;margin:10px 0;font-weight:600}''',
 tool='''<div class="tl-ex">Examples: <button type="button" data-x="4,yellow,violet,red,gold">4.7 kΩ 5 %</button><button type="button" data-x="4,brown,black,orange,gold">10 kΩ 5 %</button><button type="button" data-x="5,brown,black,black,red,brown">10 kΩ 1 %</button><button type="button" data-x="4,red,violet,green,gold">2.7 MΩ</button><button type="button" data-x="6,orange,orange,black,black,brown,brown">330 Ω 6 band</button><button type="button" data-x="4,brown,black,gold,gold">1 Ω</button></div>
<div class="rc-g"><div class="ibuc-field"><label for="rc-n">Number of bands</label><select id="rc-n"><option value="3">3 band</option><option value="4" selected>4 band</option><option value="5">5 band</option><option value="6">6 band</option></select></div>
<div class="ibuc-field"><label for="rc-in">Or type a value (Ω)</label><input type="text" id="rc-in" placeholder="e.g. 4k7, 220, 1.5M"></div>
<div class="ibuc-field"><label for="rc-go">&nbsp;</label><button type="button" class="tl-btn" id="rc-go">Value to colours</button></div></div>
<div class="rc-body" aria-hidden="true"><div class="rc-lead"></div><div class="rc-res" id="rc-res"></div></div>
<div class="rc-g" id="rc-sel"></div>
<div class="rc-w" id="rc-w"></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Resistance</span><b id="rc-v"></b></div><div class="ibuc-o"><span>Tolerance</span><b id="rc-t"></b></div><div class="ibuc-o"><span>Range (min to max)</span><b id="rc-r"></b></div><div class="ibuc-o"><span>Temperature coefficient</span><b id="rc-tc"></b></div><div class="ibuc-o"><span>IEC 60062 code</span><b id="rc-code"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="rc-steps"></ol></div>
<div class="ibuc-tw"><table class="ibuc-t" id="rc-tab"><thead><tr><th>Colour</th><th>Digit</th><th>Multiplier</th><th>Tolerance</th><th>Temp. coeff.</th></tr></thead><tbody></tbody></table></div>
<p class="tl-small">Read from the end with the bands closest together; the tolerance band is usually set apart by a wider gap. Green rows are the colours used on this resistor.</p>''',
 how='''<h2>How to Read the Resistor Color Code</h2>
<p>Through hole resistors are marked with coloured bands defined in IEC 60062. Hold the resistor so the bands that sit closest together are on the left. The first bands are the significant digits, the next is the multiplier (the power of ten), then comes the tolerance and, on 6 band parts, the temperature coefficient.</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Bands</th><th>Band 1</th><th>Band 2</th><th>Band 3</th><th>Band 4</th><th>Band 5</th><th>Band 6</th></tr></thead><tbody>
<tr><td>3</td><td>digit</td><td>digit</td><td>multiplier</td><td colspan="3">no band: ±20 %</td></tr>
<tr><td>4</td><td>digit</td><td>digit</td><td>multiplier</td><td>tolerance</td><td colspan="2"></td></tr>
<tr><td>5</td><td>digit</td><td>digit</td><td>digit</td><td>multiplier</td><td>tolerance</td><td></td></tr>
<tr><td>6</td><td>digit</td><td>digit</td><td>digit</td><td>multiplier</td><td>tolerance</td><td>temp. coeff.</td></tr>
</tbody></table></div>
<div class="ibuc-fbox">R = (significant digits) &times; multiplier<br>Rmin = R &times; (1 &minus; tolerance &divide; 100), &nbsp; Rmax = R &times; (1 + tolerance &divide; 100)</div>
<p>Digits run from black 0 to white 9 (black, brown, red, orange, yellow, green, blue, violet, grey, white). The multiplier uses the same colours as powers of ten, plus gold &times; 0.1, silver &times; 0.01 and, since IEC 60062:2016, pink &times; 0.001. Tolerance colours are brown 1 %, red 2 %, green 0.5 %, blue 0.25 %, violet 0.1 %, orange 0.05 %, yellow 0.02 %, grey 0.01 %, gold 5 %, silver 10 % and no band 20 %. The temperature coefficient band is given in ppm/K, from black 250 down to grey 1.</p>
<h3>Worked example</h3>
<p>A 4 band resistor reads yellow, violet, red, gold. Yellow = 4 and violet = 7 give 47. Red is the multiplier &times; 100, so R = 47 &times; 100 = 4700 Ω = 4.7 kΩ. Gold is &plusmn;5 %, so the real value can be anywhere from 4.465 kΩ to 4.935 kΩ. The same value on a 5 band precision part is yellow, violet, black, brown with a brown 1 % band: 470 &times; 10 = 4.7 kΩ.</p>
<div class="ibuc-key"><b>Key insight:</b> if you are unsure which end to start from, try both. Gold and silver are never the first band, and only one direction usually gives a value from the standard E series (E12, E24, E96). When in doubt, measure with a multimeter out of circuit.</div>
<p>Older parts may use grey for &plusmn;0.05 % (the earlier EIA RS 279 usage), and some high voltage resistors use yellow and grey in place of gold and silver, so check the maker's data sheet for unusual parts. For other colour codes see the <a href="https://www.instrumentationblog.in/tools/wire-color-codes/three-phase-color-codes-by-country/">three phase wire colour codes</a> and the <a href="https://www.instrumentationblog.in/tools/wire-color-codes/profibus-cable-color-code/">Profibus cable colour code</a>. More electronics tools are in the <a href="https://www.instrumentationblog.in/calculators/electronics/">electronics calculators</a>.</p>''',
 faq=[('What is the colour code of a 4.7k resistor?','Yellow, violet, red and a tolerance band, usually gold for 5 %. On a 5 band resistor it is yellow, violet, black, brown, then the tolerance band.'),
      ('What is the colour code of a 10k resistor?','Brown, black, orange for a 4 band resistor (10 × 1000), then gold for 5 %. A 5 band 1 % part is brown, black, black, red, brown.'),
      ('What does a gold band mean on a resistor?','In the tolerance position gold means ±5 %. In the multiplier position it means × 0.1, so brown, black, gold is 1 Ω.'),
      ('How do you read a 6 band resistor?','The first three bands are digits, the fourth is the multiplier, the fifth the tolerance and the sixth the temperature coefficient in ppm/K, for example brown = 100 ppm/K.'),
      ('Which way do you read a resistor colour code?','Start from the end where the bands are closest to the lead. The tolerance band is usually spaced apart, and gold or silver is never the first band.')],
 ymal=('resistor-color-code-guide','Resistor Color Code Guide: Types, Reading Steps and Applications'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)};
// name, css colour, digit, multiplier exponent, tolerance %, tol letter, TCR ppm/K, TCR letter
var C=[['black','#111',0,0,null,'',250,'U'],['brown','#7b3f12',1,1,1,'F',100,'S'],['red','#d6201f',2,2,2,'G',50,'R'],['orange','#f07c12',3,3,0.05,'W',15,'P'],['yellow','#f3d21b',4,4,0.02,'P',25,'Q'],
['green','#1f9a3a',5,5,0.5,'D',20,'Z'],['blue','#1d4fd8',6,6,0.25,'C',10,'Z'],['violet','#7e3bb6',7,7,0.1,'B',5,'M'],['grey','#8a8f98',8,8,0.01,'L',1,'K'],['white','#fafafa',9,9,null,'',null,''],
['gold','#c9a227',null,-1,5,'J',null,''],['silver','#c0c6cc',null,-2,10,'K',null,''],['pink','#f4a6c1',null,-3,null,'',null,'']];
var BY={};C.forEach(function(c){BY[c[0]]=c});
var KIND={3:['d','d','m'],4:['d','d','m','t'],5:['d','d','d','m','t'],6:['d','d','d','m','t','c']},NAME={d:'Digit',m:'Multiplier',t:'Tolerance',c:'Temp. coeff.'};
var cur={3:['yellow','violet','red'],4:['yellow','violet','red','gold'],5:['yellow','violet','black','brown','brown'],6:['yellow','violet','black','brown','brown','brown']};
function ok(c,k){return k==='d'?c[2]!==null:k==='m'?true:k==='t'?c[4]!==null:c[6]!==null}
function cap(s){return s.charAt(0).toUpperCase()+s.slice(1)}
function fmt(v){var u=[[1e9,'GΩ'],[1e6,'MΩ'],[1e3,'kΩ'],[1,'Ω']];for(var i=0;i<u.length;i++)if(v>=u[i][0])return (+(v/u[i][0]).toPrecision(6))+' '+u[i][1];return (+v.toPrecision(6))+' Ω'}
function pct(p){return (+p.toPrecision(4))+' %'}
function mul(e){return e>=0?'× '+Math.pow(10,e).toLocaleString('en-US'):'× '+(+Math.pow(10,e).toFixed(3))}
function sel(){var n=$('rc-n').value,k=KIND[n];
 $('rc-sel').innerHTML=k.map(function(t,i){return '<div class="ibuc-field"><label for="rc-b'+i+'">Band '+(i+1)+': '+NAME[t]+'</label><select id="rc-b'+i+'">'+C.filter(function(c){return ok(c,t)}).map(function(c){return '<option value="'+c[0]+'">'+cap(c[0])+'</option>'}).join('')+'</select></div>'}).join('');
 k.forEach(function(t,i){$('rc-b'+i).value=cur[n][i];$('rc-b'+i).addEventListener('change',function(){cur[n][i]=this.value;calc()})})}
function calc(){var n=$('rc-n').value,k=KIND[n],b=cur[n],st=[],dg='',e=0,tol=20,tl='M',tc=null,used={};
 k.forEach(function(t,i){var c=BY[b[i]];used[c[0]]=1;if(t==='d')dg+=c[2];if(t==='m')e=c[3];if(t==='t'){tol=c[4];tl=c[5]}if(t==='c')tc=c});
 var R=parseInt(dg,10)*Math.pow(10,e);R=+R.toPrecision(12);
 st.push('Digit bands: '+k.map(function(t,i){return t==='d'?cap(b[i])+' = '+BY[b[i]][2]:null}).filter(Boolean).join(', ')+' give '+dg);
 st.push('Multiplier band: '+cap(b[k.indexOf('m')])+' = '+mul(e));
 st.push('R = '+dg+' '+mul(e)+' = '+(+R.toPrecision(12)).toLocaleString('en-US',{maximumFractionDigits:3})+' Ω = '+fmt(R));
 if(n==='3')st.push('No tolerance band, so the tolerance is ±20 %');else st.push('Tolerance band: '+cap(b[k.indexOf('t')])+' = ±'+pct(tol)+' (letter '+tl+')');
 var lo=R*(1-tol/100),hi=R*(1+tol/100);st.push('Range: '+fmt(R)+' × (1 ∓ '+tol/100+') = '+fmt(lo)+' to '+fmt(hi));
 if(tc)st.push('Temperature coefficient band: '+cap(tc[0])+' = '+tc[6]+' ppm/K');
 $('rc-v').textContent=fmt(R);$('rc-t').textContent='±'+pct(tol);$('rc-r').textContent=fmt(lo)+' to '+fmt(hi);$('rc-tc').textContent=tc?tc[6]+' ppm/K':'not marked';
 var code=R<1000?(+R.toPrecision(6)).toString().replace('.','R'):R<1e6?(+(R/1e3).toPrecision(6)).toString().replace('.','K'):R<1e9?(+(R/1e6).toPrecision(6)).toString().replace('.','M'):(+(R/1e9).toPrecision(6)).toString().replace('.','G');
 if(!/[RKMG]/.test(code))code+=R<1000?'R':R<1e6?'K':R<1e9?'M':'G';$('rc-code').textContent=code+' '+tl;
 $('rc-res').innerHTML=k.map(function(t,i){return '<i class="'+(t==='t'?'gap':'')+'" style="background:'+BY[b[i]][1]+'" title="'+cap(b[i])+'"></i>'}).join('');
 $('rc-steps').innerHTML=st.map(function(s){return '<li>'+s+'</li>'}).join('');
 $('rc-tab').tBodies[0].innerHTML=C.map(function(c){return '<tr'+(used[c[0]]?' class="pk"':'')+'><td><span class="rc-sw" style="background:'+c[1]+'"></span>'+cap(c[0])+'</td><td>'+(c[2]===null?'':c[2])+'</td><td>'+mul(c[3])+'</td><td>'+(c[4]===null?'':'±'+pct(c[4])+' ('+c[5]+')')+'</td><td>'+(c[6]===null?'':c[6]+' ppm/K ('+c[7]+')')+'</td></tr>'}).join('')+'<tr><td>None</td><td></td><td></td><td>±20 % (M)</td><td></td></tr>'}
function parse(s){s=s.replace(/\s|Ω|ohms?/gi,'');var m=s.match(/^(\d*)([.,rRkKmMgG])?(\d*)$/);if(!m||(!m[1]&&!m[3]))return NaN;
 var u=(m[2]||'').toLowerCase(),f={r:1,'.':1,',':1,k:1e3,m:1e6,g:1e9}[u]||1;return parseFloat((m[1]||'0')+'.'+(m[3]||'0'))*f}
function toColours(){var R=parse($('rc-in').value),n=$('rc-n').value,k=KIND[n],nd=k.filter(function(t){return t==='d'}).length;$('rc-w').style.display='none';
 if(!(R>0)){$('rc-w').textContent='Type a value above zero, such as 4k7, 220 or 1.5M.';$('rc-w').style.display='';return}
 var e=Math.floor(Math.log(R)/Math.LN10+1e-9)-(nd-1),mt=Math.round(R/Math.pow(10,e));if(mt>=Math.pow(10,nd)){e++;mt=Math.round(R/Math.pow(10,e))}
 if(Math.abs(mt*Math.pow(10,e)-R)>R*1e-9){$('rc-w').textContent='This value needs more than '+nd+' significant digits. Pick '+(nd===2?'5 or 6 bands':'a standard value')+'.';$('rc-w').style.display='';return}
 if(e<-3||e>9){$('rc-w').textContent='This value is outside the range the colour code can show.';$('rc-w').style.display='';return}
 var ds=String(mt);while(ds.length<nd)ds='0'+ds;var mc=C.filter(function(c){return c[3]===e})[0][0],j=0;
 k.forEach(function(t,i){if(t==='d'){cur[n][i]=C[+ds.charAt(j++)][0]}else if(t==='m')cur[n][i]=mc});sel();calc()}
function preset(b){var v=b.getAttribute('data-x').split(',');$('rc-n').value=v[0];cur[v[0]]=v.slice(1);$('rc-w').style.display='none';sel();calc()}
Array.prototype.forEach.call(document.querySelectorAll('#tl-app .tl-ex button'),function(b){b.addEventListener('click',function(){preset(b)})});
$('rc-n').addEventListener('change',function(){sel();calc()});$('rc-go').addEventListener('click',toColours);$('rc-in').addEventListener('keydown',function(ev){if(ev.keyCode===13)toColours()});
sel();calc();})();''')
