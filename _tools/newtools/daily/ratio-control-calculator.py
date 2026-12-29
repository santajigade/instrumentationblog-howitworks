from tools_logic import CSS
# Ratio control: controlled flow setpoint = R x wild flow (ABB Application Guide AG/RCS Issue 3 "Ratio Control Systems";
# Control Global, R. Russell Rhinehart, "Why ratio control may be right for the job", 2023: wild 220 gpm on a 0 to 500 gpm
# transmitter reads 44 %, ratio 0.125 gives 27.5 gpm, which is 22 % of a 0 to 125 gpm secondary range; do not multiply percents).
# Percent form: SP% = R x W% x (wild range / controlled range), so the percent ratio gain K = R x Wmax / Cmax.
def calc(w,wmax,r,cmax):
    wp=w/wmax*100; sp=r*w; spp=sp/cmax*100; k=r*wmax/cmax
    return wp,sp,spp,k
cases=[((220,500,0.125,125),(44.0,27.5,22.0,0.5)),   # Control Global example
       ((2,20,4.5,20),(10.0,9.0,45.0,4.5)),          # ABB 2 parts concentrate to 9 parts water, equal ranges
       ((1500,2000,2.5,5000),(75.0,3750.0,75.0,1.0)),# large
       ((0.8,1,0.05,0.1),(80.0,0.04,40.0,0.5))]      # small
for a,e in cases:
    g=calc(*a)
    for x,y in zip(g,e): assert abs(x-y)<1e-9,(a,g,e)
    assert abs(g[3]*g[0]-g[2])<1e-9  # K x W% = SP%
assert abs(4.5-9/2)<1e-12  # ABB ratio setting 9/2

