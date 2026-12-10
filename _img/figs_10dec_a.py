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

# ================= 1. Level transmitter troubleshooting =================
slug = 'level-transmitter-troubleshooting'
A, A2, L = '#c2410c', '#7c2d12', '#fff7ed'

s = S(560, 'DP level transmitter on a closed tank with wet leg, hydrostatic head formula and drained leg error')
s.head('DP Level Transmitter on a Closed Tank With Wet Leg', A2)
rect(s, 80, 80, 200, 400, '#f3f4f6', GREY, 2.5, 6)
rect(s, 82, 240, 196, 238, '#fed7aa', '#fed7aa', 0, 0)
s.ln(80, 240, 280, 240, A, 2.5)
lab(s, 180, 110, 'Closed tank', INK, 'middle', 17, 'bold')
lab(s, 180, 180, 'Vapour', GREY, 'middle', 17)
lab(s, 205, 380, 'Liquid, SG', A2, 'middle', 17, 'bold')
s.ar(120, 470, 120, 246, A2, 2.5); s.ar(120, 250, 120, 474, A2, 2.5)
lab(s, 134, 360, 'h', A2, 'start', 20, 'bold')
# HP leg
s.ln(280, 455, 348, 455, INK, 4)
lab(s, 300, 445, 'HP', INK, 'start', 17, 'bold')
# wet leg
s.pl([(280, 110), (395, 110), (395, 418)], BLUE, 8, False)
lab(s, 300, 100, 'LP', INK, 'start', 17, 'bold')
lab(s, 405, 210, 'Wet leg', BLUE, 'start', 17, 'bold')
lab(s, 405, 234, '6 m,', BLUE, 'start', 17)
lab(s, 405, 258, 'SG 1.0', BLUE, 'start', 17)
rect(s, 350, 420, 90, 66, L, A2, 2.5, 8)
lab(s, 395, 459, 'DP TX', A2, 'middle', 17, 'bold')
lab(s, 395, 516, 'DP transmitter', A2, 'middle', 17, 'bold')
s.box(470, 62, 310, 96, ['Hydrostatic head', 'ΔP = h × SG × 9.81 kPa', '1 m of water = 9.81 kPa'], L, A2, size=17)
s.box(470, 172, 310, 96, ['Indicated level', 'ΔP ÷ (SG set × 9.81)', 'wrong SG, wrong level'], L, A2, size=17)
s.box(470, 282, 310, 120, ['Wet leg drained', 'Low side head 6 × 9.81', '= 58.9 kPa lost, DP rises,', 'output goes to overrange'], '#ffffff', A, size=17)
s.box(470, 416, 310, 96, ['Quick tip', 'Paint the full leg level on', 'the pipe, check on rounds'], A, A2, '#ffffff', 17)
fig(slug, 'level-transmitter-troubleshooting-dp-wet-leg-diagram',
    'DP level transmitter wet leg diagram on a closed tank with HP and LP connections',
    'Diagram by Instrumentation Blog of a DP level transmitter on a closed tank with a 6 m wet leg, the hydrostatic head formula and the effect of a drained leg.',
    'DP Level Transmitter Troubleshooting', s.svg())

