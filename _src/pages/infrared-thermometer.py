PAGE = dict(
    slug="infrared-thermometer", grp="Temperature", name="Infrared Thermometer", kw="How an Infrared Thermometer Works",
    title="How an Infrared Thermometer Works: Animated Diagram, Formula",
    desc="How an infrared thermometer works, animated: radiation from a hot surface, lens, thermopile and spot size. See how a wrong emissivity setting skews the reading.",
    h1="How an Infrared Thermometer Works",
    hero="Change the target temperature, the true emissivity of the surface and the distance. Watch the spot grow with distance and see how far the reading drifts when the instrument stays set to 0.95.",
    quick="An infrared thermometer collects the thermal radiation a surface gives off, focuses it with a lens onto a detector such as a thermopile and converts the signal into temperature. The reading is only right when the emissivity setting matches the surface and the target fills the measurement spot.",
    intro=["Every object above absolute zero gives off infrared radiation, and the amount rises very steeply with temperature. An infrared thermometer, also called a pyrometer, measures that radiation without touching the surface.",
           "A lens gathers the radiation from a circular spot and focuses it onto a detector that warms up and produces a small voltage. The electronics correct this signal for emissivity and for the instrument's own temperature and show the result.",
           "Because it is non contact, it can read moving, very hot or live surfaces safely and within a fraction of a second. The price for that convenience is sensitivity to emissivity, spot size, dust, steam and reflections."],
    sliders=[("t", "Target temperature", 50, 1000, 400, 5, 0, "°C"), ("e", "True surface emissivity", 0.10, 1.00, 0.80, 0.01, 2, ""), ("d", "Distance to target", 100, 2000, 600, 50, 0, "mm")],
    outs=[("q", "Radiated power from the surface (εσT⁴)"), ("rd", "Reading with emissivity set to 0.95"), ("er", "Reading error"), ("sp", "Spot diameter at D:S 12:1")],
    legend=["Hot target surface", "Infrared radiation leaving the surface", "Measurement spot and field of view cone", "Lens that focuses the radiation", "Thermopile detector", "Display with emissivity setting"],
    steps=["The hot surface emits infrared radiation in proportion to its emissivity and the fourth power of its absolute temperature.",
           "The lens collects radiation only from the spot inside the field of view cone; the spot size is set by distance and the D:S ratio.",
           "The radiation is focused onto a thermopile, whose hot junctions warm up and generate a small voltage.",
           "The electronics divide out the emissivity setting, compensate for the instrument's own temperature and linearise the signal.",
           "The display shows the surface temperature, usually updated several times per second."],
    formula=["Radiated power q = ε × σ × T⁴   (σ = 5.67 × 10⁻⁸ W/m²K⁴, T in kelvin)",
             "Reading Tr ≈ T × (ε true ÷ ε set)^0.25   (total radiation approximation, T in kelvin)",
             "Spot diameter = distance ÷ D:S ratio",
             "Example: 400 °C = 673.15 K, ε 0.80 gives q = 0.80 × 5.67 × 10⁻⁸ × 673.15⁴ ≈ 9.31 kW/m²",
             "With ε set to 0.95: Tr = 673.15 × (0.80 ÷ 0.95)^0.25 ≈ 644.8 K = 371.7 °C, an error of −28.3 °C; spot at 600 mm = 600 ÷ 12 = 50 mm"],
    parts=[("Lens or window", "Focuses radiation from the spot onto the detector and limits the spectral band"),
           ("Thermopile detector", "Many tiny thermocouples in series that turn absorbed radiation into a millivolt signal"),
           ("Ambient reference sensor", "Measures the instrument temperature so its own radiation can be compensated"),
           ("Signal electronics", "Apply emissivity correction, linearise the signal and drive the display or 4 to 20 mA output"),
           ("Sighting aid", "Laser dot or optical sight that shows where the spot is aimed")],
    uses=[("Electrical maintenance", "Checks hot terminals, busbars and breakers without opening live parts."),
          ("Kilns and furnaces", "Measures product or refractory surface temperature where contact sensors cannot reach."),
          ("Moving products", "Reads strip, rolls, conveyors and webs that a probe cannot touch."),
          ("Rotating equipment", "Spots hot bearings, couplings and motor frames during routine rounds.")],
    pros=["No contact, so no wear, no contamination and no load on the surface", "Very fast response, often a fraction of a second", "Can measure very high temperatures and moving or live targets safely"],
    cons=["Reading depends strongly on the emissivity setting", "Measures only the surface, not the inside of the material", "Dust, steam, smoke, glass windows and reflections disturb the reading"],
    tips=["Set the emissivity for the actual surface, or stick a piece of high emissivity tape on it and read the tape.",
          "Keep the target at least twice the spot diameter so the whole spot sits on the hot surface.",
          "Shiny metals reflect surrounding radiation; paint a small spot black or use a contact probe to verify.",
          "Do not measure through glass or plastic windows unless the instrument is designed for that window material."],
    faq=[("What is emissivity?", "It is the ratio of the radiation a real surface emits to that of a perfect black body at the same temperature. It ranges from near 0 for polished metal to above 0.9 for paint, rubber and most oxidised surfaces."),
         ("What does D:S 12:1 mean?", "The distance to spot ratio says the spot is one twelfth of the distance. At 600 mm the instrument averages over a spot about 50 mm across."),
         ("Why does a shiny surface read low?", "Polished metal has low emissivity, so it emits little radiation for its temperature. If the instrument is set to a high emissivity it assumes a cooler surface."),
         ("Can an infrared thermometer read gas or liquid temperature?", "Not directly. Gases are mostly transparent to the usual 8 to 14 µm band, and for liquids it reads only the surface, so a contact sensor is better for bulk temperature.")],
    cal=[("temperature/pyrometer-emissivity-calculator", "Pyrometer Emissivity Calculator")],
    glo=[("infrared-thermometer", "Infrared Thermometer"), ("emissivity", "Emissivity")],
    cmp=[("rtd-vs-thermocouple", "RTD vs Thermocouple")],
    tool=[("tools/practice-tests/temperature-measurement-quiz", "Temperature Measurement Quiz")],
    blog=("infrared-thermometer-emissivity-guide", "Infrared thermometer emissivity guide"))

