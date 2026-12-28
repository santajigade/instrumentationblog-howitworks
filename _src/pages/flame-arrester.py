PAGE = dict(
    slug="flame-arrester", grp="Safety", name="Flame Arrester", kw="How a Flame Arrester Works",
    title="How a Flame Arrester Works: Animated Diagram and Formula",
    desc="How a flame arrester works, animated: a flame front enters narrow channels in the element, loses heat to the walls and dies when the gap is below the MESG.",
    h1="How a Flame Arrester Works",
    hero="Change the channel gap of the element, the MESG of the gas and the vent flow. Watch a flame front enter the element and see whether it is quenched or slips through to the tank.",
    quick="A flame arrester stops a flame by forcing it through channels so narrow that the metal walls absorb its heat and quench it. Gas and vapour can still pass, so the tank can breathe while a flame from outside cannot reach it.",
    intro=["A flame arrester is a passive device fitted in a vent or vapour line that lets gas flow through but stops a flame. It protects storage tanks, vapour recovery lines and burners from a flame travelling back from an ignition source.",
           "The heart of the arrester is an element made of many narrow channels, usually crimped stainless steel ribbon. When a flame enters these channels it loses heat to the metal walls faster than it can release heat, and it goes out.",
           "How narrow the channels must be depends on the gas, described by its maximum experimental safe gap (MESG). Arresters are tested and certified to ISO 16852 for a gas group, an installation and a type such as deflagration or detonation."],
    sliders=[("gap", "Channel gap of the element", 0.2, 1.5, 0.5, 0.05, 2, "mm"), ("mesg", "MESG of the gas", 0.25, 1.2, 0.92, 0.01, 2, "mm"), ("q", "Vent flow", 10, 400, 100, 10, 0, "m³/h")],
    outs=[("r", "Gap ratio = gap ÷ MESG"), ("g", "Gas group from MESG (IEC)"), ("res", "Result in this simplified model"), ("v", "Face velocity on a 150 mm element")],
    legend=["Ignition source outside the open vent end", "Flame front travelling along the pipe", "Arrester housing", "Element of narrow channels (crimped ribbon)", "Protected tank", "Zoom on one channel: heat lost to the walls", "Normal vapour flow out of the tank"],
    steps=["In normal service vapour flows through the arrester element as the tank breathes or the line carries gas.",
           "An ignition source outside, such as lightning at the vent or a hot spot downstream, lights the flammable mixture.",
           "The flame front travels along the pipe toward the arrester as a deflagration, or faster as a detonation in a long pipe.",
           "Inside the narrow channels the flame touches a large cold metal surface, loses heat and slows down.",
           "The flame is quenched inside the element, and the gas on the protected side is never ignited."],
    formula=["Simplified quench rule: the flame is stopped when the channel gap is below the MESG of the gas, with a margin set by testing",
             "Gas group (IEC): IIA MESG ≥ 0.9 mm, IIB 0.5 to 0.9 mm, IIC ≤ 0.5 mm",
             "Gap ratio = channel gap ÷ MESG",
             "Face velocity v = Q ÷ A, with A = π d² ÷ 4 for the element face",
             "Example: gap 0.5 mm and MESG 0.92 mm (propane, group IIA) give a ratio of 0.54, so the flame is quenched; d = 150 mm gives A = 0.01767 m², Q = 100 m³/h = 0.02778 m³/s, v = 1.57 m/s"],
    parts=[("Housing", "Pressure rated body with flanges that holds the element and contains the explosion pressure"),
           ("Flame arrester element", "Crimped metal ribbon wound into a disc, forming many small triangular channels"),
           ("Element cage and spacers", "Hold the element in place and spread the flow evenly across its face"),
           ("Temperature sensor", "Detects a flame burning on the element face so the flow can be stopped"),
           ("Weather hood", "Covers an end of line arrester at a tank vent against rain and birds")],
    uses=[("Tank vents", "End of line arresters on vents and breather valves of flammable liquid tanks."),
          ("Vapour recovery and incinerator lines", "In line detonation arresters in long pipes that collect vapours."),
          ("Fuel gas to burners", "Stop a flashback travelling back from a burner into the supply line."),
          ("Process vents and dryers", "Protect solvent handling equipment and vent headers.")],
    pros=["No moving parts and no power needed", "Lets the tank or line breathe while blocking a flame", "Can be selected for deflagration or detonation duty"],
    cons=["Adds pressure drop to the vent or line", "The element can foul, freeze or block, which can over or under pressure a tank", "Only safe within the tested gas group, temperature, pressure and installation"],
    tips=["Check that the gas group on the nameplate covers every vapour in the line; a IIA arrester is not safe for hydrogen.",
          "Inspect and clean the element on a fixed schedule, because a blocked element can damage a tank while pumping in or out.",
          "Keep the installed position and pipe length within the certificate; a deflagration arrester placed too far from the ignition source may face a detonation.",
          "Where stabilised burning is possible, use the element temperature sensor to stop the flow before the element heats through."],
    faq=[("What is MESG?", "The maximum experimental safe gap is the largest gap of a 25 mm long joint that stops an internal explosion from igniting the surrounding gas in a standard test. Gases with a small MESG, such as hydrogen, need finer arrester channels."),
         ("What is the difference between a deflagration and a detonation arrester?", "A deflagration arrester stops flames moving slower than sound, usually close to the ignition point. A detonation arrester has a longer, stronger element that also stops a supersonic detonation front in a long pipe."),
         ("Why does a flame arrester need cleaning?", "Dust, polymer, wax or ice can block the narrow channels. A blocked element raises the pressure drop and can stop a tank from breathing."),
         ("Can a flame arrester hold a flame burning on its face for ever?", "No. Arresters are rated for short time burning or endurance burning, so a temperature sensor and a shut off action are used where burning can continue.")],
    cal=[("safety/temperature-class-calculator", "Temperature Class Calculator"), ("flow/pipe-flow-velocity-calculator", "Pipe Flow Velocity Calculator")],
    glo=[("hazardous-area-zone", "Hazardous Area Zone"), ("lower-explosive-limit", "Lower Explosive Limit"), ("flameproof-enclosure", "Flameproof Enclosure")],
    cmp=[("intrinsic-safety-vs-flameproof", "Intrinsic Safety vs Flameproof")],
    tool=[("downloads/engineering-reference-tables/hazardous-area-zone-gas-group-table", "Hazardous Area Zone and Gas Group Table"), ("tools/practice-tests/hazardous-area-and-ex-quiz", "Hazardous Area and Ex Quiz")],
    blog=("flame-arrester-explained", "Flame arrester explained"))

