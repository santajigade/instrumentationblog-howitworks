PAGE = dict(
    slug="v-cone-flow-meter", grp="Flow", name="V Cone Flow Meter", kw="How a V Cone Flow Meter Works",
    title="How a V Cone Flow Meter Works: Animated Diagram and Formula",
    desc="How a V cone flow meter works, animated: liquid speeds up through the ring around a central cone, pressure drops behind it and the DP gives the flow rate.",
    h1="How a V Cone Flow Meter Works",
    hero="Change the flow and the beta ratio of the cone. Watch the liquid speed up through the ring around the cone, see the short wake behind it and check how the differential pressure rises with the square of flow.",
    quick="A V cone flow meter is a differential pressure meter with a cone fixed in the centre of the pipe, pointing upstream. Flow speeds up through the ring shaped gap around the cone, the pressure falls, and the difference between the pipe wall tap upstream and a tap in the back face of the cone gives the flow rate.",
    intro=["The cone meter works on the same Bernoulli principle as the orifice plate and venturi, but the restriction is in the middle of the pipe instead of at the wall. The flow is pushed outward into an annulus between the cone and the pipe wall.",
           "The cone reshapes the velocity profile as the fluid passes it, and the wake behind it is short and made of small, fast eddies. For that reason a cone meter gives a steady DP signal and usually needs less straight pipe than an orifice plate.",
           "The low pressure is sensed at the downstream face of the cone and carried out through the hollow support tube. Cone meters are covered by ISO 5167 part 5, and most are flow calibrated so each meter has its own discharge coefficient."],
    sliders=[("q", "Volume flow of water", 0, 100, 60, 1, 0, "m³/h"), ("beta", "Beta ratio of the cone", 0.45, 0.75, 0.65, 0.01, 2, "")],
    outs=[("dc", "Cone diameter in the 100 mm pipe"), ("va", "Velocity in the annulus"), ("dp", "Differential pressure"), ("hw", "Same DP as water column height")],
    legend=["High pressure tap on the pipe wall", "Cone pointing upstream, centred in the pipe", "Annular gap where the flow speeds up", "Low pressure tap in the back face of the cone", "Short wake of small eddies", "DP transmitter", "Pressure along the meter"],
    steps=["Liquid approaches the cone, and the high pressure tap on the pipe wall just upstream measures the line pressure.",
           "The cone, pointing upstream, pushes the flow outward into the ring shaped gap between the cone edge and the pipe wall.",
           "In the annulus the velocity is highest and the static pressure lowest, as Bernoulli's equation predicts.",
           "Behind the cone the flow closes in again with a short wake, and the low pressure is sensed at the cone's back face through the support tube.",
           "The DP transmitter measures high minus low pressure, and the flow is calculated from the square root of that DP and the meter's calibrated coefficient."],
    formula=["Q = C × A β × √(2 ΔP ÷ (ρ × (1 − β⁴))), where A β = β² × π D² ÷ 4 is the open annulus area",
             "Beta ratio: β = √(D² − d c²) ÷ D, so cone diameter d c = D × √(1 − β²)",
             "ΔP = ρ × (1 − β⁴) ÷ 2 × (Q ÷ (C × A β))², so DP rises with the square of flow",
             "Here D = 100 mm, water at 1000 kg/m³ and C = 0.82 assumed; a real meter uses its own calibrated C",
             "Example: 60 m³/h, β = 0.65: d c = 76.0 mm, A β = 0.003318 m², v = 5.02 m/s in the annulus, ΔP = 500 × 0.8215 × (0.01667 ÷ (0.82 × 0.003318))² = 15.4 kPa, about 1.57 m of water"],
    parts=[("Meter tube", "Flanged spool of the same bore as the pipe that carries the cone and the pressure taps"),
           ("Cone", "Central cone with its point upstream and a sharp edge at the largest diameter"),
           ("Support tube", "Holds the cone on the pipe axis and carries the low pressure from the back face to the outside"),
           ("High and low pressure taps", "Wall tap upstream for high pressure, cone back face for low pressure"),
           ("DP transmitter and manifold", "Measures the pressure difference and sends a 4 to 20 mA or digital signal with square root extraction")],
    uses=[("Wet gas and natural gas", "Gas flows where the space for straight pipe is short, such as skids and wellheads."),
          ("Plant retrofits", "Lines with bends and valves close to the meter where an orifice run would not fit."),
          ("Dirty liquids and steam", "The shape lets small solids and condensate sweep past instead of building up at a plate."),
          ("Large air and flue gas lines", "Combustion air and stack gas where a steady DP signal helps control.")],
    pros=["Needs shorter straight pipe runs than an orifice plate", "Steady, low noise DP signal from the short wake", "No sharp plate edge in the flow path to wear and change the coefficient"],
    cons=["Costs more than an orifice plate and usually needs flow calibration", "Square law limits turndown on a single DP transmitter, like other DP meters", "Cone and support cannot be inspected or changed without removing the spool"],
    tips=["Use the discharge coefficient from the meter's calibration certificate, not a generic value, in the DCS or flow computer.",
          "On gas service mount the transmitter above the taps; on liquid service mount it below so gas or liquid drains back to the pipe.",
          "Zero the DP transmitter with the equalising valve open and the impulse lines full before checking low flow readings.",
          "Make sure square root extraction is done only once, either in the transmitter or in the DCS."],
    faq=[("Why does the cone point upstream?", "The sloped front face guides the flow smoothly into the annulus and flattens the velocity profile. The sharp edge at the largest diameter then fixes the point where the flow separates."),
         ("What is the beta ratio of a cone meter?", "It compares the open annulus area with the pipe area: β equals the square root of D² minus the cone diameter squared, divided by D. A smaller beta gives a larger DP at the same flow."),
         ("Where is the low pressure measured on a cone meter?", "At the downstream face of the cone. A small hole in the back face connects through the hollow support tube to the low pressure connection outside the pipe."),
         ("Is a V cone meter better than an orifice plate?", "It needs less straight pipe and gives a steadier signal, but it costs more and normally needs calibration. An orifice plate built to ISO 5167 is cheaper and can be used without calibration.")],
    cal=[("flow/cone-flow-meter-calculator", "Cone Flow Meter Calculator"), ("flow/straight-pipe-run-calculator", "Straight Pipe Run Calculator"), ("flow/reynolds-number-calculator", "Reynolds Number Calculator")],
    glo=[("beta-ratio", "Beta Ratio"), ("discharge-coefficient", "Discharge Coefficient"), ("differential-pressure", "Differential Pressure")],
    cmp=[("orifice-plate-vs-venturi-meter", "Orifice Plate vs Venturi Meter")],
    tool=[("tools/troubleshooting/dp-flow-transmitter-fault-finder", "DP Flow Transmitter Fault Finder")],
    blog=("v-cone-flow-meter-working-principle", "V cone flow meter working principle"))

