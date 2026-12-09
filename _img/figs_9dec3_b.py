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
def zz_v(s, x, y1, y2, c, n=6, a=10):
    st = (y2 - y1) / n
    pts = [(x, y1)] + [(x + (a if i % 2 == 0 else -a), y1 + st * (i + 0.5)) for i in range(n)] + [(x, y2)]
    s.pl(pts, c, 2.5, False)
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
def arrow_l(s, x1, y1, x2, y2, c=INK, w=2.5): s.ar(x1, y1, x2, y2, c, w)

# ================= 1. Proof test =================
slug = 'proof-test-interval-coverage-safety-transmitters-iec-61511'
A, A2, L = '#7c3aed', '#4c1d95', '#f5f3ff'

s = S(560, 'Proof test coverage of the safety transmitter signal path for each test type')
s.head('Proof Test Coverage Along the Safety Transmitter Path', A2)
blocks = [['Process', 'connection'], ['Impulse', 'lines'], ['Sensing', 'element'], ['4 to 20 mA', 'wiring'], ['Logic solver', 'input card']]
for i, b in enumerate(blocks):
    x = 20 + i * 156
    s.box(x, 66, 136, 70, b, L, A2, size=17)
    if i < 4: s.ar(x + 136, 101, x + 156, 101, A2)
rows = [('End to end signal path test, PTC 0.4 to 0.6', 3, 4, '#a78bfa'),
        ('Reference input test, PTC 0.7 to 0.85', 2, 2, '#8b5cf6'),
        ('Full proof test, PTC 0.9 to 0.99', 0, 4, A),
        ('Full test plus HART diagnostic check, PTC 0.95 to 0.99', 0, 4, A2)]
for k, (t, a, b, c) in enumerate(rows):
    y = 186 + k * 74
    lab(s, 20, y, t, INK, 'start', 17, 'bold')
    rect(s, 20 + a * 156, y + 10, (b - a) * 156 + 136, 30, c, c, 1, 6)
for i in range(5):
    x = 20 + i * 156 + 68
    s.ln(x, 136, x, 160, GREY, 1.5, '4 4')
s.box(20, 476, 760, 64, ['A test that misses a part of the path leaves those dangerous', 'undetected failures in place for the full useful life TL'], '#ffffff', A2, size=17, bold_first=False)
fig(slug, 'proof-test-coverage-safety-transmitter-signal-path-diagram',
    'Proof test coverage diagram showing which part of the safety transmitter signal path each test checks',
    'Diagram by Instrumentation Blog of the safety transmitter path from process connection to logic solver input card and the share each proof test type covers, from 0.4 up to 0.99.',
    'Proof Test Coverage Values for Common Transmitter Test Types', s.svg())

s = S(590, 'Five step proof test procedure flowchart for a safety transmitter')
s.head('Safety Transmitter Proof Test Procedure Flowchart', A2)
X, W = 30, 400
s.box(X, 58, W, 60, ['1. Isolate and bypass the SIF,', 'record bypass start time'], L, A2, size=17)
s.ar(230, 118, 230, 140)
s.box(X, 140, W, 60, ['2. Blow down impulse lines,', 'check the static reading'], L, A2, size=17)
s.ar(230, 200, 230, 222)
s.box(X, 222, W, 60, ['3. Apply a reference input and', 'record the as found reading'], L, A2, size=17)
s.ar(230, 282, 230, 298)
s.dia(230, 346, 300, 96, ['As found within', 'tolerance?'], '#fff7e6', A2, 17)
s.ar(380, 346, 470, 346, RED); lab(s, 425, 336, 'No', RED, 'middle', 17, 'bold')
s.box(470, 310, 300, 72, ['Record a DU failure,', 'restore and report it'], '#fff1f2', RED, size=17)
s.pl([(620, 382), (620, 450), (432, 450)], RED, 2)
s.ar(230, 394, 230, 420); lab(s, 246, 414, 'Yes', GREEN, 'start', 17, 'bold')
s.box(X, 420, W, 60, ['4. Verify signal path to logic', 'solver and the trip threshold'], L, A2, size=17)
s.ar(230, 480, 230, 502)
s.box(X, 502, W, 60, ['5. Restore valves, remove bypass,', 'record bypass end time'], L, A2, size=17)
s.box(470, 70, 300, 120, ['Tip', 'Record the as found', 'value before any', 'adjustment, every time'], '#ffffff', A2, size=17)
s.box(470, 492, 300, 80, ['IEC 61511 Clause 16:', 'keep and review records'], '#ffffff', A2, size=17)
fig(slug, 'proof-test-procedure-safety-transmitter-flowchart',
    'Safety transmitter proof test procedure flowchart with bypass, impulse line, reference input and signal path steps',
    'Diagram by Instrumentation Blog of the five step proof test of a safety transmitter, including the as found check that records a dangerous undetected failure before any adjustment.',
    'test procedure for a safety transmitter: 5 Steps', s.svg())

s = S(560, 'Proof test interval effect on PFD avg with formula and worked example values')
s.head('Proof Test Interval and PFD avg Worked Example', A2)
card(s, 25, 62, 370, ['*Perfect test, 1oo1', 'PFD avg = λDU × Ti ÷ 2', '*With coverage PTC', 'PTC × (λDU × Ti ÷ 2)', '+ (1 minus PTC) × λDU × TL ÷ 2', '*Example λDU', '0.000876 per year'], A2, L, 17, 34, 'PFD avg formulas')
lab(s, 600, 84, 'PFD avg at 100 % coverage', A2, 'middle', 19, 'bold')
bx, bw = 430, 330
for i, (ti, v, t) in enumerate([(1, 4.38e-4, '0.000438'), (3, 1.31e-3, '0.00131'), (12, 5.26e-3, '0.00526')]):
    y = 128 + i * 96
    lab(s, bx, y, f'Ti = {ti} year' + ('s' if ti > 1 else ''), INK, 'start', 17, 'bold')
    rect(s, bx, y + 12, bw, 32, '#f3f4f6', '#d1d5db', 1, 4)
    w = max(6, bw * v / 0.01)
    rect(s, bx, y + 12, w, 32, A, A, 1, 4)
    lab(s, bx + w + 10 if w < 200 else bx + w - 10, y + 35, t, A2 if w < 200 else '#ffffff', 'start' if w < 200 else 'end', 17, 'bold')
s.ln(bx + bw, 112, bx + bw, 420, RED, 2, '6 4')
lab(s, bx + bw, 440, '0.01', RED, 'middle', 17, 'bold')
s.box(25, 470, 750, 70, ['Halving Ti roughly halves PFD avg. Before extending the', 'interval, re run the SIL verification at the new Ti'], A, A2, '#ffffff', 17, False)
fig(slug, 'proof-test-interval-pfd-avg-formula-infographic',
    'Proof test interval and PFD avg formula with 1, 3 and 12 year worked example values',
    'Diagram by Instrumentation Blog of the PFD avg formula for a 1oo1 safety transmitter and how a 1, 3 or 12 year proof test interval raises PFD avg toward 0.01.',
    'How test interval Affects PFD avg: The Formula', s.svg())

# ================= 2. Electrical safety audit =================
slug = 'electrical-safety-audit-checklist'
A, A2, L = '#c2410c', '#7c2d12', '#fff7ed'

s = S(580, 'Earthing and bonding checks in an electrical safety audit with transformer neutral, panel, motor and earth pits')
s.head('Electrical Safety Audit Earthing and Bonding Checks', A2)
# grid
s.ln(40, 470, 490, 470, '#166534', 5)
for px, nm in [(70, 'E1'), (150, 'E2')]:
    for k, hw in enumerate([18, 12, 6]): s.ln(px - hw, 480 + k * 8, px + hw, 480 + k * 8, '#166534', 3)
    s.ln(px, 470, px, 480, '#166534', 3)
    lab(s, px, 530, nm, '#166534', 'middle', 17, 'bold')
