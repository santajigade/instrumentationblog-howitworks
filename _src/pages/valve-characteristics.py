PAGE = dict(
    slug="valve-characteristics", grp="Control Valve", name="Control Valve Flow Characteristics", kw="How Control Valve Flow Characteristics Work",
    title="How Control Valve Flow Characteristics Work: Animated Diagram",
    desc="How control valve flow characteristics work, animated: linear, equal percentage and quick opening curves, and how valve authority bends the installed curve.",
    h1="How Control Valve Flow Characteristics Work",
    hero="Move the valve travel, pick a trim and change the valve authority. Watch the flow in the pipe, the pressure drop shared between valve and line, and the inherent and installed curves on the graph.",
    quick="A flow characteristic is the relation between valve travel and flow. The inherent characteristic is measured at constant pressure drop and is set by the trim shape, while the installed characteristic is what you get in the real pipe, where the valve pressure drop falls as flow rises.",
    intro=["Every control valve has a flow characteristic that tells how much flow passes at each travel. The three common inherent shapes are linear, equal percentage and quick opening, and the plug or cage profile decides which one a valve has.",
           "The inherent curve is measured with a constant pressure drop across the valve, as defined in IEC 60534 and ISA 75. In a real plant the pump, pipe and equipment take part of the pressure, so the valve sees less pressure drop as the flow rises.",
           "The share of pressure drop that the valve keeps at full flow is called valve authority. Low authority bends the installed curve upwards, which is why equal percentage trim is often chosen to give a nearly linear installed response."],
    sliders=[("x", "Valve travel (opening)", 0, 100, 50, 1, 0, "%"), ("n", "Valve authority N", 0.1, 1, 0.3, 0.05, 2, ""), ("ch", "Trim: 1 linear, 2 equal %, 3 quick opening", 1, 3, 2, 1, 0, "")],
    outs=[("fi", "Inherent flow (constant ΔP)"), ("fq", "Installed flow (with authority N)"), ("dp", "Valve share of total pressure drop now"), ("cv", "Cv at this travel (rated Cv 50)")],
    legend=["Pump giving a constant total pressure drop", "Control valve plug and seat", "Pipe and equipment resistance", "Pressure drop split: valve against line", "Inherent characteristic (dashed)", "Installed characteristic (solid)"],
    steps=["The plug profile sets the inherent characteristic: flow fraction f as a function of travel x at constant pressure drop.",
           "Linear trim gives f = x, equal percentage gives f = R^(x − 1) and quick opening gives a large flow change near the seat.",
           "In the plant the total pressure drop is shared between the valve and the pipe, heat exchangers and fittings in series.",
           "As the valve opens and flow rises, the line takes more pressure drop, so the valve has less and the flow rises more slowly than the inherent curve says.",
           "The result is the installed characteristic; the lower the valve authority, the more it bends away from the inherent curve."],
    formula=["Installed flow fraction: q = f ÷ √(N + (1 − N) × f²), where f is the inherent flow fraction and N the valve authority",
             "Inherent: linear f = x; equal percentage f = R^(x − 1) with R = 50; quick opening f = √x (common approximation)",
             "Valve authority N = ΔP valve at full open ÷ total system ΔP; valve share of ΔP at any point = N × q² ÷ f²",
             "Cv at travel = Cv rated × f, with Cv rated = 50 in this demo",
             "Example: 50 % travel, equal %, N = 0.3: f = 50^(−0.5) = 0.141, q = 0.141 ÷ √(0.3 + 0.7 × 0.02) = 0.252, so 25.2 % flow; valve share of ΔP = 95.5 %, Cv = 7.07"],
    parts=[("Plug or cage", "Contoured plug or cage window shape that sets the inherent characteristic"),
           ("Seat ring", "Ring the plug closes against; the gap to the plug sets the flow area"),
           ("Actuator and positioner", "Move the stem to the travel requested by the controller"),
           ("Pipe, fittings and equipment", "Series resistance that takes a growing share of pressure drop as flow rises"),
           ("Pump or pressure source", "Supplies the total pressure drop shared by valve and line")],
    uses=[("Valve sizing", "Choosing linear or equal percentage trim to match the process during sizing."),
          ("Loop tuning", "Explains why loop gain changes with valve opening and why a loop is sluggish at one load and unstable at another."),
          ("Pump systems", "Equal percentage trim in long pipelines where the line takes most of the pressure drop."),
          ("On off and safety service", "Quick opening trim where full flow is needed with a short stroke, such as relief and dump valves.")],
    pros=["Matching the characteristic to the system keeps the loop gain nearly constant", "Equal percentage trim tolerates oversizing and low authority well", "Quick opening trim gives large capacity with short stroke"],
    cons=["The inherent curve is not what the loop sees; the installed curve depends on the whole system", "Very low authority makes control poor near full open whatever the trim", "Changing the characteristic later means changing the trim parts"],
    tips=["Find the valve authority from the process data before choosing a trim; a value between about 0.25 and 0.5 is a common design target.",
          "If a loop is fast at low flow and slow at high flow, compare the installed curve with the trim chosen; a linear trim at low authority often causes this.",
          "A positioner can apply a characterisation curve in software, but the trim still decides the real flow at each travel.",
          "Stroke the valve in steps and log flow against travel to see the installed characteristic directly in the field."],
    faq=[("What is the inherent characteristic of a control valve?", "It is the flow against travel curve measured with a constant pressure drop across the valve. It depends only on the trim shape."),
         ("What is the installed characteristic?", "It is the flow against travel curve in the real system, where the valve pressure drop changes with flow. It depends on the trim and on the valve authority."),
         ("Why is equal percentage trim so common?", "In most process systems the valve has a small share of the total pressure drop. Equal percentage trim then gives an installed curve close to linear, which keeps loop gain steady."),
         ("When should linear trim be used?", "Linear trim suits systems where most of the pressure drop stays across the valve, such as level control with constant head or bypass valves.")],
    cal=[("control-valve/installed-valve-characteristic-calculator", "Installed Valve Characteristic Calculator"), ("control-valve/valve-authority-calculator", "Valve Authority Calculator"), ("control-valve/valve-rangeability-calculator", "Valve Rangeability Calculator")],
    glo=[("valve-characteristic", "Valve Characteristic"), ("installed-characteristic", "Installed Characteristic"), ("valve-authority", "Valve Authority"), ("valve-rangeability", "Valve Rangeability")],
    cmp=[("linear-vs-equal-percentage-valve", "Linear vs Equal Percentage Valve")],
    tool=[("tools/practice-tests/control-valve-sizing-quiz", "Control Valve Sizing Quiz")],
    blog=("flow-characteristics-of-control-valves", "Flow characteristics of control valves"))

