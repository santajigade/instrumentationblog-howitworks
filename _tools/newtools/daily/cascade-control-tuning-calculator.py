from tools_logic import CSS
B='https://www.instrumentationblog.in/tools/pid-tuning/'
def fld(i,l,v):
    return f'<div class="ibuc-field"><label for="cc-{i}">{l}</label><input id="cc-{i}" type="number" value="{v}" step="any"></div>'
T=dict(sec='pid-tuning',slug='cascade-control-tuning-calculator',short='Inner loop first, then outer, with a speed ratio check',
 title='Cascade Control Tuning Calculator: Inner and Outer PI Settings',
 desc='Free cascade control tuning calculator: enter inner and outer loop FOPDT models to get SIMC PI settings for both loops and check the inner loop is fast enough.',
 h1='Cascade Control Tuning Calculator',
 intro='Enter the step test models of the inner (secondary) loop and the outer (primary) loop. The calculator checks that the inner loop is fast enough, then gives SIMC PI settings for the inner loop first and the outer loop second, the same order you tune them in the plant.',
 pills=['Inner then outer loop','SIMC PI rules','3x and 5x speed check','Kc, Ti and PB'],
 test="document.getElementById('cc-kc1').textContent==='2.500' && document.getElementById('cc-ti1').textContent==='2.000 min' && document.getElementById('cc-kc2').textContent==='1.667' && document.getElementById('cc-ti2').textContent==='10.00 min' && document.getElementById('cc-r').textContent==='6.0'",
 css=CSS+'''
.ibuc .cc-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:12px}
.ibuc .cc-g input{min-width:0}
.ibuc .cc-box{border:1.5px solid var(--b);border-radius:14px;padding:10px 12px 4px;margin:10px 0;background:#fff}
.ibuc .cc-box h3{margin:0 0 8px;font-size:16px}
.ibuc .cc-ok{color:#1d7a35}.ibuc .cc-mid{color:#a86400}.ibuc .cc-bad{color:#b3261e}''',
 tool='''<div class="cc-g">
<div class="ibuc-field"><label for="cc-u">Time unit</label><select id="cc-u"><option value="s">s</option><option value="min" selected>min</option></select></div>
<div class="ibuc-field"><label for="cc-m">Closed loop time constant</label><select id="cc-m"><option value="1" selected>&tau;c = &theta; (tight, SIMC)</option><option value="2">&tau;c = 2&theta; (smoother)</option><option value="3">&tau;c = 3&theta; (robust)</option></select></div>
</div>
<div class="cc-box"><h3>1. Inner loop: CO2 to PV2 (secondary)</h3><div class="cc-g">'''+fld('k1','Process gain K1 (%/%)',0.8)+fld('t1','Time constant &tau;1',2)+fld('d1','Dead time &theta;1',0.5)+'''</div></div>
<div class="cc-box"><h3>2. Speed check: CO2 to PV1 (overall)</h3><div class="cc-g">'''+fld('t0','Overall time constant &tau;0',12)+'''</div></div>
<div class="cc-box"><h3>3. Outer loop: SP2 to PV1, inner loop in auto</h3><div class="cc-g">'''+fld('k2','Process gain K2 (%/%)',1.5)+fld('t2','Time constant &tau;2',10)+fld('d2','Dead time &theta;2',2)+'''</div></div>
<div class="tl-row" style="margin-top:10px"><span class="tl-small">Examples:</span><button type="button" class="tl-btn" data-v="0.8,2,0.5,12,1.5,10,2,min">Reactor temperature to jacket temperature</button><button type="button" class="tl-btn" data-v="1.2,4,1,60,0.9,45,8,s">Level to flow</button><button type="button" class="tl-btn" data-v="1,3,1,7,1,8,3,min">Inner loop too slow</button></div>
<div class="ibuc-status ibuc-warn" id="cc-w" style="display:none"></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Inner Kc1</span><b id="cc-kc1"></b></div><div class="ibuc-o main"><span>Inner Ti1</span><b id="cc-ti1"></b></div><div class="ibuc-o main"><span>Outer Kc2</span><b id="cc-kc2"></b></div><div class="ibuc-o main"><span>Outer Ti2</span><b id="cc-ti2"></b></div><div class="ibuc-o"><span>Speed ratio &tau;0 &divide; &tau;1</span><b id="cc-r"></b></div><div class="ibuc-o"><span>Inner loop verdict</span><b id="cc-v"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="cc-steps"></ol></div>
<h3 style="margin-top:18px">Settings to load</h3>
<div class="ibuc-tw"><table class="ibuc-t" id="cc-tab"></table></div>''',
 how='''<h2>How Cascade Control Tuning Works</h2>
<p>In a cascade loop the outer (primary) controller does not move the valve. Its output is the set point of an inner (secondary) controller that measures an early warning variable, such as jacket temperature for a reactor or flow for a level. The inner loop corrects its own disturbances before they reach the primary variable. Control Engineering puts the condition plainly: the secondary process must react at least three or four times faster than the primary.</p>
<p>The tuning order never changes. Following the Control Guru implementation recipe: tune and test the inner loop with the outer loop in manual, then leave the inner loop in automatic and lock its settings. It is now part of the process the outer loop sees. Step the inner set point SP2, fit a new model to the primary PV1 and tune the outer loop from that model.</p>
<h3>Speed ratio check</h3>
<p>Control Guru compares the time constant of the inner process (CO2 to PV2) with the overall process (CO2 to PV1).</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>&tau;0 &divide; &tau;1</th><th>Inner controller</th></tr></thead><tbody>
<tr><td>below 3</td><td>Inner process not fast enough for PI: use P only</td></tr>
<tr><td>3 to 5</td><td>P only performs about the same as PI: either works</td></tr>
<tr><td>above 5</td><td>PI gives improved performance</td></tr>
</tbody></table></div>
<h3>SIMC PI rules for each loop</h3>
<p>Both loops are tuned here with the SIMC rules of Sigurd Skogestad for a first order plus dead time model with gain K, time constant &tau; and dead time &theta;. The recommended closed loop time constant is &tau;c = &theta;; a larger &tau;c gives smoother and more robust control.</p>
<div class="ibuc-fbox">Kc = (1 &divide; K) &times; &tau; &divide; (&tau;c + &theta;)<br>Ti = min(&tau;, 4 &times; (&tau;c + &theta;))<br>PB % = 100 &divide; Kc, speed ratio = &tau;0 &divide; &tau;1</div>
<h3>Worked example</h3>
<p>A reactor temperature (PV1) cascades onto the jacket temperature (PV2). Inner step test: K1 = 0.8, &tau;1 = 2 min, &theta;1 = 0.5 min. Overall time constant &tau;0 = 12 min, so the ratio is 12 &divide; 2 = 6.0, above 5: use PI on the inner loop.</p>
<p>Inner loop with &tau;c = &theta;1 = 0.5: Kc1 = (1 &divide; 0.8) &times; 2 &divide; 1.0 = 2.500 and Ti1 = min(2, 4 &times; 1.0) = 2.000 min.</p>
<p>With the inner loop in auto, a step of SP2 gives K2 = 1.5, &tau;2 = 10 min, &theta;2 = 2 min. With &tau;c = 2: Kc2 = (1 &divide; 1.5) &times; 10 &divide; 4 = 1.667 and Ti2 = min(10, 16) = 10.00 min. The tool opens with this case.</p>
<div class="ibuc-key"><b>Key insight:</b> never retune the inner loop after the outer loop is tuned. Any change to the inner loop changes the process the outer loop sees, and the outer model must be measured again. Gains here are in percent of span per percent; a negative process gain gives a negative Kc, which means a reverse acting controller.</div>
<p>To get K, &tau; and &theta; from a bump test use the <a href="'''+B+'''step-test-fopdt-calculator/">step test FOPDT calculator</a>. For a single loop use the <a href="'''+B+'''simc-tuning-calculator/">SIMC tuning calculator</a> or the <a href="'''+B+'''lambda-tuning-calculator/">lambda tuning calculator</a>, and convert integral units with the <a href="'''+B+'''pid-units-converter/">PID units converter</a>.</p>''',
 faq=[('Which loop do you tune first in cascade control?','Always the inner (secondary) loop, with the outer loop in manual. Then leave the inner loop in auto and tune the outer loop.'),
      ('How much faster should the inner loop be?','Control Engineering says at least three or four times faster. Control Guru uses a time constant ratio: below 3 use P only, above 5 PI helps.'),
      ('How do I get the outer loop model?','With the inner loop in automatic, step its set point SP2 and fit a first order plus dead time model to the primary PV1.'),
      ('What are the SIMC PI tuning rules?','Kc = (1 &divide; K) &times; &tau; &divide; (&tau;c + &theta;) and Ti = min(&tau;, 4(&tau;c + &theta;)), with &tau;c = &theta; recommended for tight control.'),
      ('Why use P only on the inner loop?','If the inner process is not much faster than the outer one, integral action adds little and can make the two loops fight. P only keeps the inner loop fast and simple.')],
 ymal=('what-is-cascade-control','Cascade Control: Working Principle, Configuration and Industrial Applications'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},IDS=['k1','t1','d1','t0','k2','t2','d2'];
function f(x){var a=Math.abs(x);return a>=100?x.toFixed(1):a>=10?x.toFixed(2):a>=0.1?x.toFixed(3):x.toPrecision(4)}
function simc(k,t,d,m){var tc=m*d;return {tc:tc,kc:t/(k*(tc+d)),ti:Math.min(t,4*(tc+d))}}
function calc(){var v={};IDS.forEach(function(i){v[i]=+$('cc-'+i).value});var u=$('cc-u').value,m=+$('cc-m').value,w=$('cc-w');
 if(!(v.k1!==0&&v.k2!==0&&v.t1>0&&v.t2>0&&v.t0>0&&v.d1>0&&v.d2>0)){w.style.display='';w.textContent='Enter non zero gains and time constants and dead times greater than zero.';['kc1','ti1','kc2','ti2','r','v'].forEach(function(k){$('cc-'+k).textContent='-'});$('cc-steps').innerHTML='';$('cc-tab').innerHTML='';return}
 w.style.display='none';var a=simc(v.k1,v.t1,v.d1,m),b=simc(v.k2,v.t2,v.d2,m),r=v.t0/v.t1,vd,cl;
 if(r<3){vd='Too slow for PI: use P only on the inner loop';cl='cc-bad'}else if(r<=5){vd='P only or PI both work';cl='cc-mid'}else{vd='Fast enough: PI on the inner loop';cl='cc-ok'}
 $('cc-kc1').textContent=f(a.kc);$('cc-ti1').textContent=r<3?'not used':f(a.ti)+' '+u;$('cc-kc2').textContent=f(b.kc);$('cc-ti2').textContent=f(b.ti)+' '+u;
 $('cc-r').textContent=r.toFixed(1);$('cc-v').textContent=vd;$('cc-v').className=cl;
 var st=['Speed check: &tau;0 &divide; &tau;1 = '+f(v.t0)+' &divide; '+f(v.t1)+' = '+r.toFixed(1)+'. '+vd];
 st.push('Inner &tau;c1 = '+m+' &times; &theta;1 = '+f(a.tc)+' '+u);
 st.push('Kc1 = (1 &divide; '+f(v.k1)+') &times; '+f(v.t1)+' &divide; ('+f(a.tc)+' + '+f(v.d1)+') = '+f(a.kc));
 st.push(r<3?'Ti1 not used (P only). With P only expect a small offset in PV2, which the outer loop removes':'Ti1 = min('+f(v.t1)+', 4 &times; '+f(a.tc+v.d1)+') = '+f(a.ti)+' '+u);
 st.push('Lock the inner loop in auto, step SP2 and fit the outer model: K2 = '+f(v.k2)+', &tau;2 = '+f(v.t2)+', &theta;2 = '+f(v.d2)+' '+u);
 st.push('Outer &tau;c2 = '+m+' &times; &theta;2 = '+f(b.tc)+' '+u+', Kc2 = (1 &divide; '+f(v.k2)+') &times; '+f(v.t2)+' &divide; '+f(b.tc+v.d2)+' = '+f(b.kc));
 st.push('Ti2 = min('+f(v.t2)+', 4 &times; '+f(b.tc+v.d2)+') = '+f(b.ti)+' '+u);
 $('cc-steps').innerHTML=st.map(function(s){return '<li>'+s+'</li>'}).join('');
 $('cc-tab').innerHTML='<thead><tr><th>Loop</th><th>Kc</th><th>PB %</th><th>Ti ('+u+')</th></tr></thead><tbody><tr><td>Inner (secondary)</td><td>'+f(a.kc)+'</td><td>'+f(Math.abs(100/a.kc))+'</td><td>'+(r<3?'off':f(a.ti))+'</td></tr><tr><td>Outer (primary)</td><td>'+f(b.kc)+'</td><td>'+f(Math.abs(100/b.kc))+'</td><td>'+f(b.ti)+'</td></tr></tbody>'}
Array.prototype.forEach.call(document.querySelectorAll('#tl-app [data-v]'),function(btn){btn.addEventListener('click',function(){var p=btn.getAttribute('data-v').split(',');IDS.forEach(function(i,n){$('cc-'+i).value=p[n]});$('cc-u').value=p[7];calc()})});
IDS.concat(['u','m']).forEach(function(i){$('cc-'+i).addEventListener('input',calc);$('cc-'+i).addEventListener('change',calc)});calc();})();''')
