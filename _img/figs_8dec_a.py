import sys, math; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'
RED = '#dc2626'
GREEN = '#15803d'

def dot(s, x, y, c='#1a2b4a', r=5): s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def rect(s, x, y, w, h, fill='#ffffff', stroke='#1a2b4a', sw=2.5, rx=0):
    s.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def circ(s, x, y, r, fill='#ffffff', stroke='#1a2b4a', sw=2.5):
    s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def ground(s, x, y, c='#1a2b4a'):
    s.ln(x - 18, y, x + 18, y, c, 3); s.ln(x - 11, y + 8, x + 11, y + 8, c, 3); s.ln(x - 4, y + 16, x + 4, y + 16, c, 3)
def card(s, x, y, w, h, big, lines, c, fill='#ffffff', bsize=26):
    rect(s, x, y, w, h, fill, c, 2.5, 10)
    s.t(x + w / 2, y + 38, big, bsize, c, 'bold')
    for i, ln in enumerate(lines): s.t(x + w / 2, y + 68 + i * 23, ln, 17, '#1a2b4a')
def lab(s, x, y, a, b, c, anchor='middle'):
    s.t(x, y, a, 18, c, 'bold', anchor)
    if b: s.t(x, y + 22, b, 17, GREY, 'normal', anchor)

# ================= 1. HX711 =================
slug = 'hx711-load-cell-amplifier'
A, A2, L = '#0f766e', '#134e4a', '#ccfbf1'

s = S(540, 'Load cell Wheatstone bridge wired to HX711 E plus, E minus, A plus, A minus and DT, SCK to a microcontroller')
s.head('Wiring a Load Cell Bridge to the HX711', A2)
T, B, Lx, Rx, C = (190, 160), (190, 430), (70, 295), (310, 295), 190
s.pl([T, Rx, B, Lx, T], A2, 2.5, False)
for (x1, y1), (x2, y2) in [(T, Rx), (Rx, B), (B, Lx), (Lx, T)]:
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
    s.raw(f'<rect x="{mx-24}" y="{my-9}" width="48" height="18" fill="{L}" stroke="{A2}" stroke-width="2.5" transform="rotate({ang:.1f} {mx} {my})"/>')
for p in (T, B, Lx, Rx): dot(s, p[0], p[1], A2)
s.t(190, 300, 'Strain', 17, A2, 'bold'); s.t(190, 322, 'gauges', 17, A2, 'bold')
rect(s, 440, 90, 150, 370, L, A2, 3, 8)
s.t(515, 260, 'HX711', 22, A2, 'bold'); s.t(515, 285, '24 bit ADC', 17, A2); s.t(515, 308, 'gain 128', 17, A2)
pins = [(110, 'A minus', '#9ca3af', 'White'), (160, 'E+', RED, 'Red'), (295, 'A+', '#16a34a', 'Green'), (430, 'E minus', '#111827', 'Black')]
for y, nm, col, cname in pins: s.t(448, y + 6, nm, 17, A2, 'bold', 'start')
s.pl([Lx, (70, 110), (440, 110)], '#9ca3af', 3.5, False); s.t(250, 100, 'White', 17, GREY, 'bold')
s.pl([T, (440, 160)], RED, 3.5, False); s.t(330, 150, 'Red', 17, RED, 'bold')
s.pl([Rx, (440, 295)], '#16a34a', 3.5, False); s.t(375, 285, 'Green', 17, '#16a34a', 'bold')
s.pl([B, (440, 430)], '#111827', 3.5, False); s.t(330, 420, 'Black', 17, '#111827', 'bold')
rect(s, 650, 170, 130, 200, '#ffffff', A2, 3, 8)
s.t(715, 255, 'MCU', 20, A2, 'bold'); s.t(715, 280, 'Arduino', 17, GREY); s.t(715, 302, 'or ESP32', 17, GREY)
s.ar(590, 220, 648, 220, A); s.t(620, 210, 'DT', 17, A2, 'bold')
s.ar(648, 330, 592, 330, A); s.t(620, 320, 'SCK', 17, A2, 'bold')
s.t(190, 475, 'Load cell full bridge', 18, A2, 'bold')
s.t(400, 520, 'If the reading falls with load, swap A+ and A minus', 17, GREY)
fig(slug, 'hx711-load-cell-bridge-wiring-diagram',
    'HX711 wiring diagram with load cell red, black, white and green wires and DT, SCK pins',
    'Diagram by Instrumentation Blog of a full bridge load cell wired to the HX711 E plus, E minus, A plus and A minus pins, with DT and SCK going to a microcontroller.',
    'Wiring a Load Cell to the HX711', s.svg())

s = S(560, 'Six step HX711 calibration flowchart with tare and known weight worked example')
s.head('6 Steps to Calibrate an HX711 Scale', A2)
steps = [['1. Mount the cell', 'one end fixed, other free'], ['2. Wire the bridge', 'E+, E minus, A+, A minus'], ['3. Read raw values', 'empty platform counts'],
         ['4. Tare the scale', 'store empty reading as offset'], ['5. Apply a known weight', 'record the new reading'], ['6. Compute the factor', '(reading minus offset) ÷ mass']]
