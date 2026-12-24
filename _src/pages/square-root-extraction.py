PAGE = dict(
    slug="square-root-extraction", grp="Signals", name="Square Root Extraction in DP Flow", kw="How Square Root Extraction Works",
    title="How Square Root Extraction Works in DP Flow: Animated Diagram",
    desc="How square root extraction works in DP flow, animated: an orifice DP signal turns into a linear flow signal, with the curve and low flow cutoff shown live.",
    h1="How Square Root Extraction Works in DP Flow",
    hero="Move the DP slider and watch the 4 to 20 mA DP signal pass through the square root block to become a linear flow signal. Raise the low flow cutoff to see how small flows are forced to zero.",
    quick="An orifice, venturi or other DP flow element makes a differential pressure that rises with the square of flow. Square root extraction takes the square root of the DP signal so the output becomes proportional to flow, so 25 % DP means 50 % flow.",
    intro=["A DP flow element does not give a linear signal. When flow doubles the differential pressure rises four times, because DP follows the square of velocity.",
           "Operators and controllers need a signal that is proportional to flow. Square root extraction converts the DP reading into flow, either inside the transmitter, in the DCS or PLC, or in a flow computer.",
           "The conversion also explains why DP flow meters are weak at low flow. At 10 % flow the DP is only 1 % of span, so a tiny zero error becomes a large flow error, which is why a low flow cutoff is used."],
    sliders=[("dp", "Differential pressure (% of span)", 0, 100, 25, 0.5, 1, "%"), ("lfc", "Low flow cutoff (% of flow)", 0, 15, 6, 1, 0, "%"), ("qmax", "Flow at 100 % DP", 10, 500, 100, 10, 0, "m³/h")],
    outs=[("ma", "DP transmitter output (linear DP)"), ("flow", "Flow after square root"), ("mf", "Flow signal after extraction"), ("q", "Flow rate")],
    legend=["Orifice plate making the DP", "DP transmitter", "Linear DP signal, 4 to 20 mA", "Square root block", "Linear flow signal, 4 to 20 mA", "Square root curve: flow against DP", "Low flow cutoff zone"],
    steps=["Flow through the orifice speeds up in the bore and the static pressure falls, creating a differential pressure across the plate.",
           "The DP transmitter measures that differential and sends 4 to 20 mA in proportion to DP, not to flow.",
           "The square root block takes the DP fraction, (I − 4) ÷ 16, and calculates its square root.",
           "The result is scaled back to 4 to 20 mA or to engineering units, so the signal now rises in a straight line with flow.",
           "Below the low flow cutoff the output is forced to zero, so noise around zero DP does not show as false flow."],
    formula=["Flow % = 10 × √(DP %)", "Q = Qmax × √(DP ÷ DPmax)",
             "Flow signal (mA) = 4 + 16 × √((I − 4) ÷ 16), where I is the DP signal in mA",
             "Gain = 5 ÷ √(DP %): at 1 % DP one percent of DP error becomes five percent of flow error",
             "Example: DP 25 % of span gives 8.00 mA; √0.25 = 0.5, so flow is 50 %, the flow signal is 12.00 mA and Q = 50 m³/h with Qmax 100 m³/h"],
    parts=[("Primary element", "Orifice plate, venturi, nozzle or cone that creates a DP related to the square of flow"),
           ("DP transmitter", "Measures the differential and gives a 4 to 20 mA signal, linear or square root as configured"),
           ("Square root function", "Inside the transmitter, the DCS or PLC function block, or a flow computer"),
           ("Low flow cutoff", "Forces the output to zero below a set flow so zero drift does not show as flow"),
           ("Scaling", "Converts the 0 to 1 flow fraction to engineering units using the flow at 100 % DP")],
    uses=[("Orifice flow loops", "Gives operators a flow reading in m³/h or kg/h instead of a DP value."),
          ("Flow control", "A linear flow signal keeps the controller gain the same across the range."),
          ("Totalising", "The totaliser must integrate flow, not DP, so the square root must come first."),
          ("Steam and gas metering", "Flow computers extract the root and then apply pressure and temperature compensation.")],
    pros=["Simple maths that every transmitter and DCS supports", "Makes DP flow readings linear for display, control and totals", "Works with any DP primary element sized for the same span"],
    cons=["Amplifies zero errors and noise at low flow", "Easy to apply twice by mistake, once in the transmitter and again in the DCS", "Limits useful turndown of a single DP transmitter"],
    tips=["Check where the square root is done: transmitter transfer function or DCS block, never both.",
          "A flow reading that looks like the square of the true flow usually means no extraction; one that looks too high at low flow often means double extraction.",
          "Set a low flow cutoff so the display reads zero when the line is shut and the DP drifts slightly.",
          "Zero the DP transmitter with equalised impulse lines; at low flow even a small zero shift gives a big flow error."],
    faq=[("Why is DP flow not linear?", "Bernoulli's equation shows that DP across a restriction is proportional to velocity squared. Flow is therefore proportional to the square root of DP."),
         ("Where should the square root be done?", "Either in the transmitter or in the control system, but only once. Document the choice on the loop sheet so the next technician knows."),
         ("What happens at 50 % DP?", "Flow is √0.5 = 0.707, so about 70.7 % flow and a flow signal of about 15.3 mA."),
         ("Why use a low flow cutoff?", "Near zero the square root curve is very steep, so small noise in DP gives large jumps in flow. The cutoff forces a clean zero below a set point.")],
    cal=[("instrumentation-signal/square-root-extraction-calculator", "Square Root Extraction Calculator"), ("flow/dp-flow-rerange-calculator", "DP Flow Rerange Calculator"), ("flow/orifice-flow-calculator", "Orifice Flow Calculator")],
    glo=[("square-root-extraction", "Square Root Extraction"), ("low-flow-cutoff", "Low Flow Cutoff"), ("orifice-plate", "Orifice Plate")],
    cmp=[("orifice-plate-vs-venturi-meter", "Orifice Plate vs Venturi Meter")],
    tool=[("tools/practice-tests/flow-measurement-quiz", "Flow Measurement Quiz")],
    blog=("square-root-extraction-dp-flow", "Square root extraction in DP flow measurement"))

