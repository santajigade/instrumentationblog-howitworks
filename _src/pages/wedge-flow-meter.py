PAGE = dict(
    slug="wedge-flow-meter", grp="Flow", name="Wedge Flow Meter", kw="How a Wedge Flow Meter Works",
    title="How a Wedge Flow Meter Works: Animated Diagram and Formula",
    desc="How a wedge flow meter works, animated: flow squeezes under a V shaped wedge, pressure drops, and the DP across it gives flow, even with slurry.",
    h1="How a Wedge Flow Meter Works",
    hero="Change the flow and the opening under the wedge. Watch the liquid and solids squeeze through the gap, see the pressure fall behind the wedge and check how the DP rises with the square of flow.",
    quick="A wedge flow meter is a differential pressure meter with a V shaped wedge fixed across the top of the pipe. Flow speeds up through the segment shaped opening below the wedge, the pressure falls, and the DP between taps on either side of the wedge gives the flow rate.",
    intro=["The wedge works on Bernoulli's principle like an orifice plate, but the restriction is a sloped wedge instead of a thin plate. Its size is given by the opening height h under the wedge divided by the pipe diameter D, called h/D.",
           "Because the bottom of the pipe stays open and the wedge faces are sloped, solids, slurries and heavy liquids sweep through instead of building up. There is no sharp edge to wear, so the discharge coefficient stays steady over time.",
           "Wedge meters are covered by ISO 5167 part 6, which gives a discharge coefficient of about 0.77 for h/D from 0.2 to 0.6. The pressure taps are often fitted with diaphragm seals so dirty fluid never enters the impulse lines."],
    sliders=[("q", "Volume flow of water", 0, 100, 50, 1, 0, "m³/h"), ("hd", "Opening ratio h/D", 0.2, 0.6, 0.5, 0.01, 2, "")],
    outs=[("beta", "Equivalent beta ratio"), ("v", "Velocity in the opening"), ("dp", "Differential pressure"), ("hw", "Same DP as water column height")],
    legend=["High pressure tap upstream of the wedge", "V shaped wedge across the top of the pipe", "Opening of height h under the wedge", "Low pressure tap downstream of the wedge", "DP transmitter fed through diaphragm seals", "Solids sweeping along the pipe bottom", "Pressure along the meter"],
    steps=["Liquid approaches the wedge and the upstream tap measures the line pressure.",
           "The wedge closes off the top of the pipe, so all the flow must pass through the segment shaped opening of height h below it.",
           "In the opening the velocity is highest and the static pressure lowest, as Bernoulli's equation predicts.",
           "Behind the wedge the flow expands again, recovering part of the pressure, and the downstream tap senses the lower pressure.",
           "The DP transmitter measures high minus low pressure, and the flow is calculated from the square root of that DP, the equivalent beta and the coefficient."],
    formula=["Q = C × A β² × √(2 ΔP ÷ (ρ × (1 − β⁴))), where A = π D² ÷ 4 is the pipe area",
             "Equivalent beta from ISO 5167 part 6: β² = (1 ÷ π) × [arccos(1 − 2 h/D) − 2 × (1 − 2 h/D) × √(h/D − (h/D)²)]",
             "ΔP = ρ × (1 − β⁴) ÷ 2 × (Q ÷ (C × A β²))², so DP rises with the square of flow",
             "Here D = 100 mm, water at 1000 kg/m³ and C = 0.77 as given for an uncalibrated wedge",
             "Example: 50 m³/h, h/D = 0.5: β² = 0.5, β = 0.707, open area = 0.003927 m², v = 3.54 m/s, ΔP = 500 × 0.75 × (0.01389 ÷ (0.77 × 0.003927))² = 7.9 kPa, about 0.81 m of water"],
    parts=[("Meter body", "Flanged spool of the same bore as the pipe that carries the wedge and the taps"),
           ("Wedge", "V shaped restriction welded across the top of the bore with its point facing down"),
           ("Pressure taps", "One tap on each side of the wedge, placed symmetrically, so the meter can also read reverse flow"),
           ("Diaphragm seals", "Flush or extended seals with filled capillaries that keep slurry and sticky fluids away from the transmitter"),
           ("DP transmitter", "Measures the pressure difference and sends a 4 to 20 mA or digital signal with square root extraction")],
    uses=[("Slurries and sludge", "Mining slurry, lime milk and sludge lines where an orifice plate would plug or wear."),
          ("Viscous liquids", "Heavy oils, resins and syrups at low Reynolds number where the coefficient of a plate shifts."),
          ("Dirty gas and wet gas", "Gas with dust or liquid droplets that would collect in front of a plate."),
          ("High temperature service", "Hot process lines where a robust welded element and remote seals are preferred.")],
    pros=["Handles slurries, solids and viscous fluids without plugging", "No sharp edge, so the coefficient does not drift with wear", "Works in both flow directions with symmetric taps"],
    cons=["Square law limits turndown on a single DP transmitter, like other DP meters", "Higher cost than an orifice plate, especially with diaphragm seals", "Seals and capillaries add temperature effects and slow the response"],
    tips=["Use the discharge coefficient from the meter's flow calibration if it has one, and enter the actual h/D, not a nominal size.",
          "Keep both capillaries the same length and run them together so ambient temperature affects both sides equally.",
          "Mount the meter so the wedge is at the top of the pipe; turning it sideways lets solids settle at one tap.",
          "Make sure square root extraction is done only once, either in the transmitter or in the DCS."],
    faq=[("What does h/D mean on a wedge meter?", "It is the height of the opening under the wedge divided by the pipe inside diameter. A smaller h/D gives a larger DP at the same flow, like a smaller beta on an orifice."),
         ("Why is a wedge meter good for slurry?", "The bottom of the pipe stays open and the wedge faces are sloped, so solids slide through instead of piling up. Diaphragm seals also keep the slurry out of the impulse lines."),
         ("What is the discharge coefficient of a wedge meter?", "ISO 5167 part 6 gives about 0.77 for h/D between 0.2 and 0.6. Calibrated meters come with their own measured coefficient, which is more accurate."),
         ("Can a wedge meter measure reverse flow?", "Yes, if the wedge and taps are symmetric. The transmitter then sees a negative DP and the system must be set up to read it.")],
    cal=[("flow/orifice-flow-calculator", "Orifice Flow Calculator"), ("flow/dp-flow-rerange-calculator", "DP Flow Rerange Calculator"), ("flow/reynolds-number-calculator", "Reynolds Number Calculator")],
    glo=[("beta-ratio", "Beta Ratio"), ("discharge-coefficient", "Discharge Coefficient"), ("square-root-extraction", "Square Root Extraction")],
    cmp=[("orifice-plate-vs-venturi-meter", "Orifice Plate vs Venturi Meter")],
    tool=[("tools/troubleshooting/dp-flow-transmitter-fault-finder", "DP Flow Transmitter Fault Finder")],
    blog=("wedge-flow-meter-working-principle", "Wedge flow meter working principle"))

