from tools_logic import CSS
import html as H
# Answers checked 2026-12-27 against: PLCopen "IEC 61131-3 Programming Languages (edition 3.0 2013)" (two textual
# languages IL and ST, two graphical LD and FBD, SFC elements for structuring programs); AutomationDirect "PLC scan
# fundamentals" and PLCtalk "The PLC scan cycle" (read inputs, execute logic, update outputs, housekeeping); Rockwell
# Studio 5000 Logix Designer instruction help: TON (non retentive, 1 ms time base, PRE 2000 for 2 s, rung false clears
# EN TT DN and ACC), TOF, RTO (false rung clears only EN and TT, RES clears ACC), CTU (counts false to true transitions,
# DN remains set past preset), CTD (decrements ACC), RES.
Q=[
("Which of these is NOT one of the IEC 61131 3 programming languages?",
 ["Ladder Diagram","Structured Text","BASIC","Function Block Diagram"],2,"IEC 61131 3 defines Instruction List, Structured Text, Ladder Diagram and Function Block Diagram, plus Sequential Function Chart elements. BASIC is not part of it."),
("Which two IEC 61131 3 languages are textual?",
 ["Ladder Diagram and Function Block Diagram","Instruction List and Structured Text","Structured Text and Ladder Diagram","Function Block Diagram and Sequential Function Chart"],1,"PLCopen lists two textual languages, Instruction List (IL) and Structured Text (ST), and two graphical languages, Ladder Diagram (LD) and Function Block Diagram (FBD)."),
("Which two IEC 61131 3 languages are graphical?",
 ["Instruction List and Structured Text","Structured Text and C","Ladder Diagram and Function Block Diagram","Instruction List and Ladder Diagram"],2,"Ladder Diagram and Function Block Diagram are the two graphical languages of the suite."),
("What is Sequential Function Chart (SFC) used for?",
 ["Structuring a program into steps and transitions","Wiring the power supply","Setting the IP address of the CPU","Scaling analog inputs only"],0,"SFC elements are defined for structuring the internal organization of programs and function blocks, which suits step by step sequences."),
("What is the usual order of one PLC scan?",
 ["Write outputs, read inputs, run program","Run program, read inputs, write outputs","Read inputs, write outputs, run program","Read inputs, run program, write outputs"],3,"The PLC reads all inputs, executes the logic, then updates the outputs, does housekeeping and repeats the loop."),
("An input changes while the program is in the middle of a scan. When does the program normally see the new state?",
 ["At once, in the middle of the rung","On the next input update of the scan","Only after a power cycle","Never, inputs are read once at start up"],1,"Inputs and outputs are only updated when the scan reaches that step in the sequence, so the change is picked up at the next input update."),
("A TON timer rung goes false before the timer is done. What happens to its accumulated value?",
 ["It is kept","It is set to the preset","It is cleared to zero","It counts down"],2,"TON is non retentive: when the rung goes false the EN, TT and DN bits clear and ACC is cleared to zero."),
("In a Logix TON timer, what preset gives a 2 second delay?",
 ["2","20","200","2000"],3,"The Logix time base is always 1 ms, so a 2 second timer needs a preset of 2000."),
("What does the TT bit of a TON timer show?",
 ["The timer is timing","The timer is done","The timer has overflowed","The rung is false"],0,"The timing bit is set while the timing operation is in progress. DN shows the timer is done."),
("Which timer should you use to keep a fan running for 30 s after its run command goes off?",
 ["TON","TOF","CTU","CTD"],1,"TOF is the off delay timer: it times while the rung is false and clears its DN bit when the time is complete."),
("What is special about an RTO timer?",
 ["It counts parts","It times only when the rung is false","It keeps its accumulated value when the rung goes false","It resets itself every scan"],2,"RTO is a retentive timer. A false rung clears only EN and TT; the accumulated time stays until a RES instruction resets it."),
("A CTU counter rung stays true for 10 seconds without changing. How many counts are added?",
 ["1","10","Depends on scan time","0"],0,"CTU counts each false to true transition of the rung. A rung held true is one transition, so one count."),
("A CTU has a preset of 10 and has counted 12 transitions. What is the state?",
 ["ACC is 10 and DN is off","ACC is 12 and DN stays on","ACC is 0 and DN is off","ACC is 2 and DN is on"],1,"The counter keeps counting past the preset and the done bit remains set until the counter is reset."),
("What does a CTD instruction do on each false to true transition of its rung?",
 ["Adds one to ACC","Clears ACC","Subtracts one from ACC","Copies PRE to ACC"],2,"CTD counts downward: ACC is decremented by one. It is often used with a CTU on the same counter tag."),
("Which ladder instruction resets the accumulated value and status bits of an RTO timer or a counter?",
 ["RES","OTE","TON","MOV only"],0,"RES resets a timer or counter: it clears the status bits and the ACC value."),
]
assert len(Q)==15 and all(len(o)==4 and 0<=c<4 for _,o,c,_ in Q)
def qhtml():
    out=[]
    for i,(q,o,c,e) in enumerate(Q):
        labs=''.join(f'<label><input type="radio" name="mq{i}" value="{j}">{H.escape(t)}</label>' for j,t in enumerate(o))
        out.append(f'<div class="mq-q" data-c="{c}"><h3>{i+1}. {H.escape(q)}</h3>{labs}<div class="mq-ex"><b>Answer:</b> {H.escape(o[c])}. {H.escape(e)}</div></div>')
    return ''.join(out)
