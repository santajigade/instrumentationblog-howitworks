from tools_logic import CSS
import html as H
# Answers checked 2026-12-10 against: HyperPhysics (GSU) J K flip flop and binary counter pages,
# Tutorialspoint Digital Electronics flip flops, complement arithmetic and index pages, and the
# Ohio State University Physics lecture 9 notes on digital electronics (gates, XOR, flip flops,
# multivibrators, TTL levels). Number answers recomputed in Python.
Q=[
("A J K flip flop has J = 1 and K = 1 at the clock edge. What happens to Q?",
 ["Q is set to 1","Q is reset to 0","Q toggles to the opposite state","No change"],2,
 "With J and K both high at the clock edge, the output toggles from one state to the other."),
("A J K flip flop has J = 0 and K = 0 at the clock edge. What happens to Q?",
 ["No change","Q toggles","Q is set to 1","The state is invalid"],0,
 "With J and K both low, no change occurs at the output."),
("A J K flip flop has J = 1 and K = 0 at the clock edge. Q becomes:",
 ["0","1","The opposite of the old Q","Unpredictable"],1,
 "When J and K differ, Q takes the value of J at the clock edge, so this is the set condition."),
("In a D flip flop, the output Q:",
 ["Always equals the inverse of D","Takes the value of D at the active clock transition","Toggles on every clock pulse","Changes whenever D changes, with no clock"],1,
 "Q is the same as D and changes only at the active transition of the clock: Q(t+1) = D."),
("A T (toggle) flip flop can be made from a J K flip flop by:",
 ["Tying J and K together as the T input","Grounding K","Connecting Q to J","Removing the clock"],0,
 "The T flip flop is obtained by connecting the J and K inputs together."),
("In a basic S R flip flop, which input combination is not allowed?",
 ["S = 0, R = 0","S = 1, R = 0","S = 0, R = 1","S = 1, R = 1"],3,
 "S = R = 1 is the invalid state: the output is not predictable. The J K flip flop removes this limit."),
("An XOR (exclusive OR) gate gives a 1 output when:",
 ["Both inputs are 1","Both inputs are 0","The two inputs are different","Any input is 1"],2,
 "XOR output is high only when the inputs are different: 01 and 10 give 1, 00 and 11 give 0."),
("How many rows does a full truth table for a circuit with 3 inputs have?",
 ["3","6","8","9"],2,
 "Each input can be 0 or 1, so there are 2 to the power 3 = 8 combinations."),
("The binary number 1010 equals which decimal number?",
 ["5","10","12","20"],1,
 "1 x 8 + 0 x 4 + 1 x 2 + 0 x 1 = 10."),
("What is the 1's complement of a binary number?",
 ["Add 1 to the number","Change every 0 to 1 and every 1 to 0","Reverse the order of the bits","Shift all bits left by one"],1,
 "The 1's complement is found by changing all the 0s to 1s and all the 1s to 0s."),
("What is the 2's complement of the 7 bit number 1100111?",
 ["0011000","0011001","1100110","0011010"],1,
 "1's complement 0011000 plus 1 gives 0011001. Check: 2 to the power 7 minus 103 = 25 = 0011001."),
("A ripple counter has four J K flip flops, each with J = K = 1. The output of the fourth stage has a frequency of:",
 ["1/4 of the clock","1/8 of the clock","1/16 of the clock","4 times the clock"],2,
 "Each stage toggles once for every two toggles of the previous one, so the fourth output is 1/16 of the clock frequency."),
("A decade (BCD) counter is made from a 4 bit binary counter by clearing it when the count reaches:",
 ["1001 (decimal 9)","1010 (decimal 10)","1111 (decimal 15)","1000 (decimal 8)"],1,
 "The count is ended after decimal 9 (1001): when 1010 appears a NAND gate clears the counter back to 0000."),
("A circuit whose output depends only on its present inputs, with no memory, is called:",
 ["Sequential","Combinational","Asynchronous counter","Latch"],1,
 "A combinational system produces its output from its current inputs only; sequential systems use feedback and memory elements."),
("Which multivibrator has no stable state and is commonly used as an oscillator?",
 ["Monostable","Bistable","Astable","Schmitt trigger"],2,
 "Astable multivibrators have no stable state and are used as oscillators. Monostable has one stable state, bistable (a flip flop) has two."),
]
assert len(Q)==15 and all(len(o)==4 and 0<=c<4 for _,o,c,_ in Q)
def qhtml():
    out=[]
    for i,(q,o,c,e) in enumerate(Q):
        labs=''.join(f'<label><input type="radio" name="dq{i}" value="{j}">{H.escape(t)}</label>' for j,t in enumerate(o))
        out.append(f'<div class="dq-q" data-c="{c}"><h3>{i+1}. {H.escape(q)}</h3>{labs}<div class="dq-ex"><b>Answer:</b> {H.escape(o[c])}. {H.escape(e)}</div></div>')
    return ''.join(out)
