PAGE = dict(
    slug="flow-nozzle", grp="Flow", name="Flow Nozzle", kw="How a Flow Nozzle Works",
    title="How a Flow Nozzle Works: Animated Diagram, Formula, Example",
    desc="How a flow nozzle works, animated: flow speeds up through a smooth throat, the pressure drops and a DP transmitter reads it. Size flow and permanent loss live.",
    h1="How a Flow Nozzle Works",
    hero="Change the pipe size, the beta ratio and the differential pressure. Watch the flow accelerate through the throat and read the flow rate and the pressure that is lost for good.",
    quick="A flow nozzle is a differential pressure flow element with a smooth, rounded inlet that narrows the flow to a throat. The flow speeds up, the pressure falls, and the flow rate is worked out from the square root of that pressure difference.",
    intro=["A flow nozzle sits between pipe flanges like an orifice plate, but instead of a sharp edge it has a curved inlet that guides the fluid smoothly into a cylindrical throat. Because the flow follows the wall, the discharge coefficient is close to 1 and very stable.",
           "As the fluid passes the throat its velocity rises and its static pressure drops, exactly as Bernoulli's equation predicts. Pressure taps on each side feed a DP transmitter, and flow is proportional to the square root of the measured difference.",
           "Nozzles are common on high velocity steam, boiler feedwater and gas lines where a sharp orifice edge would erode. They are also used as reference meters for testing pumps and compressors."],
    sliders=[("D", "Pipe internal diameter", 50, 500, 200, 10, 0, "mm"), ("b", "Beta ratio d ÷ D", 0.30, 0.80, 0.60, 0.01, 2, ""), ("dp", "Differential pressure", 1, 100, 25, 1, 0, "kPa")],
    outs=[("c", "Discharge coefficient C (ISA 1932, high Re)"), ("q", "Water flow rate"), ("v", "Throat velocity"), ("pl", "Permanent pressure loss")],
    legend=["Upstream pipe flow", "Converging rounded inlet", "Throat, d = β × D", "High pressure tap", "Low pressure tap", "DP transmitter", "Pressure along the pipe with permanent loss"],
    steps=["Fluid approaches the nozzle at the pipe velocity and full line pressure.",
           "The rounded inlet guides the flow smoothly into the smaller throat without a sharp vena contracta.",
           "In the throat the velocity is highest and the static pressure is lowest.",
           "The DP transmitter measures the pressure difference between the upstream and throat side taps.",
           "Downstream the jet spreads out and part of the pressure recovers; the rest is lost as permanent pressure loss."],
    formula=["Q = C ÷ √(1 − β⁴) × (π ÷ 4) × d² × √(2 × ΔP ÷ ρ)",
             "C ≈ 0.9900 − 0.2262 × β^4.1   (ISA 1932 nozzle, ISO 5167, high Reynolds number)",
             "Permanent loss ≈ ΔP × (√(1 − β⁴(1 − C²)) − Cβ²) ÷ (√(1 − β⁴(1 − C²)) + Cβ²)",
             "Example: D = 200 mm, β = 0.60, d = 120 mm, C ≈ 0.962, water ρ = 998 kg/m³, ΔP = 25 kPa",
             "Q ≈ 0.962 ÷ 0.932 × 0.01131 m² × 7.08 m/s ≈ 0.0826 m³/s ≈ 297 m³/h; throat velocity ≈ 7.3 m/s; permanent loss ≈ 12.1 kPa"],
    parts=[("Nozzle body", "Machined element with a quarter ellipse or radius inlet and a cylindrical throat"),
           ("Throat", "The smallest diameter d, where velocity is highest and pressure lowest"),
           ("Pressure taps", "Corner or wall taps upstream and at the throat side, as defined in ISO 5167"),
           ("Impulse lines and manifold", "Carry both pressures to the transmitter and allow zeroing and isolation"),
           ("DP transmitter", "Measures ΔP and usually applies square root extraction to give flow")],
    uses=[("Steam flow", "High velocity steam lines where an orifice edge would wear quickly."),
          ("Boiler feedwater", "Reliable flow measurement at high pressure and temperature."),
          ("Pump and compressor testing", "Reference flow element in performance test circuits."),
          ("Gas and air lines", "Stable coefficient for large volumes at high Reynolds number.")],
    pros=["Discharge coefficient near 1 and stable over a wide Reynolds number range", "Resists erosion better than a sharp edged orifice plate", "Higher flow than an orifice of the same bore for the same ΔP"],
    cons=["Costlier to make and install than an orifice plate", "Bore cannot be changed easily for a new range", "Permanent pressure loss is higher than for a venturi tube"],
    tips=["Respect the straight pipe lengths given in ISO 5167 upstream and downstream, or fit a flow conditioner.",
          "For steam, fill the impulse lines with condensate and mount the transmitter below the taps.",
          "Check that the pipe Reynolds number is inside the range for which the coefficient is valid.",
          "During shutdowns inspect the throat for deposits; a smaller throat makes the meter read high."],
    faq=[("How is a flow nozzle different from an orifice plate?", "An orifice has a sharp edge that makes the jet contract after the plate, giving C near 0.6. A nozzle has a smooth inlet, so the jet fills the throat and C is near 0.96 to 0.99."),
         ("How is it different from a venturi tube?", "A venturi adds a long diverging cone after the throat that recovers most of the pressure. A nozzle has no recovery cone, so its permanent loss is higher but it is shorter and cheaper."),
         ("What is the beta ratio?", "It is the throat diameter divided by the pipe internal diameter. Typical nozzle beta ratios lie between about 0.3 and 0.8."),
         ("Why is square root extraction needed?", "ΔP rises with the square of flow. Taking the square root turns the transmitter signal into a value proportional to flow.")],
    cal=[("flow/flow-nozzle-calculator", "Flow Nozzle Calculator"), ("flow/reynolds-number-calculator", "Reynolds Number Calculator"), ("flow/orifice-flow-calculator", "Orifice Flow Calculator")],
    glo=[("beta-ratio", "Beta Ratio"), ("discharge-coefficient", "Discharge Coefficient"), ("venturi-tube", "Venturi Tube")],
    cmp=[("orifice-plate-vs-venturi-meter", "Orifice Plate vs Venturi Meter")],
    tool=[("tools/troubleshooting/dp-flow-transmitter-fault-finder", "DP Flow Transmitter Fault Finder")],
    blog=("flow-nozzle-working-principle", "Flow nozzle working principle"))

