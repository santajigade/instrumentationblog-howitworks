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

def arc(s, d, c=INK, w=2): s.raw(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}"/>')

def earth(s, x, y, c=INK):
    s.ln(x - 16, y, x + 16, y, c, 2.5); s.ln(x - 10, y + 6, x + 10, y + 6, c, 2.5); s.ln(x - 4, y + 12, x + 4, y + 12, c, 2.5)
def dar(s, x1, y1, x2, y2, c=INK, w=2):
    s.raw(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" marker-start="url(#ah)" marker-end="url(#ah)"/>')

# ================= 1. SRS =================
slug = 'safety-requirements-specification-iec-61511'
A, A2, L = '#b45309', '#7c2d12', '#fff7ed'

s = S(500, 'Safety requirements specification split into functional and integrity requirements for each SIF')
s.head('SRS Requirements: Functional and Integrity', A2)
s.box(250, 54, 300, 62, ['Safety requirements', 'specification (SRS)'], L, A2, size=18)
s.ln(400, 116, 400, 136, A2); s.ln(210, 136, 590, 136, A2)
s.ar(210, 136, 210, 158, A2); s.ar(590, 136, 590, 158, A2)
s.box(40, 160, 340, 50, ['Functional requirements'], A2, A2, '#ffffff', 18)
s.box(420, 160, 340, 50, ['Integrity requirements'], A, A, '#ffffff', 18)
fun = ['Trigger: process condition', 'Trip point and measurement', 'Safe state and final elements', 'Response time and sequence']
integ = ['Target SIL or risk reduction', 'Proof test interval', 'Allowed spurious trip rate', 'Architecture and diagnostics']
for i, (a, b) in enumerate(zip(fun, integ)):
    y = 226 + i * 58
    s.box(40, y, 340, 48, [a], L, A2, size=17, bold_first=False)
    s.box(420, y, 340, 48, [b], '#ffffff', A, size=17, bold_first=False)
lab(s, 400, 482, 'Every SIF needs both columns filled', A2, 'middle', 18, 'bold')
fig(slug, 'safety-requirements-specification-sif-requirements-diagram',
    'Safety requirements specification diagram of functional and integrity requirements for a SIF',
    'Diagram by Instrumentation Blog of the two requirement groups an SRS sets for every safety instrumented function: what it must do and how reliably it must do it.',
    'Two Kinds of Requirements', s.svg())

s = S(540, 'SRS position in the IEC 61511 safety lifecycle from HAZOP to validation')
s.head('Where the SRS Fits in the IEC 61511 Lifecycle', A2)
steps = [('HAZOP', 'Hazards and causes identified'), ('SIL assessment', 'LOPA or risk graph sets targets'),
         ('Safety requirements specification', 'Functional and integrity requirements'),
         ('Design', 'Hardware, software and voting'), ('Validation', 'Tests prove the SRS is met')]
for i, (a, b) in enumerate(steps):
    y = 60 + i * 94
    hl = i == 2
    s.box(180, y, 400, 64, [a, b], A if hl else L, A2, '#ffffff' if hl else A2, size=17)
    if i < 4: s.ar(380, y + 64, 380, y + 92, A2)
s.box(600, 236, 185, 76, ['Approved', 'before detailed', 'design'], '#ffffff', A, size=17, bold_first=False)
s.ln(580, 248, 598, 248, A, 2, '4,3')
s.box(15, 236, 150, 76, ['Process SRS', 'plus design', 'SRS'], '#ffffff', A, size=17, bold_first=False)
s.ln(165, 248, 178, 248, A, 2, '4,3')
fig(slug, 'safety-requirements-specification-lifecycle-flowchart',
    'Flowchart of where the SRS fits between HAZOP, SIL assessment, design and validation',
    'Diagram by Instrumentation Blog of the IEC 61511 lifecycle order, with the SRS written after HAZOP and SIL assessment and approved before detailed design starts.',
    'Where the SRS Fits', s.svg())

s = S(470, 'SIF response time 7.5 s checked against 50 percent of a 20 s process safety time')
s.head('SIF Response Time vs Process Safety Time', A2)
s.box(100, 52, 600, 50, ['Total = sensor + logic solver + valve stroke'], L, A2, size=18)
X = lambda t: 60 + t * 34
lab(s, 60, 160, 'Sensor 1 s + logic 0.5 s', A2, 'start', 17, 'bold')
rect(s, X(0), 172, 34, 48, '#7c2d12', '#7c2d12', 1)
rect(s, X(1), 172, 17, 48, '#ea580c', '#ea580c', 1)
rect(s, X(1.5), 172, 204, 48, A, A, 1)
lab(s, X(1.5) + 102, 202, 'Valve 6 s', '#ffffff', 'middle', 17, 'bold')
lab(s, 330, 202, 'Total 7.5 s', A2, 'start', 18, 'bold')
rect(s, X(0), 270, 680, 46, '#ffffff', A2, 2)
rect(s, X(0), 270, 340, 46, '#dcfce7', GREEN, 2)
lab(s, 230, 299, 'Allowed 50% = 10 s', GREEN, 'middle', 17, 'bold')
lab(s, 570, 299, 'Process safety time 20 s', A2, 'middle', 17, 'bold')
s.ln(X(10), 228, X(10), 330, GREEN, 2, '6,4')
dar(s, X(7.5), 245, X(10), 245, GREEN)
lab(s, X(10) + 10, 251, 'Margin 2.5 s', GREEN, 'start', 17, 'bold')
s.ln(60, 330, 740, 330, INK, 2)
for t in (0, 5, 10, 15, 20):
    s.ln(X(t), 330, X(t), 338, INK, 2); lab(s, X(t), 358, f'{t} s', INK, 'middle', 17)
s.box(140, 384, 520, 58, ['Pass: 7.5 s is within 10 s, margin 2.5 s'], '#ecfdf5', GREEN, GREEN, 18)
fig(slug, 'safety-requirements-specification-response-time-infographic',
    'SRS response time check: 7.5 s against a 20 s process safety time',
    'Diagram by Instrumentation Blog of the article example: sensor 1 s, logic 0.5 s and valve 6 s give 7.5 s, inside half of the 20 s process safety time.',
    'Process Safety Time Check', s.svg())

# ================= 2. TN TT IT =================
slug = 'tn-tt-it-earthing-systems'
A, A2, L = '#15803d', '#14532d', '#f0fdf4'

s = S(490, 'TN S, TT and IT earthing system wiring from source to load enclosure')
s.head('TN, TT and IT Earthing System Wiring', A2)
for k, nm in enumerate(['TN S', 'TT', 'IT']):
    x0 = 15 + k * 260
    rect(s, x0, 54, 250, 420, L if k != 1 else '#ffffff', A2, 2, 12)
    lab(s, x0 + 125, 84, nm, A2, 'middle', 22, 'bold')
    s.box(x0 + 10, 104, 76, 66, ['Source'], '#ffffff', A2, size=17)
    s.box(x0 + 150, 104, 90, 76, ['Load'], '#ffffff', A2, size=17)
    s.ln(x0 + 86, 128, x0 + 150, 128, RED, 2.5); lab(s, x0 + 118, 120, 'L', RED, 'middle', 17, 'bold')
    s.ln(x0 + 86, 158, x0 + 150, 158, BLUE, 2.5); lab(s, x0 + 118, 150, 'N', BLUE, 'middle', 17, 'bold')
    if k < 2:
        s.ln(x0 + 48, 170, x0 + 48, 236, A2, 2.5); earth(s, x0 + 48, 236, A2)
    else:
        s.ln(x0 + 48, 170, x0 + 48, 184, A2, 2.5)
        s.box(x0 + 13, 184, 70, 30, ['High Z'], '#ffffff', A2, size=17, bold_first=False)
        s.ln(x0 + 48, 214, x0 + 48, 236, A2, 2.5); earth(s, x0 + 48, 236, A2)
    if k == 0:
        s.pl([(x0 + 48, 210), (x0 + 195, 210), (x0 + 195, 180)], A, 2.5, False); dot(s, x0 + 48, 210, A)
        lab(s, x0 + 150, 202, 'PE', A, 'middle', 17, 'bold')
    else:
        s.ln(x0 + 195, 180, x0 + 195, 236, A, 2.5); earth(s, x0 + 195, 236, A)
        lab(s, x0 + 195, 272, 'Own earth', A, 'middle', 17, 'bold')
txt = [['Equipment to source', 'earthed neutral', 'Low loop impedance', 'Breakers clear fast', 'Common LV supply'],
       ['Equipment on its own', 'earth electrode', 'High loop impedance', 'RCDs are essential', 'Rural and telecom'],
       ['Source isolated or', 'high impedance earth', 'First fault: no trip', 'IMD alarms the fault', 'Hospitals, mines']]
for k in range(3):
    s.box(15 + k * 260 + 10, 300, 230, 150, txt[k], '#ffffff', A2, size=17, bold_first=False)
fig(slug, 'tn-tt-it-earthing-systems-wiring-diagram',
    'TN TT IT earthing systems wiring diagram showing source earth, PE and equipment earth',
    'Diagram by Instrumentation Blog comparing TN S, TT and IT earthing: equipment earthed back to the source neutral, to its own electrode, or with an isolated source.',
    'The Three Earthing System Families', s.svg())

s = S(560, 'Flowchart decoding the IEC 60364 earthing letter code into TN S, TN C, TN C S, TT and IT')
s.head('Decoding the IEC 60364 Earthing Letter Code', A2)
s.dia(400, 96, 340, 76, ['First letter: source', 'directly earthed?'], L, A2, 17)
s.ar(570, 96, 598, 96, A2); lab(s, 584, 84, 'No', RED, 'middle', 17, 'bold')
s.box(600, 66, 190, 60, ['IT system', 'I: isolated'], '#ffffff', RED, size=17)
s.ar(400, 134, 400, 196, A2); lab(s, 412, 170, 'Yes: T', GREEN, 'start', 17, 'bold')
s.dia(400, 240, 360, 84, ['Second letter: equipment', 'to source neutral?'], L, A2, 17)
s.ar(580, 240, 618, 240, A2); lab(s, 599, 228, 'No', RED, 'middle', 17, 'bold')
s.box(620, 210, 170, 60, ['TT system', 'Own electrode'], '#ffffff', A, size=17)
s.ar(400, 282, 400, 336, A2); lab(s, 412, 314, 'Yes: N', GREEN, 'start', 17, 'bold')
s.dia(400, 380, 380, 84, ['N and PE conductors', 'separate or combined?'], L, A2, 17)
s.ar(400, 422, 400, 466, A2); lab(s, 410, 450, 'Combined', A2, 'start', 17)
s.pl([(210, 380), (140, 380), (140, 466)], A2); lab(s, 150, 440, 'Separate', A2, 'start', 17)
s.pl([(590, 380), (660, 380), (660, 466)], A2); lab(s, 670, 440, 'Split later', A2, 'start', 17)
s.box(20, 468, 240, 72, ['TN S', 'N and PE separate'], '#ffffff', A, size=17)
s.box(280, 468, 240, 72, ['TN C', 'One PEN conductor'], '#ffffff', A, size=17)
s.box(540, 468, 240, 72, ['TN C S', 'PEN, then split'], '#ffffff', A, size=17)
fig(slug, 'tn-tt-it-earthing-systems-letter-code-flowchart',
    'Flowchart to decode earthing system letters T, I, N, S and C into each system type',
    'Diagram by Instrumentation Blog of the IEC 60364 letter code read step by step: source earthing first, equipment earthing second, then how neutral and PE are run.',
    'IEC Letter Code', s.svg())

s = S(480, 'TN, TT and IT earthing systems comparison of source earthing, fault result, protection and use')
s.head('TN vs TT vs IT Earthing Comparison', A2)
table(s, 25, 64, [(180, 'Feature'), (190, 'TN'), (190, 'TT'), (190, 'IT')],
      [('Source earth', 'Neutral earthed', 'Neutral earthed', 'Isolated or high Z'),
       ('Fault result', 'Breaker trips fast', 'RCD trips', 'No trip, runs on'),
       ('Protection', 'Breakers', 'RCDs', 'IMD alarm'),
       ('Typical use', 'General LV', 'Rural, telecom', 'Hospitals, mines')], A, A2, L, 52, 17)
s.box(40, 360, 720, 90, ['IT trades instant disconnection for continuity', 'A second fault before repair is the real hazard'], A, A2, '#ffffff', 17)
fig(slug, 'tn-tt-it-earthing-systems-comparison-infographic',
    'Comparison chart of TN, TT and IT earthing: fault clearing, RCD, IMD and uses',
    'Diagram by Instrumentation Blog comparing the three earthing families on source earthing, what happens on a first earth fault, the protective device and where each is used.',
    'Comparison Table', s.svg())

# ================= 3. ISA-88 =================
slug = 'isa-88-batch-control'
A, A2, L = '#7c3aed', '#4c1d95', '#f5f3ff'

s = S(530, 'ISA 88 physical model equipment hierarchy from enterprise down to control module')
s.head('ISA 88 Physical Model: Equipment Hierarchy', A2)
lv = [('Enterprise', 'The whole company, many sites'), ('Site and area', 'Location split into functional areas'),
      ('Process cell', 'Units that run one or more batches'), ('Unit', 'Reactor, filter or vessel'),
      ('Equipment module', 'Control modules for one function'), ('Control module', 'A single valve, pump or sensor')]
for i, (a, b) in enumerate(lv):
    y = 56 + i * 76
    s.box(190, y, 440, 58, [a, b], L if i >= 2 else '#ffffff', A2 if i >= 2 else GREY, size=17)
    if i < 5: s.ar(410, y + 58, 410, y + 74, A2)
s.pl([(178, 56), (166, 56), (166, 190), (178, 190)], GREY, 2, False)
lab(s, 80, 116, 'Business', GREY, 'middle', 17, 'bold'); lab(s, 80, 140, 'layers', GREY, 'middle', 17, 'bold')
s.pl([(178, 208), (166, 208), (166, 494), (178, 494)], A, 2, False)
lab(s, 80, 340, 'Batch', A, 'middle', 17, 'bold'); lab(s, 80, 364, 'automation', A, 'middle', 17, 'bold')
s.box(650, 280, 140, 96, ['Lower', 'levels form', 'the level', 'above'], '#ffffff', A, size=17, bold_first=False)
fig(slug, 'isa-88-physical-model-hierarchy-diagram',
    'ISA-88 physical model diagram from enterprise, site and process cell to control module',
    'Diagram by Instrumentation Blog of the S88 equipment hierarchy, with the business layers on top and the four levels the batch automation works on below.',
    'The Physical Model: Equipment Hierarchy', s.svg())

s = S(450, 'S88 recipe model and procedural model flow from general recipe to equipment module')
s.head('S88 Recipe to Phase to Equipment Flow', A2)
lab(s, 20, 66, 'Recipe model', A, 'start', 18, 'bold')
rc = [('General', 'recipe', 'Enterprise wide'), ('Site', 'recipe', 'Site units'), ('Master', 'recipe', 'Process cell'), ('Control', 'recipe', 'One batch')]
for i, r in enumerate(rc):
    x = 20 + i * 195
    s.box(x, 78, 175, 80, [r[0] + ' ' + r[1], r[2]], L, A2, size=17)
    if i < 3: s.ar(x + 175, 118, x + 193, 118, A2)
s.ar(692, 158, 692, 210, A2); lab(s, 704, 190, 'Executes', A2, 'start', 17)
lab(s, 20, 200, 'Procedural model', A, 'start', 18, 'bold')
pc = [('Procedure', 'Whole batch'), ('Unit procedure', 'Steps in one unit'), ('Operation', 'e.g. heating'), ('Phase', 'e.g. open valve')]
for i, r in enumerate(pc):
    x = 605 - i * 195
    s.box(x, 212, 175, 80, list(r), '#ffffff', A, size=17)
    if i < 3: s.ar(x, 252, x - 18, 252, A2)
s.ar(107, 292, 107, 350, A2); lab(s, 120, 326, 'Passes parameters', A2, 'start', 17)
s.box(20, 352, 360, 74, ['Equipment module', 'Runs the PLC or DCS logic'], A, A2, '#ffffff', 17)
s.ar(380, 389, 418, 389, A2)
s.box(420, 352, 360, 74, ['Control modules', 'Single valve, pump or sensor'], L, A2, size=17)
fig(slug, 'isa-88-recipe-procedural-model-flowchart',
    'S88 batch control flowchart from general recipe to control recipe, phase and equipment module',
    'Diagram by Instrumentation Blog of the four recipe types leading to the control recipe, which runs the procedure down to a phase bound to an equipment module.',
    'The Procedural Model and Recipe Model', s.svg())

s = S(580, 'Three unit batch train example with reactor, filter and recovery vessel mapped to S88 terms')
s.head('S88 Example: Three Unit Batch Train', A2)
rect(s, 20, 52, 760, 184, L, A, 2, 12, '8,5')
lab(s, 40, 80, 'Process cell: one product', A2, 'start', 18, 'bold')
for i, nm in enumerate(['Reactor', 'Filter', 'Recovery']):
    cx = 150 + i * 250
    rect(s, cx - 75, 96, 150, 110, '#ffffff', A2, 2.5, 16)
    lab(s, cx, 146, nm, A2, 'middle', 18, 'bold'); lab(s, cx, 172, f'Unit {i + 1}', A, 'middle', 17)
s.ar(225, 151, 323, 151, A2); lab(s, 274, 140, 'Transfer', A2, 'middle', 17)
s.ar(475, 151, 573, 151, A2)
table(s, 20, 252, [(200, 'Model element'), (560, 'Example in the train')],
      [('Process cell', 'Entire three unit train for one product'), ('Units', 'Reactor, filter and recovery vessel'),
       ('Unit procedure', 'Reactor: add materials, heat, hold'), ('Operation', 'Start pump, open inlet, hold P and T'),
       ('Phase', 'Open valve V101, one control module call'), ('Filter procedure', 'Transfer from reactor, separate solvent')], A, A2, L, 44, 17)
fig(slug, 'isa-88-batch-train-example-infographic',
    'S88 batch example of a reactor, filter and recovery train with unit procedure, operation and phase',
    'Diagram by Instrumentation Blog of the article worked example: a three unit process cell where each S88 model element maps to a real step in the batch train.',
    'Worked Example: A Three-Unit Batch Train', s.svg())

# ================= 4. PLC interrupt =================
slug = 'plc-interrupt-event-periodic-tasks'
A, A2, L = '#0369a1', '#0c4a6e', '#f0f9ff'

s = S(480, 'PLC interrupt sources and Siemens organisation blocks OB30, OB40 and OB80 pausing OB1')
s.head('PLC Interrupt Sources and Siemens OBs', A2)
src = [('Cyclic timer', '5 s down to 10 ms'), ('Hardware input', 'or counter'), ('Error detected', 'Fault or diagnostic')]
obs = [('OB30 to OB38', 'Cyclic interrupt'), ('OB40 to OB47', 'Hardware interrupt'), ('OB80 onwards', 'Error handling')]
for i in range(3):
    y = 64 + i * 108
    s.box(20, y, 220, 80, list(src[i]), '#ffffff', GREY, size=17)
    s.ar(240, y + 40, 288, y + 40, A2)
    s.box(290, y, 220, 80, list(obs[i]), L, A2, size=17)
    s.ar(510, y + 40, 558, y + 40, RED)
s.box(560, 64, 220, 296, ['OB1', 'Main cyclic program', 'Lowest priority', 'Paused by any', 'interrupt OB'], A, A2, '#ffffff', 18)
s.box(20, 392, 760, 60, ['A higher priority interrupt always pauses a lower one'], '#fff7ed', '#c2410c', '#9a3412', 18)
fig(slug, 'plc-interrupt-organisation-blocks-diagram',
    'Siemens PLC interrupt OBs: cyclic OB30 to OB38, hardware OB40 to OB47, error OB80 and OB1',
    'Diagram by Instrumentation Blog of the S7 interrupt sources and their organisation blocks, each able to pause OB1, the main cycle with the lowest priority.',
    'Siemens Organisation Blocks', s.svg())

s = S(500, 'PLC interrupt sequence: trigger, suspend, execute, update, resume, with a 10 ms task in a 50 ms scan')
s.head('How a PLC Interrupt Runs', A2)
st = [('1. Trigger', 'Timer expires or input changes'), ('2. Suspend', 'Lower priority task pauses'),
      ('3. Execute', 'Interrupt logic runs to the end'), ('4. Update', 'Immediate I/O or tags written'),
      ('5. Resume', 'Paused task continues')]
for i, (a, b) in enumerate(st):
    y = 60 + i * 86
    s.box(40, y, 350, 62, [a, b], L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 4: s.ar(215, y + 62, 215, y + 84, A2)
s.pl([(40, 435), (22, 435), (22, 91), (38, 91)], A2, 2, True, '6,4')
rect(s, 420, 60, 365, 408, '#ffffff', A, 2, 12)
lab(s, 602, 92, 'Example from the article', A2, 'middle', 18, 'bold')
lab(s, 600, 138, 'Main scan 50 ms', A2, 'middle', 17, 'bold')
rect(s, 450, 150, 300, 40, A, A, 1)
for k in range(5): rect(s, 450 + 60 * k, 150, 12, 40, RED, RED, 1)
for k in range(6):
    s.ln(450 + 60 * k, 190, 450 + 60 * k, 200, INK, 2)
lab(s, 450, 222, '0', INK, 'middle', 17); lab(s, 750, 222, '50 ms', INK, 'middle', 17)
rect(s, 450, 244, 16, 16, RED, RED, 1); lab(s, 476, 258, 'Periodic task every 10 ms', INK, 'start', 17)
lab(s, 602, 306, 'Runs 5 times per main scan', A2, 'middle', 17, 'bold')
lab(s, 602, 340, 'Each run stretches the scan', INK, 'middle', 17)
lab(s, 602, 390, 'Too long: the watchdog', RED, 'middle', 17, 'bold')
lab(s, 602, 414, 'may fault the CPU', RED, 'middle', 17, 'bold')
fig(slug, 'plc-interrupt-execution-flowchart',
    'PLC interrupt flowchart of trigger, suspend, execute, update and resume steps',
    'Diagram by Instrumentation Blog of the five steps of a PLC interrupt, beside the article example of a 10 ms periodic task running five times in a 50 ms scan.',
    'How a PLC Interrupt Runs', s.svg())

s = S(510, 'PLC periodic task CPU load 30 percent stretching a 40 ms continuous scan to 57.1 ms')
s.head('PLC Interrupt CPU Load and Stretched Scan', A2)
s.box(50, 52, 700, 78, ['Periodic load = Σ (execution ÷ period) × 100', 'Stretched scan = continuous scan ÷ (1 minus load)'], L, A2, size=18, bold_first=False)
lab(s, 40, 162, 'CPU time share', A2, 'start', 18, 'bold')
rect(s, 40, 174, 144, 50, RED, RED, 1); lab(s, 112, 205, 'Task A 20%', '#ffffff', 'middle', 17, 'bold')
rect(s, 184, 174, 72, 50, '#ea580c', '#ea580c', 1); lab(s, 220, 205, 'B 10%', '#ffffff', 'middle', 17, 'bold')
rect(s, 256, 174, 504, 50, A, A, 1); lab(s, 508, 205, 'Continuous logic 70%', '#ffffff', 'middle', 17, 'bold')
lab(s, 40, 252, 'Task A: 2 ms every 10 ms', INK, 'start', 17)
lab(s, 420, 252, 'Task B: 5 ms every 50 ms', INK, 'start', 17)
lab(s, 40, 298, 'Scan time', A2, 'start', 18, 'bold')
lab(s, 40, 337, 'Without tasks', INK, 'start', 17)
rect(s, 200, 312, 400, 40, '#bae6fd', A2, 1.5); lab(s, 400, 338, '40 ms', A2, 'middle', 17, 'bold')
lab(s, 40, 389, 'With tasks', INK, 'start', 17)
rect(s, 200, 364, 571, 40, A, A2, 1.5); lab(s, 486, 390, '57.1 ms', '#ffffff', 'middle', 17, 'bold')
s.box(80, 424, 640, 64, ['Stretched scan = 40 ÷ 0.7 ≈ 57.1 ms', 'Keep total interrupt load well below 50 percent'], '#ecfdf5', GREEN, GREEN, 17)
fig(slug, 'plc-interrupt-cpu-load-infographic',
    'PLC interrupt CPU load example: 30 percent load stretches a 40 ms scan to 57.1 ms',
    'Diagram by Instrumentation Blog of the article load example, where two periodic tasks take 30 percent of the CPU and the continuous scan grows from 40 ms to 57.1 ms.',
    'CPU Load Formula', s.svg())

# ================= 5. CLPM =================
slug = 'control-loop-performance-monitoring-clpm'
A, A2, L = '#be123c', '#881337', '#fff1f2'

s = S(480, 'Control loop performance monitoring setup: PID loop, historian with SP, PV, OP and mode, CLPM tool')
s.head('How CLPM Reads a PID Loop', A2)
s.box(40, 80, 180, 64, ['PID controller'], L, A2, size=17)
s.ar(10, 100, 38, 100, A2); lab(s, 22, 92, 'SP', A2, 'middle', 17, 'bold')
s.ar(220, 112, 308, 112, A2); lab(s, 264, 104, 'OP', A2, 'middle', 17, 'bold')
s.box(310, 80, 180, 64, ['Control valve'], '#ffffff', A2, size=17)
s.ar(490, 112, 578, 112, A2)
s.box(580, 80, 180, 64, ['Process'], '#ffffff', A2, size=17)
s.ar(670, 144, 670, 186, A2)
s.box(580, 188, 180, 56, ['Transmitter'], '#ffffff', A2, size=17)
s.pl([(580, 216), (100, 216), (100, 146)], A2); lab(s, 340, 208, 'PV', A2, 'middle', 17, 'bold')
s.ar(180, 144, 180, 288, A, 2, '6,4'); lab(s, 192, 262, 'SP, PV, OP, mode', A, 'start', 17)
s.box(40, 290, 320, 70, ['Plant historian', 'Fast sampling data'], '#ffffff', A, size=17)
s.ar(360, 325, 428, 325, A2)
s.box(430, 290, 340, 70, ['CLPM tool', 'KPIs per loop per day'], A, A2, '#ffffff', 17)
s.ar(600, 360, 600, 388, A2)
s.box(430, 390, 340, 70, ['Ranked worst loops', 'Diagnose, fix and track'], L, A2, size=17)
s.box(40, 390, 320, 70, ['Finds loops in manual,', 'oscillating or saturated'], '#ffffff', GREY, size=17, bold_first=False)
fig(slug, 'control-loop-performance-monitoring-pid-loop-diagram',
    'Control loop performance monitoring diagram: PID loop data from historian to CLPM tool',
    'Diagram by Instrumentation Blog of how a CLPM tool takes setpoint, process value, output and mode for each PID loop from the historian and ranks the worst loops.',
    'What Is CLPM in Process Control?', s.svg())

s = S(490, 'CLPM cycle flowchart: collect, calculate, rank, diagnose, fix and track, then repeat')
s.head('The CLPM Improvement Cycle', A2)
st = [('1. Collect', 'PV, SP, OP and mode from the historian'), ('2. Calculate', 'KPIs for every loop, every day'),
      ('3. Rank', 'Sort loops by impact and score'), ('4. Diagnose', 'Tuning, valve or process cause'),
      ('5. Fix and track', 'Retune or repair, then confirm KPIs')]
for i, (a, b) in enumerate(st):
    y = 60 + i * 84
    s.box(160, y, 480, 62, [a, b], L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 4: s.ar(400, y + 62, 400, y + 82, A2)
s.pl([(640, 427), (700, 427), (700, 91), (642, 91)], A, 2.5, True, '6,4')
lab(s, 748, 250, 'Repeat', A, 'middle', 17, 'bold'); lab(s, 748, 274, 'cycle', A, 'middle', 17, 'bold')
lab(s, 80, 250, 'Worst', GREY, 'middle', 17, 'bold'); lab(s, 80, 274, 'loops', GREY, 'middle', 17, 'bold'); lab(s, 80, 298, 'first', GREY, 'middle', 17, 'bold')
fig(slug, 'control-loop-performance-monitoring-cycle-flowchart',
    'CLPM flowchart of collecting historian data, calculating loop KPIs, ranking, diagnosing and fixing',
    'Diagram by Instrumentation Blog of the five step CLPM cycle, which repeats so the gains from fixing the worst ranked loops are kept over time.',
    'How a CLPM Tool Works', s.svg())

s = S(560, 'Loop service factor 90 percent and setpoint shift of 2 units from lower standard deviation')
s.head('Service Factor and Variability Example', A2)
s.box(50, 50, 700, 50, ['Service factor = 1296 ÷ 1440 × 100 = 90.0 percent'], L, A2, size=18)
lab(s, 40, 140, 'One day, 1440 minutes', A2, 'start', 17, 'bold')
lab(s, 760, 140, 'Not in auto 144 min', '#c2410c', 'end', 17, 'bold')
rect(s, 40, 152, 648, 46, A2, A2, 1); lab(s, 364, 182, 'In auto 1296 min (90 percent)', '#ffffff', 'middle', 17, 'bold')
rect(s, 688, 152, 72, 46, '#fb923c', '#c2410c', 1)
lab(s, 40, 228, 'Warning sign: below about 90 percent', GREY, 'start', 17)
lab(s, 40, 272, 'Lower variability moves the setpoint toward the limit', A2, 'start', 18, 'bold')
rect(s, 220, 318, 480, 32, '#ffedd5', '#c2410c', 1.5)
rect(s, 460, 378, 240, 32, '#dcfce7', GREEN, 1.5)
lab(s, 40, 340, 'Old, σ 2.0', '#c2410c', 'start', 17, 'bold')
lab(s, 40, 400, 'New, σ 1.0', GREEN, 'start', 17, 'bold')
s.ln(700, 300, 700, 430, RED, 3); lab(s, 700, 296, 'Limit', RED, 'middle', 17, 'bold')
s.ln(460, 318, 460, 448, '#c2410c', 2, '5,4'); dot(s, 460, 334, '#c2410c', 7)
s.ln(580, 378, 580, 448, GREEN, 2, '5,4'); dot(s, 580, 394, GREEN, 7)
dar(s, 460, 448, 580, 448, A2, 2.5)
lab(s, 520, 478, 'Shift = 2 × (2.0 minus 1.0) = 2.00 units', A2, 'middle', 17, 'bold')
s.box(130, 500, 540, 44, ['Same 2σ margin, setpoint now closer to the limit'], '#ffffff', A, size=17, bold_first=False)
fig(slug, 'control-loop-performance-monitoring-service-factor-infographic',
    'Loop KPI example: service factor 90 percent and a 2 unit setpoint shift from lower variability',
    'Diagram by Instrumentation Blog of the article example: 1296 of 1440 minutes in auto gives 90 percent, and halving standard deviation lets the setpoint move 2 units.',
    'Service Factor and Variability Formula', s.svg())

# ================= 6. TC and RTD installation =================
slug = 'thermocouple-and-rtd-installation-precautions'
A, A2, L = '#c2410c', '#7c2d12', '#fff7ed'

s = S(450, 'Thermocouple and RTD immersion length of 10 times thermowell diameter in a process pipe')
s.head('Thermowell Immersion Length Rule', A2)
s.box(20, 62, 320, 108, ['Small lines under 4 in', 'Use a 45 to 90° elbow', 'or enlarge the pipe'], '#ffffff', GREY, size=17)
s.box(500, 62, 280, 108, ['Rule of thumb', 'L = 10 × D', '6 × D: moving fluid', 'with good insulation'], L, A2, size=17)
rect(s, 30, 220, 740, 200, '#e0f2fe', '#0c4a6e', 0)
s.ln(30, 220, 770, 220, '#0c4a6e', 5); s.ln(30, 420, 770, 420, '#0c4a6e', 5)
s.box(362, 76, 76, 44, ['Head'], '#ffffff', A2, size=17)
rect(s, 382, 120, 36, 248, '#e5e7eb', A2, 2.5, 0)
s.raw(f'<path d="M382,368 Q400,392 418,368" fill="#e5e7eb" stroke="{A2}" stroke-width="2.5"/>')
rect(s, 392, 318, 16, 52, RED, RED, 1)
dar(s, 382, 192, 418, 192, A2); lab(s, 372, 198, 'D', A2, 'end', 18, 'bold')
dar(s, 345, 222, 345, 380, A2); lab(s, 335, 306, 'L', A2, 'end', 18, 'bold')
s.ln(410, 344, 500, 344, RED, 2); lab(s, 506, 350, 'Element fully in flow', RED, 'start', 17, 'bold')
s.ar(60, 400, 180, 400, '#0c4a6e'); lab(s, 190, 406, 'Flow', '#0c4a6e', 'start', 17, 'bold')
fig(slug, 'thermocouple-and-rtd-installation-immersion-length-diagram',
    'Thermocouple and RTD installation immersion length of 10 times thermowell diameter',
    'Diagram by Instrumentation Blog of a thermowell in a pipe, with the whole sensing element inside the flow and immersion length about ten times the thermowell diameter.',
    'Immersion Length: The First Rule of Installation', s.svg())

s = S(590, 'Thermocouple and RTD installation steps: wait, clean, polarity or wiring scheme, cable routing')
s.head('Thermocouple and RTD Installation Steps', A2)
s.box(200, 54, 400, 58, ['1. Wait', 'Mechanical and process work done'], L, A2, size=17)
s.ar(400, 112, 400, 132, A2)
s.box(200, 134, 400, 58, ['2. Clean the thermowell', 'Sensor seats on the bottom'], '#ffffff', A2, size=17)
s.ar(400, 192, 400, 220, A2)
s.dia(400, 262, 320, 80, ['Thermocouple', 'or RTD?'], '#fff7e6', A2, 17)
s.pl([(240, 262), (170, 262), (170, 318)], A2); lab(s, 205, 252, 'TC', A2, 'middle', 17, 'bold')
s.pl([(560, 262), (630, 262), (630, 318)], A2); lab(s, 595, 252, 'RTD', A2, 'middle', 17, 'bold')
s.box(20, 320, 300, 84, ['Thermocouple', 'Match polarity by colour', 'Check every junction'], L, A2, size=17)
s.box(480, 320, 300, 84, ['RTD', 'Wire 3 or 4 wire leads', 'exactly as the scheme'], L, A2, size=17)
s.pl([(170, 404), (170, 430), (630, 430), (630, 404)], A2, 2.5, False)
s.ar(400, 430, 400, 450, A2)
s.box(200, 452, 400, 58, ['3. Route signal cables', 'Away from power cables'], '#ffffff', A2, size=17)
s.ar(400, 510, 400, 528, A2)
s.box(170, 530, 460, 46, ['Mark leads before any disconnection'], '#ecfdf5', GREEN, GREEN, 17)
fig(slug, 'thermocouple-and-rtd-installation-steps-flowchart',
    'Flowchart of sensor installation steps, thermocouple polarity and RTD 3 or 4 wire checks',
    'Diagram by Instrumentation Blog of the installation order: finish mechanical work, clean the thermowell, check polarity or the RTD wiring scheme, then route cables away from power.',
    'Installing the Sensor Correctly', s.svg())

s = S(500, 'Pt100 RTD Callendar Van Dusen check: 138.51 ohm at 100 degrees C and three field verification methods')
s.head('Pt100 RTD Field Check with Callendar Van Dusen', A2)
s.box(150, 50, 500, 54, ['R(T) = R₀ × (1 + A×T + B×T²)'], L, A2, size=20)
s.box(30, 124, 350, 180, ['Pt100 constants', 'R₀ = 100 Ω at 0 °C', 'A = 0.0039083', 'B = minus 0.0000005775', 'IEC 60751, T ≥ 0 °C'], '#ffffff', A2, size=18)
s.box(420, 124, 350, 180, ['Worked check at 100 °C', 'A×T = 0.39083', 'B×T² = minus 0.005775', 'R = 100 × 1.385055', 'R = 138.51 Ω'], A, A2, '#ffffff', 18)
mt = [('No disassembly', 'Measure R, compare', 'with the table'), ('No workshop trip', 'Warm the tip by hand,', 'R must rise'), ('Workshop', 'Bath or oven, check', 'each test point')]
for i, m in enumerate(mt):
    s.box(20 + i * 262, 326, 236, 92, list(m), L if i % 2 == 0 else '#ffffff', A2, size=17)
lab(s, 400, 460, 'Quick check: about 0.385 Ω per °C for a Pt100', A2, 'middle', 18, 'bold')
fig(slug, 'thermocouple-and-rtd-installation-pt100-check-infographic',
    'Pt100 RTD resistance check: Callendar Van Dusen gives 138.51 ohm at 100 degrees C',
    'Diagram by Instrumentation Blog of the Callendar Van Dusen equation with IEC 60751 constants, worked at 100 degrees C, and the three RTD field verification methods.',
    'Field Verification: RTDs', s.svg())

# ================= 7. Stilling well =================
slug = 'stilling-well-level-measurement'
A, A2, L = '#0e7490', '#164e63', '#ecfeff'
WAT = '#bae6fd'

s = S(560, 'Stilling well inside a tank with radar on top, slots, vent hole and calm surface inside the pipe')
s.head('Stilling Well for Radar Level Measurement', A2)
rect(s, 230, 300, 400, 220, WAT, WAT, 0)
s.raw(f'<path d="M230,300 q10,-12 20,0 t20,0 t20,0 t20,0" fill="none" stroke="#0369a1" stroke-width="2.5"/>')
s.raw(f'<path d="M344,300 q12,-14 24,0 t24,0 t24,0 t24,0 t24,0 t24,0 t24,0 t24,0 t24,0 t24,0 t24,0 q11,-12 22,0" fill="none" stroke="#0369a1" stroke-width="2.5"/>')
s.ln(294, 300, 336, 300, '#0369a1', 2.5)
rect(s, 230, 96, 400, 424, 'none', INK, 3, 0)
s.ln(230, 170, 630, 170, GREY, 2, '7,5'); lab(s, 360, 162, 'Max level', GREY, 'start', 17)
for xw in (286, 336):
    rect(s, xw, 96, 8, 404, '#9ca3af', INK, 1)
    for ys in (200, 260, 330, 400, 470):
        rect(s, xw, ys - 11, 8, 22, '#ffffff' if ys < 300 else WAT, '#ffffff' if ys < 300 else WAT, 0)
s.ln(286, 430, 294, 430, INK, 3); s.ln(336, 430, 344, 430, INK, 3)
circ(s, 290, 140, 6, '#ffffff', INK, 2)
s.box(275, 50, 80, 40, ['Radar'], A, A2, '#ffffff', 17)
s.ln(315, 90, 315, 96, A2, 3)
s.ar(315, 100, 315, 292, RED, 2, '6,4')
s.box(495, 54, 50, 42, ['M'], '#ffffff', INK, size=17)
s.ln(520, 96, 520, 430, INK, 3)
s.raw(f'<ellipse cx="520" cy="430" rx="40" ry="9" fill="#9ca3af" stroke="{INK}" stroke-width="2"/>')
for y, t, xt in [(72, 'Radar on top nozzle', 275), (140, 'Vent above max level', 284), (200, 'Slots under D ÷ 10', 286),
                 (260, 'Rows 180° apart', 286), (300, 'Calm surface inside', 294), (430, 'Joint gap under 1 mm', 286)]:
    lab(s, 220, y + 6, t, A2, 'end', 17, 'bold')
    if xt > 226: s.ln(224, y, xt, y, A2, 1.5)
lab(s, 556, 82, 'Agitator', INK, 'start', 17, 'bold')
lab(s, 645, 288, 'Turbulent', '#0369a1', 'start', 17, 'bold'); lab(s, 645, 312, 'surface', '#0369a1', 'start', 17, 'bold')
fig(slug, 'stilling-well-radar-tank-diagram',
    'Stilling well diagram in a tank with radar level transmitter, slots, vent hole and agitator',
    'Diagram by Instrumentation Blog of a slotted metal stilling well beside an agitator, giving the radar a calm surface and following the design rules for slots, vent and joints.',
    'What Is a Stilling Well?', s.svg())

s = S(590, 'Stilling well radar troubleshooting flowchart for stuck, jumping, high level and offset readings')
s.head('Troubleshooting Stilling Well Readings', A2)
qs = [(['Reading stuck while', 'level changes?'], ['Slots or bottom', 'blocked: flush them']),
      (['Reading jumps between', 'two values?'], ['Weld bead, burr or', 'joint gap: smooth it']),
      (['Fails near the top', 'but works low?'], ['Antenna too close to', 'first slot or vent']),
      (['Offset grows with', 'distance?'], ['Enter the pipe inner', 'diameter in setup'])]
for i, (q, f) in enumerate(qs):
    cy = 100 + i * 120
    s.dia(230, cy, 380, 80, q, L, A2, 17)
    s.ar(420, cy, 458, cy, A2); lab(s, 439, cy - 10, 'Yes', GREEN, 'middle', 17, 'bold')
    s.box(460, cy - 32, 320, 64, f, '#ffffff', A, size=17)
    s.ar(230, cy + 40, 230, cy + 78, A2); lab(s, 242, cy + 64, 'No', RED, 'start', 17, 'bold')
s.box(60, 540, 340, 46, ['Check echo curve and manual dip'], A, A2, '#ffffff', 17)
fig(slug, 'stilling-well-troubleshooting-flowchart',
    'Stilling well troubleshooting flowchart for blocked slots, false echoes and pipe diameter offset',
    'Diagram by Instrumentation Blog of four checks for a radar in a still pipe: a stuck reading, jumping values, failure near the top and an offset growing with distance.',
    'Troubleshooting Stilling Well Readings', s.svg())

s = S(520, 'Radar speed correction in a stilling well: 11.5 mm error for 100 mm pipe at 26 GHz, 1.17 m for 50 mm at 6 GHz')
s.head('Radar Error in a Stilling Well: Two Examples', A2)
s.box(150, 50, 500, 88, ['fc = c ÷ (1.706 × D)', 'k = 1 ÷ √(1 minus (fc ÷ f)²)', 'Error = (k minus 1) × L'], L, A2, size=18, bold_first=False)
table(s, 30, 158, [(220, 'Step, L = 5 m'), (260, '100 mm, 26 GHz'), (260, '50 mm, 6 GHz')],
      [('Cutoff fc', '1.76 GHz', '3.51 GHz'), ('fc ÷ f', '0.0676', '0.586'), ('Factor k', '1.00229', '1.234'),
       ('Uncorrected reading', '5.011 m', '6.17 m'), ('Error', '11.5 mm', '1.17 m')], A, A2, L, 50, 17)
lab(s, 400, 492, 'Low frequency radar needs a larger pipe', A2, 'middle', 18, 'bold')
fig(slug, 'stilling-well-radar-correction-infographic',
    'Stilling well radar correction example with cutoff frequency, factor k and distance error',
    'Diagram by Instrumentation Blog of the pipe correction worked twice: a 100 mm pipe at 26 GHz gives 11.5 mm error, a 50 mm pipe at 6 GHz gives 1.17 m.',
    'Radar Speed Inside a Stilling Well', s.svg())

# ================= 8. Ethernet APL =================
slug = 'ethernet-apl-advanced-physical-layer'
A, A2, L = '#4338ca', '#312e81', '#eef2ff'

s = S(520, 'Ethernet APL trunk and spur topology with power switch, 1000 m trunk, field switch and 200 m spurs')
s.head('Ethernet APL Trunk and Spur Layout', A2)
s.box(30, 56, 210, 64, ['Control system', 'Industrial Ethernet'], '#ffffff', A2, size=17)
s.ar(240, 88, 288, 88, A2)
s.box(290, 56, 220, 64, ['Power switch', 'Feeds power and data'], L, A2, size=17)
s.box(550, 50, 230, 84, ['Protocols on top', 'PROFINET, EtherNet/IP', 'HART IP, OPC UA'], '#ffffff', A, size=17)
s.ln(400, 120, 400, 250, A, 6)
lab(s, 412, 172, 'Trunk up to 1000 m', A2, 'start', 17, 'bold')
lab(s, 412, 196, 'One twisted pair', A2, 'start', 17)
lab(s, 412, 220, 'Up to 92 W power', A2, 'start', 17)
lab(s, 388, 184, 'Into Zone 1 with', GREY, 'end', 17)
lab(s, 388, 208, 'increased safety', GREY, 'end', 17)
s.box(290, 250, 220, 64, ['Field switch', 'Splits into spurs'], A, A2, '#ffffff', 17)
devs = [('Pressure', 'transmitter'), ('Temperature', 'transmitter'), ('Flow', 'transmitter'), ('Control', 'valve')]
for i, d in enumerate(devs):
    cx = 110 + i * 193
    px = 340 + i * 40
    s.ar(px, 314, cx, 418, A, 2.5)
    s.box(cx - 80, 420, 160, 60, list(d), L, A2, size=17)
lab(s, 400, 508, 'Spurs up to 200 m each, intrinsically safe to Zone 0', A2, 'middle', 17, 'bold')
fig(slug, 'ethernet-apl-trunk-spur-diagram',
    'Ethernet APL trunk and spur diagram with power switch, field switch and field devices',
    'Diagram by Instrumentation Blog of an APL segment: a powered trunk of up to 1000 m to a field switch, then intrinsically safe spurs of up to 200 m to each device.',
    'How the Trunk and Spur Layout Works', s.svg())

s = S(520, 'Ethernet APL 2 WISE intrinsic safety flowchart from trunk to field switch to spur device check')
s.head('Ethernet APL 2 WISE Hazardous Area Check', A2)
s.box(200, 56, 400, 62, ['Run the trunk into Zone 1', 'With increased safety protection'], L, A2, size=17)
s.ar(400, 118, 400, 142, A2)
s.box(200, 144, 400, 62, ['Field switch', 'Intrinsically safe spur ports'], '#ffffff', A2, size=17)
s.ar(400, 206, 400, 234, A2)
s.dia(400, 280, 400, 90, ['2 WISE port and device', 'parameters compatible?'], '#fff7e6', A2, 17)
s.ar(600, 280, 630, 280, A2); lab(s, 615, 268, 'No', RED, 'middle', 17, 'bold')
s.box(632, 246, 158, 68, ['Pick a matching', 'port or device'], '#ffffff', RED, size=17, bold_first=False)
s.ar(400, 325, 400, 352, A2); lab(s, 412, 344, 'Yes', GREEN, 'start', 17, 'bold')
s.box(190, 354, 420, 62, ['Connect the spur', 'Up to 200 m, IS down to Zone 0'], A, A2, '#ffffff', 17)
s.box(100, 444, 600, 52, ['No full loop calculation, just compare parameters'], '#ffffff', A, size=17, bold_first=False)
fig(slug, 'ethernet-apl-2-wise-flowchart',
    'Ethernet APL 2 WISE intrinsic safety flowchart for trunk, field switch and spur devices',
    'Diagram by Instrumentation Blog of the 2 WISE approach: an increased safety trunk into Zone 1, intrinsically safe spurs and a simple port to device parameter comparison.',
    'Intrinsic Safety with 2 WISE', s.svg())

s = S(500, 'Transfer time for 100 kB: Ethernet APL 0.080 s, FOUNDATION fieldbus H1 25.6 s, HART 666.7 s')
s.head('100 kB Upload Time: APL vs H1 vs HART', A2)
s.box(150, 50, 500, 64, ['Transfer time = data bits ÷ data rate', '100 kB × 8000 = 800000 bits'], L, A2, size=18, bold_first=False)
XL = lambda v: 200 + (math.log10(v) + 2) * 112
rows = [('Ethernet APL', '10 Mbit/s', 0.080, '0.080 s', A), ('FF H1', '31.25 kbit/s', 25.6, '25.6 s', '#0891b2'), ('HART', '1.2 kbit/s', 666.7, '666.7 s', '#c2410c')]
for i, (n, r, v, t, c) in enumerate(rows):
    y = 146 + i * 80
    lab(s, 30, y + 20, n, A2, 'start', 17, 'bold'); lab(s, 30, y + 44, r, GREY, 'start', 17)
    w = XL(v) - 200
    rect(s, 200, y, w, 50, c, c, 1)
    if i < 2: lab(s, 200 + w + 10, y + 31, t, c, 'start', 18, 'bold')
    else: lab(s, 200 + w - 10, y + 31, t, '#ffffff', 'end', 18, 'bold')
s.ln(200, 396, 760, 396, INK, 2)
for k, tl in enumerate(['0.01', '0.1', '1', '10', '100', '1000 s']):
    x = 200 + 112 * k; s.ln(x, 396, x, 404, INK, 2); lab(s, x, 424, tl, INK, 'middle', 17)
lab(s, 480, 452, 'Seconds, log scale', GREY, 'middle', 17)
lab(s, 400, 486, 'APL is over 300 times faster than H1', A2, 'middle', 18, 'bold')
fig(slug, 'ethernet-apl-transfer-time-chart',
    'Ethernet APL vs H1 vs HART transfer time chart for a 100 kB device configuration',
    'Diagram by Instrumentation Blog of the article example: 800000 bits take 0.080 s on APL, 25.6 s on fieldbus H1 and 666.7 s on HART, best case.',
    'Transfer Time Formula', s.svg())

# ================= 9. Temperature switch calibration =================
slug = 'temperature-switch-calibration-procedure'
A, A2, L = '#b91c1c', '#7f1d1d', '#fef2f2'

s = S(490, 'Temperature switch calibration setup with dry block, switch bulb, reference probe and contact tester')
s.head('Temperature Switch Calibration Setup', A2)
s.box(40, 70, 220, 80, ['Temperature switch', 'Bulb and contacts'], L, A2, size=17)
s.box(570, 70, 210, 80, ['Reference', 'thermometer'], '#ffffff', A2, size=17)
rect(s, 290, 200, 260, 240, '#e5e7eb', INK, 2.5, 8)
lab(s, 420, 420, 'Dry block', INK, 'middle', 18, 'bold')
rect(s, 330, 200, 30, 170, '#ffffff', INK, 2)
rect(s, 470, 200, 24, 170, '#ffffff', INK, 2)
s.pl([(260, 110), (345, 110), (345, 300)], A, 3, False)
rect(s, 336, 300, 18, 58, A, A, 1)
s.pl([(570, 110), (482, 110), (482, 300)], BLUE, 3, False)
rect(s, 476, 300, 12, 58, BLUE, BLUE, 1)
s.ln(320, 358, 504, 358, GREEN, 2, '5,4')
lab(s, 280, 352, 'Same depth', GREEN, 'end', 17, 'bold')
s.ln(130, 150, 130, 378, INK, 2.5); s.ln(170, 150, 170, 378, INK, 2.5)
lab(s, 180, 270, 'Contact', INK, 'start', 17)
s.box(40, 380, 220, 70, ['Status input or', 'continuity tester'], '#ffffff', A2, size=17)
s.box(570, 300, 210, 120, ['One calibrator', 'reading both', 'removes timing', 'error'], '#ffffff', GREEN, GREEN, 17, False)
lab(s, 420, 476, 'Do not use the block internal sensor as reference', RED, 'middle', 17, 'bold')
fig(slug, 'temperature-switch-calibration-setup-diagram',
    'Temperature switch calibration setup with dry block, external reference probe and contact tester',
    'Diagram by Instrumentation Blog of the test setup: switch bulb and external reference probe at the same depth in a dry block, with the contact wired to a status input.',
    'Equipment for Temperature Switch Calibration', s.svg())

s = S(530, 'Ten temperature switch calibration steps from isolation to document and restore')
s.head('10 Temperature Switch Calibration Steps', A2)
st = [('1. Prepare and isolate', 'Permit, inform control room'), ('2. Inspect and clean', 'Bulb, capillary, housing'),
      ('3. Insert sensors', 'Switch bulb and reference'), ('4. Connect the output', 'Contact to status input'),
      ('5. Approach quickly', 'Just short of expected trip'), ('6. Stabilise', 'Block and reference steady'),
      ('7. Ramp slowly to set', 'Record trip temperature'), ('8. Ramp back to reset', 'Record reset temperature'),
      ('9. Repeat three times', 'Prove repeatability'), ('10. Document and restore', 'Adjust if needed, reconnect')]
for i, (a, b) in enumerate(st):
    col, row = divmod(i, 5)
    x, y = 30 + col * 400, 70 + row * 90
    s.box(x, y, 340, 60, [a, b], L if (i % 2 == 0) else '#ffffff', A2, size=17)
    if row < 4: s.ar(x + 170, y + 60, x + 170, y + 88, A2)
s.pl([(200, 490), (200, 512), (400, 512), (400, 54), (600, 54), (600, 68)], A2, 2.5)
s.pl([(770, 370), (788, 370), (788, 190), (772, 190)], A, 2, True, '5,4')
fig(slug, 'temperature-switch-calibration-steps-flowchart',
    'Temperature switch calibration flowchart of 10 steps with slow ramps for set and reset',
    'Diagram by Instrumentation Blog of the ten field steps: prepare, insert switch and reference, approach fast, stabilise, ramp slowly to set and reset, repeat three times.',
    '10 Simple Steps for Temperature Switch Calibration', s.svg())

s = S(500, 'Temperature switch set point error 1.20 C and deadband 4.70 C for an 80 C high switch')
s.head('Set Point Error and Deadband Example', A2)
s.box(30, 50, 740, 70, ['Error = trip minus nominal = 81.2 minus 80 = 1.20 °C', 'Deadband = trip minus reset = 81.2 minus 76.5 = 4.70 °C'], L, A2, size=18, bold_first=False)
XT = lambda t: 100 + (t - 74) * 60
rect(s, XT(78.5), 170, 180, 160, '#dcfce7', GREEN, 1.5)
s.ln(XT(80), 170, XT(80), 330, GREEN, 2, '6,4'); lab(s, XT(80) - 6, 200, 'Nominal 80', GREEN, 'end', 17, 'bold')
s.ln(XT(81.2), 170, XT(81.2), 330, RED, 3); lab(s, XT(81.2), 160, 'Trip 81.2', RED, 'middle', 17, 'bold')
s.ln(XT(76.5), 170, XT(76.5), 330, BLUE, 3); lab(s, XT(76.5), 160, 'Reset 76.5', BLUE, 'middle', 17, 'bold')
dar(s, XT(80), 240, XT(81.2), 240, RED); lab(s, XT(81.2) + 10, 246, 'Error 1.20', RED, 'start', 17, 'bold')
dar(s, XT(76.5), 296, XT(81.2), 296, A2); lab(s, 240, 302, 'Deadband 4.70 °C', A2, 'end', 17, 'bold')
s.ln(100, 330, 700, 330, INK, 2)
for t in range(74, 85):
    s.ln(XT(t), 330, XT(t), 338, INK, 2); lab(s, XT(t), 358, str(t), INK, 'middle', 17)
lab(s, 740, 358, '°C', INK, 'middle', 17)
lab(s, XT(80), 390, 'Tolerance band ±1.5 °C', GREEN, 'middle', 17, 'bold')
s.box(160, 414, 480, 64, ['1.20 °C is within ±1.5 °C: PASS', 'Rising high temperature switch'], '#ecfdf5', GREEN, GREEN, 18)
fig(slug, 'temperature-switch-calibration-deadband-infographic',
    'Temperature switch set point error and deadband example: trip 81.2, reset 76.5 degrees C',
    'Diagram by Instrumentation Blog of the article example: an 80 degrees C high switch trips at 81.2 and resets at 76.5, a 1.20 error inside tolerance and 4.70 deadband.',
    'Set Point Error and Deadband Formula', s.svg())


main()