circ(s, 110, 112, 32, '#ffffff', A2, 2.5); circ(s, 110, 160, 32, '#ffffff', A2, 2.5)
lab(s, 160, 92, 'Transformer', A2, 'start', 17, 'bold')
dot(s, 110, 214, A2)
s.ln(110, 192, 110, 214, A2, 2.5)
s.pl([(110, 214), (70, 244), (70, 470)], '#166534', 3, False)
s.pl([(110, 214), (150, 244), (150, 470)], '#166534', 3, False)
lab(s, 124, 210, 'Neutral', A2, 'start', 17)
num(s, 110, 330, 1, A)
num(s, 110, 530, 2, A)
# panel
rect(s, 220, 180, 100, 150, L, A2, 2.5, 6)
lab(s, 270, 250, 'LT', A2, 'middle', 17, 'bold'); lab(s, 270, 272, 'panel', A2, 'middle', 17, 'bold')
s.ln(270, 330, 270, 470, '#166534', 3)
num(s, 296, 405, 3, A)
# tray with joint
s.ln(320, 220, 372, 220, GREY, 3); s.ln(320, 232, 372, 232, GREY, 3)
s.ln(380, 220, 425, 220, GREY, 3); s.ln(380, 232, 425, 232, GREY, 3)
s.raw(f'<path d="M366 220 Q376 196 386 220" fill="none" stroke="#166534" stroke-width="3"/>')
num(s, 376, 175, 4, A)
s.ln(425, 226, 445, 226, GREY, 3); s.ln(445, 226, 445, 266, GREY, 3)
circ(s, 445, 300, 34, '#ffffff', A2, 2.5); lab(s, 445, 307, 'M', A2, 'middle', 20, 'bold')
s.ln(445, 334, 445, 470, '#166534', 3)
num(s, 420, 405, 3, A)
# down conductor
poly(s, [(490, 70), (482, 92), (498, 92)], A, A2, 1.5)
s.ln(490, 92, 490, 470, '#166534', 3, '8 5')
num(s, 466, 140, 5, A)
lab(s, 280, 505, 'Earth grid', '#166534', 'middle', 17, 'bold')
items = ['Two separate neutral', 'Pit numbered, resistance', 'Body earth on panel', 'Bonding jumper across', 'Lightning down conductor']
items2 = ['earth connections', 'in the register', 'and motor frames', 'tray and door joints', 'bonded to the grid']
for i, (a, b) in enumerate(zip(items, items2)):
    y = 74 + i * 74
    num(s, 540, y + 10, i + 1, A)
    lab(s, 566, y + 6, a, INK, 'start', 17, 'bold'); lab(s, 566, y + 30, b, INK, 'start', 17)
s.box(520, 450, 262, 100, ['Test earth pits on a', 'dry day, at least', 'once a year'], L, A2, size=17, bold_first=False)
fig(slug, 'electrical-safety-audit-earthing-bonding-checks-diagram',
    'Electrical safety audit earthing diagram with two neutral earths, earth pits, body earthing and bonding jumpers',
    'Diagram by Instrumentation Blog of the earthing and bonding items an auditor checks, from two separate transformer neutral earths to body earthing, tray bonding and the lightning down conductor.',
    'Earthing and Bonding Checks', s.svg())

s = S(560, 'Nine steps of an electrical safety audit from scope to close out')
s.head('Electrical Safety Audit Checklist: 9 Steps Flow', A2)
steps = [('1. Define Scope', ['Areas, voltages', 'and exclusions']), ('2. Collect Documents', ['SLD, earthing layout,', 'test records']),
         ('3. Form the Team', ['Auditor, site engineer', 'and safety officer']), ('4. Walk Down', ['Substation, panels,', 'cables, earth pits']),
         ('5. Test and Measure', ['Earth, loop, RCD,', 'insulation, IR scan']), ('6. Review Practices', ['Permits, LOTO, PPE,', 'training records']),
         ('7. Classify Findings', ['High, medium or low', 'risk with photos']), ('8. Score and Report', ['Compliance, actions,', 'owners and dates']),
         ('9. Close Out', ['Verify actions, plan', 'the next audit'])]
xs = [30, 290, 550]; ys = [62, 222, 382]
pos = []
for i in range(9):
    r = i // 3; c = i % 3 if r != 1 else 2 - i % 3
    pos.append((xs[c], ys[r]))
for i, (t, d) in enumerate(steps):
    x, y = pos[i]
    s.box(x, y, 220, 110, [t] + d, L if i % 2 == 0 else '#ffffff', A2, size=17)
for i in range(8):
    (x1, y1), (x2, y2) = pos[i], pos[i + 1]
    if y1 == y2:
        if x2 > x1: s.ar(x1 + 220, y1 + 55, x2, y2 + 55, A)
        else: s.ar(x1, y1 + 55, x2 + 220, y2 + 55, A)
    else: s.ar(x1 + 110, y1 + 110, x2 + 110, y2, A)
lab(s, 400, 535, 'Missing documents are a finding in themselves', A2, 'middle', 18, 'bold')
fig(slug, 'electrical-safety-audit-9-steps-flowchart',
    'Electrical safety audit steps flowchart from scope and documents to testing, scoring and close out',
    'Diagram by Instrumentation Blog of the nine steps of an electrical safety audit, from defining the scope and collecting documents to testing, scoring, reporting and closing out actions.',
    '9 Essential Steps of an Electrical Safety Audit', s.svg())

s = S(580, 'Electrical safety audit score formula with two worked examples and rating bands')
s.head('Electrical Safety Audit Score Formula and Rating', A2)
s.box(25, 58, 750, 80, ['Compliance % = Compliant items ÷ Applicable items × 100', 'Risk adjusted score = Compliance % minus (2 × High risk findings)'], L, A2, size=18, bold_first=False)
card(s, 25, 156, 365, ['120 applicable, 102 compliant', '3 high risk findings', 'Compliance = 85.0 %', '85.0 minus 6 = 79.0 %', '*Rating: Fair'], A2, '#ffffff', 17, 32, 'Example 1')
card(s, 410, 156, 365, ['80 applicable, 74 compliant', '4 high risk findings', 'Compliance = 92.5 %', '92.5 minus 8 = 84.5 %', '*Rating: Fair, not Good'], A2, '#ffffff', 17, 32, 'Pune machining unit')
bx, by = 40, 478; k = 18
lab(s, 40, 410, 'Rating bands, scale 60 to 100 %', A2, 'start', 18, 'bold')
for a, b, c, t in [(60, 75, '#dc2626', 'Poor, below 75'), (75, 90, '#f59e0b', 'Fair, 75 to 90'), (90, 100, '#16a34a', 'Good, 90 up')]:
    rect(s, bx + (a - 60) * k, by, (b - a) * k, 34, c, c, 1, 0)
    lab(s, bx + (a - 60) * k + (b - a) * k / 2, by + 60, t, INK, 'middle', 17, 'bold')
for v, t in [(79, '79.0'), (84.5, '84.5'), (92.5, '92.5 raw')]:
    x = bx + (v - 60) * k
    poly(s, [(x, by - 2), (x - 9, by - 18), (x + 9, by - 18)], INK, INK, 1)
    lab(s, x, by - 24, t, INK, 'middle', 17, 'bold')
fig(slug, 'electrical-safety-audit-score-formula-infographic',
    'Electrical safety audit score formula with compliance percent, high risk penalty and Good, Fair, Poor bands',
    'Diagram by Instrumentation Blog of the audit compliance and risk adjusted score formulas with the 85.0 to 79.0 percent example and a Pune unit falling from 92.5 to 84.5 percent.',
    'Audit Scoring Method and Formula', s.svg())

# ================= 3. Machine vision =================
slug = 'machine-vision-for-quality-inspection-in-manufacturing'
A, A2, L = '#0369a1', '#0c4a6e', '#f0f9ff'

s = S(560, 'Machine vision inspection station with camera, lighting, trigger, vision software, PLC and reject')
s.head('Machine Vision Inspection Station Layout', A2)
# conveyor
rect(s, 40, 410, 560, 22, '#e5e7eb', GREY, 2, 11)
for x in range(60, 600, 60): circ(s, x, 421, 7, '#ffffff', GREY, 2)
s.ar(60, 460, 200, 460, GREY); lab(s, 210, 466, 'Line direction', GREY, 'start', 17)
rect(s, 90, 370, 50, 40, '#bbf7d0', '#15803d', 2, 4); lab(s, 115, 356, 'Good', '#15803d', 'middle', 17, 'bold')
rect(s, 245, 370, 50, 40, '#ffffff', A2, 2, 4)
rect(s, 470, 370, 50, 40, '#fecaca', RED, 2, 4); lab(s, 495, 356, 'Defect', RED, 'middle', 17, 'bold')
# camera
rect(s, 235, 118, 70, 56, A, A2, 2, 6); lab(s, 270, 152, 'CAM', '#ffffff', 'middle', 17, 'bold')
poly(s, [(252, 174), (288, 174), (282, 196), (258, 196)], '#ffffff', A2, 2)
s.ln(258, 196, 236, 368, A, 1.5, '6 4'); s.ln(282, 196, 304, 368, A, 1.5, '6 4')
lab(s, 225, 152, 'Camera', A2, 'end', 17, 'bold')
# lights
rect(s, 160, 250, 60, 16, '#fde68a', '#b45309', 2, 4); rect(s, 320, 250, 60, 16, '#fde68a', '#b45309', 2, 4)
lab(s, 150, 264, 'Lighting', '#b45309', 'end', 17, 'bold')
# trigger
rect(s, 330, 380, 26, 26, '#ffffff', A2, 2, 3); lab(s, 343, 482, 'Trigger', A2, 'middle', 17, 'bold')
s.ln(343, 432, 343, 462, A2, 1.5, '3 3')
# processor, PLC
s.box(420, 70, 170, 70, ['Vision software', 'pass or fail'], L, A2, size=17)
s.box(630, 70, 150, 70, ['Line PLC', 'reject logic'], L, A2, size=17)
s.pl([(305, 140), (360, 140), (360, 105), (420, 105)], A2, 2)
s.ar(590, 105, 630, 105, A2)
s.pl([(356, 393), (395, 393), (395, 128), (420, 128)], A2, 2, True, '6 4')
# reject
rect(s, 610, 360, 90, 60, '#fff1f2', RED, 2, 6); lab(s, 655, 396, 'Reject', RED, 'middle', 17, 'bold')
s.ar(705, 140, 705, 356, RED)
s.ar(608, 390, 526, 390, RED)
s.box(40, 500, 740, 46, ['The PLC fires the reject within milliseconds of the camera image'], '#ffffff', A2, size=17, bold_first=False)
fig(slug, 'machine-vision-for-quality-inspection-station-diagram',
    'Machine vision for quality inspection station diagram with camera, lighting, trigger, PLC and reject',
    'Diagram by Instrumentation Blog of a machine vision inspection station where a triggered camera image is judged pass or fail and the line PLC fires a reject for a defective part.',
    'What Machine Vision for Quality Inspection Actually Does', s.svg())

