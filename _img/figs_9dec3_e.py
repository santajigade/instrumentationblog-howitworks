import sys, math; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'
RED = '#dc2626'
GREEN = '#15803d'
BLUE = '#2563eb'
AMBER = '#d97706'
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
        if len(title) * 0.55 * 19 > w - 16: WARN.append(f'card title overflow {title!r}')
        lab(s, x + w / 2, yy, title, A2, 'middle', 19, 'bold'); yy += 38
    for ln in lines:
        bold = ln.startswith('*'); ln = ln.lstrip('*')
        if len(ln) * 0.55 * size > w - 16: WARN.append(f'card overflow {ln!r}')
        lab(s, x + w / 2, yy, ln, A2 if bold else INK, 'middle', size, 'bold' if bold else 'normal'); yy += lh
    return y + h
def valve_h(s, x, y, c=INK):
    s.raw(f'<polygon points="{x-11},{y-9} {x-11},{y+9} {x},{y}" fill="#ffffff" stroke="{c}" stroke-width="2"/>')
    s.raw(f'<polygon points="{x+11},{y-9} {x+11},{y+9} {x},{y}" fill="#ffffff" stroke="{c}" stroke-width="2"/>')
def chip(s, x, y, w, h, text, c):
    rect(s, x, y, w, h, c, c, 1, h / 2)
    lab(s, x + w / 2, y + h / 2 + 6, text, '#ffffff', 'middle', 17, 'bold')

# ================= 1. Conduit fill =================
slug = 'conduit-fill-calculation'
A, A2, L = '#7c3aed', '#4c1d95', '#f5f3ff'

s = S(560, 'Conduit fill cross section with four 8 mm cables in a 28 mm conduit bore and the fill formula')
s.head('Conduit Fill Cross Section, 4 Cables in a 28 mm Bore', A2)
cx, cy = 200, 300
circ(s, cx, cy, 152, '#e5e7eb', GREY, 2)
circ(s, cx, cy, 140, '#ffffff', GREY, 2)
for x, y in [(160, 413), (200, 420), (240, 413), (180, 377)]:
    circ(s, x, y, 20, A, A2, 2); circ(s, x, y, 9, '#fbbf24', A2, 1.5)
s.ar(200, 230, 62, 230, A2, 2); s.ar(200, 230, 338, 230, A2, 2)
lab(s, 200, 218, 'D = 28 mm inside', A2, 'middle', 17, 'bold')
lab(s, 200, 300, 'Free space 67.35 %', GREY, 'middle', 17)
s.ln(240, 433, 300, 490, A2, 1.5)
lab(s, 300, 512, 'Cable OD d = 8 mm', A2, 'middle', 17, 'bold')
card(s, 390, 60, 390, ['Fill % = n × d² ÷ D² × 100', '= 4 × 8² ÷ 28² × 100', '= 256 ÷ 784 × 100', '*Fill = 32.65 %, below 40 %', 'Jam ratio = 28 ÷ 8 = 3.50'], A2, L, 17, 34, 'Fill formula, equal cables')
lab(s, 585, 302, 'Fill limits, NEC Chapter 9 Table 1', A2, 'middle', 17, 'bold')
s.box(390, 315, 185, 66, ['53 %', 'one cable'], L, A2, size=18)
s.box(595, 315, 185, 66, ['31 %', 'two cables'], L, A2, size=18)
s.box(390, 391, 185, 66, ['40 %', 'three or more'], A, A2, '#ffffff', size=18)
s.box(595, 391, 185, 66, ['60 %', 'nipple to 600 mm'], L, A2, size=17)
s.box(390, 475, 390, 62, ['Use the conduit inside diameter', 'from the catalogue, not nominal size'], '#ffffff', A2, size=17, bold_first=False)
fig(slug, 'conduit-fill-calculation-cross-section-diagram',
    'Conduit fill cross section diagram with four 8 mm cables in a 28 mm bore',
    'Diagram by Instrumentation Blog of four 8 mm cables in a 28 mm conduit bore giving 32.65 percent fill and a jam ratio of 3.50, with the 53, 31 and 40 percent limits.',
    'Conduit Fill Formula Step by Step', s.svg())

s = S(590, 'Flowchart of the six steps to size a conduit with fill limit, jam ratio and pulling checks')
s.head('How to Size a Conduit for Conduit Fill in 6 Steps', A2)
X, W = 30, 370
s.box(X, 60, W, 56, ['1. List every cable with its', 'overall outside diameter'], L, A2, size=17)
s.ar(215, 116, 215, 134)
s.box(X, 136, W, 56, ['2. Add the areas, π × d² ÷ 4,', 'for each cable'], L, A2, size=17)
s.ar(215, 192, 215, 210)
s.box(X, 212, W, 56, ['3. Pick the limit: 53 % for one,', '31 % for two, 40 % for more'], L, A2, size=17)
s.ar(215, 268, 215, 286)
s.box(X, 288, W, 56, ['4. Choose the smallest conduit', 'with area × limit above total'], L, A2, size=17)
s.ar(215, 344, 215, 362)
s.dia(215, 412, 340, 96, ['5. Three cables and', 'D ÷ d 2.8 to 3.2?'], '#fff7e6', A2, 17)
s.ar(385, 412, 440, 412); lab(s, 412, 402, 'Yes', RED, 'middle', 17, 'bold')
s.box(440, 372, 340, 80, ['Jamming risk: move to the', 'next conduit size and', 'recheck the fill'], '#fff1f2', RED, size=17)
s.pl([(610, 372), (610, 316), (402, 316)], RED, 2)
s.ar(215, 460, 215, 484); lab(s, 231, 478, 'No', GREEN, 'start', 17, 'bold')
s.box(X, 486, W, 56, ['6. Check the pull: bends, tension', 'and sidewall pressure'], '#ecfdf5', GREEN, size=17)
s.box(440, 60, 340, 210, ['Example', '4 cables of 8 mm in a', '28 mm bore: 256 ÷ 784', '= 32.65 %, below 40 %', 'Jam ratio 3.50 is outside', 'the 2.8 to 3.2 band: PASS'], '#ffffff', A2, size=17)
s.box(440, 486, 340, 70, ['Bends multiply tension, so', 'never stop a pull once begun'], L, A2, size=17, bold_first=False)
fig(slug, 'conduit-fill-sizing-6-steps-flowchart',
    'Conduit sizing flowchart from cable list and fill limit to jam ratio and pulling check',
    'Diagram by Instrumentation Blog of the six steps to size a conduit: list cables, add areas, pick the fill limit, choose the conduit, check jam ratio and check the pull.',
    '6 Proven Steps to Size a Conduit', s.svg())

s = S(570, 'Jam ratio bands from Cerrowire with a three cable example in 35 mm and 40 mm conduits')
s.head('Conduit Jam Ratio Bands and Second Worked Example', A2)
lab(s, 400, 74, 'Jamming probability by jam ratio D ÷ d, three cables', A2, 'middle', 18, 'bold')
px = lambda r: 60 + (r - 2.0) * 425
bands = [(2.0, 2.3, GREEN), (2.3, 2.6, '#86efac'), (2.6, 2.8, '#fbbf24'), (2.8, 3.0, RED), (3.0, 3.1, '#fbbf24'), (3.1, 3.2, '#86efac'), (3.2, 3.6, GREEN)]
for a, b, c in bands:
    rect(s, px(a), 150, px(b) - px(a), 50, c, '#ffffff', 1.5, 0)
for r in [2.0, 2.3, 2.6, 2.8, 3.0, 3.1, 3.2, 3.6]:
    s.ln(px(r), 200, px(r), 208, GREY, 2); lab(s, px(r), 228, f'{r:.1f}', INK, 'middle', 17)
for r, c, t in [(35 / 12, RED, '2.92'), (40 / 12, GREEN, '3.33'), (3.5, GREEN, '3.50')]:
    poly(s, [(px(r) - 9, 128), (px(r) + 9, 128), (px(r), 146)], c, c, 1)
    lab(s, px(r), 118, t, c, 'middle', 18, 'bold')
for i, (c, t) in enumerate([(GREEN, 'Very small'), ('#86efac', 'Small'), ('#fbbf24', 'Moderate'), (RED, 'Significant')]):
    x = 70 + i * 175
    rect(s, x, 248, 22, 22, c, GREY, 1, 3); lab(s, x + 32, 266, t, INK, 'start', 17)
