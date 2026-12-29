PAGE = dict(
    slug="adc-converter", grp="Signals", name="Analog to Digital Converter", kw="How an Analog to Digital Converter Works",
    title="How an Analog to Digital Converter Works: Animated ADC Demo",
    desc="How an analog to digital converter works, animated: a SAR ADC holds the input, then tests one bit at a time against a DAC until the digital code is found.",
    h1="How an Analog to Digital Converter Works",
    hero="Choose the resolution in bits and the input voltage. Watch the successive approximation register try each bit from the most significant down, and compare the final code, step size and error in the readouts.",
    quick="An analog to digital converter turns a voltage into a binary number by comparing it with known fractions of a reference voltage. A successive approximation ADC does this one bit at a time, keeping each bit only if the trial voltage does not exceed the input.",
    intro=["Every PLC analog input card, transmitter and data logger has an analog to digital converter between the field signal and the processor. It divides the reference voltage into 2 to the power n equal steps and reports which step the input falls in.",
           "The number of bits sets the step size, called one LSB, and so the finest change the system can see. A 12 bit converter on a 10 V range has steps of about 2.44 mV, while an 8 bit converter on the same range has steps of about 39 mV.",
           "The successive approximation type shown here is common in instrument and PLC cards because it is fast and simple. Sigma delta converters, used where high resolution and noise rejection matter, reach the code by oversampling and digital filtering instead."],
    sliders=[("n", "Resolution", 2, 12, 8, 1, 0, "bits"), ("vin", "Input voltage", 0, 10, 6.4, 0.01, 2, "V")],
    outs=[("lsb", "Step size, 1 LSB (Vref = 10 V)"), ("code", "Output code (decimal and binary)"), ("vq", "Voltage the code represents"), ("err", "Quantization error")],
    legend=["Analog input voltage", "Sample and hold switch and capacitor", "Comparator", "Successive approximation register (SAR)", "DAC that makes the trial voltage", "Output bits, most significant bit first", "Trial voltage closing in on the input"],
    steps=["The sample and hold switch closes briefly, charges the hold capacitor to the input voltage and then opens so the value stays still during conversion.",
           "The SAR sets the most significant bit to 1; the DAC turns this trial code into a voltage equal to half the reference.",
           "The comparator checks the held input against the DAC voltage: if the input is equal or higher the bit stays 1, otherwise it is cleared to 0.",
           "The SAR moves to the next lower bit and repeats the trial, halving the remaining uncertainty each time.",
           "After n trials every bit has been decided and the code is passed to the processor, ready for scaling to engineering units."],
    formula=["1 LSB = Vref ÷ 2ⁿ",
             "Code = integer part of (Vin ÷ LSB), limited to 2ⁿ − 1",
             "Represented voltage = Code × LSB; quantization error = Vin − Code × LSB, between 0 and 1 LSB for this truncating converter",
             "Conversion needs n comparisons, one per bit",
             "Example: 8 bits, Vref 10 V, Vin 6.40 V: LSB = 10 ÷ 256 = 39.06 mV, Code = 163 (1010 0011), represented 6.367 V, error 0.033 V"],
    parts=[("Sample and hold", "Switch and small capacitor that freeze the input during the conversion"),
           ("Comparator", "Decides whether the held input is above or below the trial voltage"),
           ("SAR logic", "Register that sets and keeps or clears one bit per clock, from MSB to LSB"),
           ("DAC", "Turns the trial code into a voltage, usually with a capacitor or resistor network"),
           ("Voltage reference", "Stable voltage that defines full scale; its error appears directly in every reading")],
    uses=[("PLC analog input cards", "Convert 4 to 20 mA or 0 to 10 V signals into counts for the program."),
          ("Smart transmitters", "Digitise the sensor signal before linearisation and HART or fieldbus output."),
          ("Data loggers and recorders", "Store process values as numbers at a fixed sample rate."),
          ("Protection relays and meters", "Sample current and voltage waveforms for RMS and fault calculations.")],
    pros=["Fixed and short conversion time of n comparisons", "Simple structure with low power use", "Good accuracy for the moderate resolutions used in PLC and instrument cards"],
    cons=["Resolution is limited by the DAC and comparator accuracy", "Needs an anti aliasing filter because it samples the input at instants", "Reading is only as good as the reference voltage"],
    tips=["Compare the counts on the card with a calibrator at 0, 50 and 100 % of range before changing any scaling in the program.",
          "Read the card data sheet for its count range; many cards use a scaled range rather than 0 to 2ⁿ − 1.",
          "If the reading jitters by a few counts, check shield grounding and the card filter setting before blaming the transmitter.",
          "Remember that resolution is not accuracy: a 16 bit card can still have an error of several counts from offset and gain drift."],
    faq=[("What does the number of bits mean?", "It is the number of binary digits in the output code. An n bit converter has 2ⁿ codes, so each extra bit halves the step size."),
         ("What is 1 LSB?", "It is the voltage change that moves the code by one count, equal to the reference voltage divided by 2ⁿ. It is the smallest change the converter can show."),
         ("Why is there always some error?", "The input can lie anywhere inside one step, but the code can only name the step. This quantization error is up to 1 LSB for a truncating converter, or half an LSB when the thresholds are shifted by half a step."),
         ("Is a SAR or a sigma delta converter better?", "SAR is faster and suits multiplexed channels and waveforms. Sigma delta gives higher resolution and better noise rejection for slow process signals such as temperature.")],
    cal=[("plc-signal/adc-resolution-calculator", "ADC Resolution Calculator"), ("plc-signal/analog-scaling-calculator", "Analog Scaling Calculator")],
    glo=[("adc-resolution", "ADC Resolution"), ("analog-scaling", "Analog Scaling")],
    cmp=[],
    tool=[("tools/troubleshooting/plc-analog-input-fault-finder", "PLC Analog Input Fault Finder")],
    blog=("adc-working-principle-explained", "ADC working principle explained"))