SCENE = r"""
var pts=[],cy=130,R=50,x0=230,x1=290,x2=322;
for(var i=0;i<70;i++)pts.push({x:20+Math.random()*600,f:Math.random()*1.8-0.9});
function cc(){return 0.99-0.2262*Math.pow(P.b,4.1);}
function qv(){var C=cc(),d=P.b*P.D/1000;return C/Math.sqrt(1-Math.pow(P.b,4))*Math.PI/4*d*d*Math.sqrt(2*P.dp*1000/998);}
function loss(){var C=cc(),b2=P.b*P.b,a=Math.sqrt(1-b2*b2*(1-C*C));return P.dp*(a-C*b2)/(a+C*b2);}
function upd(){var d=P.b*P.D/1000;o('c',m(cc(),3));o('q',m(qv()*3600,1)+' m³/h');o('v',m(qv()/(Math.PI/4*d*d),2)+' m/s');o('pl',m(loss(),1)+' kPa ('+m(loss()/P.dp*100,0)+' % of ΔP)');}
function hh(x){var r=P.b*R;if(x<x0)return R;if(x<x1){var t=(x-x0)/(x1-x0);return R-(R-r)*Math.sqrt(1-(1-t)*(1-t));}if(x<x2)return r;return r+(R-r)*clamp((x-x2)/200,0,1);}
function step(dt){pts.forEach(function(p){var h=hh(p.x);p.x+=dt*32*R/h;if(p.x>620){p.x=20;p.f=Math.random()*1.8-0.9;}});}
function prof(x){var p1=0,lo=-P.dp,rec=-loss();if(x<x0)return p1;if(x<x2)return p1+(lo-p1)*sm((x-x0)/(x2-x0));if(x<350)return lo;if(x<560)return lo+(rec-lo)*sm((x-350)/210);return rec;}
function draw(){var r=P.b*R,ys=function(p){return 240-p*0.85;};
L('Particle speed exaggerated',20,22,11,'#5b6576','left');
pipe(20,620,cy,R);
C.fillStyle='rgba(30,99,184,0.08)';C.beginPath();C.moveTo(x2,cy-r);for(var x=x2;x<=520;x+=6)C.lineTo(x,cy-hh(x));for(var x=520;x>=x2;x-=6)C.lineTo(x,cy+hh(x));C.closePath();C.fill();
pts.forEach(function(p){var h=hh(p.x),y=cy+p.f*h,s=32*R/h;ln(p.x-Math.min(18,s*0.08),y,p.x,y,'#1e63b8',2);});
for(var sgn=-1;sgn<=1;sgn+=2){C.fillStyle='#64748b';C.beginPath();C.moveTo(x0,cy+sgn*R);for(var t=0;t<=1.0001;t+=0.05){var a=t*Math.PI/2;C.lineTo(x0+(x1-x0)*(1-Math.cos(a)),cy+sgn*(R-(R-r)*Math.sin(a)));}C.lineTo(x2,cy+sgn*r);C.lineTo(x2,cy+sgn*R);C.closePath();C.fill();
var ex=375,ey=cy+sgn*(r+(R-r)*0.55);C.strokeStyle='rgba(100,116,139,0.7)';C.lineWidth=1.5;C.beginPath();C.arc(ex,ey,Math.max(6,(R-r)*0.35),T*3*sgn,T*3*sgn+4.2);C.stroke();}
ln(180,68,180,40,'#475569',3);ln(180,40,232,40,'#475569',3);ln(340,68,340,40,'#475569',3);ln(340,40,308,40,'#475569',3);
rc(232,28,76,26,'#1a2333',null,6);L('ΔP '+m(P.dp,0)+' kPa',270,41,11,'#fff','center',1);ci(300,33,3,'rgba(34,197,94,'+(0.4+0.6*(0.5+0.5*Math.sin(T*5)))+')');
L('D = '+m(P.D,0)+' mm',70,206,11,'#1a2333','left',1);L('Throat d = '+m(P.b*P.D,0)+' mm',318,206,11,'#1a2333','left',1);
L('Pressure along the pipe',20,224,11,'#5b6576','left',1);
ln(20,ys(0),620,ys(0),'#cbd5e1',1,[4,4]);
C.strokeStyle='#d9622b';C.lineWidth=3;C.beginPath();for(var x=20;x<=620;x+=4){var y=ys(prof(x));if(x==20)C.moveTo(x,y);else C.lineTo(x,y);}C.stroke();
var dx=20+((T*90)%600);ci(dx,ys(prof(dx)),5,'#1e63b8','#fff',2);
ar(336,ys(0),336,ys(-P.dp)-2,'#1a2333',1.5);L('ΔP',344,(ys(0)+ys(-P.dp))/2,11,'#1a2333','left',1);
ar(600,ys(0),600,ys(-loss())-2,'#b91c1c',1.5);L('Permanent loss '+m(loss(),1)+' kPa',592,ys(-loss())+12,11,'#b91c1c','right',1);
mk(1,110,100);mk(2,240,206);mk(3,300,180);mk(4,160,52);mk(5,360,52);mk(6,222,16);mk(7,40,ys(0)+18);}
"""
