from tools_logic import CSS
import html as H
# Answers checked 2026-12-19 against: NEMA "Electric motor terminology and performance characteristics" (Ns = 120 f / poles,
# 50 Hz and 60 Hz speed table, % slip example 1750 / 1800 = 2.78 %, locked rotor current 600 to 700 % of full load,
# design letters), Tutorialspoint "Synchronous speed and slip" (8 poles 50 Hz 750 rpm, 720 rpm gives 4 %, slip 1 at
# standstill), Testbook three phase induction motor formulas (s = 0.02 to 0.05, fr = s f = 2 Hz at 4 %, T proportional
# to V squared so 10 % low voltage gives about 19 % less torque, star delta 1/3 current and torque), P. Abreu FEUP 2026
# "Starting methods for induction motors" (DOL 5 to 8 x rated current, star 1/sqrt3 = 58 % voltage, VFD rectifier,
# DC bus and IGBT PWM inverter, VDC = 1.35 x Vin three phase, constant V/f up to base frequency) and Natural Resources
# Canada VFD pages (rectifier, DC link, IGBT PWM, constant V/Hz; power varies with speed cubed, half speed about
# one eighth power). Number answers recomputed in Python.
Q=[
("What is the synchronous speed of a 4 pole induction motor on a 50 Hz supply?",
 ["750 rpm","1000 rpm","1500 rpm","3000 rpm"],2,"Ns = 120 x f / P = 120 x 50 / 4 = 1500 rpm."),
("What is the synchronous speed of a 2 pole motor on a 60 Hz supply?",
 ["3600 rpm","1800 rpm","3000 rpm","7200 rpm"],0,"Ns = 120 x 60 / 2 = 3600 rpm, the top line of the NEMA 60 Hz speed table."),
("An 8 pole, 50 Hz induction motor runs at 720 rpm. What is its slip?",
 ["2 %","4 %","6 %","30 %"],1,"Ns = 120 x 50 / 8 = 750 rpm. Slip = (750 - 720) / 750 = 0.04, which is 4 %."),
("What is the typical full load slip of a standard induction motor?",
 ["0 %","10 to 20 %","50 %","About 2 to 5 %"],3,"Normal full load slip is about 0.02 to 0.05: near 5 % for small motors and 2 % for large ones."),
("A 50 Hz motor runs with 4 % slip. What is the frequency of the current in its rotor?",
 ["2 Hz","4 Hz","48 Hz","50 Hz"],0,"Rotor frequency fr = s x f = 0.04 x 50 = 2 Hz."),
("What is the slip of an induction motor at the instant of starting (rotor at standstill)?",
 ["0","1, which is 100 %","0.5","It cannot be defined"],1,"With the rotor stopped N = 0, so s = (Ns - 0) / Ns = 1."),
("A direct on line (DOL) start typically draws what starting current?",
 ["About 1 to 1.5 times rated current","About 5 to 8 times rated current","About 15 to 20 times rated current","The same as rated current"],1,"DOL starting current is typically 5 to 8 times rated current; NEMA gives locked rotor current as 600 to 700 % of full load."),
("Compared with a DOL start, a star delta starter reduces the starting line current and torque to about:",
 ["Half","Two thirds","One third","One ninth"],2,"In star the line current and the starting torque both fall to 1/3 of their DOL values."),
("During the star stage of a star delta start, each winding sees what fraction of its rated voltage?",
 ["One third","Half","100 %","1 / square root of 3, about 58 %"],3,"In star each phase winding gets line voltage divided by the square root of 3, which is 0.577, about 58 %."),
("Induction motor torque is proportional to the square of the supply voltage. A 10 % low voltage reduces torque by about:",
 ["19 %","10 %","5 %","30 %"],0,"0.9 squared = 0.81, so torque falls by about 19 %."),
("What are the three main power stages of a variable frequency drive (VFD)?",
 ["Transformer, relay, contactor","Rectifier, DC bus (DC link), inverter","Starter, overload, brake","Capacitor, resistor, inductor"],1,"The rectifier makes DC from the AC supply, the DC bus stores it in capacitors, and the inverter builds a new variable frequency output."),
("Which devices does a modern VFD inverter use to build its output?",
 ["Mechanical relays","Vacuum tubes","IGBTs switched by pulse width modulation (PWM)","Silicon diodes only"],2,"IGBT power transistors switched with PWM create the variable voltage, variable frequency output."),
("A three phase VFD is fed from a 400 V supply. What is its approximate DC bus voltage?",
 ["230 V","400 V","1000 V","540 V"],3,"For a three phase VFD, VDC is about 1.35 x Vin = 1.35 x 400 = 540 V."),
("A VFD keeps V/Hz constant for a 400 V, 50 Hz motor. About what output voltage does it give at 25 Hz?",
 ["100 V","200 V","400 V","800 V"],1,"400 / 50 = 8 V per Hz, so 25 Hz needs 8 x 25 = 200 V."),
("By the affinity laws, a centrifugal fan run at half speed needs about what share of its full speed power?",
 ["One eighth","One half","One quarter","The same power"],0,"Power varies with speed cubed: 0.5 cubed = 0.125, about one eighth."),
]
assert len(Q)==15 and all(len(o)==4 and 0<=c<4 for _,o,c,_ in Q)
def qhtml():
    out=[]
    for i,(q,o,c,e) in enumerate(Q):
        labs=''.join(f'<label><input type="radio" name="mq{i}" value="{j}">{H.escape(t)}</label>' for j,t in enumerate(o))
        out.append(f'<div class="mq-q" data-c="{c}"><h3>{i+1}. {H.escape(q)}</h3>{labs}<div class="mq-ex"><b>Answer:</b> {H.escape(o[c])}. {H.escape(e)}</div></div>')
    return ''.join(out)