D='https://www.instrumentationblog.in/tools/digital-logic/'
T=dict(sec='practice-tests',slug='digital-electronics-quiz',short='15 questions, flip flops, gates, binary, counters',
 title='Digital Electronics Quiz: 15 Questions with Answers',
 desc='Free digital electronics quiz: 15 questions on flip flops, logic gates, binary numbers, 2s complement and counters, with instant score and explanations.',
 h1='Digital Electronics Quiz',
 intro='Test your digital electronics basics. 15 multiple choice questions on J K, D, T and S R flip flops, XOR gates, truth tables, binary and complement numbers, ripple and decade counters and multivibrators. Press Check answers to see your score and a short reason for every answer.',
 pills=['15 questions','Flip flops and gates','Instant score','Explanation for each answer'],
 test="(function(){var Q=document.querySelectorAll('#tl-app .dq-q');if(Q.length!==15||document.getElementById('dq-score').textContent!=='0 of 15 answered')return false;for(var i=0;i<15;i++){var c=+Q[i].getAttribute('data-c');Q[i].querySelectorAll('input')[i<12?c:(c+1)%4].checked=true}document.getElementById('dq-check').click();var s=document.getElementById('dq-score').textContent;document.getElementById('dq-reset').click();return s.indexOf('Score: 12 of 15 (80 %)')===0 && document.getElementById('dq-score').textContent==='0 of 15 answered'})()",
 css=CSS+'''
.ibuc .dq-q{border:1px solid #dde3ea;border-radius:12px;padding:14px 16px;margin:0 0 12px;background:#fff}
.ibuc .dq-q h3{margin:0 0 8px;font-size:16px;line-height:1.4}
.ibuc .dq-q label{display:block;padding:7px 10px;border-radius:8px;cursor:pointer;margin:3px 0;border:1px solid transparent;line-height:1.4}
.ibuc .dq-q label:hover{background:#f4f7fb}
.ibuc .dq-q input{margin-right:8px}
.ibuc .dq-q.ok{border-color:#1d6f42;background:#f2faf5}.ibuc .dq-q.bad{border-color:#b3261e;background:#fdf3f3}
.ibuc .dq-q label.right{background:#e6f4ea;border-color:#1d6f42;font-weight:600}.ibuc .dq-q label.wrong{background:#fde7e9;border-color:#b3261e}
.ibuc .dq-ex{display:none;margin-top:8px;font-size:14px;color:#3d4655}.ibuc .dq-q.done .dq-ex{display:block}
.ibuc .dq-bar{position:sticky;bottom:8px;display:flex;gap:10px;align-items:center;flex-wrap:wrap;background:#1a2333;color:#fff;border-radius:12px;padding:12px 16px;z-index:5}
.ibuc .dq-bar button{background:#f5c400;color:#1a2333;border:0;border-radius:8px;padding:9px 18px;font-weight:700;cursor:pointer;font-size:14px}
.ibuc .dq-bar button.sec{background:#fff}
.ibuc .dq-score{font-weight:700;font-size:16px}''',
 tool='''<h2>Digital Electronics Quiz: 15 Questions</h2><p class="tl-small">Choose one answer for each question, then press <b>Check answers</b>. Explanations appear after checking.</p>
'''+qhtml()+'''
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="dq-steps"><li>Answer the questions, then press Check answers.</li></ol></div>
<div class="dq-bar"><button type="button" id="dq-check">Check answers</button><button type="button" class="sec" id="dq-reset">Try again</button><span class="dq-score" id="dq-score">0 of 15 answered</span></div>''',
 how='''<h2>What This Digital Electronics Quiz Covers</h2>
<p>Digital circuits work with two levels: high (1) and low (0). In classic TTL logic, 1 is about 5 V and 0 is about 0 V. The basic gates are AND, OR and NOT; gates combine into memory (flip flops), counters and larger systems. This quiz checks the core ideas an instrument or automation engineer meets when reading PLC, DCS and electronics documents.</p>
<h3>Flip flop summary</h3>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Type</th><th>Inputs</th><th>Behaviour at the clock edge</th></tr></thead><tbody>
<tr><td>S R</td><td>S = 1, R = 0 / S = 0, R = 1</td><td>Set / reset; S = R = 1 is invalid</td></tr>
<tr><td>J K</td><td>00 / 01 / 10 / 11</td><td>No change / reset / set / toggle</td></tr>
<tr><td>D</td><td>D</td><td>Q takes the value of D</td></tr>
<tr><td>T</td><td>T (J and K tied)</td><td>T = 0 hold, T = 1 toggle</td></tr>
</tbody></table></div>
<p>A flip flop is a bistable multivibrator: it has two stable states and so stores one bit. A monostable (one shot) has one stable state and an astable has none, which is why it runs as an oscillator.</p>
<h3>Numbers and counters</h3>
<p>A circuit with n inputs has 2 to the power n input combinations, so 3 inputs give 8 truth table rows and 10 inputs give 1024. The 1's complement of a binary number flips every bit; the 2's complement is the 1's complement plus 1. A ripple counter chains J K flip flops with J = K = 1, each stage dividing the frequency by 2, so four stages divide by 16. Clearing a 4 bit counter when it reaches 1010 turns it into a decade counter that counts 0 to 9.</p>
<h3>Worked example</h3>
<p>Find the 2's complement of 1100111. The 1's complement is 0011000. Adding 1 gives 0011001. Check: 1100111 is 103, and 128 minus 103 is 25, which is 0011001 in 7 bits.</p>
<p>Scoring works the same simple way. If you answer 12 of the 15 questions correctly:</p>
<div class="ibuc-fbox">Score (%) = correct answers &divide; 15 &times; 100<br>12 &divide; 15 &times; 100 = 80 %</div>
<p>The quiz rates 80 % or more as Excellent, 60 % to 79 % as Good and anything lower as a sign to review the explanations and try again.</p>
<div class="ibuc-key"><b>Key insight:</b> most flip flop mistakes come from mixing up the S R and J K tables. Remember that J K was made to fix the S R invalid state: where S R breaks (both inputs high), J K toggles.</div>
<p>To try the ideas yourself, use the <a href="'''+D+'''logic-gates-truth-table/">logic gates truth table</a>, the <a href="'''+D+'''counter-designer/">counter designer</a> and the <a href="'''+D+'''truth-table-generator/">truth table generator</a>. For more practice take the <a href="https://www.instrumentationblog.in/tools/practice-tests/plc-and-signals-quiz/">PLC and signals quiz</a>.</p>''',
 faq=[('What is the difference between an S R and a J K flip flop?','Both can set and reset, but S = R = 1 is invalid in an S R flip flop, while in a J K flip flop J = K = 1 makes the output toggle.'),
      ('What does a D flip flop do?','It copies the D input to the Q output at the active clock edge and holds it until the next edge, so it stores one bit.'),
      ('How do you find the 2s complement of a binary number?','Invert every bit to get the 1s complement, then add 1. For 1100111 the answer is 0011001.'),
      ('How many flip flops does a ripple counter need to divide by 16?','Four. Each J K stage with J = K = 1 divides the frequency by 2, and 2 x 2 x 2 x 2 = 16.'),
      ('What is the difference between combinational and sequential logic?','Combinational logic output depends only on the present inputs. Sequential logic also depends on stored past states, using feedback and memory such as flip flops.')],
 ymal=('flip-flop-types-sr-jk-d-t','Flip flop types explained: SR, JK, D and T'),
 js=r'''(function(){var A=document.getElementById('tl-app'),Qs=[].slice.call(A.querySelectorAll('.dq-q')),sc=document.getElementById('dq-score'),st=document.getElementById('dq-steps'),n=Qs.length;
function upd(){var a=Qs.filter(function(q){return q.querySelector('input:checked')}).length;if(!Qs[0].classList.contains('done'))sc.textContent=a+' of '+n+' answered'}
A.addEventListener('change',upd);
document.getElementById('dq-check').addEventListener('click',function(){var s=0,miss=[],un=0;Qs.forEach(function(q,i){var c=q.getAttribute('data-c'),ch=q.querySelector('input:checked'),L=q.querySelectorAll('label');q.classList.add('done');q.classList.remove('ok','bad');[].forEach.call(L,function(l){l.classList.remove('right','wrong')});L[c].classList.add('right');
 if(ch&&ch.value===c){s++;q.classList.add('ok')}else{q.classList.add('bad');miss.push(i+1);if(ch)L[ch.value].classList.add('wrong');else un++}});
 var p=Math.round(s/n*100),r=p>=80?'Excellent':p>=60?'Good, review the explanations':'Keep practising';sc.textContent='Score: '+s+' of '+n+' ('+p+' %) '+r;
 st.innerHTML='<li>Correct answers: '+s+' of '+n+(un?' ('+un+' left blank)':'')+'</li><li>Score = '+s+' &divide; '+n+' &times; 100 = '+p+' %</li><li>Rating: '+r+' (80 % or more Excellent, 60 % or more Good)</li>'+(miss.length?'<li>Review questions: '+miss.join(', ')+'</li>':'<li>All answers correct</li>');
 if(window.gtag)gtag('event','quiz_complete',{quiz:'digital-electronics-quiz',score:p})});
document.getElementById('dq-reset').addEventListener('click',function(){Qs.forEach(function(q){q.classList.remove('done','ok','bad');[].forEach.call(q.querySelectorAll('label'),function(l){l.classList.remove('right','wrong')});[].forEach.call(q.querySelectorAll('input'),function(i){i.checked=false})});st.innerHTML='<li>Answer the questions, then press Check answers.</li>';upd();if(A.scrollIntoView&&window.scrollY>A.offsetTop)A.scrollIntoView()});})();''')