card(s, 20, 296, 370, ['Fill = 3 × 144 ÷ 1225 = 35.27 %', 'Jam = 35 ÷ 12 = 2.92', '*Significant band: avoid'], RED, '#fff1f2', 17, 32, '35 mm bore, 3 cables of 12 mm')
card(s, 410, 296, 370, ['Fill = 3 × 144 ÷ 1600 = 27.0 %', 'Jam = 40 ÷ 12 = 3.33', '*Both checks pass'], GREEN, '#ecfdf5', 17, 32, '40 mm bore, same cables')
s.box(20, 458, 760, 90, ['EC and M example: 2 inch rigid conduit, ID 2.083 in, with', '0.653 in cable gives 3.19, jamming possible;', 'a 3 inch conduit raises the ratio to 4.73'], L, A2, size=17, bold_first=False)
fig(slug, 'conduit-fill-jam-ratio-bands-infographic',
    'Conduit jam ratio chart with jamming bands and a 35 mm versus 40 mm bore check',
    'Diagram by Instrumentation Blog of the Cerrowire jam ratio bands, where three 12 mm cables in a 35 mm bore give 2.92 while a 40 mm bore gives 3.33 and 27 percent fill.',
    'Jam Ratio: The Hidden Pulling Problem', s.svg())

# ================= 2. PLC redundancy =================
slug = 'plc-redundancy-hot-standby'
A, A2, L = '#0891b2', '#164e63', '#ecfeff'

s = S(600, 'PLC hot standby architecture with primary and standby CPU, sync link, redundant power, network and I/O')
s.head('PLC Redundancy Hot Standby Architecture', A2)
s.box(300, 56, 200, 56, ['Operator HMI', 'and SCADA'], '#ffffff', A2, size=17)
s.ln(120, 150, 680, 150, A, 3); s.ln(120, 170, 680, 170, BLUE, 3)
s.ln(380, 112, 380, 150, A, 3); s.ln(420, 112, 420, 170, BLUE, 3)
lab(s, 20, 140, 'Control network A and B', A2, 'start', 17, 'bold')
s.box(140, 200, 190, 100, ['Primary CPU', 'runs the process'], L, A2, size=17)
s.box(470, 200, 190, 100, ['Standby CPU', 'mirrors every scan'], L, A2, size=17)
for x in (200, 530):
    s.ln(x, 150, x, 200, A, 3)
for x in (270, 600):
    s.ln(x, 170, x, 200, BLUE, 3)
s.ln(330, 250, 470, 250, '#f59e0b', 6)
lab(s, 400, 238, 'Sync link', A2, 'middle', 17, 'bold')
lab(s, 400, 276, 'fibre', GREY, 'middle', 17)
s.box(20, 200, 100, 44, ['PSU A'], '#ffffff', A2, size=17)
s.box(20, 256, 100, 44, ['PSU B'], '#ffffff', A2, size=17)
s.box(680, 200, 100, 44, ['PSU A'], '#ffffff', A2, size=17)
s.box(680, 256, 100, 44, ['PSU B'], '#ffffff', A2, size=17)
s.ln(120, 222, 140, 222, RED, 3); s.ln(120, 278, 140, 278, RED, 3)
s.ln(660, 222, 680, 222, RED, 3); s.ln(660, 278, 680, 278, RED, 3)
s.ln(235, 300, 235, 400, A, 3); s.ln(565, 300, 565, 400, A, 3)
s.ln(255, 300, 255, 415, BLUE, 3); s.ln(545, 300, 545, 415, BLUE, 3)
s.ln(150, 400, 650, 400, A, 3); s.ln(150, 415, 650, 415, BLUE, 3)
lab(s, 20, 388, 'Redundant I/O network', A2, 'start', 17, 'bold')
s.box(130, 450, 220, 64, ['Remote I/O rack 1', 'dual adapters'], '#ffffff', A2, size=17)
s.box(450, 450, 220, 64, ['Remote I/O rack 2', 'dual adapters'], '#ffffff', A2, size=17)
for x in (220, 540):
    s.ln(x, 400, x, 450, A, 3)
for x in (260, 580):
    s.ln(x, 415, x, 450, BLUE, 3)
lab(s, 400, 552, 'Synchronized every scan: I/O status, memory values,', A2, 'middle', 17, 'bold')
lab(s, 400, 578, 'timers, counters and program changes', A2, 'middle', 17, 'bold')
fig(slug, 'plc-redundancy-hot-standby-architecture-diagram',
    'PLC redundancy hot standby diagram with primary and standby CPU, sync link and dual networks',
    'Diagram by Instrumentation Blog of a hot standby PLC with primary and standby CPUs joined by a fibre sync link, redundant power supplies, control network and remote I/O.',
    'What Actually Gets Synchronized in Hot Standby', s.svg())