SCENE = r"""
var VR=10,ph=0,k=-1,code=0,vh=0,hold=0,tr=[],sw=0;
function lsb(){return VR/Math.pow(2,P.n);}
function fin(){return Math.min(Math.floor(P.vin/lsb()+1e-9),Math.pow(2,P.n)-1);}
function bin(c,n){var s='';for(var i=n-1;i>=0;i--){s+=(c>>i)&1;if(i%4==0&&i)s+=' ';}return s;}
function upd(){var c=fin(),l=lsb();o('lsb',l<0.1?m(l*1000,2)+' mV':m(l,3)+' V');o('code',c+'  ('+bin(c,P.n)+')');o('vq',m(c*l,3)+' V');o('err',m(P.vin-c*l,3)+' V ('+m((P.vin-c*l)/l,2)+' LSB)');restart();}
function restart(){ph=0;k=-1;code=0;tr=[];sw=0.4;vh=P.vin;}
function step(dt){if(sw>0){sw-=dt;vh=P.vin;return;}ph+=dt;if(k<P.n-1&&ph>=0.35){ph=0;k++;var b=P.n-1-k,t=code|(1<<b),vt=t*lsb();tr.push(vt);if(vh>=vt-1e-9)code=t;}else if(k>=P.n-1&&ph>=1.6){restart();}}
function draw(){var n=P.n,cur=k>=0?P.n-1-k:-1;
L('Conversion slowed down; reference voltage Vref = 10 V',30,22,11,'#5b6576','left');
rc(20,62,80,50,'#1a2333',null,8);L('Vin',60,78,11,'#cbd5e1','center',1);L(m(P.vin,2)+' V',60,96,13,'#fff','center',1);
C.setLineDash([6,6]);C.lineDashOffset=-T*30;ln(100,87,128,87,'#1e63b8',2.5,[6,6]);C.setLineDash([]);C.lineDashOffset=0;
var cl=sw>0;ci(130,87,3,'#334155');ln(130,87,cl?160:156,cl?87:72,cl?'#22c55e':'#334155',2.5);ci(160,87,3,'#334155');L(cl?'sample':'hold',145,58,11,cl?'#16a34a':'#5b6576','center',1);
ln(160,87,200,87,'#334155',2);ln(178,87,178,104,'#334155',2);ln(168,104,188,104,'#334155',2.5);ln(168,110,188,110,'#334155',2.5);ln(178,110,178,122,'#334155',2);ln(170,122,186,122,'#334155',2);
C.fillStyle='#f8fafc';C.strokeStyle='#475569';C.lineWidth=2;C.beginPath();C.moveTo(206,66);C.lineTo(206,124);C.lineTo(256,95);C.closePath();C.fill();C.stroke();L('+',214,82,12,'#1a2333','center',1);L('−',214,110,12,'#1a2333','center',1);ln(200,87,206,82,'#334155',2);
var vt=tr.length?tr[tr.length-1]:0,ok=tr.length&&vh>=vt-1e-9;ln(256,95,300,95,tr.length?(ok?'#22c55e':'#b02a52'):'#94a3b8',2.5);L(tr.length?(ok?'Vin ≥ trial: keep 1':'Vin < trial: clear to 0'):'',278,130,11,ok?'#16a34a':'#b02a52','left',1);
rc(300,62,120,50,'#ffffff','#475569',8);L('SAR logic',360,78,12,'#1a2333','center',1);L(k>=0?'testing bit '+cur:'waiting',360,96,11,'#d9622b','center',1);
rc(440,62,180,50,'#ffffff','#475569',8);L('DAC',530,76,12,'#1a2333','center',1);L('trial = '+m(vt,3)+' V',530,96,11,'#334155','center');ln(420,87,440,87,'#334155',2);
ln(530,112,530,150,'#7c3aed',2);ln(530,150,196,150,'#7c3aed',2);ln(196,150,196,110,'#7c3aed',2);ar(196,118,205,110,'#7c3aed',2);
var cw=Math.min(26,250/n),bx0=30,by=196;L('Output register (MSB on the left)',bx0,178,11,'#5b6576','left',1);
for(var i=0;i<n;i++){var b=n-1-i,x=bx0+i*cw,dec=k>=0&&b>cur,isc=b==cur,v=(code>>b)&1;rc(x,by,cw-3,24,isc?'#fde68a':(dec?(v?'#bbf7d0':'#f1f5f9'):'#ffffff'),isc?'#d9622b':'#94a3b8',3);L(dec||isc?String(v):'?',x+(cw-3)/2,by+12,11,'#1a2333','center',1);}
L('Code so far: '+code+'   of '+(Math.pow(2,n)-1),bx0,240,12,'#1a2333','left',1);
L('Each trial halves the remaining range',bx0,262,11,'#5b6576','left');
var x0=320,x1=620,y0=186,y1=340;rc(x0,y0,x1-x0,y1-y0,'#f6f8fc','#dde3ee',6);function yv(v){return y1-8-(v/VR)*(y1-y0-16);}
L('Trial voltage per bit',x0+8,y0+12,11,'#5b6576','left',1);ln(x0,yv(vh),x1,yv(vh),'#1e63b8',2,[5,4]);L('Vin',x1-6,yv(vh)-9,11,'#1e63b8','right',1);
var dx=(x1-x0-30)/Math.max(n,1);C.strokeStyle='#d9622b';C.lineWidth=2.5;C.beginPath();for(var j=0;j<tr.length;j++){var xx=x0+20+j*dx,yy=yv(tr[j]);if(j)C.lineTo(xx,yy);else C.moveTo(xx,yy);C.lineTo(xx+dx,yy);}C.stroke();for(var j=0;j<tr.length;j++){ci(x0+20+j*dx,yv(tr[j]),3,vh>=tr[j]-1e-9?'#22c55e':'#b02a52');}
mk(1,60,124);mk(2,145,132);mk(3,246,62);mk(4,400,62);mk(5,604,62);mk(6,bx0+n*cw+12,by+12);mk(7,x0+20,yv(5)+22);}
"""