T=dict(sec='pid-tuning',slug='ratio-control-calculator',short='Controlled flow setpoint from wild flow and ratio, with percent scaling',
 title='Ratio Control Calculator: Setpoint from Wild Flow and Ratio',
 desc='Free ratio control calculator: controlled flow setpoint from wild flow and ratio, in engineering units and percent of span, plus the scaled ratio gain.',
 h1='Ratio Control Calculator',
 intro='Enter the wild flow, the desired ratio and the two transmitter ranges. The ratio control calculator gives the controlled flow setpoint in engineering units and in percent of span, the scaled ratio gain to use when the ratio block works in percent, and the highest wild flow the controlled loop can follow.',
 pills=['Setpoint in units and %','Scaled ratio gain','Different transmitter ranges','Range limit check'],
 test="document.getElementById('rc-sp').textContent==='27.50 gpm' && document.getElementById('rc-spp').textContent==='22.00 %' && document.getElementById('rc-wp').textContent==='44.00 %' && document.getElementById('rc-k').textContent==='0.5000'",
 css=CSS+'''
.ibuc .rc-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:12px}
.ibuc .rc-g .tl-row{margin:0}
.ibuc .rc-g input{flex:1;min-width:0}
.ibuc .rc-g select{width:auto}''',
 tool='''<div class="rc-g">
<div class="ibuc-field"><label for="rc-w">Wild flow (measured)</label><div class="tl-row"><input id="rc-w" type="number" value="220" step="any" min="0"><select id="rc-wu"><option>m3/h</option><option>Nm3/h</option><option>kg/h</option><option>t/h</option><option>L/min</option><option selected>gpm</option><option>scfm</option></select></div></div>
<div class="ibuc-field"><label for="rc-wm">Wild flow transmitter range, 0 to</label><input id="rc-wm" type="number" value="500" step="any" min="0"></div>
<div class="ibuc-field"><label for="rc-r">Desired ratio R (controlled per wild)</label><input id="rc-r" type="number" value="0.125" step="any" min="0"></div>
<div class="ibuc-field"><label for="rc-cm">Controlled flow transmitter range, 0 to</label><div class="tl-row"><input id="rc-cm" type="number" value="125" step="any" min="0"><select id="rc-cu"><option>m3/h</option><option>Nm3/h</option><option>kg/h</option><option>t/h</option><option>L/min</option><option selected>gpm</option><option>scfm</option></select></div></div>
</div>
<div class="tl-row" style="margin-top:10px"><span class="tl-small">Examples:</span><button type="button" class="tl-btn" data-v="220,500,0.125,125,gpm,gpm">Additive 220 gpm</button><button type="button" class="tl-btn" data-v="2,20,4.5,20,m3/h,m3/h">Concentrate 2 to 9 water</button><button type="button" class="tl-btn" data-v="1500,2000,2.5,5000,kg/h,kg/h">Blending 1500 kg/h</button></div>
<div class="ibuc-status ibuc-warn" id="rc-x" style="display:none"></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Controlled flow setpoint</span><b id="rc-sp"></b></div><div class="ibuc-o main"><span>Setpoint, % of controlled span</span><b id="rc-spp"></b></div><div class="ibuc-o"><span>Wild flow, % of span</span><b id="rc-wp"></b></div><div class="ibuc-o main"><span>Scaled ratio gain K (percent in, percent out)</span><b id="rc-k"></b></div><div class="ibuc-o"><span>Highest wild flow before the controlled range is full</span><b id="rc-mx"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="rc-steps"></ol></div>''',
 how='''<h2>How Ratio Control Sets the Controlled Flow</h2>
<p>Ratio control keeps one flow in a fixed proportion to another. The flow you measure but do not control is the wild flow. The flow you manipulate is the controlled flow. A ratio station, ratio relay or multiplier block multiplies the measured wild flow by the desired ratio, and the result becomes the setpoint of the controlled flow controller. When the wild flow changes, the setpoint follows it at once.</p>
<div class="ibuc-fbox">Controlled flow setpoint = R &times; wild flow<br>Wild flow % = wild flow &divide; wild range &times; 100<br>Setpoint % = setpoint &divide; controlled range &times; 100<br>Scaled ratio gain K = R &times; wild range &divide; controlled range<br>Setpoint % = K &times; wild flow %</div>
<p>The ABB application guide on ratio control notes that when both streams have the same flow range the ratio setting is used directly, but when the ranges differ a scaling factor must be worked out. That factor is K above. It applies to transmitters ranged from zero. Do not multiply two percent signals together: as Control Global points out, 44 % times 62.5 % gives a meaningless 2750 %&sup2;. Convert to engineering units, multiply, then convert back, or use K.</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Wild flow</th><th>Wild range</th><th>R</th><th>Controlled range</th><th>Setpoint</th><th>Setpoint %</th><th>K</th></tr></thead><tbody>
<tr><td>220 gpm</td><td>0 to 500</td><td>0.125</td><td>0 to 125</td><td>27.5 gpm</td><td>22 %</td><td>0.5</td></tr>
<tr><td>2 m3/h</td><td>0 to 20</td><td>4.5</td><td>0 to 20</td><td>9 m3/h</td><td>45 %</td><td>4.5</td></tr>
<tr><td>1500 kg/h</td><td>0 to 2000</td><td>2.5</td><td>0 to 5000</td><td>3750 kg/h</td><td>75 %</td><td>1.0</td></tr>
</tbody></table></div>
<h3>Worked example</h3>
<p>This is the example from the Control Global article by R. Russell Rhinehart. The wild flow is 220 gpm on a 0 to 500 gpm transmitter, so it reads 220 &divide; 500 &times; 100 = 44 %. The desired ratio is 0.125 gpm of additive per gpm of wild flow. The setpoint is 0.125 &times; 220 = 27.5 gpm. The additive transmitter is ranged 0 to 125 gpm, so the setpoint is 27.5 &divide; 125 &times; 100 = 22 %. In percent terms K = 0.125 &times; 500 &divide; 125 = 0.5, and 0.5 &times; 44 % = 22 %, the same answer. The controlled range is full when the wild flow reaches 125 &divide; 0.125 = 1000 gpm, which is above the wild transmitter range, so this loop can follow every wild flow. The calculator opens with these numbers.</p>
<p>The ABB guide gives a second case: two parts concentrate to nine parts water is a ratio of 2:9, so with concentrate as the wild flow the ratio setting is 9 &divide; 2 = 4.5.</p>
<div class="ibuc-key"><b>Key insight:</b> the controlled flow loop must be fast, about five times faster than anything acting on its setpoint, or the ratio will drift during changes. With a differential pressure flow transmitter, extract the square root first so the ratio is applied to flow, not to differential pressure.</div>
<h3>Practical points</h3>
<p>Check that the controlled transmitter range covers R times the highest expected wild flow; if it does not, the setpoint clamps at 100 % and the ratio is lost. When an operator or an analyser trims the ratio, the trim controller output becomes R. For tuning the inner flow loop see the <a href="https://www.instrumentationblog.in/tools/pid-tuning/cascade-control-tuning-calculator/">cascade control tuning calculator</a> and the <a href="https://www.instrumentationblog.in/tools/pid-tuning/lambda-tuning-calculator/">lambda tuning calculator</a>. To convert flow units first use the <a href="https://www.instrumentationblog.in/tools/process-tools/flow-rate-calculator/">flow rate calculator</a>.</p>''',
 faq=[('What is ratio control?','A control scheme that keeps a controlled flow at a set proportion of a measured wild flow by multiplying the wild flow by a ratio to make the controlled flow setpoint.'),
      ('What is a wild flow?','The flow that is measured but not controlled by the ratio loop. The controlled flow follows it.'),
      ('How do you scale a ratio when transmitter ranges differ?','Multiply the ratio by the wild range and divide by the controlled range. The result K converts wild flow percent directly to setpoint percent for zero based ranges.'),
      ('Can you multiply two percent signals in a ratio block?','No. Convert to engineering units, multiply the wild flow by the ratio, then convert the result to percent of the controlled range.'),
      ('Where is ratio control used?','Blending, fuel and air ratio on burners, chemical dosing and additive injection, where one stream must stay proportional to another.')],
 ymal=('what-is-ratio-control-in-process-industries','Ratio Control in Process Industries: Working Principle, Applications and Configuration'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)};