s = S(600, 'Level transmitter troubleshooting flowchart by technology: DP, radar, guided wave radar and ultrasonic')
s.head('Level Transmitter Troubleshooting Flowchart', A2)
s.box(200, 56, 400, 64, ['1. Compare with sight glass, gauge', 'or manual dip at the same moment'], L, A2, size=17)
s.ar(400, 120, 400, 128)
s.dia(400, 170, 300, 80, ['Reading agrees?'], '#fff7e6', A2, 17)
s.ar(550, 170, 588, 170); lab(s, 568, 160, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(590, 140, 190, 60, ['No fault,', 'record as found'], '#ecfdf5', GREEN, size=17)
s.ar(400, 210, 400, 230); lab(s, 412, 226, 'No', RED, 'start', 17, 'bold')
s.box(250, 232, 300, 46, ['2. Identify the technology'], L, A2, size=17)
s.ln(400, 278, 400, 300, INK, 2.5); s.ln(107.5, 300, 692.5, 300, INK, 2.5)
X4 = [15, 210, 405, 600]
for x in X4: s.ar(x + 92.5, 300, x + 92.5, 328)
s.box(15, 330, 185, 120, ['DP', 'Manifold valves', 'Legs and density', 'LRV and URV range'], '#ffffff', A2, size=17)
s.box(210, 330, 185, 120, ['Radar', 'Echo curve', 'False echo mapping', 'at low level, foam'], '#ffffff', A2, size=17)
s.box(405, 330, 185, 120, ['GWR', 'Blind zones vs', 'mA range points', 'Buildup on probe'], '#ffffff', A2, size=17)
s.box(600, 330, 185, 120, ['Ultrasonic', 'Foam, vapour, dust', 'Temperature and', 'speed of sound'], '#ffffff', A2, size=17)
for x in X4: s.ln(x + 92.5, 450, x + 92.5, 470, INK, 2.5)
s.ln(107.5, 470, 692.5, 470, INK, 2.5); s.ar(400, 470, 400, 488)
s.box(150, 490, 500, 60, ['3. Fix the cause, compare HART PV,', 'loop mA and DCS, record as left'], A, A2, '#ffffff', 17)
lab(s, 400, 582, 'Check the echo curve or DP calculation before you recalibrate', A2, 'middle', 17, 'bold')
fig(slug, 'level-transmitter-troubleshooting-steps-flowchart',
    'Level transmitter troubleshooting flowchart for DP, radar, guided wave radar and ultrasonic faults',
    'Diagram by Instrumentation Blog of the level transmitter troubleshooting sequence: compare with an independent reference, identify the technology, check its typical causes and record as left.',
    'What Is Level Transmitter Troubleshooting?', s.svg())

s = S(560, 'DP level density error example 3.000 m indicated versus 3.333 m true, and drained wet leg 58.9 kPa error')
s.head('DP Level Density and Wet Leg Error Examples', A2)
card(s, 25, 60, 365, ['Range 0 to 5 m, SG set 1.00', 'Actual SG 0.90, shows 3.000 m', 'True = 3.000 × 1.00 ÷ 0.90', '*True level 3.333 m', '*0.333 m low, 6.67 % of range'], A2, L, 18, 32, 'Density error example')
card(s, 410, 60, 365, ['Wet leg 6 m of water, SG 1.0', 'Low side head 6 × 9.81', '= 58.9 kPa', '*Drained: DP rises 58.9 kPa', '*Output high or overrange'], A2, L, 18, 32, 'Wet leg drained example')
x0, k = 200, 108
rect(s, x0, 296, 3.0 * k, 40, '#d1d5db', GREY, 2, 4)
rect(s, x0, 352, 3.333 * k, 40, A, A2, 2, 4)
lab(s, 190, 322, 'Indicated', INK, 'end', 17, 'bold'); lab(s, 190, 378, 'True level', A2, 'end', 17, 'bold')
lab(s, x0 + 3.0 * k + 10, 322, '3.000 m', INK, 'start', 17, 'bold'); lab(s, x0 + 3.333 * k + 10, 378, '3.333 m', A2, 'start', 17, 'bold')
s.ln(x0, 410, x0 + 5 * k, 410, INK, 2)
for m in range(6):
    s.ln(x0 + m * k, 410, x0 + m * k, 418, INK, 2); lab(s, x0 + m * k, 438, str(m), INK, 'middle', 17)
lab(s, x0 + 2.5 * k, 462, 'Level, m (range 0 to 5 m)', INK, 'middle', 17)
s.box(25, 484, 750, 56, ['Lighter liquid reads low, a drained wet leg reads high'], A, A2, '#ffffff', 18)
fig(slug, 'level-transmitter-troubleshooting-density-error-infographic',
    'DP level density error example: 3.000 m indicated, 3.333 m true at SG 0.90',
    'Diagram by Instrumentation Blog of the worked DP level examples: SG 0.90 instead of 1.00 makes 3.000 m read 0.333 m low, and a drained 6 m wet leg adds 58.9 kPa.',
    'Level Transmitter Troubleshooting for Density and Wet Leg Errors', s.svg())

# ================= 2. Sequential function chart =================
slug = 'sequential-function-chart-sfc-plc'
A, A2, L = '#7c3aed', '#4c1d95', '#f5f3ff'

def trans(s, x, y, t, side='start'):
    s.ln(x - 22, y, x + 22, y, A2, 5)
    lab(s, x + 30 if side == 'start' else x - 30, y + 6, t, A2, side, 17)

s = S(580, 'Sequential function chart of a four step washing sequence with steps, transitions and N actions')
s.head('Sequential Function Chart of a Washing Sequence', A2)
cx = 200
rect(s, 130, 60, 140, 44, L, A2, 2.5); rect(s, 136, 66, 128, 32, L, A2, 2)
lab(s, cx, 88, 'Init', A2, 'middle', 18, 'bold')
steps = [('Fill', 'Open fill valve', 'Start'), ('Wash', 'Run wash motor', 'Level reached'), ('Drain', 'Open drain valve', 'Wash timer done'), ('Spin', 'Run spin motor', 'Tank empty')]
y = 146
s.ln(cx, 104, cx, y, A2, 2.5)
for i, (nm, act, tr) in enumerate(steps):
    trans(s, cx, y - 21, tr)
    rect(s, 130, y, 140, 44, '#ffffff', A2, 2.5)
    lab(s, cx, y + 28, nm, A2, 'middle', 18, 'bold')
    s.ln(270, y + 22, 300, y + 22, A2, 2)
    rect(s, 300, y, 210, 44, L, A2, 2); s.ln(340, y, 340, y + 44, A2, 2)
    lab(s, 320, y + 28, 'N', A, 'middle', 18, 'bold'); lab(s, 425, y + 28, act, INK, 'middle', 17)
    s.ln(cx, y + 44, cx, y + 86, A2, 2.5)
    y += 86
trans(s, cx, y - 21, 'Spin timer done')
s.pl([(cx, y - 42), (cx, y + 4), (90, y + 4), (90, 82), (128, 82)], A2, 2.5)
s.box(540, 60, 240, 90, ['Step', 'one stage, e.g. Fill', 'double box = initial'], L, A2, size=17)
s.box(540, 165, 240, 90, ['Transition', 'Boolean condition', 'to move to next step'], L, A2, size=17)
s.box(540, 270, 240, 90, ['Action', 'code with a qualifier', 'N, S, R, P, L or D'], L, A2, size=17)
s.box(540, 375, 240, 90, ['Rule', 'a transition between', 'every two steps'], L, A2, size=17)
s.box(25, 506, 750, 56, ['Only the active step runs its actions, N actions stop when the step ends'], A, A2, '#ffffff', 17)
fig(slug, 'sequential-function-chart-washing-sequence-diagram',
    'Sequential function chart example with initial step, fill, wash, drain and spin steps',
    'Diagram by Instrumentation Blog of a four step washing sequence drawn as an SFC, with the double boxed initial step, transitions between steps and N qualified actions.',
    'Building Blocks', s.svg())

s = S(560, 'SFC selective branch with single line split and parallel branch with double bar split and converge')
s.head('SFC Parallel and Selective Branches Flowchart', A2)
lab(s, 205, 80, 'Selective branch', A2, 'middle', 19, 'bold')
rect(s, 135, 96, 140, 44, '#ffffff', A2, 2.5); lab(s, 205, 124, 'Select', A2, 'middle', 17, 'bold')
s.ln(205, 140, 205, 162, A2, 2.5); s.ln(95, 162, 315, 162, A2, 2.5)
for x, t, an in [(95, 'Recipe A', 'end'), (315, 'Recipe B', 'start')]:
    s.ln(x, 162, x, 214, A2, 2.5)
    s.ln(x - 22, 186, x + 22, 186, A2, 5)
for x, t, an in [(95, 'Recipe A', 'end')]:
    lab(s, x + 30, 192, t, A2, 'start', 17)
lab(s, 285, 192, 'Recipe B', A2, 'end', 17)
rect(s, 35, 214, 120, 44, L, A2, 2.5); lab(s, 95, 242, 'Path A', A2, 'middle', 17, 'bold')
rect(s, 255, 214, 120, 44, L, A2, 2.5); lab(s, 315, 242, 'Path B', A2, 'middle', 17, 'bold')
for x in (95, 315):
    s.ln(x, 258, x, 310, A2, 2.5); s.ln(x - 22, 284, x + 22, 284, A2, 5)
lab(s, 125, 290, 'A done', A2, 'start', 17); lab(s, 285, 290, 'B done', A2, 'end', 17)
s.ln(95, 310, 315, 310, A2, 2.5); s.ln(205, 310, 205, 330, A2, 2.5)
rect(s, 135, 330, 140, 44, '#ffffff', A2, 2.5); lab(s, 205, 358, 'Next step', A2, 'middle', 17, 'bold')
s.ln(400, 66, 400, 400, '#d1d5db', 2, '6 5')
lab(s, 595, 80, 'Parallel branch', A2, 'middle', 19, 'bold')
rect(s, 525, 96, 140, 44, '#ffffff', A2, 2.5); lab(s, 595, 124, 'Ready', A2, 'middle', 17, 'bold')
s.ln(595, 140, 595, 172, A2, 2.5); s.ln(573, 156, 617, 156, A2, 5); lab(s, 625, 162, 'Start', A2, 'start', 17)
s.ln(485, 172, 705, 172, A2, 2.5); s.ln(485, 178, 705, 178, A2, 2.5)
for x in (485, 705): s.ln(x, 178, x, 214, A2, 2.5)
rect(s, 425, 214, 120, 44, L, A2, 2.5); lab(s, 485, 242, 'Heating', A2, 'middle', 17, 'bold')
rect(s, 645, 214, 120, 44, L, A2, 2.5); lab(s, 705, 242, 'Stirring', A2, 'middle', 17, 'bold')
for x in (485, 705): s.ln(x, 258, x, 280, A2, 2.5)
s.ln(485, 280, 705, 280, A2, 2.5); s.ln(485, 286, 705, 286, A2, 2.5)
s.ln(595, 286, 595, 330, A2, 2.5); s.ln(573, 308, 617, 308, A2, 5); lab(s, 625, 314, 'Both done', A2, 'start', 17)
rect(s, 525, 330, 140, 44, '#ffffff', A2, 2.5); lab(s, 595, 358, 'Discharge', A2, 'middle', 17, 'bold')
s.box(20, 412, 370, 90, ['Selective split', 'single line, only the path whose', 'transition is true runs'], L, A2, size=17)
s.box(410, 412, 370, 90, ['Parallel split', 'double bar, all paths start,', 'converge waits for every path'], L, A2, size=17)
lab(s, 400, 538, 'Parallel time is the slowest path, not the sum', A2, 'middle', 18, 'bold')
fig(slug, 'sequential-function-chart-parallel-selective-branch-flowchart',
    'SFC selective branch and parallel branch flowchart with single line and double bar',
    'Diagram by Instrumentation Blog comparing an SFC selective branch, where one recipe path runs, with a parallel branch, where heating and stirring run together and converge on a double bar.',
    'Parallel and Selective Branches', s.svg())

s = S(520, 'Sequential function chart cycle time example 40 + 120 + 30 + 60 s steps plus 10 s delays = 260 s')
s.head('Sequential Function Chart Cycle Time Example', A2)
x0, k = 40, 720 / 260
segs = [('Fill', 40, '#8b5cf6'), ('Wash', 120, '#5b21b6'), ('Drain', 30, '#a855f7'), ('Spin', 60, '#4c1d95'), ('Delays', 10, '#6b7280')]
x = x0
for nm, v, c in segs:
    w = v * k
    rect(s, x, 80, w, 64, c, '#ffffff', 2, 0)
    lab(s, x + w / 2, 119, f'{v} s' if v > 10 else '10', '#ffffff', 'middle', 17, 'bold')
    lab(s, x + w / 2, 170, nm, A2, 'middle', 17, 'bold')
    x += w
s.ln(x0, 190, x0 + 720, 190, INK, 2)
for t in range(0, 261, 50):
    s.ln(x0 + t * k, 190, x0 + t * k, 198, INK, 2); lab(s, x0 + t * k, 218, str(t), INK, 'middle', 17)
lab(s, 400, 244, 'Time, s', INK, 'middle', 17)
card(s, 25, 264, 365, ['Cycle = Σ step times', '+ Σ transition delays', '*40 + 120 + 30 + 60 + 10', '*= 260 s'], A2, L, 18, 32, 'Cycle time formula')
card(s, 410, 264, 365, ['Cycles per hour', '= 3600 ÷ cycle time', '*3600 ÷ 260', '*= 13.8 cycles per hour'], A2, L, 18, 32, 'Throughput')
lab(s, 400, 490, 'Parallel branches take the time of their slowest path', A2, 'middle', 18, 'bold')
fig(slug, 'sequential-function-chart-cycle-time-infographic',
    'Sequential function chart cycle time example: 260 s cycle, 13.8 cycles per hour',
    'Diagram by Instrumentation Blog of the SFC cycle time example: fill 40 s, wash 120 s, drain 30 s, spin 60 s and 10 s of delays give 260 s per cycle.',
    'Cycle Time Formula', s.svg())

# ================= 3. Indirect addressing =================
slug = 'plc-indirect-addressing-pointers'
A, A2, L = '#0369a1', '#0c4a6e', '#f0f9ff'

s = S(540, 'PLC indirect addressing with index 7 pointing to element address 114 in an array starting at word 100')
s.head('PLC Indirect Addressing With a Pointer Into an Array', A2)
s.box(30, 70, 300, 64, ['Index (pointer) = 7', 'set by logic or recipe number'], L, A2, size=17)
s.box(30, 148, 300, 64, ['Base address = 100', 'first word of the array'], L, A2, size=17)
s.box(30, 226, 300, 64, ['Element size = 2 words', 'array of 20 elements'], L, A2, size=17)
s.ar(180, 290, 180, 314)
s.box(30, 316, 300, 64, ['Address = 100 + 7 × 2', '= word 114'], A, A2, '#ffffff', 18)
lab(s, 495, 82, 'Word', A2, 'middle', 17, 'bold'); lab(s, 640, 82, 'Array element', A2, 'middle', 17, 'bold')
rows = [('100', 'Element 0'), ('102', 'Element 1'), ('104', 'Element 2'), ('...', '...'), ('114', 'Element 7'), ('...', '...'), ('138', 'Element 19')]
for i, (w, e) in enumerate(rows):
    y = 92 + i * 40
    hi = w == '114'
    rect(s, 450, y, 90, 40, A if hi else '#ffffff', A2, 2)
    rect(s, 540, y, 200, 40, A if hi else L, A2, 2)
    c = '#ffffff' if hi else A2
    lab(s, 495, y + 27, w, c, 'middle', 17, 'bold'); lab(s, 640, y + 27, e, c, 'middle', 17, 'bold' if hi else 'normal')
s.pl([(330, 348), (400, 348), (400, 272), (448, 272)], A, 3)
lab(s, 595, 395, 'Valid index 0 to 19', A2, 'middle', 17, 'bold')
s.box(30, 424, 360, 76, ['Direct address', 'the rung always reads one word'], '#ffffff', GREY, size=17)
s.box(410, 424, 360, 76, ['Indirect address', 'same rung, word set by index'], L, A2, size=17)
fig(slug, 'indirect-addressing-plc-pointer-array-diagram',
    'Indirect addressing in a PLC: index 7 points to word 114 of an array',
    'Diagram by Instrumentation Blog of a PLC pointer: index 7, base word 100 and 2 word elements select word 114, while a direct address always reads one fixed word.',
    'What Is Indirect Addressing?', s.svg())

s = S(590, 'PLC indexed move flowchart with bounds check, address calculation, data move and index advance')
s.head('PLC Indirect Addressing Indexed Move Flowchart', A2)
s.box(40, 58, 340, 56, ['1. Set index: load the', 'record number'], L, A2, size=17)
s.ar(210, 114, 210, 132)
s.dia(210, 180, 300, 92, ['Index within', '0 to 19?'], '#fff7e6', A2, 17)
s.ar(360, 180, 448, 180); lab(s, 404, 170, 'No', RED, 'middle', 17, 'bold')
s.box(450, 144, 330, 72, ['Clamp or reset the index,', 'no Type 4 Code 20 fault'], '#fff1f2', RED, size=17)
s.ar(210, 226, 210, 250); lab(s, 222, 244, 'Yes', GREEN, 'start', 17, 'bold')
s.box(40, 252, 340, 56, ['2. Calculate address: base', '+ index × element size'], L, A2, size=17)
s.pl([(615, 216), (615, 280), (382, 280)], RED, 2.5)
s.ar(210, 308, 210, 330)
s.box(40, 332, 340, 56, ['3. Move data to or from', 'the selected element'], L, A2, size=17)
s.ar(210, 388, 210, 410)
s.box(40, 412, 340, 56, ['4. Advance: increment the', 'index for the next record'], A, A2, '#ffffff', 17)
s.pl([(40, 440), (20, 440), (20, 180), (58, 180)], A2, 2.5)
lab(s, 450, 340, 'Index maths uses ADD and MUL,', A2, 'start', 17)
lab(s, 450, 366, 'the move uses MOV or COP', A2, 'start', 17)
s.box(25, 500, 750, 60, ['Guard every index with LIM, or GEQ and LEQ compare instructions'], '#ffffff', A2, size=17)
fig(slug, 'indirect-addressing-indexed-move-flowchart',
    'PLC indexed move flowchart with bounds check before the address calculation and data move',
    'Diagram by Instrumentation Blog of an indexed move: set the index, check it against 0 to 19, calculate the address, move the data and advance the index.',
    'How an Indexed Move Works', s.svg())

s = S(530, 'Indirect addressing element address formula with base 100, index 7, element size 2 and result 114')
s.head('Indirect Addressing Element Address Formula', A2)
s.box(25, 56, 750, 74, ['Element address = Base + Index × Element size', 'valid when 0 ≤ Index ≤ Array length minus 1'], A, A2, '#ffffff', 18)
for i, (v, t) in enumerate([('100', 'Base word'), ('7', 'Index'), ('2 words', 'Element size'), ('20', 'Array elements')]):
    s.box(25 + i * 192, 146, 174, 80, [v, t], L, A2, size=18)
s.box(25, 242, 750, 52, ['Address = 100 + 7 × 2 = 114, index 7 is within 0 to 19'], '#ecfdf5', GREEN, size=18)
table(s, 25, 312, [(190, 'Aspect'), (270, 'Direct'), (290, 'Indirect')],
      [['Address', 'Fixed in the rung', 'Chosen by an index'], ['Rungs needed', 'One per value', 'One for many values'], ['Fault risk', 'Low', 'Out of range index']], A, A2, L, 46, 17)
lab(s, 400, 518, 'Out of range in Logix: major fault Type 4 Code 20', RED, 'middle', 17, 'bold')
fig(slug, 'indirect-addressing-element-address-formula-infographic',
    'Element address formula example: base 100 plus index 7 times 2 gives word 114',
    'Diagram by Instrumentation Blog of the element address formula with base word 100, index 7 and 2 word elements, plus a direct versus indirect access comparison.',
    'Address Formula', s.svg())

# ================= 4. Signal integrity =================
slug = 'signal-integrity-high-speed-pcb-design'
A, A2, L = '#16a34a', '#14532d', '#f0fdf4'
CU = '#b45309'

s = S(560, 'Signal integrity diagram: 3W trace spacing cross section and return current over solid and split planes')
s.head('Signal Integrity: 3W Spacing and Return Path', A2)
lab(s, 205, 76, 'Cross section, 3W rule', A2, 'middle', 19, 'bold')
rect(s, 40, 170, 330, 80, '#dcfce7', A2, 2, 0)
rect(s, 40, 250, 330, 18, CU, CU, 2, 0)
rect(s, 115, 156, 30, 14, CU, CU, 1, 0); rect(s, 265, 156, 30, 14, CU, CU, 1, 0)
s.ln(130, 150, 130, 118, GREY, 1.5, '4 3'); s.ln(280, 150, 280, 118, GREY, 1.5, '4 3')
s.ar(140, 124, 278, 124, A2, 2); s.ar(270, 124, 132, 124, A2, 2)
lab(s, 205, 112, 'at least 3W, center to center', A2, 'middle', 17, 'bold')
lab(s, 130, 196, 'W', A2, 'middle', 17, 'bold')
lab(s, 205, 228, 'Dielectric Er', A2, 'middle', 17)
lab(s, 205, 292, 'Reference plane', CU, 'middle', 17, 'bold')
s.box(40, 312, 330, 90, ['Crosstalk control', 'aggressor and victim at 3W,', '5W for critical nets'], L, A2, size=17)
lab(s, 600, 76, 'Solid plane: small loop', A2, 'middle', 19, 'bold')
rect(s, 430, 92, 340, 100, '#fde68a', CU, 2, 0)
s.ar(450, 128, 752, 128, A, 5)
s.pl([(752, 152), (450, 152)], RED, 2.5, True, '7 5')
lab(s, 600, 182, 'Return current right under trace', RED, 'middle', 17)
lab(s, 600, 230, 'Plane slot: large loop', A2, 'middle', 19, 'bold')
rect(s, 430, 246, 340, 120, '#fde68a', CU, 2, 0)
rect(s, 585, 246, 30, 80, '#ffffff', CU, 2, 0)
s.ar(450, 270, 752, 270, A, 5)
s.pl([(752, 294), (632, 294), (632, 344), (568, 344), (568, 294), (452, 294)], RED, 2.5, True, '7 5')
lab(s, 600, 392, 'Return current detours, EMI rises', RED, 'middle', 17, 'bold')
s.box(25, 428, 750, 56, ['Never route a high speed trace across a plane split or slot'], A, A2, '#ffffff', 18)
lab(s, 400, 524, 'Signal trace in green, return current dashed red', GREY, 'middle', 17)
fig(slug, 'signal-integrity-return-path-3w-spacing-diagram',
    'Signal integrity diagram of 3W trace spacing and return current over a split plane',
    'Diagram by Instrumentation Blog of two PCB signal integrity rules: traces spaced at least 3W center to center and return current that detours around a plane slot.',
    '5 Critical Signal Integrity Rules for High Speed PCB Design', s.svg())

s = S(600, 'Microstrip impedance calculation flowchart for W 0.2 mm, H 0.1 mm, Er 4.3 giving 40.8 ohms')
s.head('Microstrip Impedance Calculation Flowchart', A2)
X, W = 30, 430
s.box(X, 54, W, 66, ['1. Stack up inputs', 'W 0.2 mm, H 0.1 mm, Er 4.3, T 0.035 mm'], L, A2, size=17)
s.ar(245, 120, 245, 136)
s.box(X, 138, W, 90, ['2. IPC 2141A approximation', 'Z0 = 87 ÷ √(Er + 1.41)', '× ln(5.98 H ÷ (0.8 W + T))'], L, A2, size=17)
s.ar(245, 228, 245, 244)
s.box(X, 246, W, 66, ['3. Solve each part', '87 ÷ 2.390 = 36.4, ln(3.067) = 1.121'], L, A2, size=17)
s.ar(245, 312, 245, 328)
s.box(X, 330, W, 50, ['4. Z0 = 36.4 × 1.121 = 40.8 ohms'], A, A2, '#ffffff', 18)
s.ar(245, 380, 245, 398)
s.dia(245, 444, 300, 88, ['Z0 equal to', '50 ohms?'], '#fff7e6', A2, 17)
s.ar(395, 444, 488, 444); lab(s, 440, 434, 'No', RED, 'middle', 17, 'bold')
s.box(490, 386, 290, 116, ['40.8 ohms is too low', 'Trace too wide: narrow', 'W to about 0.15 mm,', 'then recalculate'], '#fff1f2', RED, size=17)
s.pl([(635, 386), (635, 87), (462, 87)], RED, 2.5)
s.ar(245, 488, 245, 512); lab(s, 257, 506, 'Yes', GREEN, 'start', 17, 'bold')
s.box(X, 514, W, 50, ['5. Confirm with the fabricator stack up'], '#ecfdf5', GREEN, size=17)
lab(s, 400, 590, 'Narrower trace or thicker dielectric gives higher impedance', A2, 'middle', 17, 'bold')
fig(slug, 'signal-integrity-microstrip-impedance-calculation-flowchart',
    'Microstrip impedance calculation flowchart for a 50 ohm PCB trace with IPC 2141A',
    'Diagram by Instrumentation Blog of the microstrip impedance steps: W 0.2 mm, H 0.1 mm and Er 4.3 give 40.8 ohms, so the trace is narrowed toward 50 ohms.',
    'Worked Example: Impedance and Reflection Calculation for a 50 Ohm Trace', s.svg())

s = S(500, 'Signal integrity failure modes key numbers: reflection coefficient, ground bounce, knee frequency, EMI')
s.head('Signal Integrity Failure Modes and Key Numbers', A2)
card(s, 25, 56, 365, ['Gamma = (ZL minus Z0) ÷ (ZL + Z0)', '(10000 minus 50) ÷ 10050', '*Gamma = 0.990 at a CMOS input', '*Fix: 22 to 33 ohm series R'], A2, L, 18, 32, 'Reflections')
card(s, 410, 56, 365, ['V = L × dI/dt', '2 nH × 50 mA ÷ 1 ns', '*Ground bounce = 100 mV', '*Out of a 1 V noise margin'], A2, L, 18, 32, 'Ground bounce')
card(s, 25, 246, 365, ['F knee = 0.35 ÷ Tr', 'Tr = 1 ns rise time', '*F knee = 350 MHz', '*Rise time sets high speed'], A2, L, 18, 32, 'Knee frequency')
card(s, 410, 246, 365, ['Power rises with frequency', 'squared and loop area squared', '*10 × frequency gives', '*100 × radiated power'], A2, L, 18, 32, 'EMI radiation')
lab(s, 400, 466, 'Crosstalk: keep 3W spacing, use stripline for critical nets', A2, 'middle', 18, 'bold')
fig(slug, 'signal-integrity-failure-modes-key-numbers-infographic',
    'Signal integrity failure modes infographic with reflection, ground bounce, knee frequency and EMI numbers',
    'Diagram by Instrumentation Blog of four signal integrity failure modes with the article numbers: Gamma 0.990, 100 mV ground bounce, 350 MHz knee frequency and EMI scaling.',
    '4 Signal Integrity Failure Modes and Their Causes', s.svg())

# ================= 5. Magmeter grounding rings =================
slug = 'magnetic-flow-meter-grounding-rings'
A, A2, L = '#be123c', '#881337', '#fff1f2'
LIQ = '#dbeafe'

s = S(570, 'Magnetic flow meter grounding rings between meter and pipe flanges with gaskets and ground straps')
s.head('Magmeter Grounding Rings Installation Diagram', A2)
rect(s, 30, 200, 740, 160, LIQ, LIQ, 0, 0)
for y0 in (176, 360):
    rect(s, 30, y0, 160, 24, '#d1d5db', GREY, 2, 0); rect(s, 610, y0, 160, 24, '#d1d5db', GREY, 2, 0)
lab(s, 100, 165, 'Lined pipe', GREY, 'middle', 17, 'bold')
def fl(x, w, c, f, y1=150, y2=410):
    rect(s, x, y1, w, 200 - y1, f, c, 2, 0); rect(s, x, 360, w, y2 - 360, f, c, 2, 0)
fl(190, 20, GREY, '#e5e7eb'); fl(590, 20, GREY, '#e5e7eb')
fl(210, 8, INK, '#111827'); fl(228, 8, INK, '#111827'); fl(564, 8, INK, '#111827'); fl(582, 8, INK, '#111827')
fl(218, 10, A2, A, 140, 432); fl(572, 10, A2, A, 140, 432)
fl(236, 20, A2, '#fecdd3'); fl(544, 20, A2, '#fecdd3')
rect(s, 256, 150, 288, 40, '#fecdd3', A2, 2, 0); rect(s, 256, 370, 288, 40, '#fecdd3', A2, 2, 0)
rect(s, 256, 190, 288, 10, '#374151', '#374151', 0, 0); rect(s, 256, 360, 288, 10, '#374151', '#374151', 0, 0)
rect(s, 330, 156, 140, 28, '#ffffff', A2, 2, 4); lab(s, 400, 176, 'Coil', A2, 'middle', 17, 'bold')
rect(s, 330, 376, 140, 28, '#ffffff', A2, 2, 4); lab(s, 400, 396, 'Coil', A2, 'middle', 17, 'bold')
lab(s, 400, 140, 'Magmeter, liner inside', A2, 'middle', 17, 'bold')
dot(s, 400, 280, A2, 8); lab(s, 414, 286, 'Electrodes', A2, 'start', 17, 'bold')
s.ar(50, 250, 170, 250, BLUE, 3); lab(s, 110, 238, 'Flow', BLUE, 'middle', 17, 'bold')
lab(s, 223, 120, 'Grounding ring', A, 'middle', 17, 'bold'); lab(s, 577, 120, 'Grounding ring', A, 'middle', 17, 'bold')
lab(s, 680, 272, 'Liquid', BLUE, 'middle', 17, 'bold')
lab(s, 680, 296, 'touches rings', BLUE, 'middle', 17)
s.pl([(223, 432), (223, 462), (392, 462)], '#15803d', 4, False); s.pl([(577, 432), (577, 462), (408, 462)], '#15803d', 4, False)
s.ln(400, 462, 400, 474, '#15803d', 3)
for i, w in enumerate((30, 20, 10)): s.ln(400 - w / 2, 474 + i * 7, 400 + w / 2, 474 + i * 7, '#15803d', 3)
lab(s, 400, 515, 'Short ground straps to the meter ground terminal', '#15803d', 'middle', 17, 'bold')
lab(s, 400, 552, 'Ring bore = meter bore, a gasket on both faces of each ring', A2, 'middle', 17)
fig(slug, 'grounding-rings-magmeter-installation-diagram',
    'Magmeter grounding rings installation diagram with gaskets, liner, electrodes and ground straps',
    'Diagram by Instrumentation Blog of a magnetic flow meter in lined pipe with a grounding ring and two gaskets at each flange, bonded to the meter ground by short straps.',
    'What Are Magmeter Grounding Rings?', s.svg())

s = S(600, 'Flowchart to decide if a magnetic flow meter needs grounding rings, straps or an isolation scheme')
s.head('Do You Need Magmeter Grounding Rings? Flowchart', A2)
s.box(40, 52, 360, 56, ['1. Identify the pipe material', 'and any internal lining'], L, A2, size=17)
s.ar(220, 108, 220, 124)
s.dia(220, 170, 330, 92, ['Electrolytic or', 'cathodic protection?'], '#fff7e6', A2, 17)
s.ar(385, 170, 448, 170); lab(s, 416, 160, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(450, 122, 330, 96, ['Rings with isolation', 'isolate meter from earth,', 'two rings, 37 Hz coil drive'], '#ffffff', A, size=17)
s.ar(220, 216, 220, 236); lab(s, 232, 232, 'No', RED, 'start', 17, 'bold')
s.dia(220, 284, 330, 92, ['Bare metal pipe', 'touching the liquid?'], '#fff7e6', A2, 17)
s.ar(385, 284, 448, 284); lab(s, 416, 274, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(450, 248, 330, 72, ['Ground straps only', 'pipe wall grounds the liquid'], '#ecfdf5', GREEN, size=17)
s.ar(220, 330, 220, 356); lab(s, 232, 350, 'No', RED, 'start', 17, 'bold')
s.box(40, 358, 360, 90, ['Lined metal or plastic pipe', 'fit grounding rings or', 'lining protectors'], L, A2, size=17)
s.box(450, 358, 330, 90, ['Rings also preferred when', 'conductivity below 100 µS/cm', 'or coating risk'], '#ffffff', A2, size=17)
s.ar(450, 403, 402, 403, A2, 2, '6 4')
s.ar(220, 448, 220, 466)
s.box(40, 468, 360, 72, ['Match ring material to the', 'electrodes, size to meter bore'], A, A2, '#ffffff', 17)
lab(s, 400, 576, 'Bond rings to the meter ground terminal, check zero flow', A2, 'middle', 17, 'bold')
fig(slug, 'grounding-rings-magmeter-selection-flowchart',
    'Flowchart to decide when a magnetic flow meter needs grounding rings or only ground straps',
    'Diagram by Instrumentation Blog of the grounding ring decision: special isolation for cathodic protection, straps only on bare metal pipe, rings on lined or plastic pipe.',
    'When Do You Need Grounding Rings?', s.svg())

s = S(540, 'Magmeter flow signal 656 microvolts at 2 m/s compared with 5 mV stray voltage, 7.62 times larger')
s.head('Magmeter Flow Signal Versus Stray Voltage', A2)
s.box(25, 56, 750, 70, ['E = k × B × D × v', 'about 100 µV per ft/s of velocity (Emerson Rosemount)'], A, A2, '#ffffff', 18)
card(s, 25, 144, 365, ['2 m/s = 6.56 ft/s', '6.56 × 100 µV', '*Flow signal ≈ 656 µV'], A2, L, 18, 32, 'Flow signal')
card(s, 410, 144, 365, ['5 mV stray voltage on liquid', '5000 µV ÷ 656 µV', '*= 7.62 × the flow signal'], A2, L, 18, 32, 'Stray voltage')
x0, k = 200, 110
rect(s, x0, 316, 0.656 * k, 40, '#15803d', '#14532d', 2, 3)
rect(s, x0, 372, 5 * k, 40, RED, '#991b1b', 2, 3)
lab(s, 190, 342, 'Flow signal', '#14532d', 'end', 17, 'bold'); lab(s, 190, 398, 'Stray voltage', '#991b1b', 'end', 17, 'bold')
lab(s, x0 + 0.656 * k + 10, 342, '0.656 mV', '#14532d', 'start', 17, 'bold')
lab(s, x0 + 5 * k - 10, 398, '5 mV', '#ffffff', 'end', 17, 'bold')
s.ln(x0, 426, x0 + 5 * k, 426, INK, 2)
for m in range(6): s.ln(x0 + m * k, 426, x0 + m * k, 434, INK, 2); lab(s, x0 + m * k, 454, str(m), INK, 'middle', 17)
lab(s, x0 + 2.5 * k, 478, 'Millivolts', INK, 'middle', 17)
lab(s, 400, 520, 'About 80 percent of magmeter reading problems trace to grounding', A2, 'middle', 17, 'bold')
fig(slug, 'grounding-rings-magmeter-signal-noise-infographic',
    'Magmeter signal to noise example: 656 µV flow signal against 5 mV stray voltage',
    'Diagram by Instrumentation Blog of the magmeter signal example: 2 m/s gives about 656 µV, so a 5 mV stray voltage on the liquid is 7.62 times larger.',
    'Signal to Noise Calculator', s.svg())

# ================= 6. Coriolis flow meter =================
slug = 'coriolis-flow-meter-working-principle'
A, A2, L = '#0891b2', '#164e63', '#ecfeff'

s = S(580, 'Coriolis flow meter U tube with drive coil, inlet and outlet pickoffs, RTD and phase shift between signals')
s.head('Coriolis Flow Meter Working Principle Diagram', A2)
s.raw(f'<path d="M30 460 L120 460 L120 200 A110 110 0 0 1 340 200 L340 460 L420 460" fill="none" stroke="{A}" stroke-width="16" stroke-linejoin="round"/>')
s.raw(f'<path d="M30 460 L120 460 L120 200 A110 110 0 0 1 340 200 L340 460 L420 460" fill="none" stroke="{L}" stroke-width="8" stroke-linejoin="round"/>')
rect(s, 205, 66, 50, 22, A2, A2, 2, 3)
lab(s, 266, 82, 'Drive coil', A2, 'start', 17, 'bold')
rect(s, 84, 246, 22, 30, '#f59e0b', '#92400e', 2, 2); rect(s, 354, 246, 22, 30, '#f59e0b', '#92400e', 2, 2)
lab(s, 140, 258, 'Inlet', '#92400e', 'start', 17, 'bold'); lab(s, 140, 280, 'pickoff', '#92400e', 'start', 17)
lab(s, 320, 258, 'Outlet', '#92400e', 'end', 17, 'bold'); lab(s, 320, 280, 'pickoff', '#92400e', 'end', 17)
rect(s, 84, 366, 22, 22, RED, '#991b1b', 2, 2); lab(s, 140, 383, 'RTD', '#991b1b', 'start', 17, 'bold')
s.ar(36, 490, 100, 490, A2, 2.5); lab(s, 70, 518, 'Flow in', A2, 'middle', 17, 'bold')
s.ar(360, 490, 424, 490, A2, 2.5); lab(s, 392, 518, 'Flow out', A2, 'middle', 17, 'bold')
def wave(cy, ph, c):
    pts = [(x, cy - 38 * math.sin(2 * math.pi * (x - 470 - ph) / 120)) for x in range(470, 771, 4)]
    s.pl(pts, c, 3, False)
    s.ln(470, cy, 770, cy, '#d1d5db', 1.5)
lab(s, 470, 140, 'Inlet pickoff signal, lags', '#92400e', 'start', 17, 'bold')
wave(200, 30, '#b45309')
lab(s, 470, 268, 'Outlet pickoff signal, leads', A2, 'start', 17, 'bold')
wave(328, 0, A)
s.ln(620, 152, 620, 378, GREY, 2, '5 4'); s.ln(590, 152, 590, 378, GREY, 2, '5 4')
s.ln(590, 396, 620, 396, INK, 2.5); s.ln(590, 388, 590, 404, INK, 2.5); s.ln(620, 388, 620, 404, INK, 2.5)
lab(s, 632, 402, 'Δt', INK, 'start', 17, 'bold')
lab(s, 610, 432, 'Δt proportional to mass flow', INK, 'middle', 17, 'bold')
s.box(450, 456, 330, 72, ['Zero flow: signals in phase', 'tube frequency gives density'], L, A2, size=17)
fig(slug, 'coriolis-flow-meter-working-principle-diagram',
    'Coriolis flow meter working principle diagram with U tube, drive coil, pickoffs and phase shift',
    'Diagram by Instrumentation Blog of a U tube Coriolis flow meter: the drive coil vibrates the tube and the inlet pickoff lags the outlet pickoff by a time shift.',
    'Coriolis Flow Meter Working Principle: Step by Step', s.svg())

s = S(600, 'Coriolis flow meter measurement flowchart from tube vibration to mass flow, density and volumetric flow')
s.head('Coriolis Flow Meter Measurement Flowchart', A2)
s.box(180, 52, 440, 60, ['1. Drive coil vibrates the tube', 'at resonance, 80 to 1000 Hz'], A, A2, '#ffffff', 17)
s.ln(400, 112, 400, 132, INK, 2.5); s.ln(205, 132, 595, 132, INK, 2.5)
s.ar(205, 132, 205, 148); s.ar(595, 132, 595, 148)
lab(s, 205, 166, 'Mass flow path', A2, 'middle', 17, 'bold'); lab(s, 595, 166, 'Density path', A2, 'middle', 17, 'bold')
L1 = [['2. Flowing mass creates', 'opposing Coriolis forces'], ['3. Tube twists: inlet lags,', 'outlet leads'], ['4. Pickoffs measure Δt', 'between the two signals'], ['Mass flow = K × Δt', 'zero flow gives zero Δt']]
L2 = [['2. Transmitter tracks the', 'oscillation frequency f'], ['3. Denser fluid vibrates', 'more slowly'], ['4. ρ = A + B ÷ f²', 'factory constants A and B'], ['Density ρ', 'plus RTD temperature']]
for col, x in ((L1, 30), (L2, 420)):
    for i, ln in enumerate(col):
        y = 180 + i * 84
        last = i == 3
        s.box(x, y, 350, 60, ln, A if last else L, A2, '#ffffff' if last else A2, 17)
        if not last: s.ar(x + 175, y + 60, x + 175, y + 82)
s.ar(205, 492, 205, 512); s.ar(595, 492, 595, 512)
s.box(30, 514, 740, 56, ['Volumetric flow = mass flow ÷ ρ, primary output is mass flow'], '#ffffff', A2, size=18)
fig(slug, 'coriolis-flow-meter-measurement-flowchart',
    'Coriolis meter flowchart from tube vibration to mass flow, density and volumetric flow',
    'Diagram by Instrumentation Blog of the Coriolis measurement chain: the time shift between pickoffs gives mass flow and the tube frequency gives density and volumetric flow.',
    'Coriolis Flow Meter Formula: Phase Shift to Mass Flow Rate', s.svg())

s = S(560, 'Coriolis flow meter key numbers: accuracy, turndown, frequency, and limits for gas, pipe size and vibration')
s.head('Coriolis Flow Meter Key Numbers and Limits', A2)
tiles = [['±0.1 %', 'of reading, liquids'], ['100:1', 'turndown or greater'], ['±0.5 %', 'of reading, gases'],
         ['80 to 1000 Hz', 'tube resonance'], ['No straight run', 'any orientation'], ['4 variables', 'mass, ρ, T, viscosity']]
for i, t in enumerate(tiles):
    s.box(25 + (i % 3) * 255, 60 + (i // 3) * 104, 240, 88, t, L, A2, size=18)
lab(s, 400, 302, 'Limits to check before you specify', A2, 'middle', 19, 'bold')
table(s, 25, 318, [(270, 'Limit'), (480, 'Value or rule')],
      [['Gas density', 'minimum 4.5 kg/m³, above about 10 bar'], ['Pipe size', 'up to DN300, costly above DN100'],
       ['Two phase flow', 'gas bubbles disrupt the tube vibration'], ['External vibration', 'near tube resonance, use dual tubes']], A, A2, L, 44, 17)
fig(slug, 'coriolis-flow-meter-key-numbers-limits-infographic',
    'Coriolis flow meter accuracy, turndown and limits infographic for gas, pipe size and vibration',
    'Diagram by Instrumentation Blog of Coriolis meter key numbers: 0.1 percent liquid accuracy, 100:1 turndown, 80 to 1000 Hz resonance and limits for gas and pipe size.',
    'Coriolis Flow Meter Advantages That Make It Unique', s.svg())

# ================= 7. Force vs override =================
slug = 'force-vs-override-in-safety-systems'
A, A2, L = '#4338ca', '#312e81', '#eef2ff'

s = S(540, 'Force vs override signal path: force at the I/O database, override inside the application logic')
s.head('Force vs Override Signal Path in a Safety System', A2)
chain = [(20, 130, ['Field', 'sensor']), (175, 130, ['I/O', 'card']), (330, 130, ['I/O', 'database']), (485, 160, ['Application', 'logic']), (670, 115, ['Final', 'element'])]
for x, w, t in chain: s.box(x, 200, w, 70, t, L, A2, size=17)
for x1, x2 in ((150, 173), (305, 328), (460, 483), (645, 668)): s.ar(x1, 235, x2, 235)
s.box(300, 70, 190, 60, ['Engineering', 'workstation'], '#fff1f2', RED, size=17)
s.ar(395, 130, 395, 198, RED, 3); lab(s, 405, 170, 'Force', RED, 'start', 17, 'bold')
s.box(485, 330, 160, 70, ['Override FB', 'studied logic'], '#ecfdf5', GREEN, size=17)
s.ar(565, 330, 565, 272, GREEN, 3)
s.box(300, 330, 160, 70, ['Override', 'request'], '#ffffff', GREEN, size=17)
s.ar(460, 365, 483, 365, GREEN, 3)
s.box(20, 430, 370, 86, ['Force', 'value replaced before logic,', 'the logic is not aware'], '#fff1f2', RED, size=17)
s.box(410, 430, 370, 86, ['Override', 'designed path inside logic,', 'studied and logic aware'], '#ecfdf5', GREEN, size=17)
fig(slug, 'force-vs-override-safety-system-signal-path-diagram',
    'Force vs override diagram showing where each acts in a safety system signal path',
    'Diagram by Instrumentation Blog of a safety system signal path: a force writes the I/O database before the logic, an override works through a studied function block.',
    'Force vs Override', s.svg())

s = S(600, 'Safety system decision flowchart choosing between a studied override and a controlled force')
s.head('Force vs Override Decision Flowchart', A2)
s.box(40, 52, 360, 56, ['Need the safety system to', 'ignore a field signal'], L, A2, size=17)
s.ar(220, 108, 220, 122)
s.dia(220, 166, 330, 84, ['Override built in', 'for this signal?'], '#fff7e6', A2, 17)
s.ar(385, 166, 438, 166); lab(s, 412, 156, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(440, 130, 340, 72, ['Use the override', 'log who, when and clearance'], '#ecfdf5', GREEN, size=17)
s.ar(220, 208, 220, 236); lab(s, 232, 228, 'No', RED, 'start', 17, 'bold')
s.dia(220, 280, 330, 84, ['Startup or genuine', 'emergency?'], '#fff7e6', A2, 17)
s.ar(385, 280, 438, 280); lab(s, 412, 270, 'No', RED, 'middle', 17, 'bold')
s.box(440, 244, 340, 72, ['Do not force', 'engineer an override via MOC'], '#ffffff', A2, size=17)
s.ar(220, 322, 220, 344); lab(s, 232, 338, 'Yes', GREEN, 'start', 17, 'bold')
s.box(40, 346, 360, 90, ['Force under strict control', 'second signature, hard expiry,', 'compensating measure, record'], '#fff1f2', RED, size=17)
s.ar(220, 436, 220, 452)
s.dia(220, 496, 330, 84, ['Same signal forced', 'again and again?'], '#fff7e6', A2, 17)
s.ar(385, 496, 438, 496); lab(s, 412, 486, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(440, 460, 340, 72, ['Add an override facility', 'to the program'], A, A2, '#ffffff', 17)
s.ar(220, 538, 220, 552); lab(s, 232, 550, 'No', RED, 'start', 17, 'bold')
s.box(40, 554, 360, 40, ['Clear the force at expiry'], L, A2, size=17)
fig(slug, 'force-vs-override-decision-flowchart',
    'Force vs override decision flowchart for safety system maintenance and emergencies',
    'Diagram by Instrumentation Blog of the force or override decision: use a built in override, force only in startup or emergency under strict control, then engineer an override.',
    'When Each Approach Is Appropriate', s.svg())

s = S(520, 'Force vs override comparison chart: where it acts, scope, prior study, speed, best use and records')
s.head('Force vs Override Quick Comparison Chart', A2)
table(s, 25, 58, [(190, 'Property'), (280, 'Force'), (280, 'Override')],
      [['Acts at', 'I/O database, before logic', 'Inside application logic'], ['Applies to', 'Any I/O point', 'Only signals built for it'],
       ['Prior study', 'None', 'Studied at design time'], ['Speed', 'Nearly instant', 'Needs logic in place'],
       ['Best for', 'Startup or emergency', 'Maintenance, proof tests'], ['Records', 'Tag, reason, expiry, signer', 'Log on and clear times']], A, A2, L, 48, 17)
s.box(25, 416, 750, 76, ['A force bypasses the logic study, treat it as a', 'temporary, tightly controlled exception'], A, A2, '#ffffff', 18)
fig(slug, 'force-vs-override-comparison-chart',
    'Force versus override comparison chart for safety instrumented system maintenance',
    'Diagram by Instrumentation Blog comparing force and override: where each acts, which signals it covers, prior study, speed, best use and the records each one needs.',
    'Force vs Override: Quick Comparison', s.svg())

# ================= 8. GIS vs AIS =================
slug = 'gis-vs-ais-substation'
A, A2, L = '#ca8a04', '#713f12', '#fefce8'

s = S(500, 'GIS bay built from SF6 gas compartments: cable entry, disconnector and earth switch, breaker, CT VT, busbar')
s.head('GIS Bay Layout in a GIS vs AIS Substation', A2)
xs = [30, 178, 326, 474, 622]
for x in xs:
    rect(s, x, 160, 148, 120, L, A2, 2.5, 0)
    s.ln(x + 74, 160, x + 74, 146, GREY, 2); circ(s, x + 74, 134, 12, '#ffffff', GREY, 2)
for x in xs[1:]: s.ln(x, 156, x, 284, INK, 7)
s.ln(104, 220, 238, 220, INK, 3)
poly(s, [(90, 250), (118, 250), (104, 222)], '#ffffff', INK, 2.5); s.ln(104, 250, 104, 284, INK, 3)
s.ln(238, 220, 262, 202, INK, 3); s.ln(266, 220, 300, 220, INK, 3)
s.ln(286, 220, 286, 232, INK, 2.5); s.ln(286, 232, 298, 248, INK, 2.5)
for i, w in enumerate((22, 14, 6)): s.ln(298 - w / 2, 254 + i * 6, 298 + w / 2, 254 + i * 6, INK, 2.5)
s.ln(300, 220, 386, 220, INK, 3)
rect(s, 386, 206, 28, 28, '#ffffff', INK, 2.5); s.ln(386, 206, 414, 234, INK, 2); s.ln(414, 206, 386, 234, INK, 2)
s.ln(414, 220, 740, 220, INK, 3)
circ(s, 530, 220, 13, 'none', INK, 2.5); s.ln(575, 220, 575, 234, INK, 2.5); circ(s, 575, 246, 12, '#ffffff', INK, 2.5)
s.ln(740, 176, 740, 266, INK, 8)
names = [('Cable or', 'bushing entry'), ('Disconnector', '+ earth switch'), ('SF6 circuit', 'breaker'), ('CTs and VTs', 'for protection'), ('Busbar', 'module')]
for x, (a, b) in zip(xs, names):
    lab(s, x + 74, 306, a, A2, 'middle', 17, 'bold'); lab(s, x + 74, 328, b, A2, 'middle', 17)
lab(s, 30, 120, 'Density monitors', GREY, 'start', 17, 'bold')
s.box(25, 362, 240, 96, ['Gas tight barriers', 'confine a leak or', 'fault to one section'], L, A2, size=17)
s.box(280, 362, 240, 96, ['Density monitors', 'alarm before the', 'insulation is lost'], L, A2, size=17)
s.box(535, 362, 240, 96, ['SF6 at a few bar', '2 to 3 × the dielectric', 'strength of air'], L, A2, size=17)
fig(slug, 'gis-vs-ais-gis-bay-gas-compartments-diagram',
    'GIS vs AIS substation diagram of a GIS bay with SF6 gas compartments and breaker',
    'Diagram by Instrumentation Blog of a gas insulated substation bay: cable entry, disconnector and earth switch, SF6 breaker, CTs and VTs and busbar in separate gas compartments.',
    'How a GIS Bay Is Built', s.svg())

s = S(600, 'GIS vs AIS substation selection flowchart based on land, environment, existing site and climate targets')
s.head('GIS vs AIS Substation Selection Flowchart', A2)
s.box(40, 52, 360, 50, ['Start: site, voltage, budget'], L, A2, size=17)
s.ar(220, 102, 220, 120)
for i, (q, yes) in enumerate([(['City, indoor, offshore', 'or costly land?'], ['Choose GIS', '70 to 90 percent less space']),
                              (['Coastal, polluted', 'or high altitude?'], ['Choose GIS', 'sealed from salt and dust']),
                              (['Upgrade on a tight', 'existing site?'], ['Hybrid MTS', 'gas breakers in an AIS yard'])]):
    cy = 164 + i * 112
    s.dia(220, cy, 340, 84, q, '#fff7e6', A2, 17)
    s.ar(390, cy, 438, cy); lab(s, 414, cy - 10, 'Yes', GREEN, 'middle', 17, 'bold')
    s.box(440, cy - 32, 340, 64, yes, A if i < 2 else '#ffffff', A2, '#ffffff' if i < 2 else A2, 17)
    s.ar(220, cy + 42, 220, cy + 68); lab(s, 232, cy + 62, 'No', RED, 'start', 17, 'bold')
s.box(40, 454, 360, 64, ['Choose AIS', 'lower capital cost, easy extension'], '#ecfdf5', GREEN, size=17)
s.box(25, 536, 750, 50, ['New project with climate targets: consider SF6 free GIS'], '#ffffff', A2, size=17)
fig(slug, 'gis-vs-ais-substation-selection-flowchart',
    'GIS vs AIS substation selection flowchart by land cost, pollution, altitude and site',
    'Diagram by Instrumentation Blog of the GIS or AIS choice: GIS for costly land, cities, coasts and high altitude, hybrid MTS for tight upgrades and AIS otherwise.',
    'When to Choose Each Technology', s.svg())

s = S(530, 'GIS vs AIS land area example 4320 square metres AIS against 864 square metres GIS with key numbers')
s.head('GIS vs AIS Land Area Example and Key Numbers', A2)
rect(s, 50, 80, 240, 240, '#fde68a', A2, 2.5, 0)
lab(s, 170, 190, 'AIS', A2, 'middle', 22, 'bold'); lab(s, 170, 220, '4320 m²', A2, 'middle', 20, 'bold')
g = 240 / math.sqrt(5)
rect(s, 320, 320 - g, g, g, A, A2, 2.5, 0)
lab(s, 320 + g / 2, 320 - g / 2 - 4, 'GIS', '#ffffff', 'middle', 18, 'bold'); lab(s, 320 + g / 2, 320 - g / 2 + 20, '864 m²', '#ffffff', 'middle', 17, 'bold')
lab(s, 220, 348, 'Same bays, 80 percent less area', A2, 'middle', 17, 'bold')
card(s, 470, 80, 305, ['80 percent reduction', '4320 minus 864', '*= 3456 m² saved', '*× 500 per m² = 1728000'], A2, L, 18, 32, 'Land saving')
for i, t in enumerate([['23500 ×', 'SF6 GWP vs CO2'], ['below 0.1 %', 'GIS leak per year'], ['30 to 40 yr', 'lifecycle view'], ['2 to 3 ×', 'air dielectric']]):
    s.box(25 + i * 190, 376, 180, 86, t, L, A2, size=17)
lab(s, 400, 504, 'In cities the land value often tips the balance toward GIS', A2, 'middle', 18, 'bold')
fig(slug, 'gis-vs-ais-land-area-key-numbers-infographic',
    'GIS vs AIS land area comparison: 4320 m² AIS against 864 m² GIS',
    'Diagram by Instrumentation Blog of the land area example: an 80 percent GIS reduction turns 4320 m² into 864 m², saving 3456 m², plus SF6 and lifecycle figures.',
    'Land Area Calculator', s.svg())

# ================= 9. VFD sizing =================
slug = 'vfd-sizing-selection-guide'
A, A2, L = '#2563eb', '#1e3a8a', '#eff6ff'

s = S(560, 'VFD sizing block diagram with supply, rectifier, DC bus, IGBT inverter, motor and the site checks')
s.head('VFD Sizing Block Diagram With Site Checks', A2)
rect(s, 168, 112, 474, 132, '#ffffff', A, 2, 10, '7 5')
lab(s, 405, 104, 'Variable frequency drive', A, 'middle', 17, 'bold')
for x, t in zip([25, 180, 335, 490, 645], [['Supply', '3 phase'], ['Rectifier', 'diodes'], ['DC bus', 'capacitors'], ['IGBT', 'inverter'], ['Motor', 'and load']]):
    s.box(x, 140, 130, 76, t, L if x not in (25, 645) else '#ffffff', A2, size=17)
for x1 in (155, 310, 465, 620): s.ar(x1, 178, x1 + 23, 178)
s.box(25, 270, 370, 80, ['Supply side', 'voltage, phases, harmonics, reactors'], L, A2, size=17)
s.box(405, 270, 370, 80, ['Derating', 'above 40 °C and above 1000 m'], L, A2, size=17)
s.box(25, 366, 370, 80, ['Switching frequency', 'higher kHz, lower output current'], L, A2, size=17)
s.box(405, 366, 370, 80, ['Motor cable length', 'long cable: add a dV/dt filter'], L, A2, size=17)
s.box(25, 470, 750, 56, ['Size by nameplate current and duty, not by kW alone'], A, A2, '#ffffff', 18)
fig(slug, 'vfd-sizing-drive-block-diagram',
    'VFD block diagram with rectifier, DC bus and inverter plus sizing checks for the site',
    'Diagram by Instrumentation Blog of a variable frequency drive from supply to motor, with the VFD sizing checks for supply, derating, switching frequency and motor cable length.',
    'What Is VFD Sizing?', s.svg())

s = S(600, 'VFD sizing steps flowchart with normal duty or heavy duty choice, derating, supply, cable and accessories')
s.head('VFD Sizing 7 Steps Flowchart', A2)
s.box(40, 52, 340, 50, ['1. Collect motor nameplate data'], L, A2, size=17)
s.ar(210, 102, 210, 118)
s.box(40, 120, 340, 50, ['2. Define the load torque type'], L, A2, size=17)
s.ar(210, 170, 210, 188)
s.dia(210, 234, 320, 88, ['Constant torque or', 'high breakaway?'], '#fff7e6', A2, 17)
s.ar(370, 234, 428, 234); lab(s, 399, 224, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(430, 200, 350, 68, ['3. Heavy duty rating', '150 percent for 1 minute'], A, A2, '#ffffff', 17)
s.ar(210, 278, 210, 302); lab(s, 222, 296, 'No', RED, 'start', 17, 'bold')
s.box(40, 304, 340, 68, ['3. Normal duty rating', '110 percent for 1 minute'], '#ffffff', A2, size=17)
s.ar(210, 372, 210, 398); s.ar(605, 268, 605, 398)
s.box(40, 400, 740, 50, ['4. Derate for ambient above 40 °C and altitude above 1000 m'], L, A2, size=17)
s.ar(210, 450, 210, 468)
s.box(40, 470, 350, 50, ['5. Check the supply side'], L, A2, size=17)
s.ar(390, 495, 428, 495)
s.box(430, 470, 350, 50, ['6. Review cable and filters'], L, A2, size=17)
s.ar(605, 520, 605, 538)
s.box(40, 540, 740, 50, ['7. Select braking resistor, input reactor and enclosure'], A, A2, '#ffffff', 17)
fig(slug, 'vfd-sizing-steps-flowchart',
    'VFD sizing flowchart with normal or heavy duty choice, derating and accessory steps',
    'Diagram by Instrumentation Blog of the seven VFD sizing steps, with heavy duty 150 percent for constant torque loads and normal duty 110 percent for fans and pumps.',
    '7 Proven Steps for Correct VFD Sizing', s.svg())

s = S(550, 'VFD sizing derating example: 28 A motor at 45 degrees and 1500 m needs a 31.0 A drive')
s.head('VFD Sizing Derating Formula Worked Example', A2)
card(s, 25, 56, 365, ['FLC 28 A, 45 °C, 1500 m', 'kT = 1 minus 0.05 = 0.95', 'kA = 1 minus 0.05 = 0.95', '*kT × kA = 0.9025', '*28 ÷ 0.9025 = 31.0 A'], A2, L, 18, 32, 'Worked example')
card(s, 410, 56, 365, ['Site at 2500 m', '15 percent derate', '*180 A drive delivers', '*only 153 A'], A2, L, 18, 32, 'Altitude example')
s.box(25, 280, 750, 86, ['Required drive current = FLC ÷ (kT × kA)', 'kT: 1 percent per °C above 40 °C', 'kA: 1 percent per 100 m above 1000 m'], '#ffffff', A2, size=17)
x0, k = 200, 16
rect(s, x0, 390, 28 * k, 40, '#93c5fd', A2, 2, 3); rect(s, x0, 444, 31 * k, 40, A, A2, 2, 3)
lab(s, 190, 416, 'Motor FLC', A2, 'end', 17, 'bold'); lab(s, 190, 470, 'Drive rating', A2, 'end', 17, 'bold')
lab(s, x0 + 28 * k + 10, 416, '28 A', A2, 'start', 17, 'bold'); lab(s, x0 + 31 * k + 10, 470, '31.0 A', A2, 'start', 17, 'bold')
lab(s, 400, 526, 'Always confirm the derating curves in the drive manual', A2, 'middle', 17, 'bold')
fig(slug, 'vfd-sizing-derating-formula-example-infographic',
    'VFD sizing derating example: 28 A motor at 45 °C and 1500 m needs 31.0 A',
    'Diagram by Instrumentation Blog of the VFD sizing formula example: kT 0.95 and kA 0.95 give 0.9025, so a 28 A motor needs a drive rated at least 31.0 A.',
    'VFD Sizing Formula', s.svg())


main()
