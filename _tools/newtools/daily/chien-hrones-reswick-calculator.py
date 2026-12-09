from tools_logic import CSS
B='https://www.instrumentationblog.in/tools/pid-tuning/'
T=dict(sec='pid-tuning',slug='chien-hrones-reswick-calculator',short='Set point or disturbance, 0 or 20 percent overshoot',
 title='Chien Hrones Reswick Calculator: CHR PID Tuning from K, T, L',
 desc='Free Chien Hrones Reswick calculator: enter process gain, time constant and dead time to get CHR P, PI or PID settings for set point or disturbance response.',
 h1='Chien Hrones Reswick (CHR) Tuning Calculator',
 intro='Enter the process gain K, time constant T and dead time L from a step test. Choose set point or disturbance response and 0% or 20% overshoot, and the calculator gives the Chien Hrones Reswick P, PI or PID settings with all 12 rules in one table.',
 pills=['Set point and disturbance','0% and 20% overshoot','P, PI and PID','Kc, Ti, Td and PB'],
 test="document.getElementById('chr-kc').textContent==='1.800' && document.getElementById('chr-ti').textContent==='60.00 s' && document.getElementById('chr-td').textContent==='5.000 s'",
 css=CSS+'''
.ibuc .chr-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:12px}
.ibuc .chr-g .tl-row{margin:0}
.ibuc .chr-g input{flex:1;min-width:0}
.ibuc tr.chr-cur td{background:#f3edfc;font-weight:700}''',
 tool='''<div class="chr-g">
<div class="ibuc-field"><label for="chr-k">Process gain K</label><input id="chr-k" type="number" value="2" step="any" min="0"></div>
<div class="ibuc-field"><label for="chr-t">Time constant T</label><input id="chr-t" type="number" value="60" step="any" min="0"></div>
<div class="ibuc-field"><label for="chr-l">Dead time L</label><div class="tl-row"><input id="chr-l" type="number" value="10" step="any" min="0"><select id="chr-u" style="width:auto"><option value="s" selected>s</option><option value="min">min</option></select></div></div>
<div class="ibuc-field"><label for="chr-r">Tune for</label><select id="chr-r"><option value="sp" selected>Set point response</option><option value="ld">Disturbance (load) response</option></select></div>
<div class="ibuc-field"><label for="chr-o">Overshoot</label><select id="chr-o"><option value="0" selected>0% (no overshoot)</option><option value="20">20% overshoot</option></select></div>
<div class="ibuc-field"><label for="chr-m">Controller</label><select id="chr-m"><option value="PID" selected>PID</option><option value="PI">PI</option><option value="P">P</option></select></div>
</div>
<div class="tl-row" style="margin-top:10px"><span class="tl-small">Examples:</span><button type="button" class="tl-btn" data-v="2,60,10,s,sp,0,PID">K 2, T 60 s, L 10 s</button><button type="button" class="tl-btn" data-v="0.5,8,2,min,ld,20,PI">K 0.5, T 8 min, L 2 min</button><button type="button" class="tl-btn" data-v="1.5,600,45,s,ld,0,PID">K 1.5, T 600 s, L 45 s</button></div>
<div class="ibuc-status ibuc-warn" id="chr-w" style="display:none"></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Controller gain Kc</span><b id="chr-kc"></b></div><div class="ibuc-o main"><span>Integral time Ti</span><b id="chr-ti"></b></div><div class="ibuc-o main"><span>Derivative time Td</span><b id="chr-td"></b></div><div class="ibuc-o"><span>Proportional band</span><b id="chr-pb"></b></div><div class="ibuc-o"><span>a = K × L ÷ T</span><b id="chr-a"></b></div><div class="ibuc-o"><span>Ki = Kc ÷ Ti</span><b id="chr-ki"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="chr-steps"></ol></div>
<h3 style="margin-top:18px">All 12 CHR rules for this process</h3>
<div class="ibuc-tw"><table class="ibuc-t" id="chr-tab"></table></div>''',
 how='''<h2>How the Chien Hrones Reswick Method Works</h2>
<p>The Chien Hrones Reswick (CHR) method was published in 1952. It is an open loop rule: you make a step change in the controller output, fit a first order plus dead time model to the response, and read three numbers from it. K is the process gain (change in measurement divided by change in output, both in percent), T is the time constant and L is the dead time.</p>
<p>Unlike Ziegler Nichols, CHR gives separate rules for two goals. Set point response tuning gives a good answer to a set point change. Disturbance (load) response tuning rejects upsets faster. For each goal there is a version with no overshoot and one with 20% overshoot. The rules below are as given by Åström and Hägglund in PID Controllers: Theory, Design and Tuning, with a = K × L ÷ T.</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Response</th><th>Overshoot</th><th>Type</th><th>Kc × a</th><th>Ti</th><th>Td</th></tr></thead><tbody>
<tr><td>Set point</td><td>0%</td><td>P</td><td>0.3</td><td></td><td></td></tr>
<tr><td>Set point</td><td>0%</td><td>PI</td><td>0.35</td><td>1.2 T</td><td></td></tr>
<tr><td>Set point</td><td>0%</td><td>PID</td><td>0.6</td><td>T</td><td>0.5 L</td></tr>
<tr><td>Set point</td><td>20%</td><td>P</td><td>0.7</td><td></td><td></td></tr>
<tr><td>Set point</td><td>20%</td><td>PI</td><td>0.6</td><td>T</td><td></td></tr>
<tr><td>Set point</td><td>20%</td><td>PID</td><td>0.95</td><td>1.4 T</td><td>0.47 L</td></tr>
<tr><td>Disturbance</td><td>0%</td><td>P</td><td>0.3</td><td></td><td></td></tr>
<tr><td>Disturbance</td><td>0%</td><td>PI</td><td>0.6</td><td>4 L</td><td></td></tr>
<tr><td>Disturbance</td><td>0%</td><td>PID</td><td>0.95</td><td>2.4 L</td><td>0.42 L</td></tr>
<tr><td>Disturbance</td><td>20%</td><td>P</td><td>0.7</td><td></td><td></td></tr>
<tr><td>Disturbance</td><td>20%</td><td>PI</td><td>0.7</td><td>2.3 L</td><td></td></tr>
<tr><td>Disturbance</td><td>20%</td><td>PID</td><td>1.2</td><td>2 L</td><td>0.42 L</td></tr>
</tbody></table></div>
<div class="ibuc-fbox">a = K × L ÷ T<br>Kc = c ÷ a = c × T ÷ (K × L), where c is the table value<br>PB (%) = 100 ÷ Kc, Ki = Kc ÷ Ti</div>
<p>Note that the set point rules base the integral time on the time constant T, while the disturbance rules base it on the dead time L. The derivative time is always a fraction of L.</p>
<h3>Worked example</h3>
<p>A step test on a heat exchanger gives K = 2, T = 60 s and L = 10 s. For set point response with no overshoot and a PID controller: a = 2 × 10 ÷ 60 = 0.3333, Kc = 0.6 ÷ 0.3333 = 1.800, Ti = T = 60.00 s and Td = 0.5 × 10 = 5.000 s. The proportional band is 100 ÷ 1.8 = 55.6%. If the same loop is tuned for disturbance response with 0% overshoot, Kc rises to 2.850 and Ti falls to 24.00 s. The calculator above opens with this example.</p>
<div class="ibuc-key"><b>Key insight:</b> choose the rule by what the loop mostly sees. A loop that runs at a fixed set point and fights upsets (most level, pressure and temperature loops) suits the disturbance rules. A loop whose set point is changed often, such as a slave in a cascade, suits the set point rules.</div>
<h3>Applying the numbers</h3>
<p>The gain only makes sense when K is dimensionless, so express the step in percent of output and the response in percent of transmitter span. Use the same time unit for T and L. Find K, T and L with the <a href="'''+B+'''step-test-fopdt-calculator/">step test FOPDT calculator</a>, compare the result with the <a href="'''+B+'''cohen-coon-calculator/">Cohen Coon calculator</a> and the <a href="'''+B+'''ziegler-nichols-calculator/">Ziegler Nichols calculator</a>, then try it in the <a href="'''+B+'''pid-simulator/">PID loop simulator</a>. Convert to your controller's form with the <a href="'''+B+'''pid-form-converter/">PID form converter</a>.</p>''',
 faq=[('What is the Chien Hrones Reswick method?','An open loop PID tuning rule from 1952 that uses the process gain, time constant and dead time from a step test. It has separate rules for set point and disturbance response, each with 0% or 20% overshoot.'),
      ('What are the CHR PID settings for set point response with no overshoot?','Kc = 0.6 × T ÷ (K × L), Ti = T and Td = 0.5 × L.'),
      ('What are the CHR PID settings for disturbance response with no overshoot?','Kc = 0.95 × T ÷ (K × L), Ti = 2.4 × L and Td = 0.42 × L.'),
      ('How is CHR different from Ziegler Nichols?','Ziegler Nichols aims for quarter amplitude decay and gives one set of rules. CHR lets you choose set point or disturbance response and 0% or 20% overshoot, so it is usually less oscillatory.'),
      ('Which CHR rule should I use?','Use the disturbance rules for loops that hold a steady set point against upsets, and the set point rules for loops whose set point changes often. Start with 0% overshoot for a safer first tune.')],
 ymal=('pid-controller-tuning-guide','PID Controller Tuning Explained: Five Methods, Formulas, Worked Examples and Calculator'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)};