s = S(600, 'Flowchart to choose cold, warm or hot standby PLC redundancy from process downtime tolerance')
s.head('Choosing the Right PLC Redundancy Level', A2)
s.box(50, 56, 360, 46, ['Start: what does a PLC stop cost?'], '#ffffff', A2, size=17)
s.ar(230, 102, 230, 120)
s.dia(230, 175, 360, 110, ['Minutes to hours of', 'downtime acceptable?'], '#fff7e6', A2, 17)
s.ar(410, 175, 470, 175); lab(s, 440, 165, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(470, 120, 310, 110, ['Cold standby', 'Spare, manual swap', 'Parallel equipment,', 'small machine control'], '#eff6ff', BLUE, size=17)
s.ar(230, 230, 230, 280); lab(s, 246, 260, 'No', RED, 'start', 17, 'bold')
s.dia(230, 335, 360, 110, ['Brief bump of a few', 'scans tolerable?'], '#fff7e6', A2, 17)
s.ar(410, 335, 470, 335); lab(s, 440, 325, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(470, 280, 310, 110, ['Warm standby', 'Bump on switchover', 'Fluid transfer,', 'pump stations'], '#fffbeb', AMBER, size=17)
s.pl([(230, 390), (230, 505), (470, 505)]); lab(s, 246, 420, 'No', RED, 'start', 17, 'bold')
s.box(470, 450, 310, 110, ['Hot standby', 'Bumpless, milliseconds', 'Reactors, turbines, boilers,', 'pharma batches mid cycle'], '#fef2f2', RED, size=17)
lab(s, 30, 590, 'Redundancy guards against hardware faults, not logic bugs', A2, 'start', 17, 'bold')
fig(slug, 'plc-redundancy-level-selection-flowchart',
    'Flowchart for choosing cold, warm or hot standby PLC redundancy by downtime tolerance',
    'Diagram by Instrumentation Blog of how to pick a redundancy level: cold standby if hours of downtime are fine, warm if a brief bump is fine, otherwise hot standby.',
    'Choosing the Right Redundancy Level', s.svg())

s = S(550, 'Comparison chart of cold, warm and hot standby PLC redundancy with stage play analogy')
s.head('Cold vs Warm vs Hot Standby PLC Redundancy', A2)
table(s, 20, 56, [(190, 'Feature'), (190, 'Cold'), (190, 'Warm'), (190, 'Hot')],
      [['Backup power', 'Off', 'On, part synced', 'On, fully synced'],
       ['Failover time', 'Minutes to hours', 'A few scans', 'Milliseconds'],
       ['Interruption', 'Significant', 'Brief bump', 'None'],
       ['Manual work', 'Required', 'Minimal', 'None'],
       ['Relative cost', 'Low', 'Moderate', 'High']], A, A2, L, 50)
lab(s, 400, 400, 'Stage play analogy for each standby type', A2, 'middle', 18, 'bold')
s.box(20, 415, 240, 110, ['Cold', 'Understudy handed', 'the script mid show'], '#eff6ff', BLUE, size=17)
s.box(280, 415, 240, 110, ['Warm', 'Watched rehearsals,', 'a small stumble'], '#fffbeb', AMBER, size=17)
s.box(540, 415, 240, 110, ['Hot', 'Same lines in sync,', 'audience never knows'], '#fef2f2', RED, size=17)
fig(slug, 'plc-redundancy-cold-warm-hot-standby-comparison-chart',
    'PLC redundancy comparison chart of cold, warm and hot standby failover time and cost',
    'Diagram by Instrumentation Blog comparing cold, warm and hot standby on backup power, failover time, interruption, manual work and cost, with the stage understudy analogy.',
    'Comparison Table', s.svg())

# ================= 3. Instrument air consumption =================
slug = 'instrument-air-consumption-calculation'
A, A2, L = '#0d9488', '#134e4a', '#f0fdfa'

s = S(560, 'Instrument air system from compressor, aftercooler, receiver, dryer and filters to ring header and valves')
s.head('Instrument Air System from Compressor to Valve', A2)
items = [['Compressor', '7 to 8 bar'], ['Aftercooler', 'removes heat'], ['Receiver', 'peak buffer'], ['Dryer', 'desiccant'], ['Filters', 'ISA 7.0.01']]
for i, ln in enumerate(items):
    x = 20 + i * 155
    s.box(x, 72, 135, 70, ln, L, A2, size=17)
    if i < 4: s.ar(x + 135, 107, x + 155, 107, A2, 2.5)
s.ar(707, 142, 707, 208, A, 3)
rect(s, 120, 210, 600, 90, 'none', A, 6, 30)
lab(s, 420, 262, 'Main header ring, about 6 bar', A2, 'middle', 18, 'bold')
circ(s, 120, 255, 18, '#ffffff', A2, 2); lab(s, 120, 261, 'PT', A2, 'middle', 17, 'bold')
lab(s, 55, 261, 'Far end', A2, 'middle', 17)
ends = [['Positioner', 'control valve'], ['Solenoid', 'on off valve'], ['Bubbler', 'or purge']]
for i, x in enumerate([230, 420, 610]):
    s.ln(x, 300, x, 360, A, 3); valve_v(s, x, 330, A2)
    s.box(x - 70, 360, 140, 52, ['Filter', 'regulator'], '#ffffff', A2, size=17)
    s.ar(x, 412, x, 438, A2, 2.5)
    s.box(x - 80, 440, 160, 56, ends[i], L, A2, size=17)
lab(s, 400, 538, 'A ring main feeds each branch from two directions for steadier pressure', A2, 'middle', 17)
fig(slug, 'instrument-air-consumption-system-header-diagram',
    'Instrument air system diagram from compressor and dryer to ring header and filter regulators',
    'Diagram by Instrumentation Blog of the instrument air chain: compressor, aftercooler, receiver, dryer and filters feeding a 6 bar ring header, isolation valves and filter regulators.',
    'Header and Distribution Sizing', s.svg())

s = S(580, 'Seven step flowchart to calculate instrument air consumption from consumer list to equipment sizing')
s.head('Instrument Air Consumption Calculation in 7 Steps', A2)
steps = [['1. List every consumer', 'from the instrument index'], ['2. Take datasheet bleed', 'at actual supply pressure'],
         ['3. Add stroking demand', 'for a busy period'], ['4. Add purges: bubblers,', 'panels and analyzers'],
         ['5. Add leakage', 'often 10 %'], ['6. Add future margin', 'per the specification'],
         ['7. Size equipment: add dryer', 'purge, then compressor']]
for i, ln in enumerate(steps):
    y = 60 + i * 72
    fill = L if i < 4 else ('#fffbeb' if i < 6 else '#ecfdf5')
    s.box(30, y, 380, 50, ln, fill, A2, size=17)
    if i < 6: s.ar(220, y + 50, 220, y + 70, A2, 2)
s.pl([(418, 62), (430, 62), (430, 326), (418, 326)], A2, 2, False)
s.ln(430, 194, 445, 194, A2, 2)
s.box(445, 150, 335, 88, ['Steps 1 to 4', 'real air consumption', 'of all devices'], L, A2, size=17)
s.pl([(418, 348), (430, 348), (430, 470), (418, 470)], AMBER, 2, False)
s.ln(430, 409, 445, 409, AMBER, 2)
s.box(445, 365, 335, 88, ['Steps 5 and 6', 'allowances for leaks', 'and future growth'], '#fffbeb', AMBER, size=17)
s.ar(410, 517, 445, 517, GREEN, 2)
s.box(445, 478, 335, 80, ['Q compressor =', 'Q design ÷ (1 minus purge)'], '#ecfdf5', GREEN, size=17)
fig(slug, 'instrument-air-consumption-7-steps-flowchart',
    'Instrument air consumption calculation flowchart in 7 steps from consumer list to compressor size',
    'Diagram by Instrumentation Blog of the seven steps: list consumers, take bleed, add stroking and purges, add leakage and margin, then size the compressor with dryer purge.',
    'How to Calculate Instrument Air Consumption in 7 Steps', s.svg())

s = S(570, 'Instrument air consumption worked example bar chart from 58 to 90.1 Nm3/h with receiver and stroke cards')
s.head('Instrument Air Consumption Example, 90.1 Nm³/h', A2)
rows = [('Positioners, 40 × 1.2', 48, '#99f6e4'), ('On off valves, 20 × 0.5', 10, '#99f6e4'), ('Q steady', 58, A),
        ('Leak 10 %, × 1.10', 63.8, '#0f766e'), ('Margin 20 %, × 1.20', 76.6, '#115e59'), ('Purge 15 %, ÷ 0.85', 90.1, A2)]
for i, (n, v, c) in enumerate(rows):
    y = 72 + i * 52
    lab(s, 30, y + 22, n, INK, 'start', 17, 'bold' if i in (2, 5) else 'normal')
    w = v * 4.3
    rect(s, 270, y, w, 32, c, c, 1, 4)
    lab(s, 270 + w + 10, y + 22, f'{v:g} Nm³/h', A2, 'start', 17, 'bold')
card(s, 20, 392, 370, ['V = Q × t × Pa ÷ (P1 minus P2)', '= 1.28 × 5 × 1.013 ÷ 2.5', '*V = 2.6 m³'], A2, L, 17, 32, 'Receiver, 5 min hold up')
card(s, 410, 392, 370, ['5 L × (6 + 1.013) ÷ 1.013', '= 34.6 L free air per stroke', '*10 strokes per hour = 0.35 Nm³/h'], A2, L, 17, 32, 'Air per valve stroke')
fig(slug, 'instrument-air-consumption-worked-example-infographic',
    'Instrument air demand example 58 Nm3/h steady rising to 90.1 Nm3/h compressor capacity',
    'Diagram by Instrumentation Blog of the worked example: 40 positioners and 20 on off valves give 58 Nm3/h, then leakage, margin and dryer purge raise it to 90.1 Nm3/h.',
    'Demand Formula and Worked Example', s.svg())

# ================= 4. Power inverter =================
slug = 'power-inverter-working-principle'
A, A2, L = '#ea580c', '#7c2d12', '#fff7ed'

s = S(560, 'Power inverter H bridge circuit with switches S1 to S4, LC filter, load and battery')
s.head('Power Inverter H Bridge with LC Filter and Load', A2)
s.ln(70, 120, 560, 120, INK, 3); s.ln(70, 440, 560, 440, INK, 3)
s.ln(70, 120, 70, 268, INK, 3); s.ln(70, 292, 70, 440, INK, 3)
s.ln(40, 268, 100, 268, INK, 4); s.ln(55, 292, 85, 292, INK, 6)
lab(s, 108, 262, '+', INK, 'start', 20, 'bold')
lab(s, 100, 300, '12 V DC', A2, 'start', 17, 'bold')
for x, top, bot in [(250, 'S1', 'S3'), (560, 'S2', 'S4')]:
    s.ln(x, 120, x, 170, INK, 3); s.ln(x, 230, x, 330, INK, 3); s.ln(x, 390, x, 440, INK, 3)
    s.box(x - 28, 170, 56, 60, [top], A if top in ('S1',) else '#ffffff', A2, '#ffffff' if top == 'S1' else A2, size=18)
    s.box(x - 28, 330, 56, 60, [bot], A if bot == 'S4' else '#ffffff', A2, '#ffffff' if bot == 'S4' else A2, size=18)
    dot(s, x, 120); dot(s, x, 440); dot(s, x, 280)
lab(s, 236, 300, 'A', A2, 'end', 18, 'bold'); lab(s, 574, 300, 'B', A2, 'start', 18, 'bold')
s.ln(250, 280, 300, 280, INK, 3)
s.raw('<path d="M300 280 a10 10 0 0 1 20 0 a10 10 0 0 1 20 0 a10 10 0 0 1 20 0 a10 10 0 0 1 20 0" fill="none" stroke="#1a2b4a" stroke-width="3"/>')
lab(s, 340, 258, 'L', A2, 'middle', 18, 'bold')
s.ln(380, 280, 440, 280, INK, 3); dot(s, 410, 280)
rect(s, 440, 262, 60, 36, '#ffffff', A2, 2.5, 4); lab(s, 470, 286, 'Load', A2, 'middle', 17, 'bold')
s.ln(500, 280, 560, 280, INK, 3); dot(s, 518, 280)
s.ln(410, 280, 410, 314, INK, 3); s.ln(394, 314, 426, 314, INK, 4); s.ln(394, 326, 426, 326, INK, 4)
s.ln(410, 326, 410, 360, INK, 3); s.ln(410, 360, 518, 360, INK, 3); s.ln(518, 360, 518, 280, INK, 3)
lab(s, 388, 328, 'C', A2, 'end', 18, 'bold')
s.ar(435, 238, 505, 238, A, 3)
s.ar(505, 400, 435, 400, BLUE, 3)
s.box(600, 140, 180, 100, ['Positive half', 'S1 and S4 on,', 'current A to B'], L, A, size=17)
s.box(600, 330, 180, 100, ['Negative half', 'S2 and S3 on,', 'current B to A'], '#eff6ff', BLUE, size=17)
lab(s, 400, 500, 'Diagonal pairs switch alternately: S1 and S4, then S2 and S3', A2, 'middle', 17)
lab(s, 400, 530, 'PWM drives the gates and the LC filter leaves a 50 Hz sine', A2, 'middle', 17)
fig(slug, 'power-inverter-h-bridge-lc-filter-diagram',
    'Power inverter H bridge circuit diagram with four switches, LC filter and load current paths',
    'Diagram by Instrumentation Blog of a power inverter H bridge where S1 and S4 drive current one way and S2 and S3 the other way through the LC filter and load.',
    'What Is a Power Inverter?', s.svg())

s = S(560, 'Sine PWM flowchart of a power inverter from sine reference and carrier compare to gate pulses, H bridge and LC filter')
s.head('Power Inverter Sine PWM Signal Flow', A2)
names = [['1. Sine reference', '50 Hz from the controller'], ['2. Carrier compare', 'with a fast triangle'],
         ['3. Gate pulses', 'width follows the reference'], ['4. H bridge output', 'pulses of varying width'],
         ['5. LC filter', 'removes carrier, leaves sine']]
N = 680; x0, xw = 420, 340
def ref(t): return 0.85 * math.sin(2 * math.pi * t)
def tri(t):
    f = (t * 15) % 1.0
    return 4 * abs(f - 0.5) - 1
def wave(fn, yc, amp=25):
    return [(x0 + xw * k / N, yc - amp * fn(k / N)) for k in range(N + 1)]
def steps(yc, hi, lo):
    pts = []; prev = None
    for k in range(N + 1):
        t = k / N; v = hi if ref(t) > tri(t) else lo
        x = x0 + xw * t
        if prev is not None and v != prev: pts.append((x, yc - 25 * prev))
        pts.append((x, yc - 25 * v)); prev = v
    return pts
for i, ln in enumerate(names):
    y = 60 + i * 100; yc = y + 35
    s.box(30, y, 330, 70, ln, L, A2, size=17)
    if i < 4: s.ar(195, y + 70, 195, y + 98, A2, 2.5)
    s.ln(x0, yc, x0 + xw, yc, '#d1d5db', 1)
    if i == 0: s.pl(wave(ref, yc), A, 3, False)
    if i == 1:
        s.pl(wave(tri, yc), GREY, 1.5, False); s.pl(wave(ref, yc), A, 3, False)
    if i == 2: s.pl(steps(yc, 1, -1), A2, 2, False)
    if i == 3: s.pl(steps(yc, 1, -1), BLUE, 2, False)
    if i == 4: s.pl(wave(ref, yc), GREEN, 4, False)
fig(slug, 'power-inverter-sine-pwm-signal-flowchart',
    'Power inverter sine PWM flowchart from reference and triangle carrier to gate pulses and filtered sine',
    'Diagram by Instrumentation Blog of sine PWM in an inverter: a 50 Hz reference is compared with a fast triangle, the pulses drive the H bridge and the LC filter leaves a sine.',
    'How a Power Inverter Uses PWM', s.svg())

s = S(560, 'Power inverter battery current and backup time worked example with current at 12, 24 and 48 V')
s.head('Power Inverter Battery Current and Backup Time', A2)
card(s, 20, 58, 390, ['800 VA × 0.8 pf = 640 W', 'I = 640 ÷ (12 × 0.85)', '*Battery current = 62.7 A', '150 Ah × 12 V × 0.8 = 1440 Wh',
                      'Backup = 1440 ÷ (640 ÷ 0.85)', '*Backup ≈ 1.9 hours'], A2, L, 17, 32, 'Worked example')
lab(s, 610, 74, 'Battery current at 640 W', A2, 'middle', 18, 'bold')
base = 300
for i, (v, a) in enumerate([(12, 62.7), (24, 31.4), (48, 15.7)]):
    x = 460 + i * 110; h = a * 3
    rect(s, x, base - h, 80, h, A if i == 0 else '#fb923c', A2, 1.5, 4)
    lab(s, x + 40, base - h - 10, f'{a:g} A', A2, 'middle', 17, 'bold')
    lab(s, x + 40, base + 24, f'{v} V', INK, 'middle', 17)
s.ln(445, base, 790, base, GREY, 2)
s.box(20, 334, 240, 116, ['Square wave', 'cheapest, high THD', 'heaters, resistive'], '#ffffff', A2, size=17)
s.box(280, 334, 240, 116, ['Modified sine', 'zero step in between', 'lights, chargers'], '#ffffff', A2, size=17)
s.box(540, 334, 240, 116, ['Pure sine', 'PWM plus LC filter', 'motors, pumps, medical'], L, A2, size=17)
s.box(20, 474, 760, 60, ['Doubling battery voltage halves current and cable losses'], A, A2, '#ffffff', size=18)
fig(slug, 'power-inverter-battery-current-backup-infographic',
    'Power inverter battery current 62.7 A and 1.9 hour backup example at 12 V',
    'Diagram by Instrumentation Blog of the 640 W example drawing 62.7 A from 12 V for about 1.9 hours of backup, with current falling at 24 V and 48 V.',
    'Battery Current and Backup Formula', s.svg())

# ================= 5. Pressure transmitter installation =================
slug = 'pressure-transmitter-installation-tips'
A, A2, L = '#2563eb', '#1e3a8a', '#eff6ff'

s = S(560, 'Pressure transmitter installation for gas with tap on top and liquid with tap on side and sloped impulse lines')
s.head('Pressure Transmitter Installation: Gas vs Liquid Taps', A2)
s.ln(400, 60, 400, 545, GREY, 2, '6 5')
lab(s, 205, 82, 'Gas service', A2, 'middle', 20, 'bold')
lab(s, 205, 110, 'Tap on top, transmitter above,', INK, 'middle', 17)
lab(s, 205, 134, 'line slopes down to the process', INK, 'middle', 17)
circ(s, 205, 430, 45, '#f3f4f6', GREY, 3)
lab(s, 205, 436, 'Gas', GREY, 'middle', 17, 'bold')
s.pl([(205, 385), (205, 330), (285, 270), (285, 240)], A2, 4, False)
valve_v(s, 205, 355, A2)
s.box(245, 180, 80, 60, ['PT'], A, A2, '#ffffff', size=20)
s.ar(275, 300, 228, 336, BLUE, 2.5)
lab(s, 205, 510, 'Self draining: condensate', A2, 'middle', 17, 'bold')
lab(s, 205, 535, 'runs back into the line', A2, 'middle', 17, 'bold')
lab(s, 600, 82, 'Liquid service', A2, 'middle', 20, 'bold')
lab(s, 600, 110, 'Tap on side, transmitter below,', INK, 'middle', 17)
lab(s, 600, 134, 'line slopes down to instrument', INK, 'middle', 17)
circ(s, 520, 230, 45, '#bfdbfe', GREY, 3)
lab(s, 520, 236, 'Liquid', A2, 'middle', 17, 'bold')
s.pl([(565, 230), (650, 230), (700, 330), (700, 370)], A2, 4, False)
valve_h(s, 610, 230, A2)
s.box(660, 370, 80, 60, ['PT'], A, A2, '#ffffff', size=20)
s.ar(668, 296, 640, 244, RED, 2.5)
lab(s, 600, 510, 'Self venting: gas bubbles', A2, 'middle', 17, 'bold')
lab(s, 600, 535, 'rise back into the line', A2, 'middle', 17, 'bold')
fig(slug, 'pressure-transmitter-installation-impulse-slope-diagram',
    'Pressure transmitter installation diagram with gas tap on top and liquid tap on side',
    'Diagram by Instrumentation Blog of impulse line routing: gas taps on top with the transmitter above so liquid drains back, liquid taps on the side with the transmitter below so gas vents.',
    'Impulse Tubing: Self Draining and Self Venting', s.svg())

s = S(600, 'Flowchart for choosing a remote diaphragm seal and selecting its components for a pressure transmitter')
s.head('Pressure Transmitter Remote Seal Selection Flow', A2)
s.box(40, 56, 360, 44, ['Review the process conditions'], '#ffffff', A2, size=17)
s.ar(220, 100, 220, 112)
s.dia(220, 170, 360, 116, ['Corrosive, viscous, hot,', 'freezing or sanitary?'], '#fff7e6', A2, 17)
s.ar(400, 170, 460, 170); lab(s, 430, 160, 'No', RED, 'middle', 17, 'bold')
s.box(460, 126, 320, 88, ['Direct mount with', 'isolation valve and short,', 'self draining or venting tubing'], '#ffffff', A2, size=17)
s.ar(220, 228, 220, 244); lab(s, 236, 242, 'Yes', GREEN, 'start', 17, 'bold')
s.box(40, 246, 360, 46, ['Use a remote diaphragm seal'], A, A2, '#ffffff', size=17)
rules = [['1. Larger diaphragm diameter'], ['2. Shortest capillary length'], ['3. Two seals: match size,', 'capillary and fill fluid'],
         ['4. Vacuum: mount at or', 'below the lower tap'], ['5. Fill fluid for highest', 'temperature, lowest pressure']]
y = 304
for i, r in enumerate(rules):
    h = 38 if len(r) == 1 else 50
    s.box(40, y, 360, h, r, L, A2, size=17, bold_first=False)
    s.ar(220, y - 12, 220, y - 1, A2, 2)
    y += h + 12
s.box(460, 260, 320, 96, ['Siphon of the right material', 'for vapours above 60 °C;', 'dampener fluid compatible'], '#ffffff', A2, size=17, bold_first=False)
s.box(460, 380, 320, 120, ['A seal adds fill fluid', 'temperature effects, so', 'check the full range and', 'flushing connection need'], '#fff1f2', RED, size=17)
fig(slug, 'pressure-transmitter-installation-remote-seal-flowchart',
    'Remote diaphragm seal selection flowchart for pressure transmitter installation on difficult process',
    'Diagram by Instrumentation Blog of when to use a remote diaphragm seal and the five component rules: larger diaphragm, short capillary, matched seals, vacuum mounting and fill fluid choice.',
    'Selecting Remote Seal Components Correctly', s.svg())

s = S(540, 'Chart of maximum process temperature for coplanar, traditional and level transmitter flanges')
s.head('Pressure Transmitter Flange Temperature Limits', A2)
gx = lambda t: 220 + t * 3.2
for i, (n, t, c) in enumerate([('Coplanar', 120, A), ('Traditional', 150, A2)]):
    y = 80 + i * 70
    lab(s, 30, y + 30, n, INK, 'start', 18, 'bold')
    rect(s, gx(0), y, gx(t) - gx(0), 44, c, c, 1, 6)
    lab(s, gx(t) - 12, y + 29, f'up to {t} °C', '#ffffff', 'end', 18, 'bold')
lab(s, 30, 250, 'Level', INK, 'start', 18, 'bold')
rect(s, gx(0), 220, gx(160) - gx(0), 44, L, A2, 2, 6, '8 6')
lab(s, (gx(0) + gx(160)) / 2, 249, 'application dependent', A2, 'middle', 18, 'bold')
s.ln(gx(0), 280, gx(160), 280, GREY, 2)
for t in (0, 40, 80, 120, 160):
    s.ln(gx(t), 280, gx(t), 288, GREY, 2); lab(s, gx(t), 308, f'{t}', INK, 'middle', 17)
lab(s, gx(80), 334, 'Maximum process temperature, °C', GREY, 'middle', 17)
s.box(20, 360, 240, 110, ['Coplanar', 'small, light, standard', 'on newer transmitters'], L, A2, size=17)
s.box(280, 360, 240, 110, ['Traditional', 'biplanar layout,', 'older installations'], L, A2, size=17)
s.box(540, 360, 240, 110, ['Level', 'simple, low cost,', 'direct process mount'], L, A2, size=17)
lab(s, 400, 505, 'Above 120 °C and up to 150 °C, only the traditional flange suits', A2, 'middle', 17)
fig(slug, 'pressure-transmitter-installation-flange-temperature-chart',
    'Pressure transmitter flange chart with coplanar up to 120 °C and traditional up to 150 °C',
    'Diagram by Instrumentation Blog of transmitter process flange limits: coplanar up to 120 °C, traditional up to 150 °C and level flanges rated by application.',
    'Process Flanges: Coplanar, Traditional, and Level', s.svg())

# ================= 6. Capacitor failure modes =================
slug = 'electrolytic-vs-ceramic-vs-tantalum-capacitor-failure-modes'
A, A2, L = '#be123c', '#881337', '#fff1f2'
FK = 'electrolytic-vs-ceramic-vs-tantalum-capacitor-failure-modes'

s = S(580, 'Electrolytic, ceramic and tantalum capacitor failure mechanisms side by side')
s.head('Electrolytic, Ceramic and Tantalum Capacitor Failures', A2)
for x in (20, 280, 540):
    rect(s, x, 58, 240, 500, '#ffffff', '#e5e7eb', 2, 12)
# electrolytic can
s.raw('<path d="M90 140 Q140 112 190 140 L190 290 L90 290 Z" fill="#cbd5e1" stroke="#334155" stroke-width="2.5"/>')
rect(s, 90, 290, 100, 20, '#334155', '#334155', 1, 2)
s.ln(120, 310, 120, 345, GREY, 3); s.ln(160, 310, 160, 345, GREY, 3)
s.ar(100, 315, 70, 345, BLUE, 2); s.ar(180, 315, 210, 345, BLUE, 2)
lab(s, 140, 104, 'bulging vent', RED, 'middle', 17, 'bold')
lab(s, 140, 220, 'electrolyte', INK, 'middle', 17)
# ceramic MLCC
rect(s, 320, 170, 24, 80, '#9ca3af', '#4b5563', 2, 2); rect(s, 456, 170, 24, 80, '#9ca3af', '#4b5563', 2, 2)
rect(s, 344, 170, 112, 80, '#fde68a', '#92400e', 2, 0)
for k in range(6):
    yy = 180 + k * 12
    if k % 2 == 0: s.ln(344, yy, 440, yy, '#6b7280', 2)
    else: s.ln(360, yy, 456, yy, '#6b7280', 2)
s.pl([(452, 250), (436, 226), (446, 208), (428, 184)], RED, 3, False)
s.raw('<path d="M300 300 Q400 270 500 300" fill="none" stroke="#15803d" stroke-width="8"/>')
s.ar(305, 330, 305, 305, GREY, 2); s.ar(495, 330, 495, 305, GREY, 2)
lab(s, 400, 150, 'MLCC stack', INK, 'middle', 17)
lab(s, 400, 340, 'board flex', GREY, 'middle', 17)
# tantalum
rect(s, 595, 150, 130, 140, '#1f2937', '#111827', 2, 14)
rect(s, 605, 160, 110, 120, '#6b7280', A, 3, 10)
poly(s, [(690, 196), (698, 208), (712, 204), (702, 216), (710, 230), (696, 224), (688, 236), (684, 222), (670, 220), (680, 210), (672, 198), (686, 202)], '#fbbf24', RED, 2)
s.ln(660, 290, 660, 330, GREY, 3)
lab(s, 660, 130, 'oxide defect', RED, 'middle', 17, 'bold')
lab(s, 640, 254, 'pellet', '#ffffff', 'middle', 17)
texts = [(140, ['Electrolytic', 'Electrolyte dries out,', 'ESR rises, capacitance', 'falls, the can bulges', 'over years']),
         (400, ['Ceramic MLCC', 'Flex or thermal shock', 'cracks the stack, the', 'crack bridges layers', 'into a short']),
         (660, ['Tantalum', 'Thin oxide breaks', 'down on a voltage', 'surge: hard short,', 'heat, may burn'])]
for x, ln in texts:
    lab(s, x, 384, ln[0], A2, 'middle', 19, 'bold')
    for k, t in enumerate(ln[1:]):
        lab(s, x, 414 + k * 25, t, INK, 'middle', 17)
chip(s, 45, 516, 190, 32, 'Fails open, slowly', GREEN)
chip(s, 305, 516, 190, 32, 'Fails short', RED)
chip(s, 565, 516, 190, 32, 'Fails short', RED)
fig(slug, FK + '-diagram',
    'Electrolytic vs ceramic vs tantalum capacitor failure modes diagram of dry out, crack and oxide short',
    'Diagram by Instrumentation Blog of three capacitor failures: an electrolytic drying out and bulging, a ceramic MLCC cracked by board flex and a tantalum oxide defect shorting under surge.',
    'The Three Failure Modes at a Glance', s.svg())

s = S(600, 'Field diagnosis flowchart for a failed electrolytic, ceramic or tantalum capacitor')
s.head('How to Diagnose a Failed Capacitor in the Field', A2)
s.box(30, 56, 380, 46, ['Visual check with magnification'], '#ffffff', A2, size=17)
s.ar(220, 102, 220, 122)
s.dia(220, 175, 340, 104, ['Bulging, scorched', 'or cracked part?'], '#fff7e6', A2, 17)
s.ar(390, 175, 450, 175); lab(s, 420, 165, 'Yes', RED, 'middle', 17, 'bold')
s.box(450, 120, 330, 110, ['Replace the part', 'Bulge: electrolytic', 'Scorch: tantalum', 'Crack: ceramic'], L, A, size=17)
s.ar(220, 227, 220, 252); lab(s, 236, 246, 'No', GREEN, 'start', 17, 'bold')
s.box(30, 254, 380, 50, ['In circuit ESR meter', 'on electrolytic parts'], '#ffffff', A2, size=17)
s.ar(220, 304, 220, 324)
s.dia(220, 376, 340, 104, ['ESR above the', 'good baseline?'], '#fff7e6', A2, 17)
s.ar(390, 376, 450, 376); lab(s, 420, 366, 'Yes', RED, 'middle', 17, 'bold')
s.box(450, 336, 330, 80, ['Aged electrolytic,', 'replace it'], L, A, size=17)
s.ar(220, 428, 220, 452); lab(s, 236, 446, 'No', GREEN, 'start', 17, 'bold')
s.box(30, 454, 380, 60, ['Desolder, measure C against', 'datasheet, check for a short'], '#ffffff', A2, size=17, bold_first=False)
s.ar(410, 484, 450, 484)
s.box(450, 440, 330, 90, ['Still unclear: thermal', 'camera under load, the', 'hottest part is the suspect'], '#fffbeb', AMBER, size=17, bold_first=False)
lab(s, 400, 575, 'Log type, location, ambient and symptom for every failure', A2, 'middle', 17, 'bold')
fig(slug, FK + '-flowchart',
    'Capacitor field diagnosis flowchart with visual check, ESR meter, capacitance and thermal camera',
    'Diagram by Instrumentation Blog of capacitor fault finding: visual check, in circuit ESR test, desoldered capacitance and short check, then a thermal camera under load.',
    'Diagnosing a Failed Capacitor in the Field', s.svg())

s = S(540, 'Capacitor derating rules, electrolytic life versus temperature and fail open or short summary')
s.head('Capacitor Derating Rules to Prevent Early Failure', A2)
card(s, 20, 56, 240, ['Derate to 70 to 80 %', 'of rated voltage', 'and ripple current'], A2, L, 17, 30, 'Electrolytic')
card(s, 280, 56, 240, ['Derate to about 50 %', 'of rated voltage,', 'fuse or limit current'], A2, L, 17, 30, 'Tantalum')
card(s, 540, 56, 240, ['10 µF 16 V part reads', '4 to 5 µF at 12 V DC,', 'check DC bias'], A2, L, 17, 30, 'Ceramic')
lab(s, 240, 232, 'Electrolytic life halves every 10 °C hotter', A2, 'middle', 18, 'bold')
base = 490
for i, (t, v) in enumerate([('Base', 100), ('+10 °C', 50), ('+20 °C', 25), ('+30 °C', 12.5)]):
    x = 50 + i * 100; h = v * 2
    rect(s, x, base - h, 70, h, A if i == 0 else '#fb7185', A2, 1.5, 4)
    lab(s, x + 35, base - h - 10, f'{v:g} %', A2, 'middle', 17, 'bold')
    lab(s, x + 35, base + 24, t, INK, 'middle', 17)
s.ln(30, base, 450, base, GREY, 2)
s.box(480, 260, 300, 110, ['Fails short', 'standard tantalum,', 'cracked ceramic'], '#fef2f2', RED, size=17)
s.box(480, 390, 300, 110, ['Fails open', 'polymer tantalum,', 'dried electrolytic'], '#ecfdf5', GREEN, size=17)
fig(slug, FK + '-chart',
    'Capacitor derating chart for electrolytic, tantalum and ceramic with life versus temperature bars',
    'Diagram by Instrumentation Blog of capacitor derating: electrolytic at 70 to 80 percent, tantalum at half voltage, ceramic DC bias loss and electrolytic life halving every 10 °C.',
    'Preventing Premature Capacitor Failure', s.svg())

# ================= 7. Vortex flow meter troubleshooting =================
slug = 'vortex-flow-meter-troubleshooting'
A, A2, L = '#65a30d', '#365314', '#f7fee7'

s = S(530, 'Vortex flow meter with bluff body, vortex street, sensor and the main fault sources marked')
s.head('Vortex Flow Meter Troubleshooting: Where Faults Start', A2)
rect(s, 30, 240, 740, 100, '#ecfeff', 'none', 0, 0)
s.ln(30, 240, 770, 240, GREY, 4); s.ln(30, 340, 770, 340, GREY, 4)
s.ar(50, 290, 170, 290, BLUE, 3); lab(s, 110, 276, 'Flow', BLUE, 'middle', 17, 'bold')
rect(s, 330, 240, 22, 100, A2, A2, 1, 0)
rect(s, 372, 222, 26, 18, A, A2, 2, 3)
for i, x in enumerate([430, 490, 550, 610, 670, 730]):
    yy = 270 if i % 2 == 0 else 310
    circ(s, x, yy, 15, 'none', A, 3)
    s.raw(f'<circle cx="{x}" cy="{yy}" r="5" fill="{A}"/>')
s.ln(150, 240, 150, 152, RED, 1.5, '5 4'); s.ln(341, 240, 400, 152, RED, 1.5, '5 4'); s.ln(700, 240, 660, 152, RED, 1.5, '5 4')
s.box(30, 72, 235, 80, ['Valve or bend under', '10D upstream: erratic'], '#fff1f2', RED, size=17)
s.box(282, 72, 235, 80, ['Wet steam, two phase:', 'erratic or high'], '#fff1f2', RED, size=17)
s.box(535, 72, 245, 80, ['Pump vibration via', 'pipe wall: false flow'], '#fff1f2', RED, size=17)
s.ar(60, 362, 330, 362, GREY, 2); s.ar(330, 362, 60, 362, GREY, 2)
lab(s, 195, 384, '10D upstream', GREY, 'middle', 17, 'bold')
s.ar(352, 362, 470, 362, GREY, 2); s.ar(470, 362, 352, 362, GREY, 2)
lab(s, 411, 384, '5D down', GREY, 'middle', 17, 'bold')
lab(s, 385, 214, 'sensor', A2, 'start', 17)
s.box(30, 410, 235, 90, ['Bluff body fouling:', 'reads low, dP rises'], L, A2, size=17)
s.box(282, 410, 235, 90, ['Re under 10,000:', 'no shedding, zero'], L, A2, size=17)
s.box(535, 410, 245, 90, ['f = St × v ÷ d', 'frequency follows', 'velocity'], '#ffffff', A2, size=17)
fig(slug, 'vortex-flow-meter-troubleshooting-fault-sources-diagram',
    'Vortex flow meter troubleshooting diagram with bluff body, vortex street and fault sources',
    'Diagram by Instrumentation Blog of a vortex meter with bluff body, sensor and vortex street, showing vibration, wet steam, short straight run, fouling and low Reynolds number faults.',
    'How Vortex Meter Faults Differ from Other Flow Meters', s.svg())

s = S(600, 'Vortex flow meter troubleshooting flowchart for false flow, zero at low flow, erratic and offset readings')
s.head('Vortex Flow Meter Troubleshooting Flowchart', A2)
s.dia(200, 130, 340, 110, ['Flow shown with', 'the line shut?'], '#fff7e6', A2, 17)
s.ar(370, 130, 420, 130); lab(s, 395, 120, 'Yes', RED, 'middle', 17, 'bold')
s.box(420, 85, 360, 90, ['Vibration or interference:', 'match RPM ÷ 60, fit flexible', 'spools, check screening'], '#fff1f2', RED, size=17)
s.ar(200, 185, 200, 225); lab(s, 216, 210, 'No', GREEN, 'start', 17, 'bold')
s.dia(200, 280, 340, 110, ['Zero at', 'low flow?'], '#fff7e6', A2, 17)
s.ar(370, 280, 420, 280); lab(s, 395, 270, 'Yes', RED, 'middle', 17, 'bold')
s.box(420, 235, 360, 90, ['Check Re above 10,000,', 'turndown 10:1 to 20:1', 'and the low flow cutoff'], L, A2, size=17, bold_first=False)
s.ar(200, 335, 200, 375); lab(s, 216, 360, 'No', GREEN, 'start', 17, 'bold')
s.dia(200, 430, 340, 110, ['Erratic at', 'steady flow?'], '#fff7e6', A2, 17)
s.ar(370, 430, 420, 430); lab(s, 395, 420, 'Yes', RED, 'middle', 17, 'bold')
s.box(420, 385, 360, 90, ['Throttling valve upstream,', 'straight run under 10D,', 'wet steam: fit separator'], L, A2, size=17, bold_first=False)
s.ar(200, 485, 200, 505); lab(s, 216, 500, 'No', GREEN, 'start', 17, 'bold')
s.box(30, 507, 340, 80, ['Steady offset? High: check', 'K factor; low: check fouling'], '#ffffff', A2, size=17, bold_first=False)
s.box(420, 507, 360, 80, ['Steam: drain before admitting', 'steam, keep velocity under', '60 m/s at maximum load'], '#fffbeb', AMBER, size=17, bold_first=False)
fig(slug, 'vortex-flow-meter-troubleshooting-decision-flowchart',
    'Vortex meter fault finding flowchart for false flow, zero at low flow and erratic readings',
    'Diagram by Instrumentation Blog of vortex meter fault finding: shut the line to expose vibration, check Reynolds number and cutoff at low flow, then valves, straight run and wet steam.',
    '6 Common Vortex Flow Meter Faults: Causes and Fixes', s.svg())

s = S(540, 'Comparison of vortex, turbine and magnetic flow meter sensitivity to common faults')
s.head('Vortex vs Turbine vs Magnetic Flow Meter Faults', A2)
cols = ['Vortex', 'Turbine', 'Magnetic']
rect(s, 20, 58, 760, 50, A2, A2, 1, 0)
lab(s, 125, 90, 'Fault', '#ffffff', 'middle', 18, 'bold')
for j, c in enumerate(cols):
    lab(s, 230 + 180 * j + 90, 90, c, '#ffffff', 'middle', 18, 'bold')
CC = {'High': RED, 'Medium': AMBER, 'Low': GREEN, 'None': '#0f766e'}
rows = [('Low flow', ['High', 'Medium', 'Low']), ('False flow', ['High', 'Low', 'Medium']), ('Two phase', ['High', 'High', 'Low']),
        ('Vibration', ['High', 'Low', 'None']), ('Fouling', ['Reads low', 'Reads low', 'Zero shift'])]
for i, (n, vals) in enumerate(rows):
    y = 108 + i * 56
    rect(s, 20, y, 760, 56, L if i % 2 == 0 else '#ffffff', '#d1d5db', 1, 0)
    lab(s, 125, y + 34, n, A2, 'middle', 18, 'bold')
    for j, v in enumerate(vals):
        x = 230 + 180 * j
        if v in CC: chip(s, x + 30, y + 12, 120, 32, v, CC[v])
        else: lab(s, x + 90, y + 34, v, INK, 'middle', 17)
lab(s, 400, 412, 'Chips show how sensitive each meter is to the fault', GREY, 'middle', 17)
s.box(20, 432, 760, 84, ['Vortex rule of thumb: Re above 10,000, turndown 10:1 to 20:1,', 'straight run 10D upstream and 5D downstream'], A, A2, '#ffffff', size=17, bold_first=False)
fig(slug, 'vortex-flow-meter-troubleshooting-vs-turbine-magnetic-chart',
    'Vortex vs turbine vs magnetic flow meter fault comparison chart for low flow and vibration',
    'Diagram by Instrumentation Blog comparing how vortex, turbine and magnetic meters react to low flow, false flow, two phase fluid, vibration and fouling.',
    'Vortex vs Turbine vs Magnetic: Which Fault Is Which?', s.svg())

# ================= 8. Factory acceptance test =================
slug = 'factory-acceptance-test-dcs-fat-sat'
A, A2, L = '#ca8a04', '#713f12', '#fefce8'

s = S(540, 'Factory acceptance test, site acceptance test and site integration test timeline for a DCS')
s.head('Factory Acceptance Test vs SAT vs SIT Timeline', A2)
rect(s, 20, 70, 220, 40, A2, A2, 1, 8); lab(s, 130, 97, 'Supplier factory', '#ffffff', 'middle', 18, 'bold')
rect(s, 290, 70, 490, 40, '#0f766e', '#0f766e', 1, 8); lab(s, 535, 97, 'Plant site', '#ffffff', 'middle', 18, 'bold')
s.box(20, 124, 220, 170, ['FAT', 'hardware, software', 'and logic against', 'the specification,', 'simulated I/O'], L, A2, size=17)
s.box(290, 124, 220, 170, ['SAT', 'installation, power,', 'field wiring and', 'communication'], '#f0fdfa', '#0f766e', size=17)
s.box(560, 124, 220, 170, ['SIT', 'integration with', 'third party systems', 'and packages'], '#f0fdfa', '#0f766e', size=17)
s.ar(240, 209, 288, 209, A2, 3); lab(s, 264, 196, 'ship', A2, 'middle', 17)
s.ar(510, 209, 558, 209, A2, 3)
s.ar(400, 294, 400, 338, A2, 2.5)
s.box(290, 340, 220, 60, ['Loop checks', 'cold and hot'], '#ffffff', '#0f766e', size=17)
s.ar(510, 370, 558, 370, A2, 2.5)
s.box(560, 340, 220, 60, ['Commissioning'], '#ffffff', '#0f766e', size=18)
s.box(20, 320, 220, 100, ['Owner witnessed,', 'often with a', 'third party'], '#ffffff', A2, size=17, bold_first=False)
lab(s, 400, 470, 'Faults found at site cost more: crews, cranes and schedules wait', A2, 'middle', 17)
lab(s, 400, 505, 'IEC 62381 defines FAT, SAT and SIT for process automation', A2, 'middle', 17, 'bold')
fig(slug, 'factory-acceptance-test-fat-sat-sit-timeline-diagram',
    'Factory acceptance test vs SAT vs SIT timeline from supplier factory to plant site',
    'Diagram by Instrumentation Blog of the DCS test path: FAT at the supplier factory, then SAT and SIT at the plant site, loop checks and commissioning, as defined in IEC 62381.',
    'FAT vs SAT vs SIT', s.svg())

s = S(600, 'Eight step factory acceptance test flowchart with punch list categories and certificate sign off')
s.head('Factory Acceptance Test Steps and Punch List Flow', A2)
st = ['1. Document review and procedure', '2. Visual: cabinets, wiring, labels', '3. Power up and redundant supplies', '4. Inject and read every I/O point',
      '5. Simulate interlocks and PID loops', '6. Verify graphics and alarms', '7. Fail controllers, networks, power', '8. Punch list review']
for i, t in enumerate(st):
    y = 58 + i * 58
    s.box(30, y, 360, 44, [t], L if i < 7 else A, A2, INK if i < 7 else '#ffffff', size=17, bold_first=(i == 7))
    if i < 7: s.ar(210, y + 44, 210, y + 57, A2, 2)
s.box(450, 58, 330, 58, ['Category A', 'must fix before shipment'], '#fef2f2', RED, size=17)
s.box(450, 126, 330, 58, ['Category B', 'fix before or during SAT'], '#fffbeb', AMBER, size=17)
s.box(450, 194, 330, 58, ['Category C', 'minor, fix when convenient'], '#ecfdf5', GREEN, size=17)
s.ar(390, 486, 463, 486)
s.dia(615, 486, 300, 90, ['Category A', 'items open?'], '#fff7e6', A2, 17)
s.ar(615, 441, 615, 402); lab(s, 630, 428, 'Yes', RED, 'start', 17, 'bold')
s.box(470, 350, 290, 50, ['Fix and retest each item'], '#fef2f2', RED, size=17)
s.pl([(470, 375), (420, 375), (420, 470), (392, 470)], RED, 2)
s.ar(615, 531, 615, 548); lab(s, 630, 546, 'No', GREEN, 'start', 17, 'bold')
s.box(470, 550, 290, 42, ['Sign FAT certificate, ship'], '#ecfdf5', GREEN, size=17)
lab(s, 615, 290, 'Every item: owner, due date', A2, 'middle', 17)
lab(s, 615, 314, 'and a retest record', A2, 'middle', 17)
fig(slug, 'factory-acceptance-test-8-steps-punch-list-flowchart',
    'Factory acceptance test flowchart with 8 steps, punch list categories A, B, C and sign off',
    'Diagram by Instrumentation Blog of the eight FAT steps from document review to redundancy tests, with category A punch items fixed and retested before the certificate is signed.',
    '8 Proven Factory Acceptance Test Steps', s.svg())

s = S(520, 'Factory acceptance test duration estimate with 1200 I/O, 150 loops and fixed tests giving 150 hours')
s.head('Factory Acceptance Test Duration Estimate', A2)
lab(s, 400, 80, '1200 I/O, 150 loops and fixed tests: 150 hours', A2, 'middle', 18, 'bold')
x = 40
for h, c, t, d in [(60, A, '60 h I/O', ['1200 I/O × 3 min']), (50, '#a16207', '50 h loops', ['150 loops × 20 min']), (40, A2, '40 h fixed', ['Graphics, alarms,', 'redundancy'])]:
    w = h * 4.8
    rect(s, x, 100, w, 60, c, '#ffffff', 2, 0)
    lab(s, x + w / 2, 137, t, '#ffffff', 'middle', 18, 'bold')
    for k, dd in enumerate(d): lab(s, x + w / 2, 190 + k * 24, dd, INK, 'middle', 17)
    x += w
card(s, 20, 246, 470, ['I/O × min ÷ 60 + loops × min ÷ 60', '+ fixed tests = 60 + 50 + 40', '*150 h ÷ 8 h per day ≈ 19 days'], A2, L, 17, 32, 'Hours formula')
s.box(510, 246, 270, 140, ['About 19', 'working days', 'at 8 hours per day'], A, A2, '#ffffff', size=20)
s.box(20, 412, 760, 84, ['Add about 20 % for punch fixes and retests;', 'parallel test teams shorten the calendar time'], L, A2, size=17, bold_first=False)
fig(slug, 'factory-acceptance-test-duration-estimate-infographic',
    'Factory acceptance test duration example of 150 hours, about 19 working days',
    'Diagram by Instrumentation Blog of the FAT duration estimate: 1200 I/O at 3 minutes, 150 loops at 20 minutes and 40 hours of fixed tests give 150 hours, about 19 days.',
    'Duration Estimate', s.svg())

# ================= 9. HVDC transmission =================
slug = 'hvdc-transmission-lcc-vsc'
A, A2, L = '#4f46e5', '#312e81', '#eef2ff'

s = S(590, 'HVDC transmission bipole link with rectifier and inverter stations and the parts of a converter station')
s.head('HVDC Transmission Bipole Link and Converter Station', A2)
s.box(20, 160, 90, 80, ['AC', 'grid A'], '#ffffff', A2, size=17)
s.box(690, 160, 90, 80, ['AC', 'grid B'], '#ffffff', A2, size=17)
rect(s, 135, 72, 160, 216, 'none', A2, 2, 10, '6 4'); lab(s, 215, 96, 'Rectifier', A2, 'middle', 18, 'bold')
rect(s, 505, 72, 160, 216, 'none', A2, 2, 10, '6 4'); lab(s, 585, 96, 'Inverter', A2, 'middle', 18, 'bold')
for x in (160, 530):
    s.box(x, 132, 110, 56, ['Pole 1', 'valves'], L, A2, size=17)
    s.box(x, 212, 110, 56, ['Pole 2', 'valves'], L, A2, size=17)
s.ln(110, 200, 145, 200, INK, 3); s.ln(145, 160, 145, 240, INK, 3); s.ln(145, 160, 160, 160, INK, 3); s.ln(145, 240, 160, 240, INK, 3)
s.ln(690, 200, 655, 200, INK, 3); s.ln(655, 160, 655, 240, INK, 3); s.ln(655, 160, 640, 160, INK, 3); s.ln(655, 240, 640, 240, INK, 3)
s.ln(270, 160, 530, 160, RED, 5); s.ln(270, 240, 530, 240, BLUE, 5)
lab(s, 400, 148, '+800 kV pole', RED, 'middle', 17, 'bold')
lab(s, 400, 264, 'negative 800 kV pole', BLUE, 'middle', 17, 'bold')
s.ln(270, 200, 530, 200, GREY, 2, '7 5')
lab(s, 400, 194, 'return', GREY, 'middle', 17)
lab(s, 400, 318, 'Raigarh to Pugalur: 6000 MW over 1830 km', A2, 'middle', 17)
lab(s, 400, 352, 'Inside one converter station', A2, 'middle', 19, 'bold')
parts = [['AC', 'switchyard', 'and filters'], ['Converter', 'transformer', '30° shift'], ['Valve hall', 'thyristor or', 'IGBT valves'], ['Smoothing', 'reactor', 'cuts ripple'], ['DC yard', 'DC filters', 'and line']]
for i, p in enumerate(parts):
    x = 20 + i * 155
    s.box(x, 370, 136, 100, p, L if i != 2 else A, A2, INK if i != 2 else '#ffffff', size=17)
    if i < 4: s.ar(x + 136, 420, x + 155, 420, A2, 2.5)
lab(s, 400, 515, 'Each pole can run alone at about half power if the other trips', A2, 'middle', 17)
lab(s, 400, 545, 'The DC line carries no reactive power and has no frequency', A2, 'middle', 17)
fig(slug, 'hvdc-transmission-bipole-converter-station-diagram',
    'HVDC transmission bipole diagram with rectifier, inverter, poles and converter station parts',
    'Diagram by Instrumentation Blog of a bipole HVDC link between two AC grids and the five parts of a converter station: switchyard, transformer, valve hall, smoothing reactor and DC yard.',
    'Inside an HVDC Converter Station', s.svg())

s = S(600, 'Flowchart for selecting LCC or VSC converters for an HVDC transmission project')
s.head('Selecting LCC or VSC for HVDC Transmission', A2)
s.dia(210, 120, 360, 110, ['Route beyond the', 'break even distance?'], '#fff7e6', A2, 17)
s.ar(390, 120, 440, 120); lab(s, 415, 110, 'No', RED, 'middle', 17, 'bold')
s.box(440, 66, 340, 108, ['Stay with AC', 'break even is about 600 to', '800 km for overhead lines,', '50 to 100 km for cable'], '#ffffff', A2, size=17)
s.ar(210, 175, 210, 215); lab(s, 226, 202, 'Yes', GREEN, 'start', 17, 'bold')
s.dia(210, 270, 360, 110, ['Weak receiving grid,', 'low short circuit ratio?'], '#fff7e6', A2, 17)
s.ar(390, 270, 440, 270); lab(s, 415, 260, 'Yes', GREEN, 'middle', 17, 'bold')
s.ar(210, 325, 210, 365); lab(s, 226, 352, 'No', RED, 'start', 17, 'bold')
s.dia(210, 420, 360, 110, ['Black start, reactive', 'support or small site?'], '#fff7e6', A2, 17)
s.ar(390, 420, 440, 420); lab(s, 415, 410, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(440, 236, 340, 210, ['VSC, IGBT valves', 'controls P and Q,', 'works with weak grids,', 'black start possible,', 'about 40 % of LCC area', 'about 1 % loss per station'], L, A, size=17)
s.ar(210, 475, 210, 500); lab(s, 226, 494, 'No', RED, 'start', 17, 'bold')
s.box(30, 502, 360, 80, ['LCC, thyristor valves', 'highest ratings, up to 6400 MW'], A2, A2, '#ffffff', size=17)
s.box(440, 470, 340, 112, ['LCC draws reactive power', 'of 50 to 60 % of rating,', 'loss 0.7 to 0.8 % per', 'station, needs strong grid'], '#ffffff', A2, size=17, bold_first=False)
fig(slug, 'hvdc-transmission-lcc-vs-vsc-selection-flowchart',
    'HVDC transmission LCC vs VSC selection flowchart by distance, grid strength and black start',
    'Diagram by Instrumentation Blog of choosing LCC or VSC: check the break even distance, then grid strength, black start, reactive support and site area, otherwise LCC for the highest ratings.',
    'Selecting LCC or VSC for a Project', s.svg())

s = S(560, 'HVDC bipole line loss worked example at 800 kV and 500 kV for 6000 MW over 1830 km')
s.head('HVDC Transmission Line Loss: 800 kV vs 500 kV', A2)
card(s, 20, 58, 390, ['I = P ÷ (2 × Vd) = 6000 ÷ 1.6', '= 3750 A per pole', 'R = 0.006 × 1830 = 10.98 Ω', 'Ploss = 2 × 3750² × 10.98', '*= 308.8 MW, 5.15 %'], A2, L, 17, 32, 'Bipole, 6000 MW, 1830 km')
lab(s, 610, 76, 'Line loss at the same 6000 MW', A2, 'middle', 18, 'bold')
base = 300; sc = 170 / 790.6
for i, (v, mw, pc, I) in enumerate([(800, 308.8, '5.15 %', '3750 A'), (500, 790.6, '13.2 %', '6000 A')]):
    x = 470 + i * 160; h = mw * sc
    rect(s, x, base - h, 100, h, A if i == 0 else RED, A2, 1.5, 4)
    lab(s, x + 50, base - h - 10, f'{mw} MW', A2, 'middle', 17, 'bold')
    lab(s, x + 50, base - 16, pc, '#ffffff', 'middle', 17, 'bold')
    lab(s, x + 50, base + 24, f'Vd {v} kV, {I}', INK, 'middle', 17)
s.ln(445, base, 790, base, GREY, 2)
s.box(20, 340, 240, 110, ['Loss grows with I²', '1.6 × the voltage', 'cuts loss 2.56 ×'], L, A2, size=17)
s.box(280, 340, 240, 110, ['Station losses', 'LCC 0.7 to 0.8 %', 'VSC about 1 %'], L, A2, size=17)
s.box(540, 340, 240, 110, ['Break even', '600 to 800 km line', '50 to 100 km cable'], L, A2, size=17)
s.box(20, 470, 760, 70, ['Converter losses of each station come on top of the line loss'], A, A2, '#ffffff', size=18, bold_first=False)
fig(slug, 'hvdc-transmission-line-loss-800-vs-500-kv-infographic',
    'HVDC line loss example with 308.8 MW at 800 kV against 790.6 MW at 500 kV',
    'Diagram by Instrumentation Blog of the bipole loss example: 6000 MW over 1830 km loses 308.8 MW at 800 kV but 790.6 MW at 500 kV, since loss grows with current squared.',
    'DC Line Loss Formula', s.svg())

main()