function f(x,n){return (+x+(x<0?-1e-9:1e-9)).toFixed(n)}
function g(x){return String(+(+x).toPrecision(6))}
function nf(x){var a=Math.abs(x);return a>=1000?f(x,0):a>=100?f(x,1):a>=1?f(x,2):f(x,4)}
function calc(){var w=parseFloat($('rc-w').value),wm=parseFloat($('rc-wm').value),r=parseFloat($('rc-r').value),cm=parseFloat($('rc-cm').value),wu=$('rc-wu').value,cu=$('rc-cu').value,x=$('rc-x'),st=[];
 x.style.display='none';
 if(!(w>=0&&wm>0&&r>0&&cm>0)){['rc-sp','rc-spp','rc-wp','rc-k','rc-mx'].forEach(function(i){$(i).textContent='enter values above 0'});$('rc-steps').innerHTML='';return}
 var wp=w/wm*100,sp=r*w,spp=sp/cm*100,k=r*wm/cm,mx=cm/r;
 $('rc-sp').textContent=nf(sp)+' '+cu;$('rc-spp').textContent=f(spp,2)+' %';$('rc-wp').textContent=f(wp,2)+' %';$('rc-k').textContent=f(k,4);$('rc-mx').textContent=nf(mx)+' '+wu;
 var m=[];if(w>wm)m.push('The wild flow is above its transmitter range.');if(spp>100)m.push('The setpoint is above the controlled transmitter range, so it will clamp at 100 % and the ratio will not be held. Re range the controlled transmitter or lower the ratio.');
 if(m.length){x.textContent=m.join(' ');x.style.display=''}
 st.push('Wild flow % = '+g(w)+' / '+g(wm)+' &times; 100 = '+f(wp,2)+' %');
 st.push('Setpoint = R &times; wild flow = '+g(r)+' &times; '+g(w)+' = '+nf(sp)+' '+cu);
 st.push('Setpoint % = '+nf(sp)+' / '+g(cm)+' &times; 100 = '+f(spp,2)+' %');
 st.push('K = R &times; wild range / controlled range = '+g(r)+' &times; '+g(wm)+' / '+g(cm)+' = '+f(k,4)+', check: '+f(k,4)+' &times; '+f(wp,2)+' % = '+f(k*wp,2)+' %');
 st.push('Highest wild flow the controlled range can follow = '+g(cm)+' / '+g(r)+' = '+nf(mx)+' '+wu+(mx>=wm?', above the wild range, so the whole range is covered':', below the wild range of '+g(wm)+' '+wu));
 $('rc-steps').innerHTML=st.map(function(s){return '<li>'+s+'</li>'}).join('')}
['rc-w','rc-wm','rc-r','rc-cm'].forEach(function(i){$(i).addEventListener('input',calc)});['rc-wu','rc-cu'].forEach(function(i){$(i).addEventListener('change',calc)});
Array.prototype.forEach.call(document.querySelectorAll('.tl-btn[data-v]'),function(b){b.addEventListener('click',function(){var v=b.getAttribute('data-v').split(',');$('rc-w').value=v[0];$('rc-wm').value=v[1];$('rc-r').value=v[2];$('rc-cm').value=v[3];$('rc-wu').value=v[4];$('rc-cu').value=v[5];calc()})});
calc();})();''')
