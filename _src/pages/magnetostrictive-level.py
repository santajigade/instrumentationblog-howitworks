PAGE = dict(
    slug="magnetostrictive-level", grp="Level", name="Magnetostrictive Level Transmitter", kw="How a Magnetostrictive Level Transmitter Works",
    title="How a Magnetostrictive Level Transmitter Works: Animated Diagram",
    desc="How a magnetostrictive level transmitter works, animated: a current pulse meets the float magnet, a twist wave returns and its timing gives the level.",
    h1="How a Magnetostrictive Level Transmitter Works",
    hero="Move the product level and the interface level sliders. Watch the current pulse run down the waveguide, the twist waves start at each float magnet and the return times change on the timing chart.",
    quick="A magnetostrictive level transmitter sends a current pulse down a wire inside a probe tube. Where the pulse's magnetic field meets the field of a magnet in the float, the wire twists, and the time this twist wave takes to travel back to the head gives the float position and so the level.",
    intro=["Magnetostrictive transmitters are float based, but the float has no mechanical link to the electronics. It slides freely on a vertical probe and carries ring magnets, while all the sensing happens inside the sealed probe tube.",
           "The heart of the sensor is the waveguide, a wire made of a magnetostrictive alloy that changes shape slightly in a magnetic field. Timing a mechanical wave along this wire gives a very fine and repeatable position measurement.",
           "Because each float makes its own return pulse, one probe can carry two floats and measure the product level and the interface level at the same time. That makes the method popular for tank gauging, inventory and oil and water separation."],
    sliders=[("l", "Product level (top float)", 2.0, 3.8, 2.5, 0.05, 2, "m"), ("li", "Interface level (bottom float)", 0.2, 1.8, 1.0, 0.05, 2, "m")],
    outs=[("tp", "Return time from the product float"), ("ti", "Return time from the interface float"), ("th", "Thickness of the upper layer"), ("ma", "Product level output, 0 to 4 m range")],
    legend=["Head: sends the current pulse and times the return", "Waveguide wire inside the probe tube", "Product float with ring magnets", "Interface float, heavier, rides on the water", "Twist wave travelling back to the head", "Damping element at the probe end", "Timing chart: start pulse and float returns"],
    steps=["The electronics send a short current pulse through the waveguide wire, which creates a circular magnetic field all along the wire.",
           "At each float, the axial field of the float magnets combines with the pulse field and the magnetostrictive wire twists locally, known as the Wiedemann effect.",
           "The twist travels along the wire as a torsional strain wave at a fixed speed of a few thousand metres per second, in both directions.",
           "The wave going down is absorbed by a damping element at the probe end, while the wave going up is picked up by a sensor in the head.",
           "The time between the start pulse and each return gives the distance to each float, which is converted to product and interface level."],
    formula=["Distance from the head reference: d = v × t, where v is the wave speed in the waveguide and t the return time",
             "Level = H − d, where H is the distance from the reference point to 0 % level",
             "Upper layer thickness = product level − interface level",
             "Output = 4 + 16 × level ÷ span mA",
             "Example: H = 4.0 m, v = 2850 m/s assumed: product at 2.50 m gives d = 1.50 m and t = 1.50 ÷ 2850 = 526.3 µs; interface at 1.00 m gives t = 3.00 ÷ 2850 = 1052.6 µs; layer 1.50 m; output 4 + 16 × 2.5 ÷ 4 = 14.0 mA"],
    parts=[("Electronics head", "Generates the current pulse, picks up the return waves and calculates the levels"),
           ("Waveguide", "Magnetostrictive alloy wire or tube running the length of the probe"),
           ("Probe tube", "Sealed stainless or plastic tube that protects the waveguide from the process"),
           ("Floats", "Ring floats with permanent magnets, sized for the density of each liquid"),
           ("Damping element", "Absorbs the downward wave at the probe end so it does not echo back")],
    uses=[("Tank farm inventory", "Accurate level and volume of fuels and chemicals in storage tanks."),
          ("Oil and water interface", "Separators and settling tanks where the interface float tracks the water layer."),
          ("Process vessels and skids", "Small and medium vessels where a precise, repeatable level is needed."),
          ("Level gauge transmitters", "Fitted on the outside of a magnetic level gauge chamber to add a 4 to 20 mA signal.")],
    pros=["High resolution and repeatability over the full probe length", "Measures product and interface with one probe", "No recalibration needed when the vapour space or the dielectric constant changes"],
    cons=["Has a moving float that can stick on sticky, waxy or dirty liquids", "Float must suit the density of the liquids, so a big density change needs a new float", "Rigid probes need head room above the tank to install or remove"],
    tips=["Order the interface float for the actual densities of both liquids; it must sink in the upper liquid and float on the lower one.",
          "Leave the inactive zones at the top and bottom of the probe out of the calibrated range.",
          "If the reading freezes, slide the float by hand on a removed probe to check for build up or a damaged float.",
          "Keep strong magnets and steel objects away from the probe, because they can distort the float field and give a false return."],
    faq=[("What is magnetostriction?", "It is the property of some magnetic materials to change shape slightly when magnetised. In the waveguide it makes the wire twist where the pulse field meets the float magnet field."),
         ("How does one probe measure two levels?", "Each float carries its own magnet and produces its own return wave. The electronics see two returns at different times and calculate a distance for each."),
         ("Is the reading affected by foam or vapour?", "The float follows the liquid surface, not the gas above it, so vapour does not affect it. Thick foam can hold the float up slightly if the float density is very low."),
         ("What is the gradient on a magnetostrictive probe?", "It is the calibrated wave speed of that probe's waveguide, given on its label or certificate. The electronics use it to turn return time into distance.")],
    cal=[("level/tank-volume-calculator", "Tank Volume Calculator"), ("level/interface-level-calculator", "Interface Level Calculator"), ("level/float-buoyancy-calculator", "Float Buoyancy Calculator")],
    glo=[("interface-level", "Interface Level"), ("magnetic-level-gauge", "Magnetic Level Gauge")],
    cmp=[("displacer-vs-guided-wave-radar", "Displacer vs Guided Wave Radar")],
    tool=[("tools/practice-tests/level-measurement-quiz", "Level Measurement Quiz")],
    blog=("magnetostrictive-level-transmitter-working", "Magnetostrictive level transmitter working"))