SCENE = r"""
var mode=0,tm=0,fx=60,vp=[],tg=0,passed=false,cy=160;for(var i=0;i<34;i++)vp.push({x:Math.random(),y:Math.random()});
function grp(){return P.mesg>=0.9?'IIA':(P.mesg>0.5?'IIB':'IIC');}
function qn(){return P.gap<P.mesg;}
function upd(){o('r',m(P.gap/P.mesg,2)+(qn()?' (below 1)':' (1 or more)'));o('g',grp()+' (MESG '+m(P.mesg,2)+' mm)');o('res',qn()?'Flame quenched in the element':'Flame can pass: gap too wide');var A=Math.PI*0.15*0.15/4;o('v',m(P.q/3600/A,2)+' m/s');}
function step(dt){tm+=dt;
if(mode==0&&tm>2.6){mode=1;tm=0;fx=60;passed=false;}
else if(mode==1){fx+=dt*110;if(fx>=256){fx=256;mode=2;tm=0;}}
else if(mode==2&&tm>1.4){if(qn()){mode=3;tm=0;}else{mode=4;tm=0;fx=334;}}
else if(mode==4){fx+=dt*140;if(fx>=474){mode=3;tm=0;passed=true;}}
else if(mode==3&&tm>2.4){mode=0;tm=0;}
for(var i=0;i<vp.length;i++){var p=vp[i];p.x-=dt*(0.04+P.q/400*0.22);if(p.x<0){p.x=1;p.y=Math.random();}}
tg=(tg+dt/2.4)%1;}
function flame(x,r){var f=1+0.15*Math.sin(T*31+x);ci(x,cy,r*f,'rgba(249,115,22,0.85)');ci(x+2,cy,r*0.55*f,'rgba(253,224,71,0.95)');}
function draw(){
L('Flame speed and channel gap exaggerated',20,22,11,'#5b6576','left');
pipe(60,236,cy,14);pipe(334,474,cy,14);
C.beginPath();C.moveTo(236,cy-14);C.lineTo(256,cy-56);C.lineTo(314,cy-56);C.lineTo(334,cy-14);C.lineTo(334,cy+14);C.lineTo(314,cy+56);C.lineTo(256,cy+56);C.lineTo(236,cy+14);C.closePath();C.fillStyle='#e6f0fd';C.fill();C.strokeStyle='#475569';C.lineWidth=3;C.stroke();
var burnt='rgba(120,53,15,0.22)';
if(mode==1||mode==2||mode==4||(mode==3&&tm<1.2))rc(60,cy-14,(mode==1?fx:236)-60,28,burnt);
if(mode==4||(mode==3&&passed))rc(334,cy-14,(mode==4?fx:474)-334,28,burnt);
for(var i=0;i<vp.length;i++){var p=vp[i],px=60+p.x*414,py=cy+(p.y-0.5)*20;if(mode==1&&px<fx)continue;ci(px,py,2,'rgba(30,99,184,0.75)');}
var sp=6+P.gap*5,hot=(mode==2||(mode==3&&!passed&&tm<1.5));
if(hot)rc(256,cy-52,58,104,'rgba(249,115,22,'+(mode==2?0.25:0.25*(1-tm/1.5))+')');
for(var y=cy-52;y<cy+50;y+=sp){rc(256,y,58,3,'#64748b');
if(mode==2){var pen,al;if(qn()){pen=58*0.5*sm(tm/0.5);al=1-sm((tm-0.4)/0.9);}else{pen=58*sm(tm/0.9);al=1;}var yc=y+3+(sp-3)/2;if(al>0.02&&yc<cy+52)ln(256,yc,256+pen,yc,'rgba(234,88,12,'+al+')',Math.max(1.5,sp-4));}}
rc(256,cy-52,58,104,null,'#334155',2);
if(mode==1)flame(fx,12);if(mode==4)flame(fx,12);
if(mode==0&&tm>2.0){var k=(T*12%1)<0.5;if(k){ln(44,cy-24,52,cy-10,'#f59e0b',2.5);ln(52,cy-10,44,cy-6,'#f59e0b',2.5);ln(44,cy-6,54,cy+10,'#f59e0b',2.5);}}
L('Ignition outside',75,108,11,'#1a2333','center',1);L('Open end',60,200,11,'#5b6576','center');
L('Arrester housing',285,90,12,'#1a2333','center',1);L('Element',278,232,12,'#1a2333','left',1);
ar(456,cy-34,388,cy-34,'#1e63b8',2);L('Vapour out',422,cy-48,11,'#1e63b8','center',1);
var tf=passed&&mode==3;rc(474,84,140,196,tf&&(T*4%1<0.6)?'#fecaca':'#f1f5f9','#475569',12);wave(478,610,222,276,'#93c5fd');L('Protected tank',544,120,12,'#1a2333','center',1);
var st=mode==0?['Normal venting','#1d7a46']:mode==1?['Flame front approaching','#a8620a']:mode==2?['Flame in the element','#a8620a']:mode==4?['Flame passed the element','#b91c1c']:(passed?['Flame reached the tank','#b91c1c']:['Flame quenched','#1d7a46']);
L(st[0],544,300,12,st[1],'center',1);
rc(120,244,330,100,'#ffffff','#cbd5e1',8);L('Zoom on one channel',285,256,11,'#5b6576','center',1);
var gp=clamp(P.gap*28,5,44),yc2=300,mh=P.mesg*14;rc(150,yc2-gp/2-8,180,8,'#64748b');rc(150,yc2+gp/2,180,8,'#64748b');
ln(340,yc2-mh,340,yc2+mh,'#1e63b8',2);ln(335,yc2-mh,345,yc2-mh,'#1e63b8',2);ln(335,yc2+mh,345,yc2+mh,'#1e63b8',2);
var inten,hx;if(qn()){hx=150+180*Math.min(tg,0.45);inten=1-clamp((tg-0.4)/0.25,0,1);}else{hx=150+200*tg;inten=1;}
if(inten>0.02){var x0=Math.max(150,hx-46);rc(x0,yc2-gp/2+1,Math.min(hx,330)-x0,Math.max(2,gp-2),'rgba(234,88,12,'+(0.9*inten)+')');if(qn()&&hx<331){ar(hx-12,yc2,hx-12,yc2-gp/2-6,'rgba(185,28,28,'+inten+')',1.5);ar(hx-12,yc2,hx-12,yc2+gp/2+6,'rgba(185,28,28,'+inten+')',1.5);}}
L('MESG '+m(P.mesg,2)+' mm',352,yc2-10,11,'#1e63b8','left',1);L('gap '+m(P.gap,2)+' mm',352,yc2+10,11,'#1a2333','left',1);L(qn()?'heat lost to the walls':'gap too wide',240,334,11,'#5b6576','center');
mk(1,22,cy-30);mk(2,mode==1||mode==4?fx:150,cy-36);mk(3,342,104);mk(4,262,232);mk(5,600,84);mk(6,130,256);mk(7,370,cy-34);}
"""