for i, ln in enumerate(steps):
    y = 62 + i * 80
    s.box(40, y, 360, 60, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 5: s.ar(220, y + 60, 220, y + 78, A2)
s.box(440, 62, 330, 460, ['Worked example', 'Empty platform: 84200', '1000 g mass: 513700', '', 'Factor = (513700 minus', '84200) ÷ 1000', '= 429.5 counts per g', '',
                          'Parcel reads 342000', 'Weight = (342000 minus', '84200) ÷ 429.5', '= 600.2 g, shows 600 g'], '#ffffff', A, size=17)
fig(slug, 'hx711-tare-and-calibration-steps-flowchart',
    'HX711 calibration steps flowchart with tare offset and calibration factor example',
    'Diagram by Instrumentation Blog of the six HX711 setup steps, from mounting and tare to the calibration factor, with the 1000 g reference example giving 429.5 counts per gram.',
    '6 Simple Steps to Set Up and Calibrate', s.svg())

s = S(520, 'HX711 counts formula card with 5 kg load cell example and gain options table')
s.head('HX711 Bridge Output and Counts', A2)
s.box(40, 60, 430, 140, ['Formulas', 'V = S × Vexc × Load ÷ Capacity', 'FS = 0.5 × AVDD ÷ Gain', 'Counts = V ÷ FS × 2^23'], L, A2, size=18)
s.box(40, 220, 430, 190, ['Example: 5 kg cell, 1 mV/V', 'Vexc 5 V, load 2 kg, gain 128', 'V = 1 × 5 × 2 ÷ 5 = 2.000 mV', 'FS = 2500 ÷ 128 = 19.53 mV', 'Counts = 858993',
                          'Factor = 429.50 counts per g'], '#ffffff', A, size=17)
for i, (g, ch, fs, p) in enumerate([('Gain 128', 'Channel A', '±20 mV', '25'), ('Gain 64', 'Channel A', '±40 mV', '27'), ('Gain 32', 'Channel B', '±80 mV', '26')]):
    s.box(500, 60 + i * 118, 270, 100, [g, ch + ', ' + fs, p + ' PD_SCK pulses'], L if i == 0 else '#ffffff', A2, size=17)
s.box(40, 430, 730, 60, ['24 bit output, 10 or 80 SPS, 50 nV rms noise at gain 128 and 10 SPS'], '#ffffff', A2, size=17, bold_first=False)
fig(slug, 'hx711-counts-formula-and-gain-infographic',
    'HX711 counts formula with 5 kg load cell example and gain 128, 64, 32 ranges',
    'Diagram by Instrumentation Blog of the HX711 bridge output and counts formula, worked for a 5 kg, 1 mV/V cell at 2 kg giving 858993 counts, with the three gain settings.',
    'Bridge Output and Counts Formula', s.svg())

# ================= 2. Ultrasonic flow meter troubleshooting =================
slug = 'ultrasonic-flow-meter-troubleshooting'
A, A2, L = '#1d4ed8', '#1e3a8a', '#dbeafe'

s = S(500, 'Transit time clamp on meter with two transducers and Doppler meter reflecting from particles')
s.head('Transit Time vs Doppler Ultrasonic Meters', A2)
s.t(60, 68, 'Transit time: two transducers, clean liquid', 18, A, 'bold', 'start')
for y0 in (110, 330):
    rect(s, 60, y0, 680, 90, L, L, 0)
    s.ln(60, y0, 740, y0, A2, 4); s.ln(60, y0 + 90, 740, y0 + 90, A2, 4)
    s.ar(80, y0 + 45, 170, y0 + 45, A2); s.t(125, y0 + 35, 'Flow', 17, A2, 'bold')
rect(s, 230, 80, 60, 28, '#ffffff', A2, 2.5, 4); s.t(260, 100, 'A', 17, A2, 'bold')
rect(s, 530, 202, 60, 28, '#ffffff', A2, 2.5, 4); s.t(560, 222, 'B', 17, A2, 'bold')
s.ar(252, 113, 548, 196, A, 2.5); s.ar(568, 197, 272, 114, RED, 2.5, '7 5')
s.t(220, 100, 'Transducer A', 17, A2, 'bold', 'end'); s.t(600, 222, 'Transducer B', 17, A2, 'bold', 'start')
s.t(400, 262, 'Time with flow (solid) is shorter than against flow (dashed)', 17, GREY)
s.t(60, 300, 'Doppler: one transducer, needs particles or bubbles', 18, '#7c3aed', 'bold', 'start')
rect(s, 600, 302, 60, 26, '#ffffff', A2, 2.5, 4); s.t(670, 320, 'Transducer', 17, A2, 'bold', 'start')
for px, py in [(300, 360), (360, 395), (430, 352), (470, 398), (520, 372), (250, 400), (660, 360), (700, 395), (330, 340)]: dot(s, px, py, '#7c3aed', 6)
s.ar(615, 332, 525, 366, '#7c3aed', 2.5); s.ar(530, 378, 640, 334, RED, 2.5, '7 5')
s.t(400, 462, 'Frequency shift of the echo is proportional to velocity', 17, GREY)
fig(slug, 'ultrasonic-flow-meter-troubleshooting-transit-time-vs-doppler-diagram',
    'transit time and Doppler ultrasonic flow meter measuring paths in a pipe',
    'Diagram by Instrumentation Blog comparing a transit time meter timing pulses between two transducers with a Doppler meter reading echoes from particles or bubbles.',
    'Transit Time vs Doppler: Which Faults Apply to Which Type', s.svg())

s = S(620, 'Ultrasonic flow meter troubleshooting decision flowchart starting with signal quality')
s.head('Ultrasonic Flow Meter Fault Finding Flow', A2)
s.box(90, 52, 280, 50, ['Reading looks wrong'], L, A2, size=18)
s.ar(230, 102, 230, 118, A2)
ds = [(170, ['Signal quality', '60% or more?'], 'No', 'Yes', ['Faults 1 and 2: check', 'full pipe, gas, couplant,', 'pipe data and cable']),
      (310, ['Zero reading', 'with flow?'], 'Yes', 'No', ['Fault 4: zero again at', 'true zero flow, lower the', 'cutoff, swap A and B']),
      (450, ['Steady error', '5 to 25%?'], 'Yes', 'No', ['Fault 3: measure OD,', 'wall, material, sound', 'speed, straight runs'])]
for cy, txt, side, down, act in ds:
    s.dia(230, cy, 250, 104, txt, '#fff7e6', A2, 17)
    s.ar(355, cy, 438, cy, A2); s.t(396, cy - 10, side, 17, A2, 'bold')
    s.box(440, cy - 50, 330, 100, act, '#ffffff', A, size=17)
    s.ar(230, cy + 52, 230, cy + 86, A2); s.t(250, cy + 75, down, 17, A2, 'bold', 'start')
s.box(40, 536, 720, 64, ['Faults 5 to 7: noisy or drifting', 'check 10D upstream, temperature input, pipe wall scale'], L, A2, size=17)
fig(slug, 'ultrasonic-flow-meter-troubleshooting-decision-flowchart',
    'ultrasonic flow meter troubleshooting flowchart from signal quality to span and zero faults',
    'Diagram by Instrumentation Blog of a fault finding path that checks signal quality first, then zero reading with flow, then steady span error before noisy or drifting faults.',
    '7 Common Faults: Symptoms, Causes and Fixes', s.svg())

s = S(500, 'Key commissioning numbers for ultrasonic flow meters: signal quality, straight runs, couplant, loop check')
s.head('Commissioning Numbers to Check', A2)
cards = [('60 to 100%', ['acceptable signal quality,', 'below 60% is unreliable']), ('10D / 5D', ['minimum straight pipe', 'upstream and downstream']),
         ('20D', ['upstream after a', 'partially open valve']), ('50D', ['upstream after a pump', 'per Fault 5 fixes']),
         ('Above 80%', ['signal quality expected', 'after fresh couplant']), ('4 and 20 mA', ['loop check at zero and', 'full scale flow'])]
for i, (big, lines) in enumerate(cards):
    x = 40 + (i % 2) * 370; y = 60 + (i // 2) * 140
    card(s, x, y, 350, 122, big, lines, A if i % 2 == 0 else A2, L if i in (0, 3, 4) else '#ffffff')
fig(slug, 'ultrasonic-flow-meter-troubleshooting-commissioning-infographic',
    'ultrasonic flow meter commissioning numbers for signal quality, straight runs and loop check',
    'Diagram by Instrumentation Blog of the key commissioning figures for ultrasonic flow meters, including 60 percent signal quality, 10D and 5D straight runs and the loop check.',
    'Commissioning Checklist for Ultrasonic Flow Meters', s.svg())

# ================= 3. 74HC595 shift register =================
slug = '74hc595-shift-register'
A, A2, L = '#7c3aed', '#4c1d95', '#ede9fe'

s = S(530, 'Two 74HC595 chips daisy chained: QH prime of chip 1 to SER of chip 2 with shared SRCLK and RCLK')
s.head('Daisy Chaining Two 74HC595 Chips', A2)
rect(s, 30, 210, 120, 150, '#ffffff', A2, 3, 8); s.t(90, 200, 'MCU', 20, A2, 'bold')
s.t(140, 236, 'Data', 17, A2, 'normal', 'end'); s.t(140, 296, 'Shift', 17, A2, 'normal', 'end'); s.t(140, 346, 'Latch', 17, A2, 'normal', 'end')
for x0, nm, ol in ((250, 'Chip 1', 'Outputs 1 to 8'), (560, 'Chip 2', 'Outputs 9 to 16')):
    rect(s, x0, 200, 180, 170, L, A2, 3, 8)
    s.t(x0 + 120, 270, nm, 18, A2, 'bold')
    s.t(x0 + 8, 236, 'SER', 17, A2, 'bold', 'start'); s.t(x0 + 8, 296, 'SRCLK', 17, A2, 'bold', 'start'); s.t(x0 + 8, 346, 'RCLK', 17, A2, 'bold', 'start')
    for k in range(8):
        lx = x0 + 20 + k * 20
        s.ln(lx, 200, lx, 160, A2, 2); circ(s, lx, 150, 9, '#fde68a', A2, 2)
    s.t(x0 + 90, 120, ol, 17, A2, 'bold')
s.t(422, 326, 'QH prime', 17, A2, 'bold', 'end')
s.ar(150, 230, 248, 230, A2)
s.ar(150, 290, 248, 290, A2); dot(s, 200, 290, A2)
s.ar(150, 340, 248, 340, '#0e7490'); dot(s, 175, 340, '#0e7490')
s.pl([(200, 290), (200, 420), (510, 420), (510, 290), (558, 290)], A2)
s.pl([(175, 340), (175, 460), (530, 460), (530, 340), (558, 340)], '#0e7490')
s.pl([(430, 320), (480, 320), (480, 230), (558, 230)], RED)
s.t(355, 412, 'shared shift clock', 17, A2); s.t(355, 452, 'shared latch clock', 17, '#0e7490')
s.t(400, 505, 'Clock in 16 bits, then one RCLK pulse updates all 16 outputs', 17, GREY)
fig(slug, '74hc595-shift-register-daisy-chain-wiring-diagram',
    '74HC595 shift register daisy chain wiring with QH prime to SER and shared clocks',
    'Diagram by Instrumentation Blog of two 74HC595 chips chained from one microcontroller, with QH prime feeding the next SER and both clocks shared to give 16 outputs.',
    'Daisy Chaining the 74HC595 Shift Register', s.svg())

s = S(520, 'Flowchart of how data moves through the 74HC595 from SER through SRCLK pulses to RCLK latch')
s.head('How Data Moves Through the 74HC595', A2)
steps = [['1. Set SER', 'place the next bit on data'], ['2. Pulse SRCLK', 'bit shifts in, others move on'], ['3. Repeat 8 times', 'full byte in shift register'],
         ['4. Pulse RCLK', 'byte copied to output latch'], ['5. Outputs update', 'QA to QH change together']]
for i, ln in enumerate(steps):
    y = 60 + i * 88
    s.box(40, y, 360, 64, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 4: s.ar(220, y + 64, 220, y + 86, A2)
s.pl([(400, 180), (440, 180), (440, 92), (402, 92)], A, 2.5, True, '7 5'); s.t(450, 130, 'next', 17, A, 'bold', 'start'); s.t(450, 152, 'bit', 17, A, 'bold', 'start')
s.box(490, 60, 280, 150, ['Bit order', 'first bit sent ends', 'on QH, last bit sent', 'sits on QA'], '#ffffff', A, size=17)
s.box(490, 230, 280, 130, ['OE, active low', 'tie to ground, or', 'PWM to dim LEDs'], L, A2, size=17)
s.box(490, 380, 280, 120, ['SRCLR, active low', 'clears the register;', 'tie to VCC normally'], '#ffffff', A2, size=17)
fig(slug, '74hc595-shift-register-data-flow-flowchart',
    '74HC595 data flow steps from SER and SRCLK pulses to RCLK latch and outputs',
    'Diagram by Instrumentation Blog of how bits enter the 74HC595 on each SRCLK edge and reach outputs QA to QH together after one RCLK latch pulse.',
    'How Data Moves Through the Chip', s.svg())

s = S(520, '74HC595 update time and current formulas with 3 chip example and 70 mA chip limit bar chart')
s.head('74HC595 Update Time and Current Check', A2)
s.box(40, 60, 360, 150, ['Formulas', 'Bits = 8 × number of chips', 'Time ≈ bits ÷ clock', 'Current = outputs on × mA each'], L, A2, size=17)
s.box(40, 230, 360, 120, ['Example: 3 chips', '24 outputs at 1 MHz', 'update ≈ 24 µs plus latch'], '#ffffff', A, size=17)
s.box(40, 370, 360, 120, ['Datasheet limits', 'about 35 mA per output', '70 mA per supply or ground pin'], '#ffffff', A2, size=17)
s.t(600, 80, 'Current per chip, 8 LEDs on', 18, A2, 'bold')
base, top = 460, 140; sc = (base - top) / 90
s.ln(450, base, 760, base, A2, 2.5); s.ln(450, top, 450, base, A2, 2.5)
for v in (0, 30, 60, 90): s.t(440, base - v * sc + 6, str(v), 17, GREY, 'normal', 'end')
for x0, v, col, l1, l2 in ((500, 80, RED, '10 mA each', '80 mA'), (640, 40, GREEN, '5 mA each', '40 mA')):
    rect(s, x0, base - v * sc, 90, v * sc, col, col, 0)
    s.t(x0 + 45, base - v * sc - 10, l2, 18, col, 'bold'); s.t(x0 + 45, base + 24, l1, 17, A2)
y70 = base - 70 * sc
s.ln(455, y70, 760, y70, A2, 2.5, '8 5'); s.t(760, y70 - 8, '70 mA limit', 17, A2, 'bold', 'end')
fig(slug, '74hc595-shift-register-current-limit-infographic',
    '74HC595 shift register update time and current limit with 80 mA versus 70 mA example',
    'Diagram by Instrumentation Blog of the 74HC595 update time and current formulas, showing 3 chips updating in about 24 µs and 8 LEDs at 10 mA exceeding the 70 mA limit.',
    'Update Time and Current Formula', s.svg())

# ================= 4. Capacitance level measurement =================
slug = 'capacitance-level-measurement'
A, A2, L = '#c2410c', '#7c2d12', '#ffedd5'

s = S(580, 'Capacitance level probe in a metal tank: probe rod and tank wall as electrodes, liquid as dielectric')
s.head('Capacitance Level Probe in a Metal Tank', A2)
rect(s, 200, 130, 280, 390, '#ffffff', A2, 3, 6)
rect(s, 203, 320, 274, 197, '#fed7aa', '#fed7aa', 0); s.ln(203, 320, 477, 320, A, 3)
rect(s, 300, 78, 80, 50, L, A2, 2.5, 6); s.t(340, 109, 'RF', 18, A2, 'bold')
s.ln(340, 128, 340, 490, '#6b7280', 9)
s.t(290, 92, 'RF capacitance', 18, A2, 'bold', 'end'); s.t(290, 114, 'transmitter', 17, GREY, 'normal', 'end')
s.t(410, 230, 'Air', 18, A2, 'bold'); s.t(410, 252, 'K about 1', 17, GREY)
s.ln(346, 190, 512, 190, GREY, 2); lab(s, 520, 186, 'Probe rod', 'electrode 1', A2, 'start')
s.ln(482, 290, 512, 290, GREY, 2); lab(s, 520, 286, 'Metal tank wall', 'electrode 2', A2, 'start')
s.ln(440, 420, 512, 420, GREY, 2); lab(s, 520, 416, 'Process liquid', 'dielectric, higher K', A2, 'start')
s.box(20, 200, 165, 90, ['Empty tank', 'low C'], '#ffffff', A2, size=17)
s.ar(102, 292, 102, 336, A)
s.box(20, 340, 165, 90, ['Level rising', 'higher C'], L, A2, size=17)
s.t(400, 556, 'Output: relay for point level, proportional signal for continuous level', 17, GREY)
fig(slug, 'capacitance-level-measurement-probe-and-tank-diagram',
    'capacitance level measurement probe in a metal tank with liquid as the dielectric',
    'Diagram by Instrumentation Blog of a capacitance level probe where the rod and metal tank wall form a capacitor and the rising liquid raises the capacitance.',
    'Basic Measuring Principle of Capacitance Level Measurement', s.svg())

s = S(550, 'Flowchart to choose proximity, conductive or non conductive capacitance level measurement')
s.head('Which Capacitance Method Applies?', A2)
s.box(250, 52, 300, 50, ['Material in the tank'], L, A2, size=18)
s.ar(400, 102, 400, 133, A2)
s.dia(400, 190, 260, 110, ['Can the probe', 'touch the material?'], '#fff7e6', A2, 17)
s.ar(530, 190, 568, 190, A2); s.t(549, 178, 'No', 17, A2, 'bold')
s.box(570, 130, 210, 120, ['Proximity', 'flat plate parallel', 'to the surface, gap', 'changes, non linear'], '#ffffff', A, size=17)
s.ar(400, 245, 400, 292, A2); s.t(412, 275, 'Yes', 17, A2, 'bold', 'start')
s.dia(400, 350, 260, 110, ['Conductivity above', '10 µS/cm?'], '#fff7e6', A2, 17)
s.ar(270, 350, 232, 350, A2); s.t(251, 338, 'Yes', 17, A2, 'bold')
s.box(20, 290, 210, 120, ['Conductive', 'insulated probe,', 'liquid is ground', 'plate, higher output'], L, A, size=17)
s.ar(530, 350, 568, 350, A2); s.t(549, 338, 'No', 17, A2, 'bold')
s.box(570, 290, 210, 120, ['Non conductive', 'tank wall is the', 'ground plate, area', 'changes, linear'], '#ffffff', A, size=17)
s.box(20, 440, 760, 80, ['Warning', 'a bare probe touching a conductive liquid acts like a switch'], '#fff1f2', RED, size=17)
fig(slug, 'capacitance-level-measurement-method-selection-flowchart',
    'flowchart choosing proximity, conductive or non conductive capacitance level sensor',
    'Diagram by Instrumentation Blog of how to pick a capacitance level method: proximity when the probe cannot touch, then conductive or non conductive by the 10 µS/cm limit.',
    'Types of Capacitance Level Measurement Applications', s.svg())

s = S(560, 'Capacitance equation C = 0.225 K A divided by D with the three factors and dielectric constants')
s.head('The Capacitance Equation for Level Probes', A2)
s.box(40, 58, 720, 110, ['C = 0.225 K (A ÷ D)', 'C in pF, K dielectric constant,', 'A plate area in square inches, D gap in inches'], L, A2, size=18)
for i, ln in enumerate([['Higher K', 'material replaces air,', 'C increases'], ['Larger area A', 'bigger probe surface,', 'C increases'], ['Smaller gap D', 'electrodes closer,', 'C increases']]):
    s.box(40 + i * 245, 190, 230, 110, ln, '#ffffff', A, size=17)
s.t(400, 345, 'Dielectric constant K', 20, A2, 'bold')
x0, k = 220, 45
s.ln(x0, 360, x0, 510, A2, 2.5); s.ln(x0, 510, x0 + 12 * k, 510, A2, 2.5)
for v in (0, 2, 4, 6, 8, 10, 12): s.t(x0 + v * k, 534, str(v), 17, GREY)
for i, (nm, v) in enumerate([('Air', 1), ('Hydrocarbon', 10)]):
    y = 370 + i * 54
    rect(s, x0, y, v * k, 36, A if i else '#fdba74', A2, 2, 0)
    s.t(x0 - 10, y + 25, nm, 18, A2, 'bold', 'end'); s.t(x0 + v * k + 10, y + 25, 'about ' + str(v), 17, A2, 'normal', 'start')
s.ln(x0 + 2 * k, 466, x0 + 2 * k, 510, RED, 2.5, '7 5'); s.t(x0 + 2 * k + 10, 494, 'sensors need K above about 1.5 to 2', 17, RED, 'normal', 'start')
fig(slug, 'capacitance-level-measurement-equation-infographic',
    'capacitance equation C equals 0.225 K A over D with dielectric constant values',
    'Diagram by Instrumentation Blog of the capacitance equation C = 0.225 K (A ÷ D), the three factors that raise capacitance and the dielectric constants of air and a hydrocarbon.',
    'Capacitance Measurement Equation', s.svg())

# ================= 5. EtherNet IP =================
slug = 'ethernet-ip-protocol-cip-object-model-device-profile'
A, A2, L = '#15803d', '#14532d', '#dcfce7'

s = S(570, 'CIP object model tree with Identity and Assembly classes, instances, attributes and service codes')
s.head('CIP Object Model: Class, Instance, Attribute', A2)
s.box(290, 52, 220, 50, ['EtherNet/IP device'], L, A2, size=18)
s.pl([(400, 102), (400, 118), (200, 118), (200, 138)], A2); s.pl([(400, 118), (600, 118), (600, 138)], A2)
s.box(60, 140, 280, 56, ['Class 1: Identity'], '#ffffff', A, size=18)
s.box(460, 140, 280, 56, ['Class 4: Assembly'], '#ffffff', A, size=18)
s.ar(200, 196, 200, 228, A2); s.box(110, 230, 180, 56, ['Instance 1'], L, A2, size=17)
s.pl([(600, 196), (600, 212), (515, 212), (515, 228)], A2); s.pl([(600, 212), (685, 212), (685, 228)], A2)
s.box(440, 230, 150, 66, ['Instance 1', 'input'], L, A2, size=17); s.box(610, 230, 150, 66, ['Instance 2', 'output'], L, A2, size=17)
s.ar(200, 286, 200, 318, A2); s.ar(515, 296, 515, 318, A2); s.ar(685, 296, 685, 318, A2)
s.box(40, 320, 320, 110, ['Attr 1: Vendor ID  @1/1/1', 'Attr 2: Device Type  @1/1/2', 'Attr 7: Product Name  @1/1/7'], '#ffffff', A2, size=17, bold_first=False)
s.box(440, 320, 150, 110, ['Attr 3', 'input data', '@4/1/3'], '#ffffff', A2, size=17)
s.box(610, 320, 150, 110, ['Attr 3', 'output data', '@4/2/3'], '#ffffff', A2, size=17)
s.t(400, 465, 'Service codes', 18, A2, 'bold')
for i, (c, nm) in enumerate([('0x0E', 'Get_Attribute_Single'), ('0x10', 'Set_Attribute_Single'), ('0x01', 'Get_Attributes_All')]):
    s.box(40 + i * 245, 478, 230, 70, [c, nm], L if i == 1 else '#ffffff', A, size=17)
fig(slug, 'ethernet-ip-cip-object-model-class-instance-attribute-diagram',
    'EtherNet IP CIP object model with Identity and Assembly class, instance and attribute paths',
    'Diagram by Instrumentation Blog of the CIP object model, showing Identity and Assembly classes, their instances and attribute addresses such as @1/1/1 and @4/1/3.',
    'The CIP Object Model', s.svg())

s = S(550, 'Explicit messaging over TCP 44818 and implicit messaging over UDP 2222 sequence flowchart')
s.head('Explicit vs Implicit Messaging Sequence', A2)
s.t(210, 74, 'Explicit: TCP port 44818', 19, A, 'bold'); s.t(590, 74, 'Implicit: UDP port 2222', 19, '#0e7490', 'bold')
ex = [['1. Register Session', 'originator to TCP 44818'], ['2. Session Handle', '32 bit id from the target'], ['3. CIP request', 'to Class / Instance / Attribute'], ['4. Response', 'requested data or error code']]
im = [['1. I/O scanner opens', 'Class 1 connection at startup'], ['2. Target sends inputs', 'every RPI, no new request'], ['3. Scanner sends outputs', 'every RPI, separate stream'], ['4. Typical RPI 2 to 20 ms', 'motion as low as 0.5 ms']]
for i in range(4):
    y = 92 + i * 100
    s.box(40, y, 340, 72, ex[i], L if i % 2 == 0 else '#ffffff', A2, size=17)
    s.box(420, y, 340, 72, im[i], '#cffafe' if i % 2 == 0 else '#ffffff', '#164e63', size=17)
    if i < 3: s.ar(210, y + 72, 210, y + 98, A2); s.ar(590, y + 72, 590, y + 98, '#164e63')
s.t(210, 510, 'Commissioning, HMI polling', 17, GREY); s.t(590, 510, 'Real time cyclic I/O data', 17, GREY)
fig(slug, 'ethernet-ip-explicit-vs-implicit-messaging-flowchart',
    'EtherNet IP explicit messaging on TCP 44818 and implicit I/O messaging on UDP 2222',
    'Diagram by Instrumentation Blog of the EtherNet/IP message sequences: session based explicit requests on TCP 44818 and cyclic implicit I/O at each RPI on UDP 2222.',
    'Explicit Messaging vs Implicit Messaging', s.svg())

s = S(520, 'EtherNet IP implicit messaging bandwidth worked example: 50 modules at 2 ms RPI give 6.4 Mbit/s')
s.head('Implicit Messaging Bandwidth Check', A2)
s.box(40, 60, 360, 120, ['Estimate', 'devices × bytes × packets/s × 8', 'packets/s = 1000 ÷ RPI in ms'], L, A2, size=17)
s.box(40, 200, 360, 160, ['Example', '50 I/O modules, 32 byte assemblies', '2 ms RPI = 500 packets/s', '50 × 32 × 500 × 8', '= 6.4 Mbit/s input traffic'], '#ffffff', A, size=17)
s.t(600, 84, '100 Mbit/s switch port', 18, A2, 'bold')
rect(s, 440, 100, 320, 44, '#ffffff', A2, 2.5, 4); rect(s, 440, 100, 320 * 0.064, 44, A, A, 0)
s.t(470, 178, '6.4 Mbit/s used by inputs', 17, A, 'bold', 'start'); s.ln(452, 146, 465, 162, A, 2)
s.box(440, 200, 320, 160, ['Watch the port when', 'HMI, historian and', 'engineering traffic', 'share it'], L, A2, size=17)
s.box(40, 390, 720, 100, ['RPI rule', 'set the slowest RPI that still meets the timing need,', 'not the fastest the device supports'], '#ffffff', A2, size=17)
fig(slug, 'ethernet-ip-rpi-bandwidth-example-infographic',
    'EtherNet IP RPI bandwidth example of 50 modules at 2 ms giving 6.4 Mbit/s',
    'Diagram by Instrumentation Blog of the implicit messaging bandwidth estimate, where 50 modules with 32 byte assemblies at a 2 ms RPI use 6.4 Mbit/s of a 100 Mbit/s port.',
    'EtherNet/IP Bandwidth and RPI Planning Tool', s.svg())

# ================= 6. Control room layout =================
slug = 'control-room-layout-design'
A, A2, L = '#4338ca', '#312e81', '#e0e7ff'

s = S(570, 'Plan view of a control room with video wall, arc of operator consoles, supervisor desk and support rooms')
s.head('Control Room Plan: Arc Facing the Video Wall', A2)
rect(s, 40, 60, 500, 460, '#ffffff', A2, 3, 4)
rect(s, 140, 72, 300, 14, A2, A2, 0); s.t(290, 112, 'Video wall', 18, A2, 'bold')
for th in (55, 72.5, 90, 107.5, 125):
    r = math.radians(th); cx, cy = 290 + 230 * math.cos(r), 80 + 230 * math.sin(r)
    s.raw(f'<rect x="{cx-34:.1f}" y="{cy-13:.1f}" width="68" height="26" rx="3" fill="{L}" stroke="{A2}" stroke-width="2.5" transform="rotate({th-90:.1f} {cx:.1f} {cy:.1f})"/>')
    ox, oy = 290 + 262 * math.cos(r), 80 + 262 * math.sin(r); circ(s, f'{ox:.1f}', f'{oy:.1f}', 9, '#ffffff', A, 2.5)
s.t(290, 385, 'Arc of operator consoles', 18, A2, 'bold')
rect(s, 230, 420, 120, 30, '#c7d2fe', A2, 2.5, 3); circ(s, 290, 466, 9, '#ffffff', A, 2.5)
s.t(290, 502, 'Raised supervisor desk', 17, A2, 'bold')
s.raw(f'<line x1="505" y1="88" x2="505" y2="462" stroke="{A}" stroke-width="2" marker-start="url(#ah)" marker-end="url(#ah)"/>')
s.t(495, 280, 'D', 20, A, 'bold', 'end')
for i, ln in enumerate([['Rack room', 'DCS, SIS,', 'marshalling'], ['Engineering', 'away from traffic'], ['UPS and battery', 'fire separated'], ['Welfare areas', 'outside operator', 'room']]):
    s.box(575, 60 + i * 117, 200, 105, ln, L if i == 0 else '#ffffff', A2, size=17)
s.t(290, 552, 'D: distance from the furthest seat to the wall', 17, GREY)
fig(slug, 'control-room-layout-console-arc-plan-diagram',
    'control room layout plan with console arc, video wall, supervisor desk and rack room',
    'Diagram by Instrumentation Blog of a control room plan with operator consoles on an arc facing the video wall, a raised supervisor desk and separate support rooms.',
    'Console Arrangement in a Control Room Layout', s.svg())

s = S(530, 'Eight control room layout design rules in order from task analysis to operator review')
s.head('8 Control Room Layout Design Rules', A2)
left = [['1. Start with tasks', 'normal work and upsets'], ['2. Size from consoles', 'consoles set room size'], ['3. Protect sightlines', 'displays readable seated'], ['4. Separate noise', 'printers and visitors away']]
right = [['5. Split equipment rooms', 'cabinets in a rack room'], ['6. Site for safety', 'blast, fire and toxic gas'], ['7. Control environment', 'HVAC, lighting, acoustics'], ['8. Involve operators', 'mock ups with shift staff']]
ys = [62, 172, 282, 392]
for i in range(4):
    s.box(40, ys[i], 320, 80, left[i], L if i % 2 == 0 else '#ffffff', A2, size=17)
    s.box(440, ys[3 - i], 320, 80, right[i], '#ffffff' if i % 2 == 0 else L, A2, size=17)
    if i < 3: s.ar(200, ys[i] + 80, 200, ys[i + 1] - 2, A2); s.ar(600, ys[3 - i], 600, ys[2 - i] + 82, A2)
s.ar(360, 432, 438, 432, A2)
s.t(400, 508, 'Operator centred approach of ISO 11064', 17, GREY)
fig(slug, 'control-room-layout-design-rules-flowchart',
    'control room layout design rules flowchart from task analysis to operator review',
    'Diagram by Instrumentation Blog of the eight control room layout rules, from task analysis and console sizing through siting, environment and operator review.',
    '8 Smart Control Room Layout Design Rules', s.svg())

s = S(540, 'Video wall character height formula with viewing angle sketch and 5 m and 8 m worked examples')
s.head('Video Wall Text Height from Viewing Distance', A2)
ex, ey, wx = 70, 230, 380
circ(s, ex, ey, 12, L, A2, 2.5)
s.ln(wx, 100, wx, 300, A2, 4); s.ln(wx, 205, wx, 255, A, 10)
s.ln(ex + 12, ey - 2, wx - 4, 205, GREY, 2, '6 4'); s.ln(ex + 12, ey + 2, wx - 4, 255, GREY, 2, '6 4')
s.raw(f'<path d="M {ex+70} {ey-6} A 70 70 0 0 1 {ex+70} {ey+12}" fill="none" stroke="{A}" stroke-width="2.5"/>')
s.t(ex + 92, ey + 8, 'θ', 20, A, 'bold')
s.t(wx + 14, 236, 'h', 20, A, 'bold', 'start'); s.t(wx + 12, 98, 'Wall', 17, GREY, 'normal', 'start')
s.raw(f'<line x1="{ex}" y1="285" x2="{wx}" y2="285" stroke="{A2}" stroke-width="2" marker-start="url(#ah)" marker-end="url(#ah)"/>')
s.t(225, 312, 'D, viewing distance', 17, A2, 'bold')
s.box(440, 70, 330, 140, ['h = D × tan(θ ÷ 60)', 'D in mm, θ in arc minutes,', 'θ ÷ 60 gives degrees'], L, A2, size=18)
s.box(440, 225, 330, 95, ['Minimum angle', '10 arc min bare minimum,', '15 to 20 for furthest seat'], '#ffffff', A, size=17)
s.box(40, 345, 350, 140, ['5 m at 20 arc min', 'tan(0.3333°) = 0.005818', 'h = 5000 × 0.005818', '= 29.1 mm'], '#ffffff', A2, size=17)
s.box(410, 345, 360, 140, ['8 m at 20 arc min', 'h = 8000 × 0.005818', '= 46.5 mm'], L, A2, size=17)
s.t(400, 518, 'Check the text height for the operator seated furthest away', 17, GREY)
fig(slug, 'control-room-layout-video-wall-text-height-infographic',
    'control room layout video wall character height formula with 5 m and 8 m examples',
    'Diagram by Instrumentation Blog of the character height formula h = D × tan(θ ÷ 60), giving 29.1 mm at 5 m and 46.5 mm at 8 m for 20 arc minutes.',
    'Sightlines and Video Wall Readability', s.svg())

# ================= 7. PLC fault handling =================
slug = 'plc-fault-handling-major-minor-fault-codes-recovery'
A, A2, L = '#b91c1c', '#7f1d1d', '#fee2e2'

s = S(570, 'PLC fault classification tree: major recoverable and non recoverable faults and minor faults')
s.head('How a PLC Fault Is Classified', A2)
s.box(240, 52, 320, 64, ['PLC fault', 'type number + code number'], L, A2, size=18)
s.pl([(400, 116), (400, 132), (210, 132), (210, 148)], A2); s.pl([(400, 132), (590, 132), (590, 148)], A2)
s.box(40, 150, 340, 140, ['Major fault', 'scan stops, faulted mode', 'outputs to fault state', 'status LED flashes red'], '#ffffff', A, size=17)
s.box(420, 150, 340, 140, ['Minor fault', 'logged in fault register', 'status bit is set', 'program keeps running'], '#ffffff', '#b45309', size=17)
s.pl([(210, 290), (210, 306), (115, 306), (115, 322)], A2); s.pl([(210, 306), (300, 306), (300, 322)], A2)
s.box(30, 324, 170, 110, ['Recoverable', 'clear after the', 'fix, no download'], L, A, size=17)
s.box(215, 324, 170, 110, ['Non recoverable', 'firmware reload,', 'battery or CPU'], L, A, size=17)
s.ar(590, 290, 590, 322, A2)
s.box(420, 324, 340, 110, ['Needs program logic', 'a minor fault routine', 'turns it into an alarm'], '#fef3c7', '#b45309', size=17)
s.box(40, 460, 720, 70, ['Always record type, code and timestamp before clearing'], '#ffffff', A2, size=18)
fig(slug, 'plc-fault-major-minor-classification-diagram',
    'PLC fault classification into major, minor, recoverable and non recoverable faults',
    'Diagram by Instrumentation Blog of PLC fault classes, where a major fault stops the scan and a minor fault is only logged, with recoverable and non recoverable major faults.',
    'PLC Fault Classification: Major, Minor and I/O Faults', s.svg())

s = S(620, 'Seven step PLC fault recovery flowchart with a process safety check before clearing')
s.head('7 Step PLC Fault Recovery', A2)
st = [['1. Read and record', 'type, code, time, screenshot'], ['2. Classify', 'major or minor, recoverable?'], ['3. Find the root cause', 'routine, index, divisor, scan time']]
for i, ln in enumerate(st):
    y = 55 + i * 72
    s.box(40, y, 360, 54, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
    s.ar(220, y + 54, 220, y + 70 if i < 2 else y + 76, A2)
s.dia(220, 322, 280, 100, ['4. Process safe', 'to restart?'], '#fff7e6', A2, 17)
s.ar(360, 322, 438, 322, A2); s.t(399, 310, 'No', 17, A2, 'bold')
s.box(440, 270, 330, 104, ['Make it safe first', 'valves in fail safe position,', 'motors stopped, people clear'], '#ffffff', A, size=17)
s.pl([(605, 374), (605, 386), (226, 386)], A, 2.5, True)
s.ar(220, 372, 220, 398, A2); s.t(200, 392, 'Yes', 17, A2, 'bold', 'end')
st2 = [['5. Clear the fault', 'Clear Majors or key switch'], ['6. Fix the root cause', 'download the fix before RUN'], ['7. Verify', 'scan time, I/O, no new faults']]
for i, ln in enumerate(st2):
    y = 400 + i * 72
    s.box(40, y, 360, 54, ln, '#ffffff' if i % 2 == 0 else L, A2, size=17)
    if i < 2: s.ar(220, y + 54, 220, y + 70, A2)
s.box(440, 420, 330, 150, ['Never skip step 1', 'clearing loses the fault', 'details, and an unfixed', 'cause faults again on', 'the next scan'], L, A, size=17)
fig(slug, 'plc-fault-recovery-seven-step-flowchart',
    'PLC fault recovery flowchart: read, classify, root cause, safety check, clear, fix, verify',
    'Diagram by Instrumentation Blog of the seven step PLC fault recovery, from recording the type and code through a process safety check to clearing, fixing and verifying.',
    'PLC Fault Recovery: Step-by-Step Procedure', s.svg())

s = S(520, 'Minor fault routine actions and defensive programming checks that prevent common PLC faults')
s.head('Fault Routines and Defensive Programming', A2)
s.t(210, 76, 'Minor fault routine', 20, '#b45309', 'bold'); s.t(590, 76, 'Prevent major faults', 20, A, 'bold')
mf = [['Copy type and code', 'to a DINT tag pair'], ['Trigger an alarm', 'horn or HMI alarm page'], ['Log the event', 'write it to a log array']]
for i, ln in enumerate(mf):
    y = 96 + i * 120
    s.box(40, y, 340, 90, ln, '#fef3c7' if i % 2 == 0 else '#ffffff', '#b45309', size=17)
    if i < 2: s.ar(210, y + 90, 210, y + 118, '#b45309')
dp = [['Array access', 'check the index cannot', 'exceed the array bound'], ['Division', 'zero check rung before', 'every DIV instruction'], ['Major fault routine', 'GSV reads fault bits, CLF', 'only for known safe cases']]
for i, ln in enumerate(dp):
    s.box(420, 96 + i * 120, 340, 90, ln, L if i % 2 == 0 else '#ffffff', A, size=17)
s.t(400, 470, 'Without a routine, a minor fault such as battery low', 17, GREY)
s.t(400, 494, 'stays silent until the program is lost at the next power cut', 17, GREY)
fig(slug, 'plc-fault-routine-defensive-programming-infographic',
    'PLC fault routine steps and defensive programming checks for array bounds and divide by zero',
    'Diagram by Instrumentation Blog of a minor fault routine that copies, alarms and logs each fault, beside bounds and zero checks that prevent common major PLC faults.',
    'Minor PLC Fault: Behaviour and Common Codes', s.svg())

# ================= 8. MOSFET gate driver ICs =================
slug = 'mosfet-gate-driver-ics-explained'
A, A2, L = '#b45309', '#78350f', '#fef3c7'

s = S(550, 'Half bridge bootstrap gate driver circuit with diode, bootstrap capacitor, high side and low side MOSFETs')
s.head('Bootstrap Gate Driver for a Half Bridge', A2)
rect(s, 220, 120, 180, 310, L, A2, 3, 8)
s.t(310, 318, 'Gate driver', 18, A2, 'bold'); s.t(310, 340, 'IC', 18, A2, 'bold')
for y, nm in ((150, 'VB'), (200, 'HO'), (260, 'VS'), (370, 'LO')): s.t(392, y + 6, nm, 17, A2, 'bold', 'end')
s.t(228, 156, 'VCC', 17, A2, 'bold', 'start'); s.t(228, 266, 'IN', 17, A2, 'bold', 'start'); s.t(310, 420, 'COM', 17, A2, 'bold')
s.ln(80, 90, 290, 90, A2, 2.5); s.ln(318, 90, 470, 90, A2, 2.5); s.t(80, 80, 'VCC', 18, A2, 'bold', 'start')
s.raw(f'<polygon points="290,77 290,103 318,90" fill="{A}" stroke="{A2}" stroke-width="2"/>'); s.ln(318, 77, 318, 103, A2, 3)
s.t(304, 66, 'Bootstrap diode', 17, A, 'bold')
dot(s, 160, 90, A2); s.pl([(160, 90), (160, 150), (218, 150)], A2)
s.ln(470, 90, 470, 150, A2, 2.5); s.ln(400, 150, 470, 150, A2, 2.5); dot(s, 470, 150, A2)
s.ln(470, 150, 470, 222, A2, 2.5); s.ln(452, 222, 488, 222, A2, 3.5); s.ln(452, 232, 488, 232, A2, 3.5); s.ln(470, 232, 470, 260, A2, 2.5)
s.t(494, 236, 'C boot', 17, A, 'bold', 'start')
s.raw(f'<path d="M400 200 H460 A10 10 0 0 1 480 200 H558" fill="none" stroke="{A2}" stroke-width="2.5"/>')
s.ln(400, 260, 760, 260, A2, 2.5); dot(s, 470, 260, A2); dot(s, 610, 260, A2)
s.ln(400, 370, 558, 370, A2, 2.5)
for y0, nm in ((160, 'high side'), (330, 'low side')):
    rect(s, 560, y0, 100, 80, '#ffffff', A2, 2.5, 6)
    s.t(610, y0 + 34, 'Q1' if y0 == 160 else 'Q2', 18, A2, 'bold'); s.t(610, y0 + 58, nm, 17, GREY)
s.ln(610, 160, 610, 70, RED, 3); s.t(622, 76, 'HV bus', 17, RED, 'bold', 'start')
s.ln(610, 240, 610, 260, A2, 2.5); s.ln(610, 260, 610, 330, A2, 2.5)
s.ln(610, 410, 610, 450, A2, 2.5); ground(s, 610, 450, A2)
s.ln(310, 430, 310, 455, A2, 2.5); ground(s, 310, 455, A2)
s.ar(100, 260, 218, 260, A2); s.t(100, 250, 'PWM in', 17, A2, 'bold', 'start')
s.t(670, 250, 'To load', 17, A2, 'bold', 'start'); s.t(670, 288, 'switch node', 17, GREY, 'normal', 'start')
s.t(400, 500, 'Low side on: switch node near ground, C boot charges through the diode', 17, GREY)
s.t(400, 526, 'High side on: C boot is the floating gate supply, so duty stays below 100%', 17, GREY)
fig(slug, 'mosfet-gate-driver-ics-bootstrap-half-bridge-diagram',
    'MOSFET gate driver ICs bootstrap circuit with diode, capacitor and half bridge MOSFETs',
    'Diagram by Instrumentation Blog of a half bridge gate driver where a bootstrap diode and capacitor between VB and VS give the high side MOSFET a floating gate supply.',
    'How a Bootstrap Circuit Works', s.svg())

s = S(620, 'Flowchart for selecting an isolated, bootstrap high side or low side MOSFET gate driver')
s.head('Choosing a Gate Driver for a New Design', A2)
s.box(90, 52, 320, 50, ['New power stage'], L, A2, size=18)
s.ar(250, 102, 250, 123, A2)
s.dia(250, 180, 260, 110, ['Needs galvanic', 'isolation?'], '#fff7e6', A2, 17)
s.ar(380, 180, 438, 180, A2); s.t(409, 168, 'Yes', 17, A2, 'bold')
s.box(440, 125, 330, 110, ['Isolated driver', 'HCPL3120, ADuM3223, Si8234', 'check CMTI for SiC and GaN'], '#ffffff', A, size=17)
s.ar(250, 235, 250, 268, A2); s.t(262, 258, 'No', 17, A2, 'bold', 'start')
s.dia(250, 325, 260, 110, ['High side', 'switch?'], '#fff7e6', A2, 17)
s.ar(380, 325, 438, 325, A2); s.t(409, 313, 'Yes', 17, A2, 'bold')
s.box(440, 262, 330, 126, ['Bootstrap driver, IR2110', 'size C boot for gate charge', 'and frequency, keep duty', 'below 100%'], L, A, size=17)
s.ar(250, 380, 250, 413, A2); s.t(262, 403, 'No', 17, A2, 'bold', 'start')
s.box(90, 415, 320, 70, ['Low side driver', 'TC4420, UCC27524'], '#ffffff', A, size=17)
s.box(40, 510, 730, 90, ['Then check every choice', 'peak current above MOSFET need, delay matching,', 'dead time and undervoltage lockout'], '#fff7ed', A2, size=17)
fig(slug, 'mosfet-gate-driver-ics-selection-flowchart',
    'MOSFET gate driver ICs selection flowchart for isolated, bootstrap and low side drivers',
    'Diagram by Instrumentation Blog of choosing a gate driver: isolated when galvanic separation is needed, bootstrap for a high side switch, otherwise a low side driver.',
    'Selecting a Gate Driver for a New Design', s.svg())

s = S(560, 'Comparison of non isolated and isolated gate drivers with drive current and protection features')
s.head('Non Isolated vs Isolated Gate Drivers', A2)
card(s, 40, 55, 300, 110, '8 to 20 mA', ['microcontroller pin'], GREY, '#ffffff', 28)
card(s, 460, 55, 300, 110, '1 A or more', ['gate driver peak pulse'], A, L, 28)
s.ar(345, 110, 455, 110, A2); s.t(400, 98, 'boost', 17, A2, 'bold')
cols = [(40, 180), (220, 270), (490, 270)]
rows = [('Property', 'Non isolated', 'Isolated'), ('Ground', 'shared with control', 'galvanic isolation'), ('Parts', 'IR2110, TC4420, UCC27524', 'HCPL3120, ADuM3223, Si8234'),
        ('Isolation', 'none', 'often 5 kV or more'), ('Best for', 'low voltage, low cost', 'high voltage or safety')]
for r, row in enumerate(rows):
    y = 185 + r * 46
    for c, (x, w) in enumerate(cols):
        fill = A2 if r == 0 else (L if r % 2 else '#ffffff')
        rect(s, x, y, w, 46, fill, A2, 1.5, 0)
        s.t(x + w / 2, y + 29, row[c], 17, '#ffffff' if r == 0 else '#1a2b4a', 'bold' if (r == 0 or c == 0) else 'normal')
s.t(400, 450, 'Built in protection features', 18, A2, 'bold')
for i, nm in enumerate(['UVLO', 'Desat detection', 'Miller clamp', 'Soft shutdown']):
    s.box(40 + i * 185, 468, 170, 56, [nm], L if i % 2 == 0 else '#ffffff', A, size=17)
fig(slug, 'mosfet-gate-driver-ics-isolated-vs-non-isolated-infographic',
    'non isolated vs isolated MOSFET gate driver comparison with parts and protection features',
    'Diagram by Instrumentation Blog comparing non isolated and isolated gate drivers by ground, typical parts, isolation and use, with drive current and protection features.',
    'Non Isolated vs Isolated Gate Drivers', s.svg())

# ================= 9. Quine-McCluskey method =================
slug = 'quine-mccluskey-method-explained'
A, A2, L = '#0e7490', '#164e63', '#cffafe'
P = '#fde68a'

s = S(560, 'Quine McCluskey tabulation of minterms 4, 8, 9, 10, 11, 12, 15 into pairs, a quad and prime implicants')
s.head('Tabulation for Σm(4,8,9,10,11,12,15)', A2)
s.t(160, 74, 'Grouped by 1s', 18, A2, 'bold'); s.t(410, 74, 'Pairs', 18, A2, 'bold'); s.t(670, 74, 'Quad', 18, A2, 'bold')
groups = [(90, ['4: 0100', '8: 1000']), (166, ['9: 1001', '10: 1010', '12: 1100']), (266, ['11: 1011']), (322, ['15: 1111'])]
for g, (y, ln) in enumerate(groups):
    h = len(ln) * 23 + 14
    s.box(80, y, 170, h, ln, L if g % 2 == 0 else '#ffffff', A2, size=17, bold_first=False)
    s.t(62, y + h / 2 + 6, str(g + 1), 18, A, 'bold', 'end')
pairs = [('(4,12)  x100', True), ('(8,9)  100x', False), ('(8,10)  10x0', False), ('(8,12)  1x00', True), ('(9,11)  10x1', False), ('(10,11)  101x', False), ('(11,15)  1x11', True)]
for i, (t, p) in enumerate(pairs):
    y = 90 + i * 40
    rect(s, 300, y, 220, 32, P if p else '#ffffff', A2, 2, 6); s.t(410, y + 22, t, 17, A2, 'bold' if p else 'normal')
s.ar(252, 220, 296, 220, A2)
s.box(580, 160, 180, 80, ['(8,9,10,11)', '10xx'], P, A2, size=17)
s.ar(522, 146, 577, 186, A2); s.ar(522, 306, 577, 222, A2)
s.t(600, 300, 'Yellow = prime', 17, A2, 'bold', 'start'); s.t(600, 324, 'implicant', 17, A2, 'bold', 'start')
s.box(40, 400, 720, 130, ['Prime implicants (x = eliminated bit)', "x100 = BC'D',  1x00 = AC'D',", "1x11 = ACD,  10xx = AB'", '(8,9,10,11) is listed once though reached two ways'], '#ffffff', A, size=17)
fig(slug, 'quine-mccluskey-method-tabulation-merge-diagram',
    'Quine-McCluskey method tabulation of minterms into pairs, a quad and prime implicants',
    'Diagram by Instrumentation Blog of the tabulation for minterms 4, 8, 9, 10, 11, 12 and 15, merging pairs and a quad until four prime implicants remain.',
    'Full Worked Example', s.svg())

s = S(600, 'Five step Quine McCluskey flowchart with a repeat loop until no new merges are possible')
s.head('5 Steps of the Tabulation Method', A2)
st = [['1. Write minterms in binary', 'group them by number of 1s'], ['2. Compare adjacent groups', 'only neighbours can differ by 1 bit'], ['3. Merge pairs differing in', 'one bit, mark that bit as x']]
for i, ln in enumerate(st):
    y = 55 + i * 82
    s.box(60, y, 380, 62, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
    s.ar(250, y + 62, 250, y + 80 if i < 2 else y + 84, A2)
s.dia(250, 348, 230, 96, ['Any new', 'merges?'], '#fff7e6', A2, 17)
s.pl([(135, 348), (30, 348), (30, 168), (58, 168)], A, 2.5, True); s.t(112, 336, 'Yes', 17, A, 'bold')
s.ar(250, 396, 250, 418, A2); s.t(262, 412, 'No', 17, A2, 'bold', 'start')
s.box(60, 420, 380, 62, ['4. Unmerged terms become', 'prime implicants'], '#ffffff', A2, size=17)
s.ar(250, 482, 250, 502, A2)
s.box(60, 504, 380, 62, ['5. Build the chart, pick', 'essential prime implicants'], L, A2, size=17)
s.box(480, 137, 290, 250, ['Example', 'Σm(4,8,9,10,11,12,15)', 'round 1: 7 pairs', 'round 2: 1 quad', 'then nothing merges', '4 prime implicants', "F = AB' + BC'D' + ACD"], '#ffffff', A, size=17)
fig(slug, 'quine-mccluskey-method-five-steps-flowchart',
    'five step Quine McCluskey flowchart with merge loop and prime implicant chart',
    'Diagram by Instrumentation Blog of the five tabulation steps, looping through merges until nothing combines, then charting prime implicants to pick the essential ones.',
    '5 Reliable Steps to Master the Method', s.svg())

s = S(540, 'Prime implicant chart for minterms 4 to 15 showing essential implicants and the final expression')
s.head('Prime Implicant Chart and Final Answer', A2)
mts = [4, 8, 9, 10, 11, 12, 15]; ess = {4, 9, 10, 15}
pis = [("BC'D'  (4,12)", {4, 12}, True), ("AC'D'  (8,12)", {8, 12}, False), ("ACD  (11,15)", {11, 15}, True), ("AB'  (8,9,10,11)", {8, 9, 10, 11}, True)]
x0, w0, cw, y0, rh = 50, 210, 70, 62, 50
rect(s, x0, y0, w0, rh, A2, A2, 1.5); s.t(x0 + w0 / 2, y0 + 32, 'Prime implicant', 17, '#ffffff', 'bold')
for j, m in enumerate(mts):
    rect(s, x0 + w0 + j * cw, y0, cw, rh, A if m in ess else A2, A2, 1.5); s.t(x0 + w0 + j * cw + cw / 2, y0 + 32, str(m), 18, '#ffffff', 'bold')
for i, (nm, cov, e) in enumerate(pis):
    y = y0 + rh * (i + 1)
    rect(s, x0, y, w0, rh, L if e else '#f3f4f6', A2, 1.5); s.t(x0 + 12, y + 32, nm, 17, A2 if e else GREY, 'bold', 'start')
    for j, m in enumerate(mts):
        cx = x0 + w0 + j * cw
        rect(s, cx, y, cw, rh, '#ffffff', A2, 1.5)
        if m in cov:
            s.t(cx + cw / 2, y + 33, 'X', 20, A2 if e else GREY, 'bold')
            if m in ess: circ(s, cx + cw / 2, y + 25, 18, 'none', RED, 2.5)
s.t(400, 342, 'Circled X: only implicant covering that minterm, so it is essential', 17, GREY)
s.box(40, 362, 350, 90, ['Essential', "BC'D', AB' and ACD", 'cover all seven minterms'], L, A, size=17)
s.box(410, 362, 350, 90, ['Redundant', "AC'D' adds nothing", 'and is dropped'], '#f3f4f6', GREY, size=17)
s.box(40, 470, 720, 56, ["F = AB' + BC'D' + ACD"], '#fef3c7', A2, size=22)
fig(slug, 'quine-mccluskey-method-prime-implicant-chart-infographic',
    'prime implicant chart with essential implicants and final simplified Boolean expression',
    'Diagram by Instrumentation Blog of the prime implicant chart for the worked example, where minterms 4, 9, 10 and 15 make three of the four prime implicants essential.',
    'Building the Prime Implicant Chart', s.svg())

if __name__ == '__main__': main()
