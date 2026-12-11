PAGE = dict(
    slug="target-flow-meter", grp="Flow", name="Target Flow Meter", kw="How a Target Flow Meter Works",
    title="How a Target Flow Meter Works: Animated Diagram and Formula",
    desc="How a target flow meter works, animated: flow pushes on a disc in the pipe, a force bar carries the drag to strain gauges and flow follows the square root.",
    h1="How a Target Flow Meter Works",
    hero="Change the flow velocity and the size of the target disc. Watch the liquid push the target, the force bar bend the strain gauges and the force grow with the square of the flow while the square root output stays linear.",
    quick="A target flow meter places a flat disc, the target, in the centre of the pipe facing the flow. The fluid pushes on it with a drag force that rises with the square of the velocity, and a force sensor on the target arm converts that force into a flow signal.",
    intro=["The target meter is one of the oldest force based flow meters and is still used where other meters struggle. It handles dirty liquids, slurries, viscous oils, steam and gas, and it has no small ports that can block.",
           "The disc is held on a rod or force bar that passes through a flexible seal in the pipe wall. The drag force tries to tip the bar by a tiny amount, and strain gauges or a force balance mechanism outside the pipe measure it.",
           "Because the force is proportional to density times velocity squared, the meter behaves like a differential pressure meter. The transmitter applies square root extraction so the 4 to 20 mA output is linear with flow."],
    sliders=[("v", "Mean flow velocity in the pipe", 0.2, 5, 2, 0.1, 1, "m/s"), ("b", "Target to pipe diameter ratio β", 0.5, 0.8, 0.7, 0.05, 2, "")],
    outs=[("q", "Volume flow in a DN100 pipe"), ("f", "Drag force on the target"), ("fp", "Force as percent of full scale (5 m/s)"), ("ma", "Output with square root extraction")],
    legend=["Pipe with liquid flowing left to right", "Target disc facing the flow", "Force bar passing through a flexure seal", "Strain gauges on the force bar", "Transmitter with square root extraction", "Wake and eddies behind the target", "Graph: force rises with flow squared"],
    steps=["The liquid flows around the target disc mounted at the centre of the pipe, facing the flow.",
           "The disc blocks part of the flow, so pressure builds on its front face and a low pressure wake forms behind it, giving a net drag force downstream.",
           "The drag force acts on the force bar, which passes through a flexure seal and transmits a tiny deflection to the outside of the pipe.",
           "Strain gauges bonded to the bar change resistance with the bending strain, and a bridge circuit converts this to a voltage proportional to force.",
           "The transmitter takes the square root of the force signal, because flow is proportional to the square root of force, and sends a linear 4 to 20 mA output."],
    formula=["Drag force on the target: F = Cd × A t × ρ × v² ÷ 2",
             "Target area A t = π × d² ÷ 4 with d = β × D; volume flow Q = v × π × D² ÷ 4",
             "Flow from force: Q = K × √(F ÷ ρ), where the meter factor K comes from calibration",
             "Output with square root extraction: I = 4 + 16 × √(F ÷ F max) mA",
             "Example: D = 100 mm, β = 0.7, ρ = 1000 kg/m³, Cd = 1.2 assumed, v = 2 m/s: A t = 0.003848 m², F = 1.2 × 0.003848 × 1000 × 2² ÷ 2 = 9.24 N and Q = 56.5 m³/h; full scale at 5 m/s gives F max = 57.7 N, so I = 4 + 16 × √0.16 = 10.40 mA"],
    parts=[("Target disc", "Sharp edged flat disc at the pipe centre, sized as a ratio of the pipe bore"),
           ("Force bar", "Rod that carries the drag force from the disc to the sensing element"),
           ("Flexure seal", "Thin flexible diaphragm or tube that seals the process while letting the bar deflect"),
           ("Strain gauge bridge", "Gauges on the bar that turn the bending strain into a millivolt signal"),
           ("Transmitter", "Amplifies the bridge signal, takes the square root and sends 4 to 20 mA or a digital value")],
    uses=[("Dirty and viscous liquids", "Crude oil, fuel oil, tar and slurries that would clog small pressure taps."),
          ("Steam and hot condensate", "High temperature service where the robust body and seal suit the conditions."),
          ("Bidirectional flow", "Some designs measure force in both directions, so they read forward and reverse flow."),
          ("Flow switching", "Simple target flow switches give an alarm on low or no flow in cooling and lube oil lines.")],
    pros=["No small ports or impulse lines to block, so it suits dirty and viscous fluids", "Fast response because the force acts directly on the disc", "Works on liquids, gases and steam in a wide range of pipe sizes"],
    cons=["Square law gives limited turndown; a 10 to 1 flow range is a 100 to 1 force range", "The disc causes a permanent pressure loss similar to an orifice plate", "Needs a full pipe, straight runs and flow calibration for good accuracy"],
    tips=["Install with enough straight pipe upstream, because a distorted velocity profile changes the force on the disc.",
          "Zero the meter with the pipe full and the liquid still; an empty pipe or trapped gas gives a false zero.",
          "Inspect the target edge during shutdowns; erosion or build up changes the drag coefficient and the calibration.",
          "If density changes, apply density compensation, because the force depends on density as well as velocity."],
    faq=[("Why is the output square rooted?", "The drag force rises with the square of velocity. Taking the square root of the force signal gives an output that is linear with flow."),
         ("What is the drag coefficient of the target?", "It depends on the disc shape and the ratio of disc to pipe diameter. For a given meter it is fixed by design and confirmed by flow calibration."),
         ("Is a target meter the same as a target flow switch?", "They use the same idea. The switch uses a paddle or disc that trips a microswitch above a set flow, while the meter measures the force continuously."),
         ("Can a target meter measure gas?", "Yes. Gas and steam give a smaller force for the same velocity because of their lower density, so the target and range are sized for the gas conditions.")],
    cal=[("flow/pipe-flow-velocity-calculator", "Pipe Flow Velocity Calculator"), ("instrumentation-signal/square-root-extraction-calculator", "Square Root Extraction Calculator"), ("flow/turndown-ratio-calculator", "Turndown Ratio Calculator")],
    glo=[("volumetric-flow-rate", "Volumetric Flow Rate"), ("turndown-ratio", "Turndown Ratio"), ("turbulent-flow", "Turbulent Flow")],
    cmp=[("orifice-plate-vs-venturi-meter", "Orifice Plate vs Venturi Meter")],
    tool=[("tools/practice-tests/flow-measurement-quiz", "Flow Measurement Quiz")],
    blog=("target-flow-meter-working-principle", "Target flow meter working principle"))

