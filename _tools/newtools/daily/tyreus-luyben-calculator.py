from tools_logic import CSS
B='https://www.instrumentationblog.in/tools/pid-tuning/'
T=dict(sec='pid-tuning',slug='tyreus-luyben-calculator',short='Ultimate gain and period, compared with Ziegler Nichols',
 title='Tyreus Luyben Calculator: PI and PID Tuning from Ku and Pu',
 desc='Free Tyreus Luyben calculator: enter the ultimate gain Ku and ultimate period Pu to get PI or PID settings, compared side by side with Ziegler Nichols.',
 h1='Tyreus Luyben Tuning Calculator',
 intro='Enter the ultimate gain and ultimate period from a closed loop test. The calculator gives the Tyreus Luyben PI or PID settings, the parallel gains and the proportional band, and compares them with Ziegler Nichols so you can see how much gentler the tuning is.',
 pills=['PI and PID rules','Ku and Pu inputs','Ziegler Nichols comparison','Ki, Kd and PB'],
 test="document.getElementById('tl2-kc').textContent==='2.909' && document.getElementById('tl2-ti').textContent==='44.00 s' && document.getElementById('tl2-td').textContent==='3.175 s'",
 css=CSS+'''
.ibuc .tl2-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:12px}
.ibuc .tl2-g .tl-row{margin:0}
.ibuc .tl2-g input{flex:1;min-width:0}
.ibuc tr.tl2-cur td{background:#f3edfc;font-weight:700}''',
 tool='''<div class="tl2-g">
<div class="ibuc-field"><label for="tl2-ku">Ultimate gain Ku</label><input id="tl2-ku" type="number" value="6.4" step="any" min="0"></div>
<div class="ibuc-field"><label for="tl2-pu">Ultimate period Pu</label><div class="tl-row"><input id="tl2-pu" type="number" value="20" step="any" min="0"><select id="tl2-u" style="width:auto"><option value="s" selected>s</option><option value="min">min</option></select></div></div>
<div class="ibuc-field"><label for="tl2-m">Controller</label><select id="tl2-m"><option value="PID" selected>PID</option><option value="PI">PI</option></select></div>
</div>
<div class="tl-row" style="margin-top:10px"><span class="tl-small">Examples:</span><button type="button" class="tl-btn" data-k="6.4" data-p="20" data-u="s">Ku 6.4, Pu 20 s</button><button type="button" class="tl-btn" data-k="2" data-p="1.5" data-u="min">Ku 2, Pu 1.5 min</button><button type="button" class="tl-btn" data-k="0.8" data-p="300" data-u="s">Ku 0.8, Pu 300 s</button></div>
<div class="ibuc-status ibuc-warn" id="tl2-w" style="display:none"></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Controller gain Kc</span><b id="tl2-kc"></b></div><div class="ibuc-o main"><span>Integral time Ti</span><b id="tl2-ti"></b></div><div class="ibuc-o main"><span>Derivative time Td</span><b id="tl2-td"></b></div><div class="ibuc-o"><span>Proportional band</span><b id="tl2-pb"></b></div><div class="ibuc-o"><span>Ki = Kc ÷ Ti</span><b id="tl2-ki"></b></div><div class="ibuc-o"><span>Kd = Kc × Td</span><b id="tl2-kd"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="tl2-steps"></ol></div>
<h3 style="margin-top:18px">Tyreus Luyben vs Ziegler Nichols</h3>
<div class="ibuc-tw"><table class="ibuc-t" id="tl2-tab"></table></div>''',
 how='''<h2>How the Tyreus Luyben Method Works</h2>
<p>The Tyreus Luyben method is a closed loop tuning rule published by Bjorn Tyreus and William Luyben in 1992. It uses the same two numbers as the Ziegler Nichols ultimate gain method: the ultimate gain Ku, the controller gain at which the loop oscillates with constant amplitude, and the ultimate period Pu, the time for one full cycle of that oscillation.</p>
<p>Ziegler Nichols tuning aims for a quarter amplitude decay, which is fast but very oscillatory and often too aggressive for process plants. Tyreus and Luyben lowered the gain and made the integral action much slower. The result is a loop that reduces oscillation and is more robust when the process gain or dead time changes. Lecture notes from Michigan Technological University list the rules as below.</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Rule</th><th>Controller</th><th>Kc</th><th>Ti</th><th>Td</th></tr></thead><tbody>
<tr><td>Tyreus Luyben</td><td>PI</td><td>Ku ÷ 3.2</td><td>2.2 × Pu</td><td></td></tr>
<tr><td>Tyreus Luyben</td><td>PID</td><td>Ku ÷ 2.2</td><td>2.2 × Pu</td><td>Pu ÷ 6.3</td></tr>
<tr><td>Ziegler Nichols</td><td>P</td><td>0.5 × Ku</td><td></td><td></td></tr>
<tr><td>Ziegler Nichols</td><td>PI</td><td>0.45 × Ku</td><td>Pu ÷ 1.2</td><td></td></tr>
<tr><td>Ziegler Nichols</td><td>PID</td><td>0.6 × Ku</td><td>Pu ÷ 2</td><td>Pu ÷ 8</td></tr>
</tbody></table></div>
<div class="ibuc-fbox">PI: Kc = Ku ÷ 3.2, Ti = 2.2 × Pu<br>PID: Kc = Ku ÷ 2.2, Ti = 2.2 × Pu, Td = Pu ÷ 6.3<br>PB (%) = 100 ÷ Kc, Ki = Kc ÷ Ti, Kd = Kc × Td</div>
<h3>Worked example</h3>
<p>A temperature loop starts to cycle steadily at a controller gain of 6.4, and one cycle takes 20 s. So Ku = 6.4 and Pu = 20 s. For a PID controller:</p>
<p>Kc = 6.4 ÷ 2.2 = 2.909, Ti = 2.2 × 20 = 44.00 s and Td = 20 ÷ 6.3 = 3.175 s. The proportional band is 100 ÷ 2.909 = 34.4%.</p>
<p>Ziegler Nichols for the same loop gives Kc = 3.84, Ti = 10.00 s and Td = 2.500 s. The Tyreus Luyben gain is about 24% lower and the integral time is 4.4 times longer, so the loop will react more calmly to a set point change. The calculator above opens with this example.</p>
<h3>How to find Ku and Pu</h3>
<p>Put the controller in automatic with integral and derivative action switched off (Ti at maximum, Td at zero). Raise the gain in small steps and make a small set point bump after each step. When the measurement keeps cycling with a constant amplitude, that gain is Ku and the time between two peaks is Pu. A relay feedback test in many DCS auto tuners finds the same two numbers with less process upset.</p>
<div class="ibuc-key"><b>Key insight:</b> Tyreus Luyben suits slow, lag dominant loops such as temperature and level where overshoot costs more than a slow recovery. For a fast flow loop the long integral time can make the response sluggish; a model based rule such as lambda or SIMC may fit better.</div>
<h3>Applying the numbers</h3>
<p>The rules give the gain and the times; they do not change with the units of the measurement, but the gain must be dimensionless (percent output per percent of span). Many controllers use integral in repeats per minute or a series PID structure, so check your controller manual. Convert the result with the <a href="'''+B+'''pid-form-converter/">PID form converter</a> or the <a href="'''+B+'''pid-units-converter/">PID units converter</a>, compare it with the <a href="'''+B+'''ziegler-nichols-calculator/">Ziegler Nichols calculator</a>, and try both sets of settings in the <a href="'''+B+'''pid-simulator/">PID loop simulator</a> before loading them into the plant.</p>''',
 faq=[('What is the Tyreus Luyben tuning method?','A closed loop PID tuning rule from 1992 that uses the ultimate gain Ku and ultimate period Pu, like Ziegler Nichols, but gives lower gain and slower integral action for less oscillation.'),
      ('What are the Tyreus Luyben PI settings?','Kc = Ku ÷ 3.2 and Ti = 2.2 × Pu.'),
      ('What are the Tyreus Luyben PID settings?','Kc = Ku ÷ 2.2, Ti = 2.2 × Pu and Td = Pu ÷ 6.3.'),
      ('Is Tyreus Luyben better than Ziegler Nichols?','It is more conservative and more robust, so it usually gives less overshoot and oscillation. Ziegler Nichols reacts faster but often rings too much for process loops.'),
      ('How do I measure the ultimate gain and period?','With integral and derivative off, raise the proportional gain until the loop cycles with a steady amplitude. That gain is Ku and the cycle time is Pu.')],
 ymal=('pid-controller-tuning-guide','PID controller tuning explained'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)};
