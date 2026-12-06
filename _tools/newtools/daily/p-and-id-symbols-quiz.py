from tools_logic import CSS
import html as H
# Every answer checked against ANSI/ISA S5.1 1984 (R1992) text and the Control Engineering
# "How to read P&IDs" summary of it (Harrold, 2000). Questions on symbols whose drawing could not be
# verified (PLC symbol, fail action letters, interlock symbol) were left out on purpose.
Q=[
("A plain circle (balloon) with no horizontal line through it shows an instrument that is:",
 ["Mounted in the main control room panel","Field mounted (local), at the process","Behind the panel, out of reach","A computer function"],1,
 "ISA 5.1: no line places the device or function in the field (local)."),
("A circle with one solid horizontal line across its middle means the function is:",
 ["In the primary location (main control room), normally accessible to the operator","Field mounted","At an auxiliary (local) panel","Not normally accessible to the operator"],0,
 "A single solid bar marks the primary location, accessible to the operator for normal use."),
("A circle with a dashed horizontal line shows a device that is:",
 ["Out of service","Field mounted and portable","Behind the panel or elsewhere not normally accessible to the operator","Shared between two loops"],2,
 "ISA 5.1 defines behind the panel as not normally accessible to the operator, drawn with a dashed bar."),
("A circle with a double horizontal line means the instrument is located:",
 ["In the field","At an auxiliary location accessible to the operator, such as a local panel","Inside a PLC","Behind the main panel"],1,
 "A double line indicates an auxiliary location, accessible to the operator."),
("A circle drawn inside a square represents:",
 ["A discrete hardware instrument","A computer function","An interlock","Shared display, shared control, typically a DCS function"],3,
 "Shared control and display elements are circles surrounded by a square."),
("On an ISA 5.1 P&ID, a hexagon instrument symbol stands for:",
 ["A computer function","A control valve","A flow element","A safety relief device"],0,
 "Computer functions are shown by a hexagon."),
("A signal line with pairs of short slashes (//) drawn along it is a:",
 ["Electric signal","Capillary tube","Pneumatic signal","Software link"],2,
 "The pneumatic signal line is drawn with double forward slash marks."),
("A signal line made of small circles (bubbles) shows a:",
 ["Hydraulic signal","Internal system link (software or data link)","Mechanical link","Process connection"],1,
 "ISA 5.1 draws the internal system link, a software or data link, as a line with bubbles."),
("In ISA 5.1 (1984), a dashed line between two instrument balloons most commonly shows a:",
 ["Pneumatic signal","Process line","Capillary tube","Electric signal"],3,
 "The dashed line is the electric signal symbol; ISA recommends using it consistently on a drawing."),
("A control valve changes flow on the output of a level controller. Its correct tag letters are:",
 ["FV","FCV","LV","VL"],2,
 "The first letter follows the measured or initiating variable, not the manipulated one, so it is LV, not FV."),
("In the tag PDT, what does the letter D mean?",
 ["Differential, a modifier of the first letter P","Display","Damper","Drive"],0,
 "D after the first letter is a modifier: P becomes differential pressure, so PDT is a differential pressure transmitter."),
("In the tag TIC 103, the number 103 is the:",
 ["Set point in degrees","Loop number shared by all instruments in that loop","Drawing sheet number","Instrument range"],1,
 "Each instrument within a loop carries the same loop number; TIC 103 is the controller of loop 103."),
("The tag PCV identifies a:",
 ["Pressure control valve that is self actuated (a regulator)","Pressure check valve","Pump control valve","Pressure calibration valve"],0,
 "ISA 5.1 gives PCV as the example of a self actuated control valve: C (control) comes before V (valve)."),
("An alarm tagged LAL means:",
 ["Level alarm, latching","Level alarm low","Loop alarm list","Local alarm light"],1,
 "L as a readout modifier restricts the alarm A to a low alarm only, so LAL is level alarm low."),
("The instrument tag FQI is a:",
 ["Flow quality indicator","Flow quick indicator","Flow totalizing indicator (integrate, totalize)","Frequency indicator"],2,
 "Q is the integrate or totalize modifier, so FQI indicates total flow, for example a totalizer display."),
]
assert len(Q)==15 and all(len(o)==4 and 0<=c<4 for _,o,c,_ in Q)
def qhtml():
    out=[]
    for i,(q,o,c,e) in enumerate(Q):
        labs=''.join(f'<label><input type="radio" name="pq{i}" value="{j}">{H.escape(t)}</label>' for j,t in enumerate(o))
        out.append(f'<div class="pq-q" data-c="{c}"><h3>{i+1}. {H.escape(q)}</h3>{labs}<div class="pq-ex"><b>Answer:</b> {H.escape(o[c])}. {H.escape(e)}</div></div>')
    return ''.join(out)

