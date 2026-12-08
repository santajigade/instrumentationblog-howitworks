PAGE = dict(
    slug="butterfly-valve", grp="Control Valve", name="Butterfly Control Valve", kw="How a Butterfly Control Valve Works",
    title="How a Butterfly Control Valve Works: Animated Diagram and Cv",
    desc="How a butterfly control valve works, animated: a quarter turn disc opens two crescent gaps, the open area grows with angle and Cv sets the flow.",
    h1="How a Butterfly Control Valve Works",
    hero="Move the disc angle and the pressure drop. Watch the disc turn on its shaft, the two crescent shaped gaps open in the front view and the flow follow the Cv curve.",
    quick="A butterfly control valve throttles flow with a round disc that turns a quarter turn on a shaft across the pipe. As the disc turns from 0 to 90 degrees, the gaps above and below it grow, the Cv rises and the flow equals Kv times the square root of the pressure drop.",
    intro=["The butterfly valve is the simplest rotary control valve. A thin round disc sits in the bore of a short wafer or lug body, and a shaft through the disc lets an actuator turn it from closed at 0 degrees to fully open at 90 degrees.",
           "Because the body is short and the bore stays almost clear when open, a butterfly valve passes a large flow for its size and weight. That makes it the usual choice for big lines of water, air, flue gas and cooling water.",
           "The disc never leaves the flow, so it always adds some resistance and feels a strong dynamic torque from the fluid. Most control applications therefore throttle in the middle part of the stroke and use a positioner on a rotary actuator."],
    sliders=[("a", "Disc opening angle", 0, 90, 45, 1, 0, "°"), ("dp", "Pressure drop across the valve", 0.2, 5, 1, 0.1, 1, "bar")],
    outs=[("af", "Open area as % of the bore"), ("cv", "Cv at this angle (rated Cv 1000)"), ("kv", "Kv = 0.865 × Cv"), ("q", "Water flow through the valve")],
    legend=["Valve body and pipe bore", "Disc", "Shaft turning the disc", "Seat liner around the bore", "Quarter turn actuator", "Position indicator, 0 to 90°", "Front view: open crescent gaps", "Cv against disc angle"],
    steps=["The controller output reaches the positioner, which drives the rotary actuator until the shaft reaches the requested angle.",
           "The shaft turns the disc away from the seat liner, opening a gap above and a gap below the disc.",
           "Seen along the pipe, the disc covers an ellipse of the bore; the rest of the bore, two crescents, is open to flow.",
           "As the angle grows the open area rises slowly at first and then quickly, giving a curve close to equal percentage in the lower part of the stroke.",
           "The flow through the valve equals Kv times the square root of the pressure drop divided by the specific gravity."],
    formula=["Liquid flow: Q = Kv × √(ΔP ÷ SG), Q in m³/h and ΔP in bar; Kv = 0.865 × Cv",
             "Thin disc geometry: open area fraction = 1 − cos θ, with θ = 0° closed and 90° fully open",
             "Demo model: Cv = Cv rated × (1 − cos θ); real catalogue curves differ because of disc thickness and the shaft",
             "Here Cv rated = 1000 at 90° and the liquid is water, SG = 1",
             "Example: θ = 45°, ΔP = 1 bar: 1 − cos 45° = 0.293, Cv = 293, Kv = 253, Q = 253 × √1 = 253 m³/h"],
    parts=[("Body", "Short wafer, lug or double flanged body that fits between pipe flanges"),
           ("Disc", "Round closure part that stays in the flow and turns a quarter turn"),
           ("Shaft", "Passes through the disc and transmits actuator torque; offset in high performance designs"),
           ("Seat", "Elastomer liner or metal seat ring that the disc edge presses against for shut off"),
           ("Actuator and positioner", "Pneumatic rotary actuator turns the shaft; the positioner holds the requested angle")],
    uses=[("Cooling water control", "Throttling of large cooling water and service water lines."),
          ("Air and flue gas dampers", "Draft, combustion air and ventilation flow control in big ducts."),
          ("Water treatment", "Filter inlet, backwash and distribution valves in large pipes."),
          ("Tank isolation and bypass", "On off and coarse throttling duty where a light, compact valve is needed.")],
    pros=["Light, compact and low cost, especially in large sizes", "High capacity with low pressure loss when open", "Quick quarter turn operation with a simple rotary actuator"],
    cons=["Limited useful throttling range near the closed and fully open ends", "High dynamic torque from the flow on the disc", "Disc always sits in the flow; not suitable for slurries that build up or for pigging"],
    tips=["Size the valve so normal flow falls in the middle of the stroke; many users limit throttling to about 60 to 70 degrees open.",
          "Check that the disc clears the pipe and gasket bore when open, especially with lined pipe or thick flanges.",
          "Install with the shaft horizontal on dirty service so solids do not settle in the lower shaft bearing.",
          "A valve that hunts near the seat is often oversized; check the angle at normal flow before retuning the loop."],
    faq=[("Why is the area curve so flat near closed?", "The open area follows 1 − cos θ, which grows very slowly for small angles. The first 20 degrees open only about 6 % of the bore in the thin disc model."),
         ("What is a high performance butterfly valve?", "It has a shaft offset from the disc centre and from the pipe centre line. The disc swings away from the seat as it opens, which reduces seat wear and allows metal or reinforced seats."),
         ("What is Cv?", "Cv is the flow of water in US gallons per minute that passes the valve with a pressure drop of 1 psi. Kv is the metric version in m³/h at 1 bar, and Kv = 0.865 × Cv."),
         ("Can a butterfly valve give tight shut off?", "A resilient seated valve can give very tight shut off at low pressure. Triple offset metal seated designs are used for tight shut off at high temperature and pressure.")],
    cal=[("control-valve/cv-calculator-liquid", "Control Valve Cv Calculator for Liquids"), ("control-valve/control-valve-opening-calculator", "Control Valve Opening Calculator"), ("control-valve/valve-pressure-drop-calculator", "Valve Pressure Drop Calculator")],
    glo=[("butterfly-valve", "Butterfly Valve"), ("flow-coefficient-cv", "Flow Coefficient Cv"), ("valve-actuator", "Valve Actuator")],
    cmp=[("butterfly-vs-ball-valve", "Butterfly vs Ball Valve"), ("globe-vs-ball-control-valve", "Globe vs Ball Control Valve")],
    tool=[("tools/troubleshooting/control-valve-fault-finder", "Control Valve Fault Finder")],
    blog=("butterfly-valve-vs-ball-valve-control", "Butterfly valve vs ball valve for control"))