function f(x){var a=Math.abs(x);return a>=100?x.toFixed(1):a>=10?x.toFixed(2):a>=0.1?x.toFixed(3):x.toPrecision(4)}
function calc(){var ku=+$('tl2-ku').value,pu=+$('tl2-pu').value,u=$('tl2-u').value,m=$('tl2-m').value,w=$('tl2-w');
 if(!(ku>0)||!(pu>0)){w.style.display='';w.textContent='Enter a Ku and a Pu greater than zero.';['kc','ti','td','pb','ki','kd'].forEach(function(k){$('tl2-'+k).textContent='-'});$('tl2-steps').innerHTML='';return}
 w.style.display='none';var pid=m==='PID',kc=pid?ku/2.2:ku/3.2,ti=2.2*pu,td=pid?pu/6.3:0;
 $('tl2-kc').textContent=f(kc);$('tl2-ti').textContent=f(ti)+' '+u;$('tl2-td').textContent=pid?f(td)+' '+u:'not used';
 $('tl2-pb').textContent=f(100/kc)+' %';$('tl2-ki').textContent=f(kc/ti)+' per '+u;$('tl2-kd').textContent=pid?f(kc*td)+' '+u:'not used';
 var st=['Inputs: Ku = '+f(ku)+', Pu = '+f(pu)+' '+u+', '+m+' controller'];
 st.push('Kc = Ku ÷ '+(pid?'2.2':'3.2')+' = '+f(ku)+' ÷ '+(pid?'2.2':'3.2')+' = '+f(kc));
 st.push('Ti = 2.2 × Pu = 2.2 × '+f(pu)+' = '+f(ti)+' '+u);
 if(pid)st.push('Td = Pu ÷ 6.3 = '+f(pu)+' ÷ 6.3 = '+f(td)+' '+u);
 st.push('Proportional band = 100 ÷ Kc = '+f(100/kc)+' %');
 var zk=pid?0.6*ku:0.45*ku;st.push('Ziegler Nichols '+m+' gain would be '+f(zk)+', so Tyreus Luyben gain is '+Math.round((1-kc/zk)*100)+'% lower');
 $('tl2-steps').innerHTML=st.map(function(s){return '<li>'+s+'</li>'}).join('');
 var R=[['Tyreus Luyben','PI',ku/3.2,2.2*pu,0],['Tyreus Luyben','PID',ku/2.2,2.2*pu,pu/6.3],['Ziegler Nichols','P',0.5*ku,0,0],['Ziegler Nichols','PI',0.45*ku,pu/1.2,0],['Ziegler Nichols','PID',0.6*ku,pu/2,pu/8]];
 $('tl2-tab').innerHTML='<thead><tr><th>Rule</th><th>Type</th><th>Kc</th><th>PB %</th><th>Ti ('+u+')</th><th>Td ('+u+')</th></tr></thead><tbody>'+R.map(function(r){return '<tr class="'+(r[0]==='Tyreus Luyben'&&r[1]===m?'tl2-cur':'')+'"><td>'+r[0]+'</td><td>'+r[1]+'</td><td>'+f(r[2])+'</td><td>'+f(100/r[2])+'</td><td>'+(r[3]?f(r[3]):'')+'</td><td>'+(r[4]?f(r[4]):'')+'</td></tr>'}).join('')+'</tbody>'}
Array.prototype.forEach.call(document.querySelectorAll('#tl-app [data-k]'),function(b){b.addEventListener('click',function(){$('tl2-ku').value=b.getAttribute('data-k');$('tl2-pu').value=b.getAttribute('data-p');$('tl2-u').value=b.getAttribute('data-u');calc()})});
['tl2-ku','tl2-pu','tl2-u','tl2-m'].forEach(function(i){$(i).addEventListener('input',calc);$(i).addEventListener('change',calc)});calc();})();''')
