from tools_more import EX
T=dict(sec='electrical-selection',slug='mcb-trip-curves-chart',short='B, C, D, K, Z curves, Trip time zone',
 title='MCB Trip Curves Chart: B, C, D, K and Z Trip Current Checker',
 desc='MCB trip curves chart for B, C, D, K and Z breakers: enter the rating and current to see if the MCB trips instantly, on overload or not at all (IEC 60898).',
 h1='MCB Trip Curves Chart (B, C, D, K, Z)',
 intro='Choose the trip curve and rating of a miniature circuit breaker, then enter a fault or overload current. The tool shows the multiple of rated current, which part of the trip curve it falls in, the current that guarantees an instant magnetic trip and the IEC 60898 test limits on a trip curve chart.',
 pills=['B, C, D to IEC 60898 1','K and Z bands','Instant trip current','Thermal test points'],
 test="document.getElementById('mc-zone').textContent.indexOf('Instant magnetic trip')===0 && document.getElementById('mc-inst').textContent.trim()==='160 A' && document.getElementById('mc-x').textContent.trim()==='12.5 × In'",
 css=EX+'''
.ibuc .mc-svg{width:100%;height:auto;background:#fff;border:1px solid var(--b);border-radius:12px;margin-top:12px}''',
 tool='''<div class="tl-row"><button type="button" class="tl-btn" data-ex="C,16,200">C16 with 200 A fault</button><button type="button" class="tl-btn" data-ex="B,10,40">B10 with 40 A</button><button type="button" class="tl-btn" data-ex="D,32,400">D32 with 400 A</button><button type="button" class="tl-btn" data-ex="C,20,30">C20 overload 30 A</button></div>
<div class="g2"><div class="ibuc-field"><label for="mc-c">Trip curve</label><select id="mc-c"><option value="Z">Z (2 to 3 × In)</option><option value="B">B (3 to 5 × In)</option><option value="C" selected>C (5 to 10 × In)</option><option value="K">K (10 to 14 × In)</option><option value="D">D (10 to 20 × In)</option></select></div>
<div class="ibuc-field"><label for="mc-n">Rated current In (A)</label><select id="mc-n"></select></div>
<div class="ibuc-field"><label for="mc-i">Current through the MCB (A)</label><input id="mc-i" type="number" value="200" min="0" step="any"></div></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>What the MCB does</span><b id="mc-zone"></b></div><div class="ibuc-o"><span>Current as a multiple of In</span><b id="mc-x"></b></div><div class="ibuc-o"><span>Instant trip guaranteed from</span><b id="mc-inst"></b></div><div class="ibuc-o"><span>No instant trip below</span><b id="mc-low"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="mc-steps"></ol></div>
<svg class="mc-svg" id="mc-svg" viewBox="0 0 640 420" role="img" aria-label="MCB trip curve chart with the current you entered"></svg>
<p class="tl-small">Shaded strip: the magnetic band of the chosen curve. Markers: the IEC 60898 1 thermal test points (B, C and D only). Orange line: your current. Real curves vary by maker; check the datasheet for exact times.</p>
<div class="ibuc-tw"><table class="ibuc-t" id="mc-tab"></table></div>''',
 how='''<h2>How MCB Trip Curves Work</h2>
<p>A miniature circuit breaker has two trip elements. A bimetal strip gives a time delayed thermal trip for overloads: the higher the current, the faster it bends and trips. A magnetic coil gives an instant trip for short circuits once the current passes a fixed multiple of the rated current In. The trip curve letter tells you where that magnetic band sits.</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Curve</th><th>Instant magnetic trip band</th><th>Standard</th><th>Typical use</th></tr></thead><tbody>
<tr><td>Z</td><td>2 to 3 × In</td><td>Manufacturer (IEC 60947 2)</td><td>Semiconductors, sensitive electronics, PLC power supplies</td></tr>
<tr><td>B</td><td>3 to 5 × In</td><td>IEC 60898 1</td><td>Homes, lighting, resistive loads, long cable runs</td></tr>
<tr><td>C</td><td>5 to 10 × In</td><td>IEC 60898 1</td><td>Commercial and industrial circuits, small motors, fluorescent lighting</td></tr>
<tr><td>K</td><td>10 to 14 × In</td><td>Manufacturer (IEC 60947 2)</td><td>Motors and transformers with inrush</td></tr>
<tr><td>D</td><td>10 to 20 × In</td><td>IEC 60898 1</td><td>Transformers, welding sets, X ray machines, high inrush loads</td></tr>
</tbody></table></div>
<p>Below the lower value of the band the MCB will not trip instantly. Above the upper value it must trip instantly. Between the two it may trip either way, which is the tolerance between breakers. K and Z bands are from ABB and are not part of IEC 60898 1; check the maker's datasheet for their thermal limits.</p>
<h3>Thermal tests in IEC 60898 1</h3>
<div class="ibuc-fbox">1.13 × In: must NOT trip within 1 h (2 h if In is over 63 A)<br>1.45 × In: must trip within 1 h (2 h if In is over 63 A)<br>2.55 × In: must trip between 1 s and 60 s (In up to 32 A) or 1 s and 120 s (In over 32 A)<br>Instant trip guaranteed at upper band × In</div>
<p>All values are at the reference calibration temperature of 30 °C. A breaker in a hot panel trips a little sooner on overload.</p>
<h3>Worked example</h3>
<p>A C16 MCB sees a 200 A short circuit. The multiple is 200 ÷ 16 = 12.5 × In. The C band is 5 to 10 × In, so the instant trip is guaranteed from 10 × 16 = 160 A. Since 200 A is above 160 A, the magnetic coil trips the breaker instantly. A B16 would trip instantly from 80 A, and a D16 needs 320 A, so a D16 would only clear this fault on its slower thermal element.</p>
<div class="ibuc-key"><b>Key insight:</b> the earth fault current of the circuit must be higher than the instant trip current (upper band × In), otherwise disconnection depends on the slow thermal element. This is why long cables often need a B curve instead of a C curve.</div>
<p>To size the cable behind the breaker use the <a href="https://www.instrumentationblog.in/tools/electrical-selection/wire-gauge-calculator/">wire gauge calculator</a>, and for relay protection codes see the <a href="https://www.instrumentationblog.in/tools/electrical-selection/ansi-device-numbers/">ANSI device numbers</a>.</p>''',
 faq=[('What is the difference between B, C and D curve MCBs?','Only the instant trip band: B trips instantly at 3 to 5 × In, C at 5 to 10 × In and D at 10 to 20 × In. The thermal overload part is the same for all three.'),
      ('At what current does a C16 MCB trip instantly?','It is guaranteed to trip instantly at 160 A (10 × 16 A). Between 80 A and 160 A it may trip instantly or on its thermal element.'),
      ('How long does an MCB take to trip at 1.45 times its rating?','Within 1 hour for ratings up to 63 A and within 2 hours above 63 A, according to IEC 60898 1.'),
      ('Which MCB curve is used for motors?','Usually C for small motors and D or K for motors and transformers with high inrush current, so the starting current does not trip the breaker.'),
      ('What is a Z curve MCB used for?','Protecting sensitive electronics and semiconductors. It trips instantly at only 2 to 3 × In, so faults are cleared before the devices are damaged.')],
 ymal=('mcb-trip-curves','MCB trip curves: B, C, D chart and solved example'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)};
