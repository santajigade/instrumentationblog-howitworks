import sys, math; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'
RED = '#dc2626'
GREEN = '#15803d'
AMBER = '#d97706'

def dot(s, x, y, c='#1a2b4a', r=5): s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def rect(s, x, y, w, h, fill='#ffffff', stroke='#1a2b4a', sw=2.5, rx=0, extra=''):
    s.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{extra}/>')
def circ(s, x, y, r, fill='#ffffff', stroke='#1a2b4a', sw=2.5):
    s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def path(s, d, stroke='#1a2b4a', sw=2.5, fill='none', extra=''):
    s.raw(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{extra}/>')

# ================= 1. 4 to 20 mA signal conversion =================
slug = '4-to-20-ma-signal-conversion'
A, A2, L = '#0369a1', '#0c4a6e', '#e0f2fe'

s = S(470, 'Three aligned scales showing 10.4 mA equals 40 percent equals 4.0 bar on a 0 to 10 bar transmitter')
s.head('One Signal, Three Scales: 10.4 mA = 40 % = 4.0 bar', A2)
x0, wd = 120, 580
s.ln(x0 + wd * 0.4, 112, x0 + wd * 0.4, 346, RED, 2.5, '6 5')
rows = [(120, 'Loop signal, mA', ['4', '8', '12', '16', '20'], '10.4'),
        (225, 'Percent of range', ['0', '25', '50', '75', '100'], '40'),
        (330, 'Pressure, bar (0 to 10)', ['0', '2.5', '5', '7.5', '10'], '4.0')]
for y, title, ticks, mv in rows:
    s.t(x0, y - 22, title, 18, A2, 'bold', 'start')
    rect(s, x0, y, wd, 16, L, A2, 2, 4)
    for i, tk in enumerate(ticks):
        xx = x0 + wd * i / 4
        s.ln(xx, y - 6, xx, y + 22, A2, 2)
        s.t(xx, y + 44, tk, 18, A2)
    rect(s, x0 + wd * 0.4 - 24, y + 28, 48, 22, '#ffffff', 'none', 0)
    s.t(x0 + wd * 0.4, y + 44, mv, 18, RED, 'bold')
    dot(s, x0 + wd * 0.4, y + 8, RED, 7)
s.box(60, 395, 680, 60, ['Value = LRV + (mA − 4) ÷ 16 × Span = 0 + 6.4 ÷ 16 × 10 = 4.0 bar'], L, A, size=18, bold_first=False)
fig(slug, '4-to-20-ma-signal-conversion-three-scales-diagram',
    '4 to 20 mA signal conversion scales for mA, percent and pressure in bar',
    'Diagram by Instrumentation Blog aligning the mA, percent and bar scales of a 0 to 10 bar transmitter, where 10.4 mA reads 40 percent and 4.0 bar.',
    'Converting mA to Engineering Units: Worked Examples', s.svg())

s = S(520, 'Flowchart converting 15.2 mA to 70 percent and 140 degrees C on a 0 to 200 degree C transmitter')
s.head('mA to Percent to Engineering Units', A2)
s.t(220, 76, 'Step', 18, A2, 'bold'); s.t(610, 76, 'Example: 0 to 200 °C', 18, A2, 'bold')
steps = [('Read the loop current', '15.2 mA'),
         ('Subtract live zero 4 mA', '15.2 − 4 = 11.2 mA'),
         ('Divide by span 16 mA', '11.2 ÷ 16 = 0.700'),
         ('Multiply by 100', '0.700 × 100 = 70 %'),
         ('Value = LRV + fraction × Span', '0 + 0.70 × 200 = 140 °C')]
for i, (a, b) in enumerate(steps):
    y = 92 + i * 84
    s.box(40, y, 360, 58, [a], L if i < 4 else '#bae6fd', A, size=18, bold_first=(i == 4))
    s.box(460, y, 300, 58, [b], '#ffffff', A2, size=18, bold_first=False)
    s.ar(400, y + 29, 456, y + 29, A, 2, '5 4')
    if i < 4: s.ar(220, y + 58, 220, y + 82, A2)
fig(slug, '4-to-20-ma-signal-conversion-steps-flowchart',
    'flowchart converting 15.2 mA to percent and temperature step by step',
    'Diagram by Instrumentation Blog of the mA to percent to engineering unit steps: 15.2 mA minus 4 is 11.2, divided by 16 is 70 percent, which is 140 °C.',
    'The Formula: Where It Comes From', s.svg())

s = S(560, 'NAMUR NE43 signal zones from 0 mA broken wire to 21 mA upper fault limit with percent equivalents')
s.head('NAMUR NE43 Signal Zones of a 4 to 20 mA Loop', A2)
zones = [('21.0 mA', '106.25 %', 'Upper fault limit, above = fault', '#fecaca', RED, 54),
         ('20.5 mA', '103.13 %', 'High saturation, above URV', '#fef3c7', AMBER, 54),
         ('4 to 20 mA', '0 to 100 %', 'Live measuring range', '#bbf7d0', GREEN, 120),
         ('3.8 mA', '−1.25 %', 'Low saturation, below LRV', '#fef3c7', AMBER, 54),
         ('3.6 mA', '−2.5 %', 'Lower fault limit, below = fault', '#fecaca', RED, 54),
         ('0 mA', '−25 %', 'Broken wire or no loop power', '#fca5a5', '#991b1b', 54)]
s.t(150, 80, 'Signal', 18, A2, 'bold'); s.t(300, 80, 'Percent', 18, A2, 'bold'); s.t(410, 80, 'Meaning', 18, A2, 'bold', 'start')
y = 96
for ma, pc, mean, fill, col, h in zones:
    rect(s, 60, y, 700, h, fill, col, 1.5)
    s.t(150, y + h / 2 + 6, ma, 18, A2, 'bold')
    s.t(300, y + h / 2 + 6, pc, 18, A2)
    s.t(410, y + h / 2 + 6, mean, 18, A2, 'normal', 'start')
    y += h + 6
s.t(400, y + 24, 'Rows are not to scale; 1 % of range = 0.16 mA', 17, GREY)
fig(slug, '4-to-20-ma-signal-conversion-namur-ne43-infographic',
    'NAMUR NE43 fault zones of a 4 to 20 mA signal with percent values',
    'Diagram by Instrumentation Blog listing the NAMUR NE43 zones: 0 mA broken wire, 3.6 and 21 mA fault limits, 3.8 and 20.5 mA saturation, 4 to 20 mA live range.',
    'Out-of-Range Signal Values: NAMUR NE43 Fault Zones', s.svg())

# ================= 2. AMF panel =================
slug = 'amf-panel-working-dg-auto-start'
A, A2, L = '#b45309', '#78350f', '#fef3c7'

s = S(500, 'Single line diagram of an AMF panel with mains and DG breakers, interlock, load bus and controller')
s.head('AMF Panel Single Line Diagram', A2)
circ(s, 110, 130, 38, L, A2); s.t(110, 136, 'Mains', 17, A2, 'bold')
circ(s, 690, 130, 38, L, A2); s.t(690, 136, 'DG', 18, A2, 'bold')
s.ln(110, 168, 110, 220, A2, 3); s.ln(690, 168, 690, 220, A2, 3)
s.box(50, 220, 120, 56, ['Mains CB'], '#ffffff', A2, size=18)
s.box(630, 220, 120, 56, ['DG CB'], '#ffffff', A2, size=18)
s.ln(110, 276, 110, 340, A2, 3); s.ln(690, 276, 690, 340, A2, 3)
s.ln(110, 340, 690, 340, A2, 6)
s.ar(400, 340, 400, 386, A2, 3)
s.box(320, 390, 160, 50, ['Load'], L, A, size=18)
s.ln(170, 252, 630, 252, RED, 2.5, '8 5')
s.t(400, 240, 'Mechanical and electrical interlock', 17, RED, 'bold')
s.box(270, 72, 260, 112, ['AMF controller', 'senses mains and DG', 'starts engine, timers'], L, A, size=17)
s.ar(148, 120, 266, 120, GREY, 2, '6 4')
s.ar(652, 112, 534, 112, GREY, 2, '6 4')
s.ar(534, 148, 652, 148, A, 2.5)
s.ln(60, 470, 110, 470, GREY, 2, '6 4'); s.t(120, 476, 'Sensing of V and Hz', 17, GREY, 'normal', 'start')
s.ln(420, 470, 470, 470, A, 2.5); s.t(480, 476, 'Start and fuel command', 17, A2, 'normal', 'start')
fig(slug, 'amf-panel-single-line-diagram',
    'AMF panel single line diagram with mains and DG breakers and interlock',
    'Diagram by Instrumentation Blog of an AMF panel: the controller senses mains and DG, starts the engine, and interlocked breakers feed one load bus.',
    'Main Parts Inside the Panel', s.svg())

s = S(590, 'Flowchart of AMF panel sequence from mains failure through cranking retries, transfer, retransfer and cooling run')
s.head('AMF Panel Auto Start Sequence', A2)
s.box(40, 64, 320, 52, ['Mains healthy, load on grid'], L, A, size=17)
s.dia(200, 172, 300, 90, ['Mains failed?', 'V, phase or Hz'], '#ffffff', A2, size=17)
s.ar(200, 116, 200, 126)
s.pl([(50, 172), (25, 172), (25, 90), (38, 90)], A2); s.t(30, 160, 'No', 17, GREEN, 'bold', 'start')
s.ar(200, 217, 200, 236); s.t(212, 232, 'Yes', 17, RED, 'bold', 'start')
s.box(40, 238, 320, 64, ['Mains fail delay 0.5 to 5 s,', 'then open mains breaker'], '#ffffff', A2, size=17, bold_first=False)
s.ar(200, 302, 200, 324)
s.box(40, 326, 320, 52, ['Crank engine 5 to 10 s'], L, A, size=17)
s.ar(200, 378, 200, 396)
s.dia(200, 442, 300, 90, ['Engine fired?'], '#ffffff', A2, size=17)
s.ar(200, 487, 200, 508); s.t(212, 504, 'No', 17, RED, 'bold', 'start')
s.box(40, 510, 320, 60, ['Rest 5 to 10 s and retry;', 'alarm after 3 attempts'], '#fee2e2', RED, size=17, bold_first=False)
s.pl([(40, 540), (25, 540), (25, 352), (38, 352)], A2)
s.pl([(350, 442), (400, 442), (400, 92), (436, 92)], A2); s.t(362, 432, 'Yes', 17, GREEN, 'bold', 'start')
s.box(440, 64, 320, 56, ['Warm up until V and Hz OK'], L, A, size=17)
s.ar(600, 120, 600, 142)
s.box(440, 144, 320, 56, ['Close DG breaker, load on DG'], L, A, size=17)
s.ar(600, 200, 600, 226)
s.dia(600, 274, 300, 92, ['Mains back', 'and stable?'], '#ffffff', A2, size=17)
s.pl([(750, 274), (780, 274), (780, 172), (764, 172)], A2); s.t(768, 300, 'No', 17, RED, 'bold', 'end')
s.ar(600, 320, 600, 352); s.t(612, 344, 'Yes', 17, GREEN, 'bold', 'start')
s.box(440, 354, 320, 64, ['Return delay 1 to 10 min,', 'transfer load to mains'], '#ffffff', A2, size=17, bold_first=False)
s.ar(600, 418, 600, 442)
s.box(440, 444, 320, 64, ['Cooling run 3 to 5 min,', 'then the DG stops'], L, A, size=17, bold_first=False)
fig(slug, 'amf-panel-auto-start-sequence-flowchart',
    'AMF panel auto start flowchart with crank retries, transfer and cooling run',
    'Diagram by Instrumentation Blog of the AMF panel sequence: mains fail delay, cranking with up to 3 attempts, warm up, transfer to DG, return delay and cooling run.',
    '7 Steps of the AMF Panel Operating Sequence', s.svg())

s = S(520, 'Timeline bars comparing 18 second load interruption for one crank with 48 seconds for three cranks')
s.head('AMF Panel Load Interruption Time', A2)
X0, PX = 80, 13.2
cols = {'Delay': '#94a3b8', 'Crank': A, 'Rest': '#fca5a5', 'Warm up': '#fcd34d', 'Transfer': '#15803d'}
def bar(y, segs, total, title):
    s.t(X0, y - 12, title, 18, A2, 'bold', 'start')
    x = X0
    for k, v in segs:
        rect(s, x, y, v * PX, 46, cols[k], '#ffffff', 1.5)
        if v * PX >= 20: s.t(x + v * PX / 2, y + 29, str(v), 17, '#ffffff' if k in ('Crank', 'Transfer') else A2, 'bold')
        x += v * PX
    s.t(x + 8, y + 29, f'{total} s', 18, A2, 'bold', 'start')
bar(100, [('Delay', 2), ('Crank', 5), ('Warm up', 10), ('Transfer', 1)], 18, 'Normal start, n = 1: 2 + 5 + 10 + 1')
bar(210, [('Delay', 2), ('Crank', 5), ('Rest', 10), ('Crank', 5), ('Rest', 10), ('Crank', 5), ('Warm up', 10), ('Transfer', 1)], 48, 'Cold start, n = 3: 2 + 15 + 20 + 10 + 1')
s.ln(X0, 285, X0 + 50 * PX, 285, A2, 2)
for v in range(0, 51, 10):
    s.ln(X0 + v * PX, 285, X0 + v * PX, 293, A2, 2); s.t(X0 + v * PX, 314, f'{v} s', 17, A2)
for i, k in enumerate(cols):
    rect(s, 60 + i * 140, 344, 22, 22, cols[k], A2, 1); s.t(90 + i * 140, 361, k, 17, A2, 'normal', 'start')
s.box(40, 392, 720, 100, ['t = delay + n × crank + (n − 1) × rest + warm up + transfer', 'A UPS must bridge at least 48 s plus margin'], L, A, size=18)
fig(slug, 'amf-panel-interruption-time-infographic',
    'AMF panel load interruption time for one and three crank attempts',
    'Diagram by Instrumentation Blog comparing load interruption: 18 s when the DG fires on the first crank and 48 s when it needs all three attempts.',
    'Second Worked Example: A Cold Morning Start', s.svg())

# ================= 3. Buck converter =================
slug = 'buck-converter-working-principle'
A, A2, L = '#7c3aed', '#4c1d95', '#f3e8ff'

def buck(ox, on):
    top, gnd = 170, 350
    hl = '#a78bfa' if on else '#fdba74'
    if on: pts = [(ox + 40, 228), (ox + 40, top), (ox + 340, top), (ox + 340, gnd), (ox + 40, gnd), (ox + 40, 244)]
    else: pts = [(ox + 165, gnd), (ox + 165, top), (ox + 340, top), (ox + 340, gnd), (ox + 165, gnd)]
    s.pl(pts, hl, 12, False)
    W = '#1a2b4a'
    s.ln(ox + 40, top, ox + 40, 228, W); s.ln(ox + 40, 244, ox + 40, gnd, W)
    s.ln(ox + 24, 228, ox + 56, 228, W, 3); s.ln(ox + 31, 240, ox + 49, 240, W, 3)
    s.t(ox + 70, 241, '+', 17, W, 'bold')
    s.ln(ox + 40, top, ox + 72, top, W)
    dot(s, ox + 76, top, W, 4); dot(s, ox + 124, top, W, 4)
    if on: s.ln(ox + 76, top, ox + 124, top, W, 3)
    else: s.ln(ox + 76, top, ox + 118, top - 22, W, 3)
    s.ln(ox + 128, top, ox + 190, top, W)
    s.ln(ox + 165, top, ox + 165, gnd, W)
    s.raw(f'<polygon points="{ox+152},{272} {ox+178},{272} {ox+165},{250}" fill="#ffffff" stroke="{W}" stroke-width="2.5"/>')
    s.ln(ox + 152, 250, ox + 178, 250, W, 2.5)
    d = f'M{ox+190} {top}' + ''.join(f' a10 10 0 0 1 20 0' for _ in range(4))
    path(s, d, W, 2.5)
    s.ln(ox + 270, top, ox + 340, top, W)
    s.ln(ox + 290, top, ox + 290, 254, W); s.ln(ox + 274, 254, ox + 306, 254, W, 3); s.ln(ox + 274, 266, ox + 306, 266, W, 3); s.ln(ox + 290, 266, ox + 290, gnd, W)
    rect(s, ox + 330, 225, 20, 70, '#ffffff', W, 2.5)
    s.ln(ox + 340, top, ox + 340, 225, W); s.ln(ox + 340, 295, ox + 340, gnd, W)
    s.ln(ox + 40, gnd, ox + 340, gnd, W)
    s.t(ox + 100, 148, 'Q1', 17, W, 'bold'); s.t(ox + 230, 148, 'L', 17, W, 'bold')
    s.t(ox + 150, 262, 'D', 17, W, 'bold', 'end'); s.t(ox + 312, 248, 'C', 17, W, 'bold', 'start')
    s.t(ox + 40, 376, 'Vin', 17, W, 'bold'); s.t(ox + 340, 376, 'Load', 17, W, 'bold')
    s.t(ox + 230, 100, 'iL rises, energy stored' if on else 'iL falls, energy released', 17, A2)
    s.ar(ox + 195, 115, ox + 265, 115, A2, 2.5)

s = S(500, 'Buck converter current paths in the ON phase through the MOSFET and in the OFF phase through the diode')
s.head('Buck Converter ON and OFF Current Paths', A2)
rect(s, 15, 52, 378, 360, '#ffffff', A, 2, 10); rect(s, 407, 52, 378, 360, '#ffffff', A, 2, 10)
s.t(204, 76, 'ON phase, time D × T', 18, A2, 'bold'); s.t(596, 76, 'OFF phase, time (1 − D) × T', 18, A2, 'bold')
buck(30, True); buck(422, False)
s.t(204, 402, 'Q1 on, diode reverse biased', 17, A2)
s.t(596, 402, 'Q1 off, diode carries iL', 17, A2)
s.box(60, 426, 680, 56, ['D = Vout ÷ Vin = 5 ÷ 12 = 0.417, so Q1 is on 41.7 % of each period'], L, A, size=18, bold_first=False)
fig(slug, 'buck-converter-on-off-current-path-diagram',
    'buck converter circuit showing ON and OFF phase current paths',
    'Diagram by Instrumentation Blog of a buck converter: in the ON phase current flows from Vin through Q1 and L, in the OFF phase the diode carries the inductor current.',
    'How a Buck Converter Works: The 2-Phase Switching Cycle', s.svg())

s = S(590, 'Flowchart of the 12 V to 5 V 2 A 300 kHz buck converter design steps with calculated values')
s.head('Buck Design: 12 V to 5 V, 2 A, 300 kHz', A2)
bx = [(['Duty cycle', 'D = 5 ÷ 12 = 0.417'], L),
      (['Ripple current', 'ΔIL = 0.30 × 2 = 0.60 A'], '#ffffff'),
      (['Minimum inductance', 'L = 7 × 0.417 ÷ (300000 × 0.60) = 16.2 µH'], L),
      (['Pick standard 22 µH', 'Ipeak = 2 + 0.30 = 2.30 A'], '#ffffff')]
for i, (ln_, f) in enumerate(bx):
    y = 58 + i * 82
    s.box(150, y, 500, 62, ln_, f, A, size=17)
    s.ar(400, y + 62, 400, y + 80)
s.dia(400, 432, 380, 100, ['Is 22 µH above', 'Lcrit 2.43 µH?'], '#ffffff', A2, size=17)
s.ar(590, 432, 616, 432); s.t(596, 420, 'No', 17, RED, 'bold', 'start')
s.box(620, 404, 150, 56, ['Choose', 'larger L'], '#fee2e2', RED, size=17)
s.pl([(695, 404), (695, 335), (654, 335)], A2)
s.ar(400, 482, 400, 512); s.t(412, 504, 'Yes', 17, GREEN, 'bold', 'start')
s.box(130, 514, 540, 62, ['CCM at full load', 'Pin = 10 W ÷ 0.90 = 11.1 W, loss 1.1 W'], '#ddd6fe', A, size=17)
fig(slug, 'buck-converter-design-steps-flowchart',
    'buck converter design flowchart for 12 V to 5 V at 2 A',
    'Diagram by Instrumentation Blog of the worked design: D of 0.417, 0.60 A ripple, 16.2 µH minimum so 22 µH chosen, 2.30 A peak and a CCM check against 2.43 µH.',
    'Worked Example: 12 V to 5 V at 2 A, 300 kHz', s.svg())

s = S(500, 'Switch node voltage and triangular inductor current over two switching periods at 300 kHz and D 0.417')
s.head('Buck Converter Waveforms at D = 0.417', A2)
X0, PX = 90, 82.5
Ton, T = 1.389, 3.333
s.t(X0, 66, 'Switch node voltage', 18, A2, 'bold', 'start')
pts = [(X0, 185)]
for k in range(2):
    xs = X0 + k * T * PX
    pts += [(xs, 115), (xs + Ton * PX, 115), (xs + Ton * PX, 185), (xs + T * PX, 185)]
s.pl(pts, A, 3, False)
s.t(80, 121, '12 V', 17, A2, 'normal', 'end'); s.t(80, 191, '0 V', 17, A2, 'normal', 'end')
s.t(X0 + Ton * PX / 2, 100, 'ON 1.39 µs', 17, GREEN, 'bold')
s.t(X0 + (Ton + T) * PX / 2, 100, 'OFF 1.94 µs', 17, RED, 'bold')
s.ar(X0 + T * PX / 2, 205, X0 + T * PX - 4, 205, A2, 2); s.ar(X0 + T * PX / 2, 205, X0 + 4, 205, A2, 2)
s.t(X0 + T * PX / 2, 228, 'T = 1 ÷ 300 kHz = 3.33 µs', 17, A2)
s.t(X0, 262, 'Inductor current iL', 18, A2, 'bold', 'start')
pts = [(X0, 365)]
for k in range(2):
    xs = X0 + k * T * PX
    pts += [(xs + Ton * PX, 285), (xs + T * PX, 365)]
s.pl(pts, A2, 3, False)
s.ln(X0, 325, X0 + 2 * T * PX, 325, GREY, 2, '6 5')
s.t(650, 291, '2.3 A', 17, A2, 'normal', 'start'); s.t(650, 331, '2.0 A mean', 17, GREY, 'normal', 'start'); s.t(650, 371, '1.7 A', 17, A2, 'normal', 'start')
s.box(60, 400, 680, 84, ['ON time = D × T = 0.417 × 3.33 µs = 1.39 µs', 'Ripple ΔIL = 0.60 A, Ipeak = 2.30 A'], L, A, size=18)
fig(slug, 'buck-converter-duty-cycle-waveform-chart',
    'buck converter duty cycle waveforms of switch voltage and inductor current',
    'Diagram by Instrumentation Blog of switch node voltage and inductor current for 12 V to 5 V at 300 kHz: 1.39 µs on, 1.94 µs off, iL between 1.7 and 2.3 A.',
    'The Duty Cycle Formula Explained', s.svg())

# ================= 4. Burnout function =================
slug = 'burnout-function-in-temperature-transmitter'
A, A2, L = '#0f766e', '#134e4a', '#ccfbf1'

s = S(470, 'Thermocouple wire break detected by a temperature transmitter that drives 22 mA or 3.6 mA to the PLC or DCS')
s.head('Burnout Function in a Temperature Loop', A2)
s.box(40, 140, 160, 90, ['Thermocouple', 'or RTD'], L, A, size=18)
s.box(290, 120, 210, 130, ['Temperature', 'transmitter', 'burnout set'], '#ffffff', A2, size=18)
s.box(590, 140, 170, 90, ['PLC or DCS', 'analog input'], L, A, size=18)
for y in (170, 200):
    s.ln(200, y, 290, y, A2, 2.5); s.ln(500, y, 590, y, A2, 2.5)
s.ln(232, 172, 256, 198, RED, 4); s.ln(256, 172, 232, 198, RED, 4)
s.t(245, 112, 'Wire breaks', 17, RED, 'bold')
s.ar(244, 118, 244, 160, RED, 2)
s.t(545, 112, 'mA loop', 17, A2, 'bold')
s.box(40, 300, 350, 80, ['Healthy sensor', '4 mA = 0 °C, 20 mA = 400 °C'], '#ffffff', GREEN, size=18)
s.box(410, 300, 350, 80, ['Open sensor circuit', '22 mA High or 3.6 mA Low'], '#fee2e2', RED, size=18)
s.t(400, 430, 'The PLC or DCS sees a value outside 4 to 20 mA and raises a fault alarm', 17, A2)
fig(slug, 'burnout-function-in-temperature-transmitter-loop-diagram',
    'burnout function in temperature transmitter loop with broken thermocouple wire',
    'Diagram by Instrumentation Blog of a temperature loop where a broken sensor wire makes the transmitter drive 22 mA or 3.6 mA so the PLC or DCS flags a fault.',
    'How Does the Burnout Function Work?', s.svg())

s = S(560, 'Flowchart of transmitter burnout detection choosing 22 mA high or 3.6 mA low and the PLC alarm response')
s.head('Burnout Detection and Response', A2)
s.box(250, 58, 300, 54, ['Transmitter checks sensor'], L, A, size=18)
s.ar(400, 112, 400, 124)
s.dia(400, 172, 360, 96, ['Sensor open', 'or abnormal?'], '#ffffff', A2, size=18)
s.ar(580, 172, 616, 172); s.t(590, 162, 'No', 17, GREEN, 'bold', 'start')
s.box(620, 144, 150, 56, ['Normal', '4 to 20 mA'], '#ffffff', GREEN, size=17)
s.pl([(695, 144), (695, 85), (554, 85)], A2)
s.ar(400, 220, 400, 262); s.t(412, 248, 'Yes', 17, RED, 'bold', 'start')
s.dia(400, 310, 240, 92, ['Burnout', 'mode?'], '#ffffff', A2, size=18)
s.ar(280, 310, 214, 310); s.t(247, 298, 'High', 17, A2, 'bold')
s.ar(520, 310, 586, 310); s.t(553, 298, 'Low', 17, A2, 'bold')
s.box(40, 282, 170, 56, ['22 mA', 'Burnout High'], '#fee2e2', RED, size=17)
s.box(590, 282, 170, 56, ['3.6 mA', 'Burnout Low'], '#dbeafe', '#1d4ed8', size=17)
s.pl([(125, 338), (125, 428), (216, 428)], A2); s.pl([(675, 338), (675, 428), (584, 428)], A2)
s.box(220, 400, 360, 56, ['PLC or DCS fault alarm'], L, A, size=18)
s.ar(400, 456, 400, 478)
s.box(140, 480, 520, 64, ['Safe state if needed, then check wiring,', 'terminals and HART diagnostics'], '#ffffff', A2, size=17, bold_first=False)
fig(slug, 'burnout-function-in-temperature-transmitter-response-flowchart',
    'flowchart of burnout high and burnout low response to a sensor failure',
    'Diagram by Instrumentation Blog of the burnout logic: an open sensor drives 22 mA or 3.6 mA, the PLC or DCS alarms, and technicians check wiring and HART diagnostics.',
    'How PLC and DCS Systems Use Burnout Signals', s.svg())

s = S(520, 'mA scale with burnout low at 3.6 mA, live range 4 to 20 mA for 0 to 400 degrees C and burnout high at 22 mA')
s.head('Burnout High vs Burnout Low on the mA Scale', A2)
X0, PX = 60, 29.6
def X(m): return X0 + m * PX
for a, b, c in ((0, 3.6, '#fecaca'), (3.6, 4, '#fef3c7'), (4, 20, '#bbf7d0'), (20, 21, '#fef3c7'), (21, 23, '#fecaca')):
    rect(s, X(a), 200, (b - a) * PX, 50, c, '#ffffff', 1)
rect(s, X0, 200, 23 * PX, 50, 'none', A2, 2)
s.t(X(3.6), 132, '3.6 mA Burnout Low', 18, '#1d4ed8', 'bold'); s.ar(X(3.6), 140, X(3.6), 196, '#1d4ed8', 2.5)
s.t(760, 132, 'Burnout High 22 mA', 18, RED, 'bold', 'end'); s.ar(X(22), 140, X(22), 196, RED, 2.5)
s.t(X(12), 232, 'Live range 4 to 20 mA', 18, GREEN, 'bold')
for m in (0, 4, 12, 20, 22):
    s.ln(X(m), 250, X(m), 260, A2, 2); s.t(X(m), 280, f'{m}', 17, A2)
s.t(X(4), 312, '0 °C', 17, A2, 'bold'); s.t(X(12), 312, '200 °C', 17, A2, 'bold'); s.t(X(20), 312, '400 °C', 17, A2, 'bold')
s.box(40, 344, 350, 104, ['Burnout High', 'above 20 mA, typically 22 mA', 'common in heating'], '#fee2e2', RED, size=18)
s.box(410, 344, 350, 104, ['Burnout Low', 'below 4 mA, typically 3.6 mA', 'common in cooling'], '#dbeafe', '#1d4ed8', size=18)
s.t(400, 490, 'NAMUR NE43: below 3.6 mA or above 21 mA means a fault', 18, A2)
fig(slug, 'burnout-function-in-temperature-transmitter-ma-levels-infographic',
    'burnout high 22 mA and burnout low 3.6 mA on the 4 to 20 mA scale',
    'Diagram by Instrumentation Blog of a 0 to 400 °C transmitter scale with Burnout Low at 3.6 mA, Burnout High at 22 mA and the NAMUR NE43 fault limits.',
    'Burnout High vs Burnout Low', s.svg())

# ================= 5. Choked flow =================
slug = 'choked-flow-in-control-valves'
A, A2, L = '#be185d', '#831843', '#fce7f3'

s = S(580, 'Liquid pressure profile through a control valve dropping below vapour pressure at the vena contracta then partly recovering')
s.head('Choked Flow: Pressure Through a Control Valve', A2)
s.raw(f'<polygon points="60,80 330,80 375,103 420,80 740,80 740,150 420,150 375,127 330,150 60,150" fill="{L}" stroke="{A2}" stroke-width="2.5"/>')
s.ar(90, 115, 190, 115, A2, 3); s.ar(560, 115, 680, 115, A2, 3)
s.t(375, 175, 'Vena contracta', 17, A, 'bold')
s.ln(375, 184, 375, 445, GREY, 1.5, '4 4')
s.ln(80, 445, 740, 445, A2, 2); s.ln(80, 200, 80, 445, A2, 2)
s.ln(80, 360, 740, 360, '#2563eb', 2.5, '8 5')
path(s, 'M80 225 L280 225 C330 225 345 400 375 400 C410 400 440 300 520 300 L740 300', A, 4)
for (bx_, by_) in ((360, 378), (378, 384), (392, 372), (370, 368), (386, 390)):
    s.raw(f'<circle cx="{bx_}" cy="{by_}" r="5" fill="#ffffff" stroke="#2563eb" stroke-width="2"/>')
s.t(70, 231, 'P1', 18, A2, 'bold', 'end'); s.t(748, 306, 'P2', 18, A2, 'bold', 'start'); s.t(748, 366, 'Pv', 18, '#2563eb', 'bold', 'start')
s.t(620, 288, 'Pressure recovery', 17, A2)
s.t(375, 430, 'Bubbles form below Pv', 17, '#2563eb', 'bold')
s.t(410, 472, 'Position through the valve', 17, GREY)
s.box(40, 490, 720, 76, ['Liquid: vena contracta pressure below vapour pressure Pv', 'Gas: velocity reaches sonic speed at the vena contracta'], '#ffffff', A, size=17, bold_first=False)
fig(slug, 'choked-flow-pressure-profile-diagram',
    'choked flow pressure profile through a control valve with vena contracta and vapour pressure',
    'Diagram by Instrumentation Blog of pressure through a control valve: it falls at the vena contracta below vapour pressure, bubbles form, then pressure partly recovers to P2.',
    'Why Does Choked Flow Occur?', s.svg())

s = S(580, 'Flowchart to detect choked flow by comparing measured and Cv calculated flow then reduce flow, raise P2 or use higher Cv')
s.head('Detecting and Resolving Choked Flow', A2)
s.box(200, 58, 400, 54, ['Noise, vibration or low flow'], L, A, size=18)
s.ar(400, 112, 400, 134)
s.dia(400, 184, 380, 96, ['Measured flow below', 'Cv calculated flow?'], '#ffffff', A2, size=17)
s.ar(590, 184, 616, 184); s.t(596, 172, 'No', 17, GREEN, 'bold', 'start')
s.box(620, 156, 150, 56, ['Not choked,', 'check others'], '#ffffff', GREEN, size=17)
s.ar(400, 232, 400, 264); s.t(412, 254, 'Yes', 17, RED, 'bold', 'start')
s.dia(400, 310, 340, 88, ['Can inlet flow', 'be reduced?'], '#ffffff', A2, size=17)
s.ar(570, 310, 616, 310); s.t(580, 298, 'Yes', 17, GREEN, 'bold', 'start')
s.box(620, 282, 150, 56, ['Reduce flow,', 'e.g. VFD'], L, A, size=17)
s.ar(400, 354, 400, 384); s.t(412, 376, 'No', 17, RED, 'bold', 'start')
s.dia(400, 430, 340, 88, ['Can downstream', 'pressure rise?'], '#ffffff', A2, size=17)
s.ar(570, 430, 616, 430); s.t(580, 418, 'Yes', 17, GREEN, 'bold', 'start')
s.box(620, 402, 150, 56, ['Raise', 'P2'], L, A, size=17)
s.ar(400, 474, 400, 498); s.t(412, 492, 'No', 17, RED, 'bold', 'start')
s.box(200, 500, 400, 56, ['Use a valve with higher Cv'], L, A, size=18)
fig(slug, 'choked-flow-troubleshooting-flowchart',
    'choked flow troubleshooting flowchart for a control valve',
    'Diagram by Instrumentation Blog of the choked flow checks: compare measured flow with the Cv calculation, then reduce flow, raise downstream pressure or fit a higher Cv valve.',
    'Resolving Choked Flow in Control Valves', s.svg())

s = S(540, 'Valve flow rising with the square root of pressure drop then flattening when choked, with the 40 gpm example')
s.head('Flow vs Square Root of Pressure Drop', A2)
x0, y0, x1, y1 = 100, 420, 740, 90
s.ln(x0, y0, x1, y0, A2, 2); s.ln(x0, y0, x0, y1, A2, 2)
def P(u, q): return (x0 + u / 8 * (x1 - x0), y0 - q / 80 * (y0 - y1))
rect(s, P(5.6, 0)[0], y1, x1 - P(5.6, 0)[0], y0 - y1, '#fce7f3', 'none', 0, 0, ' opacity="0.6"')
s.ln(*P(0, 0), *P(8, 80), GREY, 2.5, '8 6')
pts = []
for i in range(0, 81):
    u = i / 10
    q = 10 * u if u <= 4.6 else 46 + 10 * (1 - math.exp(-(u - 4.6) * 1.6)) / 1.6
    pts.append(P(u, q))
xe, ye = P(4, 40); dot(s, xe, ye, A2, 7)
s.t(xe - 12, ye - 16, 'Q = 40 gpm', 18, A2, 'bold', 'end')
s.t(P(4.7, 60)[0], P(4.7, 60)[1], 'Ideal, no choking', 17, GREY, 'bold', 'end')
s.ln(xe, y0, xe, y0 + 8, A2, 2)
s.pl(pts, A, 4, False)
s.t(P(6.8, 0)[0], 140, 'Choked:', 18, A, 'bold'); s.t(P(6.8, 0)[0], 164, 'flow stays flat', 17, A2)
s.t(P(2.2, 0)[0], 140, 'Normal: Q rises', 18, A2, 'bold'); s.t(P(2.2, 0)[0], 164, 'with √ΔP', 17, A2)
s.t(xe, y0 + 24, '√16 = 4', 17, A2)
s.t(420, y0 + 52, '√((P1 − P2) ÷ Gf), P2 falling to the right', 17, GREY)
s.t(70, 100, 'Q', 18, A2, 'bold', 'end')
s.box(60, 484, 680, 48, ['Q = Cv × √((P1 − P2) ÷ Gf) = 10 × √(16 ÷ 1) = 40 gpm'], L, A, size=18, bold_first=False)
fig(slug, 'choked-flow-curve-chart',
    'choked flow curve where valve flow stops rising as downstream pressure falls',
    'Diagram by Instrumentation Blog of valve flow against the square root of pressure drop: flow rises along Cv, for example 40 gpm at 16 psi, then flattens once choked.',
    'What Is Choked Flow in a Control Valve?', s.svg())

# ================= 6. Conductivity cell constant =================
slug = 'conductivity-sensor-cell-constant-calibration'
A, A2, L = '#15803d', '#14532d', '#dcfce7'

s = S(560, 'Two electrode plates 0.5 cm apart with 0.5 square cm area in a sample, giving cell constant 1.0 per cm')
s.head('Cell Constant K = L ÷ A', A2)
rect(s, 200, 150, 400, 260, '#ffffff', A2, 3, 6)
rect(s, 203, 200, 394, 207, '#dbeafe', 'none', 0)
rect(s, 323, 220, 14, 150, '#9ca3af', A2, 2)
rect(s, 463, 220, 14, 150, '#9ca3af', A2, 2)
s.ln(330, 220, 330, 100, A2, 2.5); s.ln(470, 220, 470, 100, A2, 2.5)
s.ln(330, 100, 348, 100, A2, 2.5); s.ln(392, 100, 413, 100, A2, 2.5); s.ln(457, 100, 470, 100, A2, 2.5)
circ(s, 370, 100, 22, L, A2); s.t(370, 108, '~', 22, A2, 'bold')
circ(s, 435, 100, 22, L, A2); s.t(435, 107, 'A', 18, A2, 'bold')
s.t(40, 92, 'AC source', 17, A2, 'bold', 'start'); s.t(40, 114, 'and current meter', 17, A2, 'normal', 'start')
s.ar(400, 300, 461, 300, A, 2.5); s.ar(400, 300, 339, 300, A, 2.5)
s.t(400, 288, 'L = 0.5 cm', 17, A2, 'bold')
s.t(265, 330, 'Sample', 17, A2)
s.ln(477, 250, 615, 250, GREY, 1.5)
s.t(622, 244, 'Plate area', 17, A2, 'bold', 'start'); s.t(622, 268, 'A = 0.5 cm²', 17, A2, 'normal', 'start')
s.box(60, 436, 680, 104, ['K = L ÷ A = 0.5 ÷ 0.5 = 1.0 per cm', 'σ = G × K = 1.45 mS × 1.0 per cm = 1.45 mS/cm'], L, A, size=18)
fig(slug, 'cell-constant-electrode-geometry-diagram',
    'cell constant of a conductivity sensor from electrode gap and plate area',
    'Diagram by Instrumentation Blog of a two electrode conductivity cell with plates 0.5 cm apart and 0.5 cm² area, giving K of 1.0 per cm.',
    'The Cell Constant: What It Is and Why It Matters in Conductivity Measurement', s.svg())

s = S(590, 'Flowchart of conductivity cell constant calibration with KCl standard, rinsing, temperature correction and K adjustment')
s.head('Cell Constant Calibration with KCl', A2)
st = [['Pick KCl standard near process', '84, 1413 or 12900 µS/cm at 25 °C'],
      ['Rinse 3 times with DI water,', 'once with KCl, wait 2 min'],
      ['Record temperature,', 'correct to 25 °C'],
      ['Enter calibration mode,', 'let the reading settle']]
for i, ln_ in enumerate(st):
    y = 58 + i * 82
    s.box(170, y, 460, 62, ln_, L if i % 2 == 0 else '#ffffff', A, size=17)
    s.ar(400, y + 62, 400, y + 80)
s.dia(400, 432, 340, 100, ['Reading equals', 'certified value?'], '#ffffff', A2, size=17)
s.ar(570, 432, 616, 432); s.t(580, 420, 'No', 17, RED, 'bold', 'start')
s.box(620, 404, 150, 56, ['Adjust K'], '#fef3c7', '#b45309', size=17)
s.pl([(695, 404), (695, 330), (634, 330)], A2)
s.ar(400, 482, 400, 510); s.t(412, 502, 'Yes', 17, GREEN, 'bold', 'start')
s.box(150, 512, 500, 64, ['Save and record new K', 'verify at least once a year'], '#bbf7d0', A, size=17)
fig(slug, 'cell-constant-kcl-calibration-flowchart',
    'cell constant calibration flowchart using KCl standard solution',
    'Diagram by Instrumentation Blog of KCl calibration: choose 84, 1413 or 12900 µS/cm, rinse, correct to 25 °C, adjust K until the reading matches, then record it.',
    'How to Calibrate the Conductivity Sensor Cell Constant', s.svg())

s = S(540, 'Cell constant selection chart on a log conductivity scale from 0.01 microsiemens to 2 siemens per cm')
s.head('Which Cell Constant for Which Conductivity?', A2)
X0, DEC = 200, 62
def X(lg): return X0 + (lg + 2) * DEC
rows = [('K = 0.01', -1.301, 1.301, 'Ultrapure, WFI'),
        ('K = 0.1', 0, 2.301, 'Boiler feed'),
        ('K = 1.0', 1, 3.301, 'Drinking, RO'),
        ('K = 10', 3, 5.301, 'Acids, CIP'),
        ('K = 50 to 100', 4, 6.301, 'Brine, toroidal')]
for i, (k, a, b, app) in enumerate(rows):
    y = 72 + i * 58
    s.t(188, y + 27, k, 18, A2, 'bold', 'end')
    rect(s, X(a), y, X(b) - X(a), 40, [L, '#bbf7d0', '#86efac', '#4ade80', '#16a34a'][i], A2, 1.5, 6)
    s.t((X(a) + X(b)) / 2, y + 27, app, 17, '#ffffff' if i == 4 else A2, 'bold')
s.ln(X0, 370, X(7), 370, A2, 2)
for lg, lab in ((-2, '0.01 µS'), (0, '1 µS'), (2, '100 µS'), (4, '10 mS'), (6, '1 S')):
    s.ln(X(lg), 362, X(lg), 378, A2, 2); s.t(X(lg), 400, lab, 17, A2)
s.t(X(2.5), 428, 'Conductivity per cm, log scale', 17, GREY)
s.box(40, 448, 720, 80, ['Too large K at low conductivity: tiny signal, noise', 'Too small K at high conductivity: polarisation, low reading'], '#ffffff', A, size=17, bold_first=False)
fig(slug, 'cell-constant-selection-chart',
    'cell constant selection chart by conductivity range and application',
    'Diagram by Instrumentation Blog of cell constant ranges: 0.01 for ultrapure water, 0.1 for boiler feed, 1.0 for drinking water, 10 for acids and 50 to 100 for brine.',
    'How to Select the Right Cell Constant for Your Application', s.svg())

# ================= 7. BOOTP and DHCP =================
slug = 'difference-between-bootp-and-dhcp'
A, A2, L = '#4338ca', '#312e81', '#e0e7ff'

s = S(570, 'BOOTP message exchange between client on UDP port 68 and server on port 67 with MAC lookup and boot file')
s.head('BOOTP Exchange Step by Step', A2)
s.ln(180, 120, 180, 470, GREY, 2, '6 5'); s.ln(620, 120, 620, 470, GREY, 2, '6 5')
s.box(80, 60, 200, 60, ['BOOTP client', 'UDP port 68'], L, A, size=18)
s.box(520, 60, 200, 60, ['BOOTP server', 'UDP port 67'], L, A, size=18)
s.t(400, 168, '1  BOOTREQUEST broadcast with MAC', 17, A2, 'bold')
s.ar(182, 182, 616, 182, A, 3)
s.box(470, 206, 300, 56, ['2  Look up MAC to IP table'], '#ffffff', A2, size=17, bold_first=False)
s.t(400, 300, '3  BOOTREPLY: IP, server IP, boot file', 17, A2, 'bold')
s.ar(618, 314, 184, 314, A, 3)
s.box(40, 340, 280, 56, ['4  Client applies its IP'], '#ffffff', A2, size=17, bold_first=False)
s.t(400, 432, 'Optional: boot file download by TFTP', 17, A2)
s.ar(182, 446, 616, 446, A, 2.5, '8 5')
s.box(40, 486, 720, 64, ['A relay agent on the router forwards requests', 'when the server is on another subnet'], L, A, size=17, bold_first=False)
fig(slug, 'bootp-and-dhcp-bootp-message-exchange-diagram',
    'BOOTP request and reply exchange between client port 68 and server port 67',
    'Diagram by Instrumentation Blog of the BOOTP exchange: a BOOTREQUEST broadcast with the MAC, a table lookup, and a BOOTREPLY carrying IP, server IP and boot file.',
    'BOOTP in Computer Networks: Ports, Messages and Quick Facts', s.svg())

s = S(560, 'Flowchart of the DHCP lease cycle with renewal for active devices and release to the pool for inactive ones')
s.head('DHCP Lease Cycle', A2)
s.box(200, 56, 400, 52, ['Device asks DHCP server for IP'], L, A, size=17)
s.ar(400, 108, 400, 124)
s.box(170, 126, 460, 60, ['Server leases an IP from its pool', 'DISCOVER, OFFER, REQUEST, ACK'], '#ffffff', A2, size=17)
s.ar(400, 186, 400, 202)
s.box(200, 204, 400, 52, ['Device uses the address'], L, A, size=17)
s.ar(400, 256, 400, 280)
s.dia(400, 330, 360, 96, ['Device still active', 'before lease expires?'], '#ffffff', A2, size=17)
s.ar(580, 330, 616, 330); s.t(584, 318, 'Yes', 17, GREEN, 'bold', 'start')
s.box(620, 302, 150, 56, ['Lease', 'renewed'], '#dcfce7', GREEN, size=17)
s.pl([(695, 302), (695, 230), (604, 230)], A2)
s.ar(400, 378, 400, 408); s.t(412, 400, 'No', 17, RED, 'bold', 'start')
s.box(200, 410, 400, 52, ['Lease expires, IP back to pool'], '#fee2e2', RED, size=17)
s.ar(400, 462, 400, 480)
s.box(200, 482, 400, 52, ['Same IP free for the next device'], L, A, size=17)
fig(slug, 'bootp-and-dhcp-dhcp-lease-flowchart',
    'BOOTP and DHCP difference shown by the DHCP lease renewal and release cycle',
    'Diagram by Instrumentation Blog of the DHCP lease: an active device renews its lease, while an inactive device lets it expire and the address returns to the pool.',
    'Lease Time Concept in DHCP', s.svg())

s = S(440, 'Three address network where BOOTP keeps a switched off device address reserved but DHCP gives it to a new device')
s.head('Three Addresses, One New Device', A2)
for ox, title, dhcp in ((20, 'BOOTP: fixed MAC to IP', False), (410, 'DHCP: leased from a pool', True)):
    rect(s, ox, 56, 370, 340, '#ffffff', A, 2, 10)
    s.t(ox + 185, 86, title, 18, A2, 'bold')
    for i, (ip, dev) in enumerate((('IP 1', 'Device A'), ('IP 2', 'Device B'), ('IP 3', None))):
        y = 108 + i * 70
        s.box(ox + 20, y, 100, 48, [ip], L, A, size=17)
        s.ar(ox + 120, y + 24, ox + 156, y + 24, A2, 2)
        if dev: s.box(ox + 160, y, 190, 48, [dev], '#ffffff', A2, size=17, bold_first=False)
        elif not dhcp: s.box(ox + 160, y, 190, 48, ['C off, IP kept'], '#e5e7eb', GREY, size=17, bold_first=False)
        else: s.box(ox + 160, y, 190, 48, ['Device D'], '#dcfce7', GREEN, size=17)
    if dhcp:
        s.t(ox + 185, 342, 'C left, its lease expired', 17, GREY)
        s.t(ox + 185, 372, 'D gets IP 3', 18, GREEN, 'bold')
    else:
        s.t(ox + 185, 342, 'C is off but IP 3 stays reserved', 17, GREY)
        s.t(ox + 185, 372, 'D gets no address', 18, RED, 'bold')
s.t(400, 424, 'BOOTP never reuses an address; DHCP returns it to the pool', 18, A2)
fig(slug, 'bootp-and-dhcp-address-reuse-infographic',
    'three address example where BOOTP blocks a new device and DHCP serves it',
    'Diagram by Instrumentation Blog of the three address example: BOOTP keeps the switched off device address reserved, while DHCP lets the lease expire and gives it to device D.',
    'Problems and Limitations of BOOTP', s.svg())

# ================= 8. DP transmitter =================
slug = 'differential-pressure-transmitter-working-principle'
A, A2, L = '#0891b2', '#164e63', '#cffafe'

s = S(520, 'Cross section of a differential pressure transmitter with HP and LP chambers, fill oil, sensing diaphragm and electronics')
s.head('Inside a Differential Pressure Transmitter', A2)
rect(s, 220, 180, 360, 190, '#fef9c3', A2, 3, 8)
s.ln(100, 275, 226, 275, A2, 14); s.ln(574, 275, 700, 275, A2, 14)
s.ar(100, 250, 180, 250, RED, 3); s.ar(700, 250, 620, 250, '#2563eb', 3)
s.t(140, 232, 'HP side', 18, RED, 'bold'); s.t(660, 232, 'LP side', 18, '#2563eb', 'bold')
for xx in (240, 560):
    path(s, f'M{xx} 200 q8 14 0 28 q-8 14 0 28 q8 14 0 28 q-8 14 0 28 q8 14 0 28 q-8 14 0 28', A2, 3)
s.ln(380, 215, 380, 335, '#6b7280', 6); s.ln(420, 215, 420, 335, '#6b7280', 6)
path(s, 'M400 195 Q424 275 400 355', A, 4)
s.ln(380, 215, 380, 150, GREY, 2); s.ln(420, 215, 420, 150, GREY, 2)
s.box(310, 70, 180, 80, ['Electronics', 'C to mA'], L, A, size=18)
s.ar(490, 110, 640, 110, A2, 3); s.t(565, 98, '4 to 20 mA', 17, A2, 'bold')
s.t(300, 352, 'Fill oil', 17, A2)
s.ln(240, 372, 240, 398, GREY, 1.5); s.ln(560, 372, 560, 398, GREY, 1.5); s.ln(412, 360, 412, 428, GREY, 1.5)
s.t(240, 416, 'Isolating diaphragm', 17, A2, 'normal', 'middle'); s.t(560, 416, 'Isolating diaphragm', 17, A2)
s.t(412, 446, 'Sensing diaphragm between capacitor plates', 17, A, 'bold')
s.t(400, 492, 'Deflection follows ΔP = P(HP) minus P(LP); 4 mA at zero DP, 20 mA at URV', 17, A2)
fig(slug, 'differential-pressure-transmitter-cross-section-diagram',
    'differential pressure transmitter cross section with HP and LP chambers and sensing diaphragm',
    'Diagram by Instrumentation Blog of a DP transmitter cell: HP and LP pressures act through fill oil on a sensing diaphragm whose deflection the electronics turn into 4 to 20 mA.',
    'How a Differential Pressure Transmitter Works', s.svg())

s = S(550, 'Flowchart choosing DP transmitter impulse line layout for liquid, gas and steam service with zero check')
s.head('Impulse Line Layout by Service', A2)
s.box(250, 54, 300, 50, ['Choose impulse line layout'], L, A, size=17)
s.ar(400, 104, 400, 114)
s.dia(400, 160, 240, 90, ['Service?'], '#ffffff', A2, size=18)
s.pl([(280, 160), (150, 160), (150, 231)], A2); s.ar(400, 205, 400, 231); s.pl([(520, 160), (650, 160), (650, 231)], A2)
cols3 = [(150, ['Liquid', 'Transmitter below', 'lines slope down'], 'HP bubble reads low'),
         (400, ['Gas', 'Transmitter above', 'lines slope up'], 'No liquid pockets'),
         (650, ['Steam', 'Condensate pots,', 'transmitter below'], 'Unequal legs, offset')]
for cx, ln_, warn in cols3:
    s.box(cx - 115, 235, 230, 82, ln_, L, A, size=17)
    s.ar(cx, 317, cx, 337)
    s.box(cx - 115, 340, 230, 48, [warn], '#fee2e2', RED, size=17, bold_first=False)
s.pl([(150, 388), (150, 424), (400, 424)], A2, 2.5, False); s.pl([(650, 388), (650, 424), (400, 424)], A2, 2.5, False)
s.ar(400, 388, 400, 456)
s.box(140, 460, 520, 66, ['Zero check with the equalising valve,', 'then close it and open isolation valves'], '#ffffff', A2, size=17, bold_first=False)
fig(slug, 'differential-pressure-transmitter-impulse-line-flowchart',
    'impulse line layout flowchart for liquid, gas and steam DP transmitter service',
    'Diagram by Instrumentation Blog of DP transmitter impulse lines: below the tappings sloping down for liquid, above sloping up for gas, condensate pots for steam, then a zero check.',
    'Installation and Impulse Line Rules', s.svg())

s = S(540, 'Square root curve of flow percent against DP percent with 25 percent DP giving 50 percent flow')
s.head('DP Signal vs Actual Flow', A2)
x0, y0, wpx, hpx = 100, 470, 380, 370
def P(dp, fl): return (x0 + dp / 100 * wpx, y0 - fl / 100 * hpx)
s.ln(x0, y0, x0 + wpx, y0, A2, 2); s.ln(x0, y0, x0, y0 - hpx, A2, 2)
s.ln(*P(0, 0), *P(100, 100), GREY, 2, '7 6')
s.pl([P(i, 10 * math.sqrt(i)) for i in range(0, 101)], A, 4, False)
for dp, fl in ((25, 50), (50, 70.7), (75, 86.6), (100, 100)):
    px, py = P(dp, fl); dot(s, px, py, A2, 6)
    s.ln(px, py, px, y0, A, 1.5, '3 4')
for v in (0, 50, 100):
    s.t(P(v, 0)[0], y0 + 24, f'{v}', 17, A2); s.t(x0 - 10, P(0, v)[1] + 6, f'{v}', 17, A2, 'normal', 'end')
s.t(x0 + wpx / 2, y0 + 52, 'DP signal, %', 17, A2, 'bold')
s.t(x0, 84, 'Flow, %', 17, A2, 'bold', 'middle')
s.t(P(52, 40)[0], P(52, 40)[1], 'Linear', 17, GREY, 'normal', 'start')
for i, (dp, fl) in enumerate(((25, '50'), (50, '70.7'), (75, '86.6'), (100, '100'))):
    s.box(520, 90 + i * 66, 250, 52, [f'DP {dp} %  =  Flow {fl} %'], L, A, size=17, bold_first=False)
s.box(520, 360, 250, 110, ['Apply √ only once', 'in transmitter or', 'DCS, never both'], '#fee2e2', RED, size=17)
fig(slug, 'differential-pressure-transmitter-square-root-chart',
    'square root relationship between DP signal and actual flow',
    'Diagram by Instrumentation Blog of the DP flow square root curve: 25 percent DP is 50 percent flow, 50 percent DP is 70.7 percent and 75 percent DP is 86.6 percent.',
    'The Square Root Relationship: Why It Matters for DP Flow', s.svg())

# ================= 9. Electrical isolation =================
slug = 'electrical-isolation-permit-to-work'
A, A2, L = '#ea580c', '#7c2d12', '#ffedd5'

def lock(x, y, n):
    path(s, f'M{x-8} {y} v-10 a8 8 0 0 1 16 0 v10', '#374151', 3)
    rect(s, x - 13, y, 26, 26, A, '#374151', 2, 3)
    s.t(x, y + 19, str(n), 17, '#ffffff', 'bold')

s = S(530, 'Locked open isolator with three personal locks and a danger tag, equipment at point of work and voltage indicator')
s.head('Locked Isolation Under a Permit to Work', A2)
s.box(40, 110, 150, 60, ['Supply'], L, A, size=18)
s.ln(190, 140, 256, 140, A2, 3); dot(s, 260, 140, A2, 5); dot(s, 360, 140, A2, 5)
s.ln(260, 140, 340, 100, A2, 4)
s.t(310, 86, 'Isolator open', 17, A2, 'bold')
s.ln(360, 140, 560, 140, A2, 3)
s.box(560, 100, 200, 80, ['Equipment', 'point of work'], L, A, size=18)
rect(s, 270, 170, 100, 18, '#9ca3af', '#374151', 2, 4)
s.ln(310, 140, 310, 170, '#374151', 3)
for i, x in enumerate((288, 320, 352)): lock(x, 214, i + 1)
s.ln(370, 182, 404, 214, '#374151', 2)
rect(s, 404, 204, 130, 70, '#fde047', '#374151', 2, 4)
s.t(469, 232, 'DANGER', 18, '#991b1b', 'bold'); s.t(469, 258, 'name and date', 17, '#374151')
s.ln(620, 180, 620, 230, GREY, 2); s.ln(700, 180, 700, 230, GREY, 2)
s.box(580, 230, 160, 62, ['Voltage', 'indicator'], '#ffffff', A2, size=17)
s.t(660, 318, 'Prove dead at point of work', 17, A2)
num(s, 60, 360, 1, A); s.t(84, 366, 'Performing authority', 17, A2, 'normal', 'start')
num(s, 320, 360, 2, A); s.t(344, 366, 'Team member', 17, A2, 'normal', 'start')
num(s, 520, 360, 3, A); s.t(544, 366, 'Team member', 17, A2, 'normal', 'start')
s.t(400, 402, 'Each person fits and removes only their own lock', 17, A2, 'bold')
s.box(40, 424, 720, 86, ['Permit to work: equipment, isolation points, hazards, scope', 'Issuer signs and cancels it; performing authority accepts it'], L, A, size=17, bold_first=False)
fig(slug, 'electrical-isolation-lockout-permit-diagram',
    'electrical isolation with personal locks, danger tag and voltage indicator',
    'Diagram by Instrumentation Blog of a locked open isolator carrying one personal lock per worker and a danger tag, with absence of voltage proved at the point of work.',
    'Roles in a Permit to Work System', s.svg())

s = S(480, 'Seven step safe electrical isolation procedure flowchart from identify to restore in reverse order')
s.head('7 Step Safe Isolation Procedure', A2)
steps = [['Identify', 'every circuit and source'], ['Obtain permit', 'from the permit issuer'],
         ['Isolate all sources', 'all phases, UPS, capacitors'], ['Lock and tag', 'own lock at every point'],
         ['Prove dead', 'prove, test, prove'], ['Discharge and earth', 'capacitors, MV earth clamps'],
         ['Work, then restore', 'in reverse order']]
pos = [(40, 64), (40, 164), (40, 264), (40, 364), (430, 64), (430, 164), (430, 264)]
for i, ((x, y), ln_) in enumerate(zip(pos, steps)):
    num(s, x + 20, y + 38, i + 1, A, 18)
    s.box(x + 50, y, 280, 76, ln_, L if i % 2 == 0 else '#ffffff', A, size=17)
    if i in (0, 1, 2, 4, 5): s.ar(x + 190, y + 76, x + 190, y + 98)
s.pl([(370, 402), (400, 402), (400, 102), (428, 102)], A2)
s.box(480, 364, 280, 76, ['Issuer cancels permit', 'after work is confirmed'], '#ffffff', A2, size=17)
s.ar(620, 340, 620, 362)
fig(slug, 'electrical-isolation-safe-isolation-steps-flowchart',
    'electrical isolation 7 step safe isolation procedure flowchart',
    'Diagram by Instrumentation Blog of the 7 safe isolation steps: identify, obtain permit, isolate, lock and tag, prove dead, discharge and earth, then work and restore.',
    'Electrical Isolation and Permit to Work: 7-Step Safe Isolation Procedure', s.svg())

def tester(cx, cy, lit):
    rect(s, cx - 24, cy - 30, 48, 60, '#ffffff', A2, 2.5, 8)
    circ(s, cx, cy - 8, 11, '#facc15' if lit else '#e5e7eb', A2, 2)
    s.ln(cx - 10, cy + 30, cx - 10, cy + 50, A2, 2.5); s.ln(cx + 10, cy + 30, cx + 10, cy + 50, A2, 2.5)

s = S(500, 'Prove test prove sequence: check the voltage indicator on a live source, test all conductors, then check it again')
s.head('Prove, Test, Prove', A2)
cards = [('Prove', ['indicator works on', 'known live source'], True),
         ('Test', ['L1, L2, L3, N and E', 'at the point of work'], False),
         ('Prove', ['indicator still works', 'on the live source'], True)]
for i, (h, ln_, lit) in enumerate(cards):
    x = 40 + i * 250
    rect(s, x, 60, 220, 250, L if lit else '#ffffff', A, 2.5, 12)
    num(s, x + 110, 92, i + 1, A, 18)
    s.t(x + 110, 138, h, 20, A2, 'bold')
    tester(x + 110, 192, lit)
    s.t(x + 110, 268, ln_[0], 17, A2); s.t(x + 110, 292, ln_[1], 17, A2)
    if i < 2: s.ar(x + 222, 185, x + 248, 185, A2, 3)
s.box(40, 332, 720, 70, ['Indicator fails at step 3?', 'Step 2 is invalid: repeat with a working instrument'], '#fee2e2', RED, size=17)
s.box(40, 416, 720, 66, ['VFD and capacitor banks: wait 5 to 10 min', 'and measure the DC bus before touching terminals'], '#ffffff', A2, size=17)
fig(slug, 'electrical-isolation-prove-test-prove-infographic',
    'prove test prove sequence for verifying absence of voltage',
    'Diagram by Instrumentation Blog of the Prove Test Prove check: prove the indicator on a live source, test every conductor, then prove the indicator again.',
    'Common Safe Isolation Mistakes That Cause Accidents', s.svg())

# ================= 10. Electrical shock =================
slug = 'electrical-shock-causes-effects-prevention'
A, A2, L = '#1d4ed8', '#1e3a8a', '#dbeafe'

s = S(530, 'Indirect contact shock: internal fault makes a metal casing live and current flows through a person to earth')
s.head('Indirect Contact: How a Live Casing Shocks', A2)
s.box(40, 92, 130, 92, ['Source', '230 V'], L, A, size=18)
s.ln(170, 115, 520, 115, A2, 3); s.ln(170, 160, 520, 160, A2, 3)
s.t(196, 108, 'L', 17, A2, 'bold'); s.t(196, 153, 'N', 17, A2, 'bold')
s.box(250, 92, 110, 92, ['RCD', '30 mA'], '#ffffff', A, size=18)
s.t(305, 210, 'trips in under 30 ms', 17, A)
rect(s, 520, 80, 190, 140, '#e5e7eb', '#374151', 3, 6)
s.t(615, 205, 'Metal casing', 17, '#374151', 'bold')
s.ln(520, 115, 560, 115, A2, 3)
s.ln(560, 115, 600, 80, RED, 4)
s.t(640, 135, 'Fault', 18, RED, 'bold')
circ(s, 440, 262, 16, '#ffffff', A2, 3)
s.ln(440, 278, 440, 340, A2, 4)
s.ln(440, 295, 518, 205, A2, 4)
s.ln(440, 340, 420, 398, A2, 4); s.ln(440, 340, 460, 398, A2, 4)
s.ln(105, 184, 105, 398, A2, 3)
s.ln(30, 400, 770, 400, '#78350f', 3)
for xx in range(40, 770, 22): s.ln(xx, 400, xx - 12, 414, '#78350f', 1.5)
s.ar(472, 290, 472, 380, RED, 3)
s.t(484, 330, 'Current through body', 17, RED, 'bold', 'start')
s.pl([(430, 430), (120, 430)], RED, 3, True, '8 5')
s.t(275, 456, 'Fault current returns through earth to the source', 17, RED)
s.ln(690, 220, 690, 398, GREEN, 3, '6 5'); s.t(680, 375, 'PE earthing conductor', 17, GREEN, 'bold', 'end')
s.t(400, 500, 'Shock circuit: source, path through the body, return. Break one and no current flows.', 17, A2)
fig(slug, 'electrical-shock-indirect-contact-diagram',
    'electrical shock by indirect contact through a live metal casing to earth',
    'Diagram by Instrumentation Blog of indirect contact: a fault makes the casing live, current passes through the person to earth, and earthing with a 30 mA RCD protects them.',
    'Main Causes of Electrical Shock in Industrial and Domestic Settings', s.svg())

s = S(590, 'First aid flowchart for electrical shock: break contact safely, call emergency services, CPR and medical check')
s.head('Electrical Shock First Aid', A2)
s.box(80, 56, 340, 52, ['Person receives a shock'], L, A, size=18)
s.ar(250, 108, 250, 128)
s.dia(250, 180, 340, 100, ['Still touching', 'live source?'], '#ffffff', A2, size=17)
s.ar(420, 180, 466, 180); s.t(432, 168, 'Yes', 17, RED, 'bold', 'start')
s.box(470, 145, 300, 70, ['Do not touch. Switch off', 'or use non conducting object'], '#fee2e2', RED, size=17, bold_first=False)
s.pl([(620, 215), (620, 290), (424, 290)], A2)
s.ar(250, 230, 250, 260); s.t(262, 252, 'No', 17, GREEN, 'bold', 'start')
s.box(80, 262, 340, 56, ['Call emergency services'], L, A, size=18)
s.ar(250, 318, 250, 358)
s.dia(250, 410, 340, 100, ['Responsive and', 'breathing?'], '#ffffff', A2, size=17)
s.ar(420, 410, 466, 410); s.t(432, 398, 'No', 17, RED, 'bold', 'start')
s.box(470, 382, 300, 56, ['Begin CPR'], '#fee2e2', RED, size=18)
s.pl([(620, 438), (620, 532), (424, 532)], A2)
s.ar(250, 460, 250, 498); s.t(262, 488, 'Yes', 17, GREEN, 'bold', 'start')
s.box(80, 500, 340, 64, ['Medical check always:', 'burns, arrhythmia later'], L, A, size=17)
fig(slug, 'electrical-shock-first-aid-flowchart',
    'electrical shock first aid flowchart with safe contact break and CPR',
    'Diagram by Instrumentation Blog of electrical shock first aid: break contact without touching the victim, call emergency services, start CPR if needed and always get a medical check.',
    'What to Do and What Not to Do Around Electrical Hazards', s.svg())

s = S(570, 'Body current at 230 V for six skin resistance values on a log scale with body effect zones')
s.head('Body Current at 230 V by Skin Condition', A2)
X0, DEC = 230, 123.2
def X(ma): return X0 + (math.log10(ma) + 1) * DEC
zc = ['#f0fdf4', '#fefce8', '#ffedd5', '#fee2e2', '#fecaca']
bnd = [0.1, 0.5, 10, 30, 300, 2000]
for i in range(5):
    rect(s, X(bnd[i]), 70, X(bnd[i + 1]) - X(bnd[i]), 330, zc[i], 'none', 0)
    num(s, (X(bnd[i]) + X(bnd[i + 1])) / 2, 88, i + 1, ['#16a34a', '#ca8a04', '#ea580c', '#dc2626', '#991b1b'][i], 13)
rows = [('Dry, small area 50 kΩ', 50000), ('Dry palm 10 kΩ', 10000), ('Normal skin 3 kΩ', 3000),
        ('Wet skin 1 kΩ', 1000), ('Wet, damp 500 Ω', 500), ('Immersed 350 Ω', 350)]
for i, (lab, r) in enumerate(rows):
    y = 112 + i * 47
    ma = 230 / r * 1000
    s.t(220, y + 22, lab, 17, A2, 'normal', 'end')
    rect(s, X0, y, X(ma) - X0, 30, A, 'none', 0, 4)
    s.t(X(ma) + 6, y + 22, (f'{ma:.1f}' if ma < 100 else f'{ma:.0f}') + ' mA', 17, A2, 'bold', 'start')
s.ln(X0, 400, 760, 400, A2, 2)
for ma, lab in ((0.1, '0.1'), (1, '1'), (10, '10'), (100, '100'), (1000, '1000 mA')):
    s.ln(X(ma), 400, X(ma), 408, A2, 2); s.t(X(ma), 428, lab, 17, A2)
leg = [('below 0.5 mA, no effect', 40), ('0.5 to 10 mA, tingling', 300), ('10 to 30 mA, muscle', 555),
       ('30 to 300 mA, fibrillation possible', 40), ('above 300 mA, fibrillation very likely', 400)]
cl = ['#16a34a', '#ca8a04', '#ea580c', '#dc2626', '#991b1b']
for i, (t_, x) in enumerate(leg):
    y = 462 if i < 3 else 494
    num(s, x + 12, y - 6, i + 1, cl[i], 12); s.t(x + 30, y, t_, 17, A2, 'normal', 'start')
s.t(400, 548, 'I = V ÷ R, for example 230 V ÷ 1000 Ω = 230 mA', 18, A2, 'bold')
fig(slug, 'electrical-shock-body-current-chart',
    'body current at 230 V for dry, wet and immersed skin resistance',
    'Diagram by Instrumentation Blog of body current at 230 V from I equals V over R: 4.6 mA for dry skin at 50 kΩ rising to 230 mA for wet skin at 1 kΩ.',
    'Body Resistance and Why Skin Condition Changes Everything', s.svg())

if __name__ == '__main__': main()