T=dict(sec='practice-tests',slug='p-and-id-symbols-quiz',short='15 questions, ISA 5.1 symbols and tags',
 title='P&ID Symbols Quiz: 15 ISA 5.1 Questions with Answers',
 desc='Free P&ID symbols quiz: 15 questions on ISA 5.1 instrument balloons, signal lines and tag letters, with instant score and an explanation for every answer.',
 h1='P&ID Symbols Quiz',
 intro='Test how well you read P&ID symbols. 15 multiple choice questions on ISA 5.1 instrument balloons, location bars, signal lines and tag letters. Pick an answer for each, press Check answers and every question shows the right answer with a short reason.',
 pills=['15 questions','ISA 5.1 symbols','Instant score','Explanation for each answer'],
 test="(function(){var Q=document.querySelectorAll('#tl-app .pq-q');if(Q.length!==15||document.getElementById('pq-score').textContent!=='0 of 15 answered')return false;for(var i=0;i<15;i++){var c=+Q[i].getAttribute('data-c');Q[i].querySelectorAll('input')[i<12?c:(c+1)%4].checked=true}document.getElementById('pq-check').click();var s=document.getElementById('pq-score').textContent;document.getElementById('pq-reset').click();return s.indexOf('Score: 12 of 15 (80 %)')===0 && document.getElementById('pq-score').textContent==='0 of 15 answered'})()",
 css=CSS+'''
.ibuc .pq-q{border:1px solid #dde3ea;border-radius:12px;padding:14px 16px;margin:0 0 12px;background:#fff}
.ibuc .pq-q h3{margin:0 0 8px;font-size:16px;line-height:1.4}
.ibuc .pq-q label{display:block;padding:7px 10px;border-radius:8px;cursor:pointer;margin:3px 0;border:1px solid transparent;line-height:1.4}
.ibuc .pq-q label:hover{background:#f4f7fb}
.ibuc .pq-q input{margin-right:8px}
.ibuc .pq-q.ok{border-color:#1d6f42;background:#f2faf5}.ibuc .pq-q.bad{border-color:#b3261e;background:#fdf3f3}
.ibuc .pq-q label.right{background:#e6f4ea;border-color:#1d6f42;font-weight:600}.ibuc .pq-q label.wrong{background:#fde7e9;border-color:#b3261e}
.ibuc .pq-ex{display:none;margin-top:8px;font-size:14px;color:#3d4655}.ibuc .pq-q.done .pq-ex{display:block}
.ibuc .pq-bar{position:sticky;bottom:8px;display:flex;gap:10px;align-items:center;flex-wrap:wrap;background:#1a2333;color:#fff;border-radius:12px;padding:12px 16px;z-index:5}
.ibuc .pq-bar button{background:#f5c400;color:#1a2333;border:0;border-radius:8px;padding:9px 18px;font-weight:700;cursor:pointer;font-size:14px}
.ibuc .pq-bar button.sec{background:#fff}
.ibuc .pq-score{font-weight:700;font-size:16px}''',
 tool='''<h2>P&amp;ID Symbols Quiz: 15 Questions</h2><p class="tl-small">Choose one answer for each question, then press <b>Check answers</b>. Explanations appear after checking. Answers follow ANSI/ISA 5.1.</p>
'''+qhtml()+'''
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="pq-steps"><li>Answer the questions, then press Check answers.</li></ol></div>
<div class="pq-bar"><button type="button" id="pq-check">Check answers</button><button type="button" class="sec" id="pq-reset">Try again</button><span class="pq-score" id="pq-score">0 of 15 answered</span></div>''',
 how='''<h2>How to Read P&amp;ID Instrument Symbols</h2>
<p>Every instrument on a piping and instrumentation diagram is drawn with three pieces of information: a shape that says what kind of device it is, a bar that says where it is located, and a tag that says what it measures and what it does. All three come from ANSI/ISA 5.1, Instrumentation Symbols and Identification. This quiz checks each of them.</p>
<h3>Shape and location</h3>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Symbol</th><th>Meaning</th></tr></thead><tbody>
<tr><td>Circle</td><td>Discrete instrument (its own hardware)</td></tr>
<tr><td>Circle inside a square</td><td>Shared display, shared control (DCS)</td></tr>
<tr><td>Hexagon</td><td>Computer function</td></tr>
<tr><td>No line</td><td>Field mounted (local)</td></tr>
<tr><td>Single solid line</td><td>Primary location, accessible to the operator</td></tr>
<tr><td>Double line</td><td>Auxiliary location, accessible to the operator</td></tr>
<tr><td>Dashed line</td><td>Behind the panel, not normally accessible</td></tr>
</tbody></table></div>
<p>Signal lines follow the same idea. A line with double slashes is a pneumatic signal, a dashed line is an electric signal and a line of small bubbles is a software or data link inside a system.</p>
<h3>Reading the tag letters</h3>
<p>The first letter is the measured or initiating variable: F flow, L level, P pressure, T temperature, A analysis. A modifier can follow it, such as D for differential or Q for integrate or totalize. The succeeding letters give the function: I indicate, R record, C control, T transmit, A alarm, S switch, V valve, E primary element. The number after the letters is the loop number, and every device in one loop shares it.</p>
<p>The first letter always follows the variable that starts the action, not the one being changed. A valve throttling flow to hold a tank level is an LV, because the level loop drives it.</p>
<h3>Worked example</h3>
<p>Tag LIC 101 inside a circle with one solid bar, inside a square: L is level, I is indicate, C is control, 101 is the loop. The square around the circle makes it a shared (DCS) function and the solid bar puts it in the main control room. So it is a level indicating controller running in the DCS, operator accessible.</p>
<p>Scoring works the same simple way. If you answer 12 of the 15 questions correctly:</p>
<div class="ibuc-fbox">Score (%) = correct answers &divide; 15 &times; 100<br>12 &divide; 15 &times; 100 = 80 %</div>
<p>The quiz rates 80 % or more as Excellent, 60 % to 79 % as Good and anything lower as a sign to review the explanations and try again.</p>
<div class="ibuc-key"><b>Key insight:</b> read a balloon in the order shape, bar, letters, number. Most mistakes come from naming a valve by what it moves (flow) rather than what controls it (level, pressure or temperature).</div>
<p>To look up any symbol while you study, use the <a href="https://www.instrumentationblog.in/tools/pid-symbols/p-and-id-instrument-symbols/">P&amp;ID instrument symbols</a> chart, the <a href="https://www.instrumentationblog.in/tools/pid-symbols/p-and-id-line-symbols/">P&amp;ID line symbols</a> chart and the <a href="https://www.instrumentationblog.in/tools/pid-symbols/p-and-id-abbreviations/">P&amp;ID abbreviations</a> list. For more practice try the <a href="https://www.instrumentationblog.in/tools/practice-tests/plc-and-signals-quiz/">PLC and signals quiz</a>.</p>''',
 faq=[('What does a circle with a line through it mean on a P&ID?','A single solid horizontal line means the instrument or function is in the primary location, usually the main control room, and is accessible to the operator. No line means field mounted.'),
      ('What does a dashed line inside an instrument bubble mean?','The device is behind the panel or in another place that is not normally accessible to the operator, as defined in ISA 5.1.'),
      ('What does a circle inside a square mean on a P&ID?','It is a shared display, shared control function, which in practice is usually a DCS function shown on the operator screens.'),
      ('How do you read an instrument tag like PDT 205?','P is pressure, D is the differential modifier, T is transmit and 205 is the loop number. So it is the differential pressure transmitter of loop 205.'),
      ('Which standard defines P&ID instrument symbols?','ANSI/ISA 5.1, Instrumentation Symbols and Identification. Many companies add their own legend sheet on top of it, so always check the project legend.')],
 ymal=('piping-and-instrumentation-diagram','The ultimate guide to reading a piping and instrumentation diagram'),
 js=r'''(function(){var A=document.getElementById('tl-app'),Qs=[].slice.call(A.querySelectorAll('.pq-q')),sc=document.getElementById('pq-score'),st=document.getElementById('pq-steps'),n=Qs.length;
function upd(){var a=Qs.filter(function(q){return q.querySelector('input:checked')}).length;if(!Qs[0].classList.contains('done'))sc.textContent=a+' of '+n+' answered'}
A.addEventListener('change',upd);
document.getElementById('pq-check').addEventListener('click',function(){var s=0,miss=[],un=0;Qs.forEach(function(q,i){var c=q.getAttribute('data-c'),ch=q.querySelector('input:checked'),L=q.querySelectorAll('label');q.classList.add('done');q.classList.remove('ok','bad');[].forEach.call(L,function(l){l.classList.remove('right','wrong')});L[c].classList.add('right');
 if(ch&&ch.value===c){s++;q.classList.add('ok')}else{q.classList.add('bad');miss.push(i+1);if(ch)L[ch.value].classList.add('wrong');else un++}});
 var p=Math.round(s/n*100),r=p>=80?'Excellent':p>=60?'Good, review the explanations':'Keep practising';sc.textContent='Score: '+s+' of '+n+' ('+p+' %) '+r;
 st.innerHTML='<li>Correct answers: '+s+' of '+n+(un?' ('+un+' left blank)':'')+'</li><li>Score = '+s+' &divide; '+n+' &times; 100 = '+p+' %</li><li>Rating: '+r+' (80 % or more Excellent, 60 % or more Good)</li>'+(miss.length?'<li>Review questions: '+miss.join(', ')+'</li>':'<li>All answers correct</li>');
 if(window.gtag)gtag('event','quiz_complete',{quiz:'p-and-id-symbols-quiz',score:p})});
document.getElementById('pq-reset').addEventListener('click',function(){Qs.forEach(function(q){q.classList.remove('done','ok','bad');[].forEach.call(q.querySelectorAll('label'),function(l){l.classList.remove('right','wrong')});[].forEach.call(q.querySelectorAll('input'),function(i){i.checked=false})});st.innerHTML='<li>Answer the questions, then press Check answers.</li>';upd();if(A.scrollIntoView&&window.scrollY>A.offsetTop)A.scrollIntoView()});})();''')