SCENE = r"""
var ph=[],acc=0;
function tk(){return P.t+273.15;}
function qq(){return P.e*5.670374e-8*Math.pow(tk(),4);}
function rdg(){return tk()*Math.pow(P.e/0.95,0.25)-273.15;}
function upd(){o('q',m(qq()/1000,2)+' kW/m²');o('rd',m(rdg(),1)+' °C');o('er',m(rdg()-P.t,1)+' °C');o('sp',m(P.d/12,0)+' mm');}
function step(dt){var rate=6+40*clamp(qq()/150000,0,1);acc+=dt*rate;while(acc>=1){acc-=1;ph.push({u:0,v:Math.random()*2-1,s:Math.random()*6});}
ph.forEach(function(p){p.u+=dt*0.42;});ph=ph.filter(function(p){return p.u<1;});}
function draw(){var f=(P.t-50)/950,hs=P.d/12/2,cy=170,g=0.5+0.5*Math.sin(T*6);
L('Spot drawn to scale on a 200 mm target, radiation slowed down',20,22,11,'#5b6576','left');
var r=Math.round(110+145*f),gg=Math.round(80+130*f*f),b=Math.round(70*(1-f)+40*f*f*f);
rc(40,70,40,200,'rgb('+r+','+gg+','+b+')','#475569',4);
for(var k=0;k<4;k++){var y=78+k*50;C.strokeStyle='rgba(255,255,255,0.35)';C.lineWidth=1.5;C.beginPath();for(var x=44;x<=76;x+=2){var yy=y+20+3*Math.sin(x/4+T*4+k);if(x==44)C.moveTo(x,yy);else C.lineTo(x,yy);}C.stroke();}
L('Hot target',60,288,12,'#1a2333','center',1);
C.fillStyle='rgba(217,98,43,0.12)';C.beginPath();C.moveTo(440,cy-8);C.lineTo(80,cy-hs);C.lineTo(80,cy+hs);C.lineTo(440,cy+8);C.closePath();C.fill();
ln(440,cy-8,80,cy-hs,'#d9622b',1.2,[5,4]);ln(440,cy+8,80,cy+hs,'#d9622b',1.2,[5,4]);
C.strokeStyle='#d9622b';C.lineWidth=2.5;C.beginPath();C.ellipse(81,cy,5,Math.max(hs,2),0,0,Math.PI*2);C.stroke();
ph.forEach(function(p){var x=82+p.u*356,y=cy+p.v*(hs*(1-p.u)+6*p.u);C.strokeStyle='rgba(220,38,38,'+(0.9-0.4*p.u)+')';C.lineWidth=1.6;C.beginPath();for(var j=0;j<=14;j+=2){var yy=y+2.5*Math.sin(j*0.9+p.s+T*10);if(j==0)C.moveTo(x+j,yy);else C.lineTo(x+j,yy);}C.stroke();});
rc(430,130,180,80,'#334155',null,14);rc(540,200,42,96,'#334155',null,10);rc(546,212,10,28,'#1e293b',null,4);
C.fillStyle='#93c5fd';C.beginPath();C.ellipse(440,cy,7,20,0,0,Math.PI*2);C.fill();C.strokeStyle='#1e3a8a';C.lineWidth=2;C.stroke();
ln(448,cy,474,cy,'rgba(253,224,71,0.8)',2,[3,3]);
rc(474,cy-12,18,24,'rgb(245,'+Math.round(158-60*g)+',11)','#78350f',3);for(var i=0;i<3;i++)ln(478+i*5,cy+12,478+i*5,cy+20,'#fde68a',1.5);

rc(516,138,88,46,'#0f172a','#64748b',6);L(m(rdg(),1)+' °C',560,154,13,'#22c55e','center',1);L('ε set 0.95',560,173,11,'#94a3b8','center');
ln(80,326,440,326,'#5b6576',1);ar(260,326,82,326,'#5b6576',1.5);ar(260,326,438,326,'#5b6576',1.5);rc(196,314,128,22,'#ffffff');L('Distance '+m(P.d,0)+' mm',260,325,12,'#1a2333','center',1);
L('Spot ⌀ '+m(P.d/12,0)+' mm',92,306,12,'#d9622b','left',1);
L('True '+m(P.t,0)+' °C, ε '+m(P.e,2),530,250,12,'#1a2333','right',1);L('Error '+m(rdg()-P.t,1)+' °C',530,268,12,Math.abs(rdg()-P.t)>5?'#b91c1c':'#1d7a46','right',1);
mk(1,60,54);mk(2,300,112);mk(3,104,Math.max(84,cy-hs-14));mk(4,426,112);mk(5,484,112);mk(6,624,124);}
"""