D='https://www.instrumentationblog.in/tools/practice-tests/'
T=dict(sec='practice-tests',slug='plc-programming-quiz',short='15 questions, ladder logic, timers, counters, IEC 61131 3',
 title='PLC Programming Quiz: 15 Questions with Answers',
 desc='Free PLC programming quiz: 15 questions on IEC 61131 3 languages, the scan cycle, TON, TOF and RTO timers, CTU and CTD counters, with instant score.',
 h1='PLC Programming Quiz',
 intro='Test your PLC programming basics. 15 multiple choice questions on the IEC 61131 3 languages, the PLC scan, TON, TOF and RTO timers and CTU and CTD counters. Press Check answers to see your score and a short reason for every answer.',
 pills=['15 questions','Timers and counters','Instant score','Explanation for each answer'],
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
 tool='''<h2>PLC Programming Quiz: 15 Questions</h2><p class="tl-small">Choose one answer for each question, then press <b>Check answers</b>. Explanations appear after checking.</p>
'''+qhtml()+'''
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="mq-steps"><li>Answer the questions, then press Check answers.</li></ol></div>
<div class="mq-bar"><button type="button" id="mq-check">Check answers</button><button type="button" class="sec" id="mq-reset">Try again</button><span class="mq-score" id="mq-score">0 of 15 answered</span></div>''',
 how='''<h2>What This PLC Programming Quiz Covers</h2>
<p>Most PLC faults on site are not hardware faults. They are a timer that resets when nobody expected it, a counter that counts once instead of ten times, or an input that changed between two scans. This quiz checks the basics behind those problems: the IEC 61131 3 languages, the scan cycle, timers and counters.</p>
<h3>The IEC 61131 3 languages</h3>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Language</th><th>Short name</th><th>Type</th></tr></thead><tbody>
<tr><td>Ladder Diagram</td><td>LD</td><td>Graphical</td></tr>
<tr><td>Function Block Diagram</td><td>FBD</td><td>Graphical</td></tr>
<tr><td>Structured Text</td><td>ST</td><td>Textual</td></tr>
<tr><td>Instruction List</td><td>IL</td><td>Textual</td></tr>
<tr><td>Sequential Function Chart</td><td>SFC</td><td>Elements for structuring programs into steps</td></tr>
</tbody></table></div>
<h3>The scan cycle</h3>
<p>A PLC does not run its logic like a wired relay panel where everything happens at once. It reads all inputs into memory, executes the program from top to bottom, then writes the results to the outputs and handles communication and self checks. An input that changes during the scan is seen at the next input update.</p>
<h3>Timers and counters at a glance</h3>
<p>The table follows the Rockwell Logix instruction help. Other brands use the same ideas, sometimes with different names for the inputs and outputs.</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Instruction</th><th>Use</th><th>When the rung goes false</th></tr></thead><tbody>
<tr><td>TON</td><td>Time how long a rung is true</td><td>ACC and all bits cleared</td></tr>
<tr><td>TOF</td><td>Time how long a rung is false</td><td>Timing runs; DN clears when done</td></tr>
<tr><td>RTO</td><td>Accumulate time over several periods</td><td>ACC kept until RES</td></tr>
<tr><td>CTU</td><td>Count up on each false to true transition</td><td>ACC kept</td></tr>
<tr><td>CTD</td><td>Count down on each false to true transition</td><td>ACC kept</td></tr>
<tr><td>RES</td><td>Reset a timer or counter</td><td>Clears ACC and status bits</td></tr>
</tbody></table></div>
<h3>Worked example: timer preset and score</h3>
<p>Logix timers use a 1 ms time base, so the preset is the delay in milliseconds. A 2 second delay needs a preset of 2 &times; 1000 = 2000. The quiz score is just as simple:</p>
<div class="ibuc-fbox">Preset = delay (s) &times; 1000 = 2 &times; 1000 = 2000<br>Score (%) = correct answers &divide; 15 &times; 100 = 12 &divide; 15 &times; 100 = 80 %</div>
<p>A score of 80 % or more is rated Excellent, 60 % to 79 % is Good, and anything lower means it is worth reading the explanations and trying again.</p>
<div class="ibuc-key"><b>Key insight:</b> a counter counts transitions, not time. If a sensor stays blocked, the CTU adds only one count, and if the sensor chatters the count can jump. Debounce noisy inputs before they reach a counter.</div>
<p>For more practice take the <a href="'''+D+'''plc-and-signals-quiz/">PLC and signals quiz</a> and the <a href="'''+D+'''digital-electronics-quiz/">digital electronics quiz</a>. Check logic with the <a href="https://www.instrumentationblog.in/tools/digital-logic/logic-gates-truth-table/">logic gates truth table</a>, and when an input will not switch use the <a href="https://www.instrumentationblog.in/tools/troubleshooting/plc-digital-input-fault-finder/">PLC digital input fault finder</a>.</p>''',
 faq=[('What are the 5 PLC programming languages?','IEC 61131 3 defines Ladder Diagram and Function Block Diagram (graphical), Structured Text and Instruction List (textual), plus Sequential Function Chart elements for structuring programs into steps.'),
      ('What is the difference between TON and TOF?','TON times while its rung is true and turns on its done bit after the preset. TOF times while its rung is false and turns its done bit off after the preset, so it delays switching off.'),
      ('What is the difference between TON and RTO?','A TON clears its accumulated time when the rung goes false. An RTO keeps the accumulated time until a RES instruction resets it.'),
      ('How does a CTU counter count?','It adds one each time its rung goes from false to true. The done bit turns on when the count reaches the preset and stays on as counting continues, until the counter is reset.'),
      ('What happens in a PLC scan cycle?','The PLC reads the inputs, executes the program, updates the outputs, then does communication and housekeeping tasks before starting the next scan.')],
 ymal=('ladder-logic-for-beginners','Ladder logic for beginners'),
 js=r'''(function(){var A=document.getElementById('tl-app'),Qs=[].slice.call(A.querySelectorAll('.mq-q')),sc=document.getElementById('mq-score'),st=document.getElementById('mq-steps'),n=Qs.length;
function upd(){var a=Qs.filter(function(q){return q.querySelector('input:checked')}).length;if(!Qs[0].classList.contains('done'))sc.textContent=a+' of '+n+' answered'}
A.addEventListener('change',upd);
document.getElementById('mq-check').addEventListener('click',function(){var s=0,miss=[],un=0;Qs.forEach(function(q,i){var c=q.getAttribute('data-c'),ch=q.querySelector('input:checked'),L=q.querySelectorAll('label');q.classList.add('done');q.classList.remove('ok','bad');[].forEach.call(L,function(l){l.classList.remove('right','wrong')});L[c].classList.add('right');
 if(ch&&ch.value===c){s++;q.classList.add('ok')}else{q.classList.add('bad');miss.push(i+1);if(ch)L[ch.value].classList.add('wrong');else un++}});
 var p=Math.round(s/n*100),r=p>=80?'Excellent':p>=60?'Good, review the explanations':'Keep practising';sc.textContent='Score: '+s+' of '+n+' ('+p+' %) '+r;
 st.innerHTML='<li>Correct answers: '+s+' of '+n+(un?' ('+un+' left blank)':'')+'</li><li>Score = '+s+' &divide; '+n+' &times; 100 = '+p+' %</li><li>Rating: '+r+' (80 % or more Excellent, 60 % or more Good)</li>'+(miss.length?'<li>Review questions: '+miss.join(', ')+'</li>':'<li>All answers correct</li>');
 if(window.gtag)gtag('event','quiz_complete',{quiz:'plc-programming-quiz',score:p})});
document.getElementById('mq-reset').addEventListener('click',function(){Qs.forEach(function(q){q.classList.remove('done','ok','bad');[].forEach.call(q.querySelectorAll('label'),function(l){l.classList.remove('right','wrong')});[].forEach.call(q.querySelectorAll('input'),function(i){i.checked=false})});st.innerHTML='<li>Answer the questions, then press Check answers.</li>';upd();if(A.scrollIntoView&&window.scrollY>A.offsetTop)A.scrollIntoView()});})();''')
