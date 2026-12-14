from tools_logic import CSS
import html as H
# Answers checked 2026-12-14 against: LibreTexts, Fiore "Inverting and Noninverting Amplifiers" (gains,
# virtual ground, zero input current, follower), All About Circuits "Low pass filters" (fc = 1/(2 pi R C),
# 70.7 %, 500 ohm and 7 µF example), IIT (ISM) Dhanbad ripple factor notes (100 Hz ripple, 1.21 and
# 0.48), Kuphaldt Lessons in Electric Circuits (silicon 0.7 V, germanium 0.3 V), USU ECE 5420
# fundamentals (iC = beta iB, Zener breakdown, voltage regulators), Microchip Developer Help closed loop
# bandwidth (BW = GBWP / noise gain) and the GlobalSpec op amp characteristics excerpt (CMRR, ideal
# infinite). Number answers recomputed in Python.
Q=[
("An inverting op amp amplifier has Rf = 100 k ohm and Ri = 10 k ohm. What is its voltage gain?",
 ["+10","+11","-10","-0.1"],2,"Inverting gain = -Rf / Ri = -100 k / 10 k = -10. The minus sign means the output is inverted."),
("A non inverting amplifier has Rf = 90 k ohm and Ri = 10 k ohm. What is its voltage gain?",
 ["9","10","-9","0.9"],1,"Non inverting gain = 1 + Rf / Ri = 1 + 90 / 10 = 10."),
("In an inverting amplifier with the non inverting input grounded, the inverting input sits at:",
 ["The supply voltage","Half the output voltage","The input voltage","A virtual ground, about 0 V"],3,"Negative feedback holds both inputs at the same voltage, so the inverting input is at a virtual ground."),
("How much current flows into the inputs of an ideal op amp?",
 ["Virtually zero, because the input impedance is infinite","Equal to the output current","1 mA","It depends on the gain"],0,"The ideal op amp model assumes the input current is virtually zero, meaning infinite input impedance."),
("What is the voltage gain of an op amp voltage follower?",
 ["0","1","2","Equal to the open loop gain"],1,"A follower is a non inverting amplifier with Rf = 0, so the gain is 1 + 0 = 1, with very high input impedance."),
("An RC low pass filter uses R = 500 ohm and C = 7 µF. What is its cutoff frequency?",
 ["4.5 Hz","22.7 Hz","45.5 Hz","286 Hz"],2,"fc = 1 / (2 pi R C) = 1 / (2 pi x 500 x 0.000007) = 45.47 Hz."),
("At the cutoff frequency of an RC filter, the output voltage is about what fraction of the input?",
 ["50 %","63.2 %","70.7 %","100 %"],2,"The cutoff is where the output falls to 70.7 % of the input, which is where the capacitive reactance equals the resistance."),
("What is the typical forward voltage drop of a silicon diode?",
 ["0.2 V","0.3 V","0.7 V","1.5 V"],2,"A conducting silicon diode drops about 0.7 V, nearly constant over a wide current range."),
("What is the typical forward voltage drop of a germanium diode?",
 ["0.3 V","0.7 V","1.1 V","2 V"],0,"Germanium diodes drop only about 0.3 V, less than silicon."),
("A full wave rectifier is fed from a 50 Hz supply. What is the ripple frequency at its output?",
 ["25 Hz","50 Hz","100 Hz","150 Hz"],2,"Both half cycles are used, so the ripple is twice the supply frequency: 2 x 50 = 100 Hz."),
("What is the ripple factor of an unfiltered full wave rectifier?",
 ["0.48","1.21","1.41","0.707"],0,"Ripple factor = square root of (pi squared / 8 - 1) = 0.48. A half wave rectifier gives 1.21."),
("A BJT in the active region has beta = 100 and a base current of 20 µA. What is the collector current?",
 ["0.2 mA","2 mA","20 mA","120 µA"],1,"iC = beta x iB = 100 x 20 µA = 2 mA."),
("A Zener diode used as a voltage regulator normally operates in which region?",
 ["Forward bias at 0.7 V","Cut off","Reverse breakdown at its Zener voltage","Saturation"],2,"A Zener conducts in reverse once the reverse voltage reaches its Zener breakdown voltage, which holds the voltage nearly constant."),
("An op amp has a gain bandwidth product of 1 MHz and is used at a closed loop (noise) gain of 100. What is its approximate bandwidth?",
 ["100 Hz","10 kHz","100 kHz","1 MHz"],1,"Closed loop bandwidth is about GBWP / gain = 1 MHz / 100 = 10 kHz."),
("CMRR of an op amp describes its ability to:",
 ["Supply large output currents","Amplify differential signals while rejecting signals common to both inputs","Change its output quickly","Work from a single supply"],1,"CMRR is the ratio of differential (open loop) gain to common mode gain. An ideal op amp has infinite CMRR."),
]
assert len(Q)==15 and all(len(o)==4 and 0<=c<4 for _,o,c,_ in Q)
def qhtml():
    out=[]
    for i,(q,o,c,e) in enumerate(Q):
        labs=''.join(f'<label><input type="radio" name="aq{i}" value="{j}">{H.escape(t)}</label>' for j,t in enumerate(o))
        out.append(f'<div class="aq-q" data-c="{c}"><h3>{i+1}. {H.escape(q)}</h3>{labs}<div class="aq-ex"><b>Answer:</b> {H.escape(o[c])}. {H.escape(e)}</div></div>')
    return ''.join(out)
