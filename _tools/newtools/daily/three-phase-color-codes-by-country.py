from tools_logic import CSS
import json
SW={'Brown':'#8b5a2b','Black':'#111111','Grey':'#8c8c8c','Blue':'#1e63b8','Light blue':'#5fa8e8','Red':'#d32f2f','Yellow':'#f5c400','White':'#ffffff','Orange':'#f57c00','Green':'#2e9e44','Green yellow':'repeating-linear-gradient(135deg,#2e9e44 0 7px,#f5c400 7px 14px)'}
R=[
 ('iec','IEC 60445 (Europe and IEC countries)','Brown','Black','Grey','Blue','Green yellow','IEC 60445','Neutral is often called light blue. The protective earth colour is reserved for earth only.'),
 ('uk','UK, current (BS 7671)','Brown','Black','Grey','Blue','Green yellow','BS 7671, harmonised with IEC','Introduced in 2004 and required for new work from 2006. Mixed old and new colours need a warning notice.'),
 ('ukold','UK, before 2004','Red','Yellow','Blue','Black','Green yellow','Old BS 7671 colours','Very old installations may have a plain green earth. Still found in many existing buildings.'),
 ('us208','USA, 120/208 V (common practice)','Black','Red','Blue','White','Green','NEC (neutral and ground only)','NEC fixes only the neutral (white or grey) and the ground (green, green yellow or bare). Phase colours are custom.'),
 ('us480','USA, 277/480 V (common practice)','Brown','Orange','Yellow','Grey','Green','NEC (neutral and ground only)','Grey neutral separates the 480 V system from a white 208 V neutral in the same building.'),
 ('ca','Canada (CEC)','Red','Black','Blue','White','Green','Canadian Electrical Code','Ground may also be green yellow. Note that L1 is red, not black as in the USA.'),
 ('in','India (common practice)','Red','Yellow','Blue','Black','Green','Traditional R Y B practice','Earth may be green or green yellow. Follows the legacy UK scheme; check the project specification for IEC colours on new panels.'),
 ('cn','China (traditional practice)','Yellow','Green','Red','Light blue','Green yellow','Traditional GB practice','Neutral may also be black. Some new installations use the IEC brown, black, grey scheme.'),
]
ROWS=''.join(f'<tr data-k="{k}"><td>{n}</td><td>{a}</td><td>{b}</td><td>{c}</td><td>{nn}</td><td>{pe}</td></tr>' for k,n,a,b,c,nn,pe,s,t in R)
OPTS=lambda d:''.join(f'<option value="{k}"{" selected" if k==d else ""}>{n}</option>' for k,n,*_ in R)
DATA=json.dumps(dict(S=SW,R={k:dict(n=n,c=[a,b,c,nn,pe],s=s,t=t) for k,n,a,b,c,nn,pe,s,t in R}))
B='https://www.instrumentationblog.in/tools/wire-color-codes/'
T=dict(sec='wire-color-codes',slug='three-phase-color-codes-by-country',short='L1 L2 L3 N PE colours for IEC, UK, US, Canada, India',
 title='Three Phase Color Codes by Country: L1 L2 L3 N PE Chart',
 desc='Free three phase color codes by country tool: see L1, L2, L3, neutral and earth colours for IEC, UK old and new, USA, Canada, India and China, and compare two.',
 h1='Three Phase Color Codes by Country',
 intro='Pick a country or standard to see the colour of each three phase conductor: L1, L2, L3, neutral and protective earth. Pick a second one to see how the colours map when you work on an old installation or on equipment from another country.',
 pills=['IEC 60445 colours','UK old and new','USA 208 V and 480 V','Canada, India, China'],
 test="document.getElementById('pc3-m1').textContent==='Red becomes Brown' && document.getElementById('pc3-n').textContent==='Black becomes Blue' && document.querySelectorAll('#pc3-tab tbody tr').length===8",
 css=CSS+'''
.ibuc .pc3-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:12px}
.ibuc .pc3-w{display:flex;flex-wrap:wrap;gap:10px;margin:12px 0}
.ibuc .pc3-c{display:flex;flex-direction:column;align-items:center;gap:6px;border:1.5px solid var(--b);border-radius:12px;padding:8px 10px;background:#fff;min-width:86px;font-size:13px;text-align:center}
.ibuc .pc3-c i{display:block;width:44px;height:16px;border-radius:8px;border:1.5px solid #555}
.ibuc .pc3-c b{font-size:15px}
.ibuc tr.pc3-cur td{background:#f3edfc;font-weight:700}''',
 tool='''<div class="pc3-g">
<div class="ibuc-field"><label for="pc3-a">Existing installation</label><select id="pc3-a">'''+OPTS('ukold')+'''</select></div>
<div class="ibuc-field"><label for="pc3-b">Compare with</label><select id="pc3-b">'''+OPTS('iec')+'''</select></div>
</div>
<div class="tl-row" style="margin-top:10px"><span class="tl-small">Examples:</span><button type="button" class="tl-btn" data-a="ukold" data-b="uk">UK old to new</button><button type="button" class="tl-btn" data-a="us208" data-b="ca">USA 208 V vs Canada</button><button type="button" class="tl-btn" data-a="in" data-b="iec">India vs IEC</button></div>
<h3 id="pc3-ha" style="margin-top:12px"></h3><div class="pc3-w" id="pc3-wa"></div>
<h3 id="pc3-hb"></h3><div class="pc3-w" id="pc3-wb"></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>L1</span><b id="pc3-m1"></b></div><div class="ibuc-o main"><span>L2</span><b id="pc3-m2"></b></div><div class="ibuc-o main"><span>L3</span><b id="pc3-m3"></b></div><div class="ibuc-o"><span>Neutral</span><b id="pc3-n"></b></div><div class="ibuc-o"><span>Protective earth</span><b id="pc3-pe"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="pc3-steps"></ol></div>
<h3 style="margin-top:18px">All countries</h3>
<div class="ibuc-field"><label for="pc3-q">Search the chart</label><input type="text" id="pc3-q" placeholder="for example UK, brown, 480" autocomplete="off"></div>
<div class="ibuc-tw"><table class="ibuc-t" id="pc3-tab"><thead><tr><th>Country or standard</th><th>L1</th><th>L2</th><th>L3</th><th>Neutral</th><th>Earth</th></tr></thead><tbody>'''+ROWS+'''</tbody></table></div>''',
 how='''<h2>How Three Phase Colour Codes Work</h2>
<p>Every three phase supply has three line conductors (L1, L2 and L3, also called R Y B, A B C or U V W on motors), usually a neutral, and a protective earth. The insulation colour tells the electrician which is which. The colours are set by national rules, so the same wire colour can mean a different conductor in two countries.</p>
<p>Most of the world now follows IEC 60445, which gives brown, black and grey for the three lines, blue for neutral and green with a yellow stripe for protective earth. The green yellow combination is reserved for earth everywhere it is used. North America is the main exception: the NEC in the USA only fixes the neutral and ground colours, and common practice uses different phase colours for 208 V and 480 V systems.</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Region</th><th>L1</th><th>L2</th><th>L3</th><th>N</th><th>PE</th></tr></thead><tbody>
<tr><td>IEC 60445, UK now</td><td>Brown</td><td>Black</td><td>Grey</td><td>Blue</td><td>Green yellow</td></tr>
<tr><td>UK before 2004</td><td>Red</td><td>Yellow</td><td>Blue</td><td>Black</td><td>Green yellow</td></tr>
<tr><td>USA 208 V</td><td>Black</td><td>Red</td><td>Blue</td><td>White</td><td>Green</td></tr>
<tr><td>USA 480 V</td><td>Brown</td><td>Orange</td><td>Yellow</td><td>Grey</td><td>Green</td></tr>
<tr><td>Canada</td><td>Red</td><td>Black</td><td>Blue</td><td>White</td><td>Green</td></tr>
</tbody></table></div>
<h3>The UK change</h3>
<p>BS 7671 harmonised the UK with the IEC colours in 2004, and the new colours became mandatory for new work from 2006. The danger is that blue was a line colour in the old scheme and is the neutral in the new one, and black was the old neutral but is now a line. Where old and new colours meet in one board, a warning notice is required.</p>
<div class="ibuc-fbox">Old UK to new: Red &rarr; Brown, Yellow &rarr; Black, Blue &rarr; Grey<br>Neutral: Black &rarr; Blue, Earth: Green yellow stays Green yellow</div>
<h3>Worked example</h3>
<p>An engineer adds a new IEC wired feeder to an old UK distribution board. With "UK, before 2004" as the existing installation and "IEC 60445" as the comparison, the tool shows L1 Red becomes Brown, L2 Yellow becomes Black, L3 Blue becomes Grey, neutral Black becomes Blue and earth stays Green yellow. This is the default view above.</p>
<div class="ibuc-key"><b>Key insight:</b> never identify a conductor by colour alone on an unknown installation. Old, foreign or repaired wiring can break any scheme. Prove dead, check phase rotation with a meter and follow the labels at both ends.</div>
<h3>North America</h3>
<p>In the USA the NEC requires the grounded conductor (neutral) to be white or grey and the equipment ground to be green, green with yellow stripes or bare. Phase colours are a matter of local practice: black, red and blue for 120/208 V and brown, orange and yellow for 277/480 V. Canada uses red, black and blue for the three phases with a white neutral.</p>
<p>For single phase and DC colours see the <a href="'''+B+'''electrical-wire-color-codes/">electrical wire color codes</a> tool and the <a href="'''+B+'''control-panel-wiring-color-code/">control panel wiring color code</a>. For sensor cables see the <a href="'''+B+'''m12-connector-pinout/">M12 connector pinout</a>.</p>''',
 faq=[('What are the IEC three phase wire colours?','Under IEC 60445: L1 brown, L2 black, L3 grey, neutral blue and protective earth green with a yellow stripe.'),
      ('What were the old UK three phase colours?','Red, yellow and blue for the three lines, black for neutral and green yellow for earth. They were replaced by the IEC colours from 2004.'),
      ('What are the US three phase wire colours?','Common practice is black, red and blue for 120/208 V and brown, orange and yellow for 277/480 V. The NEC only fixes the neutral (white or grey) and ground (green or bare).'),
      ('What colour is the neutral in a three phase system?','Blue under IEC and in the UK now, black in the old UK and Indian practice, and white or grey in North America.'),
      ('What are the three phase colours in Canada?','Red for L1, black for L2 and blue for L3, with a white neutral and a green or green yellow ground.')],
 ymal=('cable-color-codes-wiring-for-field-instruments','Cable Color Codes for Field Instruments: IEC, NEC and Thermocouple Wiring Standards'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},D='''+DATA+r''',L=['L1','L2','L3','Neutral','Earth'],O=['pc3-m1','pc3-m2','pc3-m3','pc3-n','pc3-pe'];
function sw(r){return r.c.map(function(c,i){var s=D.S[c];return '<span class="pc3-c">'+L[i]+'<i style="background:'+s+'"></i><b>'+c+'</b></span>'}).join('')}
function run(){var ka=$('pc3-a').value,kb=$('pc3-b').value,a=D.R[ka],b=D.R[kb],st=[];
 $('pc3-ha').textContent=a.n;$('pc3-wa').innerHTML=sw(a);$('pc3-hb').textContent=b.n;$('pc3-wb').innerHTML=sw(b);
 st.push('Existing: '+a.n+', per '+a.s+'. '+a.t);st.push('Compared with: '+b.n+', per '+b.s+'. '+b.t);
 for(var i=0;i<5;i++){var t=a.c[i]===b.c[i]?a.c[i]+' stays '+b.c[i]:a.c[i]+' becomes '+b.c[i];$(O[i]).textContent=t;st.push(L[i]+': '+t)}
 st.push('Always confirm by testing and by the labels; colours on site may not follow the scheme.');
 $('pc3-steps').innerHTML=st.map(function(x){return '<li>'+x+'</li>'}).join('');
 Array.prototype.forEach.call(document.querySelectorAll('#pc3-tab tbody tr'),function(r){var k=r.getAttribute('data-k');r.className=(k===ka||k===kb)?'pc3-cur':''})}
Array.prototype.forEach.call(document.querySelectorAll('#tl-app [data-a]'),function(x){x.addEventListener('click',function(){$('pc3-a').value=x.getAttribute('data-a');$('pc3-b').value=x.getAttribute('data-b');run()})});
$('pc3-a').addEventListener('change',run);$('pc3-b').addEventListener('change',run);
$('pc3-q').addEventListener('input',function(){var q=this.value.toLowerCase().trim();Array.prototype.forEach.call(document.querySelectorAll('#pc3-tab tbody tr'),function(r){r.style.display=(!q||r.textContent.toLowerCase().indexOf(q)>=0)?'':'none'})});
run();})();''')
