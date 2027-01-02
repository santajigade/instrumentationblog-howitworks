from tools_logic import CSS
import json, math
# NIST ITS 90 thermocouple reference functions (NIST Monograph 175 / SRD 60; same functions in IEC 60584 1).
# Coefficients taken from the thermocouples_reference package (source_NIST.py, "NIST SRD 60"), c0..cn ascending, mV and degC.
# Cross checked in this run: first coefficient of every type against the OMEGA Z198 to Z201 coefficient pages, and
# table EMF values: K -200 -5.891, -100 -3.554, 100 4.096, 200 8.138, 500 20.644, 1000 41.276, 1300 52.410, 1372 54.886
# (NIST Monograph 175 table, UBC and UPenn copies); E -100 -5.237, 100 6.319, 500 37.005; S 100 0.646, 500 4.233,
# 1000 9.587, 1500 15.582, 1768 18.693 (its90.nist.gov type_s.tab); range end EMFs J 69.553, T 20.872, T -200 -5.603,
# B 13.820 (OMEGA voltage limits).
C={"B":[[0.0,630.615,[0.0,-0.00024650818346,5.9040421171e-06,-1.3257931636e-09,1.5668291901e-12,-1.694452924e-15,6.2990347094e-19],None],[630.615,1820.0,[-3.8938168621,0.0285717474700,-8.4885104785e-05,1.5785280164e-07,-1.6835344864e-10,1.1109794013e-13,-4.4515431033e-17,9.8975640821e-21,-9.3791330289e-25],None]],
"E":[[-270.0,0.0,[0.0,0.058665508708,4.5410977124e-05,-7.7998048686e-07,-2.5800160843e-08,-5.9452583057e-10,-9.3214058667e-12,-1.0287605534e-13,-8.0370123621e-16,-4.3979497391e-18,-1.6414776355e-20,-3.9673619516e-23,-5.5827328721e-26,-3.4657842013e-29],None],[0.0,1000.0,[0.0,0.05866550871,4.5032275582e-05,2.8908407212e-08,-3.3056896652e-10,6.502440327e-13,-1.9197495504e-16,-1.2536600497e-18,2.1489217569e-21,-1.4388041782e-24,3.5960899481e-28],None]],
"J":[[-210.0,760.0,[0.0,0.050381187815,3.04758369300e-05,-8.568106572e-08,1.3228195295e-10,-1.7052958337e-13,2.0948090697e-16,-1.2538395336e-19,1.5631725697e-23],None],[760.0,1200.0,[296.45625681,-1.4976127786,0.0031787103924,-3.1847686701e-06,1.5720819004e-09,-3.0691369056e-13],None]],
"K":[[-270.0,0.0,[0.0,0.039450128025,2.3622373598e-05,-3.2858906784e-07,-4.9904828777e-09,-6.7509059173e-11,-5.7410327428e-13,-3.1088872894e-15,-1.0451609365e-17,-1.9889266878e-20,-1.6322697486e-23],None],[0.0,1372.0,[-0.017600413686,0.038921204975,1.8558770032e-05,-9.9457592874e-08,3.1840945719e-10,-5.6072844889e-13,5.6075059059e-16,-3.2020720003e-19,9.7151147152e-23,-1.2104721275e-26],[0.1185976,-0.0001183432,126.9686]]],
"N":[[-270.0,0.0,[0.0,0.026159105962,1.0957484228e-05,-9.3841111554e-08,-4.6412039759e-11,-2.6303357716e-12,-2.2653438003e-14,-7.6089300791e-17,-9.3419667835e-20],None],[0.0,1300.0,[0.0,0.025929394601,1.571014188e-05,4.3825627237e-08,-2.5261169794e-10,6.4311819339e-13,-1.0063471519e-15,9.9745338992e-19,-6.0863245607e-22,2.0849229339e-25,-3.0682196151e-29],None]],
"R":[[-50.0,1064.18,[0.0,0.00528961729765,1.39166589782e-05,-2.38855693017e-08,3.56916001063e-11,-4.62347666298e-14,5.00777441034e-17,-3.73105886191e-20,1.57716482367e-23,-2.81038625251e-27],None],[1064.18,1664.5,[2.95157925316,-0.00252061251332,1.59564501865e-05,-7.64085947576e-09,2.05305291024e-12,-2.93359668173e-16],None],[1664.5,1768.1,[152.232118209,-0.268819888545,0.000171280280471,-3.45895706453e-08,-9.34633971046e-15],None]],
"S":[[-50.0,1064.18,[0.0,0.00540313308631,1.2593428974e-05,-2.32477968689e-08,3.22028823036e-11,-3.31465196389e-14,2.55744251786e-17,-1.25068871393e-20,2.71443176145e-24],None],[1064.18,1664.5,[1.32900444085,0.00334509311344,6.54805192818e-06,-1.64856259209e-09,1.29989605174e-14],None],[1664.5,1768.1,[146.628232636,-0.25843051675200003,0.163693574641e-03,-0.330439046987e-07,-0.943223690612e-14],None]],
"T":[[-270.0,0.0,[0.0,0.038748106364,4.4194434347e-05,1.1844323105e-07,2.0032973554e-08,9.0138019559e-10,2.2651156593e-11,3.6071154205e-13,3.8493939883e-15,2.8213521925e-17,1.4251594779e-19,4.8768662286e-22,1.079553927e-24,1.3945027062e-27,7.9795153927e-31],None],[0.0,400.0,[0.0,0.038748106364,3.329222788e-05,2.0618243404e-07,-2.1882256846e-09,1.0996880928e-11,-3.0815758772e-14,4.547913529e-17,-2.7512901673e-20],None]]}
# verify this hand copy against the package (exact) and against published table values
import thermocouples_reference.source_NIST as _S
for _k,_tc in _S.thermocouples.items():
    for _a,_b in zip(C[_k],_tc.func.table):
        _pc=[float(x) for x in list(_b[2])[::-1]]
        assert _a[0]==_b[0] and _a[1]==_b[1] and len(_a[2])==len(_pc) and all(abs(x-y)<=1e-12*abs(y)+1e-40 for x,y in zip(_a[2],_pc)),(_k,_a[0])