SCENE = r"""
var cy=118,R=26,N=70,pt=[],wofs=0;for(var i=0;i<N;i++)pt.push({x:20+Math.random()*300,y:Math.random()*2-1});
function calc(){var f=10*Math.sqrt(P.dp),cut=f<P.lfc;var fo=cut?0:f;return{f:f,fo:fo,cut:cut,ma:4+16*P.dp/100,mf:4+16*fo/100,q:P.qmax*fo/100};}
function upd(){var c=calc();o('ma',m(c.ma,2)+' mA');o('flow',c.cut?'0 % (below cutoff, true '+m(c.f,1)+' %)':m(c.f,1)+' %');o('mf',m(c.mf,2)+' mA');o('q',m(c.q,1)+' m³/h');}
function rr(x){return x>146&&x<154?R*0.5:R;}
function step(dt){var c=calc(),v=10+c.f*1.6;wofs+=dt*30;for(var i=0;i<N;i++){var p=pt[i];p.x+=v*dt*(rr(p.x)<R?2:1);if(p.x>320){p.x=20;p.y=Math.random()*2-1;}}}
function sig(x1,y1,x2,y2,c){C.setLineDash([5,6]);C.lineDashOffset=-wofs;C.strokeStyle=c;C.lineWidth=2.5;C.beginPath();C.moveTo(x1,y1);C.lineTo(x2,y2);C.stroke();C.setLineDash([]);C.lineDashOffset=0;}
function draw(){var c=calc();
L('Flow particles shown slowed down',20,22,11,'#5b6576','left');
pipe(20,320,cy,R);C.fillStyle='#1e63b8';for(var i=0;i<N;i++){var p=pt[i];C.fillRect(p.x-1.5,cy+p.y*rr(p.x)*0.85-1.5,3,3);}
rc(146,cy-R,8,R*0.5,'#475569');rc(146,cy+R*0.5,8,R*0.5,'#475569');ar(30,cy,70,cy,'#1a2333',2);L('Flow',50,cy-12,11,'#1a2333','center',1);
ln(132,cy-R-12,132,72,'#b02a52',2.5);ln(168,cy-R-12,168,72,'#b02a52',2.5);L('H',124,84,11,'#b02a52','center',1);L('L',176,84,11,'#b02a52','center',1);
rc(110,40,80,32,'#1a2333',null,6);L('DP '+m(P.dp,1)+' %',150,56,11,'#fff','center',1);
sig(190,56,345,56,'#1e63b8');sig(345,56,345,213,'#1e63b8');sig(345,213,300,213,'#1e63b8');
rc(200,190,100,46,'#eff6ff','#1e63b8',8);L('DP signal',250,203,11,'#1e63b8','center',1);L(m(c.ma,2)+' mA',250,222,13,'#1a2333','center',1);
sig(200,213,170,213,'#1e63b8');
rc(100,190,70,46,'#fff1e9','#d9622b',8);L('√x',135,213,18,'#d9622b','center',1);
sig(100,213,84,213,'#1d7a46');sig(84,213,84,250,'#1d7a46');
rc(14,250,140,46,c.cut?'#fef2f2':'#f0fdf4',c.cut?'#ef4444':'#1d7a46',8);L('Flow signal',84,263,11,'#1d7a46','center',1);L(m(c.mf,2)+' mA = '+m(c.fo,1)+' %',84,282,12,'#1a2333','center',1);
L(c.cut?'Cutoff active: output forced to zero':'Cutoff at '+m(P.lfc,0)+' % flow: not active',20,318,11,c.cut?'#ef4444':'#5b6576','left',1);
var gx=390,gy=300,gw=220,gh=220;rc(gx,gy-gh,gw,gh,'#f8fafc','#cbd5e1');
var dcut=Math.pow(P.lfc/10,2);rc(gx,gy-gh,gw*dcut/100,gh,'rgba(239,68,68,.15)');
ln(gx,gy,gx+gw,gy-gh,'#94a3b8',1.5,[5,5]);
C.strokeStyle='#d9622b';C.lineWidth=2.5;C.beginPath();for(var k=0;k<=100;k++){var d=k*k/100,f=10*Math.sqrt(d),x=gx+gw*d/100,y=gy-gh*(f<P.lfc?0:f)/100;if(k==0)C.moveTo(x,y);else C.lineTo(x,y);}C.stroke();
var px=gx+gw*P.dp/100,py=gy-gh*c.fo/100;ln(px,gy,px,py,'#1e63b8',1.2,[3,3]);ln(gx,py,px,py,'#1d7a46',1.2,[3,3]);ci(px,py,5+1.5*Math.sin(T*6),'#1e63b8','#fff',2);
L('0',gx,gy+12,11,'#5b6576','center');L('50',gx+gw/2,gy+12,11,'#5b6576','center');L('100',gx+gw,gy+12,11,'#5b6576','center');L('DP % of span',gx+gw/2,gy+28,11,'#1e63b8','center',1);
L('50',gx-6,gy-gh/2,11,'#5b6576','right');L('100',gx-6,gy-gh,11,'#5b6576','right');L('Flow %',gx,gy-gh-14,11,'#1d7a46','left',1);
L('linear',gx+gw-60,gy-gh*0.62,11,'#94a3b8','left');L('square root',gx+44,gy-gh*0.88,11,'#d9622b','left',1);
mk(1,178,cy+8);mk(2,96,56);mk(3,250,250);mk(4,135,178);mk(5,170,273);mk(6,gx+gw-14,gy-gh+30);mk(7,gx+16,gy-20);}
"""