SCENE = r"""
var cy=180,R0=62,N=150,pt=[],sol=[],XW=300,HW=46,CD=0.77,D=0.1;for(var i=0;i<N;i++)pt.push({x:20+Math.random()*600,s:Math.random()});for(var i=0;i<14;i++)sol.push({x:20+Math.random()*600,s:Math.random()*0.12});
function beta2(){var hd=P.hd,a=1-2*hd;return(Math.acos(a)-2*a*Math.sqrt(hd-hd*hd))/Math.PI;}
function depth(x){var dx=Math.abs(x-XW);if(dx>HW)return 0;return (1-P.hd)*2*R0*(1-dx/HW);}
function calc(){var b2=beta2(),Q=P.q/3600,A=Math.PI*D*D/4,Ab=A*b2,dp=1000*(1-b2*b2)/2*Math.pow(Q/(CD*Ab),2);return{b:Math.sqrt(b2),v:Q/Ab,dp:dp};}
function upd(){var c=calc();o('beta',m(c.b,3));o('v',m(c.v,2)+' m/s');o('dp',m(c.dp/1000,1)+' kPa');o('hw',m(c.dp/9810,2)+' m of water');}
function step(dt){var v0=P.q/100*70+3;for(var i=0;i<N;i++){var p=pt[i],h=2*R0-depth(p.x);p.x+=v0*2*R0/Math.max(h,30)*dt*0.7+0*dt;if(p.x>620){p.x=20;p.s=Math.random();}}
for(var i=0;i<sol.length;i++){var q=sol[i],h=2*R0-depth(q.x);q.x+=v0*0.55*2*R0/Math.max(h,30)*dt*0.7;if(q.x>620){q.x=20;q.s=Math.random()*0.12;}}}
function yy(x,s){var t=cy-R0+depth(x);return t+3+(1-s)*(cy+R0-t-6);}
function draw(){var c=calc(),f=clamp(c.dp/40000,0,1),ov=c.dp>40000,dm=(1-P.hd)*2*R0;
L('Particle speed shown slowed down',20,22,11,'#5b6576','left');
pipe(20,620,cy,R0);
C.fillStyle='#1e63b8';for(var i=0;i<N;i++){var p=pt[i];C.fillRect(p.x-1.5,yy(p.x,p.s)-1.5,3,3);}
C.fillStyle='#8a5a2b';for(var i=0;i<sol.length;i++){var q=sol[i];ci(q.x,yy(q.x,q.s),3.2,'#8a5a2b');}
C.fillStyle='#94a3b8';C.strokeStyle='#475569';C.lineWidth=2;C.beginPath();C.moveTo(XW-HW,cy-R0);C.lineTo(XW,cy-R0+dm);C.lineTo(XW+HW,cy-R0);C.closePath();C.fill();C.stroke();
ln(XW+HW+22,cy-R0+dm,XW+HW+22,cy+R0,'#1a2333',1.5,[3,3]);ar(XW+HW+22,cy+R0-14,XW+HW+22,cy+R0,'#1a2333',1.5);ar(XW+HW+22,cy-R0+dm+14,XW+HW+22,cy-R0+dm,'#1a2333',1.5);L('h',XW+HW+32,cy-R0+dm+(2*R0-dm)/2,13,'#1a2333','left',1);
ar(30,cy,80,cy,'#1a2333',2);L('Flow',55,cy-14,12,'#1a2333','center',1);
var hx=XW-110,lx=XW+110;rc(hx-8,cy-R0-26,16,14,'#b02a52');rc(lx-8,cy-R0-26,16,14,'#1e63b8');
ln(hx,cy-R0-26,hx,70,'#b02a52',2.5);ln(hx,70,286,70,'#b02a52',2.5);ln(lx,cy-R0-26,lx,70,'#1e63b8',2.5);ln(lx,70,354,70,'#1e63b8',2.5);
rc(270,26,100,44,'#1a2333',null,8);L('DP',286,38,12,'#fff','center',1);rc(302,32,60,12,'#334155');rc(302,32,60*f,12,ov?'#ef4444':'#f59e0b');
L(ov?'over range':m(c.dp/1000,1)+' kPa',320,56,11,'#4ade80','center',1);L('0 to 40 kPa',376,38,11,'#5b6576','left');
L('H',hx-14,cy-R0-19,12,'#b02a52','right',1);L('L',lx+14,cy-R0-19,12,'#1e63b8','left',1);
L('h/D = '+m(P.hd,2),XW,cy+R0+28,12,'#1a2333','center',1);L('β = '+m(c.b,3),XW+120,cy+R0+28,12,'#1a2333','center',1);
var y0=290,sc=44*f,lf=0.45;ln(20,y0,620,y0,'#cbd5e1',1,[4,4]);
C.strokeStyle='#d9622b';C.lineWidth=2.5;C.beginPath();for(var x=20;x<=620;x+=4){var g=0;if(x>=XW-HW&&x<XW)g=sm((x-XW+HW)/HW);else if(x>=XW&&x<XW+40)g=1;else if(x>=XW+40&&x<XW+200)g=1-(1-lf)*sm((x-XW-40)/160);else if(x>=XW+200)g=lf;var y=y0+g*sc;if(x==20)C.moveTo(x,y);else C.lineTo(x,y);}C.stroke();
L('Pressure along the meter',20,y0-12,11,'#5b6576','left',1);if(f>0.1)L('permanent loss',612,y0+lf*sc+14,11,'#d9622b','right',1);
mk(1,hx-30,cy-R0-40);mk(2,XW-HW-16,cy-R0+14);mk(3,XW-26,cy+R0-24);mk(4,lx+30,cy-R0-40);mk(5,250,48);mk(6,150,cy+R0-22);mk(7,236,y0-12);}
"""