s = S(590, 'Rollout flowchart for a new machine vision inspection station')
s.head('Vision Inspection Station Rollout Flowchart', A2)
X, W = 30, 420
s.box(X, 58, W, 64, ['1. Collect images of good parts', 'and every known defect type'], L, A2, size=17)
s.ar(240, 122, 240, 142)
s.box(X, 142, W, 64, ['2. Write rules for dimensions, train', 'a model for cosmetic defects'], L, A2, size=17)
s.ar(240, 206, 240, 226)
s.box(X, 226, W, 64, ['3. Run in monitor only mode', 'beside human inspectors'], L, A2, size=17)
s.ar(240, 290, 240, 306)
s.dia(240, 356, 320, 100, ['Calls match', 'inspectors?'], '#fff7e6', A2, 17)
s.ar(400, 356, 480, 356, RED); lab(s, 440, 346, 'No', RED, 'middle', 17, 'bold')
s.box(480, 312, 290, 88, ['Fix lighting, optics', 'or retrain the model'], '#fff1f2', RED, size=17)
s.pl([(625, 312), (625, 258), (452, 258)], RED, 2)
s.ar(240, 406, 240, 428); lab(s, 256, 422, 'Yes', GREEN, 'start', 17, 'bold')
s.box(X, 428, W, 64, ['4. Go live: the station rejects', 'parts on its own'], L, A2, size=17)
s.ar(240, 492, 240, 512)
s.box(X, 512, W, 64, ['5. Owner runs retraining and', 'periodic fixture checks'], L, A2, size=17)
s.box(480, 70, 290, 150, ['Lock it down', 'Fix camera, lens and', 'lighting geometry once', 'the station is qualified'], '#ffffff', A2, size=17)
fig(slug, 'machine-vision-for-quality-inspection-rollout-flowchart',
    'Vision inspection station rollout flowchart with image collection, monitor only trial and go live',
    'Diagram by Instrumentation Blog of rolling out a new vision inspection station: collect images, build rules and a model, trial in monitor only mode, then go live with a named owner.',
    'Rolling Out a New Inspection Station', s.svg())

s = S(500, 'Rule based vision compared with AI powered deep learning vision for inspection')
s.head('Rule Based vs AI Powered Machine Vision Inspection', A2)
table(s, 25, 66, [(170, 'Feature'), (290, 'Rule based vision'), (290, 'AI powered vision')],
      [('Method', 'Blob, edge, pattern match', 'Learns from labeled images'),
       ('Best for', 'Dimensions and geometry', 'Scratches, stains, texture'),
       ('New defect', 'Write a new rule', 'Add labeled examples'),
       ('Behaviour', 'Fast and deterministic', 'Generalizes to variations'),
       ('Upkeep', 'Fixture and light checks', 'Retrain as products change')], A, A2, L, 50, 17)
s.box(25, 390, 750, 80, ['Most lines layer an AI model over a rule based foundation:', 'rules for precise gauging, the model for cosmetic defects'], A, A2, '#ffffff', 17, False)
fig(slug, 'machine-vision-for-quality-inspection-rule-vs-ai-infographic',
    'Rule based vs AI powered machine vision comparison for defect detection and gauging',
    'Diagram by Instrumentation Blog comparing rule based vision with deep learning vision by method, best use, handling of new defects and upkeep, and how lines combine both.',
    'Rule Based Vision vs AI Powered Vision', s.svg())

# ================= 4. SMD resistor code =================
slug = 'smd-resistor-code'
A, A2, L = '#4d7c0f', '#365314', '#f7fee7'

s = S(560, 'How to read SMD resistor code 472 with examples 1002, 4R7, 01C and 100')
s.head('SMD Resistor Code 472: How to Read the Value', A2)
rect(s, 40, 90, 50, 130, '#d1d5db', GREY, 2, 4); rect(s, 330, 90, 50, 130, '#d1d5db', GREY, 2, 4)
rect(s, 90, 90, 240, 130, '#1f2937', '#111827', 2, 2)
for x, d in [(160, '4'), (210, '7'), (260, '2')]: s.t(x, 176, d, 60, '#ffffff', 'bold')
s.pl([(140, 236), (140, 248), (230, 248), (230, 236)], A, 2.5, False)
s.pl([(244, 236), (244, 248), (276, 248), (276, 236)], RED, 2.5, False)
s.ln(185, 248, 185, 272, A, 2); s.ln(260, 248, 260, 330, RED, 2)
lab(s, 40, 294, 'Significant digits: 47', A, 'start', 17, 'bold')
lab(s, 40, 352, 'Multiplier digit 2: × 10²', RED, 'start', 17, 'bold')
s.box(40, 390, 340, 100, ['47 × 10² = 4700 Ω', '= 4.7 kΩ'], L, A2, size=20)
lab(s, 210, 530, 'Digit 0 as multiplier: 100 = 10 Ω', GREY, 'middle', 17)
ex = [('1002, 4 digit, 1 %', '100 × 10² = 10 kΩ'), ('4R7, R notation', 'R is the decimal point: 4.7 Ω'),
      ('01C, EIA 96', 'Code 01 = 100, C = 100: 10 kΩ'), ('000, jumper', 'Zero ohm link, max 20 mΩ')]
for i, (a, b) in enumerate(ex):
    s.box(420, 70 + i * 112, 355, 92, [a, b], L if i % 2 else '#ffffff', A2, size=17)
fig(slug, 'smd-resistor-code-472-value-reading-diagram',
    'SMD resistor code 472 value reading with significant digits, multiplier and 1002, 4R7, 01C examples',
    'Diagram by Instrumentation Blog of reading the SMD code 472 as 47 times 10 squared, or 4.7 kiloohm, with 4 digit, R notation, EIA 96 and jumper examples.',
    'How to Read an SMD Resistor Code With 3 Digits', s.svg())

s = S(600, 'Flowchart to decode any SMD resistor code: jumper, R notation, EIA 96, 4 digit or 3 digit')
s.head('SMD Resistor Code Decoding Flowchart', A2)
cx = 190
ds = [(108, ['Code 0, 000', 'or 0000?'], ['Zero ohm jumper link,', 'used to link two tracks']),
      (220, ['Letter R in', 'the code?'], ['R marks the decimal point:', '4R7 = 4.7 Ω, R10 = 0.1 Ω']),
      (332, ['Third character', 'a letter?'], ['EIA 96: table value × letter,', '01C = 100 × 100 = 10 kΩ']),
      (444, ['Four digits?'], ['3 significant digits + multiplier,', '4702 = 470 × 10² = 47 kΩ'])]
for i, (cy, q, r) in enumerate(ds):
    s.dia(cx, cy, 300, 92, q, '#fff7e6', A2, 17)
    s.ar(cx + 150, cy, 420, cy, GREEN); lab(s, 385, cy - 10, 'Yes', GREEN, 'middle', 17, 'bold')
    s.box(420, cy - 40, 360, 80, r, L, A2, size=17, bold_first=False)
    if i < 3:
        s.ar(cx, cy + 46, cx, ds[i + 1][0] - 46); lab(s, cx + 12, cy + 64, 'No', RED, 'start', 17, 'bold')
s.ar(cx, 490, cx, 510); lab(s, cx + 12, 506, 'No', RED, 'start', 17, 'bold')
s.box(25, 510, 365, 76, ['3 digits: 2 significant + multiplier', '472 = 47 × 10² = 4.7 kΩ'], '#ffffff', A2, size=17, bold_first=False)
s.box(420, 510, 360, 76, ['Read with the text upright:', '601 upside down reads 109'], '#fff1f2', RED, size=17, bold_first=False)
fig(slug, 'smd-resistor-code-decoding-flowchart',
    'SMD resistor code decoding flowchart for jumper, R notation, EIA 96 and digit codes',
    'Diagram by Instrumentation Blog of a decision flow that decodes any SMD resistor marking, from 000 jumpers and R notation to EIA 96, 4 digit and 3 digit codes.',
    'What Is an SMD Resistor Code?', s.svg())

