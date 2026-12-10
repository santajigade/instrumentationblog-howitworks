import sys, math; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'
RED = '#dc2626'
GREEN = '#15803d'
BLUE = '#2563eb'
INK = '#1a2b4a'

def dot(s, x, y, c=INK, r=5): s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def rect(s, x, y, w, h, fill='#ffffff', stroke=INK, sw=2.5, rx=0, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    s.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
def circ(s, x, y, r, fill='#ffffff', stroke=INK, sw=2.5, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
def poly(s, pts, fill, stroke, sw=2.5):
    s.raw(f'<polygon points="{" ".join(f"{a},{b}" for a, b in pts)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def path(s, d, fill='none', stroke=INK, sw=2.5, dash=None):
    dd = f' stroke-dasharray="{dash}"' if dash else ''
    s.raw(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{dd}/>')
def table(s, x0, y0, cols, rows, A, A2, L, rh=48, size=17):
    x = x0
    tw = sum(w for w, _ in cols)
    rect(s, x0, y0, tw, rh, A2, A2, 2, 0)
    for w, h in cols:
        s.t(x + w / 2, y0 + rh / 2 + 6, h, 18, '#ffffff', 'bold'); x += w
    for i, r in enumerate(rows):
        y = y0 + rh * (i + 1)
        rect(s, x0, y, tw, rh, L if i % 2 == 0 else '#ffffff', A2, 1.5, 0)
        x = x0
        for j, ((w, _), v) in enumerate(zip(cols, r)):
            if len(v) * 0.55 * size > w - 8: WARN.append(f'cell overflow {v!r}')
            s.t(x + w / 2, y + rh / 2 + 6, v, size, A2, 'bold' if j == 0 else 'normal'); x += w
    x = x0
    for w, _ in cols[:-1]:
        x += w; s.ln(x, y0, x, y0 + rh * (len(rows) + 1), A2, 1.5)
def lab(s, x, y, t, c=INK, anchor='middle', size=17, w='normal'): s.t(x, y, t, size, c, w, anchor)
def card(s, x, y, w, lines, A2, L, size=18, lh=32, title=None):
    h = lh * len(lines) + (44 if title else 20)
    rect(s, x, y, w, h, L, A2, 2.5, 12)
    yy = y + 30
    if title:
        lab(s, x + w / 2, yy, title, A2, 'middle', 19, 'bold'); yy += 38
    for ln in lines:
        bold = ln.startswith('*'); ln = ln.lstrip('*')
        if len(ln) * 0.55 * size > w - 16: WARN.append(f'card overflow {ln!r}')
        lab(s, x + w / 2, yy, ln, A2 if bold else INK, 'middle', size, 'bold' if bold else 'normal'); yy += lh
    return y + h
def bglab(s, x, y, t, c=INK, size=17, w='bold'):
    wd = len(t) * 0.55 * size + 10
    s.raw(f'<rect x="{x - wd / 2}" y="{y - size}" width="{wd}" height="{size + 8}" fill="#ffffff"/>')
    lab(s, x, y, t, c, 'middle', size, w)
def cap_v(s, x, y, c=INK, w=44):
    s.ln(x - w / 2, y, x + w / 2, y, c, 4); s.ln(x - w / 2, y + 14, x + w / 2, y + 14, c, 4)

# ================= 1. Soil moisture sensor =================
slug = 'soil-moisture-sensor-capacitive-resistive'
A, A2, L = '#65a30d', '#3f6212', '#f7fee7'

s = S(550, 'Capacitive soil moisture sensor circuit with 555 oscillator, probe capacitor, diode and smoothing capacitor')
s.head('Capacitive Soil Moisture Sensor Circuit Diagram', A2)
s.box(30, 92, 170, 76, ['555 timer', 'square wave'], L, A2, size=18)
s.ln(200, 130, 232, 130, INK, 2.5)
rect(s, 232, 120, 58, 20, '#ffffff', INK, 2.5, 0)
lab(s, 261, 110, 'R', INK, 'middle', 18, 'bold')
s.ln(290, 130, 430, 130, INK, 2.5)
dot(s, 380, 130)
poly(s, [(430, 116), (430, 144), (458, 130)], '#ffffff', INK, 2.5)
s.ln(460, 114, 460, 146, INK, 3)
lab(s, 445, 104, 'Diode', INK, 'middle', 17, 'bold')
s.ln(460, 130, 600, 130, INK, 2.5)
dot(s, 540, 130)
s.box(600, 92, 175, 76, ['Analog out', '0 to 3.0 V'], A, A2, '#ffffff', 18)
s.ln(380, 130, 380, 192, INK, 2.5); cap_v(s, 380, 192, A2); s.ln(380, 206, 380, 260, INK, 2.5)
lab(s, 408, 198, 'Probe C', A2, 'start', 17, 'bold')
lab(s, 408, 222, 'trace and soil', INK, 'start', 17)
s.ln(540, 130, 540, 192, INK, 2.5); cap_v(s, 540, 192, INK); s.ln(540, 206, 540, 260, INK, 2.5)
lab(s, 568, 206, 'Smoothing C', INK, 'start', 17, 'bold')
s.ln(115, 168, 115, 260, INK, 2.5)
s.ln(115, 260, 540, 260, INK, 2.5)
lab(s, 128, 252, 'GND', GREY, 'start', 17, 'bold')
# physical probe in soil
rect(s, 30, 296, 740, 160, '#ead7ad', '#a16207', 2, 6)
lab(s, 200, 324, 'Soil is the dielectric', '#854d0e', 'start', 17, 'bold')
rect(s, 70, 336, 70, 100, '#166534', '#14532d', 2, 4)
rect(s, 92, 346, 26, 82, '#f59e0b', '#b45309', 1.5, 2)
for dy in (360, 390, 420):
    path(s, f'M118 {dy} Q 140 {dy - 10} 162 {dy}', 'none', '#1d4ed8', 2, '4 3')
    path(s, f'M92 {dy} Q 70 {dy - 10} 48 {dy}', 'none', '#1d4ed8', 2, '4 3')
lab(s, 105, 480, 'Coated probe blade', A2, 'middle', 17, 'bold')
s.box(200, 338, 560, 46, ['Dry soil: small C, more ripple left, higher output voltage'], '#ffffff', A2, size=17)
s.box(200, 396, 560, 46, ['Wet soil: large C filters more, lower output voltage'], L, A2, size=17)
s.box(25, 494, 750, 46, ['Dielectric constant: water about 80, dry minerals 3 to 5, air 1'], A, A2, '#ffffff', 17)
fig(slug, 'soil-moisture-sensor-capacitive-circuit-diagram',
    'Capacitive soil moisture sensor circuit diagram with 555 oscillator, probe capacitor and diode output',
    'Diagram by Instrumentation Blog of a capacitive soil moisture sensor: the 555 square wave is filtered by the probe capacitance, so wetter soil gives a lower output voltage.',
    'Capacitive Soil Moisture Sensor Working', s.svg())

s = S(600, 'Soil moisture sensor calibration flowchart from collecting soil to seasonal recheck')
s.head('Soil Moisture Sensor Calibration Steps Flowchart', A2)
steps = [['1. Collect soil', 'From the actual bed or field, not potting mix'],
         ['2. Dry point', 'Oven or sun dry a sample, record the steady count'],
         ['3. Wet point', 'Saturate the soil, let it drain, record the count'],
         ['4. Middle points', 'Add measured water for three or four more levels'],
         ['5. Fit and save', 'Fit a line, store the constants in firmware'],
         ['6. Recheck', 'Repeat each season or after replacing the probe']]
for i, st in enumerate(steps):
    y = 58 + i * 82
    s.box(110, y, 500, 62, st, A if i == 5 else L, A2, '#ffffff' if i == 5 else A2, 17)
    if i < 5: s.ar(360, y + 62, 360, y + 80)
s.pl([(610, 499), (700, 499), (700, 171), (614, 171)], A2, 2.5)
bglab(s, 700, 340, 'Each season', A2)
lab(s, 360, 572, 'Insert the probe to the same depth every time', A2, 'middle', 18, 'bold')
fig(slug, 'soil-moisture-sensor-calibration-steps-flowchart',
    'Soil moisture sensor calibration flowchart with dry point, wet point, middle points and line fit',
    'Diagram by Instrumentation Blog of the six step probe calibration: collect your own soil, record dry and wet counts, add middle points, fit a line and recheck each season.',
    'Calibrating Your Probe Step by Step', s.svg())

s = S(530, 'Soil moisture sensor ADC counts converted to percent with dry 520, wet 260 and reading 350')
s.head('Soil Moisture Sensor ADC Counts to Percent Example', A2)
x0, x1 = 100, 700
xr = x0 + (520 - 350) / 260 * (x1 - x0)
rect(s, x0, 130, x1 - x0, 40, '#ffffff', A2, 2, 6)
rect(s, x0, 130, xr - x0, 40, A, A2, 2, 6)
for x, t1, t2 in [(x0, 'Dry 520', '0 %'), (xr, 'Reading 350', '65.4 %'), (x1, 'Wet 260', '100 %')]:
    s.ln(x, 120, x, 180, A2, 3)
    lab(s, x, 108, t1, A2, 'middle', 18, 'bold'); lab(s, x, 204, t2, INK, 'middle', 18, 'bold')
card(s, 25, 236, 750, ['Moisture % = (Dry minus Reading) ÷ (Dry minus Wet) × 100',
                       '= (520 minus 350) ÷ (520 minus 260) × 100',
                       '*= 170 ÷ 260 × 100 = 65.4 % of calibrated span'], A2, L, 18, 32, 'Capacitive module, 10 bit ADC')
card(s, 25, 392, 750, ['VWC = GWC × bulk density ÷ water density',
                       '*= 0.25 × 1.3 ÷ 1.0 = 0.325, or 32.5 %'], A2, '#ffffff', 18, 32, 'True VWC from oven dried samples')
fig(slug, 'soil-moisture-sensor-adc-to-percent-infographic',
    'Soil moisture sensor ADC reading 350 converted to 65.4 percent between dry and wet counts',
    'Diagram by Instrumentation Blog of the ADC to percent example, dry count 520, wet count 260 and reading 350 giving 65.4 percent, plus a 32.5 percent VWC example.',
    'Converting ADC Counts to Percent Moisture', s.svg())

# ================= 2. Time of flight sensor =================
slug = 'time-of-flight-sensor-working'
A, A2, L = '#7c3aed', '#4c1d95', '#f5f3ff'

s = S(550, 'Time of flight sensor working with VCSEL emitter, SPAD receiver, target and 20 ns round trip timing')
s.head('Time of Flight Sensor Working Diagram', A2)
rect(s, 40, 80, 170, 180, L, A2, 2.5, 10)
s.box(55, 96, 140, 60, ['VCSEL', '940 nm'], '#ffffff', A2, size=17)
s.box(55, 184, 140, 60, ['SPAD', 'receiver'], '#ffffff', A2, size=17)
rect(s, 640, 80, 40, 180, '#d1d5db', GREY, 2.5, 0)
lab(s, 660, 286, 'Target', INK, 'middle', 17, 'bold')
s.ar(197, 126, 636, 126, A, 3)
s.ar(636, 214, 199, 214, A, 3, '8 5')
lab(s, 418, 114, 'Outgoing light pulse', A2, 'middle', 17, 'bold')
lab(s, 418, 242, 'Reflected light returns', A2, 'middle', 17, 'bold')
s.ln(212, 300, 636, 300, INK, 2); s.ln(212, 290, 212, 310, INK, 2); s.ln(636, 290, 636, 310, INK, 2)
bglab(s, 424, 306, 'Distance d', INK, 17)
# timing traces
lab(s, 40, 362, 'Transmit', A2, 'start', 17, 'bold')
lab(s, 40, 424, 'Receive', A2, 'start', 17, 'bold')
s.pl([(150, 370), (260, 370), (260, 340), (290, 340), (290, 370), (760, 370)], A, 2.5, False)
s.pl([(150, 432), (560, 432), (560, 410), (590, 410), (590, 432), (760, 432)], A2, 2.5, False)
s.ln(260, 376, 260, 466, GREY, 1.5, '4 3'); s.ln(560, 438, 560, 466, GREY, 1.5, '4 3')
s.ar(262, 460, 558, 460, INK, 2); s.ar(558, 460, 262, 460, INK, 2)
lab(s, 410, 452, 't = 20 ns round trip', INK, 'middle', 17, 'bold')
s.box(25, 484, 750, 50, ['d = c × t ÷ 2 = 299792458 × 0.00000002 ÷ 2 = 2.998 m'], A, A2, '#ffffff', 18)
fig(slug, 'time-of-flight-sensor-working-diagram',
    'Time of flight sensor working diagram with VCSEL, SPAD receiver and 20 ns round trip pulse',
    'Diagram by Instrumentation Blog of a time of flight sensor: a 940 nm pulse reflects off the target and a 20 ns round trip gives d = 2.998 m.',
    'How a Time of Flight Sensor Measures Distance', s.svg())

s = S(580, 'ToF ranging flowchart: emit, reflect, detect, then direct pulse timing or indirect phase shift')
s.head('Direct and Indirect ToF Measurement Flowchart', A2)
s.box(140, 56, 520, 60, ['1. Emit', 'VCSEL sends a 940 nm pulse or modulated beam'], L, A2, size=17)
s.ar(400, 116, 400, 134)
s.box(140, 136, 520, 60, ['2. Reflect', 'The target returns a small part of the light'], L, A2, size=17)
s.ar(400, 196, 400, 214)
s.box(140, 216, 520, 60, ['3. Detect', 'SPAD array or photodiode pixels capture photons'], L, A2, size=17)
s.ar(400, 276, 400, 292)
s.dia(400, 336, 300, 84, ['Pulses or', 'modulated light?'], '#fff7e6', A2, 17)
s.pl([(250, 336), (195, 336), (195, 386)], A2, 2.5)
s.pl([(550, 336), (605, 336), (605, 386)], A2, 2.5)
lab(s, 222, 326, 'Pulses', A2, 'middle', 17, 'bold'); lab(s, 600, 326, 'Modulated', A2, 'middle', 17, 'bold')
s.box(30, 388, 330, 74, ['Direct ToF: time the pulse', 'd = c × t ÷ 2'], '#ffffff', A, size=17)
s.box(440, 388, 330, 74, ['Indirect ToF: phase shift', 'd = c × φ ÷ (4π × f)'], '#ffffff', A, size=17)
s.pl([(195, 462), (195, 482), (300, 482), (300, 498)], A2, 2.5)
s.pl([(605, 462), (605, 482), (500, 482), (500, 498)], A2, 2.5)
s.box(140, 500, 520, 60, ['4. Report', 'Many cycles averaged, distance sent over I2C in mm'], A, A2, '#ffffff', 17)
fig(slug, 'time-of-flight-sensor-direct-indirect-flowchart',
    'Time of flight sensor flowchart comparing direct pulse timing and indirect phase shift ranging',
    'Diagram by Instrumentation Blog of the ToF ranging sequence: emit, reflect and detect, then direct pulse timing or indirect phase shift, reported over I2C in mm.',
    'Direct and Indirect Measurement Methods', s.svg())

s = S(540, 'ToF phase wrap around at 10 MHz with 15 m unambiguous range and table of modulation frequencies')
s.head('ToF Sensor Phase Wrap Around at 10 MHz', A2)
X0, PX = 60, 680 / 30
def dx(m): return X0 + m * PX
rect(s, dx(0), 130, dx(15) - dx(0), 44, L, A2, 2, 0)
rect(s, dx(15), 130, dx(30) - dx(15), 44, '#f3f4f6', GREY, 2, 0)
lab(s, dx(7.5), 158, 'Unambiguous range 15 m', A2, 'middle', 17, 'bold')
lab(s, dx(22.5), 158, 'Phase repeats', GREY, 'middle', 17, 'bold')
for m in (0, 7.5, 15, 22.5, 30):
    s.ln(dx(m), 174, dx(m), 186, INK, 2)
    lab(s, dx(m), 206, f'{m:g} m', INK, 'middle', 17)
poly(s, [(dx(22.5) - 10, 108), (dx(22.5) + 10, 108), (dx(22.5), 126)], RED, RED, 1)
poly(s, [(dx(7.5) - 10, 108), (dx(7.5) + 10, 108), (dx(7.5), 126)], A, A, 1)
lab(s, dx(22.5), 96, 'Real target 22.5 m', RED, 'middle', 17, 'bold')
lab(s, dx(7.5), 96, 'Reported 7.5 m', A2, 'middle', 17, 'bold')
s.pl([(dx(22.5), 214), (dx(22.5), 236), (dx(7.5), 236), (dx(7.5), 218)], RED, 2.5, True, '7 4')
bglab(s, dx(15), 242, 'Wraps after one cycle', RED, 17)
s.box(25, 268, 750, 50, ['R max = c ÷ (2 × f) = 299792458 ÷ 20000000 = 14.99 m'], A, A2, '#ffffff', 18)
table(s, 25, 340, [(170, 'Frequency'), (145, '10 MHz'), (145, '20 MHz'), (145, '50 MHz'), (145, '100 MHz')],
      [['Max range', '15 m', '7.5 m', '3 m', '1.5 m']], A, A2, L, 48, 18)
lab(s, 400, 476, 'Higher frequency: finer precision but shorter range', A2, 'middle', 18, 'bold')
lab(s, 400, 510, 'Fix: two modulation frequencies, only one distance fits both', INK, 'middle', 17)
fig(slug, 'time-of-flight-sensor-phase-wrap-around-infographic',
    'ToF phase wrap around chart: a 22.5 m target reads 7.5 m at 10 MHz',
    'Diagram by Instrumentation Blog of phase wrap around at 10 MHz: the unambiguous range is 14.99 m, so a 22.5 m target reads 7.5 m, with ranges for 20, 50 and 100 MHz.',
    'Second Worked Example: Phase Wrap Around', s.svg())

# ================= 3. PLC FIFO =================
slug = 'plc-fifo-lifo-instructions'
A, A2, L = '#0369a1', '#0c4a6e', '#f0f9ff'

s = S(560, 'PLC FIFO array example with Length 4 showing FFL loads 101, 102, 103 and one FFU unload')
s.head('PLC FIFO FFL and FFU Array Example, Length 4', A2)
CX = [230, 320, 410, 500]
def row(y, vals, hl=None, idx=True):
    for i, (x, v) in enumerate(zip(CX, vals)):
        rect(s, x, y, 90, 54, A if i == hl else (L if v != '0' else '#ffffff'), A2, 2.5, 0)
        lab(s, x + 45, y + 34, v, '#ffffff' if i == hl else A2, 'middle', 20, 'bold')
        if idx: lab(s, x + 45, y - 8, f'[{i}]', GREY, 'middle', 17)
row(96, ['101', '102', '103', '0'], 0)
lab(s, 30, 130, 'After 3 loads', A2, 'start', 18, 'bold')
lab(s, 610, 118, '.POS = 3', A2, 'start', 18, 'bold')
lab(s, 610, 144, 'Next load: [3]', INK, 'start', 17)
s.box(30, 250, 150, 64, ['FFU Dest', '101'], A, A2, '#ffffff', 18)
s.ar(268, 152, 150, 246, A, 3)
for i in (1, 2, 3):
    s.ar(CX[i] + 45, 152, CX[i - 1] + 45, 370, GREY, 2.5)
lab(s, 610, 266, 'Remaining values', INK, 'start', 17, 'bold')
lab(s, 610, 290, 'shift down one place', INK, 'start', 17)
row(374, ['102', '103', '0', '0'], None, False)
lab(s, 30, 408, 'After 1 FFU', A2, 'start', 18, 'bold')
lab(s, 610, 396, '.POS = 2', A2, 'start', 18, 'bold')
lab(s, 610, 422, 'Next load: [2]', INK, 'start', 17)
s.box(25, 462, 750, 74, ['FFL: FIFO[.POS] = Source, then .POS + 1', 'FFU: Dest = FIFO[0], shift down, then .POS minus 1'], L, A2, size=18, bold_first=False)
fig(slug, 'plc-fifo-ffl-ffu-array-diagram',
    'PLC FIFO diagram of FFL loading 101, 102, 103 and FFU unloading element zero',
    'Diagram by Instrumentation Blog of a Length 4 FIFO: three FFL loads give .POS 3, then one FFU sends 101 to Dest and shifts the rest down, leaving .POS 2.',
    'How FFL and FFU Instructions Work', s.svg())

s = S(640, 'Conveyor part tracking flowchart with FIFO load at entry sensor and unload at reject pusher')
s.head('Conveyor Part Tracking FIFO Flowchart', A2)
s.box(50, 60, 300, 58, ['1. Entry sensor', 'Bottle detected, rising edge'], L, A2, size=17)
s.ar(200, 118, 200, 134)
s.box(50, 136, 300, 58, ['2. Inspect', 'Camera writes pass or reject'], L, A2, size=17)
s.ar(200, 194, 200, 212)
s.dia(200, 258, 270, 88, ['.DN bit on,', 'queue full?'], '#fff7e6', A2, 17)
s.ar(200, 302, 200, 330); lab(s, 212, 322, 'Yes', RED, 'start', 17, 'bold')
s.box(50, 332, 300, 58, ['Alarm on .DN', 'Load blocked, record lost'], '#fff1f2', RED, size=17)
s.ar(335, 258, 448, 258); lab(s, 392, 248, 'No', GREEN, 'middle', 17, 'bold')
s.box(450, 60, 300, 118, ['Why order holds', 'Bottles on a single lane', 'cannot overtake each', 'other on the belt'], '#ffffff', A, size=17)
s.box(450, 229, 300, 58, ['3. FFL', 'Record loaded at .POS'], L, A2, size=17)
s.ar(600, 287, 600, 303)
s.box(450, 305, 300, 58, ['4. Transit', 'Bottle travels on the belt'], L, A2, size=17)
s.ar(600, 363, 600, 379)
s.box(450, 381, 300, 58, ['5. Exit sensor, FFU', 'Oldest record unloaded'], L, A2, size=17)
s.ar(600, 439, 600, 457)
s.dia(600, 503, 240, 88, ['Reject', 'code?'], '#fff7e6', A2, 17)
s.ar(600, 547, 600, 566); lab(s, 612, 561, 'Yes', RED, 'start', 17, 'bold')
s.box(450, 568, 300, 52, ['Pusher fires'], A, A2, '#ffffff', 18)
s.ar(480, 503, 352, 503); lab(s, 416, 493, 'No', GREEN, 'middle', 17, 'bold')
s.box(50, 474, 300, 58, ['Pass', 'Bottle continues downstream'], '#ecfdf5', GREEN, size=17)
fig(slug, 'plc-fifo-conveyor-part-tracking-flowchart',
    'PLC FIFO conveyor part tracking flowchart from entry sensor and camera to reject pusher',
    'Diagram by Instrumentation Blog of bottle reject tracking: the camera result is loaded with FFL at the entry sensor and unloaded with FFU at the pusher.',
    'Conveyor Part Tracking With a PLC FIFO', s.svg())

s = S(520, 'PLC FIFO queue length sizing worked examples for a bottle line and an accumulation lane')
s.head('PLC FIFO Queue Length Sizing Examples', A2)
s.box(25, 56, 750, 100, ['N = ceiling(Distance ÷ Minimum pitch)', 'LEN = ceiling(N × (1 + Margin ÷ 100))', 'Travel time = Distance ÷ Belt speed'], L, A2, size=18, bold_first=False)
card(s, 25, 172, 365, ['Distance 6 m, pitch 0.6 m', 'Belt 0.5 m/s, margin 25 %', '*N = 6 ÷ 0.6 = 10 parts', '*LEN = ceiling(12.5) = 13', '*Travel time = 12.0 s'], A2, '#ffffff', 18, 32, 'Bottle line')
card(s, 410, 172, 365, ['Distance 18 m, pitch 0.45 m', 'Belt 0.6 m/s, margin 25 %', '*N = 18 ÷ 0.45 = 40 cases', '*LEN = 40 × 1.25 = 50', '*Normal travel = 30 s'], A2, '#ffffff', 18, 32, 'Accumulation lane')
s.box(25, 396, 750, 50, ['Never time the queue: accumulation can stretch transit to minutes'], A, A2, '#ffffff', 17)
lab(s, 400, 486, 'A full queue sets .DN and silently ignores new loads, so alarm it', A2, 'middle', 17, 'bold')
fig(slug, 'plc-fifo-queue-length-sizing-infographic',
    'PLC FIFO queue length sizing examples, LEN 13 for 6 m and 50 for 18 m',
    'Diagram by Instrumentation Blog of FIFO sizing: 6 m at 0.6 m pitch needs 10 places and LEN 13, while an 18 m lane at 0.45 m pitch needs LEN 50.',
    'PLC FIFO Queue Sizing Calculator', s.svg())

# ================= 4. Fire and gas mapping =================
slug = 'fire-and-gas-mapping-detector-coverage'
A, A2, L = '#c2410c', '#7c2d12', '#fff7ed'

s = S(560, 'Fire and gas mapping point detector square grid spacing with a 5 m design gas cloud at the centre')
s.head('Fire and Gas Mapping Point Detector Grid Spacing', A2)
C = (240, 270); H = 140
R = H * math.sqrt(2)
circ(s, C[0], C[1], R, '#fed7aa', A, 2.5, '9 5')
rect(s, C[0] - H, C[1] - H, 2 * H, 2 * H, 'none', GREY, 2, 0, '5 4')
for dx_, dy_ in [(-1, -1), (1, -1), (-1, 1), (1, 1)]:
    circ(s, C[0] + dx_ * H, C[1] + dy_ * H, 13, A, A2, 2.5)
dot(s, C[0], C[1], A2, 6)
s.ln(C[0], C[1], C[0] + H, C[1] - H, A2, 2.5)
lab(s, 304, 238, '2.5 m', A2, 'start', 17, 'bold')
bglab(s, C[0], C[1] - H + 6, 's = 3.54 m', INK, 17)
lab(s, C[0], C[1] + 30, 'Worst point', A2, 'middle', 17, 'bold')
card(s, 470, 66, 305, ['Cloud diameter D = 5 m', 's = D ÷ √2 = 3.54 m', 'Area per detector 12.5 m²', 'Zone 20 m × 15 m = 300 m²', '*300 ÷ 12.5 = 24 detectors'], A2, L, 18, 32, 'Spacing example')
s.box(470, 290, 305, 112, ['Why D ÷ √2', 'The centre is s ÷ √2 from', 'each corner and must stay', 'within the cloud radius'], '#ffffff', A2, size=17)
circ(s, 488, 430, 10, A, A2, 2); lab(s, 508, 436, 'Point gas detector', INK, 'start', 17)
circ(s, 488, 462, 10, '#fed7aa', A, 2, '4 3'); lab(s, 508, 468, 'Design gas cloud', INK, 'start', 17)
s.box(25, 494, 750, 48, ['Methane clouds under about 6 m: no damaging overpressure (HSE)'], A, A2, '#ffffff', 17)
fig(slug, 'fire-and-gas-mapping-detector-grid-spacing-diagram',
    'Fire and gas mapping point detector grid spacing of 3.54 m for a 5 m cloud',
    'Diagram by Instrumentation Blog of square grid detector spacing: a 5 m cloud at the centre gives s = 3.54 m, 12.5 m² per detector and 24 detectors for 300 m².',
    'Sizing Point Detector Spacing for a Gas Cloud', s.svg())

s = S(540, 'Fire and gas mapping study flowchart in seven steps with a loop until coverage targets are met')
s.head('Fire and Gas Mapping Study Flowchart', A2)
lefts = [['1. Write the philosophy', 'Fire or leak size and action'], ['2. Identify hazards', 'Leak sources from HAZOP'],
         ['3. Grade the zones', 'Coverage target per zone'], ['4. Build the 3D model', 'Equipment, racks and walls']]
for i, st in enumerate(lefts):
    y = 60 + i * 80
    s.box(40, y, 320, 60, st, L, A2, size=17)
    if i < 3: s.ar(200, y + 60, 200, y + 78)
s.pl([(360, 330), (395, 330), (395, 90), (428, 90)], A2, 2.5)
s.box(430, 60, 320, 60, ['5. Place detectors', 'Flame, point and open path'], L, A2, size=17)
s.ar(590, 120, 590, 138)
s.box(430, 140, 320, 60, ['6. Run coverage', '1ooN and 2ooN colour maps'], L, A2, size=17)
s.ar(590, 200, 590, 216)
s.dia(590, 262, 260, 88, ['Targets', 'met?'], '#fff7e6', A2, 18)
s.pl([(720, 262), (780, 262), (780, 90), (754, 90)], RED, 2.5)
lab(s, 750, 252, 'No', RED, 'middle', 17, 'bold')
s.ar(590, 306, 590, 330); lab(s, 602, 324, 'Yes', GREEN, 'start', 17, 'bold')
s.box(430, 332, 320, 60, ['7. Document', 'Issue the mapping report'], A, A2, '#ffffff', 17)
s.box(25, 420, 750, 100, ['When to run it', 'Preliminary layout in FEED, mapping at about 60 % model,', 'then repeat whenever the design changes'], '#ffffff', A2, size=18)
fig(slug, 'fire-and-gas-mapping-study-steps-flowchart',
    'Fire and gas mapping study flowchart from detection philosophy to coverage check and report',
    'Diagram by Instrumentation Blog of the seven step mapping study, looping detector placement and coverage runs until 1ooN and 2ooN targets are met.',
    '7 Proven Steps of a Fire and Gas Mapping Study', s.svg())

s = S(530, 'Fire and gas mapping geographic coverage bars, 1ooN 85.0 percent and 2ooN 62.5 percent against 80 percent target')
s.head('Detector Coverage 1ooN vs 2ooN Example', A2)
gx, gw = 160, 540
rect(s, gx, 84, gw * 0.85, 60, GREEN, GREEN, 2, 4)
rect(s, gx, 170, gw * 0.625, 60, RED, RED, 2, 4)
lab(s, gx + 16, 120, '85.0 % pass', '#ffffff', 'start', 18, 'bold')
lab(s, gx + 16, 206, '62.5 % fail', '#ffffff', 'start', 18, 'bold')
lab(s, 145, 120, '1ooN', A2, 'end', 20, 'bold'); lab(s, 145, 206, '2ooN', A2, 'end', 20, 'bold')
s.ln(gx, 70, gx, 246, INK, 2.5)
s.ln(gx + gw * 0.8, 70, gx + gw * 0.8, 246, A2, 3, '7 4')
lab(s, gx, 270, '0 %', INK, 'middle', 17); lab(s, gx + gw, 270, '100 %', INK, 'middle', 17)
lab(s, gx + gw * 0.8, 270, 'Target 80 %', A2, 'middle', 17, 'bold')
s.box(25, 292, 750, 106, ['Total grid cells = 400', '1ooN = 340 ÷ 400 × 100 = 85.0 %', '2ooN = 250 ÷ 400 × 100 = 62.5 %'], L, A2, size=18)
s.box(25, 412, 750, 46, ['Example grade targets: high 90 %, medium 80 %, low 60 %'], '#ffffff', A2, size=17)
s.box(25, 468, 750, 46, ['2ooN voting cuts spurious trips but needs more detector overlap'], A, A2, '#ffffff', 17)
fig(slug, 'fire-and-gas-mapping-coverage-1oon-2oon-infographic',
    'Fire and gas mapping coverage result: 1ooN 85 percent passes, 2ooN 62.5 percent fails',
    'Diagram by Instrumentation Blog of a geographic coverage check on 400 grid cells: 340 cells give 85.0 percent 1ooN and 250 cells give 62.5 percent 2ooN.',
    'Coverage Percentage Formula', s.svg())

# ================= 5. Piezoresistive vs piezoelectric =================
slug = 'piezoresistive-vs-piezoelectric-pressure-sensors'
A, A2, L = '#0f766e', '#134e4a', '#f0fdfa'

s = S(530, 'Piezoresistive vs piezoelectric pressure sensor construction with strain gauge bridge and quartz crystal')
s.head('Piezoresistive vs Piezoelectric Construction', A2)
rect(s, 25, 56, 365, 400, L, A2, 2, 12); rect(s, 410, 56, 365, 400, '#f8fafc', A2, 2, 12)
lab(s, 207, 82, 'Piezoresistive', A2, 'middle', 20, 'bold'); lab(s, 592, 82, 'Piezoelectric', A2, 'middle', 20, 'bold')
for x in (147, 207, 267): s.ar(x, 94, x, 136, RED, 3)
s.pl([(80, 140), (80, 236), (334, 236), (334, 140)], GREY, 2.5, False)
path(s, 'M80 140 Q 207 190 334 140', 'none', INK, 6)
for t in (0.2, 0.4, 0.6, 0.8):
    gx_ = 80 + 254 * t; gy_ = 140 + 100 * t * (1 - t)
    rect(s, gx_ - 12, gy_ - 6, 24, 9, A, A2, 1.5, 1)
lab(s, 207, 214, 'Silicon strain gauges', A2, 'middle', 17, 'bold')
bc = (207, 322); hb = 46
pts = [(bc[0], bc[1] - hb), (bc[0] + hb, bc[1]), (bc[0], bc[1] + hb), (bc[0] - hb, bc[1])]
s.pl(pts + [pts[0]], INK, 2.5, False)
for (ax, ay), (bx, by) in zip(pts, pts[1:] + pts[:1]):
    mx, my = (ax + bx) / 2, (ay + by) / 2
    ang = math.degrees(math.atan2(by - ay, bx - ax))
    s.raw(f'<rect x="{mx - 13}" y="{my - 5}" width="26" height="10" fill="#ffffff" stroke="{A2}" stroke-width="2" transform="rotate({ang:.1f} {mx} {my})"/>')
for p in pts: dot(s, p[0], p[1], INK, 4)
lab(s, 207, 266, 'Wheatstone bridge', INK, 'middle', 17, 'bold')
lab(s, 207, 394, 'R change to mV signal', INK, 'middle', 17)
s.box(40, 404, 335, 44, ['Excitation 5 to 15 V needed'], A, A2, '#ffffff', 17)
for x in (552, 592, 632): s.ar(x, 94, x, 128, RED, 3)
rect(s, 512, 130, 160, 14, '#9ca3af', GREY, 2, 2)
rect(s, 527, 144, 130, 78, '#dbeafe', '#1e40af', 2.5, 2)
lab(s, 592, 176, 'Quartz', '#1e40af', 'middle', 17, 'bold'); lab(s, 592, 200, 'crystal', '#1e40af', 'middle', 17, 'bold')
rect(s, 512, 222, 160, 14, '#9ca3af', GREY, 2, 2)
s.pl([(672, 137), (730, 137), (730, 298)], INK, 2.5, False)
s.pl([(672, 229), (705, 229), (705, 298)], INK, 2.5, False)
s.box(470, 300, 290, 60, ['Charge amplifier', 'charge to voltage'], '#ffffff', A2, size=17)
lab(s, 592, 394, 'Charge leaks if P holds', RED, 'middle', 17, 'bold')
s.box(425, 404, 335, 44, ['Self generating, no excitation'], A, A2, '#ffffff', 17)
lab(s, 400, 494, 'Pressure applied from above in both sensors', INK, 'middle', 17)
fig(slug, 'piezoresistive-vs-piezoelectric-construction-diagram',
    'Piezoresistive vs piezoelectric pressure sensor construction diagram, strain gauge bridge and quartz crystal',
    'Diagram by Instrumentation Blog comparing a diaphragm with silicon strain gauges in a Wheatstone bridge against a quartz crystal feeding a charge amplifier.',
    'Size and Construction', s.svg())

s = S(560, 'Pressure sensor selection flowchart choosing piezoresistive or piezoelectric by application')
s.head('Pressure Sensor Selection Flowchart', A2)
s.box(90, 56, 320, 52, ['Pressure to be measured'], L, A2, size=18)
s.ar(250, 108, 250, 126)
s.dia(250, 180, 320, 104, ['Steady or static', 'pressure?'], '#fff7e6', A2, 17)
s.ar(410, 180, 458, 180); lab(s, 434, 170, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(460, 136, 310, 88, ['Piezoresistive', 'Reads static pressure', '0.1 to 1.0 % FS accuracy'], L, A2, size=17)
s.ar(250, 232, 250, 262); lab(s, 262, 254, 'No', RED, 'start', 17, 'bold')
s.dia(250, 316, 320, 104, ['Fast spikes, explosion', 'or combustion?'], '#fff7e6', A2, 17)
s.ar(410, 316, 458, 316); lab(s, 434, 306, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(460, 272, 310, 88, ['Piezoelectric', 'Fast response, charge output', '1 to 3 % FS accuracy'], '#ffffff', A, size=17)
s.ar(250, 368, 250, 398); lab(s, 262, 390, 'No', RED, 'start', 17, 'bold')
s.box(90, 400, 320, 70, ['Piezoresistive', 'Slow or moderate changes'], L, A2, size=17)
s.box(25, 492, 750, 48, ['Process transmitters and precise control: piezoresistive dominates'], A, A2, '#ffffff', 17)
fig(slug, 'piezoresistive-vs-piezoelectric-selection-flowchart',
    'Piezoresistive vs piezoelectric selection flowchart for static, dynamic and combustion pressure',
    'Diagram by Instrumentation Blog of sensor selection: steady pressure and precise control call for piezoresistive, while explosion, combustion and fast spikes call for piezoelectric.',
    'Application Selection Guide', s.svg())

s = S(545, 'Static pressure step response of piezoresistive and piezoelectric sensors with accuracy and size')
s.head('Piezoresistive vs Piezoelectric Step Response', A2)
rows_ = [(70, 'Pressure'), (190, 'Piezoresistive'), (310, 'Piezoelectric')]
for y0, t in rows_:
    lab(s, 30, y0 + 52, t, A2, 'start', 18, 'bold')
    s.ln(180, y0 + 90, 760, y0 + 90, '#d1d5db', 1.5)
s.pl([(180, 160), (280, 160), (280, 96), (760, 96)], INK, 3, False)
lab(s, 520, 130, 'Constant pressure applied', INK, 'middle', 17)
s.pl([(180, 280), (280, 280), (280, 216), (760, 216)], A, 3, False)
lab(s, 520, 254, 'Output holds steady', A2, 'middle', 17, 'bold')
pp = [(180, 400), (280, 400), (280, 340)] + [(x, 400 - 60 * math.exp(-(x - 280) / 70)) for x in range(285, 761, 15)]
s.pl(pp, RED, 3, False)
lab(s, 560, 376, 'Charge leaks away to zero', RED, 'middle', 17, 'bold')
s.ar(180, 430, 762, 430, INK, 2)
lab(s, 760, 456, 'Time', INK, 'end', 17, 'bold')
s.box(25, 472, 365, 60, ['Piezoresistive', '0.1 to 1.0 % FS, from 0.055 in'], L, A2, size=17)
s.box(410, 472, 365, 60, ['Piezoelectric', '1 to 3 % FS, about 0.19 in'], '#fff1f2', RED, size=17)
fig(slug, 'piezoresistive-vs-piezoelectric-step-response-infographic',
    'Piezoresistive output holds a constant pressure while piezoelectric charge decays to zero',
    'Diagram by Instrumentation Blog of the response to a held pressure step: the piezoresistive signal stays, the piezoelectric charge leaks away, with accuracy and size figures.',
    'Dynamic Pressure Measurement', s.svg())


# ================= 6. Magnetic level switch =================
slug = 'how-do-magnetic-level-switch-work'
A, A2, L = '#0891b2', '#164e63', '#ecfeff'

s = S(560, 'Magnetic level switch construction with float, permanent magnet and HIGH and LOW reed switches in the stem')
s.head('Magnetic Level Switch Construction Diagram', A2)
rect(s, 60, 110, 300, 370, '#ffffff', GREY, 3, 0)
rect(s, 62, 262, 296, 216, '#bae6fd', 'none', 0, 0)
s.ln(62, 262, 358, 262, '#0369a1', 2.5)
rect(s, 196, 60, 68, 26, L, A2, 2, 3)
s.ln(230, 86, 230, 110, INK, 3)
rect(s, 220, 104, 20, 356, '#e5e7eb', INK, 2, 3)
for yc in (180, 380):
    rect(s, 223, yc - 16, 14, 32, '#ffffff', A2, 1.5, 6)
    s.ln(228, yc - 14, 228, yc + 2, INK, 1.5); s.ln(232, yc - 2, 232, yc + 14, INK, 1.5)
rect(s, 176, 244, 108, 36, '#fde68a', '#92400e', 2.5, 12)
rect(s, 186, 252, 24, 20, RED, '#7f1d1d', 1.5, 2); rect(s, 250, 252, 24, 20, RED, '#7f1d1d', 1.5, 2)
rect(s, 220, 240, 20, 44, '#e5e7eb', INK, 2, 0)
labels = [(180, 'HIGH level reed switch'), (262, 'Float with magnet'), (320, 'Sealed stem, fixed'), (380, 'LOW level reed switch')]
for y, t in labels:
    s.ln(284 if y == 262 else 240, y, 400, y, GREY, 1.5, '4 3'); dot(s, 400, y, GREY, 3)
    lab(s, 410, y + 6, t, A2, 'start', 18, 'bold')
lab(s, 120, 300, 'Liquid', '#0369a1', 'middle', 17, 'bold')
s.pl([(264, 73), (520, 73), (520, 92)], INK, 2.5)
s.box(440, 94, 330, 56, ['To alarm, pump or valve'], A, A2, '#ffffff', 18)
s.box(25, 498, 750, 48, ['Float and reed never touch: no wear and no power supply needed'], L, A2, size=17)
fig(slug, 'magnetic-level-switch-float-reed-construction-diagram',
    'Magnetic level switch working principle diagram with float magnet and HIGH and LOW reed switches',
    'Diagram by Instrumentation Blog of a top mounted magnetic level switch: the float magnet rides on the liquid and operates sealed HIGH and LOW reed switches inside the stem.',
    'The Two Main Parts of a Magnetic Level Switch', s.svg())

s = S(560, 'Magnetic level switch working flowchart from level change to reed contact ON or OFF signal')
s.head('How a Magnetic Level Switch Works Flowchart', A2)
s.box(100, 58, 380, 50, ['1. Liquid level rises or falls'], L, A2, size=18)
s.ar(290, 108, 290, 126)
s.box(100, 128, 380, 62, ['2. Float and magnet move', 'with the liquid surface'], L, A2, size=17)
s.ar(290, 190, 290, 210)
s.dia(290, 262, 300, 100, ['Magnet beside', 'the reed?'], '#fff7e6', A2, 18)
s.ar(440, 262, 498, 262); lab(s, 469, 252, 'No', RED, 'middle', 17, 'bold')
s.box(500, 230, 270, 64, ['OFF signal', 'Reed strips stay apart'], '#ffffff', A2, size=17)
s.pl([(635, 230), (635, 83), (484, 83)], GREY, 2.5)
bglab(s, 635, 160, 'Wait', GREY, 17)
s.ar(290, 312, 290, 336); lab(s, 302, 330, 'Yes', GREEN, 'start', 17, 'bold')
s.box(100, 338, 380, 62, ['3. Reed strips snap together', 'NO contact closes, NC opens'], L, A2, size=17)
s.ar(290, 400, 290, 418)
s.box(100, 420, 380, 62, ['4. ON signal', 'Alarm, pump or valve acts'], A, A2, '#ffffff', 17)
lab(s, 400, 526, 'Uses: high alarm, low alarm, pump start and stop, interlocks', A2, 'middle', 17, 'bold')
fig(slug, 'magnetic-level-switch-working-flowchart',
    'Magnetic level switch working flowchart from float movement to reed contact ON signal',
    'Diagram by Instrumentation Blog of the switching sequence: the float magnet follows the level and the reed contacts change state only when the magnet comes beside them.',
    'How Do Magnetic Level Switches Work?', s.svg())

s = S(560, 'Magnetic level switch NO and NC reed contact states for each float position')
s.head('Magnetic Level Switch Contact States', A2)
def reed(x, closed):
    rect(s, x, 70, 240, 44, '#f8fafc', A2, 2, 22)
    if closed:
        s.ln(x + 20, 88, x + 128, 92, INK, 3); s.ln(x + 112, 94, x + 220, 96, INK, 3)
    else:
        s.ln(x + 20, 86, x + 112, 86, INK, 3); s.ln(x + 128, 100, x + 220, 100, INK, 3)
reed(80, False); reed(480, True)
rect(s, 560, 124, 80, 22, RED, '#7f1d1d', 1.5, 2)
lab(s, 200, 146, 'Magnet away: strips apart', A2, 'middle', 17, 'bold')
lab(s, 600, 172, 'Magnet beside: strips touch', A2, 'middle', 17, 'bold')
table(s, 25, 196, [(290, 'Float position'), (120, 'NO reed'), (120, 'NC reed'), (220, 'Signal use')],
      [['Below switch point', 'Open', 'Closed', 'Low alarm if wired'], ['At switch point', 'Closed', 'Open', 'High alarm, pump stop'],
       ['Falls back below', 'Opens', 'Closes', 'Pump start, refill'], ['Stuck or foaming', 'No change', 'No change', 'Needs function test']], A, A2, L, 46, 17)
s.box(25, 444, 750, 96, ['Site check', 'Meter on continuity across the reed, move the float past the', 'point: one change of state, then back when it returns'], '#ffffff', A2, size=17)
fig(slug, 'magnetic-level-switch-no-nc-contact-states-infographic',
    'Magnetic level switch NO and NC reed contact states table for each float position',
    'Diagram by Instrumentation Blog of reed contact states: a normally open reed closes and a normally closed reed opens when the float magnet reaches the switch point.',
    'Magnetic Level Switch Contact States at a Glance', s.svg())

# ================= 7. Pressure gauge installation mistakes =================
slug = 'pressure-gauge-installation-mistakes'
A, A2, L = '#b45309', '#78350f', '#fffbeb'

def gauge(cx, cy, r, frac, n=None, mx=None, c=A2):
    circ(s, cx, cy, r, '#ffffff', c, 3.5)
    for i in range(11):
        a = math.radians(225 - 27 * i)
        s.ln(cx + (r - 4) * math.cos(a), cy - (r - 4) * math.sin(a), cx + (r - 14) * math.cos(a), cy - (r - 14) * math.sin(a), INK, 2)
    if n:
        for i in range(n + 1):
            a = math.radians(225 - 270 * i / n)
            lab(s, cx + (r - 34) * math.cos(a), cy - (r - 34) * math.sin(a) + 6, f'{i * mx // n}', INK, 'middle', 17)
    a = math.radians(225 - 270 * frac)
    nl = r - 52 if n else r - 18
    s.ln(cx, cy, cx + nl * math.cos(a), cy - nl * math.sin(a), RED, 4)
    dot(s, cx, cy, INK, 7)

s = S(560, 'Pressure gauge installation with syphon tube on a steam line and snubber with capillary on a pump')
s.head('Correct Pressure Gauge Installation Diagram', A2)
rect(s, 25, 56, 365, 420, L, A2, 2, 12); rect(s, 410, 56, 365, 420, '#ffffff', A2, 2, 12)
lab(s, 207, 84, 'Hot line: block the heat', A2, 'middle', 18, 'bold')
lab(s, 592, 84, 'Pump: stop the vibration', A2, 'middle', 18, 'bold')
gauge(170, 170, 54, 0.5)
s.ln(170, 224, 170, 306, INK, 3)
circ(s, 170, 326, 20, 'none', INK, 3)
s.ln(170, 346, 170, 400, INK, 3)
valve_v(s, 170, 378, A2)
rect(s, 40, 400, 335, 34, '#d1d5db', GREY, 2, 0)
lab(s, 207, 424, 'Hot steam line', INK, 'middle', 17, 'bold')
lab(s, 234, 162, 'Liquid filled', A2, 'start', 17, 'bold'); lab(s, 234, 186, 'gauge', A2, 'start', 17, 'bold')
lab(s, 200, 332, 'Syphon tube', A2, 'start', 17, 'bold')
lab(s, 192, 384, 'Root valve', A2, 'start', 17, 'bold')
circ(s, 490, 400, 34, '#e5e7eb', INK, 2.5); rect(s, 450, 436, 80, 12, '#9ca3af', GREY, 1.5, 0)
lab(s, 490, 406, 'P', INK, 'middle', 18, 'bold')
rect(s, 524, 390, 240, 22, '#d1d5db', GREY, 2, 0)
s.ln(680, 390, 680, 370, INK, 3)
rect(s, 670, 344, 20, 26, A, A2, 2, 2)
lab(s, 662, 362, 'Snubber', A2, 'end', 17, 'bold')
s.pl([(680, 344), (680, 330)] + [(680 + (10 if i % 2 else -10), 324 - 8 * i) for i in range(12)] + [(680, 222)], INK, 2, False)
lab(s, 662, 280, 'Capillary', A2, 'end', 17, 'bold')
gauge(680, 170, 50, 0.5)
rect(s, 738, 120, 12, 100, '#9ca3af', GREY, 1.5, 0)
lab(s, 604, 166, 'Eye level', A2, 'end', 17, 'bold'); lab(s, 604, 190, 'remote mount', A2, 'end', 17, 'bold')
lab(s, 490, 470, 'Vibrating pump', INK, 'middle', 17, 'bold')
s.box(25, 494, 750, 50, ['Corrosive or thick media: fit a diaphragm or chemical seal'], A, A2, '#ffffff', 18)
fig(slug, 'pressure-gauge-installation-mistakes-syphon-snubber-diagram',
    'Pressure gauge installation diagram with syphon tube, root valve, snubber and capillary remote mount',
    'Diagram by Instrumentation Blog of correct gauge hook ups: a syphon tube and liquid filled gauge on a hot line, and a snubber with a remote capillary mount on a pump.',
    'Mistake 4: Poor Installation Practices', s.svg())

s = S(560, 'Pressure gauge installation checklist flowchart for range, heat and vibration, calibration and media')
s.head('Pressure Gauge Checklist Flowchart', A2)
checks = [(100, ['Right range?'], ['Full scale about', '2 × operating pressure']),
          (205, ['Heat and', 'vibration safe?'], ['Syphon, liquid fill,', 'snubber or capillary']),
          (310, ['Calibrated', 'recently?'], ['Compare with a', 'master gauge']),
          (415, ['Media', 'compatible?'], ['Diaphragm seal and', 'the right material'])]
for i, (cy, q, fx) in enumerate(checks):
    s.dia(220, cy, 300, 80, q, '#fff7e6', A2, 17)
    s.ar(370, cy, 448, cy); lab(s, 409, cy - 10, 'No', RED, 'middle', 17, 'bold')
    s.box(450, cy - 30, 320, 60, fx, L, A2, size=17, bold_first=False)
    s.ar(220, cy + 40, 220, cy + 63 if i < 3 else cy + 63)
    lab(s, 232, cy + 58, 'Yes', GREEN, 'start', 17, 'bold')
s.box(70, 480, 300, 52, ['Gauge ready for service'], A, A2, '#ffffff', 18)
lab(s, 590, 516, 'Fix, then check again', A2, 'middle', 17, 'bold')
fig(slug, 'pressure-gauge-installation-mistakes-checklist-flowchart',
    'Pressure gauge installation mistakes checklist flowchart: range, temperature, calibration and media',
    'Diagram by Instrumentation Blog of the four questions to ask before a gauge goes into service: right range, protection from heat and vibration, calibration and media compatibility.',
    'Bringing It All Together', s.svg())

s = S(520, 'Pressure gauge range selection: 6 bar on a 10 bar gauge versus a 12 bar gauge')
s.head('Pressure Gauge Range Selection for 6 bar', A2)
lab(s, 210, 82, 'Range 0 to 10 bar', A2, 'middle', 19, 'bold')
lab(s, 590, 82, 'Range 0 to 12 bar', GREEN, 'middle', 19, 'bold')
gauge(210, 220, 115, 0.6, 5, 10)
gauge(590, 220, 115, 0.5, 6, 12, GREEN)
lab(s, 210, 368, 'Needle at 60 % of scale', INK, 'middle', 17, 'bold')
lab(s, 590, 368, 'Needle at mid scale', GREEN, 'middle', 17, 'bold')
lab(s, 590, 392, 'room for surges', GREEN, 'middle', 17)
s.box(25, 414, 750, 84, ['Rule of thumb', 'Full scale about twice the normal operating pressure:', '2 × 6 bar = 12 bar gauge'], L, A2, size=18)
fig(slug, 'pressure-gauge-installation-mistakes-range-selection-infographic',
    'Pressure gauge range selection: 6 bar on a 10 bar versus 12 bar dial',
    'Diagram by Instrumentation Blog of range selection for a 6 bar system: full scale about twice the operating pressure puts the needle mid scale on a 12 bar gauge.',
    'Mistake 1: Wrong Range Selection', s.svg())

# ================= 8. MOS gas sensor =================
slug = 'mos-gas-sensor-mq-series'
A, A2, L = '#be185d', '#831843', '#fdf2f8'

s = S(550, 'MOS gas sensor MQ circuit with heater supply and tin oxide sensing resistor in series with load resistor')
s.head('MOS Gas Sensor MQ Circuit Diagram', A2)
rect(s, 25, 56, 300, 410, L, A2, 2, 12)
lab(s, 175, 86, 'Heater circuit', A2, 'middle', 19, 'bold')
lab(s, 120, 122, 'Heater supply 5 V', INK, 'start', 17, 'bold')
s.ln(110, 116, 110, 160, INK, 2.5); dot(s, 110, 116)
s.pl([(110, 160)] + [(110 + (12 if i % 2 == 0 else -12), 170 + 14 * i) for i in range(9)] + [(110, 300)], RED, 3, False)
lab(s, 140, 226, 'Heater H', A2, 'start', 17, 'bold'); lab(s, 140, 250, 'NiCr coil in', INK, 'start', 17)
lab(s, 140, 274, 'ceramic tube', INK, 'start', 17)
s.ln(110, 300, 110, 340, INK, 2.5)
s.ln(90, 340, 130, 340, INK, 3); s.ln(98, 348, 122, 348, INK, 3); s.ln(106, 356, 114, 356, INK, 3)
s.box(40, 378, 270, 74, ['5.0 V, up to 950 mW', 'about 190 mA, not', 'from a logic pin'], '#ffffff', A2, size=17)
rect(s, 345, 56, 430, 410, '#ffffff', A2, 2, 12)
lab(s, 560, 86, 'Sensing circuit', A2, 'middle', 19, 'bold')
lab(s, 410, 122, 'Vc = 5 V', INK, 'start', 17, 'bold')
dot(s, 400, 116); s.ln(400, 116, 400, 150, INK, 2.5)
rect(s, 385, 150, 30, 80, '#fbcfe8', A2, 2.5, 0); s.ar(370, 222, 432, 158, A2, 2)
lab(s, 446, 186, 'Rs, tin oxide', A2, 'start', 17, 'bold'); lab(s, 446, 210, 'layer', A2, 'start', 17, 'bold')
s.ln(400, 230, 400, 310, INK, 2.5); dot(s, 400, 270)
rect(s, 385, 310, 30, 70, '#ffffff', INK, 2.5, 0)
lab(s, 430, 352, 'RL = 10 kΩ', INK, 'start', 17, 'bold')
s.ln(400, 380, 400, 420, INK, 2.5)
s.ln(380, 420, 420, 420, INK, 3); s.ln(388, 428, 412, 428, INK, 3); s.ln(396, 436, 404, 436, INK, 3)
s.ln(400, 270, 620, 270, INK, 2.5)
lab(s, 510, 260, 'Vout = 1.0 V', A2, 'middle', 17, 'bold')
s.box(620, 238, 140, 64, ['ADC', 'input'], A, A2, '#ffffff', 18)
lab(s, 660, 346, 'Gas makes Rs fall,', INK, 'middle', 17); lab(s, 660, 370, 'so Vout rises', INK, 'middle', 17)
s.box(25, 484, 750, 50, ['Rs = RL × (Vc minus Vout) ÷ Vout = 10 × (5 minus 1) ÷ 1 = 40 kΩ'], A, A2, '#ffffff', 18)
fig(slug, 'mos-gas-sensor-mq-heater-load-resistor-circuit-diagram',
    'MOS gas sensor circuit diagram with 5 V heater, Rs and load resistor',
    'Diagram by Instrumentation Blog of an MQ sensor circuit: a 5 V heater warms the tin oxide layer, and Rs with a 10 kΩ load resistor gives 1.0 V, so Rs = 40 kΩ.',
    'Heater, Sensing Element and Load Resistor', s.svg())

s = S(580, 'MOS gas sensor calibration flowchart from 48 hour burn in to storing R0 with MQ2 example')
s.head('MOS Gas Sensor Calibration Flowchart', A2)
st = [['1. Burn in', 'Heater on at least 48 h when new'], ['2. Warm up', 'Let the reading settle after power on'],
      ['3. Clean air Rs', 'Average many samples in fresh air'], ['4. Calculate R0', 'R0 = clean air Rs ÷ clean air ratio'],
      ['5. Known gas check', 'Expose to a certified test gas'], ['6. Store and recheck', 'Save R0, recheck every few months']]
for i, t in enumerate(st):
    y = 58 + i * 80
    s.box(30, y, 440, 62, t, A if i == 5 else L, A2, '#ffffff' if i == 5 else A2, 17)
    if i < 5: s.ar(250, y + 62, 250, y + 78)
s.ln(470, 329, 498, 329, A2, 2.5, '5 4')
card(s, 500, 256, 275, ['Clean air Rs = 98 kΩ', 'Clean air ratio = 9.8', '*R0 = 98 ÷ 9.8 = 10 kΩ'], A2, '#ffffff', 18, 32, 'MQ2 example')
s.box(500, 58, 275, 120, ['Test conditions', '20 °C, 55 % RH', 'and 21 % oxygen'], '#ffffff', A, size=17)
lab(s, 400, 556, 'Calibrate outdoors, never in a room smelling of solvent', A2, 'middle', 17, 'bold')
fig(slug, 'mos-gas-sensor-calibration-r0-flowchart',
    'MOS gas sensor calibration flowchart with burn in, clean air Rs and R0',
    'Diagram by Instrumentation Blog of the six calibration steps for an MQ sensor, with the MQ2 example of 98 kΩ in clean air divided by 9.8 giving R0 = 10 kΩ.',
    '6 Practical Calibration Steps', s.svg())

s = S(530, 'MOS gas sensor log log Rs/R0 curve through 200 ppm and 5000 ppm giving about 331 ppm at ratio 2.0')
s.head('MOS Gas Sensor Rs/R0 Log Log Curve Example', A2)
def PX_(ppm): return 120 + 200 * math.log10(ppm / 100)
def PY_(r): return 400 - 160 * math.log10(r / 0.1)
for d in (100, 1000, 10000):
    s.ln(PX_(d), 80, PX_(d), 400, '#e5e7eb', 1.5); lab(s, PX_(d), 424, str(d), INK, 'middle', 17)
for r, t in ((0.1, '0.1'), (1, '1'), (10, '10')):
    s.ln(120, PY_(r), 520, PY_(r), '#e5e7eb', 1.5); lab(s, 110, PY_(r) + 6, t, INK, 'end', 17)
s.ln(120, 80, 120, 400, INK, 2.5); s.ln(120, 400, 520, 400, INK, 2.5)
m = math.log10(0.6 / 2.5) / math.log10(25)
def curve(p): return 2.5 * (p / 200) ** m
s.ln(PX_(100), PY_(curve(100)), PX_(10000), PY_(curve(10000)), A, 3.5)
for p, r in ((200, 2.5), (5000, 0.6)): dot(s, PX_(p), PY_(r), A2, 7)
lab(s, PX_(200) + 12, PY_(2.5) - 14, '200 ppm, 2.5', A2, 'start', 17, 'bold')
lab(s, PX_(5000) - 8, PY_(0.6) + 30, '5000 ppm, 0.6', A2, 'end', 17, 'bold')
pm = 200 * (2.0 / 2.5) ** (1 / m)
s.ln(120, PY_(2.0), PX_(pm), PY_(2.0), RED, 2, '6 4'); s.ln(PX_(pm), PY_(2.0), PX_(pm), 400, RED, 2, '6 4')
dot(s, PX_(pm), PY_(2.0), RED, 6)
lab(s, 116, PY_(2.0) + 24, '2.0', RED, 'end', 17, 'bold')
bglab(s, PX_(pm) + 4, 380, '331', RED, 17)
lab(s, 320, 452, 'Gas, ppm (log scale)', INK, 'middle', 17, 'bold')
lab(s, 130, 70, 'Rs/R0 (log scale)', INK, 'start', 17, 'bold')
card(s, 540, 70, 240, ['m = log(0.24) ÷ log(25)', '= minus 0.4434', 'Rs = 40 kΩ, R0 = 20 kΩ', 'Ratio = 2.0', '*ppm = about 331'], A2, L, 17, 32, 'Worked example')
s.box(25, 470, 750, 48, ['Rs/R0 = A × ppm to the power m: a straight line on log log axes'], A, A2, '#ffffff', 17)
fig(slug, 'mos-gas-sensor-rs-r0-log-log-curve-infographic',
    'MOS gas sensor Rs/R0 log log curve showing ratio 2.0 equal to about 331 ppm',
    'Diagram by Instrumentation Blog of a log log sensitivity line through 200 ppm at 2.5 and 5000 ppm at 0.6, where a ratio of 2.0 gives about 331 ppm.',
    'Understanding Rs/R0 and Log Log Curves', s.svg())

# ================= 9. Vibration analysis with AI =================
slug = 'vibration-analysis-with-ai-for-predictive-maintenance'
A, A2, L = '#4338ca', '#312e81', '#eef2ff'

s = S(550, 'Vibration analysis with AI data pipeline from wireless sensor on bearing housing to edge, cloud and CMMS')
s.head('Vibration Analysis with AI Data Pipeline', A2)
rect(s, 70, 130, 180, 110, '#e0e7ff', A2, 2.5, 8)
for x in range(90, 240, 20): s.ln(x, 136, x, 234, '#a5b4fc', 2)
lab(s, 190, 282, 'Motor', A2, 'middle', 17, 'bold')
rect(s, 250, 162, 22, 46, '#c7d2fe', A2, 2, 2)
s.ln(272, 185, 340, 185, INK, 8)
circ(s, 400, 185, 58, '#e0e7ff', A2, 2.5); lab(s, 400, 191, 'Pump', A2, 'middle', 17, 'bold')
rect(s, 50, 240, 430, 16, '#9ca3af', GREY, 1.5, 0)
rect(s, 248, 136, 26, 22, RED, '#7f1d1d', 2, 3)
for r_ in (16, 28):
    path(s, f'M{261 - r_ * 0.7} {130 - r_ * 0.5} A {r_} {r_} 0 0 1 {261 + r_ * 0.7} {130 - r_ * 0.5}', 'none', RED, 2)
lab(s, 300, 96, 'Sensor on bearing housing', RED, 'start', 17, 'bold')
s.box(540, 120, 230, 100, ['Analyst', 'validates flagged', 'cases'], '#ffffff', A, size=17)
s.ar(120, 258, 120, 334, A2, 2.5, '6 4')
stg = [['Sensor', 'MEMS or piezo', 'wireless'], ['Edge', 'Pre processing', 'compression'], ['Cloud', 'Model inference', 'fleet analytics'], ['CMMS', 'Confirmed fault', 'work order']]
for i, t in enumerate(stg):
    x = 25 + i * 190
    s.box(x, 336, 170, 110, t, A if i == 3 else L, A2, '#ffffff' if i == 3 else A2, 17)
    if i < 3: s.ar(x + 170, 391, x + 188, 391)
s.pl([(490, 336), (490, 300), (655, 300), (655, 222)], A2, 2.5, True, '6 4')
bglab(s, 572, 306, 'flags', A2, 17)
s.box(25, 476, 750, 50, ['No model fixes a loose sensor: mount it rigidly near the bearing load zone'], '#ffffff', A2, size=17)
fig(slug, 'vibration-analysis-ai-sensor-edge-cloud-pipeline-diagram',
    'Vibration analysis with AI pipeline diagram: bearing sensor, edge, cloud model and CMMS work order',
    'Diagram by Instrumentation Blog of the monitoring chain: a wireless sensor on the bearing housing feeds edge processing, cloud model inference and an automatic CMMS work order.',
    'The Typical Hardware and Data Pipeline', s.svg())

s = S(520, 'AI vibration analysis flowchart from raw waveform to features, model, baseline check and work order')
s.head('AI Vibration Fault Detection Flowchart', A2)
s.box(200, 56, 400, 50, ['1. Raw vibration waveform'], L, A2, size=18)
s.pl([(330, 106), (330, 122), (205, 122), (205, 138)], A2, 2.5)
s.pl([(470, 106), (470, 122), (595, 122), (595, 138)], A2, 2.5)
s.box(30, 140, 350, 64, ['2a. Time domain features', 'RMS, kurtosis, crest factor'], '#ffffff', A2, size=17)
s.box(420, 140, 350, 64, ['2b. Frequency domain', 'FFT fault band energy'], '#ffffff', A2, size=17)
s.pl([(205, 204), (205, 220), (330, 220), (330, 236)], A2, 2.5)
s.pl([(595, 204), (595, 220), (470, 220), (470, 236)], A2, 2.5)
s.box(160, 238, 480, 64, ['3. Trained model', 'SVM, random forest, CNN or LSTM'], L, A2, size=17)
s.ar(400, 302, 400, 318)
s.dia(400, 368, 320, 96, ['Departs from', 'healthy baseline?'], '#fff7e6', A2, 17)
s.ar(560, 368, 588, 368); lab(s, 574, 356, 'No', RED, 'middle', 17, 'bold')
s.box(590, 338, 180, 60, ['Keep', 'monitoring'], '#ffffff', A2, size=17)
s.pl([(770, 368), (788, 368), (788, 81), (602, 81)], GREY, 2.5)
s.ar(400, 416, 400, 438); lab(s, 412, 432, 'Yes', GREEN, 'start', 17, 'bold')
s.box(140, 440, 520, 64, ['4. Classify fault type and severity', 'Analyst validates, then a CMMS work order'], A, A2, '#ffffff', 17)
fig(slug, 'vibration-analysis-ai-fault-detection-flowchart',
    'Vibration analysis with AI flowchart: feature extraction, model, baseline check and fault classification',
    'Diagram by Instrumentation Blog of AI interpretation: time and frequency features feed a trained model, and a departure from the healthy baseline is classified and validated.',
    'How AI Changes the Interpretation Step', s.svg())

s = S(590, 'Vibration spectrum fault frequencies: 1x unbalance, 2x misalignment, gear mesh and four bearing frequencies')
s.head('Vibration Spectrum Fault Frequencies Guide', A2)
bx = 80; base = 290
def ox(o): return bx + o * 85
s.ln(bx, 70, bx, base, INK, 2.5); s.ar(bx, base, 770, base, INK, 2.5)
lab(s, bx + 10, 74, 'Amplitude', INK, 'start', 17, 'bold')
pk = [(0.4, 50, 'FTF', '#0d9488'), (1, 170, '1x', RED), (2, 110, '2x', '#ea580c'), (2.6, 60, 'BSF', '#0d9488'),
      (3.6, 90, 'BPFO', A), (5.4, 75, 'BPFI', A), (7.5, 120, 'GMF', '#a16207')]
for o, h, t, c in pk:
    x = ox(o)
    s.raw(f'<polygon points="{x - 9},{base} {x},{base - h} {x + 9},{base}" fill="{c}" stroke="{c}" stroke-width="1"/>')
    lab(s, x, base - h - 10, t, c, 'middle', 17, 'bold')
s.pl([(bx, base)] + [(bx + i * 7, base - 6 - 4 * math.sin(i * 1.7) ** 2) for i in range(1, 97)], '#9ca3af', 1.5, False)
lab(s, 420, 318, 'Frequency, multiples of running speed (schematic)', INK, 'middle', 17)
table(s, 25, 340, [(330, 'Spectrum peak'), (420, 'Points to')],
      [['1x running speed', 'Unbalance'], ['2x running speed', 'Misalignment'], ['Gear mesh (GMF)', 'Gear tooth wear'],
       ['BPFO and BPFI', 'Outer race and inner race defect'], ['BSF and FTF', 'Ball spin and cage (train) defect']], A, A2, L, 40, 17)
fig(slug, 'vibration-analysis-spectrum-fault-frequencies-infographic',
    'Vibration analysis spectrum chart of 1x unbalance, 2x misalignment, gear mesh and bearing fault frequencies',
    'Diagram by Instrumentation Blog of a vibration spectrum: 1x points to unbalance, 2x to misalignment, gear mesh to tooth wear, and BPFO, BPFI, BSF and FTF to bearing parts.',
    'Why Vibration Reveals a Fault So Early', s.svg())

# ================= 10. Power quality analyzer =================
slug = 'power-quality-analyzer-guide'
A, A2, L = '#1d4ed8', '#1e3a8a', '#eff6ff'

s = S(560, 'Power quality analyzer three phase connection with voltage leads on L1, L2, L3, N and CT clamps toward the load')
s.head('Power Quality Analyzer Connection Diagram', A2)
ys = {'L1': 100, 'L2': 140, 'L3': 180, 'N': 220}
cols_ = {'L1': '#92400e', 'L2': INK, 'L3': GREY, 'N': '#2563eb'}
for k, y in ys.items():
    s.ln(70, y, 720, y, cols_[k], 4)
    lab(s, 60, y + 6, k, cols_[k], 'end', 18, 'bold')
s.ar(720, 160, 770, 160, INK, 3)
lab(s, 750, 250, 'Load', INK, 'middle', 18, 'bold')
lab(s, 110, 250, 'Supply', INK, 'middle', 18, 'bold')
for i, (k, y) in enumerate(ys.items()):
    x = 260 + i * 22
    dot(s, x, y, A, 6); s.ln(x, y, x, 330, A, 2.5)
for i, k in enumerate(('L1', 'L2', 'L3')):
    x = 520 + i * 44; y = ys[k]
    s.raw(f'<ellipse cx="{x}" cy="{y}" rx="13" ry="17" fill="none" stroke="{RED}" stroke-width="4"/>')
    s.ln(x, y + 17, x, 330, RED, 2, '5 4')
s.ar(500, 74, 620, 74, RED, 2.5)
lab(s, 480, 80, 'Clamp arrow toward load', RED, 'end', 17, 'bold')
lab(s, 244, 290, 'Voltage leads', A2, 'end', 17, 'bold')
lab(s, 626, 290, 'CT clamps', RED, 'start', 17, 'bold')
s.box(200, 330, 440, 70, ['Power quality analyzer', 'Check the vector screen before start'], L, A2, size=17)
s.box(25, 422, 750, 112, ['Each clamp surrounds one conductor only', 'A reversed clamp makes that phase read negative kW',
                          'Never open the secondary of a running protection CT'], '#ffffff', A2, size=17, bold_first=False)
fig(slug, 'power-quality-analyzer-ct-clamp-connection-diagram',
    'Power quality analyzer connection diagram with voltage leads and CT clamps on a three phase supply',
    'Diagram by Instrumentation Blog of a three phase hook up: voltage leads on L1, L2, L3 and N, one CT clamp per phase with its arrow pointing toward the load.',
    'Connecting Voltage Leads and CT Clamps Safely', s.svg())

s = S(650, 'Power quality survey flowchart in seven steps with a wiring check before recording')
s.head('Power Quality Survey 7 Steps Flowchart', A2)
pq = [['1. Define the complaint', 'Symptom, equipment and when it occurs'], ['2. Collect site data', 'Wiring, voltage, CT ratios, load hours'],
      ['3. Choose the point', 'Start at the PCC, then move to the load'], ['4. Connect and verify', 'Leads, clamps, rotation and kW sign']]
for i, t in enumerate(pq):
    y = 56 + i * 68
    s.box(30, y, 380, 52, t, L, A2, size=17)
    s.ar(220, y + 52, 220, y + 66 if i < 3 else y + 70)
s.dia(220, 374, 300, 92, ['Vectors fan shaped', 'and kW positive?'], '#fff7e6', A2, 17)
s.ar(370, 374, 478, 374); lab(s, 424, 364, 'No', RED, 'middle', 17, 'bold')
s.box(480, 344, 290, 60, ['Fix lead or clamp', 'check CT ratio setting'], '#fff1f2', RED, size=17)
s.pl([(625, 344), (625, 286), (412, 286)], RED, 2.5)
s.ar(220, 420, 220, 436); lab(s, 232, 432, 'Yes', GREEN, 'start', 17, 'bold')
pq2 = [['5. Set thresholds', 'Sag, swell, transient, 10 min trend'], ['6. Record a full cycle', 'At least one week, all shifts'], ['7. Analyse and report', 'Match events with logs and limits']]
for i, t in enumerate(pq2):
    y = 438 + i * 68
    s.box(30, y, 380, 52, t, A if i == 2 else L, A2, '#ffffff' if i == 2 else A2, 17)
    if i < 2: s.ar(220, y + 52, 220, y + 66)
s.box(480, 450, 290, 130, ['Reading the result', 'Voltage and current fall', 'together: cause upstream.', 'Voltage drops, current rises:', 'load inside the plant'], '#ffffff', A2, size=17)
fig(slug, 'power-quality-analyzer-survey-steps-flowchart',
    'Power quality analyzer survey flowchart in seven steps with a vector and kW sign check',
    'Diagram by Instrumentation Blog of a seven step power quality survey: define the complaint, collect data, connect and verify the vectors, set thresholds and record one week.',
    '7 Steps for a Power Quality Survey', s.svg())

s = S(520, 'Power quality analyzer harmonic spectrum example with THD 33.44 percent and true RMS 105.44 A')
s.head('Power Quality Analyzer Current THD Example', A2)
hb_ = [('I1', 100), ('I5', 30), ('I7', 12), ('I11', 7), ('I13', 5)]
s.ln(90, 100, 90, 380, INK, 2.5); s.ln(90, 380, 470, 380, INK, 2.5)
lab(s, 100, 80, 'Current, A', INK, 'start', 17, 'bold')
for i, (t, v) in enumerate(hb_):
    x = 140 + i * 70; h = v * 2.6
    rect(s, x - 25, 380 - h, 50, h, A if i == 0 else '#f59e0b', A2 if i == 0 else '#b45309', 2, 0)
    lab(s, x, 372 - h, f'{v} A', INK, 'middle', 17, 'bold')
    lab(s, x, 404, t, A2, 'middle', 17, 'bold')
card(s, 490, 70, 285, ['Sum of squares', '900 + 144 + 49 + 25', '= 1118, √1118 = 33.44 A', '*THD = 33.44 %', '*True RMS = 105.44 A'], A2, L, 18, 32, '6 pulse drive feeder')
s.box(25, 426, 750, 78, ['THD = √(I5² + I7² + I11² + I13²) ÷ I1 × 100', 'True RMS = √(10000 + 1118) = 105.44 A'], L, A2, size=18, bold_first=False)
fig(slug, 'power-quality-analyzer-current-thd-harmonics-infographic',
    'Current THD from harmonic spectrum: 33.44 percent THD and 105.44 A true RMS',
    'Diagram by Instrumentation Blog of a 6 pulse drive feeder spectrum with I1 100 A, I5 30 A, I7 12 A, I11 7 A and I13 5 A giving 33.44 percent THD.',
    'Current THD and True RMS Formula', s.svg())

main()
