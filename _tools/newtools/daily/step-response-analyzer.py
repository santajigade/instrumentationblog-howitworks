from tools_logic import CSS
EX1='0,50.0 2,51.5 4,54.9 6,58.6 8,61.4 10,62.9 12,63.0 14,62.2 16,61.1 18,60.0 20,59.3 22,59.0 24,59.1 26,59.5 28,59.8 30,60.1 32,60.3 34,60.3 36,60.2 38,60.1 40,60.0 42,59.9 44,59.9 46,59.9 48,59.9 50,60.0 52,60.0 54,60.0 56,60.0 58,60.0 60,60.0'
# negative step on a pressure loop and an overdamped level response (first order, tau 10 s)
EX2='0,8.0 1,7.9 2,7.2 3,6.3 4,5.5 5,5.0 6,4.8 7,4.9 8,5.1 9,5.2 10,5.2 11,5.1 12,5.0 13,5.0 14,5.0 15,5.0'
EX3='0,30.0 5,33.9 10,36.3 15,37.8 20,38.6 25,39.2 30,39.5 35,39.7 40,39.8 45,39.9 50,39.9 55,40.0 60,40.0'
B='https://www.instrumentationblog.in/tools/pid-tuning/'
T=dict(sec='pid-tuning',slug='step-response-analyzer',short='Overshoot, rise time, settling time and decay ratio',
 title='Step Response Analyzer: Overshoot, Rise Time, Settling Time',
 desc='Free step response analyzer: paste time and value data from a loop test to get overshoot, rise time, peak time, settling time and decay ratio.',
 h1='Step Response Analyzer',
 intro='Paste the time and process value pairs recorded after a setpoint or output step, for example from a trend export. The analyzer finds the percent overshoot, 10 to 90 percent rise time, peak time, settling time and decay ratio, and shows every step of the working.',
 pills=['Paste trend data','10 to 90 % rise time','2 % or 5 % settling','Decay ratio'],
 test="document.getElementById('sr1-os').textContent==='30.0 %' && document.getElementById('sr1-tr').textContent==='4.95 s' && document.getElementById('sr1-ts').textContent==='36.0 s' && document.getElementById('sr1-dr').textContent==='0.10' && document.getElementById('sr1-tp').textContent==='12.0 s'",
 css=CSS+'''
.ibuc .sr1-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:12px}
.ibuc .sr1-g input,.ibuc .sr1-g select{width:100%}
.ibuc #sr1-d{width:100%;min-height:120px;font:14px/1.5 Consolas,Menlo,monospace;box-sizing:border-box;border:1.5px solid var(--b);border-radius:10px;padding:8px}
.ibuc .sr1-plot{width:100%;height:auto;background:#fff;border:1px solid var(--b);border-radius:10px;margin:12px 0}''',
 tool='''<div class="ibuc-field"><label for="sr1-d">Time, value pairs (one pair per line or separated by spaces; first sample is the moment of the step)</label><textarea id="sr1-d" spellcheck="false">'''+EX1+'''</textarea></div>
<div class="sr1-g">
<div class="ibuc-field"><label for="sr1-f">Final value (blank uses last sample)</label><input id="sr1-f" type="number" step="any" placeholder="auto"></div>
<div class="ibuc-field"><label for="sr1-b">Settling band</label><select id="sr1-b"><option value="0.02" selected>2 %</option><option value="0.05">5 %</option></select></div>
<div class="ibuc-field"><label for="sr1-u">Output step &Delta;u, % (optional)</label><input id="sr1-u" type="number" step="any" value="5"></div>
</div>
<div class="tl-row" style="margin-top:10px"><span class="tl-small">Examples:</span><button type="button" class="tl-btn" data-x="1">Temperature 50 to 60, underdamped</button><button type="button" class="tl-btn" data-x="2">Pressure 8 to 5 bar, step down</button><button type="button" class="tl-btn" data-x="3">Level 30 to 40 %, no overshoot</button></div>
<div class="ibuc-status ibuc-warn" id="sr1-w" style="display:none"></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Percent overshoot</span><b id="sr1-os"></b></div><div class="ibuc-o main"><span>Rise time (10 to 90 %)</span><b id="sr1-tr"></b></div><div class="ibuc-o main"><span>Settling time</span><b id="sr1-ts"></b></div><div class="ibuc-o"><span>Peak value</span><b id="sr1-yp"></b></div><div class="ibuc-o"><span>Peak time</span><b id="sr1-tp"></b></div><div class="ibuc-o"><span>Decay ratio</span><b id="sr1-dr"></b></div><div class="ibuc-o"><span>Process gain &Delta;y &divide; &Delta;u</span><b id="sr1-k"></b></div></div>
<svg class="sr1-plot" id="sr1-svg" viewBox="0 0 640 240" role="img" aria-label="Step response plot"></svg>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="sr1-steps"></ol></div>''',
 how='''<h2>How Step Response Analysis Works</h2>
<p>A step test is the quickest way to judge a control loop. You change the setpoint (closed loop) or the controller output (open loop) in one step and record the process value. The shape of the response shows how fast and how stable the loop is. This analyzer uses the same definitions as the MATLAB stepinfo function, so the numbers match what control engineers use.</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Measure</th><th>Definition used</th></tr></thead><tbody>
<tr><td>Normalized response</td><td>y<sub>n</sub> = (y &minus; y<sub>0</sub>) &divide; (y<sub>final</sub> &minus; y<sub>0</sub>), so the change runs from 0 to 1 for steps up or down</td></tr>
<tr><td>Percent overshoot</td><td>100 &times; (peak of y<sub>n</sub> &minus; 1), zero if the response never passes the final value</td></tr>
<tr><td>Rise time</td><td>time from 10 % to 90 % of the change, found by linear interpolation between samples</td></tr>
<tr><td>Peak time</td><td>time from the step to the highest point of y<sub>n</sub></td></tr>
<tr><td>Settling time</td><td>first time after which the response stays within &plusmn;2 % (or 5 %) of the change around the final value</td></tr>
<tr><td>Decay ratio</td><td>deviation from final value at the second peak &divide; deviation at the first peak</td></tr>
</tbody></table></div>
<div class="ibuc-fbox">Overshoot % = (y<sub>peak</sub> &minus; y<sub>final</sub>) &divide; (y<sub>final</sub> &minus; y<sub>0</sub>) &times; 100<br>Decay ratio = (y<sub>peak2</sub> &minus; y<sub>final</sub>) &divide; (y<sub>peak1</sub> &minus; y<sub>final</sub>)</div>
<h3>Worked example</h3>
<p>A temperature loop setpoint is stepped from 50 to 60 °C and the value is logged every 2 s (the default data). The first sample is y<sub>0</sub> = 50.0 and the last is y<sub>final</sub> = 60.0, a change of 10.0. The peak is 63.0 at 12 s, so the overshoot is (63.0 &minus; 60.0) &divide; 10.0 = 30.0 %. The 10 % level of 51.0 is crossed at 0 + 2 &times; 1.0 &divide; 1.5 = 1.33 s and the 90 % level of 59.0 at 6 + 2 &times; 0.4 &divide; 2.8 = 6.29 s, so the rise time is 4.95 s. The 2 % band is 59.8 to 60.2; the last sample outside it is 60.3 at 34 s and the value is back on 60.2 at 36 s, so the settling time is 36.0 s. The second peak is 60.3, giving a decay ratio of 0.3 &divide; 3.0 = 0.10.</p>
<h3>Reading the result</h3>
<p>Quarter amplitude decay, a decay ratio of 0.25, is a traditional tuning target, as described by Wade in Basic and Advanced Regulatory Control. Many process loops today are tuned for less, around 0.1 or no overshoot at all, to protect valves and downstream units. For a pure second order system the decay ratio equals the overshoot fraction squared, and the overshoot depends only on the damping ratio: 37 % overshoot means a damping ratio of 0.3.</p>
<div class="ibuc-key"><b>Key insight:</b> sample fast enough. With fewer than about 10 samples during the rise, the peak can fall between samples and the overshoot will read low. Export the trend at the fastest rate the historian allows.</div>
<p>Once you know how the loop responds, retune it with the <a href="'''+B+'''tyreus-luyben-calculator/">Tyreus Luyben calculator</a> or the <a href="'''+B+'''chien-hrones-reswick-calculator/">Chien Hrones Reswick calculator</a>, then repeat the step test to compare.</p>''',
 faq=[('How is percent overshoot calculated from a step response?','Subtract the final value from the peak value and divide by the size of the change (final value minus initial value), then multiply by 100.'),
      ('What is rise time in a step response?','The time the response takes to go from 10 % to 90 % of the way from the initial value to the final value. This is the default definition in MATLAB stepinfo.'),
      ('What is settling time?','The time after the step after which the response stays inside a band around the final value, usually 2 % or 5 % of the size of the change.'),
      ('What is decay ratio in process control?','The ratio of the deviation from the final value at the second peak to the deviation at the first peak. A ratio of 0.25 is called quarter amplitude decay.'),
      ('Is quarter amplitude decay a good tuning target?','It gives a fast response but quite a lot of overshoot and oscillation. Many process loops are now tuned for a decay ratio near 0.1 or for no overshoot.')],
 ymal=('pid-controller-tuning-guide','PID controller tuning guide'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},EX={1:"'''+EX1+'''",2:"'''+EX2+'''",3:"'''+EX3+r'''"};
function fx(x,d){return x.toFixed(d)}
function parse(s){var n=s.replace(/;/g,'\n').split(/[\s]+/),T=[],Y=[];for(var i=0;i<n.length;i++){if(!n[i])continue;var p=n[i].split(','),t=parseFloat(p[0]),y=parseFloat(p[1]);if(p.length===2&&!isNaN(t)&&!isNaN(y)){T.push(t);Y.push(y)}}return {T:T,Y:Y}}
function set(id,v){$(id).textContent=v}
function run(){var d=parse($('sr1-d').value),T=d.T,Y=d.Y,w=$('sr1-w'),st=[],band=parseFloat($('sr1-b').value);
 w.style.display='none';
 ['sr1-os','sr1-tr','sr1-ts','sr1-yp','sr1-tp','sr1-dr','sr1-k'].forEach(function(i){set(i,'')});$('sr1-svg').innerHTML='';
 if(T.length<5){w.textContent='Enter at least 5 time, value pairs such as 0,50 2,51.5 4,54.9';w.style.display='';$('sr1-steps').innerHTML='';return}
 for(var i=1;i<T.length;i++)if(T[i]<=T[i-1]){w.textContent='Times must increase from one sample to the next (check line '+(i+1)+')';w.style.display='';$('sr1-steps').innerHTML='';return}
 var y0=Y[0],fv=$('sr1-f').value.trim(),yf=fv===''?Y[Y.length-1]:parseFloat(fv),dy=yf-y0,t0=T[0];
 if(isNaN(yf)||Math.abs(dy)<1e-12){w.textContent='The final value must differ from the first sample';w.style.display='';$('sr1-steps').innerHTML='';return}
 var n=Y.map(function(y){return (y-y0)/dy});
 st.push('Initial value y0 = '+y0+', final value = '+yf+(fv===''?' (last sample)':' (entered)')+', change = '+fx(dy,3).replace(/\.?0+$/,''));
 function cross(lv){for(var i=1;i<n.length;i++)if(n[i]>=lv){return n[i]===n[i-1]?T[i]:T[i-1]+(lv-n[i-1])/(n[i]-n[i-1])*(T[i]-T[i-1])}return null}
 var t10=cross(0.1),t90=cross(0.9);
 if(t10!==null&&t90!==null){set('sr1-tr',fx(t90-t10,2)+' s');st.push('10 % level '+fx(y0+0.1*dy,3).replace(/\.?0+$/,'')+' reached at '+fx(t10-t0,2)+' s, 90 % level '+fx(y0+0.9*dy,3).replace(/\.?0+$/,'')+' at '+fx(t90-t0,2)+' s, so rise time = '+fx(t90-t10,2)+' s')}
 else{set('sr1-tr','not reached');st.push('The response never reaches 90 % of the change, so there is no rise time')}
 var ip=0;for(i=1;i<n.length;i++)if(n[i]>n[ip])ip=i;
 var os=Math.max(0,n[ip]-1)*100;set('sr1-os',fx(os,1)+' %');set('sr1-yp',String(Y[ip]));set('sr1-tp',fx(T[ip]-t0,1)+' s');
 st.push('Peak '+Y[ip]+' at '+fx(T[ip]-t0,1)+' s; overshoot = ('+Y[ip]+' − '+yf+') ÷ '+fx(dy,3).replace(/\.?0+$/,'')+' × 100 = '+fx(os,1)+' %');
 var j=ip+1;while(j<n.length-1&&!(n[j]<=n[j-1]&&n[j]<=n[j+1]))j++;
 var ip2=-1;for(var k=j+1;k<n.length-1;k++)if(n[k]>=n[k-1]&&n[k]>=n[k+1]){ip2=k;break}
 if(os>0&&ip2>0&&n[ip2]>1){var dr=(n[ip2]-1)/(n[ip]-1);set('sr1-dr',fx(dr,2));st.push('Second peak '+Y[ip2]+' at '+fx(T[ip2]-t0,1)+' s; decay ratio = ('+Y[ip2]+' − '+yf+') ÷ ('+Y[ip]+' − '+yf+') = '+fx(dr,2))}
 else{set('sr1-dr','no oscillation');st.push('No second peak above the final value, so there is no decay ratio to report')}
 var last=-1;for(i=0;i<n.length;i++)if(Math.abs(n[i]-1)>band+1e-9)last=i;
 var lo=yf-band*Math.abs(dy),hi=yf+band*Math.abs(dy),bt='±'+(band*100)+' % band '+fx(Math.min(lo,hi),3).replace(/\.?0+$/,'')+' to '+fx(Math.max(lo,hi),3).replace(/\.?0+$/,'');
 if(last<0){set('sr1-ts','0.0 s');st.push('Every sample is inside the '+bt)}
 else if(last===n.length-1){set('sr1-ts','not settled');st.push('The last sample is still outside the '+bt+': record for longer')}
 else{var a=n[last],b=n[last+1],e=a>1?1+band:1-band,ts=T[last]+(e-a)/(b-a)*(T[last+1]-T[last])-t0;set('sr1-ts',fx(ts,1)+' s');
  st.push('Last sample outside the '+bt+' is '+Y[last]+' at '+fx(T[last]-t0,1)+' s; the response enters the band for good at '+fx(ts,1)+' s')}
 var du=parseFloat($('sr1-u').value);if(!isNaN(du)&&du!==0){var K=dy/du;set('sr1-k',(Math.abs(K)>=10?fx(K,1):fx(K,3))+' per %');st.push('Process gain = '+fx(dy,3).replace(/\.?0+$/,'')+' ÷ '+du+' = '+(Math.abs(K)>=10?fx(K,1):fx(K,3))+' units per % output')}else set('sr1-k','enter Δu');
 $('sr1-steps').innerHTML=st.map(function(x){return '<li>'+x+'</li>'}).join('');
 var W=640,H=240,L=46,R=12,TP=12,BM=28,tm=T[T.length-1]-t0,ymin=Math.min.apply(null,Y.concat([lo,hi])),ymax=Math.max.apply(null,Y.concat([lo,hi])),pad=(ymax-ymin)*0.08||1;ymin-=pad;ymax+=pad;
 function X(t){return L+(t-t0)/tm*(W-L-R)}function Yp(y){return TP+(ymax-y)/(ymax-ymin)*(H-TP-BM)}
 var s='<rect x="'+L+'" y="'+Yp(Math.max(lo,hi))+'" width="'+(W-L-R)+'" height="'+(Yp(Math.min(lo,hi))-Yp(Math.max(lo,hi)))+'" fill="#e6f4ea"/>';
 s+='<line x1="'+L+'" x2="'+(W-R)+'" y1="'+Yp(yf)+'" y2="'+Yp(yf)+'" stroke="#1d7a46" stroke-dasharray="5 4"/>';
 s+='<line x1="'+L+'" x2="'+L+'" y1="'+TP+'" y2="'+(H-BM)+'" stroke="#8a94a6"/><line x1="'+L+'" x2="'+(W-R)+'" y1="'+(H-BM)+'" y2="'+(H-BM)+'" stroke="#8a94a6"/>';
 s+='<polyline fill="none" stroke="#1e63b8" stroke-width="2.5" points="'+T.map(function(t,i){return X(t).toFixed(1)+','+Yp(Y[i]).toFixed(1)}).join(' ')+'"/>';
 s+='<circle cx="'+X(T[ip])+'" cy="'+Yp(Y[ip])+'" r="5" fill="#b02a52"/>';
 s+='<text x="'+(L-6)+'" y="'+(Yp(ymax-pad)+4)+'" text-anchor="end" font-size="12" fill="#475569">'+(Math.round((ymax-pad)*100)/100)+'</text><text x="'+(L-6)+'" y="'+(Yp(ymin+pad)+4)+'" text-anchor="end" font-size="12" fill="#475569">'+(Math.round((ymin+pad)*100)/100)+'</text>';
 s+='<text x="'+L+'" y="'+(H-8)+'" font-size="12" fill="#475569">0 s</text><text x="'+(W-R)+'" y="'+(H-8)+'" text-anchor="end" font-size="12" fill="#475569">'+fx(tm,1).replace(/\.0$/,'')+' s</text>';
 $('sr1-svg').innerHTML=s}
Array.prototype.forEach.call(document.querySelectorAll('[data-x]'),function(b){b.addEventListener('click',function(){$('sr1-d').value=EX[b.getAttribute('data-x')];$('sr1-f').value='';run()})});
['sr1-d','sr1-f','sr1-b','sr1-u'].forEach(function(i){$(i).addEventListener('input',run);$(i).addEventListener('change',run)});run();})();''')