s = S(560, 'SMD resistor package size power rating chart with a solved 472 power check example')
s.head('SMD Resistor Size Chart and Power Rating', A2)
pk = [('0402', 0.063), ('0603', 0.10), ('0805', 0.125), ('1206', 0.25), ('1210', 0.50), ('2010', 0.75), ('2512', 1.0)]
x0, sc = 100, 300
for i, (n, w) in enumerate(pk):
    y = 72 + i * 54
    lab(s, x0 - 12, y + 26, n, A2, 'end', 18, 'bold')
    rect(s, x0, y + 6, max(4, sc * w), 30, A if n != '0402' else RED, A2, 1, 4)
    lab(s, x0 + max(4, sc * w) + 10, y + 28, f'{w:g} W', INK, 'start', 17, 'bold')
lab(s, 40, 470, 'Rated power at 70 °C, derate above 70 °C', GREY, 'start', 17)
card(s, 520, 62, 255, ['472 across 12 V', 'P = 12² ÷ 4700', '= 30.64 mW', '*0402 at 50 %', '0.063 W ÷ 2', '= 31.5 mW', '*0402 just fits'], A2, L, 17, 34, 'Solved example')
s.box(25, 495, 750, 50, ['Keep power at or below half the package rating for margin'], A, A2, '#ffffff', 17, False)
fig(slug, 'smd-resistor-code-size-power-rating-chart',
    'SMD resistor size chart with power rating from 0402 to 2512 and a 472 power check',
    'Diagram by Instrumentation Blog of SMD resistor package power ratings from 0.063 W for 0402 to 1 W for 2512, with a 4.7 kiloohm resistor at 12 V needing 30.64 mW.',
    'SMD Resistor Size Chart and Power Ratings', s.svg())

# ================= 5. Mass vs volumetric flow =================
slug = 'difference-between-mass-flow-and-volumetric-flow'
A, A2, L = '#be185d', '#831843', '#fdf2f8'

s = S(560, 'Same mass of gas occupies less volume at high pressure and more volume at low pressure')
s.head('Mass Flow vs Volumetric Flow: Why Density Matters', A2)
for k, (y, w, cols, rows, t1, t2) in enumerate([(80, 140, 4, 3, 'High pressure', 'Same mass, small volume'),
                                                 (300, 330, 6, 2, 'Low pressure', 'Same mass, large volume')]):
    lab(s, 40, y - 10 + 6, t1, A2, 'start', 19, 'bold')
    rect(s, 40, y + 10, 470, 110, '#f3f4f6', GREY, 3, 0)
    rect(s, 60, y + 20, w, 90, L, A, 2.5, 6, '6 4')
    for r in range(rows):
        for c in range(cols):
            gx = 60 + w * (c + 0.5) / cols; gy = y + 20 + 90 * (r + 0.5) / rows
            circ(s, gx, gy, 9, A, A2, 1.5)
    s.ar(60, y + 135, 60 + w, y + 135, A2); s.ar(60 + w, y + 135, 60, y + 135, A2)
    lab(s, 60 + w / 2, y + 160, 'Volume', A2, 'middle', 17, 'bold')
    s.box(540, y + 10, 240, 110, ['12 gas parcels', t2.split(', ')[0], t2.split(', ')[1]], L, A2, size=17)
s.box(40, 500, 740, 44, ['Density changes, so volumetric flow changes while mass flow stays constant'], A, A2, '#ffffff', 17, False)
fig(slug, 'difference-between-mass-flow-and-volumetric-flow-diagram',
    'Difference between mass flow and volumetric flow shown with gas at high and low pressure',
    'Diagram by Instrumentation Blog of the same 12 gas parcels taking a small volume at high pressure and a large volume at low pressure, so only volumetric flow changes.',
    'Why Density Matters', s.svg())

s = S(580, 'Flowchart to choose mass flow or volumetric flow measurement for a process')
s.head('Mass or Volumetric Flow Meter Selection Flowchart', A2)
cx = 200
qs = [(110, ['Gas or steam?']), (232, ['Density changes', 'significantly?']), (354, ['Actual quantity', 'matters?'])]
for i, (cy, q) in enumerate(qs):
    s.dia(cx, cy, 300, 96, q, '#fff7e6', A2, 17)
    s.ar(cx + 150, cy, 470, cy, GREEN); lab(s, 410, cy - 10, 'Yes', GREEN, 'middle', 17, 'bold')
    if i < 2: s.ar(cx, cy + 48, cx, qs[i + 1][0] - 48); lab(s, cx + 12, cy + 66, 'No', RED, 'start', 17, 'bold')
s.ar(cx, 402, cx, 430); lab(s, cx + 12, 422, 'No', RED, 'start', 17, 'bold')
s.box(470, 70, 310, 330, ['Use mass flow', 'Coriolis meter', 'Thermal mass meter', 'DP meter with pressure', 'and temperature', 'compensation', '', 'Steam, fuel, dosing,', 'custody transfer, energy'], L, A2, size=17)
s.box(40, 430, 330, 130, ['Use volumetric flow', 'Magnetic, turbine,', 'rotameter, PD meter', 'for water and stable liquids'], '#ffffff', A2, size=17)
s.box(470, 430, 310, 130, ['Neither is better', 'everywhere: choose by', 'fluid, conditions', 'and cost'], '#ffffff', A2, size=17)
fig(slug, 'difference-between-mass-flow-and-volumetric-flow-flowchart',
    'Mass flow or volumetric flow meter selection flowchart for gas, steam, water and custody transfer',
    'Diagram by Instrumentation Blog of choosing mass flow for gas, steam, changing density or custody transfer, and volumetric flow for water and stable liquids.',
    'Which One is Better?', s.svg())

s = S(560, 'Mass flow to volumetric flow formula with water example and units')
s.head('Mass Flow to Volumetric Flow Formula and Example', A2)
s.box(25, 58, 750, 60, ['Mass flow = Density × Volumetric flow   (ρ × Q)'], A, A2, '#ffffff', 22)
s.box(25, 150, 210, 96, ['Q', '10 m³/h'], L, A2, size=20)
lab(s, 255, 208, '×', A2, 'middle', 32, 'bold')
s.box(275, 150, 230, 96, ['ρ water', '1000 kg/m³'], L, A2, size=20)
lab(s, 525, 208, '=', A2, 'middle', 32, 'bold')
s.box(545, 150, 230, 96, ['Mass flow', '10,000 kg/h'], A, A2, '#ffffff', 20)
card(s, 25, 280, 365, ['kg/s, kg/h, ton/h, lb/min', '*Meters', 'Coriolis, thermal mass,', 'DP with compensation'], A2, L, 17, 34, 'Mass flow units')
card(s, 410, 280, 365, ['m³/h, L/min, GPM, m³/s', '*Meters', 'Magnetic, turbine,', 'rotameter, PD meter'], A2, '#ffffff', 17, 34, 'Volumetric flow units')
lab(s, 400, 530, 'Volume changes with temperature and pressure, mass does not', A2, 'middle', 18, 'bold')
fig(slug, 'difference-between-mass-flow-and-volumetric-flow-formula-infographic',
    'Mass flow to volumetric flow formula with 10 m3/h of water equal to 10000 kg/h',
    'Diagram by Instrumentation Blog of the mass flow equals density times volumetric flow relation, with 10 cubic metres per hour of water giving 10,000 kg per hour, plus units and meters.',
    'Relationship Between Mass-Flow and Volumetric-Flow', s.svg())

# ================= 6. Ground bounce =================
slug = 'ground-bounce-pcb-simultaneous-switching'
A, A2, L = '#a16207', '#713f12', '#fefce8'

