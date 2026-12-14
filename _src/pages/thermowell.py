PAGE = dict(
    slug="thermowell", grp="Temperature", name="Thermowell", kw="How a Thermowell Works",
    title="How a Thermowell Works: Animated Diagram and Wake Frequency",
    desc="How a thermowell works, animated: vortices shed behind the well, the wake frequency rises with velocity and must stay clear of the well's natural frequency.",
    h1="How a Thermowell Works",
    hero="Change the fluid velocity, the tip diameter and the unsupported length of the well. Watch the vortices peel off behind it and see when the wake frequency comes close enough to the natural frequency to make the well vibrate.",
    quick="A thermowell is a closed end tube that goes into the pipe or vessel and holds the temperature sensor, so the sensor can be removed without opening the process. Because it sits in the flow like a small cantilever, it must be checked so the frequency of the vortices shed behind it stays well below its own natural frequency.",
    intro=["A thermowell is a pressure retaining sleeve, usually drilled from solid bar stock, that is welded, screwed or flanged into the line. The RTD or thermocouple slides into its bore and touches the bottom, so heat passes from the fluid through the wall to the sensor.",
           "When fluid flows past the well, vortices break away alternately from each side, forming a vortex street behind it. Each vortex gives the well a small push, so the well is shaken sideways at the wake frequency and along the flow at twice that frequency.",
           "If the wake frequency approaches the natural frequency of the well, the vibration builds up and the well can crack at its root by fatigue. ASME PTC 19.3 TW gives the method to check the frequency ratio and the stresses for a given velocity, length and tip diameter."],
    sliders=[("v", "Fluid velocity", 0.5, 10, 4, 0.1, 1, "m/s"), ("b", "Tip diameter of the well", 16, 32, 22, 1, 0, "mm"), ("l", "Unsupported length", 100, 450, 300, 10, 0, "mm")],
    outs=[("fs", "Wake (vortex shedding) frequency"), ("fn", "Natural frequency, ideal fixed base"), ("r", "Frequency ratio fs ÷ fn"), ("st", "Verdict")],
    legend=["Process flow in the pipe", "Thermowell tip, seen from above", "Vortices shed alternately from each side", "Section looking downstream", "Sensor inside the bore of the well", "Sideways tip vibration (transverse)", "Frequency ratio against the limits"],
    steps=["The well is fitted through a flange or threaded connection, and its closed tip reaches into the flowing fluid.",
           "Fluid splits around the tip and separates from each side in turn, leaving an alternating row of vortices downstream.",
           "Each vortex pulls the well sideways, so it is forced at the wake frequency fs = St × V ÷ B, and along the flow at about 2 fs.",
           "The well behaves like a cantilever fixed at its root, with a natural frequency that falls with the square of its unsupported length.",
           "As long as fs stays well below the installed natural frequency, the motion stays tiny; near resonance the amplitude grows and the root can fail by fatigue."],
    formula=["Wake frequency: fs = St × V ÷ B, with Strouhal number St ≈ 0.22 for a round cylinder over the usual Reynolds number range",
             "Natural frequency of a straight hollow cantilever: fn = (1.875² ÷ 2π) × √(E ÷ ρm) × √(B² + d²) ÷ (4 L²)",
             "Here: 316 stainless steel, E = 193 GPa and ρm = 8000 kg/m³, so √(E ÷ ρm) = 4912 m/s; bore d = 6.6 mm; straight well so root diameter = B",
             "Limits to check under ASME PTC 19.3 TW: fs below 0.8 of the installed fn, and below 0.4 of fn unless in line resonance stresses also pass",
             "Example: V = 4 m/s, B = 22 mm, L = 300 mm: fs = 0.22 × 4 ÷ 0.022 = 40.0 Hz; fn = 0.5595 × 4912 × 0.02297 ÷ (4 × 0.09) = 175 Hz; ratio = 0.23"],
    parts=[("Shank", "The solid drilled body that enters the process and resists pressure, flow and vibration"),
           ("Bore", "The drilled hole that holds the RTD or thermocouple, usually sized just above the sensor diameter"),
           ("Tip", "The closed end that sits in the flow; a thinner tip responds faster but sheds vortices at a higher frequency"),
           ("Process connection", "Flange, thread or weld joint that fixes the root of the well to the pipe"),
           ("Lagging extension", "Extra length outside the connection that clears insulation and keeps the head cool")],
    uses=[("Steam and hot oil lines", "Lets the sensor be changed while the line stays under pressure and temperature."),
          ("Process vessels and reactors", "Protects the sensor from corrosive or abrasive fluids and agitation."),
          ("High velocity gas lines", "Where a wake frequency check decides the length and tip diameter of the well."),
          ("Test points", "Empty wells allow a reference thermometer to be inserted for calibration checks.")],
    pros=["Sensor can be removed and replaced without shutting down the process", "Protects the sensor from pressure, corrosion and mechanical damage", "Solid drilled construction handles high pressure and temperature"],
    cons=["Adds thermal mass, so the measurement responds more slowly", "A long, thin well in fast flow can fail by vortex induced vibration", "Heat conduction along the well can cause an error if immersion is too short"],
    tips=["Ask for a wake frequency calculation to ASME PTC 19.3 TW for every well in high velocity gas or steam service, not just a standard length.",
          "Make sure the sensor touches the bottom of the bore; an air gap at the tip slows the response a lot.",
          "If a long well fails the check, shorten it or use a tapered or thicker shank before adding a support collar.",
          "Apply a little heat transfer compound in the bore only where the temperature rating allows, and never on wells that are often cleaned."],
    faq=[("What is the wake frequency of a thermowell?", "It is the rate at which vortices break away from the well, equal to the Strouhal number times velocity divided by tip diameter. It rises in proportion to the fluid velocity."),
         ("Why do thermowells break?", "Most failures are fatigue cracks at the root caused by vibration when the wake frequency comes close to the natural frequency of the well. Long, thin wells in fast gas or steam flow are the usual victims."),
         ("Does a thermowell slow down the temperature reading?", "Yes. The wall and any gap around the sensor add a thermal lag, so the response time can be several times longer than a bare sensor."),
         ("How deep should a thermowell go?", "Deep enough for the sensing element to be in the flow and away from wall effects, but short enough to pass the wake frequency check. A common practice is to reach the middle third of the pipe in small lines.")],
    cal=[("temperature/sensor-response-time-calculator", "Sensor Response Time Calculator"), ("flow/pipe-flow-velocity-calculator", "Pipe Flow Velocity Calculator"), ("flow/reynolds-number-calculator", "Reynolds Number Calculator")],
    glo=[("thermowell", "Thermowell"), ("wake-frequency", "Wake Frequency"), ("response-time", "Response Time")],
    cmp=[("rtd-vs-thermocouple", "RTD vs Thermocouple")],
    tool=[("downloads/templates/thermowell-datasheet", "Thermowell Datasheet Template"), ("tools/troubleshooting/temperature-sensor-fault-finder", "Temperature Sensor Fault Finder")],
    blog=("thermowell-guide", "Thermowell guide"))