SCENE = r"""
var cy=170,R0=62,N=150,pt=[],CD=0.82,D=0.1,XC=250,XE=330,ed=[];for(var i=0;i<N;i++)pt.push({x:20+Math.random()*600,y:Math.random()*2-1});for(var i=0;i<10;i++)ed.push([Math.random(),Math.random()*2-1,Math.random()*6.28]);
function rc0(){return R0*Math.sqrt(1-P.beta*P.beta);}
function cr(x){var rc_=rc0();if(x<XC||x>XE+8)return 0;if(x<=XE)return rc_*(x-XC)/(XE-XC);return rc_*(1-(x-XE)/8);}
function calc(){var Q=P.q/3600,A=Math.PI*D*D/4,Ab=A*P.beta*P.beta,dp=1000*(1-Math.pow(P.beta,4))/2*Math.pow(Q/(CD*Ab),2);return{va:Q/Ab,dp:dp,dc:100*Math.sqrt(1-P.beta*P.beta)};}
function upd(){var c=calc();o('dc',m(c.dc,1)+' mm');o('va',m(c.va,2)+' m/s');o('dp',m(c.dp/1000,1)+' kPa');o('hw',m(c.dp/9810,2)+' m of water');}
function step(dt){var v0=P.q/100*70+3;for(var i=0;i<N;i++){var p=pt[i],r=cr(p.x),a=(R0*R0-r*r)/(R0*R0);p.x+=v0/Math.max(a,0.3)*dt;if(p.x>620){p.x=20;p.y=Math.random()*2-1;}}}
function py(p){var r=cr(p.x),s=p.y<0?-1:1;return cy+s*(r+Math.abs(p.y)*(R0-r)*0.9);}
function draw(){var c=calc(),f=clamp(c.dp/25000,0,1),ov=c.dp>25000,rcn=rc0();
L('Particle speed shown slowed down',20,22,11,'#5b6576','left');
pipe(20,620,cy,R0);
C.fillStyle='#e2e8f0';C.beginPath();C.moveTo(XC,cy);C.lineTo(XE,cy-rcn);C.lineTo(XE+8,cy);C.lineTo(XE,cy+rcn);C.closePath();C.fill();C.strokeStyle='#475569';C.lineWidth=2;C.stroke();
C.fillStyle='#94a3b8';C.beginPath();C.moveTo(XC,cy);C.lineTo(XE,cy-rcn);C.lineTo(XE,cy+rcn);C.closePath();C.fill();
rc(XE+8,cy-4,70,8,'#64748b');rc(XE+70,cy-R0,8,R0,'#64748b');
C.fillStyle='#1e63b8';for(var i=0;i<N;i++){var p=pt[i];C.fillRect(p.x-1.5,py(p)-1.5,3,3);}
var sp=P.q/100;for(var k=0;k<ed.length;k++){var e=ed[k],u=(e[0]+T*0.5*(0.3+sp))%1,ex=XE+10+u*60,ey=cy+e[1]*rcn*0.7*(1-u*0.6);C.strokeStyle='rgba(124,58,237,'+(0.25+0.6*sp*(1-u))+')';C.lineWidth=1.5;C.beginPath();C.arc(ex,ey,4+3*u,e[2]+T*8,e[2]+T*8+4.2);C.stroke();}
ar(30,cy,80,cy,'#1a2333',2);L('Flow',55,cy-14,12,'#1a2333','center',1);
ln(170,cy-R0-12,170,80,'#b02a52',2.5);ln(170,80,380,80,'#b02a52',2.5);ln(380,80,380,72,'#b02a52',2.5);
ci(XE+4,cy,3,'#1e63b8');ln(XE+74,cy-R0-12,XE+74,88,'#1e63b8',2.5);ln(XE+74,88,440,88,'#1e63b8',2.5);ln(440,88,440,72,'#1e63b8',2.5);
rc(360,28,100,44,'#1a2333',null,8);L('DP',376,40,12,'#fff','center',1);rc(392,34,60,12,'#334155');rc(392,34,60*f,12,ov?'#ef4444':'#f59e0b');
L(ov?'over range':m(c.dp/1000,1)+' kPa',422,58,11,'#4ade80','center',1);L('0 to 25 kPa',466,40,11,'#5b6576','left');
L('H',162,88,12,'#b02a52','right',1);L('L',XE+66,80,12,'#1e63b8','right',1);
L('β = '+m(P.beta,2),XE+44,cy+R0+28,12,'#1a2333','center',1);L('cone '+m(c.dc,1)+' mm',XC+30,cy+R0+28,11,'#334155','center',1);
var y0=286,sc=46*f,lf=0.35;ln(20,y0,620,y0,'#cbd5e1',1,[4,4]);
C.strokeStyle='#d9622b';C.lineWidth=2.5;C.beginPath();for(var x=20;x<=620;x+=4){var g=0;if(x>=XC&&x<XE)g=sm((x-XC)/(XE-XC));else if(x>=XE&&x<XE+80)g=1;else if(x>=XE+80&&x<XE+220)g=1-(1-lf)*sm((x-XE-80)/140);else if(x>=XE+220)g=lf;var y=y0+g*sc;if(x==20)C.moveTo(x,y);else C.lineTo(x,y);}C.stroke();
L('Pressure along the meter',20,y0-12,11,'#5b6576','left',1);if(f>0.1)L('permanent loss',612,y0+lf*sc+14,11,'#d9622b','right',1);
mk(1,130,cy-R0-26);mk(2,XC+34,cy);mk(3,XE-20,cy-rcn-(R0-rcn)/2);mk(4,XE+26,cy+18);mk(5,XE+52,cy-rcn*0.6-12);mk(6,346,50);mk(7,220,y0-12);}
"""
