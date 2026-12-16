from tools_more import EX
import json
# Sources opened 2026-12-16:
#  simplybearings.co.uk "ISO 286 Limits and Fits reference" (ISO 286 2 shaft and hole deviation tables, micrometres):
#   f7, g6, h6, k6, n6, p6, H7, H8 for 11 size bands from 3 to 6 up to 315 to 355 mm. All 88 values match the data below.
#  engineersedge.com preferred metric fits ISO 286 (names of preferred hole basis fits).
#  The bands up to 3 mm and 355 to 500 mm were checked against the ISO 286 1 formulas
#  (i = 0.45 D^(1/3) + 0.001 D, IT6 = 10i, IT7 = 16i, IT8 = 25i, f = 5.5 D^0.41, g = 2.5 D^0.34, n = 5 D^0.34, k = 0.6 D^(1/3)).
B=[3,6,10,18,30,50,80,120,180,250,315,400,500]
IT={6:[6,8,9,11,13,16,19,22,25,29,32,36,40],7:[10,12,15,18,21,25,30,35,40,46,52,57,63],8:[14,18,22,27,33,39,46,54,63,72,81,89,97]}
FD={'f':[-6,-10,-13,-16,-20,-25,-30,-36,-43,-50,-56,-62,-68],'g':[-2,-4,-5,-6,-7,-9,-10,-12,-14,-15,-17,-18,-20],'h':[0]*13,
'k':[0,1,1,1,2,2,2,3,3,4,4,4,5],'n':[4,8,10,12,15,17,20,23,27,31,34,37,40],'p':[6,12,15,18,22,26,32,37,43,50,56,62,68]}
DATA=json.dumps(dict(B=B,IT={str(k):v for k,v in IT.items()},FD=FD))