SCENE = r"""
var HP=4.0,V=2850,YT=70,SC=66,PX=200,cyc=0.3,CY=2.0;
function upd(){var tp=(HP-P.l)/V*1e6,ti=(HP-P.li)/V*1e6;o('tp',m(tp,1)+' µs');o('ti',m(ti,1)+' µs');o('th',m(P.l-P.li,2)+' m');o('ma',m(P.l,2)+' m = '+m(4+16*P.l/4,2)+' mA');}
function step(dt){cyc=(cyc+dt)%CY;}
function tw(y,a,col){C.globalAlpha=a;C.strokeStyle=col;C.lineWidth=2.5;for(var k=-1;k<=1;k++){var yy=y+k*6;C.beginPath();C.moveTo(PX-9,yy-4);C.lineTo(PX+9,yy+4);C.stroke();}C.globalAlpha=1;}
function draw(){var yb=YT+HP*SC,yl=YT+(HP-P.l)*SC,yi=YT+(HP-P.li)*SC,vis=0.9,s=cyc;
L('Pulse and wave travel slowed down; probe length 4 m',20,22,11,'#5b6576','left');
rc(80,YT,240,yb-YT,'#f8fafc','#475569',4);wave(82,318,yl,yi,'rgba(251,191,36,0.55)');wave(82,318,yi,yb-2,'rgba(147,197,253,0.85)',1.5);
L('Oil',290,(yl+yi)/2,12,'#92400e','center',1);L('Water',290,(yi+yb)/2,12,'#1e3a8a','center',1);
rc(PX-25,34,50,30,'#1a2333',null,6);L('Head',PX,49,11,'#fff','center',1);rc(PX-6,64,12,yb-62,'#e2e8f0','#64748b',3);
var pulse=s<0.12;ln(PX,66,PX,yb-6,pulse?'#facc15':'#94a3b8',pulse?3:1.5);if(pulse){ln(PX,66,PX,yb-6,'rgba(250,204,21,0.4)',8);}
rc(PX-8,yb-14,16,12,'#57534e',null,2);
function fl(y,w,h,c){rc(PX-w/2,y-h/2,w,h,c,'#1a2333',5);rc(PX-w/2+4,y-3,8,6,'#b91c1c');rc(PX+w/2-12,y-3,8,6,'#b91c1c');rc(PX-7,y-h/2,14,h,'#e2e8f0','#64748b',2);}
var bob=1.5*Math.sin(T*2.4);fl(yl+bob,70,20,'#d1d5db');fl(yi+bob*0.6,62,18,'#9ca3af');
var t0=0.12,sp=(yb-YT)/1.6,tl=(yl-66)/sp,ti=(yi-66)/sp;
var m5=Math.max(yl-40,YT+50);[[yl,tl,'#d9622b'],[yi,ti,'#7c3aed']].forEach(function(f){if(s>t0){var d=(s-t0)*sp,yu=f[0]-d,yd=f[0]+d;if(yu>68){tw(yu,1,f[2]);if(yu>YT+40)m5=yu;}if(yd<yb-14)tw(yd,0.35,f[2]);}});
ln(345,YT,345,yl,'#1a2333',1,[4,3]);ar(345,YT+4,345,yl-2,'#1a2333',1.2);L('d',352,(YT+yl)/2,13,'#1a2333','left',1);ln(335,yb,345,yb,'#1a2333',1);L('0 %',350,yb-2,11,'#5b6576','left');
var X0=392,X1=624,Y0=70,Y1=248,TM=1500,X=function(us){return X0+12+us/TM*(X1-X0-24);};
rc(X0,Y0,X1-X0,Y1-Y0,'#f6f8fc','#dde3ee',6);L('Timing chart',X0,Y0-12,11,'#5b6576','left',1);
var tp=(HP-P.l)/V*1e6,tI=(HP-P.li)/V*1e6,B1=130,B2=190,B3=236;
ln(X(0),B1,X(TM),B1,'#94a3b8',1);ln(X(0),B2,X(TM),B2,'#94a3b8',1);
rc(X(0),B1-34,6,34,'#ca8a04');L('Start pulse',X(0)+10,B1-40,11,'#1a2333','left',1);
rc(X(tp)-3,B2-40,6,40,'#d9622b');rc(X(tI)-3,B2-28,6,28,'#7c3aed');L(m(tp,0)+' µs',X(tp),B2-50,11,'#d9622b','center',1);L(m(tI,0)+' µs',X(tI),B2-36,11,'#7c3aed','center',1);
for(var k=0;k<=3;k++){var us=k*500;ln(X(us),B3-14,X(us),B3-10,'#94a3b8',1);L(us+(k==3?' µs':''),X(us),B3,11,'#5b6576',k==3?'right':'center');}L('Returns',X(TM),B2-12,11,'#5b6576','right',1);
var sw=(s-t0)/(1.6)*(HP/V*1e6);if(s>t0&&sw<TM)ln(X(sw),Y0+6,X(sw),B2+4,'#16a34a',1.5);
rc(X0,268,X1-X0,58,'#1a2333',null,6);L('Product '+m(P.l,2)+' m',X0+12,286,13,'#fff','left',1);L(m(4+16*P.l/4,2)+' mA',X1-12,286,13,'#fbbf24','right',1);L('Interface '+m(P.li,2)+' m',X0+12,310,12,'#c4b5fd','left',1);
mk(1,PX-40,49);mk(2,PX+20,YT+22);mk(3,PX+50,yl+bob);mk(4,PX-48,yi);mk(5,PX+24,m5);mk(6,PX+22,yb-10);mk(7,X1-14,Y0+16);}
"""
