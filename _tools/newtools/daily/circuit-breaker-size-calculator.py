from tools_logic import CSS
# Sources opened 2026-12-07:
# NEC Table 240.6(A) list 15 to 6000 A: expertce.com (nec standard circuit breaker sizes) and open-exam-prep.com MN study guide 8.1
#   (which also shows 10 A, added to the table in the 2023 NEC). Extra fuse ratings 1, 3, 6, 10, 601 A: ecmweb.com Code Q&A and eepower.com.
# IEC 60898-1 preferred rated currents 1, 2, 4, 6, 10, 13, 16, 20, 25, 32, 40, 50, 63, 80, 100, 125 A: Wikipedia "Circuit breaker".
# Continuous load (3 h or more) sized at 125 percent: expertce.com.
T=dict(sec='electrical-selection',slug='circuit-breaker-size-calculator',short='kW or A, 1 or 3 phase, 125% continuous, next standard rating',
 title='Circuit Breaker Size Calculator: kW or Amps to Breaker and Fuse',
 desc='Free circuit breaker size calculator: enter kW or amps, 1 or 3 phase, voltage and power factor to get load current and the next standard breaker or fuse rating.',
 h1='Circuit Breaker and Fuse Size Calculator',
 intro='Enter the load in kW or amps, the supply and the power factor. The calculator finds the load current, applies the 125 percent factor for continuous loads and picks the next standard breaker or fuse rating from NEC Table 240.6(A) or the IEC 60898 1 MCB ratings.',
 pills=['kW or amps input','1 or 3 phase','NEC 240.6(A) and IEC 60898 1','Steps shown'],
 test="document.getElementById('cb-r').textContent==='60 A' && document.getElementById('cb-i').textContent==='40.09 A' && document.getElementById('cb-q').textContent==='50.12 A'",
 css=CSS+'''
.ibuc .cb-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:12px}
.ibuc #cb-tab td{text-align:center;white-space:nowrap}
.ibuc #cb-tab td.pk{background:#d2efdc;font-weight:700}
.ibuc #cb-tab td.lo{color:#8a8f98}''',
 tool='''<div class="tl-ex">Examples: <button type="button" data-x="kw,3,480,0.9,30,1.25,nec">30 kW 480 V 3 phase</button><button type="button" data-x="kw,1,230,1,2,1,iec">2 kW heater 230 V</button><button type="button" data-x="a,1,120,1,13,1.25,nec">13 A continuous 120 V</button><button type="button" data-x="kw,3,400,0.85,250,1.25,fuse">250 kW 400 V fuse</button></div>
<div class="cb-g"><div class="ibuc-field"><label for="cb-m">Load given as</label><select id="cb-m"><option value="kw" selected>Power (kW)</option><option value="a">Current (A)</option></select></div>
<div class="ibuc-field"><label for="cb-p">Supply</label><select id="cb-p"><option value="1">Single phase</option><option value="3" selected>Three phase</option></select></div>
<div class="ibuc-field"><label for="cb-v">Voltage (V, line to line for 3 phase)</label><input type="number" id="cb-v" value="480" min="1" step="any"></div>
<div class="ibuc-field"><label for="cb-pf">Power factor</label><input type="number" id="cb-pf" value="0.9" min="0.1" max="1" step="0.01"></div>
<div class="ibuc-field"><label for="cb-l" id="cb-ll">Load (kW)</label><input type="number" id="cb-l" value="30" min="0" step="any"></div>
<div class="ibuc-field"><label for="cb-c">Load duty</label><select id="cb-c"><option value="1.25" selected>Continuous 3 h+ (125%)</option><option value="1">Non continuous (100%)</option></select></div>
<div class="ibuc-field"><label for="cb-s">Rating list</label><select id="cb-s"><option value="nec" selected>NEC 240.6(A) breakers</option><option value="fuse">NEC 240.6(A) fuses</option><option value="iec">IEC 60898 1 MCB</option></select></div></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Breaker or fuse rating</span><b id="cb-r"></b></div><div class="ibuc-o"><span>Load current</span><b id="cb-i"></b></div><div class="ibuc-o"><span>Minimum rating needed</span><b id="cb-q"></b></div><div class="ibuc-o"><span>Loading of chosen device</span><b id="cb-u"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="cb-steps"></ol></div>
<div class="ibuc-tw"><table class="ibuc-t" id="cb-tab"></table></div>
<p class="tl-small">Green: the chosen rating. Grey: ratings too small for this load. The breaker must also protect the cable: check the conductor ampacity and the fault level before you buy. Motor circuits follow their own rules (NEC Article 430).</p>''',
 how='''<h2>How to Size a Circuit Breaker or Fuse</h2>
<p>A breaker or fuse is chosen in three steps: find the current the load draws, add the margin the code asks for, then round up to the next standard rating. The rating must never be below the load current, and it must not be above what the cable can carry.</p>
<div class="ibuc-fbox">Single phase: I = P &times; 1000 &divide; (V &times; PF)<br>Three phase: I = P &times; 1000 &divide; (&radic;3 &times; V &times; PF)<br>Minimum rating = I &times; 1.25 for a continuous load, I &times; 1.00 otherwise<br>Rating = next standard size at or above the minimum</div>
<p>P is the real power in kW, V the supply voltage (line to line for three phase) and PF the power factor. For a heater or other resistive load use PF = 1. If you already know the current from a nameplate or a clamp meter, enter amps directly.</p>
<h3>Continuous loads and the 125 percent rule</h3>
<p>The NEC calls a load continuous when its maximum current is expected to last 3 hours or more. Lighting, heaters, pumps and chargers often are. A standard breaker is tested in open air and runs hot inside a panel, so the NEC requires the breaker and the branch conductors to be sized at 125 percent of the continuous load (NEC 210.20(A) for branch circuits and 215.3 for feeders). The same rule read the other way is the familiar 80 percent rule: a continuous load should not exceed 80 percent of the breaker rating. Breakers listed for 100 percent duty are the exception.</p>
<h3>Standard ratings</h3>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>List</th><th>Standard ratings (A)</th></tr></thead><tbody>
<tr><td>NEC Table 240.6(A)</td><td>15, 20, 25, 30, 35, 40, 45, 50, 60, 70, 80, 90, 100, 110, 125, 150, 175, 200, 225, 250, 300, 350, 400, 450, 500, 600, 700, 800, 1000, 1200, 1600, 2000, 2500, 3000, 4000, 5000, 6000</td></tr>
<tr><td>Extra NEC fuse ratings</td><td>1, 3, 6, 10, 601</td></tr>
<tr><td>IEC 60898 1 MCB preferred</td><td>1, 2, 4, 6, 10, 13, 16, 20, 25, 32, 40, 50, 63, 80, 100, 125</td></tr>
</tbody></table></div>
<p>The 2023 NEC also added 10 A to Table 240.6(A); this calculator starts the breaker list at 15 A, the smallest common branch breaker. Above 125 A IEC installations use MCCBs, whose ratings vary by maker, so the IEC list here stops at 125 A.</p>
<h3>Worked example</h3>
<p>A 30 kW three phase load on 480 V with a power factor of 0.9 runs all shift. Current: 30 &times; 1000 &divide; (1.732 &times; 480 &times; 0.9) = 40.094 A, shown as 40.09 A. It is continuous, so the minimum rating is 40.094 &times; 1.25 = 50.12 A. The next NEC standard rating at or above 50.12 A is 60 A, so a 60 A breaker is used. It runs at 40.09 &divide; 60 = 67 percent of its rating, inside the 80 percent limit.</p>
<div class="ibuc-key"><b>Key insight:</b> the breaker protects the cable, not the load. After choosing the rating, check that the conductor ampacity is at least the breaker rating, then check the trip curve and the breaking capacity against the prospective fault current.</div>
<p>To pick the cable for the chosen rating use the <a href="https://www.instrumentationblog.in/tools/electrical-selection/wire-gauge-calculator/">wire gauge calculator</a>, and for B, C or D curve selection the <a href="https://www.instrumentationblog.in/tools/electrical-selection/mcb-trip-curves-chart/">MCB trip curves chart</a>. More electrical sizing tools are in the <a href="https://www.instrumentationblog.in/calculators/electrical/">electrical calculators</a>.</p>''',
 faq=[('What size breaker do I need for 30 kW at 480 V three phase?','At PF 0.9 the current is 40.09 A. As a continuous load the minimum is 50.12 A, so the next standard NEC rating is a 60 A breaker.'),
      ('Why is a breaker sized at 125 percent of the load?','A load running 3 hours or more is continuous. Standard breakers are rated to carry only 80 percent of their rating continuously, so the NEC sizes them at 125 percent of the continuous load.'),
      ('What are the standard breaker sizes in the NEC?','NEC Table 240.6(A): 15, 20, 25, 30, 35, 40, 45, 50, 60, 70, 80, 90, 100, 110, 125, 150, 175, 200, 225, 250, 300 A and up to 6000 A.'),
      ('What are the standard MCB ratings in IEC 60898 1?','The common preferred values are 1, 2, 4, 6, 10, 13, 16, 20, 25, 32, 40, 50, 63, 80, 100 and 125 A.'),
      ('How do I convert kW to amps for a three phase breaker?','Divide the power in watts by 1.732 times the line voltage times the power factor. 30 kW at 480 V and PF 0.9 is 30000 / (1.732 x 480 x 0.9) = 40.09 A.')],
 ymal=('how-to-calculate-mcb-rating-circuit','How to Calculate MCB Rating for a Circuit'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)};