T=dict(sec='mechanical-charts',slug='iso-tolerance-fits-calculator',short='ISO 286 H7/g6, H7/k6, H7/p6, H8/f7 limits and clearance',
 title='ISO Tolerance and Fits Calculator: H7/g6, H7/k6, H7/p6 Limits',
 desc='ISO tolerance and fits calculator to ISO 286: enter a size from 1 to 500 mm and a fit like H7/g6 to get hole and shaft limits, clearance or interference.',
 h1='ISO Tolerance and Fits Calculator',
 intro='Enter the nominal diameter, pick the hole and shaft tolerance classes or a preferred fit, and get the hole and shaft limits in mm, the maximum and minimum clearance or interference, and the fit type. The table below shows the same fit for every ISO 286 size band.',
 pills=['ISO 286 1 and 286 2','1 to 500 mm','Hole basis fits','Clearance or interference'],
 test="document.getElementById('if-type').textContent==='Clearance fit' && document.getElementById('if-hole').textContent==='25.000 to 25.021 mm' && document.getElementById('if-shaft').textContent==='24.980 to 24.993 mm' && document.getElementById('if-max').textContent==='+0.041 mm clearance' && document.getElementById('if-min').textContent==='+0.007 mm clearance' && document.querySelector('#if-tab tr.pk td').textContent==='18 to 30'",
 css=EX+'''
.ibuc #if-tab td,.ibuc #if-tab th{text-align:center;white-space:nowrap}
.ibuc #if-tab tbody tr{cursor:pointer}
.ibuc .if-bar{display:block;width:100%;height:auto;background:#fff;border:1px solid var(--b);border-radius:12px;margin-top:12px}''',
 tool='''<div class="tl-ex">Preferred fits: <button type="button" data-f="H7,g6">H7/g6 sliding</button><button type="button" data-f="H7,h6">H7/h6 locational</button><button type="button" data-f="H7,k6">H7/k6 transition</button><button type="button" data-f="H7,n6">H7/n6 transition</button><button type="button" data-f="H7,p6">H7/p6 press</button><button type="button" data-f="H8,f7">H8/f7 running</button></div>
<div class="g2"><div class="ibuc-field"><label for="if-d">Nominal size (mm)</label><input type="number" id="if-d" value="25" min="1" max="500" step="any"></div>
<div class="ibuc-field"><label for="if-h">Hole class</label><select id="if-h"><option value="H6">H6</option><option value="H7" selected>H7</option><option value="H8">H8</option></select></div>
<div class="ibuc-field"><label for="if-s">Shaft class</label><select id="if-s"><option>f6</option><option>f7</option><option>f8</option><option>g6</option><option>g7</option><option>h6</option><option>h7</option><option>h8</option><option>k6</option><option>n6</option><option>p6</option></select></div></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Fit type</span><b id="if-type"></b></div><div class="ibuc-o"><span>Hole limits</span><b id="if-hole"></b></div><div class="ibuc-o"><span>Shaft limits</span><b id="if-shaft"></b></div><div class="ibuc-o"><span>Loosest condition</span><b id="if-max"></b></div><div class="ibuc-o"><span>Tightest condition</span><b id="if-min"></b></div><div class="ibuc-o"><span>Deviations (µm)</span><b id="if-dev"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="if-steps"></ol></div>
<svg class="if-bar" id="if-svg" viewBox="0 0 640 170" role="img" aria-label="Tolerance zones of the hole and shaft"></svg>
<div class="ibuc-tw"><table class="ibuc-t" id="if-tab"><thead><tr><th>Size band (mm)</th><th>Hole (µm)</th><th>Shaft (µm)</th><th>Max clearance (µm)</th><th>Min clearance (µm)</th><th>Fit</th></tr></thead><tbody></tbody></table></div>
<p class="tl-small">Size bands are "over" the lower value "up to and including" the upper one. Negative clearance means interference. Values in micrometres (µm), 1000 µm = 1 mm. Data: ISO 286 2 tables, checked against the ISO 286 1 formulas.</p>''',
 how='''<h2>How ISO Limits and Fits Work</h2>
<p>ISO 286 gives every hole and shaft a tolerance class made of a letter and a number. The letter sets the fundamental deviation, which is how far the tolerance zone sits from the nominal size. Capital letters are holes and small letters are shafts. The number is the IT grade, which sets the width of the zone. A fit such as H7/g6 joins a hole class and a shaft class with the same nominal size.</p>
<p>In the hole basis system the hole is always H, so its lower limit equals the nominal size and its upper limit is the nominal size plus the IT tolerance. The shaft letter then decides whether the parts slide, locate or press together. Hole basis is the usual choice because reamers and plug gauges come in standard H sizes.</p>
<div class="ibuc-fbox">Hole H: EI = 0, ES = IT grade<br>Shafts f, g, h: es = fundamental deviation, ei = es minus IT<br>Shafts k, n, p: ei = fundamental deviation, es = ei plus IT<br>Max clearance = ES minus ei, Min clearance = EI minus es</div>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Fit</th><th>Type</th><th>Typical use</th></tr></thead><tbody>
<tr><td>H8/f7</td><td>Clearance</td><td>Running fit for shafts in plain bearings at moderate speed</td></tr>
<tr><td>H7/g6</td><td>Clearance</td><td>Sliding fit, close running with accurate location</td></tr>
<tr><td>H7/h6</td><td>Clearance</td><td>Locational fit, parts assembled by hand and located snugly</td></tr>
<tr><td>H7/k6</td><td>Transition</td><td>Accurate location, gears and couplings on keyed shafts</td></tr>
<tr><td>H7/n6</td><td>Transition</td><td>Tighter location where a small interference is allowed</td></tr>
<tr><td>H7/p6</td><td>Interference</td><td>Locational press fit, bushes pressed into housings</td></tr>
</tbody></table></div>
<h3>Worked example</h3>
<p>Take a 25 mm H7/g6 fit. 25 mm lies in the band over 18 up to 30 mm. IT7 there is 21 µm, so the hole is 25.000 to 25.021 mm. The g deviation is minus 7 µm and IT6 is 13 µm, so the shaft runs from minus 20 to minus 7 µm, which is 24.980 to 24.993 mm. The largest gap is 21 plus 20 = 41 µm and the smallest is 0 plus 7 = 7 µm. Both are positive, so H7/g6 is a clearance fit at this size.</p>
<p>The same steps on H7/p6 at 25 mm give a hole of 0 to plus 21 µm and a shaft of plus 22 to plus 35 µm, so the interference is between 1 and 35 µm.</p>
<div class="ibuc-key"><b>Key insight:</b> a fit keeps its character across sizes, but the numbers grow with diameter. Always read the limits for your own size band rather than reusing a value from another job.</div>
<h3>Fits in instrumentation work</h3>
<p>Fits matter when you fit a bearing on a pump or agitator shaft, press a thermowell bush, locate a coupling on a valve actuator stem or machine a mounting spigot for a flowmeter. For seals in the same assembly, see the <a href="https://www.instrumentationblog.in/tools/mechanical-charts/o-ring-size-chart/">O Ring size chart</a>, and for material checks use the <a href="https://www.instrumentationblog.in/tools/mechanical-charts/hardness-conversion-chart/">hardness conversion chart</a>. Thread sizes are in the <a href="https://www.instrumentationblog.in/tools/thread-charts/metric-thread-chart/">metric thread chart</a>.</p>''',
 faq=[('What does H7/g6 mean?','H7 is the hole class: deviation H (lower limit at nominal size) with IT grade 7. g6 is the shaft class: deviation g, slightly under size, with IT grade 6. Together they make a close sliding clearance fit.'),
      ('What is the tolerance of H7 for a 25 mm hole?','Plus 0.021 mm and 0 mm, so the hole may be 25.000 to 25.021 mm (ISO 286 2, band over 18 up to 30 mm).'),
      ('Is H7/k6 an interference fit?','No, it is a transition fit. Depending on the actual sizes it can give a small clearance or a small interference, which suits accurate location of gears and couplings.'),
      ('What is the difference between hole basis and shaft basis?','In hole basis the hole is always H and the shaft letter changes the fit. In shaft basis the shaft is always h and the hole letter changes. Hole basis is more common because standard reamers make H holes.'),
      ('What is an IT grade?','The International Tolerance grade sets the width of the tolerance zone for a size band. Lower numbers are tighter: IT6 at 25 mm is 13 µm, IT7 is 21 µm and IT8 is 33 µm.')],
 ymal=('bently-nevada-3500-machinery-protection','Bently Nevada 3500: Rack, Probe Loop and Gap Calculator'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},D='''+DATA+''';
var LO=[0].concat(D.B.slice(0,-1));
function band(d){for(var i=0;i<D.B.length;i++)if(d<=D.B[i])return i;return -1}
function hole(c,i){var g=+c.charAt(1),t=D.IT[g][i];return [t,0]}
function shaft(c,i){var l=c.charAt(0),g=+c.charAt(1),t=D.IT[g][i],f=D.FD[l][i];return ('fgh'.indexOf(l)>=0)?[f,f-t]:[f+t,f]}
function sg(v){return (v>0?'+':v<0?'−':'')+Math.abs(v)}
function mm(v){return (v/1000).toFixed(3)}
function kind(mx,mn){return mn>=0?'Clearance fit':(mx<=0?'Interference fit':'Transition fit')}
function cl(v){return (v>=0?'+':'−')+mm(Math.abs(v))+' mm '+(v>=0?'clearance':'interference')}
function draw(){var d=parseFloat($('if-d').value),h=$('if-h').value,s=$('if-s').value,tb=$('if-tab').tBodies[0],i=band(d),r='';
 for(var j=0;j<D.B.length;j++){var H=hole(h,j),S=shaft(s,j),a=H[0]-S[1],b=H[1]-S[0];
  r+='<tr data-d="'+D.B[j]+'" class="'+(j===i?'pk':'')+'"><td>'+(j?LO[j]:1)+' to '+D.B[j]+'</td><td>'+sg(H[0])+' / '+sg(H[1])+'</td><td>'+sg(S[0])+' / '+sg(S[1])+'</td><td>'+sg(a)+'</td><td>'+sg(b)+'</td><td>'+kind(a,b).replace(' fit','')+'</td></tr>'}
 tb.innerHTML=r;
 Array.prototype.forEach.call(tb.rows,function(tr){tr.addEventListener('click',function(){$('if-d').value=tr.getAttribute('data-d');draw()})});
 if(!(d>0)||i<0){['if-type','if-hole','if-shaft','if-max','if-min','if-dev'].forEach(function(k){$(k).textContent='—'.replace('—','')});$('if-type').textContent='Enter 1 to 500 mm';$('if-steps').innerHTML='';$('if-svg').innerHTML='';return}
 var H=hole(h,i),S=shaft(s,i),mx=H[0]-S[1],mn=H[1]-S[0],k=kind(mx,mn),dn=d*1000;
 $('if-type').textContent=k;
 $('if-hole').textContent=mm(dn+H[1])+' to '+mm(dn+H[0])+' mm';
 $('if-shaft').textContent=mm(dn+S[1])+' to '+mm(dn+S[0])+' mm';
 $('if-max').textContent=cl(mx);$('if-min').textContent=cl(mn);
 $('if-dev').textContent=h+' '+sg(H[0])+'/'+sg(H[1])+', '+s+' '+sg(S[0])+'/'+sg(S[1]);
 var it=D.IT[+h.charAt(1)][i],its=D.IT[+s.charAt(1)][i],l=s.charAt(0),f=D.FD[l][i];
 $('if-steps').innerHTML=['Size '+d+' mm is in the ISO 286 band over '+LO[i]+' up to '+D.B[i]+' mm'+(i===0?' (sizes up to 3 mm)':''),
  'Hole '+h+': IT'+h.charAt(1)+' = '+it+' µm, lower deviation EI = 0, so the hole is 0 to '+sg(it)+' µm',
  'Shaft '+s+': IT'+s.charAt(1)+' = '+its+' µm, fundamental deviation '+l+' = '+sg(f)+' µm, so the shaft is '+sg(S[1])+' to '+sg(S[0])+' µm',
  'Max clearance = ES minus ei = '+H[0]+' minus ('+sg(S[1])+') = '+sg(mx)+' µm',
  'Min clearance = EI minus es = 0 minus ('+sg(S[0])+') = '+sg(mn)+' µm',
  k+(k==='Transition fit'?': one limit gives clearance, the other interference':(k==='Clearance fit'?': both limits leave a gap':': the shaft is always larger than the hole'))].map(function(x){return '<li>'+x+'</li>'}).join('');
 var lo=Math.min(0,S[1]),hi=Math.max(H[0],S[0]),sp=(hi-lo)||1,y=function(v){return 140-(v-lo)/sp*110},sv='<line x1="40" x2="620" y1="'+y(0)+'" y2="'+y(0)+'" stroke="#13275e" stroke-width="2"/><text x="44" y="'+(y(0)-6)+'" font-size="13" fill="#13275e">Nominal '+d+' mm</text>';
 sv+='<rect x="220" width="120" y="'+y(H[0])+'" height="'+Math.max(2,y(H[1])-y(H[0]))+'" fill="#bfd7f6" stroke="#1e63b8"/><text x="280" y="'+(y(H[0])-6)+'" font-size="13" text-anchor="middle" fill="#1e63b8">Hole '+h+'</text>';
 sv+='<rect x="380" width="120" y="'+y(S[0])+'" height="'+Math.max(2,y(S[1])-y(S[0]))+'" fill="#fde3c0" stroke="#c76a00"/><text x="440" y="'+(y(S[1])+16>165?y(S[0])-6:y(S[1])+16)+'" font-size="13" text-anchor="middle" fill="#a8620a">Shaft '+s+'</text>';
 $('if-svg').innerHTML=sv}
$('if-d').addEventListener('input',draw);$('if-h').addEventListener('change',draw);$('if-s').addEventListener('change',draw);
Array.prototype.forEach.call(document.querySelectorAll('[data-f]'),function(b){b.addEventListener('click',function(){var p=b.getAttribute('data-f').split(',');$('if-h').value=p[0];$('if-s').value=p[1];draw()})});
$('if-s').value='g6';draw();})();''')