s = S(580, 'Ground bounce in an IC package: switching current through ground inductance lifts the die ground')
s.head('Ground Bounce in an IC Package and PCB', A2)
rect(s, 140, 66, 300, 264, '#f3f4f6', GREY, 2.5, 8); lab(s, 150, 90, 'IC package', GREY, 'start', 17, 'bold')
rect(s, 180, 100, 220, 200, L, A2, 2, 6); lab(s, 190, 124, 'Die', A2, 'start', 17, 'bold')
s.box(240, 132, 150, 54, ['Quiet output', 'held low'], '#ffffff', A2, size=17)
s.box(240, 200, 150, 54, ['Switching', 'outputs'], '#ffffff', A2, size=17)
s.ln(200, 280, 380, 280, A2, 4);
s.pl([(240, 170), (225, 170), (225, 280)], A2, 2, False); s.ln(255, 254, 255, 280, A2, 2); s.ln(375, 254, 375, 280, A2, 2)
lab(s, 290, 300, 'Die ground', A2, 'middle', 17, 'bold')
# inductor
s.ln(220, 280, 220, 340, A2, 2.5)
s.raw('<path d="M220 340 ' + ' '.join(f'a10 10 0 0 1 0 20' for _ in range(4)) + '" fill="none" stroke="' + A2 + '" stroke-width="2.5"/>')
s.ln(220, 420, 220, 450, A2, 2.5)
lab(s, 246, 372, 'L, a few nH:', A2, 'start', 17, 'bold'); lab(s, 246, 396, 'bond wire, pin, via', A2, 'start', 17)
s.ln(30, 450, 780, 450, '#166534', 6); lab(s, 780, 478, 'Board ground plane', '#166534', 'end', 17, 'bold')
# load cap
s.pl([(390, 227), (560, 227), (560, 370)], A2, 2.5, False)
s.ln(538, 370, 582, 370, A2, 3); s.ln(538, 384, 582, 384, A2, 3); s.ln(560, 384, 560, 450, A2, 2.5)
lab(s, 594, 384, 'Load C', A2, 'start', 17, 'bold')
s.ar(576, 350, 576, 245, RED, 3); lab(s, 594, 290, 'Discharge', RED, 'start', 17, 'bold'); lab(s, 594, 314, 'current', RED, 'start', 17, 'bold')
s.ar(204, 290, 204, 430, RED, 3)
# quiet out
s.ln(390, 159, 620, 159, A2, 2.5)
s.pl([(470, 159), (500, 159), (510, 128), (522, 159), (560, 159)], RED, 3, False)
lab(s, 512, 118, 'Glitch', RED, 'middle', 17, 'bold')
s.box(620, 129, 160, 60, ['Receiver', 'misreads'], '#fff1f2', RED, size=17)
# V arrow
s.ln(100, 280, 200, 280, GREY, 1.5, '4 4')
s.ar(100, 365, 100, 284, INK); s.ar(100, 365, 100, 446, INK)
lab(s, 88, 372, 'V', INK, 'end', 20, 'bold')
s.box(30, 500, 750, 60, ['V = L × di/dt lifts the die ground above the board ground,', 'so a quiet low output can briefly look high'], A, A2, '#ffffff', 17, False)
fig(slug, 'ground-bounce-ic-package-inductance-diagram',
    'Ground bounce diagram with switching current through package inductance lifting the IC die ground',
    'Diagram by Instrumentation Blog of switching current from a load capacitance flowing through bond wire, pin and via inductance, lifting the die ground and glitching a quiet output.',
    'What Is Ground Bounce?', s.svg())

s = S(600, 'Flowchart of how simultaneous switching current creates ground bounce and when to apply fixes')
s.head('How Switching Current Creates Ground Bounce', A2)
X, W = 30, 380
chain = [['1. Output switches low', 'load capacitance discharges'], ['2. Current spike', 'sharp di/dt through ground pin'],
         ['3. Inductive voltage', 'V = L × di/dt on the pin'], ['4. Die ground rises', 'internal reference shifts'],
         ['5. Quiet outputs move', 'other low outputs glitch']]