D='https://www.instrumentationblog.in/tools/practice-tests/'
T=dict(sec='practice-tests',slug='analog-electronics-quiz',short='15 questions, op amps, diodes, filters, rectifiers',
 title='Analog Electronics Quiz: 15 Questions with Answers',
 desc='Free analog electronics quiz: 15 questions on op amp gain, RC filters, diodes, rectifiers, transistors and Zener diodes, with instant score and explanations.',
 h1='Analog Electronics Quiz',
 intro='Test your analog electronics basics. 15 multiple choice questions on inverting and non inverting op amps, virtual ground, RC filter cutoff, silicon and germanium diodes, rectifier ripple, transistor gain, Zener diodes, gain bandwidth and CMRR. Press Check answers to see your score and a short reason for every answer.',
 pills=['15 questions','Op amps and filters','Instant score','Explanation for each answer'],
 test="(function(){var Q=document.querySelectorAll('#tl-app .aq-q');if(Q.length!==15||document.getElementById('aq-score').textContent!=='0 of 15 answered')return false;for(var i=0;i<15;i++){var c=+Q[i].getAttribute('data-c');Q[i].querySelectorAll('input')[i<12?c:(c+1)%4].checked=true}document.getElementById('aq-check').click();var s=document.getElementById('aq-score').textContent;document.getElementById('aq-reset').click();return s.indexOf('Score: 12 of 15 (80 %)')===0 && document.getElementById('aq-score').textContent==='0 of 15 answered'})()",
 css=CSS+'''
.ibuc .aq-q{border:1px solid #dde3ea;border-radius:12px;padding:14px 16px;margin:0 0 12px;background:#fff}
.ibuc .aq-q h3{margin:0 0 8px;font-size:16px;line-height:1.4}
.ibuc .aq-q label{display:block;padding:7px 10px;border-radius:8px;cursor:pointer;margin:3px 0;border:1px solid transparent;line-height:1.4}
.ibuc .aq-q label:hover{background:#f4f7fb}
.ibuc .aq-q input{margin-right:8px}
.ibuc .aq-q.ok{border-color:#1d6f42;background:#f2faf5}.ibuc .aq-q.bad{border-color:#b3261e;background:#fdf3f3}
.ibuc .aq-q label.right{background:#e6f4ea;border-color:#1d6f42;font-weight:600}.ibuc .aq-q label.wrong{background:#fde7e9;border-color:#b3261e}
.ibuc .aq-ex{display:none;margin-top:8px;font-size:14px;color:#3d4655}.ibuc .aq-q.done .aq-ex{display:block}
.ibuc .aq-bar{position:sticky;bottom:8px;display:flex;gap:10px;align-items:center;flex-wrap:wrap;background:#1a2333;color:#fff;border-radius:12px;padding:12px 16px;z-index:5}
.ibuc .aq-bar button{background:#f5c400;color:#1a2333;border:0;border-radius:8px;padding:9px 18px;font-weight:700;cursor:pointer;font-size:14px}
.ibuc .aq-bar button.sec{background:#fff}
.ibuc .aq-score{font-weight:700;font-size:16px}''',
 tool='''<h2>Analog Electronics Quiz: 15 Questions</h2><p class="tl-small">Choose one answer for each question, then press <b>Check answers</b>. Explanations appear after checking.</p>
'''+qhtml()+'''
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="aq-steps"><li>Answer the questions, then press Check answers.</li></ol></div>
<div class="aq-bar"><button type="button" id="aq-check">Check answers</button><button type="button" class="sec" id="aq-reset">Try again</button><span class="aq-score" id="aq-score">0 of 15 answered</span></div>''',
 how='''<h2>What This Analog Electronics Quiz Covers</h2>
<p>Analog circuits handle signals that vary smoothly, such as the 4 to 20 mA and 0 to 10 V signals from field instruments. Inside transmitters, signal conditioners and PLC input cards you find the same few building blocks: op amp amplifiers, RC filters, diodes, rectifiers and transistors. This quiz checks the rules of thumb an instrument engineer uses to read those circuits.</p>
<h3>Key formulas</h3>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Circuit</th><th>Formula</th><th>Example</th></tr></thead><tbody>
<tr><td>Inverting op amp</td><td>Gain = &minus;Rf &divide; Ri</td><td>100 k and 10 k give &minus;10</td></tr>
<tr><td>Non inverting op amp</td><td>Gain = 1 + Rf &divide; Ri</td><td>90 k and 10 k give 10</td></tr>
<tr><td>RC low pass filter</td><td>fc = 1 &divide; (2&pi;RC)</td><td>500 &Omega; and 7 &micro;F give 45.47 Hz</td></tr>
<tr><td>BJT, active region</td><td>iC = &beta; &times; iB</td><td>&beta; 100, 20 &micro;A give 2 mA</td></tr>
<tr><td>Op amp bandwidth</td><td>BW &asymp; GBWP &divide; noise gain</td><td>1 MHz &divide; 100 = 10 kHz</td></tr>
<tr><td>Full wave rectifier</td><td>Ripple frequency = 2 &times; supply frequency</td><td>50 Hz gives 100 Hz</td></tr>
</tbody></table></div>
<p>The op amp formulas come from the ideal model: no input current and, with negative feedback, no voltage between the inputs. That is why the inverting input of an inverting amplifier sits at a virtual ground, and why a voltage follower (Rf = 0) has a gain of exactly 1. Real op amps lose gain at high frequency, which the gain bandwidth product describes.</p>
<p>Diodes drop a nearly constant voltage when conducting: about 0.7 V for silicon and 0.3 V for germanium. A Zener diode is made to work in reverse breakdown, where it holds a steady voltage, so it is used as a simple regulator or reference. A full wave rectifier has a ripple factor of 0.48 without a filter, against 1.21 for a half wave rectifier.</p>
<h3>Worked example</h3>
<p>An RC filter on a transmitter input uses R = 500 &Omega; and C = 7 &micro;F. Its cutoff frequency is 1 &divide; (2 &times; 3.1416 &times; 500 &times; 0.000007) = 45.47 Hz. At that frequency the output is 70.7 % of the input; higher frequencies are reduced further. The quiz scores the same simple way:</p>
<div class="ibuc-fbox">Score (%) = correct answers &divide; 15 &times; 100<br>12 &divide; 15 &times; 100 = 80 %</div>
<p>The quiz rates 80 % or more as Excellent, 60 % to 79 % as Good and anything lower as a sign to review the explanations and try again.</p>
<div class="ibuc-key"><b>Key insight:</b> the RC cutoff formula assumes no load. A real load resistor in parallel with the capacitor shifts the cutoff, so always check the input impedance of the next stage.</div>
<p>For more practice take the <a href="'''+D+'''digital-electronics-quiz/">digital electronics quiz</a> and the <a href="'''+D+'''plc-and-signals-quiz/">PLC and signals quiz</a>. Electronics formulas are also in the <a href="https://www.instrumentationblog.in/calculators/electronics/">electronics calculators</a>.</p>''',
 faq=[('What is the gain of an inverting amplifier?','Gain = minus Rf divided by Ri. With Rf = 100 k ohm and Ri = 10 k ohm the gain is minus 10, and the output is inverted.'),
      ('What is the gain of a non inverting amplifier?','Gain = 1 + Rf / Ri. With Rf = 90 k ohm and Ri = 10 k ohm the gain is 10. A voltage follower has Rf = 0 and a gain of 1.'),
      ('How do you calculate the cutoff frequency of an RC filter?','fc = 1 / (2 pi R C). At that frequency the output is 70.7 % of the input. 500 ohm and 7 µF give 45.47 Hz.'),
      ('What is the forward voltage of a silicon diode?','About 0.7 V when conducting. A germanium diode drops about 0.3 V.'),
      ('Why is the ripple frequency of a full wave rectifier double the supply frequency?','Both half cycles of the AC input are rectified, so there are two output pulses per cycle: 100 Hz from a 50 Hz supply.')],
 ymal=('gain-bandwidth-product-op-amp','Gain Bandwidth Product: Formula, Calculator and Example'),
 js=r'''(function(){var A=document.getElementById('tl-app'),Qs=[].slice.call(A.querySelectorAll('.aq-q')),sc=document.getElementById('aq-score'),st=document.getElementById('aq-steps'),n=Qs.length;
function upd(){var a=Qs.filter(function(q){return q.querySelector('input:checked')}).length;if(!Qs[0].classList.contains('done'))sc.textContent=a+' of '+n+' answered'}
A.addEventListener('change',upd);
document.getElementById('aq-check').addEventListener('click',function(){var s=0,miss=[],un=0;Qs.forEach(function(q,i){var c=q.getAttribute('data-c'),ch=q.querySelector('input:checked'),L=q.querySelectorAll('label');q.classList.add('done');q.classList.remove('ok','bad');[].forEach.call(L,function(l){l.classList.remove('right','wrong')});L[c].classList.add('right');
 if(ch&&ch.value===c){s++;q.classList.add('ok')}else{q.classList.add('bad');miss.push(i+1);if(ch)L[ch.value].classList.add('wrong');else un++}});
 var p=Math.round(s/n*100),r=p>=80?'Excellent':p>=60?'Good, review the explanations':'Keep practising';sc.textContent='Score: '+s+' of '+n+' ('+p+' %) '+r;
 st.innerHTML='<li>Correct answers: '+s+' of '+n+(un?' ('+un+' left blank)':'')+'</li><li>Score = '+s+' &divide; '+n+' &times; 100 = '+p+' %</li><li>Rating: '+r+' (80 % or more Excellent, 60 % or more Good)</li>'+(miss.length?'<li>Review questions: '+miss.join(', ')+'</li>':'<li>All answers correct</li>');
 if(window.gtag)gtag('event','quiz_complete',{quiz:'analog-electronics-quiz',score:p})});
document.getElementById('aq-reset').addEventListener('click',function(){Qs.forEach(function(q){q.classList.remove('done','ok','bad');[].forEach.call(q.querySelectorAll('label'),function(l){l.classList.remove('right','wrong')});[].forEach.call(q.querySelectorAll('input'),function(i){i.checked=false})});st.innerHTML='<li>Answer the questions, then press Check answers.</li>';upd();if(A.scrollIntoView&&window.scrollY>A.offsetTop)A.scrollIntoView()});})();''')
