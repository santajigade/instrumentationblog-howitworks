import sys, math; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'
RED = '#dc2626'
GREEN = '#15803d'
CAP = 'Diagram by Instrumentation Blog '

def dot(s, x, y, c='#1a2b4a', r=5): s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def rect(s, x, y, w, h, fill='#ffffff', stroke='#1a2b4a', sw=2.5, rx=0, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    s.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
def circ(s, x, y, r, fill='#ffffff', stroke='#1a2b4a', sw=2.5):
    s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def ground(s, x, y, c='#1a2b4a'):
    s.ln(x - 18, y, x + 18, y, c, 3); s.ln(x - 11, y + 8, x + 11, y + 8, c, 3); s.ln(x - 4, y + 16, x + 4, y + 16, c, 3)
def card(s, x, y, w, h, big, lines, c, fill='#ffffff', bsize=26):
    rect(s, x, y, w, h, fill, c, 2.5, 10)
    s.t(x + w / 2, y + 38, big, bsize, c, 'bold')
    for i, ln in enumerate(lines): s.t(x + w / 2, y + 68 + i * 24, ln, 17, '#1a2b4a')
def coil(s, x, y, n, r, c, sw=3):
    d = f'M{x} {y} ' + ' '.join(f'a{r} {r} 0 0 1 0 {2*r}' for _ in range(n))
    s.raw(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{sw}"/>')
def gauge(s, x, y, r, c):
    circ(s, x, y, r, '#ffffff', c, 3)
    s.raw(f'<path d="M{x-r*0.7:.1f} {y+r*0.3:.1f} A{r*0.8:.1f} {r*0.8:.1f} 0 0 1 {x+r*0.7:.1f} {y+r*0.3:.1f}" fill="none" stroke="{c}" stroke-width="2"/>')
    s.ln(x, y, x + r * 0.45, y - r * 0.55, RED, 3); dot(s, x, y, c, 4)
def bowtie(s, x, y, c, f='#ffffff'):
    s.raw(f'<polygon points="{x-18},{y-12} {x-18},{y+12} {x+18},{y-12} {x+18},{y+12}" fill="{f}" stroke="{c}" stroke-width="2.5"/>')

# ================= 1. Dead weight pressure tester =================
slug = 'dead-weight-pressure-tester'
A, A2, L, OIL = '#b45309', '#78350f', '#fef3c7', '#fcd34d'

s = S(520, 'Dead weight pressure tester parts: weights on a vertical piston, screw pump, oil and gauge under test')
s.head('Dead Weight Pressure Tester Parts and Working', A2)
rect(s, 190, 352, 430, 34, OIL, A2, 2.5)
s.t(250, 375, 'Oil', 17, A2, 'bold')
rect(s, 70, 330, 120, 78, '#ffffff', A2, 3)
rect(s, 130, 333, 58, 72, OIL, OIL, 0)
rect(s, 104, 336, 26, 66, '#9ca3af', A2, 2.5)
s.ln(104, 369, 40, 369, A2, 5); s.ln(34, 320, 34, 418, A2, 7)
s.t(50, 306, 'Handle', 17, A2, 'bold')
s.t(130, 436, 'Screw pump piston', 17, A2, 'bold')
rect(s, 300, 230, 60, 124, '#ffffff', A2, 3)
rect(s, 303, 296, 54, 58, OIL, OIL, 0)
rect(s, 316, 170, 28, 126, '#9ca3af', A2, 2.5)
rect(s, 250, 150, 160, 20, '#e5e7eb', A2, 2.5)
rect(s, 265, 118, 130, 32, A, A2, 2.5); s.t(330, 140, 'Weight 2', 17, '#ffffff', 'bold')
rect(s, 265, 86, 130, 32, A, A2, 2.5); s.t(330, 108, 'Weight 1', 17, '#ffffff', 'bold')
s.ar(330, 348, 330, 306, RED, 3)
s.t(290, 262, 'Vertical piston', 17, A2, 'bold', 'end'); s.t(290, 284, 'area A', 17, GREY, 'normal', 'end')
s.t(410, 104, 'Known weights m', 17, A2, 'bold', 'start')
s.t(424, 160, 'Spin so the piston', 17, GREY, 'normal', 'start'); s.t(424, 182, 'floats freely', 17, GREY, 'normal', 'start')
rect(s, 448, 296, 44, 56, '#ffffff', A2, 2.5); rect(s, 451, 316, 38, 36, OIL, OIL, 0)
s.t(470, 286, 'Reservoir', 17, A2, 'bold')
s.ln(560, 352, 560, 250, A2, 4)
gauge(s, 560, 222, 34, A2)
s.t(640, 214, 'Gauge', 17, A2, 'bold', 'start'); s.t(640, 236, 'under test', 17, A2, 'bold', 'start')
s.t(400, 470, 'p = F ÷ A = (m × g) ÷ A', 22, A, 'bold')
s.t(400, 500, 'Oil pressure lifts the piston when it balances the weight load', 17, GREY)
fig(slug, 'dead-weight-pressure-tester-parts-diagram',
    'Dead weight pressure tester diagram with weights, vertical piston, screw pump, oil and gauge',
    CAP + 'of a dead weight pressure tester, where known weights on a vertical piston set the oil pressure that the screw pump builds for the gauge under test.',
    'How the Dead Weight Pressure Tester Works?', s.svg())

s = S(560, 'Six step flowchart for calibrating a pressure gauge with a dead weight tester')
s.head('Pressure Gauge Calibration With a Dead Weight Tester', A2)
steps = [['1. Set up the tester', 'level bench, gauge on test port'], ['2. Check the zero', 'set the pointer exactly at zero'],
         ['3. Add a reference weight', 'on the vertical piston'], ['4. Turn the handle', 'spin the piston so it floats'],
         ['5. Record the reading', 'compare with the known value'], ['6. Repeat to full range', 'then unload step by step to zero']]
for i, ln in enumerate(steps):
    y = 60 + i * 82
    s.box(40, y, 360, 62, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 5: s.ar(220, y + 62, 220, y + 80, A2)
s.pl([(400, 501), (440, 501), (440, 307), (402, 307)], A, 2.5)
s.t(452, 410, 'next weight', 17, A, 'bold', 'start')
s.box(480, 70, 290, 110, ['Tip', 'Spin the piston so it', 'floats freely before reading'], '#ffffff', A, size=17)
s.box(500, 230, 270, 130, ['Pass result', 'readings consistent', 'within accuracy limits', 'rising and falling'], L, A2, size=17)
s.pl([(400, 512), (635, 512), (635, 362)], A2, 2.5)
fig(slug, 'dead-weight-pressure-tester-calibration-procedure-flowchart',
    'Pressure gauge calibration procedure flowchart using a dead weight tester in six steps',
    CAP + 'of the six step pressure gauge calibration with a dead weight pressure tester, from levelling and zero check to adding weights, floating the piston and recording readings.',
    'How is Pressure Gauge Calibrated Using Dead Weight Tester?', s.svg())

s = S(510, 'Dead weight tester formula card with 10 kg example, hydraulic and pneumatic types and accuracy')
s.head('Dead Weight Tester Formula, Types and Accuracy', A2)
rect(s, 40, 58, 720, 200, L, A2, 2.5, 12)
s.t(400, 100, 'p = F ÷ A = (m × g) ÷ A', 26, A, 'bold')
s.t(400, 140, 'Example: 10 kg on a 0.0001 m² piston', 18, A2, 'bold')
s.t(400, 172, 'F = 10 kg × 9.807 m/s² = 98.07 N', 18, '#1a2b4a')
s.t(400, 202, 'p = 98.07 N ÷ 0.0001 m² = 980,700 Pa', 18, '#1a2b4a')
s.t(400, 234, 'about 9.81 bar reference pressure', 18, A, 'bold')
card(s, 40, 290, 228, 150, 'Hydraulic', ['oil or water medium', 'higher pressure', 'ranges'], A2)
card(s, 286, 290, 228, 150, 'Pneumatic', ['air or nitrogen', 'low to medium ranges', 'clean labs and plants'], A)
card(s, 532, 290, 228, 150, '0.005 to 0.1%', ['accuracy of reading', 'primary standard', 'for calibration'], A2, L, 24)
s.t(400, 485, 'Vacuum versions also exist for negative pressure instruments', 17, GREY)
fig(slug, 'dead-weight-pressure-tester-formula-infographic',
    'Dead weight tester formula p equals m times g over A with 10 kg worked example',
    CAP + 'of the dead weight tester formula worked for 10 kg on a 0.0001 square metre piston giving 980,700 Pa, plus hydraulic and pneumatic types and accuracy.',
    'Types of Dead Weight Testers', s.svg())

# ================= 2. Inter discipline check =================
slug = 'inter-discipline-check'
A, A2, L = '#7c3aed', '#4c1d95', '#ede9fe'

s = S(570, 'Inter discipline check hub diagram with process, mechanical, piping, civil and electrical reviews')
s.head('Inter Discipline Check: 5 Disciplines, One Drawing Set', A2)
s.ln(400, 156, 400, 250, A, 3); s.ln(260, 228, 305, 280, A, 3); s.ln(540, 228, 495, 280, A, 3)
s.ln(210, 420, 318, 335, A, 3); s.ln(590, 420, 482, 335, A, 3)
s.raw(f'<ellipse cx="400" cy="300" rx="115" ry="52" fill="{A}" stroke="{A2}" stroke-width="2.5"/>')
s.t(400, 296, 'IDC review', 20, '#ffffff', 'bold'); s.t(400, 320, 'one drawing set', 17, '#ffffff')
s.box(285, 60, 230, 96, ['Process', 'P&ID, connection sizes', 'signal types'], L, A2, size=17)
s.box(30, 180, 230, 96, ['Mechanical', 'vendor packages', 'PLC, HMI, panels'], '#ffffff', A2, size=17)
s.box(540, 180, 230, 96, ['Piping', '3D model, instrument', 'connections, trays'], '#ffffff', A2, size=17)
s.box(80, 420, 240, 96, ['Civil and structural', 'wall and floor cutouts', 'for cable routes'], L, A2, size=17)
s.box(480, 420, 240, 96, ['Electrical', 'load list, I/O lists', 'trays, earth pits'], L, A2, size=17)
s.t(400, 550, 'Each discipline checks its drawings against the others before construction', 17, GREY)
fig(slug, 'inter-discipline-check-5-disciplines-diagram',
    'Inter discipline check diagram showing process, mechanical, piping, civil and electrical review items',
    CAP + 'of an inter discipline check, where process, mechanical, piping, civil and electrical teams each review their slice of the same drawing set before construction.',
    '5 Disciplines an Inter Discipline Check Covers', s.svg())

s = S(590, 'IDC review flowchart from draft documents through conflict check to issue for construction')
s.head('IDC Review Flowchart Before Issue for Construction', A2)
fl = [(60, ['Disciplines draft documents', 'P&ID, layouts, cable schedules']), (145, ['Early IDC round', 'even on a partial drawing set']),
      (230, ['Trace lines side by side', 'real P&ID in the review room'])]
for y, ln in fl:
    s.box(40, y, 380, 62, ln, L, A2, size=17)
    s.ar(230, y + 62, 230, y + 81, A2)
s.dia(230, 360, 260, 90, ['Conflict found?'], '#fff7e6', A2, 18)
s.ar(360, 360, 468, 360, A2); s.t(412, 350, 'Yes', 17, A2, 'bold')
s.box(470, 322, 300, 76, ['Owner closes comment', 'commenting side confirms'], '#ffffff', A, size=17)
s.pl([(620, 322), (620, 261), (422, 261)], A, 2.5)
s.ar(230, 405, 230, 438, A2); s.t(245, 428, 'No', 17, A2, 'bold', 'start')
s.box(40, 440, 380, 62, ['Final IDC round', 'before issue for construction'], L, A2, size=17)
s.ar(230, 502, 230, 520, A2)
s.box(40, 522, 380, 56, ['Issue for construction', 'drawing set frozen'], A, A2, '#ffffff', 17)
s.box(470, 70, 300, 110, ['Run it early', '60 percent design set:', 'one meeting, one redraw'], '#ffffff', A2, size=17)
s.box(470, 440, 300, 120, ['Skip it', 'rework on site, rerouted', 'trays, stalled crane lift'], '#fff1f2', RED, size=17)
fig(slug, 'inter-discipline-check-review-process-flowchart',
    'IDC review process flowchart from early round to closing comments and issue for construction',
    CAP + 'of the inter discipline check review flow: draft, early round, side by side tracing, closing comments and a final round before drawings are issued for construction.',
    'Who Performs This Review, and When', s.svg())

s = S(580, 'Instrument engineer IDC checklist: P&ID cross reference, nozzle orientation, supports and junction boxes')
s.head('Instrument Engineer IDC Checklist', A2)
items = [('P&ID cross reference', 'tag, service and location match the datasheet and GA'),
         ('Nozzle orientation', 'radar transmitter angle and clearance on the vessel GA'),
         ('Support arrangement', 'mounting support for capacitance switches and thermowells'),
         ('Junction box placement', 'clear of pipe racks, walkways and maintenance space')]
for i, (t1, t2) in enumerate(items):
    y = 62 + i * 102
    rect(s, 30, y, 740, 88, L if i % 2 == 0 else '#ffffff', A2, 2.5, 10)
    num(s, 72, y + 44, i + 1, A, 20)
    s.t(110, y + 36, t1, 19, A2, 'bold', 'start'); s.t(110, y + 64, t2, 17, '#1a2b4a', 'normal', 'start')
s.t(400, 500, 'Also caught in every review:', 18, A, 'bold')
s.t(400, 528, 'cable tray routing, control panel position,', 17, GREY)
s.t(400, 552, 'conduit routing and instrument air tubing', 17, GREY)
fig(slug, 'inter-discipline-check-instrumentation-checklist-infographic',
    'Instrumentation checklist for an inter discipline check with nozzle, support and junction box items',
    CAP + 'of the four instrumentation checks in an IDC review: P&ID cross reference, nozzle orientation, support arrangement and junction box placement, plus common shared items.',
    'What Instrumentation Checks During an IDC Review', s.svg())

# ================= 3. Inductor working principle =================
slug = 'inductor-working-principle'
A, A2, L = '#0369a1', '#0c4a6e', '#e0f2fe'

s = S(600, 'Flowchart of how an inductor opposes current change by Faraday and Lenz law, with flyback diode')
s.head("How an Inductor Opposes a Change in Current", A2)
fl = [['Current in the coil changes', 'switch closed or opened'], ['Magnetic flux changes', 'field grows or collapses'],
      ["Faraday's law", 'changing flux induces an EMF'], ["Lenz's law", 'the EMF opposes the change']]
for i, ln in enumerate(fl):
    y = 58 + i * 80
    s.box(200, y, 400, 60, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 3: s.ar(400, y + 60, 400, y + 78, A2)
s.ar(330, 358, 215, 386, A2); s.ar(470, 358, 585, 386, A2)
s.box(40, 388, 340, 92, ['Current rising', 'back EMF opposes the rise', 'energy stored, E = ½LI²'], '#ffffff', A, size=17)
s.box(420, 388, 340, 92, ['Current falling', 'EMF tries to sustain flow', 'stored energy released'], '#ffffff', A, size=17)
s.ar(590, 480, 590, 506, A2)
s.box(40, 508, 720, 68, ['Sudden switch off: large dI/dt, spike of hundreds of volts', 'a flyback diode clamps it to one diode drop above supply'], L, A2, size=17)
fig(slug, 'inductor-working-principle-lenz-law-flowchart',
    'Inductor working principle flowchart showing Faraday and Lenz law back EMF and flyback spike',
    CAP + 'of the inductor working principle: a change in current changes the flux, Faraday induces an EMF and Lenz makes it oppose the change, with a flyback diode on switch off.',
    "The Physics: Faraday's Law and Lenz's Law", s.svg())

s = S(600, 'Series RL circuit with switch, resistor, inductor coil and flyback diode, with back EMF and energy formulas')
s.head('Inductor Circuit With Flyback Diode and Key Formulas', A2)
s.pl([(80, 250), (80, 140), (160, 140)], A2, 3, False)
s.ln(160, 140, 215, 118, A2, 3); dot(s, 160, 140, A2); dot(s, 222, 140, A2)
s.ln(222, 140, 290, 140, A2, 3)
rect(s, 290, 124, 100, 32, L, A2, 2.5); s.t(340, 147, 'R', 18, A2, 'bold')
s.pl([(390, 140), (620, 140), (620, 180)], A2, 3, False)
coil(s, 620, 180, 4, 20, A, 4)
s.pl([(620, 340), (620, 400), (80, 400), (80, 290)], A2, 3, False)
s.ln(56, 250, 104, 250, A2, 4); s.ln(68, 268, 92, 268, A2, 4); s.ln(56, 280, 104, 280, A2, 4); s.ln(68, 290, 92, 290, A2, 4)
s.t(118, 274, '24 V', 17, A2, 'bold', 'start')
s.t(190, 105, 'Switch', 17, A2, 'bold')
s.t(580, 266, 'Inductor L', 17, A, 'bold', 'end')
s.pl([(620, 140), (720, 140), (720, 238)], A2, 3, False)
s.raw(f'<polygon points="720,240 704,272 736,272" fill="{L}" stroke="{A2}" stroke-width="2.5"/>')
s.ln(702, 240, 738, 240, A2, 3)
s.pl([(720, 272), (720, 400), (620, 400)], A2, 3, False)
dot(s, 620, 140, A2); dot(s, 620, 400, A2)
s.t(720, 432, 'Flyback diode', 17, A2, 'bold')
s.t(350, 290, 'Steady DC: dI/dt = 0, so V = 0', 17, GREY)
s.t(350, 314, 'and only R limits the current', 17, GREY)
card(s, 30, 460, 360, 125, 'V = L × dI/dt', ['0.1 H × 500 A/s = 50 V back EMF', 'even from a 24 V supply'], A, '#ffffff', 24)
card(s, 410, 460, 360, 125, 'E = ½ × L × I²', ['0.5 × 0.05 H × 10² = 2.5 J', 'stored for 50 mH at 10 A'], A2, L, 24)
fig(slug, 'inductor-working-principle-flyback-circuit-diagram',
    'Inductor circuit diagram with switch, resistor, coil and flyback diode plus back EMF formula',
    CAP + 'of a series RL circuit with a flyback diode across the inductor, with the back EMF example of 50 V and the 2.5 J stored energy example.',
    'Key Inductor Formulas', s.svg())

s = S(530, 'RL time constant curve showing current reaching 63.2, 86.5, 95.0 and 99.3 percent of maximum')
s.head('RL Time Constant Curve: Current Rise Over 5 τ', A2)
ox, oy = 100, 420
def py(p): return oy - p * 3
s.ln(ox, oy, 730, oy, A2, 2.5); s.ln(ox, oy, ox, 105, A2, 2.5)
for k in range(6):
    s.ln(ox + k * 120, oy, ox + k * 120, oy + 8, A2, 2)
    s.t(ox + k * 120, oy + 30, f'{k}τ' if k else '0', 17, A2, 'bold')
for p in (50, 100):
    s.t(ox - 10, py(p) + 6, f'{p}%', 17, A2, 'normal', 'end'); s.ln(ox - 6, py(p), ox, py(p), A2, 2)
s.ln(ox, py(100), 730, py(100), GREY, 1.5, '6 6')
pts = [(ox + t / 10 * 120, py(100 * (1 - math.exp(-t / 10)))) for t in range(0, 53)]
s.pl([(round(a, 1), round(b, 1)) for a, b in pts], A, 4, False)
for k, p, dx, dy in [(1, 63.2, 12, 26), (2, 86.5, 12, 26), (3, 95.0, 12, 26), (5, 99.3, -14, 30)]:
    x, y = ox + k * 120, py(p)
    s.ln(x, y, x, oy, GREY, 1.5, '4 5'); dot(s, x, y, RED, 6)
    s.t(x + dx, y + dy, f'{p}%', 18, RED, 'bold', 'start' if dx > 0 else 'end')
s.t(60, 92, '% of I max', 17, A2, 'bold', 'start')
s.t(415, 478, 'Time in time constants, τ = L ÷ R', 17, GREY)
s.t(400, 512, 'I(t) = I max × (1 minus e^(minus t ÷ τ))', 19, A, 'bold')
fig(slug, 'inductor-working-principle-rl-time-constant-chart',
    'RL time constant chart of inductor current rising to 63.2 percent at one tau',
    CAP + 'of current rising in a series RL circuit, reaching 63.2 percent at one time constant, 86.5 at two, 95.0 at three and 99.3 percent at five.',
    'RL Time Constant: Current Rise and Fall', s.svg())

# ================= 4. Induction generator =================
slug = 'induction-generator-working-principle'
A, A2, L = '#15803d', '#14532d', '#dcfce7'

s = S(560, 'Five step negative slip flowchart for an induction generator with 1500 and 1530 rpm slip example')
s.head('Induction Generator Negative Slip in 5 Steps', A2)
fl = [['Stator energised', 'grid or capacitors magnetise'], ['Rotor overdriven', 'turbine pushes it above Ns'],
      ['Slip turns negative', 'conductors cut field in reverse'], ['Rotor currents reverse', 'torque opposes the prime mover'],
      ['Power exported', 'mechanical in, electrical out']]
for i, ln in enumerate(fl):
    y = 58 + i * 92
    s.box(40, y, 360, 66, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 4: s.ar(220, y + 66, 220, y + 90, A2)
rect(s, 440, 58, 330, 434, '#ffffff', A, 2.5, 12)
s.t(605, 96, 'Worked example', 20, A, 'bold')
for i, (tx, b) in enumerate([('4 pole machine, 50 Hz grid', 0), ('Ns = 120 × 50 ÷ 4', 0), ('Ns = 1500 rpm', 1), ('Rotor driven at 1530 rpm', 0),
                             ('s = (1500 minus 1530) ÷ 1500', 0), ('s = minus 0.02', 1), ('Slip minus 2 percent,', 0), ('the machine exports power', 1)]):
    s.t(605, 140 + i * 42, tx, 17, A2 if b else '#1a2b4a', 'bold' if b else 'normal')
s.t(400, 535, 's above 0: motor, s below 0: generator', 18, A, 'bold')
fig(slug, 'induction-generator-negative-slip-flowchart',
    'Induction generator negative slip flowchart with 1500 rpm synchronous speed and 1530 rpm example',
    CAP + 'of how an induction generator produces power: rotor driven above synchronous speed, slip turns negative and current reverses, worked for 1530 rpm on a 1500 rpm machine.',
    'How Negative Slip Produces Power', s.svg())

s = S(550, 'Torque slip curve of an induction machine across braking, motoring and generating regions')
s.head('Induction Generator Torque Slip Curve: 3 Regions', A2)
def nx(n): return 80 + (n + 0.4) * 340
def ty(T): return 290 - T * 165
rect(s, nx(-0.4), 110, nx(0) - nx(-0.4), 360, '#f3f4f6', '#f3f4f6', 0)
rect(s, nx(0), 110, nx(1) - nx(0), 360, '#eff6ff', '#eff6ff', 0)
rect(s, nx(1), 110, nx(1.6) - nx(1), 360, L, L, 0)
s.t((nx(-0.4) + nx(0)) / 2, 74, 'Braking', 18, GREY, 'bold'); s.t((nx(-0.4) + nx(0)) / 2, 96, 's above 1', 17, GREY)
s.t((nx(0) + nx(1)) / 2, 74, 'Motoring', 18, '#1d4ed8', 'bold'); s.t((nx(0) + nx(1)) / 2, 96, 's from 0 to 1', 17, '#1d4ed8')
s.t((nx(1) + nx(1.6)) / 2, 74, 'Generating', 18, A, 'bold'); s.t((nx(1) + nx(1.6)) / 2, 96, 's below 0', 17, A)
s.ln(nx(-0.4), 290, nx(1.6), 290, A2, 2.5); s.ln(nx(0), 110, nx(0), 470, A2, 2)
s.ln(nx(1), 110, nx(1), 470, A2, 2, '6 5')
sm = 0.2; pts = []
for k in range(0, 201):
    n = -0.4 + k * 0.01; sl = 1 - n
    T = 0 if abs(sl) < 1e-9 else 2 / (sl / sm + sm / sl)
    pts.append((round(nx(n), 1), round(ty(T), 1)))
s.pl(pts, '#b91c1c', 4, False)
s.t(nx(0) - 8, 312, '0', 17, A2, 'bold', 'end'); s.t(nx(1) - 8, 312, 'Ns', 17, A2, 'bold', 'end')
s.t(nx(1.6) - 4, 280, 'Speed', 17, A2, 'bold', 'end')
s.t(nx(0) + 8, 130, 'Torque', 17, A2, 'bold', 'start')
x1, y1 = nx(1.02), ty(2 / (-0.02 / sm + sm / -0.02))
dot(s, round(x1, 1), round(y1, 1), A2, 6); s.t(585, 328, '1530 rpm', 17, A2, 'bold', 'start')
s.t(400, 505, 'Above Ns the slip is negative and torque reverses,', 17, '#1a2b4a')
s.t(400, 530, 'so mechanical input becomes electrical output', 17, '#1a2b4a')
fig(slug, 'induction-generator-torque-slip-curve-chart',
    'Induction generator torque slip curve with braking, motoring and generating regions',
    CAP + 'of the induction machine torque slip curve, roughly mirror shaped about synchronous speed, with braking, motoring and generating regions and the 1530 rpm generating point.',
    'Torque and Slip Across Three Operating Regions', s.svg())

s = S(550, 'Doubly fed induction generator wind turbine diagram with stator on grid and rotor through back to back converters')
s.head('Doubly Fed Induction Generator (DFIG) Wind Turbine', A2)
cx, cy = 110, 230
for ang in (90, 210, 330):
    a = math.radians(ang)
    s.raw(f'<ellipse cx="{cx + 42*math.cos(a):.1f}" cy="{cy - 42*math.sin(a):.1f}" rx="44" ry="11" fill="{L}" stroke="{A2}" stroke-width="2.5" transform="rotate({-ang} {cx + 42*math.cos(a):.1f} {cy - 42*math.sin(a):.1f})"/>')
circ(s, cx, cy, 12, A, A2)
s.ln(cx + 12, cy, 220, cy, A2, 5)
s.t(110, 330, 'Wind turbine', 17, A2, 'bold')
s.box(220, 170, 160, 120, ['DFIG', 'wound rotor'], L, A2, size=18)
s.pl([(300, 170), (300, 110), (705, 110), (705, 178)], A, 3.5)
s.t(500, 98, 'Stator connected directly', 17, A, 'bold')
s.box(640, 180, 130, 100, ['Grid'], A, A2, '#ffffff', 22)
s.ln(300, 290, 300, 360, A2, 3.5); s.t(312, 330, 'Slip rings', 17, A2, 'bold', 'start')
s.box(230, 360, 140, 80, ['Rotor side', 'converter'], '#ffffff', A2, size=17)
s.box(490, 360, 140, 80, ['Grid side', 'converter'], '#ffffff', A2, size=17)
s.ln(370, 400, 490, 400, A2, 3.5)
s.ln(430, 400, 430, 412, A2, 2.5); s.ln(414, 412, 446, 412, A2, 3); s.ln(414, 422, 446, 422, A2, 3); s.ln(430, 422, 430, 432, A2, 2.5)
s.t(430, 456, 'DC link', 17, A2, 'bold')
s.pl([(630, 400), (705, 400), (705, 282)], A2, 3.5, False)
s.t(400, 500, 'Converters carry only rotor power, about 30 percent of rating', 17, '#1a2b4a')
s.t(400, 528, 'Speed range about ±30 percent around synchronous speed', 17, GREY)
fig(slug, 'induction-generator-dfig-wind-turbine-diagram',
    'Induction generator DFIG wind turbine diagram with stator on grid and rotor converters',
    CAP + 'of a doubly fed induction generator: the stator feeds the grid directly while the wound rotor connects through slip rings to rotor and grid side converters sized near 30 percent.',
    'Doubly Fed Machines in Wind Turbines', s.svg())

# ================= 5. Directional overcurrent relay =================
slug = 'directional-overcurrent-relay-67'
A, A2, L = '#be123c', '#881337', '#ffe4e6'

s = S(560, 'Directional overcurrent relay phasor diagram with MTA 45 degrees, forward zone and reverse fault example')
s.head('Directional Overcurrent Relay MTA and Operating Zone', A2)
ox, oy, R = 200, 300, 160
def P(ang, r=R): return (round(ox + r * math.cos(math.radians(ang)), 1), round(oy + r * math.sin(math.radians(ang)), 1))
a1, a2 = P(-45), P(135)
s.raw(f'<path d="M{ox} {oy} L{a1[0]} {a1[1]} A{R} {R} 0 0 1 {a2[0]} {a2[1]} Z" fill="{L}" stroke="none"/>')
s.ln(a1[0], a1[1], a2[0], a2[1], A2, 2, '7 5')
s.ar(ox, oy, ox + 165, oy, A2, 3); s.t(ox + 172, oy + 6, 'V ref', 17, A2, 'bold', 'start')
m = P(45, 165); s.ln(ox, oy, m[0], m[1], A2, 2.5, '3 5'); s.t(m[0] + 8, m[1] + 14, 'MTA 45°', 17, A2, 'bold', 'start')
f = P(60, 140); s.ar(ox, oy, f[0], f[1], A, 4); s.t(f[0] - 10, f[1] + 34, 'I forward 60°', 17, A, 'bold')
r = P(240, 140); s.ar(ox, oy, r[0], r[1], GREY, 4, '8 5'); s.t(r[0] - 10, r[1] - 12, 'I reverse 240°', 17, GREY, 'bold')
s.t(325, 355, 'Forward', 17, A, 'bold', 'middle'); s.t(325, 377, 'zone', 17, A, 'bold', 'middle')
s.t(90, 260, 'Restrain', 17, GREY, 'bold', 'middle')
rect(s, 450, 62, 320, 232, '#ffffff', A, 2.5, 12)
s.t(610, 94, 'Forward fault: trip', 19, A, 'bold')
for i, tx in enumerate(['φ = 60°, MTA = 45°', 'cos(60 minus 45) = 0.966', 'PSM = 5 A ÷ 1 A = 5', 't = 0.1 × 0.14 ÷ (5^0.02 minus 1)', 't = 0.43 s']):
    s.t(610, 128 + i * 34, tx, 17, A2 if i == 4 else '#1a2b4a', 'bold' if i == 4 else 'normal')
rect(s, 450, 314, 320, 150, L, A2, 2.5, 12)
s.t(610, 346, 'Reverse fault: restrain', 19, A2, 'bold')
for i, tx in enumerate(['φ = 60 + 180 = 240°', 'cos(240 minus 45)', '= minus 0.966']):
    s.t(610, 380 + i * 28, tx, 17, '#1a2b4a')
s.t(400, 512, 'Direction factor = cos(φ minus MTA)', 20, A, 'bold')
s.t(400, 540, 'positive: forward fault, negative: reverse fault', 17, GREY)
fig(slug, 'directional-overcurrent-relay-mta-phasor-diagram',
    'Directional overcurrent relay MTA phasor diagram with forward zone and 0.43 s IDMT trip example',
    CAP + 'of the 67 relay operating zone: a 45 degree MTA, a forward fault at 60 degrees giving factor 0.966 and 0.43 s trip, and a reverse fault at 240 degrees.',
    'Maximum Torque Angle and the Operating Zone', s.svg())

s = S(600, 'Six step setting flowchart for a directional overcurrent relay with forward and reverse test decision')
s.head('How to Set a Directional Overcurrent Relay: 6 Steps', A2)
row1 = [['1. Study network', 'mark fault paths', 'on the single line'], ['2. Fault levels', 'max and min fault', 'current at each bus'],
        ['3. Choose direction', 'look away from bus', 'into protected line']]
row2 = [['4. MTA, polarising', '30 to 45° for phase', 'suit 67N to earthing'], ['5. Pickup and TMS', 'pickup above load', 'grade by about 0.3 s'],
        ['6. Test both ways', 'forward: trip', 'reverse: restrain']]
xs = [30, 290, 550]
for i, ln in enumerate(row1):
    s.box(xs[i], 62, 220, 100, ln, L, A2, size=17)
    if i < 2: s.ar(xs[i] + 220, 112, xs[i + 1] - 2, 112, A2)
s.pl([(660, 162), (660, 192), (140, 192), (140, 220)], A2, 2.5)
for i, ln in enumerate(row2):
    s.box(xs[i], 222, 220, 100, ln, '#ffffff' if i < 2 else L, A2, size=17)
    if i < 2: s.ar(xs[i] + 220, 272, xs[i + 1] - 2, 272, A2)
s.pl([(660, 322), (660, 440), (552, 440)], A2, 2.5)
s.dia(400, 440, 300, 100, ['Both results', 'correct?'], '#fff7e6', A2, 17)
s.ar(250, 440, 222, 440, A2); s.t(236, 428, 'No', 17, A2, 'bold')
s.box(30, 405, 190, 70, ['Recheck CT', 'and VT polarity'], '#fff1f2', RED, size=17)
s.ar(400, 490, 400, 518, A2); s.t(415, 510, 'Yes', 17, A2, 'bold', 'start')
s.box(270, 520, 260, 60, ['Record as left settings'], A, A2, '#ffffff', 17)
fig(slug, 'directional-overcurrent-relay-setting-steps-flowchart',
    'Directional overcurrent relay setting flowchart in six steps with forward and reverse tests',
    CAP + 'of the six steps to set a directional overcurrent relay, from network study and fault levels to MTA, pickup, TMS and forward and reverse injection tests.',
    '6 Proven Steps to Set a Directional Overcurrent Relay', s.svg())

s = S(530, 'Parallel feeders with a fault on feeder 1, receiving end directional relays trip or restrain')
s.head('Directional Overcurrent Relay on Parallel Feeders', A2)
circ(s, 48, 270, 26, L, A2); s.t(48, 276, 'G', 18, A2, 'bold')
s.ln(74, 270, 110, 270, A2, 3)
s.ln(110, 150, 110, 390, A2, 7); s.ln(690, 150, 690, 390, A2, 7)
s.t(110, 135, 'Source bus', 17, A2, 'bold'); s.t(690, 135, 'Load bus', 17, A2, 'bold')
s.ar(690, 270, 770, 270, A2, 3); s.t(735, 296, 'Load', 17, A2, 'bold')
for y in (190, 350):
    s.ln(110, y, 690, y, A2, 3)
    for x in (190, 610): rect(s, x - 12, y - 12, 24, 24, '#ffffff', A2, 2.5)
s.raw(f'<polygon points="400,168 410,186 428,182 414,196 424,214 404,202 392,216 392,198 374,196 390,184" fill="{RED}"/>')
s.t(400, 240, 'Fault on feeder 1', 17, RED, 'bold')
s.ar(220, 172, 360, 172, A, 3); s.ar(580, 172, 440, 172, A, 3)
s.ar(220, 332, 580, 332, A, 3)
s.t(190, 226, 'S1: 51 trips', 17, A2, 'bold')
s.t(610, 226, 'R1: 67 forward,', 17, A, 'bold'); s.t(610, 248, 'trips', 17, A, 'bold')
s.t(190, 386, 'S2: 51, graded', 17, A2, 'bold'); s.t(190, 408, 'slower', 17, A2, 'bold')
s.t(610, 386, 'R2: 67 reverse,', 17, GREY, 'bold'); s.t(610, 408, 'restrains', 17, GREY, 'bold')
s.t(400, 368, 'Feeder 2', 17, A2, 'bold')
s.t(400, 466, 'R1 and S1 clear feeder 1, feeder 2 keeps supplying the load', 17, '#1a2b4a')
s.t(400, 496, 'Receiving end relays look back into their own feeder', 17, GREY)
fig(slug, 'directional-overcurrent-relay-parallel-feeders-diagram',
    'Directional overcurrent relay on parallel feeders showing which relays trip for a feeder fault',
    CAP + 'of two parallel feeders with a fault on feeder 1, where the receiving end 67 relay R1 trips and R2 restrains so feeder 2 keeps supplying the load.',
    'Coordinating Rings and Parallel Feeders', s.svg())

# ================= 6. Restricted earth fault =================
slug = 'restricted-earth-fault-protection-ref'
A, A2, L = '#c2410c', '#7c2d12', '#ffedd5'

s = S(560, 'Restricted earth fault 64REF scheme with star winding, line CTs, neutral CT, stabilising resistor, relay and Metrosil')
s.head('Restricted Earth Fault (64REF) Scheme Diagram', A2)
rect(s, 60, 132, 240, 290, '#fffaf5', A, 2, 0, '8 6')
s.t(70, 410, 'REF zone', 17, A, 'bold', 'start')
for x, ph in ((110, 'A'), (190, 'B'), (270, 'C')):
    s.ln(x, 72, x, 200, A2, 3); s.t(x + 12, 86, ph, 17, A2, 'bold', 'start')
    circ(s, x, 132, 14, L, A); 
    coil(s, x, 200, 4, 14, A2, 3); s.ln(x, 312, x, 340, A2, 3)
s.ln(110, 340, 270, 340, A2, 3); dot(s, 190, 340, A2)
s.ln(190, 340, 190, 455, A2, 3); circ(s, 190, 410, 14, L, A); ground(s, 190, 455, A2)
s.t(212, 404, 'CT N', 17, A, 'bold', 'start')
s.t(310, 128, 'Line CTs', 17, A, 'bold', 'start')
s.t(310, 262, 'Star', 17, A2, 'bold', 'start'); s.t(310, 284, 'winding', 17, A2, 'bold', 'start')
s.t(570, 140, 'CT secondary circuit', 18, A2, 'bold')
s.ln(390, 170, 760, 170, A2, 3); s.ln(390, 390, 760, 390, A2, 3)
for x, nm in ((410, 'A'), (470, 'B'), (530, 'C'), (590, 'N')):
    s.ln(x, 170, x, 262, A2, 2.5); s.ln(x, 298, x, 390, A2, 2.5)
    circ(s, x, 280, 18, L, A); s.t(x, 286, nm, 17, A2, 'bold')
    dot(s, x, 170, A2); dot(s, x, 390, A2)
s.ln(660, 170, 660, 200, A2, 2.5); rect(s, 648, 200, 24, 60, '#ffffff', A2, 2.5); s.t(640, 238, 'Rs', 17, A2, 'bold', 'end')
s.ln(660, 260, 660, 290, A2, 2.5); rect(s, 638, 290, 44, 44, A, A2, 2.5); s.t(660, 318, '64', 17, '#ffffff', 'bold')
s.ln(660, 334, 660, 390, A2, 2.5); dot(s, 660, 170, A2); dot(s, 660, 390, A2)
s.ln(730, 170, 730, 240, A2, 2.5); rect(s, 718, 240, 24, 80, L, A2, 2.5); s.ln(712, 312, 748, 248, A2, 2)
s.ln(730, 320, 730, 390, A2, 2.5); dot(s, 730, 170, A2); dot(s, 730, 390, A2)
s.t(500, 424, 'Paralleled CT secondaries', 17, A2, 'bold')
s.t(730, 424, 'Metrosil', 17, A2, 'bold')
s.t(400, 500, 'Internal earth fault: spill current drives voltage across the relay', 17, '#1a2b4a')
s.t(400, 530, 'External fault: residual equals neutral current, relay stays stable', 17, GREY)
fig(slug, 'restricted-earth-fault-64ref-scheme-diagram',
    'Restricted earth fault 64REF wiring diagram with line CTs, neutral CT, Rs, relay and Metrosil',
    CAP + 'of a high impedance restricted earth fault scheme: three line CTs and the neutral CT in parallel across a stabilising resistor, 64 relay and Metrosil.',
    'How the 64REF Scheme Works Step by Step', s.svg())

s = S(530, 'Five step restricted earth fault setting flowchart with 66 V stabilising voltage example values')
s.head('5 Steps to Set Restricted Earth Fault Protection', A2)
fl = [['1. Find fault levels', 'max through fault, min internal'], ['2. Calculate Vs', 'If × (Rct + 2 RL), with margin'],
      ['3. Choose Rs', 'Vs ÷ Is, next higher tap'], ['4. Check knee point', 'Vk at least 2 × Vs on every CT'],
      ['5. Verify sensitivity', 'POC, Metrosil if peak above 2 kV']]
vals = ['6600 A, CT 600/1: If = 11 A', '11 × (3 + 3) = 66 V', '66 ÷ 0.1 = 660 Ω', 'Vk ≥ 2 × 66 = 132 V', '600 × (0.1 + 4 × 0.02) = 108 A']
for i, ln in enumerate(fl):
    y = 58 + i * 92
    s.box(30, y, 380, 66, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 4: s.ar(220, y + 66, 220, y + 90, A2)
    s.ln(410, y + 33, 440, y + 33, A, 2, '4 4')
    rect(s, 440, y + 8, 330, 50, '#ffffff', A, 2.5, 25)
    s.t(605, y + 39, vals[i], 17, A, 'bold')
s.t(400, 512, 'Example: Rct 3 Ω, RL 1.5 Ω, Is 0.1 A, four CTs with Ie 0.02 A', 17, GREY)
fig(slug, 'restricted-earth-fault-setting-steps-flowchart',
    'Restricted earth fault setting flowchart with Vs 66 V, Rs 660 ohm, Vk 132 V',
    CAP + 'of the five steps to set high impedance restricted earth fault protection, worked for 6600 A through fault giving Vs 66 V, Rs 660 ohm and 108 A sensitivity.',
    '5 Essential Steps to Set Restricted Earth Fault Protection', s.svg())

s = S(520, 'Comparison table of high impedance and low impedance restricted earth fault schemes')
s.head('High vs Low Impedance Restricted Earth Fault', A2)
rows = [('CT requirement', 'same ratio, Class PS', 'ratio matched in software'), ('Extra hardware', 'Rs and Metrosil', 'none'),
        ('CT sharing', 'dedicated cores', 'can share cores'), ('Stability', 'high branch impedance', 'bias or directional check'),
        ('Best for', 'generators, transformers', 'digital substations')]
rect(s, 30, 60, 740, 54, A, A, 0, 0)
s.t(130, 94, 'Feature', 18, '#ffffff', 'bold'); s.t(365, 94, 'High impedance', 18, '#ffffff', 'bold'); s.t(635, 94, 'Low impedance', 18, '#ffffff', 'bold')
for i, (a, b, c) in enumerate(rows):
    y = 114 + i * 58
    rect(s, 30, y, 740, 58, L if i % 2 == 0 else '#ffffff', '#fed7aa', 1.5)
    s.t(42, y + 36, a, 17, A2, 'bold', 'start'); s.t(365, y + 36, b, 17, '#1a2b4a'); s.t(635, y + 36, c, 17, '#1a2b4a')
s.ln(230, 60, 230, 404, '#fed7aa', 1.5); s.ln(500, 60, 500, 404, '#fed7aa', 1.5)
card(s, 30, 420, 360, 90, '5 to 10%', ['typical REF setting'], A)
card(s, 410, 420, 360, 90, 'About 20%', ['typical 87T initial setting'], A2)
fig(slug, 'restricted-earth-fault-high-vs-low-impedance-infographic',
    'High impedance vs low impedance restricted earth fault comparison of CTs, hardware and stability',
    CAP + 'comparing high impedance and low impedance restricted earth fault schemes by CT requirement, extra hardware, CT sharing and stability, with typical REF and 87T settings.',
    'High Impedance vs Low Impedance Restricted Earth Fault', s.svg())

# ================= 7. Positioner calibration =================
slug = 'valve-positioner-calibration-procedure'
A, A2, L = '#4d7c0f', '#365314', '#ecfccb'

s = S(550, 'Valve positioner calibration setup with mA calibrator, HART tool, air regulator, actuator, dial gauge and valve')
s.head('Positioner Calibration Setup on a Control Valve', A2)
s.box(30, 90, 180, 90, ['mA calibrator', '4 to 20 mA source'], L, A2, size=17)
s.ln(210, 115, 280, 115, A2, 3); s.ln(210, 155, 280, 155, A2, 3)
s.box(280, 80, 190, 110, ['Positioner', 'compares signal', 'and travel'], '#ffffff', A2, size=17)
s.box(30, 260, 180, 80, ['HART tool', 'auto cal, config'], '#ffffff', A, size=17)
s.pl([(120, 260), (120, 215), (245, 215), (245, 157)], A, 2.5, False, '6 5'); dot(s, 245, 155, A2)
s.box(270, 420, 200, 70, ['Air regulator', 'nameplate supply'], L, A2, size=17)
s.ar(370, 420, 370, 192, '#0369a1', 3); s.t(382, 330, 'Clean dry air', 17, '#0369a1', 'bold', 'start')
s.raw(f'<path d="M560 150 Q640 50 720 150 Z" fill="{L}" stroke="{A2}" stroke-width="3"/>')
s.t(640, 138, 'Actuator', 17, A2, 'bold')
s.pl([(470, 110), (500, 110), (500, 70), (640, 70), (640, 98)], '#0369a1', 3)
s.t(570, 62, 'Output air', 17, '#0369a1', 'bold')
s.ln(640, 150, 640, 400, A2, 5)
circ(s, 640, 440, 40, '#ffffff', A2, 3); s.ln(540, 440, 600, 440, A2, 6); s.ln(680, 440, 740, 440, A2, 6)
s.t(640, 510, 'Control valve', 17, A2, 'bold')
s.ln(470, 170, 640, 250, A, 3); dot(s, 640, 250, A, 6)
s.t(520, 262, 'Feedback arm', 17, A, 'bold')
s.ln(640, 300, 678, 300, A2, 2.5); gauge(s, 700, 300, 22, A2)
s.t(700, 345, 'Dial gauge', 17, A2, 'bold')
s.t(400, 540, '4 mA = closed, 20 mA = full open, straight line between', 17, GREY)
fig(slug, 'positioner-calibration-setup-diagram',
    'Positioner calibration setup diagram with mA calibrator, HART tool, air supply and dial gauge',
    CAP + 'of a positioner calibration setup: a mA calibrator and HART tool on the loop, clean air at nameplate pressure, and a dial gauge reading valve travel.',
    'Tools and Preparation for Positioner Calibration', s.svg())

s = S(560, 'Eight step valve positioner calibration procedure flowchart from inspection to return to service')
s.head('8 Positioner Calibration Steps Flowchart', A2)
left = [['1. Inspect the assembly', 'mounting, linkage, tubing'], ['2. Verify air supply', 'regulator to nameplate value'],
        ['3. Record as found', '4, 8, 12, 16, 20 mA up and down'], ['4. Check configuration', 'range, action, travel']]
right = [['5. Run auto calibration', 'finds end points, tunes'], ['6. Fine tune zero, span', 'trim shutoff or full travel'],
         ['7. Record as left', 'repeat five point test'], ['8. Return to service', 'restore loop, close permit']]
for i, ln in enumerate(left):
    y = 64 + i * 110
    s.box(40, y, 330, 72, ln, L, A2, size=17)
    if i < 3: s.ar(205, y + 72, 205, y + 108, A2)
for i, ln in enumerate(right):
    y = 394 - i * 110
    s.box(430, y, 330, 72, ln, '#ffffff' if i < 3 else A, A2, '#1a2b4a' if i < 3 else '#ffffff', 17)
    if i < 3: s.ar(595, y, 595, y - 36, A2)
s.ar(370, 430, 428, 430, A2)
s.t(400, 530, 'Steps 4 to 6 by local menu or HART tool on smart positioners', 17, GREY)
fig(slug, 'positioner-calibration-steps-flowchart',
    'Valve positioner calibration procedure flowchart with as found, auto calibration and as left steps',
    CAP + 'of the eight positioner calibration steps, from inspecting the assembly and recording as found travel to auto calibration, as left readings and return to service.',
    '8 Proven Positioner Calibration Steps', s.svg())

s = S(560, 'Five point stroke test table with pass example at 12 mA and fail example on a split range valve')
s.head('Five Point Stroke Test: Expected Travel and Error', A2)
rect(s, 30, 60, 740, 100, '#ffffff', A2, 2.5, 10)
s.ln(30, 110, 770, 110, A2, 1.5)
s.t(45, 92, 'Signal', 18, A2, 'bold', 'start'); s.t(45, 142, 'Travel', 18, A2, 'bold', 'start')
for i, (ma, pc) in enumerate([(4, 0), (8, 25), (12, 50), (16, 75), (20, 100)]):
    x = round(154 + 123.2 * (i + 0.5), 1)
    s.ln(round(x - 61.6, 1), 60, round(x - 61.6, 1), 160, A2, 1.5)
    s.t(x, 92, f'{ma} mA', 18, '#1a2b4a', 'bold'); s.t(x, 142, f'{pc}%', 18, A, 'bold')
s.t(400, 200, 'Error % of span = Measured % minus Expected %', 19, A2, 'bold')
rect(s, 30, 225, 360, 300, L, A, 2.5, 12)
s.t(210, 262, 'PASS at 12 mA', 22, A, 'bold')
for i, tx in enumerate(['Range 4 to 20 mA, stroke 50 mm', 'Expected (12 minus 4) ÷ 16', '= 50.00%', 'Measured 24.6 ÷ 50 = 49.20%', 'Error minus 0.80% of span', 'within 1% tolerance']):
    s.t(210, 300 + i * 36, tx, 17, A2 if i in (4, 5) else '#1a2b4a', 'bold' if i in (4, 5) else 'normal')
rect(s, 410, 225, 360, 300, '#fff1f2', RED, 2.5, 12)
s.t(590, 262, 'FAIL: split range valve B', 21, RED, 'bold')
for i, tx in enumerate(['Range 12 to 20 mA, stroke 40 mm', 'At 16 mA: (16 minus 12) ÷ 8', '= 50%', 'Measured 21.0 ÷ 40 = 52.5%', 'Error plus 2.5% of span', 'needs span correction']):
    s.t(590, 300 + i * 36, tx, 17, RED if i in (4, 5) else '#1a2b4a', 'bold' if i in (4, 5) else 'normal')
fig(slug, 'positioner-calibration-five-point-stroke-test-infographic',
    'Positioner calibration five point stroke test with 12 mA pass and split range fail examples',
    CAP + 'of the five point stroke test at 4 to 20 mA, with a 12 mA reading of 49.20 percent passing and a split range valve at plus 2.5 percent failing.',
    'Five Point Stroke Test and Error Formula', s.svg())

# ================= 8. Capillary tubing =================
slug = 'capillary-tubing-in-pressure-measurements'
A, A2, L, OIL = '#4338ca', '#312e81', '#e0e7ff', '#fde68a'

s = S(540, 'Capillary tubing elevation effect with gauge above the process reading low and gauge below reading high')
s.head('Capillary Tubing Elevation Effect: Gauge Above vs Below', A2)
s.ln(400, 60, 400, 520, '#c7d2fe', 2, '6 6')
s.t(205, 78, 'Gauge above process', 19, A, 'bold'); s.t(595, 78, 'Gauge below process', 19, A, 'bold')
rect(s, 50, 400, 310, 44, L, A2, 2.5); s.t(110, 428, 'Process', 17, A2, 'bold')
rect(s, 180, 380, 50, 20, '#ffffff', A2, 2.5)
s.ln(205, 380, 205, 182, OIL, 7); s.ln(205, 380, 205, 182, A2, 1.5)
gauge(s, 205, 145, 38, A2)
s.ln(320, 184, 320, 378, A, 2.5); s.ar(320, 280, 320, 186, A, 2.5); s.ar(320, 280, 320, 376, A, 2.5); s.t(334, 286, 'h', 20, A, 'bold', 'start')
s.t(172, 396, 'Seal', 17, A2, 'bold', 'end'); s.t(192, 290, 'Capillary', 17, A2, 'bold', 'end')
s.t(205, 478, 'Reads lower', 20, RED, 'bold'); s.t(205, 504, 'fluid weight pulls down', 17, GREY)
rect(s, 440, 116, 310, 44, L, A2, 2.5); s.t(680, 144, 'Process', 17, A2, 'bold')
rect(s, 570, 160, 50, 20, '#ffffff', A2, 2.5)
s.ln(595, 180, 595, 362, OIL, 7); s.ln(595, 180, 595, 362, A2, 1.5)
gauge(s, 595, 400, 38, A2)
s.ln(700, 182, 700, 398, A, 2.5); s.ar(700, 290, 700, 184, A, 2.5); s.ar(700, 290, 700, 396, A, 2.5); s.t(714, 296, 'h', 20, A, 'bold', 'start')
s.t(562, 176, 'Seal', 17, A2, 'bold', 'end'); s.t(582, 290, 'Capillary', 17, A2, 'bold', 'end')
s.t(595, 478, 'Reads higher', 20, GREEN, 'bold'); s.t(595, 504, 'fluid weight adds pressure', 17, GREY)
fig(slug, 'capillary-tubing-elevation-effect-diagram',
    'Capillary tubing elevation effect diagram with gauge above and below the process seal',
    CAP + 'of the capillary tubing elevation effect: a gauge mounted above the seal reads lower and a gauge mounted below reads higher, because of the fill fluid column h.',
    'Elevation Effect (Height Difference)', s.svg())

s = S(540, 'Flowchart of why capillary tubing slows a pressure reading and how response time is defined')
s.head('Capillary Tubing Response Time: Why the Reading Lags', A2)
fl = [['Step change', 'process pressure jumps'], ['Seal diaphragm moves', 'and pushes the fill fluid'],
      ['Fluid flows through capillary', 'long, narrow tube resists flow'], ['Control volume fills', 'sensing element moves'],
      ['Reading reaches 63.2%', 'this time is the response time']]
for i, ln in enumerate(fl):
    y = 58 + i * 92
    s.box(40, y, 380, 66, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 4: s.ar(230, y + 66, 230, y + 90, A2)
rect(s, 460, 58, 310, 270, '#ffffff', A, 2.5, 12)
s.t(615, 94, 'Slower response when', 19, A, 'bold')
for i, tx in enumerate(['capillary is longer', 'bore is narrower', 'fluid is thicker or cold', 'control volume is larger', 'range is low, e.g. 15 psi']):
    dot(s, 484, 130 + i * 40, A, 5); s.t(498, 136 + i * 40, tx, 17, '#1a2b4a', 'normal', 'start')
s.box(460, 350, 310, 126, ['Example', 'gauge moves 63.2% of', 'the step in 2 seconds:', 'response time = 2 s'], L, A2, size=17)
fig(slug, 'capillary-tubing-response-time-flowchart',
    'Capillary tubing response time flowchart showing why a pressure reading lags to 63.2 percent',
    CAP + 'of how a pressure step travels through capillary tubing to the sensing element, why long, narrow or cold filled tubes respond slower, and the 63.2 percent response time.',
    'Why does this delay happen?', s.svg())

s = S(490, 'Capillary tubing error numbers: elevation formula with 10 ft example, 0.5 psi temperature error, 63.2 percent response')
s.head('Capillary Tubing Errors in Numbers', A2)
rect(s, 30, 58, 740, 210, L, A2, 2.5, 12)
s.t(400, 98, 'Elevation error = SG × 0.433 psi/ft × h', 24, A, 'bold')
s.t(400, 138, 'Silicone fill fluid: SG 0.967 at 77°F', 18, A2)
s.t(400, 176, 'Example h = 10 ft: 0.967 × 0.433 × 10 = 4.19 psi', 18, '#1a2b4a', 'bold')
s.t(400, 214, 'Fix: set the zero after the instrument is mounted', 18, A2)
s.t(400, 248, 'Gauge above: reads low, gauge below: reads high', 17, GREY)
card(s, 30, 292, 360, 170, '0.5 psi', ['temperature error for a', '0°F to 120°F change', 'rubber sleeve seal', 'gives less error'], A2, '#ffffff', 30)
card(s, 410, 292, 360, 170, '63.2%', ['of a step change defines', 'the response time', 'cold, thick fluid', 'responds slower'], A, '#ffffff', 30)
fig(slug, 'capillary-tubing-elevation-error-formula-infographic',
    'Capillary tubing elevation error formula with silicone fill SG 0.967 and 10 ft example',
    CAP + 'of capillary tubing error numbers: the elevation formula with silicone fill SG 0.967 giving 4.19 psi for 10 ft, a 0.5 psi temperature error and the 63.2 percent response rule.',
    'Elevation Error Formula', s.svg())

# ================= 9. Residual chlorine analyzer =================
slug = 'residual-chlorine-analyzer-working'
A, A2, L = '#0891b2', '#164e63', '#cffafe'

s = S(535, 'Residual chlorine analyzer dosing loop with dosing pump, contact tank, sample line, analyzer and PLC')
s.head('Residual Chlorine Analyzer Dosing Control Loop', A2)
s.ln(30, 160, 300, 160, '#0284c7', 8); s.ln(470, 160, 770, 160, '#0284c7', 8)
s.ar(40, 140, 120, 140, A2, 2.5); s.t(30, 124, 'Filtered water', 17, A2, 'bold', 'start')
rect(s, 300, 110, 170, 100, L, A2, 2.5, 6); s.t(385, 156, 'Contact', 17, A2, 'bold'); s.t(385, 178, 'tank', 17, A2, 'bold')
s.t(770, 130, 'To distribution', 17, A2, 'bold', 'end')
dot(s, 180, 160, RED, 7); s.t(190, 196, 'Dosing point', 17, RED, 'bold', 'start')
s.box(60, 300, 160, 64, ['Dosing pump'], '#ffffff', A2, size=17)
s.box(60, 420, 160, 64, ['Hypochlorite', 'tank'], L, A2, size=17)
s.ar(140, 420, 140, 366, A2, 2.5)
s.pl([(140, 300), (140, 250), (180, 250), (180, 168)], RED, 3)
s.ln(590, 164, 590, 268, A2, 3); s.t(602, 230, 'Sample line', 17, A2, 'bold', 'start')
s.box(500, 270, 190, 100, ['Analyzer', 'chlorine + pH', 'mg/L'], A, A2, '#ffffff', 17)
s.ln(590, 370, 590, 420, A2, 3); s.t(590, 446, 'Drain', 17, A2, 'bold')
s.box(270, 300, 170, 64, ['PLC or SCADA'], '#ffffff', A2, size=17)
s.ar(500, 332, 442, 332, A, 2.5, '7 5'); s.t(470, 396, '4 to 20 mA', 17, A, 'bold')
s.ar(270, 332, 222, 332, A, 2.5, '7 5')
s.t(400, 518, 'IS 10500: at least 0.2 mg/L free residual chlorine', 18, A2, 'bold')
fig(slug, 'residual-chlorine-analyzer-dosing-loop-diagram',
    'Residual chlorine analyzer dosing loop diagram with sample line, analyzer, PLC and dosing pump',
    CAP + 'of an online residual chlorine analyzer loop: treated water is sampled after the contact tank and a 4 to 20 mA signal lets the PLC trim the hypochlorite dosing pump.',
    'What Is a Residual Chlorine Analyzer?', s.svg())

s = S(520, 'Five step online DPD residual chlorine analysis cycle shown as a loop taking two to three minutes')
s.head('Online DPD Residual Chlorine Analysis Cycle', A2)
nodes = [(400, 110, ['1. Sample intake', 'into overflow cup']), (650, 220, ['2. Flush and zero', 'blank reading']),
         (560, 400, ['3. Reagent dosing', 'buffer + DPD']), (240, 400, ['4. Colour develops', 'magenta colour forms']),
         (150, 220, ['5. Photometer', 'absorbance to mg/L'])]
for i, (cx, cy, ln) in enumerate(nodes):
    s.box(cx - 110, cy - 40, 220, 80, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
s.ar(510, 124, 620, 178, A2); s.ar(650, 262, 600, 358, A2); s.ar(448, 400, 354, 400, A2)
s.ar(200, 358, 160, 264, A2); s.ar(180, 178, 288, 124, A2)
s.t(400, 250, '2 to 3 min', 28, A, 'bold'); s.t(400, 278, 'per cycle', 18, A2)
s.t(400, 492, 'Reagent lasts about one month, tubing about six months', 17, GREY)
fig(slug, 'residual-chlorine-analyzer-dpd-cycle-flowchart',
    'DPD residual chlorine analyzer cycle flowchart from sample intake to photometer reading',
    CAP + 'of the five steps in an online DPD residual chlorine analysis cycle, from sample intake, flush and reagent dosing to colour development and photometer reading.',
    '5 Steps in an Online DPD Analysis Cycle', s.svg())

s = S(540, 'Hypochlorous acid fraction versus pH curve with 76 percent at pH 7 and 24 percent at pH 8')
s.head('Free Chlorine vs pH: Hypochlorous Acid Fraction', A2)
def hx(ph): return 100 + (ph - 5) * 120
def hy(p): return 440 - p * 3.2
pts = [(round(hx(5 + k * 0.05), 1), round(hy(100 / (1 + 10 ** (5 + k * 0.05 - 7.5))), 1)) for k in range(101)]
s.raw('<polygon points="' + ' '.join(f'{a},{b}' for a, b in pts) + f' 700,440 100,440" fill="{L}"/>')
s.pl(pts, A, 4, False)
s.ln(100, 440, 715, 440, A2, 2.5); s.ln(100, 440, 100, 110, A2, 2.5)
for ph in range(5, 11):
    s.ln(hx(ph), 440, hx(ph), 448, A2, 2); s.t(hx(ph), 470, str(ph), 17, A2, 'bold')
for p in (0, 50, 100): s.t(90, hy(p) + 6, f'{p}%', 17, A2, 'normal', 'end')
s.t(60, 98, '% HOCl', 17, A2, 'bold', 'start')
for ph, p, lx, ly, an in [(7.0, 76.0, 325, 228, 'end'), (7.5, 50.0, 415, 272, 'start'), (8.0, 24.0, 475, 356, 'start')]:
    dot(s, round(hx(ph), 1), round(hy(p), 1), RED, 6)
    s.t(lx, ly, f'pH {ph}: {p:.0f}%' if ph != 7.5 else 'pKa 7.5: 50%', 18, RED, 'bold', an)
s.t(200, 400, 'HOCl, strong', 18, A2, 'bold'); s.t(610, 200, 'OCl ion, weaker', 18, GREY, 'bold')
s.t(400, 496, 'Sample pH', 17, A2, 'bold')
s.t(400, 526, 'HOCl % = 100 ÷ (1 + 10^(pH minus 7.5))', 19, A, 'bold')
fig(slug, 'residual-chlorine-analyzer-hocl-vs-ph-chart',
    'Hypochlorous acid percentage vs pH chart for free chlorine with pKa 7.5',
    CAP + 'of how pH splits free chlorine: hypochlorous acid is 76 percent at pH 7.0, 50 percent at pKa 7.5 and only 24 percent at pH 8.0.',
    'pH Effect on Free Chlorine', s.svg())

# ================= 10. Ratio control =================
slug = 'what-is-ratio-control-in-process-industries'
A, A2, L = '#be185d', '#831843', '#fce7f3'

s = S(520, 'Ratio control loop diagram with wild flow A, ratio station, flow controller and control valve on stream B')
s.head('Ratio Control Loop Diagram With Wild Flow', A2)
s.pl([(30, 130), (705, 130), (705, 208)], '#0284c7', 6, False)
s.pl([(30, 380), (705, 380), (705, 302)], '#0284c7', 6, False)
s.ar(90, 112, 150, 112, '#0284c7', 2.5); s.ar(90, 362, 150, 362, '#0284c7', 2.5)
s.t(30, 160, 'Stream A, wild flow', 17, A2, 'bold', 'start')
s.t(30, 412, 'Stream B, controlled', 17, A2, 'bold', 'start')
s.box(640, 208, 130, 94, ['Mixer'], L, A2, size=18)
circ(s, 300, 130, 24, '#ffffff', A2); s.t(300, 136, 'FT', 17, A2, 'bold')
circ(s, 300, 380, 24, '#ffffff', A2); s.t(300, 386, 'FT', 17, A2, 'bold')
s.ar(300, 154, 300, 208, A, 2.5, '7 5')
s.box(220, 210, 160, 70, ['Ratio station', '× R'], L, A2, size=17)
s.ar(380, 245, 448, 245, A, 2.5, '7 5'); s.t(414, 232, 'SP', 17, A, 'bold')
circ(s, 480, 245, 30, A, A2); s.t(480, 251, 'FIC', 17, '#ffffff', 'bold')
s.pl([(300, 356), (300, 320), (480, 320), (480, 277)], A, 2.5, True, '7 5'); s.t(390, 312, 'flow B', 17, A, 'bold')
s.pl([(510, 245), (580, 245), (580, 366)], A, 2.5, True, '7 5')
bowtie(s, 580, 380, A2, L)
s.t(580, 425, 'Control valve', 17, A2, 'bold')
s.t(400, 470, 'Setpoint for B = R × measured flow of A', 18, A, 'bold')
s.t(400, 500, 'Ratio 1:4: A at 100 L/min sets B to 400 L/min', 17, GREY)
fig(slug, 'ratio-control-loop-diagram',
    'Ratio control loop diagram with wild flow transmitter, ratio station, FIC and control valve',
    CAP + 'of a ratio control loop: the wild flow A is measured, multiplied by the ratio to set the flow controller setpoint, and the valve on stream B follows.',
    'How Ratio Control Works?', s.svg())

s = S(560, 'Ratio control flowchart from measuring wild flow to adjusting stream B, with analyzer trim of the ratio')
s.head('Ratio Control Flowchart With Analyzer Trim', A2)
fl = [['Measure wild flow A', 'flow transmitter on A'], ['Multiply by ratio R', 'operator sets R, e.g. 1:4'],
      ['Setpoint for stream B', 'SP = R × flow A'], ['Flow controller on B', 'compares SP with flow B'],
      ['Valve or pump adjusts B', 'B follows A']]
for i, ln in enumerate(fl):
    y = 60 + i * 95
    s.box(40, y, 360, 66, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 4: s.ar(220, y + 66, 220, y + 93, A2)
s.box(470, 150, 300, 80, ['Analyzer', 'pH, O₂ or CO₂'], '#ffffff', A, size=17)
s.ar(470, 190, 402, 190, A, 2.5); s.t(436, 178, 'trims', 17, A, 'bold')
s.box(470, 430, 300, 80, ['Mixed product', 'quality checked'], L, A2, size=17)
s.ar(400, 473, 468, 473, A2)
s.ar(620, 430, 620, 232, A, 2.5); s.t(632, 336, 'measures', 17, A, 'bold', 'start')
s.t(400, 545, 'Neutralization uses a pH meter, combustion an O₂ or CO₂ analyzer', 17, GREY)
fig(slug, 'ratio-control-flowchart-with-analyzer-trim',
    'Ratio control flowchart with wild flow, ratio station, flow controller and analyzer feedback',
    CAP + 'of ratio control steps: measure the wild flow, multiply by the ratio, control stream B to that setpoint, and let a pH or O2 analyzer trim the ratio.',
    'Importance of analyzer-based feedback in complex ratio control applications', s.svg())

s = S(520, 'Ratio control example bar chart: lemonade 1 to 3 and process streams 1 to 4 at 100 and 120 L/min')
s.head('Ratio Control Example: Wild Flow vs Controlled Flow', A2)
base = 420
rect(s, 230, 108, 22, 18, '#f9a8d4', A2, 1.5); s.t(260, 123, 'A, wild flow', 17, A2, 'normal', 'start')
rect(s, 430, 108, 22, 18, A, A2, 1.5); s.t(460, 123, 'B, controlled flow', 17, A2, 'normal', 'start')
s.t(210, 84, 'Lemonade, ratio 1:3, cups', 18, A2, 'bold'); s.t(590, 84, 'Process, ratio 1:4, L/min', 18, A2, 'bold')
s.ln(400, 70, 400, 450, '#fbcfe8', 2, '6 6')
groups = [(130, 1, 3, 40, '1 cup', 'cups'), (290, 2, 6, 40, '2 cups', 'cups'), (510, 100, 400, 0.5, 'A = 100', 'L/min'), (670, 120, 480, 0.5, 'A = 120', 'L/min')]
for cx, a, b, k, lab, u in groups:
    for x0, v, c in ((cx - 55, a, '#f9a8d4'), (cx + 5, b, A)):
        h = v * k
        rect(s, x0, base - h, 50, h, c, A2, 1.5)
        s.t(x0 + 25, base - h - 8, str(v), 17, A2, 'bold')
    s.t(cx, base + 26, lab, 17, A2, 'bold')
s.ln(40, base, 370, base, A2, 2.5); s.ln(430, base, 760, base, A2, 2.5)
s.t(400, 492, 'B = R × A: when A rises, B rises in the same proportion', 18, A, 'bold')
fig(slug, 'ratio-control-example-infographic',
    'Ratio control example chart with 1 to 3 lemonade and 1 to 4 stream flows',
    CAP + 'of ratio control examples: lemonade at 1 to 3 goes from 3 to 6 cups of water, and a 1 to 4 stream B goes from 400 to 480 L/min.',
    'Understanding the Meaning of Ratio Control', s.svg())

main()
