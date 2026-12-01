PAGE = dict(
    slug="venturi-meter", grp="Flow", name="Venturi Meter", kw="How a Venturi Meter Works",
    title="How a Venturi Meter Works: Animated Diagram and Formula",
    desc="How a venturi meter works, animated: liquid speeds up in the throat, pressure drops, and the DP gives flow. Most of the pressure is recovered downstream.",
    h1="How a Venturi Meter Works",
    hero="Change the flow and the beta ratio and watch the liquid speed up through the throat while the differential pressure rises with the square of flow. The pressure line below shows how the long outlet cone recovers most of the drop.",
    quick="A venturi meter is a pipe section that narrows smoothly to a throat and then widens slowly back to pipe size. The liquid speeds up in the throat and its pressure falls, and the difference between inlet and throat pressure, measured by a DP transmitter, gives the flow rate by Bernoulli's equation.",
    intro=["The venturi meter is the oldest and gentlest of the differential pressure flow meters. Instead of a sharp plate across the pipe, it uses a smooth converging cone, a short throat and a long diverging cone.",
           "The smooth shape gives a discharge coefficient close to 1 and keeps the permanent pressure loss low, because most of the pressure drop at the throat is recovered in the outlet cone. That saves pumping energy on large water and slurry lines.",
           "The design and coefficients of classical venturi tubes are set out in ISO 5167 part 4. Like an orifice plate, the venturi needs no calibration when built to the standard, but it is longer, heavier and costlier."],
    sliders=[("q", "Volume flow of water", 0, 100, 60, 1, 0, "m³/h"), ("beta", "Beta ratio d ÷ D", 0.4, 0.75, 0.6, 0.01, 2, "")],
    outs=[("v1", "Velocity in the 100 mm pipe"), ("v2", "Velocity in the throat"), ("dp", "Differential pressure, inlet to throat"), ("hw", "Same DP as water column height")],
    legend=["Inlet section with high pressure tap", "Converging cone", "Throat with low pressure tap", "Diverging recovery cone", "DP transmitter", "Pressure along the meter"],
    steps=["Liquid enters a straight inlet section the same size as the pipe, where the high pressure tap measures the upstream pressure.",
           "A converging cone of about 21 degrees total angle narrows the flow smoothly, so the velocity rises without separation.",
           "In the short cylindrical throat the velocity is highest and the static pressure lowest; the low pressure tap is here.",
           "A long diverging cone, usually 7 to 15 degrees total angle, slows the liquid gradually and recovers most of the pressure.",
           "The DP transmitter measures inlet minus throat pressure, and the flow is calculated from the square root of that DP."],
    formula=["Q = C × A2 × √(2 ΔP ÷ (ρ × (1 − β⁴))), with A2 the throat area and β = d ÷ D",
             "ΔP = ρ × (1 − β⁴) ÷ 2 × (Q ÷ (C × A2))², so DP rises with the square of flow",
             "C ≈ 0.984 for a classical venturi with an as cast converging section (ISO 5167 part 4); here D = 100 mm and water at 1000 kg/m³",
             "Velocity: v = Q ÷ A, and v2 ÷ v1 = 1 ÷ β²",
             "Example: 60 m³/h, β = 0.60: A2 = 0.002827 m², v1 = 2.12 m/s, v2 = 5.89 m/s, ΔP = 500 × 0.8704 × (0.01667 ÷ (0.984 × 0.002827))² = 15.6 kPa, about 1.59 m of water"],
    parts=[("Inlet cylinder", "Straight section at pipe size with the high pressure tap, often a ring of holes into an annular chamber"),
           ("Converging cone", "Narrows the flow smoothly to the throat"),
           ("Throat", "Short cylinder of diameter d where the low pressure is measured"),
           ("Diverging cone", "Long, gently opening cone that recovers most of the pressure drop"),
           ("DP transmitter and impulse lines", "Measure the pressure difference and send a 4 to 20 mA signal, with square root extraction in the transmitter or DCS")],
    uses=[("Water supply mains", "Large diameter raw and treated water lines where low pressure loss saves pumping power."),
          ("Slurries and dirty liquids", "The smooth shape has no sharp edge to wear and no corner where solids collect."),
          ("Boiler feed water", "Accurate DP flow measurement at high pressure and temperature."),
          ("Air and gas ducts", "Combustion air and gas flows where only a small pressure loss is allowed.")],
    pros=["Low permanent pressure loss compared with an orifice plate", "Discharge coefficient is stable and close to 1, with little wear", "Handles dirty liquids and slurries better than an orifice"],
    cons=["Long and heavy, so it is hard to fit and costly in large sizes", "Turndown is limited by the square law, like other DP meters", "Hard to change the beta ratio once installed"],
    tips=["Respect the straight pipe lengths upstream given in ISO 5167 for the fittings in your line.",
          "On liquid service, mount the transmitter below the taps and slope the impulse lines so gas bubbles vent back to the pipe.",
          "Zero the DP transmitter with the equalising valve open and both lines full before trusting low flow readings.",
          "Check where square root extraction is done; doing it in both the transmitter and the DCS gives a badly wrong flow."],
    faq=[("Why does a venturi meter have a lower pressure loss than an orifice plate?", "The gentle outlet cone slows the liquid gradually, so most of its kinetic energy turns back into pressure. An orifice plate creates a jet and eddies that waste much more energy."),
         ("What is the beta ratio of a venturi meter?", "It is the throat diameter divided by the pipe inner diameter. A smaller beta gives a larger DP at the same flow, but also a larger permanent loss."),
         ("Does a venturi meter need calibration?", "A venturi built and installed to ISO 5167 can be used with the standard coefficients and uncertainty. Calibration in a flow lab improves accuracy where needed."),
         ("Why is the flow proportional to the square root of DP?", "From Bernoulli's equation the pressure drop rises with the square of velocity. Turning that round, flow equals a constant times the square root of the DP.")],
    cal=[("flow/venturi-flow-calculator", "Venturi Flow Calculator"), ("flow/reynolds-number-calculator", "Reynolds Number Calculator")],
    glo=[("venturi-tube", "Venturi Tube"), ("beta-ratio", "Beta Ratio"), ("bernoulli-equation", "Bernoulli Equation")],
    cmp=[("orifice-plate-vs-venturi-meter", "Orifice Plate vs Venturi Meter")],
    tool=[("tools/troubleshooting/dp-flow-transmitter-fault-finder", "DP Flow Transmitter Fault Finder")],
    blog=("venturi-tube-flow-meter", "Venturi tube flow meter"))