SCENE = r"""
var CVR=1000,as=45,pts=[],R=60,CY=210,CX=170;
for(var i=0;i<60;i++)pts.push({x:20+Math.random()*290,y:(Math.random()*2-1)*(R-4)});
function af(a){return 1-Math.cos(a*Math.PI/180);}
function upd(){var f=af(P.a),c=CVR*f,kv=0.865*c;o('af',m(f*100,1)+' %');o('cv',m(c,0));o('kv',m(kv,0));o('q',m(kv*Math.sqrt(P.dp),0)+' m³/h');}
function step(dt){as+=(P.a-as)*Math.min(1,dt/0.5);var q=0.865*CVR*af(as)*Math.sqrt(P.dp),v=q>0.5?25+110*clamp(q/1500,0,1):0;
for(var i=0;i<pts.length;i++){var p=pts[i];p.x+=v*dt;if(p.x>310){p.x=20;p.y=(Math.random()*2-1)*(R-4);}}}
function draw(){var th=as*Math.PI/180,h=R*Math.cos(th),g=0.5+0.5*Math.sin(T*5);
L('Gap width drawn for a thin disc',20,22,11,'#5b6576','left');
rc(20,CY-R-12,290,12,'#9aa5b8');rc(20,CY+R,290,12,'#9aa5b8');rc(20,CY-R,290,2*R,'#e6f0fd');
rc(CX-14,CY-R-20,28,8,'#64748b');rc(CX-14,CY+R+12,28,8,'#64748b');rc(CX-6,CY-R-4,12,4,'#1a2333');rc(CX-6,CY+R,12,4,'#1a2333');
var q=0.865*CVR*af(as)*Math.sqrt(P.dp);C.fillStyle='#1e63b8';
if(q>0.5)pts.forEach(function(p){var y=p.y,d=Math.abs(p.x-CX);if(d<46&&Math.abs(y)<h+4){var gap=(R-h),tgt=(y<0?-1:1)*(h+4+Math.abs(y)/R*Math.max(gap-8,0));var w=sm(1-d/46);y=y+(tgt-y)*w;}C.fillRect(p.x-1.5,CY+y-1.5,3,3);});
var sx=Math.sin(th)*R,sy=Math.cos(th)*R;C.lineCap='round';ln(CX-sx,CY-sy,CX+sx,CY+sy,'#334155',9);C.lineCap='butt';ci(CX,CY,7,'#1a2333','#fff',2);
ar(34,CY,74,CY,'#1a2333',2);L('Flow',54,CY+R+28,11,'#334155','center',1);
rc(CX-40,40,80,44,'#1a2333',null,8);L('Actuator',CX,54,11,'#fff','center',1);L('rotary',CX,70,11,'#cbd5e1','center');ln(CX,84,CX,CY-R-20,'#334155',4,[4,3]);
C.setLineDash([3,6]);C.lineDashOffset=-T*20;ln(CX+40,62,CX+70,62,'#16a34a',2,[3,6]);C.setLineDash([]);C.lineDashOffset=0;ci(CX+76,62,5,'rgba(34,197,94,'+(0.4+0.6*g)+')');L('air',CX+84,62,11,'#16a34a','left',1);
var dx=CX-86,dy=62;C.strokeStyle='#cbd5e1';C.lineWidth=5;C.beginPath();C.arc(dx,dy,18,-Math.PI/2,0);C.stroke();ln(dx,dy,dx+18*Math.sin(th),dy-18*Math.cos(th),'#d9622b',2.5);ci(dx,dy,3,'#1a2333');L('0',dx,dy-26,11,'#5b6576','center');L('90',dx+24,dy+2,11,'#5b6576','left');L(m(as,0)+'°',dx,dy+28,12,'#1a2333','center',1);
var fx=380,fy=CY;L('Front view',fx,fy-R-26,12,'#5b6576','center',1);ci(fx,fy,R+8,'#9aa5b8');ci(fx,fy,R,'rgba(30,99,184,'+(0.30+0.15*g)+')');
C.fillStyle='#475569';C.beginPath();C.ellipse(fx,fy,R,Math.max(h,0.5),0,0,Math.PI*2);C.fill();ln(fx-R-8,fy,fx+R+8,fy,'#1a2333',3);
L('open '+m(af(as)*100,1)+' %',fx,fy+R+18,12,'#1e63b8','center',1);
var gx0=480,gx1=620,gy0=80,gy1=260,X=function(a){return gx0+a/90*(gx1-gx0);},Y=function(c){return gy1-c/CVR*(gy1-gy0);};
rc(gx0,gy0,gx1-gx0,gy1-gy0,'#f8fafc','#e2e8f0');C.strokeStyle='#b02a52';C.lineWidth=2.5;C.beginPath();for(var a=0;a<=90;a+=2){var XX=X(a),YY=Y(CVR*af(a));if(a==0)C.moveTo(XX,YY);else C.lineTo(XX,YY);}C.stroke();
L('Cv',gx0,gy0-12,11,'#b02a52','left',1);L('1000',gx0-4,gy0+4,11,'#5b6576','right');L('0',gx0-4,gy1,11,'#5b6576','right');L('angle 0 to 90°',gx1,gy1+14,11,'#5b6576','right');
var px=X(as),py=Y(CVR*af(as));ln(px,py,px,gy1,'#b02a52',1,[3,3]);ci(px,py,5+g,'#b02a52','#fff',2);
rc(330,304,290,40,'#1a2333',null,6);L('Q '+m(q,0)+' m³/h',340,324,13,'#fff','left',1);L('ΔP '+m(P.dp,1)+' bar',610,324,12,'#fbbf24','right',1);
mk(1,40,CY-R+16);mk(2,CX+sx+14,CY+sy-2);mk(3,CX+18,CY-14);mk(4,CX+32,CY+R+16);mk(5,CX-54,40);mk(6,dx-30,dy);mk(7,fx+R+20,fy-R);mk(8,gx0+16,gy0+16);}
"""