var CV={Z:[2,3,0],B:[3,5,1],C:[5,10,1],K:[10,14,0],D:[10,20,1]},RT=[0.5,1,2,3,4,6,10,13,16,20,25,32,40,50,63,80,100,125];
$('mc-n').innerHTML=RT.map(function(r){return '<option value="'+r+'"'+(r===16?' selected':'')+'>'+r+' A</option>'}).join('');
function g(x){return (Math.round(x*100)/100).toString()}
function calc(){var c=$('mc-c').value,n=+$('mc-n').value,I=+$('mc-i').value,b=CV[c],lo=b[0],hi=b[1],iec=b[2],x=I/n,z,st=[],big=n>63,tt=n>32?120:60;
 st.push('Multiple of rated current = '+g(I)+' A ÷ '+g(n)+' A = '+g(x)+' × In');
 st.push('Curve '+c+' magnetic band is '+lo+' to '+hi+' × In, so no instant trip below '+g(lo*n)+' A and a guaranteed instant trip from '+g(hi*n)+' A'+(iec?' (IEC 60898 1)':' (manufacturer value, ABB)'));
 if(!(I>0)){z='Enter a current above 0 A'}
 else if(x>=hi){z='Instant magnetic trip';st.push(g(x)+' × In is at or above '+hi+' × In, so the magnetic coil trips the MCB instantly')}
 else if(x>=lo){z='May trip instantly or on the thermal element';st.push(g(x)+' × In is inside the '+lo+' to '+hi+' × In band. Individual breakers may trip instantly here; you can only rely on the thermal element')}
 else if(!iec){z=x>1?'Thermal (overload) zone, time delayed':'Normal load, no trip';st.push('Below the magnetic band. Thermal trip times for curve '+c+' are set by the maker under IEC 60947 2; check the datasheet')}
 else if(x<=1.13){z=x>1?'No trip (at or below 1.13 × In)':'Normal load, no trip';st.push('At or below 1.13 × In the MCB must not trip within '+(big?'2 h':'1 h')+' (IEC 60898 1 conventional non tripping current)')}
 else if(x<1.45){z='Slow overload zone, may take over '+(big?'2 h':'1 h');st.push('Between 1.13 and 1.45 × In: the standard does not fix a time. The MCB may trip after a long delay or not at all')}
 else if(x<2.55){z='Thermal overload trip, within '+(big?'2 h':'1 h');st.push('At or above 1.45 × In the MCB must trip within '+(big?'2 h':'1 h')+'. At 2.55 × In it must trip between 1 s and '+tt+' s')}
 else{z='Thermal overload trip, about 1 s to '+tt+' s or faster';st.push('At or above 2.55 × In the MCB must trip in '+tt+' s or less (IEC 60898 1 test from cold). Higher current trips sooner')}
 $('mc-zone').textContent=z;$('mc-x').textContent=g(x)+' × In';$('mc-inst').textContent=g(hi*n)+' A';$('mc-low').textContent=g(lo*n)+' A';
 $('mc-steps').innerHTML=st.map(function(s){return '<li>'+s+'</li>'}).join('');
 // chart: x 1 to 100 × In, y 0.001 s to 10000 s, log scales
 var X0=70,Y0=370,W=540,H=340;function px(m){return X0+Math.log(m)/Math.log(100)*W}function py(t){return Y0-(Math.log(t)/Math.LN10+3)/7*H}
 var s='';[1,2,3,5,10,20,30,50,100].forEach(function(m){s+='<line x1="'+px(m)+'" y1="'+Y0+'" x2="'+px(m)+'" y2="'+(Y0-H)+'" stroke="#eef1f6"/><text x="'+px(m)+'" y="'+(Y0+16)+'" font-size="11" text-anchor="middle" fill="#5b6576">'+m+'</text>'});
 [[0.001,'1 ms'],[0.01,'10 ms'],[0.1,'0.1 s'],[1,'1 s'],[10,'10 s'],[100,'100 s'],[1000,'1000 s'],[10000,'10000 s']].forEach(function(t){s+='<line x1="'+X0+'" y1="'+py(t[0])+'" x2="'+(X0+W)+'" y2="'+py(t[0])+'" stroke="#eef1f6"/><text x="'+(X0-6)+'" y="'+(py(t[0])+4)+'" font-size="11" text-anchor="end" fill="#5b6576">'+t[1]+'</text>'});
 s+='<rect x="'+px(lo)+'" y="'+(Y0-H)+'" width="'+(px(hi)-px(lo))+'" height="'+H+'" fill="#1e63b8" fill-opacity="0.14" stroke="#1e63b8"/><text x="'+((px(lo)+px(hi))/2)+'" y="'+(Y0-H+16)+'" font-size="12" font-weight="700" text-anchor="middle" fill="#13275e">'+c+' band</text>';
 if(iec){var hr=big?7200:3600;
  s+='<line x1="'+px(1.13)+'" y1="'+py(hr)+'" x2="'+px(1.13)+'" y2="'+(Y0-H)+'" stroke="#14532d" stroke-width="3"/><text x="'+(px(1.13)+5)+'" y="'+(py(hr)-6)+'" font-size="10" fill="#14532d">1.13: no trip</text>';
  s+='<line x1="'+px(1.45)+'" y1="'+py(hr)+'" x2="'+px(1.45)+'" y2="'+Y0+'" stroke="#8a1c1c" stroke-width="3"/><text x="'+(px(1.45)+5)+'" y="'+(py(hr)+14)+'" font-size="10" fill="#8a1c1c">1.45: trip</text>';
  s+='<line x1="'+px(2.55)+'" y1="'+py(1)+'" x2="'+px(2.55)+'" y2="'+py(tt)+'" stroke="#8a1c1c" stroke-width="5"/><text x="'+(px(2.55)+6)+'" y="'+(py(tt)+4)+'" font-size="10" fill="#8a1c1c">2.55: 1 to '+tt+' s</text>';
  s+='<line x1="'+X0+'" y1="'+py(hr)+'" x2="'+(X0+W)+'" y2="'+py(hr)+'" stroke="#9fb2d6" stroke-dasharray="4 3"/>'}
 if(x>=1&&x<=100)s+='<line x1="'+px(x)+'" y1="'+Y0+'" x2="'+px(x)+'" y2="'+(Y0-H)+'" stroke="#d9622b" stroke-width="2.5"/><text x="'+(px(x)+(x>40?-5:5))+'" y="'+(Y0-H+34)+'" font-size="12" font-weight="700" text-anchor="'+(x>40?'end':'start')+'" fill="#d9622b">'+g(I)+' A</text>';
 s+='<text x="'+(X0+W/2)+'" y="'+(Y0+36)+'" font-size="12" text-anchor="middle" fill="#1a2333">Current as a multiple of In (log scale)</text><text x="16" y="'+(Y0-H/2)+'" font-size="12" text-anchor="middle" fill="#1a2333" transform="rotate(270 16 '+(Y0-H/2)+')">Trip time (log scale)</text>';
 $('mc-svg').innerHTML=s;
 var h='<thead><tr><th>Curve</th><th>No instant trip below</th><th>Instant trip from</th><th>Status at '+g(I)+' A</th></tr></thead><tbody>';
 ['Z','B','C','K','D'].forEach(function(k){var v=CV[k],r=I>=v[1]*n?'Instant trip':I>=v[0]*n?'In the band':'No instant trip';h+='<tr'+(k===c?' class="pk"':'')+'><td>'+k+n+'</td><td>'+g(v[0]*n)+' A</td><td>'+g(v[1]*n)+' A</td><td>'+r+'</td></tr>'});
 $('mc-tab').innerHTML=h+'</tbody>'}
Array.prototype.forEach.call(document.querySelectorAll('[data-ex]'),function(b){b.addEventListener('click',function(){var e=b.getAttribute('data-ex').split(',');$('mc-c').value=e[0];$('mc-n').value=e[1];$('mc-i').value=e[2];calc()})});
['mc-c','mc-n','mc-i'].forEach(function(i){$(i).addEventListener('input',calc);$(i).addEventListener('change',calc)});calc();})();''')