D='https://www.instrumentationblog.in/tools/practice-tests/'
T=dict(sec='practice-tests',slug='electrical-motors-quiz',short='15 questions, speed, slip, starters, VFDs',
 title='Electrical Motors and Drives Quiz: 15 Questions with Answers',
 desc='Free electrical motors quiz: 15 questions on synchronous speed, slip, DOL and star delta starting, VFD stages, V/Hz and affinity laws, with instant score.',
 h1='Electrical Motors and Drives Quiz',
 intro='Test your knowledge of three phase induction motors and drives. 15 multiple choice questions on synchronous speed, slip, rotor frequency, DOL and star delta starting, voltage and torque, VFD stages, DC bus voltage, constant V/Hz and the affinity laws. Press Check answers to see your score and a short reason for every answer.',
 pills=['15 questions','Motors and VFDs','Instant score','Explanation for each answer'],
 test="(function(){var Q=document.querySelectorAll('#tl-app .mq-q');if(Q.length!==15||document.getElementById('mq-score').textContent!=='0 of 15 answered')return false;for(var i=0;i<15;i++){var c=+Q[i].getAttribute('data-c');Q[i].querySelectorAll('input')[i<12?c:(c+1)%4].checked=true}document.getElementById('mq-check').click();var s=document.getElementById('mq-score').textContent;document.getElementById('mq-reset').click();return s.indexOf('Score: 12 of 15 (80 %)')===0 && document.getElementById('mq-score').textContent==='0 of 15 answered'})()",
 css=CSS+'''
.ibuc .mq-q{border:1px solid #dde3ea;border-radius:12px;padding:14px 16px;margin:0 0 12px;background:#fff}
.ibuc .mq-q h3{margin:0 0 8px;font-size:16px;line-height:1.4}
.ibuc .mq-q label{display:block;padding:7px 10px;border-radius:8px;cursor:pointer;margin:3px 0;border:1px solid transparent;line-height:1.4}
.ibuc .mq-q label:hover{background:#f4f7fb}
.ibuc .mq-q input{margin-right:8px}
.ibuc .mq-q.ok{border-color:#1d6f42;background:#f2faf5}.ibuc .mq-q.bad{border-color:#b3261e;background:#fdf3f3}
.ibuc .mq-q label.right{background:#e6f4ea;border-color:#1d6f42;font-weight:600}.ibuc .mq-q label.wrong{background:#fde7e9;border-color:#b3261e}
.ibuc .mq-ex{display:none;margin-top:8px;font-size:14px;color:#3d4655}.ibuc .mq-q.done .mq-ex{display:block}
.ibuc .mq-bar{position:sticky;bottom:8px;display:flex;gap:10px;align-items:center;flex-wrap:wrap;background:#1a2333;color:#fff;border-radius:12px;padding:12px 16px;z-index:5}
.ibuc .mq-bar button{background:#f5c400;color:#1a2333;border:0;border-radius:8px;padding:9px 18px;font-weight:700;cursor:pointer;font-size:14px}
.ibuc .mq-bar button.sec{background:#fff}
.ibuc .mq-score{font-weight:700;font-size:16px}''',
 tool='''<h2>Electrical Motors and Drives Quiz: 15 Questions</h2><p class="tl-small">Choose one answer for each question, then press <b>Check answers</b>. Explanations appear after checking.</p>
'''+qhtml()+'''
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="mq-steps"><li>Answer the questions, then press Check answers.</li></ol></div>
<div class="mq-bar"><button type="button" id="mq-check">Check answers</button><button type="button" class="sec" id="mq-reset">Try again</button><span class="mq-score" id="mq-score">0 of 15 answered</span></div>''',
 how='''<h2>What This Electrical Motors Quiz Covers</h2>
<p>Most pumps, fans, agitators and conveyors in a plant are driven by three phase squirrel cage induction motors, started direct on line, by a star delta starter, a soft starter or a variable frequency drive. Instrument and control engineers meet these motors every day through MCC feedback, run signals, VFD speed references and trips. This quiz checks the core numbers behind them.</p>
<h3>Key formulas</h3>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Quantity</th><th>Formula</th><th>Example</th></tr></thead><tbody>
<tr><td>Synchronous speed</td><td>Ns = 120 &times; f &divide; P</td><td>4 poles, 50 Hz: 1500 rpm</td></tr>
<tr><td>Slip</td><td>s = (Ns &minus; N) &divide; Ns</td><td>750 and 720 rpm: 4 %</td></tr>
<tr><td>Rotor frequency</td><td>fr = s &times; f</td><td>4 % at 50 Hz: 2 Hz</td></tr>
<tr><td>Star delta start</td><td>current and torque &divide; 3</td><td>winding voltage &times; 0.577</td></tr>
<tr><td>VFD DC bus (3 phase)</td><td>VDC &asymp; 1.35 &times; Vin</td><td>400 V: 540 V</td></tr>
<tr><td>Constant V/Hz</td><td>V = (Vrated &divide; frated) &times; f</td><td>8 V/Hz &times; 25 Hz = 200 V</td></tr>
<tr><td>Affinity law, power</td><td>P2 = P1 &times; (N2 &divide; N1)&sup3;</td><td>half speed: 12.5 %</td></tr>
</tbody></table></div>
<p>The speed of the rotating field is fixed by supply frequency and pole count: 3000, 1500, 1000 and 750 rpm for 2, 4, 6 and 8 poles at 50 Hz, and 3600, 1800, 1200 and 900 rpm at 60 Hz, as listed by NEMA. The rotor always runs a little slower; that difference, the slip, is what induces rotor current and makes torque.</p>
<p>A DOL start draws about 5 to 8 times rated current. A star delta starter first connects the windings in star, so each winding gets only 58 % of its voltage and the current and torque drop to one third. A VFD avoids the inrush completely: its rectifier, DC bus and IGBT inverter build a new supply whose voltage rises in step with frequency, keeping V/Hz constant up to base frequency.</p>
<h3>Worked example</h3>
<p>An 8 pole motor on 50 Hz has a synchronous speed of 120 &times; 50 &divide; 8 = 750 rpm. Its nameplate says 720 rpm, so the full load slip is (750 &minus; 720) &divide; 750 = 0.04, or 4 %. The rotor current then has a frequency of 0.04 &times; 50 = 2 Hz. The quiz scores the same simple way:</p>
<div class="ibuc-fbox">Score (%) = correct answers &divide; 15 &times; 100<br>12 &divide; 15 &times; 100 = 80 %</div>
<p>The quiz rates 80 % or more as Excellent, 60 % to 79 % as Good and anything lower as a sign to review the explanations and try again.</p>
<div class="ibuc-key"><b>Key insight:</b> the cube law makes speed control the biggest energy saver on fans and pumps. Natural Resources Canada lists about 73 % power at 90 % speed and 42 % at 75 % speed; for systems with static head, the real saving is smaller, so use the square law as a safer estimate.</div>
<p>For more practice take the <a href="'''+D+'''plc-and-signals-quiz/">PLC and signals quiz</a> and the <a href="'''+D+'''analog-electronics-quiz/">analog electronics quiz</a>. When a drive trips, the <a href="https://www.instrumentationblog.in/tools/troubleshooting/vfd-fault-finder/">VFD fault finder</a> lists causes and fixes, and the <a href="https://www.instrumentationblog.in/tools/electrical-selection/contactor-utilization-categories/">contactor utilization categories</a> help pick a starter contactor.</p>''',
 faq=[('How do you calculate the synchronous speed of an induction motor?','Ns = 120 x f / P, where f is the supply frequency in Hz and P is the number of poles. A 4 pole motor on 50 Hz has Ns = 1500 rpm.'),
      ('What is slip in an induction motor?','The difference between synchronous speed and rotor speed as a fraction of synchronous speed: s = (Ns - N) / Ns. Typical full load slip is 2 to 5 %.'),
      ('How much does a star delta starter reduce starting current?','To about one third of the DOL starting current, because each winding gets only 1 / square root of 3 (58 %) of its voltage in star. Starting torque also falls to one third.'),
      ('What are the main parts of a VFD?','A rectifier that converts AC to DC, a DC bus with capacitors, and an IGBT inverter that uses PWM to make a variable voltage, variable frequency output.'),
      ('Why does a VFD save energy on pumps and fans?','For centrifugal loads power varies with speed cubed, so a fan at half speed needs only about one eighth of full speed power.')],
 ymal=('motor-starting-methods-compared','Motor Starting Methods Compared: DOL, Star Delta, Soft Starter, and VFD'),
 js=r'''(function(){var A=document.getElementById('tl-app'),Qs=[].slice.call(A.querySelectorAll('.mq-q')),sc=document.getElementById('mq-score'),st=document.getElementById('mq-steps'),n=Qs.length;
function upd(){var a=Qs.filter(function(q){return q.querySelector('input:checked')}).length;if(!Qs[0].classList.contains('done'))sc.textContent=a+' of '+n+' answered'}
A.addEventListener('change',upd);
document.getElementById('mq-check').addEventListener('click',function(){var s=0,miss=[],un=0;Qs.forEach(function(q,i){var c=q.getAttribute('data-c'),ch=q.querySelector('input:checked'),L=q.querySelectorAll('label');q.classList.add('done');q.classList.remove('ok','bad');[].forEach.call(L,function(l){l.classList.remove('right','wrong')});L[c].classList.add('right');
 if(ch&&ch.value===c){s++;q.classList.add('ok')}else{q.classList.add('bad');miss.push(i+1);if(ch)L[ch.value].classList.add('wrong');else un++}});
 var p=Math.round(s/n*100),r=p>=80?'Excellent':p>=60?'Good, review the explanations':'Keep practising';sc.textContent='Score: '+s+' of '+n+' ('+p+' %) '+r;
 st.innerHTML='<li>Correct answers: '+s+' of '+n+(un?' ('+un+' left blank)':'')+'</li><li>Score = '+s+' &divide; '+n+' &times; 100 = '+p+' %</li><li>Rating: '+r+' (80 % or more Excellent, 60 % or more Good)</li>'+(miss.length?'<li>Review questions: '+miss.join(', ')+'</li>':'<li>All answers correct</li>');
 if(window.gtag)gtag('event','quiz_complete',{quiz:'electrical-motors-quiz',score:p})});
document.getElementById('mq-reset').addEventListener('click',function(){Qs.forEach(function(q){q.classList.remove('done','ok','bad');[].forEach.call(q.querySelectorAll('label'),function(l){l.classList.remove('right','wrong')});[].forEach.call(q.querySelectorAll('input'),function(i){i.checked=false})});st.innerHTML='<li>Answer the questions, then press Check answers.</li>';upd();if(A.scrollIntoView&&window.scrollY>A.offsetTop)A.scrollIntoView()});})();''')