SCENE = r"""
var RG=50,xs=0.5,pts=[],PL=[[30,150],[386,150]];
for(var i=0;i<50;i++)pts.push({x:Math.random()*356,o:Math.random()*2-1});
function CH(){return Math.round(P.ch);}
function fi(x,c){x=clamp(x,0,1);if(c==1)return x;if(c==3)return Math.sqrt(x);return x<=0?0:Math.pow(RG,x-1);}
function fq(f,n){return f<=0?0:f/Math.sqrt(n+(1-n)*f*f);}
function upd(){var c=CH(),f=fi(P.x/100,c),q=fq(f,P.n);o('fi',m(f*100,1)+' %');o('fq',m(q*100,1)+' %');o('dp',f>0?m(P.n*q*q/(f*f)*100,1)+' %':'100 % (shut)');o('cv',m(50*f,2));}
function step(dt){xs+=(P.x/100-xs)*Math.min(1,dt/0.6);var q=fq(fi(xs,CH()),P.n),v=q>0.002?15+150*q:0;for(var i=0;i<pts.length;i++){pts[i].x+=v*dt;if(pts[i].x>356)pts[i].x-=356;}}
function draw(){var c=CH(),f=fi(xs,c),q=fq(f,P.n),sh=f>0?P.n*q*q/(f*f):1,g=0.5+0.5*Math.sin(T*5);
L('Flow speed in the pipe follows the installed flow',20,22,11,'#5b6576','left');
rc(30,136,356,28,'#e6f0fd');rc(30,130,356,6,'#9aa5b8');rc(30,164,356,6,'#9aa5b8');
C.fillStyle='#1e63b8';pts.forEach(function(p){var X=30+p.x;if(X>150&&X<190)return;C.fillRect(X-1.5,150+p.o*9-1.5,3,3);});
ci(52,150,22,'#1a2333','#475569',2);for(var k=0;k<3;k++){var a=T*6*q+k*2.09;ln(52,150,52+16*Math.cos(a),150+16*Math.sin(a),'#94a3b8',2);}L('Pump',52,186,11,'#334155','center',1);
rc(150,118,40,64,'#9aa5b8',null,6);rc(154,140,32,20,'#e6f0fd');rc(150,144,40,12,'#64748b');var gap=Math.max(1,xs*10);rc(160,148-gap-8,20,8,'#475569');ln(170,70,170,148-gap-8,'#334155',4);
C.fillStyle='#1a2333';C.beginPath();C.ellipse(170,66,30,10,0,0,Math.PI*2);C.fill();L('Valve',186,100,11,'#334155','left',1);
rc(270,138,60,24,'#cbd5e1','#64748b',4);for(var k=0;k<6;k++)ln(276+k*10,140,276+k*10,160,'#64748b',1.5);L('Line and exchanger',300,186,11,'#334155','center',1);
ar(350,150,380,150,'#1a2333',2);
var bx=40,by=218,bw=330,bh=24;L('Total pressure drop shared in series',bx,by-12,11,'#5b6576','left',1);
rc(bx,by,bw*sh,bh,'#b02a52');rc(bx+bw*sh,by,bw*(1-sh),bh,'#a8620a');if(sh>0.18)L('Valve '+m(sh*100,0)+' %',bx+6,by+12,11,'#fff','left',1);if(sh<0.82)L('Line '+m((1-sh)*100,0)+' %',bx+bw-6,by+12,11,'#fff','right',1);
ln(bx+bw*P.n,by-4,bx+bw*P.n,by+bh+4,'#1a2333',1.5,[3,3]);L('N at full open',bx+bw*P.n,by+bh+14,11,'#1a2333','center');
rc(40,290,330,52,'#1a2333',null,6);L('Travel '+m(xs*100,0)+' %',54,306,12,'#fff','left',1);L('Inherent '+m(f*100,1)+' %',54,326,12,'#93c5fd','left',1);L('Installed '+m(q*100,1)+' %',356,326,13,'#fbbf24','right',1);L(['','Linear','Equal %','Quick opening'][c],356,306,12,'#fff','right',1);
var gx0=430,gx1=620,gy0=60,gy1=290,X=function(x){return gx0+x*(gx1-gx0);},Y=function(v){return gy1-v*(gy1-gy0);};
rc(gx0,gy0,gx1-gx0,gy1-gy0,'#f8fafc','#e2e8f0');ln(gx0,gy1,gx1,gy0,'#e2e8f0',1);
[1,2,3].forEach(function(k){if(k==c)return;C.strokeStyle='#cbd5e1';C.lineWidth=1.2;C.beginPath();for(var x=0;x<=1.0001;x+=0.02){var XX=X(x),YY=Y(fi(x,k));if(x==0)C.moveTo(XX,YY);else C.lineTo(XX,YY);}C.stroke();});
C.strokeStyle='#1e63b8';C.lineWidth=2;C.setLineDash([5,4]);C.beginPath();for(var x=0;x<=1.0001;x+=0.02){var XX=X(x),YY=Y(fi(x,c));if(x==0)C.moveTo(XX,YY);else C.lineTo(XX,YY);}C.stroke();C.setLineDash([]);
C.strokeStyle='#d97706';C.lineWidth=2.8;C.beginPath();for(var x=0;x<=1.0001;x+=0.02){var XX=X(x),YY=Y(fq(fi(x,c),P.n));if(x==0)C.moveTo(XX,YY);else C.lineTo(XX,YY);}C.stroke();
L('Flow %',gx0,gy0-12,11,'#334155','left',1);L('100',gx0-4,gy0+4,11,'#5b6576','right');L('0',gx0-4,gy1,11,'#5b6576','right');L('travel 0 to 100 %',gx1,gy1+14,11,'#5b6576','right');
var px=X(xs);ln(px,Y(q),px,gy1,'#94a3b8',1,[3,3]);ci(px,Y(f),4,'#1e63b8','#fff',1.5);ci(px,Y(q),5+g,'#d97706','#fff',2);
ln(gx0+8,gy0+12,gx0+26,gy0+12,'#1e63b8',2,[5,4]);L('inherent',gx0+30,gy0+12,11,'#1e63b8','left',1);ln(gx0+8,gy0+30,gx0+26,gy0+30,'#d97706',2.8);L('installed',gx0+30,gy0+30,11,'#d97706','left',1);
mk(1,52,116);mk(2,214,150);mk(3,300,118);mk(4,384,by+12);mk(5,gx0+108,gy0+12);mk(6,gx0+102,gy0+34);}
"""