SCENE = r"""
var cy=170,R0=78,XW=130,N=140,pt=[],vx=[],sh=0,side=1,ph=0;for(var i=0;i<N;i++)pt.push({x:20+Math.random()*370,y:Math.random()*2-1});
function calc(){var B=P.b/1000,d=0.0066,L=P.l/1000,fs=0.22*P.v/B,fn=1.875*1.875/(2*Math.PI)*4911.7*Math.sqrt(B*B+d*d)/4/(L*L);return{fs:fs,fn:fn,r:fs/fn};}
function verd(r){return r<0.4?'Below 0.4: clear of both resonances':r<0.8?'0.4 to 0.8: check in line stresses':'Above 0.8: too close, shorten or stiffen';}
function upd(){var c=calc();o('fs',m(c.fs,1)+' Hz');o('fn',m(c.fn,0)+' Hz');o('r',m(c.r,2));o('st',verd(c.r));}
function amp(){var r=calc().r;return clamp(1.2+12*Math.exp(-Math.pow((r-1)/0.16,2))+5*Math.exp(-Math.pow((r-0.5)/0.07,2))+(r>1?4:0),0,14);}
function step(dt){var c=calc(),rw=P.b*1.3,sp=25+P.v*14;for(var i=0;i<N;i++){var p=pt[i];p.x+=sp*dt;var dx=p.x-XW;if(Math.abs(dx)<rw+6){var s=p.y<0?-1:1;}if(p.x>390){p.x=20;p.y=Math.random()*2-1;}}
sh+=dt*(0.6+c.fs/30);if(sh>=0.5){sh-=0.5;side=-side;vx.push({x:XW+rw*0.6,y:cy+side*rw*0.7,s:side,a:0});}
for(var k=vx.length-1;k>=0;k--){var e=vx[k];e.x+=sp*0.75*dt;e.a+=dt*7*e.s;e.y+=(cy+e.s*rw*0.9-e.y)*dt;if(e.x>380)vx.splice(k,1);}
ph+=dt*(0.6+c.fs/30)*Math.PI;}
function draw(){var c=calc(),rw=P.b*1.3,a=amp(),off=a*Math.sin(ph)*0.5;
L('Vortices and vibration exaggerated and slowed down',20,22,11,'#5b6576','left');
L('Top view',20,52,12,'#5b6576','left',1);
pipe(20,390,cy,R0);
C.fillStyle='#1e63b8';for(var i=0;i<N;i++){var p=pt[i],dx=p.x-XW,yy=cy+p.y*(R0-4);if(Math.abs(dx)<rw+10){var pushd=(rw+8)*Math.sqrt(Math.max(0,1-dx*dx/Math.pow(rw+10,2)));if(Math.abs(yy-cy)<pushd)yy=cy+(yy>=cy?1:-1)*pushd;}if(dx>0&&dx<rw*4&&Math.abs(yy-cy)<rw)continue;C.fillRect(p.x-1.5,yy-1.5,3,3);}
for(var k=0;k<vx.length;k++){var e=vx[k],rr=5+(e.x-XW)*0.05,al=clamp(1-(e.x-XW)/260,0.15,1);C.strokeStyle=e.s>0?'rgba(124,58,237,'+al+')':'rgba(217,98,43,'+al+')';C.lineWidth=2;C.beginPath();C.arc(e.x,e.y,rr,e.a,e.a+4.4);C.stroke();}
ci(XW,cy+off,rw,'#94a3b8','#475569',2);ci(XW,cy+off,P.b*0.39,'#e2e8f0','#475569',1);ci(XW,cy+off,P.b*0.25,'#b02a52');
ar(30,100,80,100,'#1a2333',2);L('Flow',55,86,12,'#1a2333','center',1);
L('V = '+m(P.v,1)+' m/s',300,cy+R0+22,12,'#1a2333','center',1);L('B = '+m(P.b,0)+' mm',XW,cy+R0+22,12,'#1a2333','center',1);
var sx=520,sy=166,SR=82,top=sy-SR,lp=P.l*0.3,sw=a*Math.sin(ph);
L('Section looking downstream',sx,28,12,'#5b6576','center',1);
ci(sx,sy,SR+10,'#9aa5b8');ci(sx,sy,SR,'#e6f0fd');for(var j=0;j<10;j++){var u=((j/10)+T*0.4)%1,rr2=SR*0.85*u;ci(sx+Math.cos(j*2.3)*rr2,sy+Math.sin(j*2.3)*rr2,2,'rgba(30,99,184,'+(1-u)+')');}
rc(sx-26,top-22,52,12,'#64748b');rc(sx-8,top-34,16,14,'#475569');
var w=P.b*0.45;C.fillStyle='#94a3b8';C.strokeStyle='#475569';C.lineWidth=2;C.beginPath();C.moveTo(sx-w,top-10);C.lineTo(sx+w,top-10);C.lineTo(sx+w+sw,top+lp);C.lineTo(sx-w+sw,top+lp);C.closePath();C.fill();C.stroke();
ln(sx,top-10,sx+sw*0.95,top+lp-6,'#b02a52',3);ci(sx+sw*0.95,top+lp-8,3,'#b02a52');
var al2=8+a;ar(sx+sw+w+4,top+lp-4,sx+sw+w+4+al2,top+lp-4,'#d9622b',2);ar(sx+sw-w-4,top+lp-4,sx+sw-w-4-al2,top+lp-4,'#d9622b',2);
L('L = '+m(P.l,0)+' mm',sx-SR+4,sy+SR+22,12,'#1a2333','left',1);
var gx=40,gw=520,gy=322,mx=1.2,pr=clamp(c.r/mx,0,1);L('Frequency ratio fs ÷ fn',gx,gy-34,11,'#5b6576','left',1);
rc(gx,gy-8,gw*0.4/mx,16,'#bbf7d0');rc(gx+gw*0.4/mx,gy-8,gw*0.4/mx,16,'#fde68a');rc(gx+gw*0.8/mx,gy-8,gw*0.4/mx,16,'#fecaca');rc(gx,gy-8,gw,16,null,'#94a3b8');
[0,0.4,0.8,1.2].forEach(function(t){L(m(t,1),gx+gw*t/mx,gy+20,11,'#5b6576','center');});
var px=gx+gw*pr;C.fillStyle='#1a2333';C.beginPath();C.moveTo(px,gy-10);C.lineTo(px-6,gy-20);C.lineTo(px+6,gy-20);C.closePath();C.fill();ln(px,gy-10,px,gy+8,'#1a2333',2.5);
L(m(c.r,2)+(c.r>mx?' (off scale)':''),gx+gw+12,gy,12,c.r>=0.8?'#b91c1c':'#1a2333','left',1);
mk(1,300,cy+R0-20);mk(2,XW-rw-16,cy-rw-8);mk(3,250,cy-rw-28);mk(4,sx+SR+6,sy-SR+4);mk(5,sx+40,top+lp*0.5);mk(6,sx,top+lp+22);mk(7,gx+190,gy-34);}
"""
