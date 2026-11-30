import sys, math; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'

def diode(s, x1, y1, x2, y2, c='#1a2b4a'):
    """diode on segment, anode at (x1,y1), cathode at (x2,y2)"""
    s.ln(x1, y1, x2, y2, c, 2.5)
    L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L; nx, ny = -uy, ux
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2; k = 13
    bx, by = mx - ux * k, my - uy * k; ax, ay = mx + ux * k, my + uy * k
    s.raw(f'<polygon points="{bx+nx*k:.1f},{by+ny*k:.1f} {bx-nx*k:.1f},{by-ny*k:.1f} {ax:.1f},{ay:.1f}" fill="#ffffff" stroke="{c}" stroke-width="2.5"/>')
    s.ln(round(ax + nx * k, 1), round(ay + ny * k, 1), round(ax - nx * k, 1), round(ay - ny * k, 1), c, 3)

def dot(s, x, y, c='#1a2b4a'): s.raw(f'<circle cx="{x}" cy="{y}" r="5" fill="{c}"/>')

def coil(s, x, y0, n, step, right, c='#1a2b4a'):
    d = f'M{x} {y0} ' + ' '.join(f'a{step/2} {step/2} 0 0 {1 if right else 0} 0 {step}' for _ in range(n))
    s.raw(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="2.5"/>')

# ================= 1. Diode rectifier circuits =================
slug = 'diode-rectifier-circuits'
A, A2, L = '#b45309', '#78350f', '#fff7ed'
s = S(590, 'Bridge diode rectifier circuit with transformer, four diodes, filter capacitor and load')
s.head('Bridge Diode Rectifier Circuit', A2)
# AC source
s.raw('<circle cx="70" cy="270" r="28" fill="#ffffff" stroke="#1a2b4a" stroke-width="2.5"/>')
s.raw('<path d="M52 270 q9 -18 18 0 t18 0" fill="none" stroke="#1a2b4a" stroke-width="2.5"/>')
s.pl([(70, 242), (70, 200), (140, 200)], arrow=False); s.pl([(70, 298), (70, 340), (140, 340)], arrow=False)
coil(s, 140, 200, 4, 35, True); coil(s, 204, 200, 4, 35, False)
s.ln(167, 190, 167, 350, '#1a2b4a', 3); s.ln(177, 190, 177, 350, '#1a2b4a', 3)
s.t(70, 385, 'AC supply', 17, GREY); s.t(172, 385, 'Transformer', 17, GREY)
# bridge nodes
Lx, Ly, Tx, Ty, Rx, Ry, Bx, By = 315, 270, 400, 185, 485, 270, 400, 355
s.pl([(204, 200), (250, 200), (250, 270), (Lx, Ly)], arrow=False)
s.pl([(204, 340), (204, 440), (560, 440), (560, 270), (Rx, Ry)], arrow=False)
diode(s, Lx, Ly, Tx, Ty, A); diode(s, Rx, Ry, Tx, Ty, A); diode(s, Bx, By, Rx, Ry, A); diode(s, Bx, By, Lx, Ly, A)
s.t(330, 212, 'D1', 18, A2, 'bold'); s.t(470, 212, 'D2', 18, A2, 'bold'); s.t(472, 340, 'D3', 18, A2, 'bold'); s.t(328, 340, 'D4', 18, A2, 'bold')
# DC output rails
s.pl([(Tx, Ty), (Tx, 120), (660, 120), (660, 205)], arrow=False)
s.pl([(Bx, By), (Bx, 400), (550, 400)], arrow=False)
s.raw('<path d="M550 400 a10 10 0 0 1 20 0" fill="none" stroke="#1a2b4a" stroke-width="2.5"/>')
s.pl([(570, 400), (660, 400), (660, 335)], arrow=False)
# capacitor
s.ln(610, 120, 610, 252); s.ln(610, 266, 610, 400)
s.ln(590, 252, 630, 252, '#1a2b4a', 3.5); s.ln(590, 266, 630, 266, '#1a2b4a', 3.5)
s.t(598, 300, 'C', 18, A2, 'bold', 'end')
# load resistor
s.raw('<polyline points="660,205 660,215 648,225 672,240 648,255 672,270 648,285 672,300 648,315 660,325 660,335" fill="none" stroke="#1a2b4a" stroke-width="2.5"/>')
s.t(688, 276, 'Load', 18, A2, 'bold', 'start')
for p in [(Lx, Ly), (Tx, Ty), (Rx, Ry), (Bx, By), (610, 120), (610, 400)]: dot(s, *p)
s.t(415, 112, '+ DC output', 18, A2, 'bold', 'start')
s.t(676, 406, 'DC return', 18, A2, 'bold', 'start')
s.box(30, 470, 360, 90, ['Positive half cycle', 'D1 and D3 conduct', 'D2 and D4 block'], L, A, size=17)
s.box(410, 470, 360, 90, ['Negative half cycle', 'D2 and D4 conduct', 'current in load keeps direction'], L, A, size=17)
fig(slug, 'diode-rectifier-bridge-circuit-diagram',
    'bridge diode rectifier circuit with transformer, four diodes, filter capacitor and load',
    'Diagram by Instrumentation Blog of a full wave bridge rectifier: D1 and D3 conduct on the positive half cycle, D2 and D4 on the negative half cycle.',
    'Three Diode Rectifier Circuit Types', s.svg())

s = S(570, 'Flowchart of an AC to DC power supply using a bridge rectifier and filter capacitor')
s.head('From Mains AC to Stable DC', A2)
s.box(30, 70, 220, 100, ['Mains AC', '230 V RMS', 'Vpeak 325 V'], L, A, size=17)
s.box(290, 70, 220, 100, ['Transformer', 'steps the', 'voltage down'], L, A, size=17)
s.box(550, 70, 220, 100, ['Bridge rectifier', '4 diodes give', 'pulsating DC, 100 Hz'], A, A2, '#ffffff', size=17)
s.ar(250, 120, 288, 120); s.ar(510, 120, 548, 120); s.ar(660, 170, 660, 228)
s.box(550, 230, 220, 100, ['Filter capacitor', 'charges to Vpeak,', 'fills the gaps'], L, A, size=17)
s.dia(400, 280, 220, 110, ['Ripple low', 'enough?'], '#ffffff', A2, size=17)
s.ar(550, 280, 512, 280)
s.box(30, 230, 220, 100, ['Voltage regulator', 'linear or', 'switching'], L, A, size=17)
s.ar(290, 280, 252, 280); s.t(272, 268, 'Yes', 17, A2, 'bold')
s.ar(400, 335, 400, 388); s.t(420, 368, 'No', 17, A2, 'bold', 'start')
s.box(290, 390, 220, 64, ['Larger capacitance', 'gives lower ripple'], '#ffffff', A, size=17)
s.pl([(510, 422), (660, 422), (660, 332)], A2)
s.ar(140, 330, 140, 388)
s.box(30, 390, 220, 100, ['Stable DC', 'for example the', '24 V DC rail'], A, A2, '#ffffff', size=17)
s.t(400, 530, 'DCS and PLC enclosures use this chain to make their 24 V DC supply', 17, GREY)
fig(slug, 'diode-rectifier-power-supply-flowchart',
    'flowchart of a mains power supply with transformer, bridge rectifier, capacitor and regulator',
    'Diagram by Instrumentation Blog showing how a DC power supply is built: transformer, bridge diode rectifier, smoothing capacitor and voltage regulator giving a stable DC rail.',
    'Rectifier Circuit Applications', s.svg())

s = S(600, 'Half wave, centre tap and bridge diode rectifier comparison with output waveforms')
s.head('Half Wave vs Full Wave Rectifier at a Glance', A2)
cols = [('Half wave', True, ['1 diode', 'Vdc = 0.318 × Vp', 'Ripple 50 Hz', 'Efficiency 40.6%', 'PIV = Vpeak']),
        ('Centre tap', False, ['2 diodes', 'Vdc = 0.636 × Vp', 'Ripple 100 Hz', 'Efficiency 81.2%', 'PIV = 2 × Vpeak']),
        ('Bridge', False, ['4 diodes', '0.636 × Vp minus 2VF', 'Ripple 100 Hz', 'Efficiency 81.2%', 'PIV = Vpeak'])]
for i, (h, half, rows) in enumerate(cols):
    x = 30 + i * 250
    s.raw(f'<rect x="{x}" y="60" width="240" height="440" rx="14" fill="{L}" stroke="{A}" stroke-width="2.5"/>')
    s.raw(f'<rect x="{x}" y="60" width="240" height="50" rx="14" fill="{A}"/>'); s.raw(f'<rect x="{x}" y="96" width="240" height="14" fill="{A}"/>')
    s.t(x + 120, 93, h, 21, '#ffffff', 'bold')
    # waveform
    y0 = 190; s.ln(x + 20, y0, x + 220, y0, '#9ca3af', 1.5)
    pts = []
    for k in range(0, 201):
        ang = k / 200 * 4 * math.pi; v = math.sin(ang)
        v = max(v, 0) if half else abs(v)
        pts.append(f'{x + 20 + k:.1f},{y0 - v * 55:.1f}')
    s.raw(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{A2}" stroke-width="3"/>')
    s.t(x + 120, 222, 'output', 17, GREY)
    for j, r in enumerate(rows):
        yy = 262 + j * 46
        if j: s.ln(x + 20, yy - 30, x + 220, yy - 30, '#fed7aa', 1.5)
        s.t(x + 120, yy, r, 18, '#1a2b4a', 'bold' if j == 1 else 'normal')
s.t(400, 535, 'Example: Vpeak = 100 V gives 31.8 V half wave and 63.6 V full wave', 18, '#1a2b4a', 'bold')
s.t(400, 565, 'Ripple shown for 50 Hz mains. VF is 0.7 V silicon, 0.3 V Schottky', 17, GREY)
fig(slug, 'diode-rectifier-half-wave-vs-full-wave-infographic',
    'diode rectifier comparison of half wave, centre tap and bridge output, ripple and efficiency',
    'Diagram by Instrumentation Blog comparing half wave, centre tap and bridge rectifiers by diodes, average DC output, ripple frequency, efficiency and PIV per diode.',
    'Half Wave vs Full Wave Diode Rectifier: Comparison', s.svg())

# ================= 2. Ripple vs synchronous counters =================
slug = 'counters-explained-ripple-vs-synchronous'
A, A2, L = '#7c3aed', '#4c1d95', '#f5f3ff'

def ff(s, x, y, n, c):
    s.raw(f'<rect x="{x}" y="{y}" width="120" height="90" rx="8" fill="{L}" stroke="{c}" stroke-width="2.5"/>')
    s.t(x + 12, y + 31, 'T', 17, '#1a2b4a', 'bold', 'start'); s.t(x + 108, y + 31, 'Q', 17, '#1a2b4a', 'bold', 'end')
    s.t(x + 64, y + 62, f'FF{n}', 18, c, 'bold')
    s.raw(f'<polyline points="{x},{y+57} {x+12},{y+65} {x},{y+73}" fill="none" stroke="#1a2b4a" stroke-width="2"/>')

s = S(530, 'Three bit ripple counter and synchronous counter wiring compared')
s.head('Ripple vs Synchronous Counter Wiring', A2)
s.t(30, 70, 'Ripple: each Q output clocks the next flip flop', 18, A2, 'bold', 'start')
xs = [150, 380, 610]
for i, x in enumerate(xs):
    ff(s, x, 90, i, A)
    s.ln(x - 15, 115, x, 115); s.t(x - 20, 121, '1', 17, '#1a2b4a', 'bold', 'end')
s.ar(40, 155, 148, 155); s.t(40, 145, 'CLK', 17, A2, 'bold', 'start')
for i in range(2):
    x = xs[i] + 120
    s.pl([(x, 115), (x + 50, 115), (x + 50, 155), (xs[i + 1] - 2, 155)])
    s.t(x + 25, 108, f'Q{i}', 17, A2, 'bold')
s.ar(730, 115, 785, 115); s.t(757, 108, 'Q2', 17, A2, 'bold')
s.t(400, 215, 'Each stage waits for the one before it: delay = n × tpd', 17, GREY)
s.t(30, 262, 'Synchronous: one clock line reaches every flip flop', 18, A2, 'bold', 'start')
for i, x in enumerate(xs): ff(s, x, 300, i, A2)
s.ln(135, 325, 150, 325); s.t(130, 331, '1', 17, '#1a2b4a', 'bold', 'end')
s.ar(270, 325, 378, 325); s.t(295, 318, 'Q0', 17, A2, 'bold')
s.pl([(320, 325), (320, 285), (522, 285), (522, 313), (537, 313)], arrow=False)
s.pl([(500, 325), (510, 325), (510, 338), (537, 338)], arrow=False)
s.raw(f'<path d="M537 302 L560 302 A23 23 0 0 1 560 348 L537 348 Z" fill="#ffffff" stroke="{A2}" stroke-width="2.5"/>')
s.t(556, 332, '&', 17, A2, 'bold')
s.ar(583, 325, 608, 325)
s.ar(730, 325, 785, 325); s.t(757, 318, 'Q2', 17, A2, 'bold')
dot(s, 320, 325, A2)
s.ln(40, 440, 595, 440, A2, 3); s.t(40, 430, 'CLK', 17, A2, 'bold', 'start')
for x in xs:
    s.pl([(x - 15, 440), (x - 15, 365), (x - 2, 365)]); dot(s, x - 15, 440, A2)
s.t(400, 485, 'All flip flops switch on the same edge: delay = tpd', 17, GREY)
s.t(400, 512, 'AND logic lets FF2 toggle only when Q0 and Q1 are both high', 17, GREY)
fig(slug, 'ripple-vs-synchronous-counter-circuit-diagram',
    'ripple vs synchronous counter wiring with chained clocks and a common clock line',
    'Diagram by Instrumentation Blog comparing a 3 bit ripple counter, where each Q clocks the next stage, with a synchronous counter sharing one clock and AND logic.',
    'Ripple vs Synchronous Counters: Core Definitions', s.svg())

s = S(600, 'Flowchart for choosing a ripple or synchronous counter')
s.head('Ripple or Synchronous Counter?', A2)
s.box(130, 60, 300, 64, ['n bit counter', 'flip flop delay tpd'], L, A, size=18)
s.ar(280, 124, 280, 163)
s.dia(280, 220, 300, 110, ['Clock period', 'longer than n × tpd?'], '#ffffff', A2, size=17)
s.ar(430, 220, 538, 220); s.t(484, 208, 'No', 17, A2, 'bold')
s.box(540, 170, 230, 100, ['Synchronous', 'common clock,', 'delay stays tpd'], A, A2, '#ffffff', size=17)
s.ar(280, 275, 280, 313); s.t(296, 300, 'Yes', 17, A2, 'bold', 'start')
s.dia(280, 370, 300, 110, ['Decoder reads', 'the outputs?'], '#ffffff', A2, size=17)
s.pl([(430, 370), (655, 370), (655, 272)], A2); s.t(484, 358, 'Yes', 17, A2, 'bold')
s.ar(280, 425, 280, 463); s.t(296, 450, 'No', 17, A2, 'bold', 'start')
s.box(110, 465, 340, 90, ['Ripple counter', 'cheaper, fewer gates,', 'fine for frequency division'], L, A, size=17)
s.box(480, 420, 290, 140, ['Worked example', 'tpd = 10 ns, n = 6', 'Ripple: 6 × 10 = 60 ns', 'Synchronous: 10 ns'], '#ffffff', A, size=17)
s.t(400, 588, 'Ripple glitches can be misread by a fast downstream decoder', 17, GREY)
fig(slug, 'ripple-vs-synchronous-counter-selection-flowchart',
    'flowchart for choosing a ripple or synchronous counter from clock period and glitches',
    'Diagram by Instrumentation Blog showing when a ripple counter is enough and when a synchronous counter is needed, with the 6 bit, 10 ns worked example.',
    'Advantages and Limitations of Each Counter Type', s.svg())

s = S(560, 'Propagation delay of ripple counters by bit width compared with a synchronous counter')
s.head('Worst Case Delay at 10 ns per Flip Flop', A2)
rows = [('Ripple, 2 bit', 20, A), ('Ripple, 4 bit', 40, A), ('Ripple, 6 bit', 60, A), ('Ripple, 8 bit', 80, A), ('Synchronous, any width', 10, '#059669')]
x0, k = 260, 5.7
for v in (0, 20, 40, 60, 80):
    s.ln(x0 + v * k, 70, x0 + v * k, 420, '#e5e7eb', 1.5); s.t(x0 + v * k, 440, f'{v} ns', 17, GREY)
for i, (lab, v, c) in enumerate(rows):
    y = 85 + i * 66
    s.t(250, y + 27, lab, 18, '#1a2b4a', 'bold', 'end')
    s.raw(f'<rect x="{x0}" y="{y}" width="{v*k}" height="40" rx="6" fill="{c}"/>')
    s.t(x0 + v * k + 10, y + 27, f'{v} ns', 18, c, 'bold', 'start')
s.box(60, 470, 320, 70, ['Ripple', 'Td = n × tpd'], L, A, size=18)
s.box(420, 470, 320, 70, ['Synchronous', 'Td = tpd, constant'], '#ecfdf5', '#059669', size=18)
fig(slug, 'ripple-vs-synchronous-propagation-delay-chart',
    'propagation delay chart for 2, 4, 6 and 8 bit ripple counters vs synchronous counter',
    'Diagram by Instrumentation Blog plotting worst case delay at 10 ns per flip flop: 20, 40, 60 and 80 ns for ripple counters and 10 ns synchronous.',
    'Propagation Delay Compared', s.svg())

# ================= 3. Loop diagram =================
slug = 'instrument-loop-diagram-isa-5-4'
A, A2, L = '#0f766e', '#134e4a', '#f0fdfa'
s = S(490, 'Loop diagram signal path from field device through junction box and marshalling to the DCS')
s.head('Loop Diagram Signal Path: Field to DCS', A2)
s.raw(f'<rect x="12" y="62" width="306" height="210" rx="12" fill="#fefce8" stroke="#ca8a04" stroke-width="2" stroke-dasharray="7 5"/>')
s.raw(f'<rect x="326" y="62" width="462" height="210" rx="12" fill="{L}" stroke="{A}" stroke-width="2" stroke-dasharray="7 5"/>')
s.t(165, 88, 'FIELD (left)', 18, '#854d0e', 'bold'); s.t(557, 88, 'CONTROL BUILDING (right)', 18, A2, 'bold')
bx = [25, 182.5, 340, 497.5, 655]
labs = [['Field', 'device', 'transmitter'], ['Junction', 'box', 'JB strip'], ['Marshalling', 'cabinet', 'cross wired'],
        ['System', 'cabinet', 'I/O card'], ['Operator', 'station', 'HMI screen']]
for i, (x, lb) in enumerate(zip(bx, labs)):
    s.box(x, 115, 120, 120, lb, A if i in (0, 4) else '#ffffff', A2, '#ffffff' if i in (0, 4) else '#1a2b4a', size=17)
cab = ['single pair', 'multipair', 'cross wiring', 'system cable']
for i in range(4):
    x1 = bx[i] + 120; x2 = bx[i + 1]; cx = (x1 + x2) / 2
    s.ar(x1, 175, x2 - 1, 175, A2, 3)
    s.ln(cx, 182, cx, 292, '#9ca3af', 1.5, '4 4'); s.t(cx, 312, cab[i], 17, A2, 'bold')
s.raw(f'<line x1="340" y1="340" x2="340" y2="368" stroke="#1a2b4a" stroke-width="2.5"/>')
for j, w in enumerate((36, 24, 12)): s.ln(340 - w / 2, 368 + j * 8, 340 + w / 2, 368 + j * 8, '#1a2b4a', 2.5)
s.t(375, 362, 'Screen earthed at one end only,', 17, '#1a2b4a', 'normal', 'start'); s.t(375, 386, 'usually in the control room', 17, '#1a2b4a', 'normal', 'start')
s.t(400, 425, 'The sheet records cable, core colour, terminal, rack, slot and channel', 17, GREY)
s.t(400, 455, 'Reading left to right follows the signal from the process to the operator', 17, GREY)
fig(slug, 'loop-diagram-signal-path-field-to-dcs-diagram',
    'loop diagram signal path from field device, junction box and marshalling cabinet to DCS',
    'Diagram by Instrumentation Blog tracing one loop from the field device through the junction box, multipair cable, marshalling and system cabinet to the operator station.',
    'Tracing the Signal From Field to DCS', s.svg())

s = S(590, 'Loop checking flowchart using the loop diagram as the test sheet')
s.head('Loop Check With the Loop Diagram', A2)
s.box(90, 60, 420, 58, ['Match tags', 'drawing, field label and DCS database'], L, A, size=17)
s.ar(300, 118, 300, 138)
s.box(90, 140, 420, 58, ['Before power up', 'continuity, insulation, polarity, screen'], L, A, size=17)
s.ar(300, 198, 300, 218)
s.box(90, 220, 420, 58, ['Inject 0, 50 and 100 percent', 'and read the value on the HMI'], A, A2, '#ffffff', size=17)
s.ar(300, 278, 300, 293)
s.dia(300, 345, 260, 100, ['Reading', 'correct?'], '#ffffff', A2, size=18)
s.ar(430, 345, 568, 345); s.t(500, 333, 'No', 17, A2, 'bold')
s.box(570, 305, 200, 80, ['Fix wiring fault', 'mark it in red', 'on the loop sheet'], '#fef2f2', '#b91c1c', size=17)
s.pl([(670, 305), (670, 249), (512, 249)], '#b91c1c')
s.ar(300, 395, 300, 423); s.t(316, 415, 'Yes', 17, A2, 'bold', 'start')
s.box(90, 425, 420, 58, ['Check alarms and trips', 'then valve stroke and fail position'], L, A, size=17)
s.ar(300, 483, 300, 503)
s.box(90, 505, 420, 58, ['Sign off', 'red lines go to document control'], A, A2, '#ffffff', size=17)
s.t(640, 470, 'Red lines become', 17, GREY); s.t(640, 494, 'the as built', 17, GREY); s.t(640, 518, 'revision', 17, GREY)
fig(slug, 'loop-diagram-loop-checking-flowchart',
    'loop checking flowchart using the loop diagram for tags, polarity, signal injection and red lines',
    'Diagram by Instrumentation Blog of a loop check using the loop diagram as the test sheet: tag match, wiring checks, 0, 50 and 100 percent injection and sign off.',
    'Using the Loop Diagram During Loop Checking', s.svg())

s = S(530, 'Two wire loop voltage budget for two worked examples')
s.head('Loop Voltage Budget: Two Worked Examples', A2)
s.t(400, 70, 'Cable R = 2 × length ÷ 1000 × Ω per km', 18, '#1a2b4a', 'bold')
s.t(400, 94, 'V at transmitter = supply minus I × total loop R', 18, '#1a2b4a', 'bold')
x0, k = 150, 25
def bar(y, segs):
    x = x0
    for w, c, lab, tc in segs:
        s.raw(f'<rect x="{x:.1f}" y="{y}" width="{w*k:.1f}" height="50" fill="{c}" stroke="#ffffff" stroke-width="1.5"/>')
        if lab: s.t(x + (10 if lab.startswith('Transmitter') else w * k / 2), y + 32, lab, 17, tc, 'bold', 'start' if lab.startswith('Transmitter') else 'middle')
        x += w * k
    s.t(x0 - 10, y + 32, '0 V', 17, GREY, 'bold', 'end'); s.t(x0 + 24 * k + 6, y + 32, '24 V', 17, GREY, 'bold', 'start')
s.t(30, 160, 'Example 1: 800 m at 18 Ω per km, 250 Ω receiver, no barrier', 17, A2, 'bold', 'start')
bar(172, [(18.42, A, 'Transmitter 18.42 V', '#ffffff'), (5.0, '#f59e0b', 'Receiver 5 V', '#1a2b4a'), (0.58, '#6b7280', '', '')])
s.t(512, 246, 'Margin 7.92 V', 17, A2, 'bold'); s.t(790, 246, 'Cable 0.58 V', 17, GREY, 'normal', 'end')
s.t(30, 300, 'Example 2: 1500 m at 24.5 Ω per km plus 280 Ω barrier', 17, A2, 'bold', 'start')
bar(312, [(11.93, '#b91c1c', 'Transmitter 11.93 V', '#ffffff'), (5.0, '#f59e0b', 'Receiver 5 V', '#1a2b4a'), (1.47, '#6b7280', '', ''), (5.6, '#a78bfa', 'Barrier 5.6 V', '#1a2b4a')])
s.t(404, 390, 'Margin only 1.43 V', 17, '#b91c1c', 'bold', 'end'); s.t(592, 386, 'Cable 1.47 V', 17, GREY)
xm = x0 + 10.5 * k
s.ln(xm, 164, xm, 230, '#1a2b4a', 3, '6 4'); s.ln(xm, 304, xm, 370, '#1a2b4a', 3, '6 4')
s.box(60, 405, 680, 108, ['Dashed line: 10.5 V transmitter minimum', 'Example 1: 278.8 Ω, 5.58 V drop at 20 mA, loop OK', 'Example 2: 603.5 Ω, 12.07 V drop at 20 mA', 'At 22 mA only 10.72 V is left: use a larger cable'], '#ffffff', A, size=17)
fig(slug, 'loop-diagram-voltage-budget-infographic',
    'voltage budget bars showing receiver, cable and barrier drops in two 4 to 20 mA loops',
    'Diagram by Instrumentation Blog splitting a 24 V supply into transmitter voltage, receiver, cable and barrier drops for the 800 m and 1500 m loop diagram examples.',
    'Loop Voltage Budget Formula', s.svg())

# ================= 4. Bernoulli's equation =================
slug = 'bernoullis-equation-formula'
A, A2, L = '#0369a1', '#0c4a6e', '#e0f2fe'
s = S(580, 'Pipe restriction showing Bernoulli pressure drop between point 1 and point 2')
s.head("Bernoulli's Equation in a Pipe Restriction", A2)
yo = 40
top = [(40, 150), (250, 150), (370, 210), (470, 210), (600, 150), (760, 150)]
bot = [(x, 540 - y) for x, y in top]
poly = top + bot[::-1]
s.raw(f'<polygon points="{" ".join(f"{x},{y+yo}" for x, y in poly)}" fill="{L}" stroke="none"/>')
s.pl([(x, y + yo) for x, y in top], '#1a2b4a', 3.5, arrow=False); s.pl([(x, y + yo) for x, y in bot], '#1a2b4a', 3.5, arrow=False)
# piezometer tubes
for x, yb, lev in [(150, 150, 82), (420, 210, 160)]:
    s.raw(f'<rect x="{x-9}" y="{lev+yo}" width="18" height="{yb-lev}" fill="{A}" opacity="0.55"/>')
    s.ln(x - 10, 60 + yo, x - 10, yb + yo, '#1a2b4a', 2.5); s.ln(x + 10, 60 + yo, x + 10, yb + yo, '#1a2b4a', 2.5)
s.ln(165, 82 + yo, 470, 82 + yo, '#9ca3af', 1.5, '5 4'); s.ln(435, 160 + yo, 470, 160 + yo, '#9ca3af', 1.5, '5 4')
s.ar(470, 85 + yo, 470, 157 + yo, '#b91c1c'); s.ar(470, 157 + yo, 470, 85 + yo, '#b91c1c')
s.t(482, 160, 'P1 minus P2', 17, '#b91c1c', 'bold', 'start')
s.ln(40, 270 + yo, 760, 270 + yo, A2, 2, '8 6')
for x in (90, 300, 540, 700): s.ar(x, 270 + yo, x + 40, 270 + yo, A2, 3)
for x, n in [(150, '1'), (420, '2')]:
    s.raw(f'<circle cx="{x}" cy="{270+yo}" r="17" fill="{A2}"/>'); s.t(x, 276 + yo, n, 18, '#ffffff', 'bold')
s.t(640, 120, 'Continuity:', 17, A2, 'bold'); s.t(640, 143, 'A1 v1 = A2 v2', 17, A2, 'bold'); s.t(650, 298, 'streamline', 17, A2, 'bold')
s.t(150, 455, 'v1 = 2 m/s, area A1', 17, '#1a2b4a', 'bold'); s.t(150, 478, 'higher pressure P1', 17, GREY)
s.t(420, 455, 'v2 = 4 m/s, A2 = A1 ÷ 2', 17, '#1a2b4a', 'bold'); s.t(420, 478, 'lower pressure P2', 17, GREY)
s.box(40, 495, 720, 70, ['Same height, so h1 = h2 and water ρ = 1000 kg/m³', 'P1 minus P2 = ½ × 1000 × (4² minus 2²) = 6000 Pa'], '#ffffff', A, size=18)
fig(slug, 'bernoullis-equation-venturi-pressure-drop-diagram',
    "Bernoulli's equation pressure drop in a pipe restriction from 2 m/s to 4 m/s",
    'Diagram by Instrumentation Blog of water speeding up from 2 to 4 m/s in a restriction, where pressure falls by 6000 Pa as a venturi meter measures.',
    'Let us take an Example – Hosepipes and Venturi Meters', s.svg())

s = S(540, "Three forms of Bernoulli's equation: energy, pressure and head")
s.head("3 Forms of Bernoulli's Equation", A2)
cards = [('Energy form', 'P/ρ + v²/2 + gh', 'per kg of fluid', 'unit: J/kg'),
         ('Pressure form', 'P + ½ρv² + ρgh', 'static + dynamic + hydrostatic', 'unit: Pa'),
         ('Head form', 'P/ρg + v²/2g + h', 'pressure + velocity + elevation head', 'unit: m')]
for i, (h, f, d, u) in enumerate(cards):
    y = 62 + i * 112
    s.raw(f'<rect x="30" y="{y}" width="740" height="96" rx="14" fill="{L if i != 1 else A}" stroke="{A}" stroke-width="2.5"/>')
    tc = '#ffffff' if i == 1 else A2
    s.t(55, y + 38, h, 21, tc, 'bold', 'start'); s.t(55, y + 74, u, 18, tc, 'normal', 'start')
    s.t(520, y + 42, f + ' = constant', 22, tc, 'bold'); s.t(520, y + 76, d, 17, tc)
s.t(400, 430, 'Assumptions behind all three forms', 19, A2, 'bold')
for j, a in enumerate(['incompressible', 'steady flow', 'no friction loss', 'one streamline']):
    x = 30 + j * 187
    s.box(x, 450, 175, 52, [a], '#ffffff', A, size=17)
fig(slug, 'bernoullis-equation-three-forms-infographic',
    'energy, pressure and head forms of the Bernoulli equation with units and assumptions',
    'Diagram by Instrumentation Blog listing the energy, pressure and head forms of Bernoulli equation with their units and the four assumptions behind them.',
    'Different forms of Bernoulli’s equation formula', s.svg())

# ================= 5. Analog vs digital instrumentation =================
slug = 'analog-vs-digital-instrumentation-system'
A, A2, L = '#be185d', '#831843', '#fdf2f8'
s = S(470, 'Block diagrams of analog and digital instrumentation systems')
s.head('Analog vs Digital Instrumentation System Blocks', A2)
s.t(30, 72, 'Analog: continuous signal to a pointer', 18, A2, 'bold', 'start')
X = [30, 182, 334, 486, 638]
s.box(X[0], 90, 130, 90, ['Transducer', 'senses the', 'quantity'], L, A, size=17)
s.box(X[1], 90, 130, 90, ['Signal', 'conditioning', 'amplifies'], L, A, size=17)
s.box(X[4], 90, 130, 90, ['Pointer', 'and scale', 'or recorder'], A, A2, '#ffffff', size=17)
s.ar(X[0] + 130, 135, X[1] - 2, 135); s.ar(X[1] + 130, 135, X[4] - 2, 135)
pts = ' '.join(f'{360 + k:.0f},{118 - 14 * math.sin(k / 240 * 4 * math.pi):.1f}' for k in range(0, 241, 4))
s.raw(f'<polyline points="{pts}" fill="none" stroke="{A}" stroke-width="2.5"/>')
s.t(480, 165, 'continuous', 17, GREY)
s.t(30, 240, 'Digital: A/D converter gives a discrete numeric value', 18, A2, 'bold', 'start')
dl = [['Transducer', 'senses the', 'quantity'], ['Signal', 'conditioning', 'amplify'], ['Multiplexer', 'one input', 'at a time'],
      ['A/D', 'converter', 'to binary'], ['Display or', 'PLC, SCADA', 'shows value']]
for i, (x, lb) in enumerate(zip(X, dl)):
    s.box(x, 258, 130, 90, lb, A if i == 4 else L, A2 if i == 4 else A, '#ffffff' if i == 4 else '#1a2b4a', size=17)
    if i < 4: s.ar(x + 130, 303, X[i + 1] - 2, 303)
for k in range(8):
    x = 360 + k * 30; v = 0.5 + 0.45 * math.sin(k / 8 * 2 * math.pi)
    s.ln(x, 420, x, round(420 - v * 40, 1), A2, 2.5); s.raw(f'<circle cx="{x}" cy="{420 - v * 40:.1f}" r="4" fill="{A2}"/>')
s.ln(350, 420, 600, 420, '#9ca3af', 1.5)
s.t(30, 400, 'Discrete samples', 17, GREY, 'bold', 'start'); s.t(30, 424, 'after the A/D', 17, GREY, 'normal', 'start')
s.t(620, 412, 'sent to a PLC,', 17, GREY, 'normal', 'start'); s.t(620, 436, 'DCS or SCADA', 17, GREY, 'normal', 'start')
fig(slug, 'analog-vs-digital-instrumentation-system-block-diagram',
    'analog vs digital instrumentation system block diagram with transducer, A/D converter and display',
    'Diagram by Instrumentation Blog comparing an analog system, transducer to pointer and scale, with a digital system using a multiplexer and A/D converter.',
    'What is a Digital Instrumentation System?', s.svg())

s = S(610, 'Flowchart for choosing an analog or digital instrumentation system')
s.head('Analog or Digital: Which Fits the Job?', A2)
s.box(110, 60, 300, 58, ['Choose a measurement system'], L, A, size=18)
s.ar(260, 118, 260, 138)
s.dia(260, 200, 340, 120, ['Need storage,', 'automation or', 'remote monitoring?'], '#ffffff', A2, size=17)
s.ar(430, 200, 518, 200); s.t(474, 188, 'Yes', 17, A2, 'bold')
s.box(520, 150, 250, 100, ['Digital system', 'high accuracy,', 'PLC, DCS, SCADA'], A, A2, '#ffffff', size=17)
s.ar(260, 260, 260, 298); s.t(276, 285, 'No', 17, A2, 'bold', 'start')
s.dia(260, 360, 340, 120, ['Simple local', 'indication at', 'low cost?'], '#ffffff', A2, size=17)
s.pl([(430, 360), (645, 360), (645, 252)], A2); s.t(474, 348, 'No', 17, A2, 'bold')
s.ar(260, 420, 260, 463); s.t(276, 448, 'Yes', 17, A2, 'bold', 'start')
s.box(110, 465, 300, 80, ['Analog instrument', 'simple, fast, no A/D delay'], L, A, size=17)
s.box(470, 440, 300, 105, ['Both together', 'digital for control,', 'analog gauge as backup', 'local indicator'], '#ffffff', A, size=17)
s.t(400, 585, 'Choice depends on application, budget, accuracy and automation need', 17, GREY)
fig(slug, 'analog-vs-digital-instrumentation-system-selection-flowchart',
    'flowchart for choosing an analog or digital instrumentation system by data and cost needs',
    'Diagram by Instrumentation Blog showing when a digital system fits, when a simple analog gauge is enough, and why plants keep analog gauges as backup indicators.',
    'Which is Better: Analog or Digital Instrumentation System?', s.svg())

s = S(590, 'Analog vs digital instrumentation system feature comparison')
s.head('Analog vs Digital: 8 Key Differences', A2)
s.raw(f'<rect x="290" y="56" width="240" height="90" rx="12" fill="{L}" stroke="{A}" stroke-width="2"/>')
s.raw(f'<rect x="540" y="56" width="230" height="90" rx="12" fill="{A}"/>')
s.raw(f'<path d="M318 120 A30 30 0 0 1 378 120" fill="none" stroke="{A2}" stroke-width="3"/>')
s.ln(348, 120, 366, 98, '#b91c1c', 3); s.raw(f'<circle cx="348" cy="120" r="4" fill="{A2}"/>')
s.t(455, 110, 'Analog', 22, A2, 'bold')
s.raw('<rect x="560" y="80" width="80" height="44" rx="6" fill="#1f2937"/>'); s.t(600, 110, '23.7', 22, '#34d399', 'bold')
s.t(700, 110, 'Digital', 22, '#ffffff', 'bold')
s.t(40, 110, 'Feature', 22, A2, 'bold', 'start')
rows = [('Signal type', 'Continuous', 'Discrete'), ('Output display', 'Pointer and scale', 'Numeric display'),
        ('Accuracy', 'Moderate', 'High'), ('Noise immunity', 'Low', 'High'), ('Data logging', 'Manual', 'Automatic'),
        ('PLC, SCADA link', 'Limited', 'Fully compatible'), ('Maintenance', 'High', 'Low'), ('Size', 'Bulky', 'Compact')]
for i, (f, a, d) in enumerate(rows):
    y = 156 + i * 46
    s.raw(f'<rect x="30" y="{y}" width="740" height="42" rx="6" fill="{L if i % 2 == 0 else "#ffffff"}" stroke="#fbcfe8" stroke-width="1.5"/>')
    s.t(40, y + 28, f, 18, '#1a2b4a', 'bold', 'start'); s.t(410, y + 28, a, 18, '#1a2b4a'); s.t(655, y + 28, d, 18, A2, 'bold')
s.t(400, 556, 'Analog: simple, low cost, instant response. Digital: accurate, logged, networked.', 17, GREY)
fig(slug, 'analog-vs-digital-instrumentation-system-comparison-infographic',
    'comparison chart of analog and digital instruments for accuracy, noise immunity, logging and size',
    'Diagram by Instrumentation Blog comparing analog and digital instrumentation systems on signal type, display, accuracy, noise immunity, logging, integration, maintenance and size.',
    'Analog Vs Digital Instrumentation Systems', s.svg())

if __name__ == '__main__': main()