SCENE = r"""
var cy=165,R0=60,N=130,pt=[],CD=0.984,D=0.1;for(var i=0;i<N;i++)pt.push({x:20+Math.random()*600,y:Math.random()*2-1});
function rr(x){var rt=P.beta*R0;if(x<150)return R0;if(x<230)return R0+(rt-R0)*(x-150)/80;if(x<290)return rt;if(x<520)return rt+(R0-rt)*(x-290)/230;return R0;}
function calc(){var Q=P.q/3600,A1=Math.PI*D*D/4,A2=A1*P.beta*P.beta,dp=1000*(1-Math.pow(P.beta,4))/2*Math.pow(Q/(CD*A2),2);return{v1:Q/A1,v2:Q/A2,dp:dp};}
function upd(){var c=calc();o('v1',m(c.v1,2)+' m/s');o('v2',m(c.v2,2)+' m/s');o('dp',m(c.dp/1000,1)+' kPa');o('hw',m(c.dp/9810,2)+' m of water');}
function step(dt){var v0=P.q/100*70+3;for(var i=0;i<N;i++){var p=pt[i],r=rr(p.x);p.x+=v0*R0*R0/(r*r)*dt;if(p.x>620){p.x=20;p.y=Math.random()*2-1;}}}
function draw(){var c=calc(),f=clamp(c.dp/25000,0,1),ov=c.dp>25000;
L('Particle speed shown slowed down',20,22,11,'#5b6576','left');
rc(20,cy-R0,600,2*R0,'#e6f0fd');
C.fillStyle='#9aa5b8';C.beginPath();C.moveTo(20,cy-R0-12);for(var x=20;x<=620;x+=5)C.lineTo(x,cy-rr(x));C.lineTo(620,cy-R0-12);C.closePath();C.fill();
C.beginPath();C.moveTo(20,cy+R0+12);for(var x=20;x<=620;x+=5)C.lineTo(x,cy+rr(x));C.lineTo(620,cy+R0+12);C.closePath();C.fill();
C.fillStyle='#1e63b8';for(var i=0;i<N;i++){var p=pt[i];C.fillRect(p.x-1.5,cy+p.y*rr(p.x)*0.88-1.5,3,3);}
ar(30,cy,80,cy,'#1a2333',2);L('Flow',55,cy-14,12,'#1a2333','center',1);
ln(100,cy-R0-12,100,78,'#b02a52',2.5);ln(100,78,360,78,'#b02a52',2.5);ln(360,78,360,70,'#b02a52',2.5);
var ty=cy-rr(260);ln(260,ty,260,86,'#1e63b8',2.5);ln(260,86,420,86,'#1e63b8',2.5);ln(420,86,420,70,'#1e63b8',2.5);
rc(340,26,100,44,'#1a2333',null,8);L('DP',356,38,12,'#fff','center',1);rc(372,32,60,12,'#334155');rc(372,32,60*f,12,ov?'#ef4444':'#f59e0b');
L(ov?'over range':m(c.dp/1000,1)+' kPa',402,56,11,'#4ade80','center',1);L('0 to 25 kPa',446,40,11,'#5b6576','left',0);
L('H',92,90,12,'#b02a52','right',1);L('L',252,96,12,'#1e63b8','right',1);
L('Inlet',85,250,11,'#334155','center',1);L('Converging',190,250,11,'#334155','center',1);L('Throat',260,250,11,'#334155','center',1);L('Diverging cone',405,250,11,'#334155','center',1);
L('d ÷ D = '+m(P.beta,2),260,cy,11,'#1a2333','center',1);
var y0=282,sc=58*f,lf=0.12;ln(20,y0,620,y0,'#cbd5e1',1,[4,4]);
C.strokeStyle='#d9622b';C.lineWidth=2.5;C.beginPath();for(var x=20;x<=620;x+=4){var g=0;if(x>=150&&x<230)g=sm((x-150)/80);else if(x>=230&&x<290)g=1;else if(x>=290&&x<520)g=1-(1-lf)*sm((x-290)/230);else if(x>=520)g=lf;var y=y0+g*sc;if(x==20)C.moveTo(x,y);else C.lineTo(x,y);}C.stroke();
L('Pressure along the meter',20,y0-12,11,'#5b6576','left',1);if(f>0.1)L('small permanent loss',612,y0+lf*sc+14,11,'#d9622b','right',1);
mk(1,110,cy+40);mk(2,190,cy+rr(190)-16);mk(3,282,ty+14);mk(4,450,cy+rr(450)-24);mk(5,326,48);mk(6,240,y0-12);}
"""