def emf(t,T):
    for lo,hi,c,g in C[T]:
        if lo<=t<=hi:
            v=sum(ci*t**i for i,ci in enumerate(c))
            if g: v+=g[0]*math.exp(g[1]*(t-g[2])**2)
            return v
REF={'K':{-200:-5.891,-100:-3.554,100:4.096,200:8.138,500:20.644,1000:41.276,1300:52.410,1372:54.886},'E':{-100:-5.237,100:6.319,500:37.005},
     'S':{100:0.646,500:4.233,1000:9.587,1500:15.582,1768:18.693},'J':{1200:69.553},'T':{400:20.872,-200:-5.603},'B':{1820:13.820}}
for _T,_d in REF.items():
    for _t,_v in _d.items(): assert abs(round(emf(_t,_T),3)-_v)<6e-4,(_T,_t)
DATA=json.dumps(C,separators=(',',':'))

T=dict(sec='process-tools',slug='thermocouple-emf-table',short='Types K, J, T, E, N, R, S, B to ITS 90',
 title='Thermocouple EMF Table: mV to °C and °C to mV (ITS 90)',
 desc='Free thermocouple EMF table and converter: mV to °C and °C to mV for types K, J, T, E, N, R, S and B to NIST ITS 90 and IEC 60584 1, with cold junction.',
 h1='Thermocouple EMF Table and mV to °C Converter',
 intro='Pick the thermocouple type, enter a temperature or a millivolt reading and get the other value from the NIST ITS 90 reference functions (the same functions as IEC 60584 1). Add the cold junction temperature to correct a real meter reading, and browse the full EMF table for the type.',
 pills=['8 thermocouple types','°C to mV and mV to °C','Cold junction correction','Full EMF table'],
 test="document.getElementById('tce-out').textContent==='20.644 mV' && document.getElementById('tce-hot').textContent==='20.644 mV' && document.querySelector('#tce-tab tr.pk td').textContent==='500'",
 css=CSS+'''
.ibuc .tce-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:12px}
.ibuc .tce-tw{max-height:420px;overflow:auto}
.ibuc #tce-tab th{position:sticky;top:0;white-space:nowrap}
.ibuc #tce-tab tr.pk td{background:#d2efdc;font-weight:700}
.ibuc #tce-tab tbody tr{cursor:pointer}''',
 tool='''<div class="tce-g"><div class="ibuc-field"><label for="tce-t">Thermocouple type</label><select id="tce-t"><option value="K" selected>Type K</option><option value="J">Type J</option><option value="T">Type T</option><option value="E">Type E</option><option value="N">Type N</option><option value="R">Type R</option><option value="S">Type S</option><option value="B">Type B</option></select></div>
<div class="ibuc-field"><label for="tce-m">Convert</label><select id="tce-m"><option value="t" selected>°C to mV</option><option value="v">mV to °C</option></select></div>
<div class="ibuc-field"><label for="tce-x" id="tce-xl">Hot junction temperature (°C)</label><input type="number" id="tce-x" value="500" step="any"></div>
<div class="ibuc-field"><label for="tce-cj">Cold junction temperature (°C)</label><input type="number" id="tce-cj" value="0" step="any"></div></div>
<div class="tl-ex">Examples: <button type="button" data-t="K" data-m="t" data-x="500" data-c="0">K 500 °C</button><button type="button" data-t="J" data-m="v" data-x="5.269" data-c="0">J 5.269 mV</button><button type="button" data-t="K" data-m="v" data-x="19.644" data-c="25">K 19.644 mV at 25 °C</button><button type="button" data-t="S" data-m="t" data-x="1000" data-c="0">S 1000 °C</button></div>
<div class="ibuc-out"><div class="ibuc-o main"><span id="tce-ol">Meter reading</span><b id="tce-out"></b></div><div class="ibuc-o"><span>EMF of hot junction (ref 0 °C)</span><b id="tce-hot"></b></div><div class="ibuc-o"><span>EMF of cold junction (ref 0 °C)</span><b id="tce-cjv"></b></div><div class="ibuc-o"><span>Sensitivity here</span><b id="tce-s"></b></div><div class="ibuc-o"><span>Range of the type</span><b id="tce-r"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="tce-steps"></ol></div>
<div class="tce-g"><div class="ibuc-field"><label for="tce-st">Table step</label><select id="tce-st"><option value="10" selected>10 °C</option><option value="50">50 °C</option><option value="100">100 °C</option></select></div>
<div class="ibuc-field"><label for="tce-q">Find a temperature in the table (°C)</label><input type="number" id="tce-q" placeholder="for example 250" step="any"></div></div>
<div class="ibuc-tw tce-tw"><table class="ibuc-t" id="tce-tab"><thead><tr><th>°C</th><th>mV</th><th>µV per °C</th></tr></thead><tbody></tbody></table></div>
<p class="tl-small">EMF in millivolts with the reference junction at 0 °C, from the NIST ITS 90 reference functions (NIST Monograph 175, IEC 60584 1). Tolerance of real sensors is set by their class, not by this table.</p>''',
 how='''<h2>How a Thermocouple EMF Table Works</h2>
<p>A thermocouple makes a small voltage (EMF) that depends on the temperature difference between the measuring (hot) junction and the reference (cold) junction. Reference tables give this EMF with the cold junction held at exactly 0 °C. The values in this tool come from the NIST ITS 90 reference functions published in NIST Monograph 175, which are the same functions used in IEC 60584 1 and ASTM E230.</p>
<p>Each type has one or more polynomials for E as a function of t, in mV with t in °C. Type K adds a small exponential term above 0 °C.</p>
<div class="ibuc-fbox">E(t) = c<sub>0</sub> + c<sub>1</sub>t + c<sub>2</sub>t<sup>2</sup> + ... + c<sub>n</sub>t<sup>n</sup><br>Type K, 0 to 1372 °C: add a<sub>0</sub> e<sup>a<sub>1</sub>(t &minus; 126.9686)<sup>2</sup></sup>, a<sub>0</sub> = 0.118597600, a<sub>1</sub> = &minus;0.0001183432<br>Meter reading = E(t hot) &minus; E(t cold)</div>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Type</th><th>Range (°C)</th><th>mV at 100 °C</th><th>mV at 500 °C</th><th>mV at 1000 °C</th><th>µV per °C near 100 °C</th></tr></thead><tbody>
<tr><td>K</td><td>&minus;270 to 1372</td><td>4.096</td><td>20.644</td><td>41.276</td><td>41.4</td></tr>
<tr><td>J</td><td>&minus;210 to 1200</td><td>5.269</td><td>27.393</td><td>57.953</td><td>54.4</td></tr>
<tr><td>T</td><td>&minus;270 to 400</td><td>4.279</td><td>none</td><td>none</td><td>46.8</td></tr>
<tr><td>E</td><td>&minus;270 to 1000</td><td>6.319</td><td>37.005</td><td>76.373</td><td>67.5</td></tr>
<tr><td>N</td><td>&minus;270 to 1300</td><td>2.774</td><td>16.748</td><td>36.256</td><td>29.6</td></tr>
<tr><td>R</td><td>&minus;50 to 1768.1</td><td>0.647</td><td>4.471</td><td>10.506</td><td>7.5</td></tr>
<tr><td>S</td><td>&minus;50 to 1768.1</td><td>0.646</td><td>4.233</td><td>9.587</td><td>7.3</td></tr>
<tr><td>B</td><td>0 to 1820</td><td>0.033</td><td>1.242</td><td>4.834</td><td>very low</td></tr>
</tbody></table></div>
<h3>Worked example</h3>
<p>A Type K thermocouple sits in a furnace at 500 °C with the cold junction at 0 °C. The reference function gives E(500) = 20.644 mV, which is exactly the value in the NIST table. This is the default case in the tool above.</p>
<p>In a real transmitter the cold junction is the terminal block, say at 25 °C. E(25) = 1.000 mV, so the meter reads only 20.644 &minus; 1.000 = 19.644 mV. To get the temperature back, add the cold junction EMF: 19.644 + 1.000 = 20.644 mV, then look up 20.644 mV, which is 500.0 °C. Press the "K 19.644 mV at 25 °C" example to see this.</p>
<div class="ibuc-key"><b>Key insight:</b> always add the cold junction EMF in millivolts, never the cold junction temperature in degrees. The curve is not a straight line, so adding 25 °C to the temperature read from 19.644 mV gives the wrong answer.</div>
<h3>mV to °C</h3>
<p>The tool finds the temperature by solving E(t) = mV on the reference function by bisection, so the forward and reverse values always agree. NIST also publishes approximate inverse polynomials; their error is up to a few hundredths of a degree, so the result here can differ from them in the last digit. Type B gives almost no output below 50 °C and its curve dips below zero near 21 °C, so mV to °C for Type B is given from 50 °C up only, and the cold junction hardly matters for it.</p>
<p>Related: <a href="https://www.instrumentationblog.in/tools/wire-color-codes/thermocouple-color-codes/">thermocouple color codes</a>, the <a href="https://www.instrumentationblog.in/tools/practice-tests/rtd-and-thermocouple-quiz/">RTD and thermocouple quiz</a> and the <a href="https://www.instrumentationblog.in/calculators/temperature/">temperature calculators</a>.</p>''',
 faq=[('What is the mV of a Type K thermocouple at 100 °C?','4.096 mV with the reference junction at 0 °C, from the NIST ITS 90 table. At 500 °C it is 20.644 mV and at 1000 °C 41.276 mV.'),
      ('How do you convert thermocouple mV to temperature?','Add the EMF of the cold junction temperature to the measured mV, then find the temperature that gives that total EMF in the reference table or function for the thermocouple type.'),
      ('Why is a thermocouple table referenced to 0 °C?','Because the EMF depends on the difference between the two junctions. Fixing the reference junction at 0 °C, an ice point, gives one standard table that any reading can be corrected to.'),
      ('Which thermocouple type has the highest output?','Type E, about 68 µV per °C near 100 °C. Type J and Type T follow, while Types R, S and B give only a few µV per °C.'),
      ('Are NIST ITS 90 and IEC 60584 1 thermocouple tables the same?','Yes. IEC 60584 1 uses the same ITS 90 reference functions published in NIST Monograph 175, so the EMF values agree.')],
 ymal=('cold-junction-compensation-in-thermocouple','How to Implement Cold Junction Compensation in Thermocouple Measurements'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},C='''+DATA+''';
function lo(T){return T==='B'?0:C[T][0][0]}function hi(T){var s=C[T];return s[s.length-1][1]}
function E(t,T){var s=C[T],k,i,v,c;for(k=0;k<s.length;k++){if(t>=s[k][0]&&t<=s[k][1]){c=s[k][2];v=0;for(i=c.length-1;i>=0;i--)v=v*t+c[i];if(s[k][3]){var g=s[k][3];v+=g[0]*Math.exp(g[1]*(t-g[2])*(t-g[2]))}return v}}return NaN}
function S(t,T){var a=Math.max(lo(T),t-0.5),b=Math.min(hi(T),t+0.5);return (E(b,T)-E(a,T))/(b-a)*1000}
function inv(mv,T){var a=T==='B'?50:lo(T),b=hi(T),m,i;if(mv<E(a,T)||mv>E(b,T))return NaN;for(i=0;i<80;i++){m=(a+b)/2;if(E(m,T)<mv)a=m;else b=m}return (a+b)/2}
function f3(x){var s=x.toFixed(3);return s==='-0.000'?'0.000':s}function f1(x){var s=x.toFixed(1);return s==='-0.0'?'0.0':s}
function num(s){return s.replace('-','\u2212')}
var last=null,lastMv=20.644,lastT=500;
function table(){var T=$('tce-t').value,st=+$('tce-st').value,a=Math.ceil(lo(T)/st)*st,b=hi(T),h=[],t;
 for(t=a;t<=b+1e-9;t+=st)h.push('<tr data-t="'+t+'"><td>'+t+'</td><td>'+num(f3(E(t,T)))+'</td><td>'+f1(S(t,T))+'</td></tr>');
 if(Math.abs((t-st)-b)>1e-9)h.push('<tr data-t="'+b+'"><td>'+b+'</td><td>'+num(f3(E(b,T)))+'</td><td>'+f1(S(b,T))+'</td></tr>');
 $('tce-tab').querySelector('tbody').innerHTML=h.join('');
 Array.prototype.forEach.call(document.querySelectorAll('#tce-tab tbody tr'),function(r){r.addEventListener('click',function(){$('tce-m').value='t';$('tce-x').value=r.getAttribute('data-t');calc()})})}
function mark(t,scroll){var rows=document.querySelectorAll('#tce-tab tbody tr'),best=null,bd=1e9;
 Array.prototype.forEach.call(rows,function(r){r.classList.remove('pk');var d=Math.abs(+r.getAttribute('data-t')-t);if(d<bd){bd=d;best=r}});
 if(best&&isFinite(t)){best.classList.add('pk');if(scroll){var w=best.parentNode.parentNode.parentNode;w.scrollTop=best.offsetTop-w.clientHeight/2}}}
function calc(){var T=$('tce-t').value,m=$('tce-m').value,x=parseFloat($('tce-x').value),cj=parseFloat($('tce-cj').value),st=[],L=lo(T),H=hi(T);
 $('tce-xl').textContent=m==='t'?'Hot junction temperature (°C)':'Measured EMF at the terminals (mV)';$('tce-ol').textContent=m==='t'?'Meter reading':'Hot junction temperature';
 $('tce-r').textContent=num(String(L))+' to '+H+' °C, '+num(f3(E(L,T)))+' to '+f3(E(H,T))+' mV';
 function bad(msg){['tce-out','tce-hot','tce-cjv','tce-s'].forEach(function(k){$(k).textContent='out of range'});$('tce-steps').innerHTML='<li>'+msg+'</li>';mark(NaN)}
 if(isNaN(x)||isNaN(cj))return bad('Enter a number in both boxes.');
 if(cj<L||cj>H)return bad('The cold junction temperature must be inside the Type '+T+' range, '+L+' to '+H+' °C.');
 var ec=E(cj,T);$('tce-cjv').textContent=num(f3(ec))+' mV';
 st.push('Type '+T+' reference function (NIST ITS 90, IEC 60584 1), valid '+num(String(L))+' to '+H+' °C.');
 st.push('Cold junction at '+num(String(cj))+' °C: E('+num(String(cj))+') = '+num(f3(ec))+' mV.');
 if(m==='t'){if(x<L||x>H)return bad('Type '+T+' is defined from '+L+' to '+H+' °C. Enter a temperature in that range.');
  var eh=E(x,T),r=eh-ec;$('tce-hot').textContent=num(f3(eh))+' mV';$('tce-out').textContent=num(f3(r))+' mV';$('tce-s').textContent=f1(S(x,T))+' µV/°C';
  st.push('Hot junction at '+num(String(x))+' °C: E('+num(String(x))+') = '+num(f3(eh))+' mV.');
  st.push('Meter reading = E(hot) \u2212 E(cold) = '+num(f3(eh))+' \u2212 '+num(f3(ec))+' = '+num(f3(r))+' mV.');last=x;lastT=x;lastMv=+f3(r)}
 else{var tot=x+ec,t=inv(tot,T);
  if(isNaN(t))return bad('A total EMF of '+num(f3(tot))+' mV is outside the Type '+T+' range'+(T==='B'?' (Type B is solved from 50 °C up)':'')+'.');
  $('tce-hot').textContent=num(f3(tot))+' mV';$('tce-out').textContent=num(f1(t))+' °C';$('tce-s').textContent=f1(S(t,T))+' µV/°C';
  st.push('Add the cold junction EMF: '+num(f3(x))+' + '+num(f3(ec))+' = '+num(f3(tot))+' mV (hot junction EMF referred to 0 °C).');
  st.push('Solve E(t) = '+num(f3(tot))+' mV on the reference function: t = '+num(f1(t))+' °C.');last=t;lastT=+f1(t);lastMv=x}
 $('tce-steps').innerHTML=st.map(function(s){return '<li>'+s+'</li>'}).join('');mark(last,true)}
$('tce-t').addEventListener('change',function(){table();calc()});$('tce-st').addEventListener('change',function(){table();calc()});
$('tce-m').addEventListener('change',function(){$('tce-x').value=$('tce-m').value==='v'?lastMv:lastT;calc()});
['tce-x','tce-cj'].forEach(function(k){$(k).addEventListener('input',calc);$(k).addEventListener('change',calc)});
$('tce-q').addEventListener('input',function(){var v=parseFloat($('tce-q').value);if(!isNaN(v))mark(v,true)});
Array.prototype.forEach.call(document.querySelectorAll('.tl-ex button'),function(b){b.addEventListener('click',function(){$('tce-t').value=b.getAttribute('data-t');$('tce-m').value=b.getAttribute('data-m');$('tce-x').value=b.getAttribute('data-x');$('tce-cj').value=b.getAttribute('data-c');table();calc()})});
table();calc();})();''')