for i, c in enumerate(chain):
    y = 58 + i * 78
    s.box(X, y, W, 60, c, L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 4: s.ar(220, y + 60, 220, y + 78)
s.ar(220, 430, 220, 446)
s.dia(220, 496, 330, 100, ['Near the input low', 'threshold, 0.8 V?'], '#fff7e6', A2, 17)
s.ar(385, 496, 470, 496, RED); lab(s, 428, 486, 'Yes', RED, 'middle', 17, 'bold')
lab(s, 220, 570, 'No: keep margin, often under 0.4 V', GREEN, 'middle', 17, 'bold')
s.box(470, 300, 310, 280, ['Apply layout fixes', 'Decouple close', 'Solid ground plane', 'Many ground vias', 'Slower edges', 'Stagger switching', 'Low inductance package', 'Reduce load capacitance'], '#fff1f2', RED, size=17)
s.box(470, 58, 310, 200, ['Ringing follows', 'the jump as L', 'resonates with load', 'and package', 'capacitance'], '#ffffff', A2, size=17)
fig(slug, 'ground-bounce-switching-current-flowchart',
    'Ground bounce cause and fix flowchart from output switching and current spike to layout fixes',
    'Diagram by Instrumentation Blog of the chain from an output switching low to a current spike, L di/dt voltage, a rising die ground and glitches, then the seven layout fixes.',
    'How Switching Current Creates the Bounce', s.svg())

s = S(540, 'Simultaneous switching noise formula with 0.8 V worked example and effect of edge time and output count')
s.head('Ground Bounce Formula: Simultaneous Switching Noise', A2)
card(s, 25, 60, 360, ['V = N × L × ΔI ÷ Δt', '*Worked example', 'N = 8 outputs', 'L = 5 nH, ΔI = 20 mA', 'Δt = 1 ns', '8 × 5 nH × 0.02 A ÷ 1 ns', '*Bounce ≈ 0.8 V'], A2, L, 17, 34, 'Formula')
bx, sc = 420, 160
cases = [('8 outputs, 1 ns edge', 0.8), ('8 outputs, 0.5 ns edge', 1.6), ('4 outputs, 1 ns edge', 0.4)]
for i, (t, v) in enumerate(cases):
    y = 92 + i * 100
    lab(s, bx, y, t, INK, 'start', 17, 'bold')
    rect(s, bx, y + 12, sc * v, 34, RED if v > 0.8 else A, A2, 1, 4)
    lab(s, bx + sc * v + 10, y + 36, f'{v:g} V', A2, 'start', 18, 'bold')
for i in range(3): s.ln(bx + sc * 0.8, 92 + i * 100 + 6, bx + sc * 0.8, 92 + i * 100 + 52, GREY, 2, '6 4')
s.ln(bx + sc * 0.8, 360, bx + sc * 0.8, 390, GREY, 2, '6 4')
lab(s, bx + sc * 0.8, 412, 'Input low threshold, about 0.8 V', GREY, 'middle', 17, 'bold')
s.box(25, 448, 750, 70, ['Halving the edge time doubles the bounce;', 'fewer outputs switching together reduce it'], A, A2, '#ffffff', 17, False)
fig(slug, 'ground-bounce-simultaneous-switching-noise-formula-infographic',
    'Simultaneous switching noise formula with 8 outputs, 5 nH, 1 ns and 0.8 V bounce',
    'Diagram by Instrumentation Blog of the ground bounce formula V equals N times L times current change over edge time, giving 0.8 V and 1.6 V when the edge halves.',
    'Simultaneous Switching Noise Formula', s.svg())

# ================= 7. Ammonia analyzer =================
slug = 'ammonia-analyzer-water-wastewater'
A, A2, L = '#047857', '#064e3b', '#ecfdf5'

s = S(580, 'Ammonia based aeration control loop with ammonium probe, DO controller, air valve and blower')
s.head('Ammonia Analyzer Aeration Control Loop (ABAC)', A2)
s.box(30, 66, 210, 74, ['Ammonia controller', 'target 1 to 5 mg/l'], L, A2, size=17)
s.box(330, 66, 200, 74, ['DO controller', 'inner loop'], L, A2, size=17)
s.ar(240, 103, 330, 103, A2); lab(s, 285, 92, 'DO SP', A2, 'middle', 17, 'bold')
rect(s, 40, 240, 460, 230, '#dbeafe', GREY, 0, 0); rect(s, 40, 220, 460, 250, 'none', GREY, 4, 0)
lab(s, 270, 288, 'Aeration tank', '#1e40af', 'middle', 18, 'bold')
for x, nm, c in [(135, 'NH4 N probe', A), (420, 'DO sensor', '#1d4ed8')]:
    rect(s, x - 7, 180, 14, 150, c, A2, 1.5, 4)
    s.ar(x, 180, x, 140, A2)
for x, y, t in [(150, 320, 'NH4 N'), (150, 344, 'probe'), (395, 320, 'DO'), (395, 344, 'sensor')]:
    lab(s, x, y, t, A2, 'start' if x < 300 else 'end', 17, 'bold')
s.pl([(690, 480), (690, 200), (470, 200), (470, 450), (80, 450)], '#475569', 5, False)
for x in range(100, 460, 60):
    s.raw(f'<ellipse cx="{x}" cy="450" rx="16" ry="6" fill="#ffffff" stroke="#475569" stroke-width="2"/>')
    for k in range(3): circ(s, x - 6 + k * 6, 430 - k * 14, 3.5, '#ffffff', '#1e40af', 1.2)
valve_v(s, 690, 380, A2)
lab(s, 676, 386, 'Air valve', A2, 'end', 17, 'bold')
s.pl([(530, 103), (745, 103), (745, 380), (702, 380)], A2, 2, True, '6 4')
s.box(610, 480, 160, 70, ['Blower', 'with VFD'], L, A2, size=17)
s.box(40, 495, 540, 64, ['Brockton ABAC basins: about 45 % less energy', 'per MGD than a fixed 2.5 mg/l DO setpoint'], '#ffffff', A2, size=17, bold_first=False)
fig(slug, 'ammonia-analyzer-aeration-control-loop-diagram',
    'Ammonia analyzer aeration control loop with ammonium probe, DO controller, air valve and blower',
    'Diagram by Instrumentation Blog of ammonia based aeration control, where the ammonium probe sets the DO setpoint and the DO loop trims the air valve and VFD blower.',
    'How an Ammonia Analyzer Controls Aeration', s.svg())

s = S(545, 'Ammonia analyzer maintenance routine flowchart with cleaning, grab sample check, offset and calibration')
s.head('Ammonia Analyzer Maintenance Routine Flowchart', A2)
X, W = 30, 380
s.box(X, 58, W, 60, ['1. Clean the membrane', 'air blast or brush on a timed cycle'], L, A2, size=17)
s.ar(220, 118, 220, 140)
s.box(X, 140, W, 60, ['2. Compare with a filtered', 'grab sample each month'], L, A2, size=17)
s.ar(220, 200, 220, 220)
s.dia(220, 268, 300, 92, ['Error', 'consistent?'], '#fff7e6', A2, 17)
s.ar(370, 268, 470, 268, GREEN); lab(s, 420, 258, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(470, 236, 310, 64, ['3. Apply a one point', 'offset'], L, A2, size=17)
s.ar(220, 314, 220, 340); lab(s, 234, 334, 'No', RED, 'start', 17, 'bold')
s.dia(220, 388, 300, 92, ['ISE slope', 'dropped?'], '#fff7e6', A2, 17)
s.ar(370, 388, 470, 388, GREEN); lab(s, 420, 378, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(470, 356, 310, 64, ['5. Replace the ISE', 'membrane cap'], L, A2, size=17)
s.ar(625, 420, 625, 450)
s.box(470, 450, 310, 64, ['4. Full two point', 'calibration'], L, A2, size=17)
s.ar(220, 434, 220, 460); lab(s, 234, 454, 'No', RED, 'start', 17, 'bold')
s.box(X, 460, W, 64, ['Keep the timed cleaning and', 'monthly grab sample checks'], '#ffffff', A2, size=17, bold_first=False)
s.box(470, 66, 310, 130, ['6. Colorimetric panels', 'Top up reagents', 'before they expire'], '#ffffff', A2, size=17)
fig(slug, 'ammonia-analyzer-maintenance-routine-flowchart',
    'Ammonia analyzer maintenance flowchart with membrane cleaning, grab sample check, offset and two point calibration',
    'Diagram by Instrumentation Blog of the ammonia analyzer maintenance routine: clean, compare with a monthly grab sample, apply an offset, replace caps and run a two point calibration.',
    'Ammonia Analyzer Maintenance Routine', s.svg())

s = S(560, 'Free ammonia from total ammonia nitrogen formula with pH 7.5 and pH 8.5 examples')
s.head('Free Ammonia From TAN: Formula and pH Effect', A2)
card(s, 25, 60, 380, ['pKa = 0.09018 +', '2729.92 ÷ (T °C + 273.15)', 'f = 1 ÷ (1 + 10^(pKa minus pH))', '*TAN 20 mg/l, pH 7.5, 25 °C', 'pKa = 9.246, f = 0.0176', 'NH3 = 20 × 0.0176 × 17 ÷ 14', '*Free NH3 = 0.43 mg/l'], A2, L, 17, 34, 'Formula')
bx, sc = 440, 300 / 5
lab(s, 600, 88, 'Free NH3 at TAN 20 mg/l', A2, 'middle', 19, 'bold')
for i, (t, v, c) in enumerate([('pH 7.5', 0.43, A), ('pH 8.5', 3.7, RED)]):
    y = 130 + i * 110
    lab(s, bx, y, t + ', 25 °C', INK, 'start', 17, 'bold')
    rect(s, bx, y + 12, sc * v, 38, c, A2, 1, 4)
    if v > 1: lab(s, bx + sc * v - 10, y + 38, f'about {v:g} mg/l', '#ffffff', 'end', 17, 'bold')
    else: lab(s, bx + sc * v + 10, y + 38, f'{v:g} mg/l', A2, 'start', 17, 'bold')
s.ln(bx + 300, 112, bx + 300, 360, GREY, 2, '6 4')
lab(s, bx + 300, 382, 'Free ammonia limit 5 mg/l', GREY, 'end', 17, 'bold')
s.box(25, 420, 750, 116, ['Second example: nitrification oxygen', '10 MLD × 30 mg/l = 300 kg N per day', '300 × 4.57 g O2 per g N = 1371 kg O2 per day'], A, A2, '#ffffff', 17)
fig(slug, 'ammonia-analyzer-free-ammonia-formula-infographic',
    'Free ammonia from total ammonia nitrogen formula with pH 7.5 giving 0.43 mg/l and pH 8.5',
    'Diagram by Instrumentation Blog of converting an ammonia analyzer TAN reading of 20 mg/l to free NH3, 0.43 mg/l at pH 7.5 and about 3.7 mg/l at pH 8.5.',
    'Free Ammonia From Total Ammonia Nitrogen', s.svg())

# ================= 8. Transformer differential protection =================
slug = 'transformer-differential-protection-87t'
A, A2, L = '#1d4ed8', '#1e3a8a', '#eff6ff'

s = S(570, 'Transformer differential protection 87T with HV and LV CTs, protected zone, relay and fault locations')
s.head('Transformer Differential Protection 87T Scheme', A2)
rect(s, 190, 120, 420, 170, '#f8fafc', A, 2, 8, '8 6')
lab(s, 400, 145, 'Protected zone', A, 'middle', 17, 'bold')
s.ln(40, 210, 335, 210, INK, 3); s.ln(465, 210, 760, 210, INK, 3)
circ(s, 375, 210, 42, 'none', INK, 3); circ(s, 425, 210, 42, 'none', INK, 3)
for x, t in [(210, 'HV CT'), (590, 'LV CT')]:
    s.raw(f'<ellipse cx="{x}" cy="210" rx="9" ry="22" fill="#ffffff" stroke="{A}" stroke-width="3"/>')
    lab(s, x, 108, t, A2, 'middle', 17, 'bold')
s.ar(70, 190, 150, 190, A); lab(s, 110, 180, 'I in', A, 'middle', 17, 'bold')
s.ar(650, 190, 730, 190, A); lab(s, 690, 180, 'I out', A, 'middle', 17, 'bold')
s.pl([(210, 232), (210, 400), (280, 400)], A, 2, False); s.pl([(590, 232), (590, 400), (520, 400)], A, 2, False)
s.box(280, 365, 240, 70, ['87T relay', 'Id = I in minus I out'], L, A2, size=17)
for x, n in [(520, 'F1'), (720, 'F2')]:
    poly(s, [(x - 6, 222), (x + 6, 238), (x - 2, 240), (x + 8, 262), (x - 10, 238), (x - 2, 236)], RED, RED, 1)
    lab(s, x + 14, 262, n, RED, 'start', 17, 'bold')
s.box(30, 465, 360, 80, ['F1 internal fault', 'Id large: trips instantly'], '#fff1f2', RED, size=17)
s.box(410, 465, 360, 80, ['F2 external fault', 'I in equals I out: stable'], '#ecfdf5', GREEN, size=17)
fig(slug, 'differential-protection-87t-transformer-scheme-diagram',
    'Transformer differential protection 87T diagram with HV and LV CTs, protected zone and relay',
    'Diagram by Instrumentation Blog of a transformer differential protection zone between HV and LV CTs, where an internal fault trips the 87T relay and an external fault leaves it stable.',
    'What Is Differential Protection?', s.svg())

s = S(600, 'Biased differential relay decision flowchart with high set, harmonic blocking and bias slope check')
s.head('Biased Differential Relay Decision Flowchart', A2)
X, W, cx = 30, 380, 220
s.box(X, 54, W, 58, ['Measure HV and LV CT currents,', 'correct CT ratio and vector shift'], L, A2, size=17)
s.ar(cx, 112, cx, 126)
s.box(X, 126, W, 58, ['Id = I in minus I out', 'Ibias = (I in + I out) ÷ 2'], L, A2, size=17)
ds = [(232, ['Id above the', 'high set?'], ['Trip instantly,', 'harmonics ignored'], RED),
      (324, ['2nd harmonic', 'over 10 to 15 %?'], ['Block: magnetizing', 'inrush'], '#b45309'),
      (416, ['5th harmonic', 'over about 35 %?'], ['Block:', 'overexcitation'], '#b45309'),
      (508, ['Id over pickup and', 'slope × Ibias?'], ['Trip: internal fault'], RED)]
s.ar(cx, 184, cx, 194)
for i, (cy, q, r, c) in enumerate(ds):
    s.dia(cx, cy, 320, 76, q, '#fff7e6', A2, 17)
    s.ar(cx + 160, cy, 470, cy, c); lab(s, 425, cy - 10, 'Yes', c, 'middle', 17, 'bold')
    s.box(470, cy - 32, 310, 64, r, '#fff1f2' if c == RED else '#fffbeb', c, size=17)
    if i < 3: s.ar(cx, cy + 38, cx, ds[i + 1][0] - 38); lab(s, cx + 12, cy + 56, 'No', GREEN, 'start', 17, 'bold')
lab(s, cx, 572, 'No: stable, no trip', GREEN, 'middle', 17, 'bold'); s.ar(cx, 546, cx, 556, GREEN)
fig(slug, 'differential-protection-biased-relay-flowchart',
    'Biased differential relay flowchart with high set trip, second and fifth harmonic blocking and slope check',
    'Diagram by Instrumentation Blog of the 87T relay logic: compensate CT currents, compute Id and Ibias, trip on high set, block inrush and overexcitation, then check the bias slope.',
    'How the Biased Differential Relay Works', s.svg())

s = S(570, 'Differential protection bias characteristic with 0.3 pu pickup, 25 percent slope and two worked fault points')
s.head('Differential Protection Bias Characteristic Example', A2)
ox, oy, k = 90, 470, 30
pts = [(0, 0.3), (1.2, 0.3), (12, 3.0)]
P = lambda b, d: (ox + b * k, oy - d * k)
poly(s, [P(0, 0.3), P(1.2, 0.3), P(12, 3), P(12, 12), P(0, 12)], '#fee2e2', '#fee2e2', 0)
s.pl([P(*p) for p in pts], RED, 3.5, False)
s.ln(ox, oy, ox + 12 * k + 10, oy, GREY, 2.5); s.ln(ox, oy, ox, oy - 12 * k - 10, GREY, 2.5)
for v in (0, 3, 6, 9, 12):
    x, y = P(v, 0); s.ln(x, oy, x, oy + 6, GREY, 2); lab(s, x, oy + 26, str(v), INK, 'middle', 17)
    x, y = P(0, v); s.ln(ox - 6, y, ox, y, GREY, 2); lab(s, ox - 10, y + 6, str(v), INK, 'end', 17)
lab(s, ox + 6 * k, oy + 54, 'Ibias, pu', INK, 'middle', 17, 'bold')
lab(s, 30, 84, 'Id, pu', INK, 'start', 17, 'bold')
lab(s, 200, 300, 'Trip region', RED, 'middle', 19, 'bold')
lab(s, 330, 380, 'Slope 25 %', RED, 'end', 17, 'bold')
for (b, d, n, c) in [(9.6, 0.8, '1', GREEN), (5, 10, '2', RED)]:
    x, y = P(b, d); circ(s, x, y, 8, c, '#ffffff', 2); num(s, x + 22, y - 20, n, c, 13)
card(s, 485, 62, 295, ['Id = I in minus I out', 'Ibias = (I in + I out) ÷ 2', 'Pickup 0.3 pu, slope 25 %', '*1 External: 10 in, 9.2 out', 'Id 0.8, limit 2.4: stable', '*2 Internal: 10 in, 0 out', 'Id 10, limit 1.25: trip'], A2, L, 17, 34, 'Worked examples')
fig(slug, 'differential-protection-bias-characteristic-infographic',
    'Differential protection bias characteristic with pickup, 25 percent slope, stable external and tripping internal fault',
    'Diagram by Instrumentation Blog of the 87T bias characteristic with 0.3 pu pickup and 25 percent slope, plotting a stable external fault and a tripping internal fault.',
    'Differential Protection Formula With Worked Examples', s.svg())

# ================= 9. OLTC =================
slug = 'on-load-tap-changer-oltc'
A, A2, L = '#0f766e', '#134e4a', '#f0fdfa'

s = S(580, 'On load tap changer parts: tap winding, tap selector, diverter switch, transition resistors and motor drive')
s.head('On Load Tap Changer Parts and Connections', A2)
def coil(s, x, y1, n, c):
    s.raw(f'<path d="M{x} {y1} ' + ' '.join('a11 11 0 0 1 0 22' for _ in range(n)) + f'" fill="none" stroke="{c}" stroke-width="2.5"/>')
coil(s, 80, 70, 7, A2); lab(s, 104, 140, 'HV', A2, 'start', 17, 'bold'); lab(s, 104, 164, 'winding', A2, 'start', 17, 'bold')
s.ln(80, 224, 80, 270, A2, 2.5)
tys = [280, 325, 370, 415, 460]
s.ln(80, 270, 80, 460, A, 4)
for i, y in enumerate(tys):
    s.ln(80, y, 200, y, A, 2); dot(s, 200, y, A2, 6); lab(s, 150, y - 8, f'Tap {i + 1}', A2, 'middle', 17)
dot(s, 262, 350, A2, 6); dot(s, 262, 400, A2, 6)
s.ln(262, 350, 200, 325, A2, 3); s.ln(262, 400, 200, 370, '#b45309', 3, '7 4')
num(s, 240, 300, 1, A)
rect(s, 300, 310, 150, 130, L, A2, 2, 8)
for y in (350, 400):
    s.ln(262, y, 315, y, A2, 2.5)
    s.pl([(315, y), (322, y - 9), (334, y + 9), (346, y - 9), (358, y + 9), (370, y - 9), (377, y)], A2, 2, False)
    s.ln(377, y, 410, y, A2, 2.5)
s.ln(410, 350, 410, 400, A2, 2.5); dot(s, 410, 375, A2); s.ln(410, 375, 470, 375, A2, 3)
num(s, 300, 310, 2, A); num(s, 346, 428, 3, A)
s.box(300, 140, 150, 80, ['Motor', 'drive'], '#ffffff', A2, size=17)
num(s, 300, 140, 4, A)
s.ln(375, 220, 375, 310, GREY, 2, '6 4'); s.pl([(300, 180), (262, 180), (262, 344)], GREY, 2, False, '6 4')
lab(s, 375, 490, 'Load current out', A2, 'middle', 17, 'bold'); s.pl([(470, 375), (470, 465), (375, 465)], A2, 3, False)
items = [('Tap selector', 'preselects the next tap'), ('Diverter switch', 'transfers load current'), ('Transition resistors', 'limit circulating current'), ('Motor drive unit', 'steps with interlocks')]
for i, (a, b) in enumerate(items):
    y = 74 + i * 82
    num(s, 520, y + 10, i + 1, A)
    lab(s, 545, y + 6, a, INK, 'start', 17, 'bold'); lab(s, 545, y + 30, b, INK, 'start', 17)
s.box(505, 420, 275, 90, ['Load current is', 'never interrupted'], A, A2, '#ffffff', 17)
lab(s, 40, 540, 'Dashed arm: next tap preselected with no current', GREY, 'start', 17)
fig(slug, 'on-load-tap-changer-parts-diagram',
    'On load tap changer parts diagram with tap winding, selector, diverter switch, resistors and motor drive',
    'Diagram by Instrumentation Blog of an OLTC where the tap selector preselects the next tap and the diverter switch moves load current through transition resistors without interruption.',
    '4 Vital Parts of the Tap Changer', s.svg())

s = S(590, 'Automatic voltage regulator control flowchart for an on load tap changer with deadband and time delay')
s.head('OLTC Automatic Voltage Regulator Control Flow', A2)
X, W, cx = 30, 380, 220
s.box(X, 56, W, 60, ['VT measures secondary voltage,', 'AVR compares with the set point'], L, A2, size=17)
s.ar(cx, 116, cx, 136)
s.dia(cx, 182, 320, 92, ['Error outside', 'deadband?'], '#fff7e6', A2, 17)
s.ar(cx, 228, cx, 256); lab(s, cx + 12, 248, 'Yes', GREEN, 'start', 17, 'bold')
s.dia(cx, 302, 320, 92, ['Still outside after', 'the time delay?'], '#fff7e6', A2, 17)
for cy in (182, 302):
    s.ar(cx + 160, cy, 480, cy, RED); lab(s, 430, cy - 10, 'No', RED, 'middle', 17, 'bold')
s.box(480, 150, 300, 184, ['Hold the tap', 'Delay stops hunting', 'on short voltage', 'swings'], '#fff1f2', RED, size=17)
s.pl([(630, 150), (630, 86), (412, 86)], RED, 2)
s.ar(cx, 348, cx, 370); lab(s, cx + 12, 364, 'Yes', GREEN, 'start', 17, 'bold')
s.box(X, 370, W, 56, ['Raise or lower command'], L, A2, size=17)
s.ar(cx, 426, cx, 442)
s.box(X, 442, W, 56, ['Selector preselects, diverter', 'transfers the load'], L, A2, size=17)
s.ar(cx, 498, cx, 514)
s.box(X, 514, W, 56, ['New tap carries load,', 'position counter updated'], L, A2, size=17)
s.box(480, 380, 300, 90, ['Deadband slightly larger', 'than half a tap step'], '#ffffff', A2, size=17, bold_first=False)
s.box(480, 484, 300, 86, ['Line drop compensation', 'raises set point with load'], '#ffffff', A2, size=17, bold_first=False)
fig(slug, 'on-load-tap-changer-avr-control-flowchart',
    'On load tap changer AVR control flowchart with deadband, time delay and raise or lower command',
    'Diagram by Instrumentation Blog of automatic voltage regulator control of an OLTC: compare the VT voltage with the set point, wait out the deadband and delay, then step the tap.',
    'Automatic Voltage Regulator Control', s.svg())

s = S(570, 'On load tap changer tap step calculation for a 33 kV to 11 kV transformer with 95 percent supply')
s.head('OLTC Tap Step Calculation Worked Example', A2)
card(s, 25, 60, 395, ['V2 = V1 × (N2 ÷ N1)', 'Steps = Required change ÷ Step size', '*33 kV to 11 kV transformer', 'Supply 95 % = 31.35 kV', 'Secondary = 10.45 kV', 'Raise = 11 ÷ 10.45 = 1.0526', 'Steps = 5.26 ÷ 1.25 ≈ 4', '*Result about 10.98 kV'], A2, L, 17, 34, 'Tap step formula')
base, top = 460, 110
kv = lambda v: base - (v - 10.0) * (base - top) / 1.2
for x, v, t, c in [(470, 10.45, 'Before', RED), (580, 10.98, 'After 4 steps', A), (690, 11.0, 'Target', A2)]:
    rect(s, x, kv(v), 80, base - kv(v), c, A2, 1, 4)
    lab(s, x + 40, kv(v) - 10, f'{v:.2f} kV', A2, 'middle', 17, 'bold')
for x, t in [(510, 'Before'), (620, '4 steps'), (730, 'Target')]: lab(s, x, base + 26, t, INK, 'middle', 17, 'bold')
s.ln(455, base, 785, base, GREY, 2.5)
lab(s, 620, base + 54, 'Bar axis starts at 10 kV', GREY, 'middle', 17)
s.box(25, 410, 395, 120, ['Whole steps leave a small', 'error, so the AVR deadband', 'is slightly over half a step'], '#ffffff', A2, size=17, bold_first=False)
fig(slug, 'on-load-tap-changer-tap-step-calculation-infographic',
    'On load tap changer tap step calculation raising 10.45 kV to 10.98 kV in 4 steps',
    'Diagram by Instrumentation Blog of the tap step worked example for a 33 to 11 kV transformer at 95 percent supply, raising 10.45 kV to about 10.98 kV with four 1.25 percent steps.',
    'Tap Step Formula With a Worked Example', s.svg())

# ================= 10. Battery sizing =================
slug = 'substation-battery-sizing-ieee-485'
A, A2, L = '#9f1239', '#881337', '#fff1f2'

s = S(560, 'Substation DC system with charger, 53 cell 110 V battery and continuous, non continuous and momentary loads')
s.head('Substation Battery Sizing: DC System and Load Classes', A2)
s.box(40, 70, 170, 76, ['Charger', 'AC input'], '#ffffff', A2, size=17)
s.ln(125, 146, 125, 230, A2, 2.5); dot(s, 125, 230, A2)
s.ln(125, 230, 760, 230, A2, 6); lab(s, 760, 218, '110 V DC bus', A2, 'end', 17, 'bold')
rect(s, 40, 290, 170, 130, L, A2, 2, 8)
s.ln(125, 230, 125, 290, A2, 2.5)
for i in range(4):
    x = 62 + i * 34
    s.ln(x, 318, x, 358, A2, 3); s.ln(x + 12, 328, x + 12, 348, A2, 5)
    if i < 3: s.ln(x + 12, 338, x + 34, 338, A2, 1.5)
lab(s, 125, 388, '53 cells', A2, 'middle', 17, 'bold'); lab(s, 125, 410, 'lead acid', A2, 'middle', 17)
loads = [(260, ['Continuous', 'relays, SCADA', 'RTUs, lamps'], '#ffffff'), (440, ['Non continuous', 'emergency', 'lights, pumps'], '#ffffff'), (620, ['Momentary', 'trip and close', 'coils, 1 min'], L)]
for x, t, f in loads:
    s.ln(x + 75, 230, x + 75, 290, A2, 2.5); dot(s, x + 75, 230, A2)
    s.box(x, 290, 150, 110, t, f, A2, size=17)
s.box(40, 450, 740, 86, ['When the charger loses AC, the battery alone holds the bus', 'down to 93.5 V, that is 1.76 V per cell for 53 cells'], A, A2, '#ffffff', 17, False)
fig(slug, 'battery-sizing-substation-dc-system-load-classes-diagram',
    'Battery sizing diagram of a substation DC system with charger, 53 cell battery and load classes',
    'Diagram by Instrumentation Blog of a 110 V substation DC bus fed by a charger and a 53 cell battery, with continuous, non continuous and momentary trip coil loads.',
    'Load Classes for Battery Sizing', s.svg())

s = S(600, 'Seven steps of substation battery sizing with IEEE 485 including cell count and correction factors')
s.head('IEEE 485 Battery Sizing: 7 Steps Flowchart', A2)
X, W = 30, 380
st = [['1. List the DC loads', 'current, start time, duration'], ['2. Draw the duty cycle', 'periods of constant current'],
      ['3. Fix the cell count', 'max bus voltage ÷ charge V'], ['4. Choose the end voltage', 'min bus voltage ÷ cells'],
      ['5. Size each section', 'load current × Kt factors'], ['6. Apply corrections', 'temperature, margin, aging'],
      ['7. Select the cell', 'next larger standard size']]
for i, t in enumerate(st):
    y = 56 + i * 76
    s.box(X, y, W, 58, t, L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 6: s.ar(220, y + 58, 220, y + 76)
s.pl([(410, 56 + 6 * 76 + 29), (445, 56 + 6 * 76 + 29), (445, 56 + 4 * 76 + 29), (414, 56 + 4 * 76 + 29)], RED, 2)
lab(s, 455, 56 + 5 * 76 + 36, 'Iterate if Kt changes', RED, 'start', 17, 'bold')
s.box(480, 56 + 2 * 76, 300, 58, ['121 ÷ 2.25 = 53.8,', 'use 53 cells'], '#ffffff', A2, size=17, bold_first=False)
s.box(480, 56 + 3 * 76, 300, 58, ['93.5 ÷ 53 = 1.76 V', 'per cell'], '#ffffff', A2, size=17, bold_first=False)
s.box(480, 56, 300, 120, ['110 V DC example', 'Max bus 121 V', 'Min bus 93.5 V'], '#ffffff', A2, size=17)
fig(slug, 'battery-sizing-ieee-485-7-steps-flowchart',
    'IEEE 485 battery sizing steps flowchart with duty cycle, cell count, end voltage and correction factors',
    'Diagram by Instrumentation Blog of the seven IEEE 485 battery sizing steps, from listing DC loads and drawing the duty cycle to fixing 53 cells and selecting the cell.',
    '7 Proven Steps of Battery Sizing With IEEE 485', s.svg())

s = S(600, 'Two section battery duty cycle of 100 A for 1 minute then 40 A to 120 minutes with sizing table')
s.head('Battery Sizing Worked Example: Two Section Duty Cycle', A2)
ox, oy = 90, 320
s.ln(ox, oy, 420, oy, GREY, 2.5); s.ln(ox, oy, ox, 80, GREY, 2.5)
s.pl([(ox, oy), (ox, oy - 200), (ox + 50, oy - 200), (ox + 50, oy - 80), (ox + 310, oy - 80), (ox + 310, oy)], A, 3, False, None, '#ffe4e6')
for y, t in [(oy - 200, '100 A'), (oy - 80, '40 A')]:
    s.ln(ox - 6, y, ox, y, GREY, 2); lab(s, ox - 10, y + 6, t, INK, 'end', 17, 'bold')
for x, t in [(ox, '0'), (ox + 50, '1 min'), (ox + 310, '120 min')]:
    s.ln(x, oy, x, oy + 6, GREY, 2); lab(s, x, oy + 26, t, INK, 'middle', 17)
lab(s, 270, 280, 'S2 covers 0 to 120 min', A2, 'middle', 17, 'bold')
lab(s, 160, 96, 'First minute not to scale', GREY, 'start', 17)
card(s, 450, 62, 330, ['Largest: Section 2', '108.6 Ah', '× 1.11 temperature', '× 1.10 design margin', '× 1.25 aging', '*= 165.75 Ah', '*Choose a 200 Ah cell'], A2, L, 17, 33, 'Corrected size')
table(s, 25, 380, [(220, 'Section'), (310, 'Calculation'), (220, 'Result')],
      [('Section 1, 1 min', '100 × 0.625', '62.5 Ah'), ('S2, period 1', '100 × 2.70', '270.0 Ah'),
       ('S2, period 2', '(40 minus 100) × 2.69', 'minus 161.4 Ah'), ('Section 2 total', '270.0 minus 161.4', '108.6 Ah')], A, A2, L, 40, 17)
fig(slug, 'battery-sizing-two-section-duty-cycle-infographic',
    'Battery sizing two section duty cycle with 100 A first minute and 165.75 Ah result',
    'Diagram by Instrumentation Blog of the IEEE 485 two section example: 100 A for one minute then 40 A to 120 minutes, Section 2 at 108.6 Ah corrected to 165.75 Ah.',
    'Second Worked Example: Two Section Duty Cycle', s.svg())
main()