SCENE = r"""
var CD=1.2,D=0.1,CY=196,RP=50,XT=250,pts=[],vv=2,edd=[];for(var i=0;i<46;i++)pts.push([Math.random()*420,(Math.random()*2-1)*44]);for(var i=0;i<5;i++)edd.push([Math.random(),Math.random()*6.28]);
function F(v,b){var d=b*D;return CD*Math.PI*d*d/4*1000*v*v/2;}
function upd(){var q=P.v*Math.PI*D*D/4*3600,f=F(P.v,P.b),fm=F(5,P.b),r=f/fm;o('q',m(q,1)+' m³/h');o('f',m(f,2)+' N');o('fp',m(r*100,1)+' %');o('ma',m(4+16*Math.sqrt(r),2)+' mA');}
function step(dt){vv+=(P.v-vv)*Math.min(1,dt/0.8);var hd=P.b*RP;pts.forEach(function(p){var y0=p[1],near=Math.abs(p[0]+20-XT)<60,sp=(Math.abs(y0)>hd?1.4:1);p[0]+=dt*(20+28*vv)*sp;if(p[0]>420){p[0]=0;p[1]=(Math.random()*2-1)*44;}});edd.forEach(function(e){e[1]+=dt*(1+vv*1.5);});}
function draw(){var hd=P.b*RP,r=F(vv,P.b)/F(5,P.b),th=0.16*r,tx=XT+Math.sin(th)*(CY-118);
L('Bar deflection greatly exaggerated; real movement is tiny',20,22,11,'#5b6576','left');
pipe(20,440,CY,RP,'#dbeafe');
pts.forEach(function(p){var x=20+p[0],y=p[1],ad=Math.abs(y),dx=x-XT,g=sm(1-Math.abs(dx+10)/50);if(ad<hd+6)y=y+(Math.sign(y||1)*(hd+6)-y)*g;if(x>XT+6&&x<XT+60&&ad<hd)return;ci(x,CY+y,2.6,'#1e63b8');});
edd.forEach(function(e,k){var ex=XT+22+e[0]*30,ey=CY+(k%2?1:-1)*hd*0.45;C.strokeStyle='rgba(30,99,184,0.55)';C.lineWidth=1.5;C.beginPath();C.arc(ex,ey,6+3*k%2,e[1],e[1]+4.2);C.stroke();});
C.save();C.translate(XT,118);C.rotate(-th);rc(-3,0,6,CY-118,'#64748b',null);C.restore();
rc(tx-5,CY-hd,10,2*hd,'#d9622b','#7c2d12',2);
var fa=8+30*r;ar(XT-26-fa,CY,XT-12,CY,'#b02a52',2.5);L('F',XT-30-fa,CY-12,13,'#b02a52','center',1);
rc(XT-14,118,28,22,'#94a3b8','#475569',3);L('Seal',XT+20,129,11,'#5b6576','left');
rc(XT-8,70,16,48,'#cbd5e1','#475569',2);var sc=Math.round(120+120*r);rc(XT-14,82,6,22,'rgb(250,'+(250-sc/2|0)+','+(250-sc|0)+')','#a8620a',1);rc(XT+8,82,6,22,'rgb(250,'+(250-sc/2|0)+','+(250-sc|0)+')','#a8620a',1);
rc(140,32,220,38,'#1a2333',null,6);var ma=4+16*Math.sqrt(r);L('Transmitter, square root extraction',250,44,11,'#cbd5e1','center',1);L(m(F(vv,P.b),2)+' N  →  '+m(ma,2)+' mA',250,60,12,'#fbbf24','center',1);
var g=0.5+0.5*Math.sin(T*6);ci(350,40,3,'rgba(34,197,94,'+(0.4+0.6*g)+')');
L('Flow '+m(vv,1)+' m/s',60,CY+RP+28,12,'#1e3a8a','left',1);ar(60,CY+RP+44,120,CY+RP+44,'#1e3a8a',2);L('DN100, β '+m(P.b,2),300,CY+RP+28,12,'#5b6576','left');
var gx0=468,gx1=626,gy0=70,gy1=220,X=function(v){return gx0+v/5*(gx1-gx0);},Y=function(f){return gy1-f*(gy1-gy0);};
rc(gx0,gy0,gx1-gx0,gy1-gy0,'#f8fafc','#e2e8f0');C.lineWidth=2.2;C.strokeStyle='#b02a52';C.beginPath();for(var v=0;v<=5.001;v+=0.1){var x=X(v),y=Y(v*v/25);if(v>0)C.lineTo(x,y);else C.moveTo(x,y);}C.stroke();
C.strokeStyle='#1e63b8';C.beginPath();C.moveTo(X(0),Y(0));C.lineTo(X(5),Y(1));C.stroke();
L('Force',gx0+6,gy0+14,11,'#b02a52','left',1);L('Output after √',gx0+6,gy0+30,11,'#1e63b8','left',1);L('Flow 0 to 5 m/s',gx1,gy1+14,11,'#5b6576','right');L('100 %',gx0-4,gy0+4,11,'#5b6576','right');L('0',gx0-4,gy1,11,'#5b6576','right');
var px=X(vv);ln(px,gy0+40,px,gy1,'#94a3b8',1,[3,3]);ci(px,Y(r),4+g,'#b02a52','#fff',2);ci(px,Y(vv/5),4+g,'#1e63b8','#fff',2);
rc(gx0,250,gx1-gx0,76,'#1a2333',null,6);L('Q '+m(vv*Math.PI*D*D/4*3600,1)+' m³/h',gx0+10,268,13,'#fff','left',1);L('F '+m(F(vv,P.b),2)+' N, '+m(r*100,1)+' %',gx0+10,290,12,'#fda4af','left',1);L(m(ma,2)+' mA',gx0+10,312,13,'#fbbf24','left',1);
mk(1,50,CY-30);mk(2,tx+18,CY+hd-8);mk(3,XT-28,130);mk(4,XT+26,92);mk(5,372,52);mk(6,XT+68,CY-hd*0.45-14);mk(7,gx1-14,gy0+14);}
"""