var R={sp0:{P:[0.3,0,0,0,0],PI:[0.35,1.2,'T',0,0],PID:[0.6,1,'T',0.5,'L']},sp20:{P:[0.7,0,0,0,0],PI:[0.6,1,'T',0,0],PID:[0.95,1.4,'T',0.47,'L']},
ld0:{P:[0.3,0,0,0,0],PI:[0.6,4,'L',0,0],PID:[0.95,2.4,'L',0.42,'L']},ld20:{P:[0.7,0,0,0,0],PI:[0.7,2.3,'L',0,0],PID:[1.2,2,'L',0.42,'L']}};
var NM={sp:'Set point',ld:'Disturbance'};
function f(x){var a=Math.abs(x);return a>=100?x.toFixed(1):a>=10?x.toFixed(2):a>=0.1?x.toFixed(3):x.toPrecision(4)}
function g(r,K,T,L){var c=r[0],kc=c*T/(K*L),ti=r[1]?r[1]*(r[2]==='T'?T:L):0,td=r[3]?r[3]*L:0;return [kc,ti,td]}
function calc(){var K=+$('chr-k').value,T=+$('chr-t').value,L=+$('chr-l').value,u=$('chr-u').value,rs=$('chr-r').value,ov=$('chr-o').value,m=$('chr-m').value,w=$('chr-w');
 if(!(K>0)||!(T>0)||!(L>0)){w.style.display='';w.textContent='Enter K, T and L greater than zero.';['kc','ti','td','pb','a','ki'].forEach(function(k){$('chr-'+k).textContent='-'});$('chr-steps').innerHTML='';$('chr-tab').innerHTML='';return}
 if(L>T){w.style.display='';w.textContent='Dead time is longer than the time constant. Empirical rules such as CHR are less reliable for dead time dominant loops; check the result in a simulator.'}else w.style.display='none';
 var r=R[rs+ov][m],v=g(r,K,T,L),a=K*L/T;
 $('chr-kc').textContent=f(v[0]);$('chr-ti').textContent=v[1]?f(v[1])+' '+u:'not used';$('chr-td').textContent=v[2]?f(v[2])+' '+u:'not used';
 $('chr-pb').textContent=f(100/v[0])+' %';$('chr-a').textContent=f(a);$('chr-ki').textContent=v[1]?f(v[0]/v[1])+' per '+u:'not used';
 var st=['Inputs: K = '+f(K)+', T = '+f(T)+' '+u+', L = '+f(L)+' '+u+'; '+NM[rs]+' response, '+ov+'% overshoot, '+m+' controller'];
 st.push('a = K × L ÷ T = '+f(K)+' × '+f(L)+' ÷ '+f(T)+' = '+f(a));
 st.push('Kc = '+r[0]+' ÷ a = '+r[0]+' ÷ '+f(a)+' = '+f(v[0]));
 if(r[1])st.push('Ti = '+(r[1]===1?'':r[1]+' × ')+r[2]+' = '+f(v[1])+' '+u);
 if(r[3])st.push('Td = '+r[3]+' × L = '+r[3]+' × '+f(L)+' = '+f(v[2])+' '+u);
 st.push('Proportional band = 100 ÷ Kc = '+f(100/v[0])+' %');
 $('chr-steps').innerHTML=st.map(function(s){return '<li>'+s+'</li>'}).join('');
 var h='<thead><tr><th>Response</th><th>Overshoot</th><th>Type</th><th>Kc</th><th>PB %</th><th>Ti ('+u+')</th><th>Td ('+u+')</th></tr></thead><tbody>';
 ['sp','ld'].forEach(function(s){['0','20'].forEach(function(o){['P','PI','PID'].forEach(function(t){var x=g(R[s+o][t],K,T,L);
  h+='<tr class="'+(s===rs&&o===ov&&t===m?'chr-cur':'')+'"><td>'+NM[s]+'</td><td>'+o+'%</td><td>'+t+'</td><td>'+f(x[0])+'</td><td>'+f(100/x[0])+'</td><td>'+(x[1]?f(x[1]):'')+'</td><td>'+(x[2]?f(x[2]):'')+'</td></tr>'})})});
 $('chr-tab').innerHTML=h+'</tbody>'}
Array.prototype.forEach.call(document.querySelectorAll('#tl-app [data-v]'),function(b){b.addEventListener('click',function(){var p=b.getAttribute('data-v').split(',');['chr-k','chr-t','chr-l','chr-u','chr-r','chr-o','chr-m'].forEach(function(i,n){$(i).value=p[n]});calc()})});
['chr-k','chr-t','chr-l','chr-u','chr-r','chr-o','chr-m'].forEach(function(i){$(i).addEventListener('input',calc);$(i).addEventListener('change',calc)});calc();})();''')
