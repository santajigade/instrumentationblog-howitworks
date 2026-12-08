import sys, math; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'
RED = '#dc2626'
GREEN = '#15803d'
ORANGE = '#ea580c'

def dot(s, x, y, c='#1a2b4a', r=5): s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def rect(s, x, y, w, h, fill='#ffffff', stroke='#1a2b4a', sw=2.5, rx=0):
    s.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def circ(s, x, y, r, fill='#ffffff', stroke='#1a2b4a', sw=2.5):
    s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def hvalve(s, x, y, c='#1a2b4a', r=12, fill='#ffffff'):
    s.raw(f'<polygon points="{x-r},{y-r} {x-r},{y+r} {x},{y}" fill="{fill}" stroke="{c}" stroke-width="2.5"/>')
    s.raw(f'<polygon points="{x+r},{y-r} {x+r},{y+r} {x},{y}" fill="{fill}" stroke="{c}" stroke-width="2.5"/>')
def ground(s, x, y, c='#1a2b4a'):
    s.ln(x - 22, y, x + 22, y, c, 3); s.ln(x - 14, y + 9, x + 14, y + 9, c, 3); s.ln(x - 6, y + 18, x + 6, y + 18, c, 3)
def dim(s, x1, y1, x2, y2, c='#1a2b4a'):
    s.raw(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="2" marker-start="url(#ah)" marker-end="url(#ah)"/>')
def path(s, d, c='#1a2b4a', w=2.5, fill='none', dash=None):
    dd = f' stroke-dasharray="{dash}"' if dash else ''
    s.raw(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{dd}/>')

# ================= 1. Power factor improvement =================
slug = 'power-factor-improvement-calculation'
A, A2, L = '#0f766e', '#134e4a', '#ccfbf1'
s = S(560, 'Power triangle before and after power factor correction for a 500 kW plant')
s.head('Power Triangle: 0.72 to 0.95 Power Factor', A2)
k = 0.6; ox, oy = 70, 470
P, Q1, Q2 = 500 * k, 481.95 * k, 164.35 * k
s.raw(f'<polygon points="{ox},{oy} {ox+P},{oy} {ox+P},{oy-Q1}" fill="#fee2e2" stroke="none"/>')
s.raw(f'<polygon points="{ox},{oy} {ox+P},{oy} {ox+P},{oy-Q2}" fill="{L}" stroke="none"/>')
s.ln(ox, oy, ox + P, oy, A2, 4)
s.ln(ox + P, oy, ox + P, oy - Q2, A, 4)
s.ln(ox + P, oy - Q2, ox + P, oy - Q1, RED, 6)
s.ln(ox, oy, ox + P, oy - Q1, RED, 3)
s.ln(ox, oy, ox + P, oy - Q2, A, 3)
s.t(ox + P / 2, oy + 30, 'P = 500 kW (unchanged)', 18, A2, 'bold')
s.t(190, 300, 'S1 = 694.4 kVA', 18, RED, 'bold', 'end')
s.t(235, 452, 'S2 = 526.3 kVA', 17, A2, 'bold')
s.t(ox + P + 14, oy - Q2 / 2 + 6, 'Q2 = 164.4 kVAR', 17, A2, 'bold', 'start')
s.t(ox + P + 14, oy - (Q1 + Q2) / 2 - 6, 'Qc = 317.6 kVAR', 18, RED, 'bold', 'start')
s.t(ox + P + 14, oy - (Q1 + Q2) / 2 + 16, 'from capacitors', 17, GREY, 'normal', 'start')
s.t(ox + P + 14, oy - Q1 + 6, 'Q1 = 482 kVAR', 17, RED, 'bold', 'start')
s.box(560, 70, 220, 120, ['Before', 'pf 0.72', 'φ1 = 43.9°, tan 0.9639'], '#fef2f2', RED, size=17)
s.box(560, 210, 220, 120, ['After', 'pf 0.95', 'φ2 = 18.2°, tan 0.3287'], L, A2, size=17)
s.box(560, 350, 220, 120, ['Bank size', 'Qc = Q1 − Q2', 'choose 320 kVAR'], '#ffffff', A2, size=17)
s.t(400, 535, 'Capacitors cut kVAR and kVA, kW stays the same', 17, GREY)
fig(slug, 'power-factor-improvement-power-triangle-before-after-diagram',
    'power factor improvement power triangle before and after adding a 317.6 kVAR capacitor bank',
    'Diagram by Instrumentation Blog of the power triangle for a 500 kW plant, showing kVAR and kVA shrinking as power factor rises from 0.72 to 0.95.',
    'The Power Triangle: kW, kVAR and kVA', s.svg())

s = S(600, 'Flowchart of seven step capacitor bank sizing for a 500 kW plant from 0.72 to 0.95 power factor')
s.head('Sizing the Bank: 500 kW at 0.72 pf', A2)
steps = [['1. tan φ1 for pf 0.72', '√(1 ÷ 0.72² − 1) = 0.9639'], ['2. tan φ2 for pf 0.95', '√(1 ÷ 0.95² − 1) = 0.3287'],
         ['3. Qc = 500 × (0.9639 − 0.3287)', '= 500 × 0.6352 = 317.6 kVAR'], ['4. Round up to a standard bank', '320 kVAR, e.g. 8 steps of 40 kVAR'],
         ['5. kVA before correction', 'S1 = 500 ÷ 0.72 = 694.4 kVA'], ['6. kVA after correction', 'S2 = 500 ÷ 0.95 = 526.3 kVA'],
         ['7. Demand reduction', '694.4 − 526.3 = 168.1 kVA, 24.2 %']]
for i, ln in enumerate(steps):
    y = 62 + i * 76
    s.box(30, y, 470, 58, ln, L if i < 4 else '#ffffff', A2, size=17)
    if i < 6: s.ar(265, y + 58, 265, y + 74, A2)
s.box(540, 62, 240, 130, ['Given', '500 kW load', 'pf now 0.72', 'target pf 0.95'], '#ffffff', A2, size=17)
s.box(540, 230, 240, 150, ['Result', 'Install 320 kVAR', 'kW stays 500', 'kVA 694.4 to 526.3', '24.2 % lower'], A, A2, '#ffffff', size=17)
s.box(540, 418, 240, 150, ['Rule', 'target 0.95 to 0.98', 'never correct to', 'unity, use APFC for', 'varying load'], '#fffbeb', '#b45309', size=17)
fig(slug, 'power-factor-improvement-capacitor-bank-sizing-flowchart',
    'capacitor bank kVAR sizing steps for a 500 kW plant from 0.72 to 0.95 power factor',
    'Diagram by Instrumentation Blog of the seven calculation steps that size a 320 kVAR capacitor bank and cut demand from 694.4 kVA to 526.3 kVA.',
    'Worked Example: 500 kW Plant at 0.72 Power Factor', s.svg())

s = S(520, 'Comparison of fixed capacitor bank, automatic APFC panel and motor mounted capacitor with key power factor numbers')
s.head('Fixed Bank, APFC Panel or Motor Capacitor?', A2)
chips = [['0.90', 'minimum pf'], ['0.95', 'target pf'], ['10 to 30 %', 'kVA demand cut'], ['0.98 max', 'never unity']]
for i, c in enumerate(chips): s.box(30 + i * 190, 60, 170, 76, c, L if i % 2 == 0 else '#ffffff', A2, size=18)
cards = [['Fixed bank', 'Always connected', 'no switching', 'Best: steady loads', 'Risk: over correction', 'at light load'],
         ['APFC panel', 'Controller switches', '6 to 12 steps', 'Best: varying loads', 'Risk: surges with', 'harmonics, add reactors'],
         ['Motor capacitor', 'At motor terminals', 'switched with motor', 'Best: motors > 22 kW', 'Risk: self excitation', 'if too large']]
for i, c in enumerate(cards):
    s.box(30 + i * 255, 170, 230, 175, c, '#ffffff' if i != 1 else L, A2, size=17)
s.box(30, 380, 740, 100, ['Capacitors do not reduce kW or kWh', 'they cut kVAR, kVA demand charges, cable I²R losses and voltage drop',
                          'VFD plants: fit 7 % detuned reactors in series with the capacitors'], '#ffffff', A, size=17)
fig(slug, 'power-factor-improvement-fixed-vs-apfc-panel-infographic',
    'fixed capacitor bank vs APFC panel vs motor mounted capacitor comparison chart',
    'Diagram by Instrumentation Blog comparing fixed banks, automatic APFC panels and motor mounted capacitors, with the 0.90 minimum and 0.95 target power factor.',
    'Fixed Bank vs Automatic APFC Panel', s.svg())

# ================= 2. Microcontroller working principle =================
slug = 'microcontroller-working-principle'
A, A2, L = '#4338ca', '#312e81', '#e0e7ff'
s = S(650, 'Block diagram of a microcontroller with CPU, Flash, RAM, interrupt controller, bus, I/O, timers, ADC, serial ports and clock on one chip')
s.head('Inside a Microcontroller: One Chip', A2)
rect(s, 40, 52, 720, 478, '#f8fafc', A2, 3, 14)
s.t(60, 78, 'Single chip', 17, GREY, 'bold', 'start')
up = [(70, 175, ['CPU and', 'Control Unit', 'fetch, decode,', 'execute'], A, '#ffffff'),
      (260, 155, ['Flash or ROM', 'program, kept', 'at power off'], L, A2), (430, 155, ['RAM', 'working data,', 'lost when off'], L, A2),
      (600, 140, ['Interrupt', 'controller', 'urgent events'], L, A2)]
for x, w, ln, f, tc in up:
    s.box(x, 92, w, 118, ln, f, A2, tc, size=17)
    dim(s, x + w / 2, 212, x + w / 2, 250, A2)
rect(s, 70, 252, 670, 30, A2, A2, 2, 6)
s.t(405, 273, 'Data bus and address bus', 17, '#ffffff', 'bold')
lo = [(70, 155, ['I/O ports', 'digital and', 'analog pins']), (240, 160, ['Timers and', 'counters', 'delays, pulses']),
      (415, 165, ['ADC and DAC', 'analog to', 'digital and back']), (585, 155, ['UART, SPI, I2C', 'serial links', 'to other chips'])]
for x, w, ln in lo:
    s.box(x, 322, w, 106, ln, '#ffffff', A2, size=17)
    dim(s, x + w / 2, 284, x + w / 2, 320, A2)
s.box(240, 455, 330, 56, ['Clock circuit', 'paces every operation'], '#fef9c3', '#a16207', size=17)
dim(s, 147, 430, 147, 568, A)
dim(s, 662, 430, 662, 568, A)
s.box(40, 570, 300, 64, ['Real world', 'sensors, switches, relays'], L, A, size=17)
s.box(470, 570, 290, 64, ['Other chips', 'displays, memory, modems'], L, A, size=17)
fig(slug, 'microcontroller-working-principle-block-diagram',
    'microcontroller working principle block diagram with CPU, Flash, RAM, bus, I/O, timers, ADC and clock',
    'Diagram by Instrumentation Blog of the blocks inside one microcontroller chip, linked by the data and address bus, with I/O pins and serial links to the outside.',
    'Block Diagram of Microcontroller', s.svg())

s = S(570, 'Flowchart of microcontroller execution from power on, boot and initialisation to the main loop with interrupt handling')
s.head('From Power On to Output', A2)
steps = [['1. Power on', 'self check of memory'], ['2. Boot from Flash', 'set up the stack'], ['3. Initialise hardware', 'I/O, timers, peripherals'],
         ['4. Run the main loop', 'core program, again and again']]
for i, ln in enumerate(steps):
    y = 62 + i * 88
    s.box(60, y, 320, 64, ln, L if i < 3 else A, A2, '#1a2b4a' if i < 3 else '#ffffff', size=17)
    if i < 3: s.ar(220, y + 64, 220, y + 86, A2)
s.ar(220, 390, 220, 428, A2)
s.dia(220, 480, 230, 100, ['Interrupt?'], '#fff7e6', A2)
s.pl([(105, 480), (30, 480), (30, 358), (58, 358)], A2)
s.t(70, 505, 'No', 17, A2, 'bold')
s.ar(335, 480, 468, 480, A2)
s.t(400, 470, 'Yes', 17, A2, 'bold')
s.box(470, 448, 300, 64, ['Service the event', 'pause loop, run handler'], '#fef3c7', '#a16207', size=17)
s.ar(620, 448, 620, 392, A2)
s.box(470, 326, 300, 64, ['Resume the loop', 'exactly where it stopped'], '#ffffff', A2, size=17)
s.ar(470, 358, 382, 358, A2)
s.box(470, 62, 300, 200, ['Polling vs interrupt', 'Polling: the CPU keeps', 'checking every part', 'Interrupt: the part', 'calls the CPU only', 'when it needs it'], '#ffffff', A, size=17)
fig(slug, 'microcontroller-working-principle-power-on-to-loop-flowchart',
    'microcontroller execution flowchart from power on and boot to main loop and interrupts',
    'Diagram by Instrumentation Blog of the microcontroller run sequence: self check, boot from Flash, hardware setup, main loop and interrupt service with resume.',
    'What Happens From Power On to Output', s.svg())

s = S(560, 'Microcontroller versus microprocessor comparison with 8051 microcontroller specifications')
s.head('Microcontroller vs Microprocessor, and the 8051', A2)
s.box(30, 62, 360, 140, ['Microcontroller', 'CPU, memory, I/O on one chip', 'dedicated embedded task', 'lower power and cost'], L, A2, size=17)
s.box(410, 62, 360, 140, ['Microprocessor', 'needs external memory, I/O', 'general purpose computing', 'higher power and cost'], '#ffffff', A2, size=17)
s.t(400, 245, 'Real example: the 8051 microcontroller', 20, A2, 'bold')
spec = [['4 KB', 'program ROM'], ['128 bytes', 'internal RAM'], ['16 bit', 'address bus'],
        ['8 bit', 'data bus'], ['2 timers', '16 bit each'], ['Full duplex', 'UART serial port']]
for i, c in enumerate(spec):
    x = 30 + (i % 3) * 255; y = 265 + (i // 3) * 110
    s.box(x, y, 230, 90, c, A if i % 2 == 0 else '#ffffff', A2, '#ffffff' if i % 2 == 0 else A2, size=19)
s.t(400, 520, 'Flash keeps the program at power off, RAM loses its data', 17, GREY)
fig(slug, 'microcontroller-working-principle-vs-microprocessor-8051-infographic',
    'microcontroller vs microprocessor comparison and 8051 specifications chart',
    'Diagram by Instrumentation Blog comparing a microcontroller with a microprocessor and listing 8051 specs: 4 KB ROM, 128 bytes RAM, 16 bit address bus and two timers.',
    'Microcontroller vs Microprocessor', s.svg())

# ================= 3. Potentiometer working principle =================
slug = 'potentiometer-working-principle'
A, A2, L = '#c2410c', '#7c2d12', '#ffedd5'
s = S(580, 'Potentiometer wired as a voltage divider with three terminals and as a rheostat with two terminals')
s.head('Divider Mode and Rheostat Mode', A2)
s.ln(405, 60, 405, 520, '#cbd5e1', 2, '6 6')
for ox, ttl in ((0, 'Divider mode, 3 terminals'), (390, 'Rheostat mode, 2 terminals')):
    s.t(ox + 205, 82, ttl, 19, A2, 'bold')
    circ(s, ox + 90, 270, 30, '#ffffff', A2)
    s.t(ox + 90, 262, '+', 20, A2, 'bold'); s.t(ox + 90, 290, '−', 20, A2, 'bold')
    rect(s, ox + 230, 140, 30, 260, L, A2, 2.5, 3)
    s.pl([(ox + 90, 240), (ox + 90, 110), (ox + 245, 110), (ox + 245, 140)], A2, 2.5, False)
    s.raw(f'<polygon points="{ox+262},250 {ox+282},240 {ox+282},260" fill="{A}"/>')
    s.ln(ox + 282, 250, ox + 320, 250, A, 3)
s.t(52, 276, 'Vin', 18, A2, 'bold', 'end')
s.pl([(90, 300), (90, 440), (360, 440)], A2, 2.5, False)
s.ln(245, 400, 245, 440, A2)
s.ln(320, 250, 360, 250, A, 3)
dot(s, 360, 250, A); dot(s, 360, 440, A2)
dim(s, 375, 262, 375, 428, A)
s.t(388, 350, 'Vout', 17, A, 'bold', 'end')
s.ln(170, 440, 170, 452, A2); ground(s, 170, 452)
s.t(222, 128, '1', 17, A2, 'bold', 'end'); s.t(222, 420, '3', 17, A2, 'bold', 'end')
s.t(300, 238, '2 wiper', 17, A, 'bold')
s.t(220, 200, 'R1', 18, A2, 'bold', 'end'); s.t(220, 335, 'R2', 18, A2, 'bold', 'end')
s.t(205, 505, 'Vout = Vin × R2 ÷ (R1 + R2)', 18, A2, 'bold')
# rheostat side: wiper tied to top end, load in series
s.pl([(710, 250), (735, 250), (735, 110), (635, 110)], A, 3, False)
dot(s, 635, 110, A)
s.t(442, 276, 'Vs', 18, A2, 'bold', 'end')
s.pl([(635, 400), (635, 440), (580, 440)], A2, 2.5, False)
rect(s, 520, 430, 60, 20, '#ffffff', A2, 2.5)
s.pl([(520, 440), (480, 440), (480, 300)], A2, 2.5, False)
s.t(550, 478, 'Load', 17, A2, 'bold')
s.t(662, 292, 'wiper tied', 17, A, 'bold', 'start'); s.t(662, 314, 'to one end', 17, A, 'bold', 'start')
s.t(610, 335, 'R2', 18, A2, 'bold', 'end')
s.t(605, 505, 'Resistance set by wiper position', 18, A2, 'bold')
s.t(400, 555, 'Rheostat mode: almost all load current flows through the wiper, keep it small', 17, GREY)
fig(slug, 'potentiometer-working-principle-divider-and-rheostat-diagram',
    'potentiometer working principle wiring in voltage divider mode and rheostat mode',
    'Diagram by Instrumentation Blog of a potentiometer used as a three terminal voltage divider and as a two terminal rheostat in series with a load.',
    'Potentiometer Working Principle in Divider and Rheostat Modes', s.svg())

s = S(630, 'Flowchart of the potentiometer loading effect worked example with a 10k pot, 5 V supply and 10k load')
s.head('Loading Effect: 10k Pot at Mid Position', A2)
steps = [['1. 10k pot, wiper at mid', 'Vin = 5 V, R1 = R2 = 5k'], ['2. No load', 'Vout = 5 × 5k ÷ 10k = 2.5 V'],
         ['3. Add RL = 10k on the wiper', 'R2 parallel RL = 5k × 10k ÷ 15k = 3.33k'], ['4. Loaded output', 'Vout = 5 × 3.33 ÷ (5 + 3.33) = 2.0 V']]
for i, ln in enumerate(steps):
    y = 62 + i * 86
    s.box(30, y, 460, 64, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
    s.ar(260, y + 64, 260, y + 84, A2)
s.dia(260, 455, 300, 100, ['RL at least', '10 × pot value?'], '#fff7e6', A2, 17)
s.ar(410, 455, 518, 455, A2); s.t(460, 444, 'No', 17, A2, 'bold')
s.box(520, 410, 255, 90, ['Buffer the wiper', 'voltage follower', 'high input resistance'], A, A2, '#ffffff', size=17)
s.ar(260, 505, 260, 538, A2); s.t(272, 528, 'Yes', 17, A2, 'bold', 'start')
s.box(110, 540, 300, 60, ['Loading error stays small'], '#dcfce7', GREEN, size=17)
s.box(530, 62, 245, 150, ['Result', '2.5 V expected', '2.0 V measured', '20 % low, nonlinear'], '#ffffff', RED, size=17)
s.box(530, 240, 245, 120, ['Why', 'RL sits in parallel', 'with the lower part', 'of the track'], '#ffffff', A2, size=17)
fig(slug, 'potentiometer-working-principle-loading-effect-flowchart',
    'potentiometer loading effect calculation steps from 2.5 V unloaded to 2.0 V loaded',
    'Diagram by Instrumentation Blog of the loading effect example: a 10k load on a 10k pot at mid track pulls the wiper output from 2.5 V to 2.0 V.',
    'Output and Loading Effect Formula', s.svg())

s = S(560, 'Graph of linear B taper versus logarithmic A taper potentiometer resistance against rotation')
s.head('Linear (B) vs Logarithmic (A) Taper', A2)
X0, Y0, W, H = 90, 470, 380, 380
rect(s, X0, Y0 - H, W, H, '#ffffff', '#cbd5e1', 1.5)
for f in (0.25, 0.5, 0.75):
    s.ln(X0 + W * f, Y0, X0 + W * f, Y0 - H, '#e5e7eb', 1.5); s.ln(X0, Y0 - H * f, X0 + W, Y0 - H * f, '#e5e7eb', 1.5)
s.ln(X0, Y0, X0 + W, Y0 - H, A2, 4)
a = 32.0
pts = [(X0 + W * i / 50, Y0 - H * (a ** (i / 50) - 1) / (a - 1)) for i in range(51)]
s.pl([(round(x, 1), round(y, 1)) for x, y in pts], A, 4, False)
s.ln(X0, Y0, X0 + W, Y0, A2, 2.5); s.ln(X0, Y0, X0, Y0 - H, A2, 2.5)
for f, lab in ((0, '0'), (0.5, '50'), (1, '100')):
    s.t(X0 + W * f, Y0 + 24, lab, 17, A2); s.t(X0 - 8, Y0 - H * f + 6, lab, 17, A2, 'normal', 'end')
s.t(X0 + W / 2, Y0 + 48, 'Rotation, %', 17, A2, 'bold')
s.t(X0, Y0 - H - 10, 'Resistance, %', 17, A2, 'bold', 'start')
dot(s, X0 + W / 2, Y0 - H / 2, A2, 7); dot(s, X0 + W / 2, Y0 - H * 0.15, A, 7)
s.t(X0 + W / 2 - 12, Y0 - H / 2 - 12, 'Linear: 50 %', 17, A2, 'bold', 'end')
s.t(X0 + W / 2 + 12, Y0 - H * 0.15 + 26, 'Log: 10 to 20 %', 17, A, 'bold', 'start')
s.box(510, 90, 265, 150, ['B taper, linear', 'even change', 'about 50 % at half', 'set points, sensors'], '#ffffff', A2, size=17)
s.box(510, 260, 265, 150, ['A taper, log', 'slow start, fast end', 'about 10 to 20 % at half', 'audio volume'], L, A, size=17)
s.box(510, 430, 265, 84, ['Check the code', 'on every part'], '#ffffff', GREY, size=17)
fig(slug, 'potentiometer-working-principle-linear-vs-log-taper-chart',
    'linear B taper vs logarithmic A taper potentiometer resistance curve chart',
    'Diagram by Instrumentation Blog plotting resistance against rotation for a linear B taper and an audio log A taper potentiometer at half rotation.',
    'Linear vs Logarithmic Taper', s.svg())

# ================= 4. Live zero and dead zero =================
slug = 'live-zero-and-dead-zero-in-4-to-20-ma'
A, A2, L = '#15803d', '#14532d', '#dcfce7'
s = S(540, 'Signal chain from pressure transmitter to SCADA showing live zero at 4 mA and dead zero at 0 mA after a cable break')
s.head('Live Zero and Dead Zero in the Signal Chain', A2)
names = ['Transmitter', 'Field JB', 'Marshalling', 'PLC or DCS', 'SCADA']
for row, (y, c, lc, sub, cur, scada) in enumerate(((115, A, L, 'Live zero: process 0 bar, loop healthy', 'Loop current 4 mA', '0.0 bar'),
                                                   (330, RED, '#fee2e2', 'Dead zero: process 4.5 bar, cable broken', 'Loop current 0 mA', '0.0 bar'))):
    s.t(400, y - 25, sub, 19, c, 'bold')
    for i, n in enumerate(names):
        x = 30 + i * 152
        ln = [n, ('0 bar' if row == 0 else '4.5 bar')] if i == 0 else ([n, scada] if i == 4 else [n])
        s.box(x, y, 128, 80, ln, lc if i in (0, 4) else '#ffffff', c, size=17)
        if i < 4:
            if row == 1 and i == 0:
                s.ln(x + 128, y + 40, x + 140, y + 40, c, 3); s.ln(x + 146, y + 40, x + 152, y + 40, c, 3)
                s.ln(x + 136, y + 30, x + 150, y + 50, c, 3); s.ln(x + 150, y + 30, x + 136, y + 50, c, 3)
            else:
                s.ar(x + 128, y + 40, x + 150, y + 40, c)
    s.t(400, y + 112, cur, 18, c, 'bold')
s.t(400, 480, 'SCADA shows 0.0 bar in both cases, only 4 mA proves the loop is alive', 17, GREY)
s.t(400, 508, 'A healthy 0 to 6 bar loop would carry 16 mA at 4.5 bar', 17, GREY)
fig(slug, 'live-zero-and-dead-zero-signal-chain-diagram',
    'live zero and dead zero in a 4 to 20 mA loop from transmitter to SCADA',
    'Diagram by Instrumentation Blog of a pressure loop showing live zero, 4 mA at 0 bar, and dead zero, 0 mA after a cable break at 4.5 bar.',
    'What is Live Zero In Instrumentation?', s.svg())

s = S(660, 'Flowchart to tell live zero, dead zero and normal readings apart from the loop current')
s.head('Is It a Real Zero or a Loop Fault?', A2)
s.box(40, 62, 340, 60, ['Read the loop current', 'at the PLC or DCS input'], L, A2, size=17)
s.ar(210, 122, 210, 153, A2)
s.dia(210, 205, 260, 100, ['Current', 'is 0 mA?'], '#fff7e6', A2, 17)
s.ar(340, 205, 438, 205, RED); s.t(388, 195, 'Yes', 17, RED, 'bold')
s.box(440, 165, 330, 80, ['Dead zero, loop fault', 'SCADA shows a false 0'], '#fee2e2', RED, size=17)
s.ar(605, 245, 605, 273, RED)
s.box(440, 275, 330, 130, ['Check', 'broken or damaged cable', 'transmitter not powered', 'loose wiring, blown fuse', 'faulty terminal'], '#ffffff', RED, size=17)
s.ar(210, 255, 210, 418, A2); s.t(222, 300, 'No', 17, A2, 'bold', 'start')
s.dia(210, 470, 260, 100, ['Current', 'is 4 mA?'], '#fff7e6', A2, 17)
s.ar(340, 470, 438, 470, A); s.t(388, 460, 'Yes', 17, A, 'bold')
s.box(440, 430, 330, 80, ['Live zero, loop healthy', '4 mA = 0 % = 0 bar'], L, A, size=17)
s.ar(210, 520, 210, 558, A2); s.t(222, 545, 'No', 17, A2, 'bold', 'start')
s.box(40, 560, 340, 72, ['Above 4 mA: scale it', '12 mA = 3 bar, 20 mA = 6 bar'], '#ffffff', A2, size=17)
s.box(440, 560, 330, 72, ['SIS: a drop to 0 mA', 'can trigger a shutdown'], '#ffffff', GREY, size=17)
fig(slug, 'live-zero-and-dead-zero-fault-check-flowchart',
    'flowchart to tell live zero 4 mA from dead zero 0 mA loop fault',
    'Diagram by Instrumentation Blog of how to read a 4 to 20 mA loop: 0 mA means a dead zero fault, 4 mA means a live zero at 0 percent.',
    'Why is Live Zero Is Preferred?', s.svg())

s = S(540, 'Current scale from 0 to 20 mA for a 0 to 6 bar transmitter showing dead zero and live zero')
s.head('0 to 20 mA Scale for a 0 to 6 bar Transmitter', A2)
X0, PX = 80, 32
rect(s, X0, 150, 4 * PX, 40, '#fee2e2', RED, 2)
rect(s, X0 + 4 * PX, 150, 16 * PX, 40, L, A, 2)
s.t(X0 + 2 * PX, 176, 'no signal', 17, RED, 'bold')
s.t(X0 + 8 * PX, 176, 'live range', 17, A2, 'bold')
marks = [(0, '0 mA', 'Dead zero', 'fault', RED), (4, '4 mA', 'Live zero', '0 bar', A),
         (12, '12 mA', '50 %', '3 bar', A2), (16, '16 mA', '75 %', '4.5 bar', A2), (20, '20 mA', '100 %', '6 bar', A2)]
for ma, top, l1, l2, c in marks:
    x = X0 + ma * PX
    s.ln(x, 140, x, 200, c, 3)
    s.t(x, 128, top, 18, c, 'bold')
    s.t(x, 226, l1, 17, c, 'bold'); s.t(x, 248, l2, 17, GREY)
s.box(40, 285, 350, 100, ['Scaling', 'I = 4 + 16 × P ÷ 6', '4.5 bar: 4 + 12 = 16 mA'], '#ffffff', A2, size=18)
s.box(410, 285, 350, 100, ['Why not start at 0 mA?', 'a broken wire also gives 0', 'true zero and fault look alike'], '#ffffff', RED, size=17)
why = [['Fault detection', '4 to 0 mA alarms'], ['Loop power', 'min 3.5 mA'], ['Reliability', 'zero vs fault'], ['Safety', 'SIS trips on 0 mA']]
for i, c in enumerate(why): s.box(30 + i * 188, 410, 175, 80, c, L if i % 2 == 0 else '#ffffff', A2, size=17)
fig(slug, 'live-zero-and-dead-zero-current-scale-infographic',
    'live zero and dead zero on a 0 to 20 mA scale, 0 to 6 bar',
    'Diagram by Instrumentation Blog of the 4 to 20 mA scale with dead zero at 0 mA, live zero at 4 mA, 3 bar at 12 mA and 6 bar at 20 mA.',
    'Why Not Start at 0 mA?', s.svg())

# ================= 5. Voltage drop calculation =================
slug = 'voltage-drop-calculation'
A, A2, L = '#1d4ed8', '#1e3a8a', '#dbeafe'
s = S(520, 'Three phase motor feeder 415 V, 85 A over 150 m of 25 square mm copper with 17.23 V voltage drop')
s.head('Motor Feeder: 415 V, 85 A, 150 m', A2)
s.box(40, 170, 150, 120, ['Panel', '415 V', '3 phase'], L, A2, size=18)
for dy in (205, 230, 255):
    s.ln(190, dy, 570, dy, A2, 3)
s.ar(330, 285, 430, 285, RED); s.t(380, 312, 'I = 85 A', 18, RED, 'bold')
s.t(380, 150, '25 mm² copper, 150 m one way', 18, A2, 'bold')
s.t(380, 178, 'R = 0.780 Ω/km at 70 °C', 17, GREY)
circ(s, 630, 230, 58, '#ffffff', A2, 3); s.t(630, 240, 'M', 30, A2, 'bold')
s.ln(570, 205, 576, 205, A2, 3); s.ln(570, 255, 576, 255, A2, 3)
s.t(630, 318, 'Motor', 18, A2, 'bold')
rect(s, 40, 350, 720, 34, L, A2, 1.5, 6)
rect(s, 40, 350, 690, 34, A, A2, 1.5, 6)
s.t(60, 374, '415 V at panel', 17, '#ffffff', 'bold', 'start')
s.t(715, 374, '397.8 V at motor', 17, '#ffffff', 'bold', 'end')
s.box(40, 405, 720, 95, ['Vdrop = 1.732 × 85 × 150 × 0.780 ÷ 1000 = 17.23 V', '17.23 ÷ 415 × 100 = 4.15 %, within the IEC 5 % motor limit'], '#ffffff', A2, size=18)
fig(slug, 'voltage-drop-calculation-three-phase-motor-feeder-diagram',
    'voltage drop calculation for a 415 V three phase motor feeder over 150 m cable',
    'Diagram by Instrumentation Blog of an 85 A motor fed through 150 m of 25 mm² copper, losing 17.23 V or 4.15 percent between panel and motor.',
    'Worked Example 1: Three Phase Motor Feeder (IEC Method)', s.svg())

s = S(600, 'Flowchart of single phase lighting circuit voltage drop check with cable upsizing from 4 to 10 square mm')
s.head('Voltage Drop Check: Lighting Circuit', A2)
steps = [['1. Choose the formula', 'single phase: mV/A/m × I × L ÷ 1000'], ['2. Substitute values', '11 × 16 × 80 ÷ 1000 = 14.08 V'],
         ['3. Percentage of supply', '14.08 ÷ 230 × 100 = 6.12 %']]
for i, ln in enumerate(steps):
    y = 62 + i * 88
    s.box(40, y, 400, 64, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
    s.ar(240, y + 64, 240, y + 86, A2)
s.dia(240, 380, 270, 110, ['Within 3 %', 'lighting limit?'], '#fff7e6', A2, 17)
s.ar(375, 380, 478, 380, RED); s.t(425, 370, 'No', 17, RED, 'bold')
s.box(480, 345, 290, 70, ['4. Upsize the cable', '10 mm², 4.4 mV/A/m'], '#fee2e2', RED, size=17)
s.ar(625, 415, 625, 448, A2)
s.box(480, 450, 290, 100, ['5. Recalculate', '4.4 × 16 × 80 ÷ 1000', '= 5.63 V = 2.45 %'], '#ffffff', A2, size=17)
s.ar(480, 520, 402, 520, A2)
s.ar(240, 435, 240, 488, A2); s.t(252, 470, 'Yes', 17, GREEN, 'bold', 'start')
s.box(80, 490, 320, 60, ['Accept the cable size'], '#dcfce7', GREEN, size=18)
s.box(480, 62, 290, 150, ['Given', '230 V, 16 A, 80 m', '4 mm² copper', '11 mV/A/m at 70 °C'], '#ffffff', A2, size=17)
s.box(480, 232, 290, 90, ['First result', '6.12 % fails 3 %'], '#ffffff', RED, size=17)
fig(slug, 'voltage-drop-calculation-lighting-circuit-check-flowchart',
    'voltage drop calculation flowchart for a 230 V lighting circuit with cable upsizing',
    'Diagram by Instrumentation Blog of a lighting circuit check: 6.12 percent drop on 4 mm² fails the 3 percent limit, 10 mm² gives 2.45 percent.',
    'Worked Example 2: Single Phase Lighting Circuit', s.svg())

s = S(500, 'Bar chart of percentage voltage drop against cable length for 16 square mm copper at 50 A and 415 V')
s.head('Drop vs Length: 16 mm², 50 A, 415 V', A2)
data = [(50, 1.5, 6.2), (100, 3.0, 12.4), (150, 4.5, 18.6), (175, 5.2, 21.7), (200, 6.0, 24.8), (250, 7.5, 31.0), (300, 9.0, 37.2)]
B0, PXP = 395, 30
s.ln(80, B0, 770, B0, A2, 2.5); s.ln(80, B0, 80, B0 - 300, A2, 2.5)
for p in (2, 4, 6, 8, 10):
    s.ln(80, B0 - p * PXP, 770, B0 - p * PXP, '#e5e7eb', 1.5); s.t(70, B0 - p * PXP + 6, f'{p} %', 17, GREY, 'normal', 'end')
for i, (Lm, pc, v) in enumerate(data):
    x = 110 + i * 94; c = A if pc <= 5 else RED
    rect(s, x, B0 - pc * PXP, 62, pc * PXP, c, c, 1, 3)
    s.t(x + 31, B0 - pc * PXP + 24, f'{pc} %', 17, '#ffffff', 'bold')
    s.t(x + 31, B0 + 24, f'{Lm} m', 17, A2, 'bold')
s.ln(80, B0 - 5 * PXP, 770, B0 - 5 * PXP, RED, 3, '10 6')
s.t(100, B0 - 5 * PXP - 10, '5 % IEC limit', 17, RED, 'bold', 'start')
s.t(400, B0 + 56, 'Pass up to 150 m; 175 m and longer need a larger cable', 17, GREY)
s.t(400, B0 + 82, 'Doubling the length doubles the drop', 17, A2, 'bold')
fig(slug, 'voltage-drop-calculation-cable-length-vs-drop-chart',
    'voltage drop percentage vs cable length chart for 16 mm² copper at 50 A',
    'Diagram by Instrumentation Blog charting voltage drop on a 415 V, 50 A feeder in 16 mm² copper, passing to 150 m and failing 5 percent from 175 m.',
    'Effect of Cable Length on Voltage Drop', s.svg())


# ================= 6. Skin temperature measurement =================
slug = 'skin-temperature-measurement-thermocouple-pad-surface-sensor'
A, A2, L = '#9a3412', '#431407', '#fde7d9'
s = S(560, 'Welded skin thermocouple V pad on a furnace tube with heat shield, expansion loop, mounting clamps and MI cable to a head box')
s.head('Skin Thermocouple on a Furnace Tube', A2)
rect(s, 30, 425, 740, 65, '#e5e7eb', '#475569', 2.5, 6)
s.t(400, 465, 'Furnace tube: metal surface temperature is measured', 17, '#334155', 'bold')
s.raw(f'<polygon points="175,425 225,425 218,398 182,398" fill="{L}" stroke="{A2}" stroke-width="2.5"/>')
dot(s, 200, 421, RED, 6)
path(s, 'M140 425 Q200 300 260 425', A, 4)
for x0 in (95, 135):
    s.ar(x0, 150, x0 + 70, 330, ORANGE, 3, '8 6')
s.t(100, 132, 'Flame radiant heat', 18, ORANGE, 'bold')
s.pl([(225, 408), (305, 408)], A2, 3.5, False)
circ(s, 330, 386, 22, 'none', A2, 3.5)
s.pl([(330, 408), (700, 408), (700, 260)], A2, 3.5, False)
for cx in (470, 600):
    rect(s, cx - 8, 398, 16, 27, '#475569', '#334155', 1.5, 2)
s.box(620, 200, 150, 60, ['Head box', 'to transmitter'], L, A2, size=17)
s.ln(245, 375, 320, 300, GREY, 2); s.t(325, 296, 'Heat shield blocks radiation', 17, A, 'bold', 'start')
s.t(330, 352, 'Expansion loop', 17, A2, 'bold')
s.ln(470, 396, 490, 380, GREY, 2); s.ln(600, 396, 580, 380, GREY, 2)
s.t(535, 374, 'Mounting clamps', 17, A2, 'bold')
s.t(30, 395, 'V pad welded,', 17, A2, 'bold', 'start'); s.t(30, 416, 'hot junction', 17, RED, 'bold', 'start')
s.ln(140, 405, 176, 412, GREY, 2)
s.t(690, 340, 'MI cable', 17, A2, 'bold', 'end')
s.t(400, 520, 'Clamps every 300 to 600 mm keep the cable on the tube', 17, GREY)
s.t(400, 545, 'Above 600 °C use Type N or K; above 1000 °C Type S or R', 17, GREY)
fig(slug, 'skin-temperature-measurement-thermocouple-pad-furnace-tube-diagram',
    'skin temperature measurement with a welded thermocouple pad, heat shield and expansion loop',
    'Diagram by Instrumentation Blog of a welded V pad skin thermocouple on a furnace tube with heat shield, expansion loop, mounting clamps and MI cable.',
    'Thermocouple Pad (Skin Thermocouple): Construction and Installation', s.svg())

s = S(510, 'Decision flowchart for choosing a skin temperature sensor for furnace tubes, heat tracing, spot checks and cryogenic lines')
s.head('Which Skin Sensor for Which Surface?', A2)
s.box(250, 58, 300, 52, ['What are you measuring?'], A, A2, '#ffffff', size=18)
s.ln(400, 110, 400, 135, A2); s.ln(107, 135, 692, 135, A2)
cats = [['Furnace or', 'reactor tube'], ['Heat traced', 'line 50 to 150 °C'], ['Spot check or', 'energy audit'], ['Cryogenic', 'LNG, LN2 lines']]
res = [['Welded V pad', 'heat shield', 'expansion loop', 'Type N or K'], ['Pipe clamp', 'Type K, paste', 'insulation wrap', '4 to 20 mA'],
       ['Spring or', 'magnetic probe', 'paste, then wait', 'read top of pipe'], ['Adhesive patch', 'or spring clamp', 'Type T', 'extra settle time']]
for i in range(4):
    x = 20 + i * 195
    s.ar(x + 87, 135, x + 87, 158, A2)
    s.box(x, 160, 175, 66, cats[i], L, A2, size=17)
    s.ar(x + 87, 226, x + 87, 256, A2)
    s.box(x, 258, 175, 120, res[i], '#ffffff', A2, size=17)
    s.ar(x + 87, 378, x + 87, 408, A2)
s.box(20, 410, 175, 70, ['Permanent', 'cut to remove'], '#fee2e2', RED, size=17)
s.box(215, 410, 565, 70, ['Removable', 'no welding, fits on a live line'], '#dcfce7', GREEN, size=17)
fig(slug, 'skin-temperature-measurement-sensor-selection-flowchart',
    'skin temperature measurement sensor selection by application, furnace, heat tracing, spot check, cryogenic',
    'Diagram by Instrumentation Blog of how to pick a skin sensor: welded V pad for furnace tubes, clamps for heat tracing, probes for audits, Type T for cryogenics.',
    'Selection Guide: Which Sensor Type to Use', s.svg())

s = S(520, 'Error sources in surface temperature measurement and skin temperature compared with fluid temperature')
s.head('Why a Skin Reading Can Be Wrong', A2)
errs = [(['Contact gap: reads low', 'fix: paste or a full weld'], '#dbeafe', '#1d4ed8'), (['Conduction: reads low', 'run the cable along the surface'], '#dbeafe', '#1d4ed8'),
        (['Radiation: reads high', 'fix: heat shield over junction'], '#fee2e2', RED), (['Convection: reads low', 'insulate over the sensor'], '#dbeafe', '#1d4ed8'),
        (['Thermal lag: slow', 'wait 5 min with a pipe clamp'], '#f3f4f6', GREY)]
for i, (ln, f, c) in enumerate(errs):
    s.box(30, 62 + i * 84, 430, 70, ln, f, c, size=17)
s.t(625, 78, 'Fluid at 200 °C', 18, A2, 'bold')
B0 = 430; k = 1.5
bars = [('Fluid', 200, '200 °C', A), ('Bare skin', 190, '185 to 195', ORANGE), ('Insulated', 45, '30 to 60', '#1d4ed8')]
for i, (n, v, lab, c) in enumerate(bars):
    x = 505 + i * 90
    rect(s, x, B0 - v * k, 60, v * k, c, c, 1, 3)
    s.t(x + 30, B0 - v * k - 10, lab, 17, c, 'bold')
    s.t(x + 30, B0 + 24, n, 17, A2, 'bold')
s.ln(490, B0, 780, B0, A2, 2.5)
s.t(400, 500, 'Skin temperature is not fluid temperature', 17, GREY)
fig(slug, 'skin-temperature-measurement-error-sources-infographic',
    'skin temperature measurement error sources and skin vs fluid temperature chart',
    'Diagram by Instrumentation Blog of five surface measurement errors and how a 200 °C fluid shows 185 to 195 °C on bare pipe and 30 to 60 °C insulated.',
    'Measurement Error Sources in Skin Temperature Measurement', s.svg())

# ================= 7. LED resistor calculation =================
slug = 'led-resistor-calculation'
A, A2, L = '#7e22ce', '#3b0764', '#f3e8ff'
def led(s, x, y, c=RED):
    s.raw(f'<polygon points="{x-16},{y-16} {x-16},{y+16} {x+14},{y}" fill="{c}" stroke="{A2}" stroke-width="2.5"/>')
    s.ln(x + 14, y - 16, x + 14, y + 16, A2, 3)
    s.ar(x - 2, y - 20, x + 10, y - 40, c, 2); s.ar(x + 8, y - 18, x + 20, y - 38, c, 2)
s = S(560, 'Circuit of three red LEDs in series with a 330 ohm resistor on a 12 V supply')
s.head('Three Red LEDs on 12 V: Solved Example', A2)
s.pl([(100, 250), (100, 160), (210, 160)], A2, 2.5, False)
rect(s, 210, 148, 90, 24, L, A2, 2.5, 3)
s.t(255, 205, '330 Ω', 18, A2, 'bold')
s.t(255, 128, '6 V', 18, A, 'bold')
s.ln(300, 160, 374, 160, A2)
for i, x in enumerate((390, 510, 630)):
    led(s, x, 160)
    if i < 2: s.ln(x + 14, 160, x + 104, 160, A2)
    s.t(x, 205, '2 V', 18, RED, 'bold')
s.pl([(644, 160), (720, 160), (720, 380), (100, 380), (100, 268)], A2, 2.5, False)
s.ln(78, 250, 122, 250, A2, 3.5); s.ln(88, 268, 112, 268, A2, 3.5)
s.t(135, 248, '+', 20, A2, 'bold'); s.t(60, 266, '12 V', 18, A2, 'bold', 'end')
s.ar(480, 380, 360, 380, A, 3)
s.t(420, 410, 'If = 18.2 mA', 18, A, 'bold')
s.box(40, 440, 720, 100, ['R = (12 − 3 × 2) ÷ 0.020 = 300 Ω, next E12 up is 330 Ω',
                          'If = 6 ÷ 330 = 18.2 mA,  P = 6² ÷ 330 = 109 mW, use 1/4 W'], '#ffffff', A2, size=18)
fig(slug, 'led-resistor-calculation-three-leds-12v-circuit-diagram',
    'LED resistor calculation circuit with three red LEDs and a 330 ohm resistor on 12 V',
    'Diagram by Instrumentation Blog of three red LEDs in series with a 330 Ω resistor on 12 V, dropping 6 V across the resistor at 18.2 mA.',
    'Solved Example: Three LEDs on 12 V', s.svg())

s = S(600, 'Six step LED resistor calculation flowchart with a 5 V red LED example')
s.head('LED Resistor in Six Steps', A2)
steps = [['1. Read the datasheet', 'minimum Vf, recommended If'], ['2. Total the drop', 'N × Vf for LEDs in series'],
         ['3. Apply the formula', 'R = (Vs − N × Vf) ÷ If, If in A'], ['4. Round up', 'next E12 or E24 value'],
         ['5. Check power', 'P = If² × R, rating at least 2×'], ['6. Test', 'measure the resistor voltage']]
ex = ['Vf 2 V, If 20 mA', 'N = 1, drop 2 V', '(5 − 2) ÷ 0.020 = 150 Ω', '150 Ω is an E12 value', '0.06 W, use 1/4 W', 'about 3 V across R']
s.t(605, 72, 'Example: 5 V, one red LED', 18, A, 'bold')
for i, ln in enumerate(steps):
    y = 88 + i * 84
    s.box(30, y, 380, 64, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 5: s.ar(220, y + 64, 220, y + 82, A2)
    s.ln(410, y + 32, 448, y + 32, GREY, 2, '5 4')
    s.box(450, y + 7, 320, 50, [ex[i]], '#ffffff', A, size=17, bold_first=False)
fig(slug, 'led-resistor-calculation-six-steps-flowchart',
    'LED resistor calculation steps with a 5 V red LED example giving 150 ohms',
    'Diagram by Instrumentation Blog of the six LED resistor steps from datasheet to test, worked for a red LED on 5 V at 20 mA giving 150 Ω.',
    'LED Resistor Calculation Steps', s.svg())

s = S(560, 'Bar chart of typical LED forward voltage by colour with ranges at 20 mA')
s.head('LED Forward Voltage by Colour', A2)
data = [('Infrared', 1.2, 1.0, 1.6, '#7f1d1d'), ('Red', 1.8, 1.6, 2.2, '#dc2626'), ('Orange', 2.0, 1.8, 2.3, '#ea580c'), ('Yellow', 2.1, 1.8, 2.4, '#eab308'),
        ('Green', 2.1, 1.9, 2.4, '#16a34a'), ('Blue', 3.3, 3.0, 3.6, '#2563eb'), ('White', 3.3, 3.0, 3.6, '#e5e7eb'), ('UV', 3.5, 3.2, 4.0, '#7c3aed')]
X0, K = 150, 120
for v in (1, 2, 3, 4):
    s.ln(X0 + v * K, 62, X0 + v * K, 472, '#e5e7eb', 1.5); s.t(X0 + v * K, 494, f'{v} V', 17, GREY)
for i, (n, t, lo, hi, c) in enumerate(data):
    y = 70 + i * 50
    s.t(X0 - 12, y + 24, n, 18, A2, 'bold', 'end')
    rect(s, X0, y + 6, t * K, 26, c, A2 if n == 'White' else c, 1.5, 3)
    s.ln(X0 + lo * K, y + 19, X0 + hi * K, y + 19, '#111827', 2.5)
    s.ln(X0 + lo * K, y + 10, X0 + lo * K, y + 28, '#111827', 2.5); s.ln(X0 + hi * K, y + 10, X0 + hi * K, y + 28, '#111827', 2.5)
    s.t(X0 + hi * K + 12, y + 25, f'{t} V', 17, A2, 'bold', 'start')
s.ln(X0, 62, X0, 472, A2, 2.5)
s.t(400, 530, 'Bar = typical Vf, whisker = range. Design with the lowest Vf.', 17, GREY)
fig(slug, 'led-resistor-calculation-forward-voltage-by-colour-chart',
    'LED forward voltage chart by colour from infrared 1.2 V to UV 3.5 V',
    'Diagram by Instrumentation Blog charting typical LED forward voltage and range by colour, from 1.2 V infrared and 1.8 V red to 3.3 V blue and white.',
    'LED Forward Voltage Chart by Colour', s.svg())

# ================= 8. PSV sizing =================
slug = 'safety-relief-valve-psv-sizing'
A, A2, L = '#be123c', '#4c0519', '#ffe4e6'
s = S(590, 'Pressure vessel protected by a spring loaded safety relief valve discharging to a flare header with relief scenarios')
s.head('PSV on a Vessel: What Sets the Relief Load', A2)
rect(s, 120, 210, 180, 250, '#f1f5f9', A2, 3, 40)
s.t(210, 340, 'Vessel', 18, A2, 'bold')
s.ln(210, 210, 210, 162, A2, 3)
s.raw(f'<polygon points="192,162 228,162 210,128" fill="{L}" stroke="{A2}" stroke-width="2.5"/>')
s.raw(f'<polygon points="244,110 244,146 210,128" fill="{L}" stroke="{A2}" stroke-width="2.5"/>')
s.pl([(210, 128), (210, 118), (198, 112), (222, 104), (198, 96), (222, 88), (198, 80), (210, 74), (210, 64)], A, 3, False)
s.t(240, 75, 'Spring sets the set pressure', 17, A, 'bold', 'start')
s.ar(244, 128, 418, 128, A2, 3)
s.box(420, 98, 170, 60, ['Flare header'], L, A2, size=18)
s.ar(590, 128, 650, 128, A2, 3); s.t(660, 134, 'to flare', 17, GREY, 'normal', 'start')
for fx in (150, 190, 230, 270):
    s.raw(f'<path d="M{fx-14} 500 Q{fx-12} 478 {fx} 466 Q{fx+12} 478 {fx+14} 500 Z" fill="#fb923c" stroke="{ORANGE}" stroke-width="2"/>')
s.t(210, 525, 'External fire', 18, ORANGE, 'bold')
s.box(400, 210, 370, 230, ['Relief scenarios', 'blocked outlet', 'external fire, often governs', 'control valve failure', 'thermal expansion', 'size for the largest load'], '#ffffff', A, size=17)
s.t(400, 570, 'P1 = set pressure + allowable overpressure + atmospheric', 18, A2, 'bold')
fig(slug, 'safety-relief-valve-psv-sizing-vessel-relief-system-diagram',
    'safety relief valve (PSV) sizing setup with vessel, spring loaded PSV, flare header and fire case',
    'Diagram by Instrumentation Blog of a vessel protected by a spring loaded PSV discharging to a flare header, with the relief scenarios that set the load.',
    'Why PSV Sizing Is a Structured Calculation, Not a Guess', s.svg())

s = S(630, 'Four step PSV sizing flowchart from relief scenario to API 526 orifice selection')
s.head('PSV Sizing: 4 Steps', A2)
steps = [['1. Find the governing scenario', 'blocked outlet, fire, CV failure, thermal'], ['2. Relieving pressure P1', 'set + overpressure + atmospheric'],
         ['3. Required area, API 520', 'gas, vapor or liquid formula'], ['4. Compare with API 526', 'standard orifice letters']]
for i, ln in enumerate(steps):
    y = 62 + i * 86
    s.box(30, y, 450, 64, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
    s.ar(255, y + 64, 255, y + 84, A2)
s.dia(255, 455, 300, 100, ['Orifice area at least', 'the calculated area?'], '#fff7e6', A2, 17)
s.ar(405, 455, 538, 455, RED); s.t(470, 444, 'No', 17, RED, 'bold')
s.box(540, 420, 230, 70, ['Next larger', 'orifice letter'], '#fee2e2', RED, size=17)
s.pl([(655, 420), (655, 352), (482, 352)], A2)
s.ar(255, 505, 255, 538, A2); s.t(267, 528, 'Yes', 17, GREEN, 'bold', 'start')
s.box(70, 540, 370, 64, ['Select it', 'never round down'], '#dcfce7', GREEN, size=18)
s.box(520, 62, 250, 170, ['Type by back pressure', 'Conventional: low', 'Bellows: variable', 'Pilot: tight shutoff', 'Power: external'], '#ffffff', A, size=17)
s.box(520, 250, 250, 82, ['Also check', 'Kb, inlet and outlet loss'], '#ffffff', GREY, size=17)
fig(slug, 'safety-relief-valve-psv-sizing-four-steps-flowchart',
    'PSV sizing flowchart from relief scenario to API 526 orifice selection',
    'Diagram by Instrumentation Blog of the four PSV sizing steps: governing scenario, relieving pressure, API 520 area and the next larger API 526 orifice.',
    'Safety Relief Valve (PSV) Sizing: 4 Essential Steps', s.svg())

s = S(570, 'API 520 gas and vapor PSV sizing formula with worked example and API 526 orifice selection')
s.head('API 520 Gas Sizing: Worked Example', A2)
s.box(30, 58, 740, 64, ['A = W ÷ (C × Kd × P1 × Kb × Kc) × √(T × Z ÷ M)'], A, A2, '#ffffff', size=22)
s.box(30, 140, 360, 130, ['Inputs', 'W 5,000 lb/hr, C 315', 'Kd 0.975, P1 165 psia', 'T 610 °R, Z 1.0, M 44'], '#ffffff', A2, size=17)
s.box(410, 140, 360, 130, ['Result', '5000 ÷ 50,676 = 0.0987', '√(610 ÷ 44) = 3.72', 'A ≈ 0.0987 × 3.72 = 0.367 in²'], L, A, size=17)
s.t(400, 310, 'API 526 effective orifice areas, in²', 19, A2, 'bold')
ors = [('D', '0.110'), ('E', '0.196'), ('F', '0.307'), ('G', '0.503'), ('H', '0.785'), ('J', '1.287')]
for i, (l, ar_) in enumerate(ors):
    x = 40 + i * 122
    if l == 'G': f, c, tc = GREEN, GREEN, '#ffffff'
    elif l == 'F': f, c, tc = '#fee2e2', RED, RED
    else: f, c, tc = '#ffffff', A2, A2
    s.box(x, 330, 104, 90, [l, ar_], f, c, tc, size=22)
s.t(40 + 2 * 122 + 52, 450, 'too small', 17, RED, 'bold')
s.t(40 + 3 * 122 + 52, 450, 'select G', 17, GREEN, 'bold')
s.t(400, 500, '0.307 is below 0.367 in², so F fails; G at 0.503 in² is the next size up', 17, GREY)
s.t(400, 530, 'Kb = Kc = 1.0: conventional valve, no rupture disk', 17, GREY)
fig(slug, 'safety-relief-valve-psv-sizing-api-520-formula-infographic',
    'safety relief valve (PSV) sizing API 520 formula example giving 0.367 square inch',
    'Diagram by Instrumentation Blog of the API 520 gas sizing example giving 0.367 in², with API 526 orifice areas showing G as the next size up.',
    'The API 520 Gas and Vapor Sizing Formula', s.svg())

# ================= 9. Step and touch voltage =================
slug = 'step-and-touch-voltage-ieee-80'
A, A2, L = '#0e7490', '#164e63', '#cffafe'
def person(s, x, y, c=A2, stride=0, reach=None):
    circ(s, x, y - 92, 11, '#ffffff', c, 2.5)
    s.ln(x, y - 81, x, y - 40, c, 3)
    s.ln(x, y - 40, x - 12 - stride, y, c, 3); s.ln(x, y - 40, x + 12 + stride, y, c, 3)
    if reach: s.ln(x, y - 70, reach[0], reach[1], c, 3); s.ln(x, y - 70, x + 18, y - 50, c, 3)
    else: s.ln(x, y - 70, x - 18, y - 50, c, 3); s.ln(x, y - 70, x + 18, y - 50, c, 3)
s = S(560, 'Earth fault raising grid potential with surface voltage profile, touch voltage at a structure and step voltage outside the grid')
s.head('Step and Touch Voltage During an Earth Fault', A2)
def V(x):
    if x < 160: return 100 + 140 * (1 - math.exp(-(160 - x) / 100))
    if x > 560: return 100 + 140 * (1 - math.exp(-(x - 560) / 100))
    return 100 + 40 * math.sin(math.pi * (x - 160) / 80) ** 2
s.ln(30, 95, 770, 95, RED, 2, '8 6')
s.t(400, 84, 'GPR: grid voltage above remote earth', 17, RED, 'bold')
s.pl([(x, round(V(x), 1)) for x in range(30, 771, 5)], A, 3.5, False)
s.t(40, 255, 'Surface potential', 17, A, 'bold', 'start')
GY = 380
rect(s, 120, GY, 480, 16, '#d6d3d1', '#78716c', 1.5)
s.ln(30, GY, 770, GY, '#57534e', 3)
s.t(460, GY + 36, 'Crushed rock layer', 17, '#57534e', 'bold')
for gx in range(160, 561, 80): circ(s, gx, 450, 7, A2, A2, 1)
s.t(600, 456, 'Earth grid', 17, A2, 'bold', 'start')
for gx in (160, 320, 480):
    s.ar(gx, 460, gx, 505, RED, 2.5)
s.t(600, 490, 'Fault current', 17, RED, 'bold', 'start'); s.t(600, 512, 'into the soil', 17, RED, 'bold', 'start')
rect(s, 292, 260, 16, 120, '#94a3b8', A2, 2)
s.box(270, 228, 60, 32, ['HV'], '#e2e8f0', A2, size=17)
s.ln(300, 380, 300, 444, A2, 2.5)
person(s, 370, GY, A2, 0, (306, 300))
dim(s, 360, 97, 360, 138, RED)
s.t(360, 172, 'Touch', 17, RED, 'bold')
person(s, 640, GY, A2, 18)
s.ln(610, 155, 610, 370, GREY, 1.5, '4 4'); s.ln(670, 193, 670, 370, GREY, 1.5, '4 4')
dot(s, 610, round(V(610), 1), RED, 6); dot(s, 670, round(V(670), 1), RED, 6)
s.t(735, 140, 'Step', 17, RED, 'bold', 'end')
dim(s, 610, 400, 670, 400, A2); s.t(640, 424, '1 m', 17, A2, 'bold')
s.t(400, 540, 'Touch: hand on grounded metal to feet. Step: foot to foot, 1 m apart.', 17, GREY)
fig(slug, 'step-and-touch-voltage-earth-grid-potential-diagram',
    'step and touch voltage during an earth fault with surface potential profile over a grid',
    'Diagram by Instrumentation Blog of ground potential rise over an earth grid, with touch voltage at a grounded structure and step voltage across a 1 m stride.',
    'What Is Step and Touch Voltage?', s.svg())

s = S(690, 'Earthing design flowchart checking ground potential rise, touch voltage and step voltage against IEEE 80 limits')
s.head('Earth Grid Safety Checks', A2)
s.box(30, 60, 450, 64, ['1. Ground potential rise', 'GPR = grid resistance × fault current'], L, A2, size=17)
s.ar(255, 124, 255, 158, A2)
s.dia(255, 210, 280, 100, ['GPR below the', 'touch limit?'], '#fff7e6', A2, 17)
s.ar(395, 210, 538, 210, GREEN); s.t(465, 200, 'Yes', 17, GREEN, 'bold')
s.box(540, 175, 230, 70, ['Safe with little', 'extra analysis'], '#dcfce7', GREEN, size=17)
s.ar(255, 260, 255, 298, A2); s.t(267, 285, 'No', 17, RED, 'bold', 'start')
s.box(30, 300, 450, 64, ['2. Worst touch voltage', 'grid corners and fences'], '#ffffff', A2, size=17)
s.ar(255, 364, 255, 384, A2)
s.box(30, 386, 450, 64, ['3. Worst step voltage', 'at the grid edge'], '#ffffff', A2, size=17)
s.ar(255, 450, 255, 478, A2)
s.dia(255, 530, 280, 100, ['Both below', 'IEEE 80 limits?'], '#fff7e6', A2, 17)
s.ar(395, 530, 508, 530, RED); s.t(450, 520, 'No', 17, RED, 'bold')
s.box(510, 455, 265, 150, ['Improve design', 'denser earth grid', 'crushed rock layer', 'rods, bond fences', 'faster fault clearing'], '#fee2e2', RED, size=17)
s.pl([(642, 455), (642, 332), (482, 332)], A2)
s.ar(255, 580, 255, 608, A2); s.t(267, 600, 'Yes', 17, GREEN, 'bold', 'start')
s.box(90, 610, 330, 56, ['Design passes'], '#dcfce7', GREEN, size=18)
fig(slug, 'step-and-touch-voltage-earthing-design-check-flowchart',
    'earthing design flowchart checking GPR, touch and step voltage against IEEE 80',
    'Diagram by Instrumentation Blog of the three earthing checks: ground potential rise, worst touch voltage and worst step voltage, with fixes when limits are exceeded.',
    '3 Lifesaving Checks in Earthing Design', s.svg())

s = S(540, 'IEEE 80 tolerable touch and step voltage formulas with bare soil and crushed rock results')
s.head('IEEE 80 Tolerable Limits, 70 kg, 0.5 s', A2)
s.box(30, 58, 740, 100, ['E touch = (1000 + 1.5 × Cs × ρs) × 0.157 ÷ √ts', 'E step = (1000 + 6 × Cs × ρs) × 0.157 ÷ √ts'], L, A2, size=20, bold_first=False)
X0, K = 230, 0.52
bars = [('Touch, bare soil', 255, '(1000 + 150) × 0.157 ÷ 0.707', A), ('Step, bare soil', 355, '(1000 + 600) × 0.157 ÷ 0.707', A2),
        ('Touch, crushed rock', 921, '(1000 + 3150) × 0.157 ÷ 0.707', GREEN)]
for i, (n, v, calc, c) in enumerate(bars):
    y = 190 + i * 92
    s.t(X0 - 12, y + 30, n.split(', ')[0], 18, c, 'bold', 'end'); s.t(X0 - 12, y + 52, n.split(', ')[1], 17, GREY, 'normal', 'end')
    rect(s, X0, y + 14, v * K, 34, c, c, 1, 4)
    s.t(X0 + v * K + 10, y + 38, f'{v} V', 18, c, 'bold', 'start')
    s.t(X0 + 4, y + 72, calc, 17, GREY, 'normal', 'start')
s.box(30, 462, 740, 66, ['Bare soil 100 Ω·m, Cs = 1; crushed rock 3000 Ω·m, Cs about 0.7', 'A 50 kg person uses 0.116 instead of 0.157, a lower limit'], '#ffffff', GREY, size=17, bold_first=False)
fig(slug, 'step-and-touch-voltage-ieee-80-limits-infographic',
    'step and touch voltage IEEE 80 limits: 255 V, 355 V and 921 V',
    'Diagram by Instrumentation Blog of the IEEE 80 touch and step formulas, giving 255 V and 355 V on bare soil and 921 V touch on crushed rock.',
    'IEEE 80 Tolerable Limit Formulas', s.svg())

# ================= 10. Volume booster =================
slug = 'pneumatic-volume-booster-control-valve'
A, A2, L = '#4d7c0f', '#1a2e05', '#ecfccb'
s = S(560, 'Volume booster hookup between valve positioner and actuator with common supply regulator, bypass needle and exhaust')
s.head('Volume Booster Hookup on a Control Valve', A2)
s.box(60, 120, 170, 80, ['Positioner', 'sets position'], L, A2, size=17)
s.ar(145, 72, 145, 118, A2); s.t(160, 80, '4 to 20 mA from controller', 17, GREY, 'normal', 'start')
s.box(60, 395, 170, 70, ['Filter', 'regulator'], '#ffffff', A2, size=17)
s.ar(15, 430, 58, 430, A2, 4)
s.t(30, 490, 'Supply air', 17, A2, 'bold', 'start')
s.ar(145, 395, 145, 202, A2, 2)
s.t(155, 300, 'common supply', 17, GREY, 'normal', 'start')
s.pl([(230, 430), (378, 430)], A, 7, False)
s.t(305, 420, 'high flow', 17, A, 'bold')
s.pl([(230, 160), (465, 160), (465, 248)], A2, 2, True)
s.t(350, 150, 'signal, small flow', 17, A2, 'bold')
s.box(380, 250, 170, 190, ['Volume', 'booster', '1:1 relay'], '#ffffff', A2, size=18)
s.pl([(465, 200), (585, 200), (585, 300)], A2, 2, False)
s.raw(f'<polygon points="575,232 595,232 585,246" fill="#ffffff" stroke="{A2}" stroke-width="2"/>')
s.raw(f'<polygon points="575,260 595,260 585,246" fill="#ffffff" stroke="{A2}" stroke-width="2"/>')
s.t(600, 252, 'Bypass needle', 17, A2, 'bold', 'start')
s.ln(550, 300, 610, 300, A, 7)
rect(s, 610, 268, 160, 64, '#f1f5f9', A2, 3, 26)
s.t(690, 306, 'Actuator', 17, A2, 'bold')
s.ln(690, 332, 690, 456, A2, 4)
s.ln(600, 470, 780, 470, A2, 3)
hvalve(s, 690, 470, A2, 14)
s.ar(465, 440, 465, 490, GREY, 3)
s.t(480, 505, 'Large exhaust', 17, GREY, 'bold', 'start')
s.t(400, 545, 'Positioner sets the position, the booster only adds air flow', 17, GREY)
fig(slug, 'volume-booster-positioner-actuator-hookup-diagram',
    'volume booster in control valve hookup between positioner and actuator with bypass needle',
    'Diagram by Instrumentation Blog of a volume booster piped between positioner and actuator, sharing one regulator, with bypass needle and large exhaust port.',
    'What Is a Volume Booster?', s.svg())

s = S(620, 'Flowchart of how a volume booster relay responds to small and large signal changes')
s.head('How the Booster Relay Responds', A2)
s.box(230, 58, 340, 56, ['Positioner signal changes'], L, A2, size=18)
s.ar(400, 114, 400, 143, A2)
s.dia(400, 190, 260, 90, ['Small step?'], '#fff7e6', A2, 18)
s.ar(530, 190, 565, 190, A2); s.t(548, 178, 'Yes', 17, A2, 'bold')
s.box(567, 150, 218, 82, ['Flow via bypass needle', 'main ports stay closed', 'smooth, precise move'], '#ffffff', A2, size=17)
s.ar(400, 235, 400, 278, A2); s.t(412, 262, 'No', 17, A2, 'bold', 'start')
s.dia(400, 330, 280, 100, ['Signal above', 'booster output?'], '#fff7e6', A2, 17)
s.pl([(260, 330), (170, 330), (170, 408)], A2); s.t(215, 320, 'Yes', 17, A2, 'bold')
s.pl([(540, 330), (630, 330), (630, 408)], A2); s.t(585, 320, 'No', 17, A2, 'bold')
s.box(30, 410, 280, 66, ['Supply port opens', 'actuator fills fast'], L, A, size=17)
s.box(490, 410, 280, 66, ['Exhaust port opens', 'actuator vents fast'], '#ffffff', A, size=17)
s.pl([(170, 476), (170, 562), (228, 562)], A2); s.pl([(630, 476), (630, 562), (572, 562)], A2)
s.box(230, 530, 340, 64, ['Balance', 'output = signal, ports close'], A, A2, '#ffffff', size=17)
fig(slug, 'volume-booster-relay-operation-flowchart',
    'volume booster relay operation flowchart for small steps, filling and exhausting',
    'Diagram by Instrumentation Blog of the booster relay logic: small steps pass the bypass needle, large steps open the supply or exhaust port until balance.',
    'Inside the Booster: How the Relay Works', s.svg())

s = S(560, 'Actuator fill time with and without a volume booster and anti surge valve air flow example')
s.head('Stroking Time: With and Without a Booster', A2)
s.box(30, 58, 360, 90, ['Free air', 'Vfree = V × (P + 1.013) ÷ 1.013'], L, A2, size=17)
s.box(410, 58, 360, 90, ['Fill time', 't = Vfree ÷ Q × 60'], L, A2, size=17)
s.t(400, 185, '20 L actuator at 4 bar g: Vfree = 20 × 5.013 ÷ 1.013 = 98.97 L', 17, A2, 'bold')
X0, K = 60, 15
for i, (lab, t, q, c) in enumerate((('With booster, 1500 Nl/min', 3.96, 1500, A), ('Positioner only, 150 Nl/min', 39.59, 150, RED))):
    y = 215 + i * 85
    s.t(X0, y + 10, lab, 17, c, 'bold', 'start')
    rect(s, X0, y + 20, t * K, 34, c, c, 1, 4)
    s.t(X0 + t * K + 10, y + 44, f'{t} s', 18, c, 'bold', 'start')
s.t(400, 405, 'Ten times the flow gives one tenth of the stroke time', 17, GREY)
s.box(30, 430, 740, 105, ['Anti surge valve: 30 L at 5 bar g, open in 2 s', 'Vfree = 30 × 6.013 ÷ 1.013 = 178.07 L',
                          'Q = 178.07 ÷ 2 × 60 = 5342 Nl/min, one or two large boosters'], '#ffffff', A, size=17)
fig(slug, 'volume-booster-stroking-time-air-flow-infographic',
    'volume booster stroking time 3.96 s vs 39.59 s and anti surge flow chart',
    'Diagram by Instrumentation Blog of actuator fill time: a 20 L actuator fills in 3.96 s with a booster against 39.59 s on the positioner alone.',
    'Stroking Time and Air Volume Formula', s.svg())

if __name__ == '__main__': main()