var NEC=[15,20,25,30,35,40,45,50,60,70,80,90,100,110,125,150,175,200,225,250,300,350,400,450,500,600,700,800,1000,1200,1600,2000,2500,3000,4000,5000,6000];
var L={nec:NEC,fuse:[1,3,6,10].concat(NEC.slice(0,26),[601],NEC.slice(26)),iec:[1,2,4,6,10,13,16,20,25,32,40,50,63,80,100,125]};
var NM={nec:'NEC 240.6(A) breaker',fuse:'NEC 240.6(A) fuse',iec:'IEC 60898 1 MCB'};
function f2(x){return (Math.round(x*100)/100).toFixed(2)}
function calc(){var m=$('cb-m').value,ph=+$('cb-p').value,v=+$('cb-v').value,pf=+$('cb-pf').value,ld=+$('cb-l').value,k=+$('cb-c').value,s=$('cb-s').value,st=[],I;
 $('cb-ll').textContent=m==='kw'?'Load (kW)':'Load current (A)';$('cb-pf').disabled=$('cb-v').disabled=(m==='a');
 if(m==='kw'){if(!(v>0&&pf>0&&pf<=1&&ld>=0)){$('cb-r').textContent='Check inputs';return}
  I=ph===3?ld*1000/(Math.sqrt(3)*v*pf):ld*1000/(v*pf);
  st.push(ph===3?'Load current: '+ld+' x 1000 / (1.732 x '+v+' x '+pf+') = '+f2(I)+' A':'Load current: '+ld+' x 1000 / ('+v+' x '+pf+') = '+f2(I)+' A')}
 else{I=ld;st.push('Load current entered: '+f2(I)+' A')}
 var q=I*k,list=L[s],r=null,i;for(i=0;i<list.length;i++)if(list[i]>=q-1e-9){r=list[i];break}
 st.push(k>1?'Continuous load: '+I.toFixed(3)+' x 1.25 = '+f2(q)+' A minimum':'Non continuous load: minimum rating = '+f2(q)+' A');
 $('cb-i').textContent=f2(I)+' A';$('cb-q').textContent=f2(q)+' A';
 if(r===null){$('cb-r').textContent='Above '+list[list.length-1]+' A';$('cb-u').textContent='n/a';st.push('No '+NM[s]+' rating in this list is large enough. Use a larger frame, parallel feeders or the next list.')}
 else{$('cb-r').textContent=r+' A';$('cb-u').textContent=Math.round(I/r*100)+' % of rating';
  st.push('Smallest '+NM[s]+' rating at or above '+f2(q)+' A: '+r+' A');
  st.push('Check: load '+f2(I)+' A / '+r+' A = '+Math.round(I/r*100)+' %'+(k>1?', within the 80 % continuous limit':''))}
 $('cb-steps').innerHTML=st.map(function(x){return '<li>'+x+'</li>'}).join('');
 var h='<thead><tr><th colspan="8">'+NM[s]+' standard ratings (A)</th></tr></thead><tbody><tr>';
 list.forEach(function(x,j){if(j&&j%8===0)h+='</tr><tr>';h+='<td class="'+(x===r?'pk':(x<q?'lo':''))+'">'+x+'</td>'});
 $('cb-tab').innerHTML=h+'</tr></tbody>'}
['cb-m','cb-p','cb-v','cb-pf','cb-l','cb-c','cb-s'].forEach(function(k){$(k).addEventListener('change',calc);$(k).addEventListener('input',calc)});
[].forEach.call(document.querySelectorAll('#tl-app .tl-ex button'),function(b){b.addEventListener('click',function(){var a=b.getAttribute('data-x').split(',');
 $('cb-m').value=a[0];$('cb-p').value=a[1];$('cb-v').value=a[2];$('cb-pf').value=a[3];$('cb-l').value=a[4];$('cb-c').value=a[5];$('cb-s').value=a[6];calc()})});
calc();})();''')
