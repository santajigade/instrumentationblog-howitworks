import sys, math; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'
RED = '#dc2626'
GREEN = '#15803d'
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
def lab(s, x, y, t, c=INK, anchor='middle', size=17, w='normal'): s.t(x, y, t, size, c, w, anchor)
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
def card(s, x, y, w, lines, A2, L, size=18, lh=32, title=None):
    h = lh * len(lines) + (54 if title else 28)
    rect(s, x, y, w, h, L, A2, 2.5, 12)
    yy = y + 30
    if title:
        lab(s, x + w / 2, yy, title, A2, 'middle', 19, 'bold'); yy += 38
    for ln in lines:
        bold = ln.startswith('*'); ln = ln.lstrip('*')
        if len(ln) * 0.55 * size > w - 16: WARN.append(f'card overflow {ln!r}')
        lab(s, x + w / 2, yy, ln, A2 if bold else INK, 'middle', size, 'bold' if bold else 'normal'); yy += lh
    return y + h
def valve_v(s, x, y, c=INK):
    s.raw(f'<polygon points="{x-10},{y-13} {x+10},{y-13} {x},{y}" fill="#ffffff" stroke="{c}" stroke-width="2"/>')
    s.raw(f'<polygon points="{x-10},{y+13} {x+10},{y+13} {x},{y}" fill="#ffffff" stroke="{c}" stroke-width="2"/>')
def arc(s, cx, cy, r, a1, a2, c=INK, w=2.5, arrow=True, dash=None):
    x1, y1 = cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1))
    x2, y2 = cx + r * math.cos(math.radians(a2)), cy + r * math.sin(math.radians(a2))
    m = ' marker-end="url(#ah)"' if arrow else ''
    d = f' stroke-dasharray="{dash}"' if dash else ''
    s.raw(f'<path d="M{x1:.1f} {y1:.1f} A{r} {r} 0 0 1 {x2:.1f} {y2:.1f}" fill="none" stroke="{c}" stroke-width="{w}"{m}{d}/>')
def dim_h(s, x1, x2, y, c=INK):
    s.ar(x1 + (x2 - x1) / 2, y, x1 + 2, y, c, 2); s.ar(x1 + (x2 - x1) / 2, y, x2 - 2, y, c, 2)
    s.ln(x1, y - 10, x1, y + 10, c, 2); s.ln(x2, y - 10, x2, y + 10, c, 2)
def dim_v(s, x, y1, y2, c=INK):
    s.ar(x, y1 + (y2 - y1) / 2, x, y1 + 2, c, 2); s.ar(x, y1 + (y2 - y1) / 2, x, y2 - 2, c, 2)
    s.ln(x - 10, y1, x + 10, y1, c, 2); s.ln(x - 10, y2, x + 10, y2, c, 2)

# ================= 1. PLC diagnostic status bits =================
slug = 'plc-diagnostic-status-bits'
A, A2, L = '#4f46e5', '#312e81', '#eef2ff'

s = S(540, 'PLC diagnostic timer status bits EN, TT and DN timing diagram for a TON with 5000 ms preset')
s.head('PLC Diagnostic Timer Bits EN, TT and DN Timing', A2)
X0, PX = 170, 65
def tx(t): return X0 + PX * t
for t in (1, 6, 8):
    s.ln(tx(t), 62, tx(t), 440, GREY, 1.5, '5 4')
rows = [('Rung', 70, [(0, 0), (1, 1), (8, 0)]), ('EN', 140, [(0, 0), (1, 1), (8, 0)]),
        ('TT', 210, [(0, 0), (1, 1), (6, 0)]), ('DN', 280, [(0, 0), (6, 1), (8, 0)])]
for name, y0, ev in rows:
    lab(s, 30, y0 + 27, name, A2, 'start', 19, 'bold')
    pts = []; lev = 0
    for t, v in ev:
        yy = y0 + 40 - 40 * lev
        pts.append((tx(t), yy)); lev = v; pts.append((tx(t), y0 + 40 - 40 * lev))
    pts.append((tx(9), y0 + 40 - 40 * lev))
    s.pl(pts, A, 3.5, False)
lab(s, 30, 400, 'ACC', A2, 'start', 19, 'bold')
s.pl([(tx(0), 430), (tx(1), 430), (tx(6), 362), (tx(8), 362), (tx(8), 430), (tx(9), 430)], A2, 3.5, False)
lab(s, (tx(6) + tx(8)) / 2, 352, 'PRE 5000 ms', A2, 'middle', 17, 'bold')
s.ln(X0, 448, tx(9), 448, INK, 2)
for t in range(10):
    s.ln(tx(t), 442, tx(t), 454, INK, 2); lab(s, tx(t), 474, str(t), INK, 'middle', 17)
lab(s, 30, 474, 'Time, s', INK, 'start', 17, 'bold')
lab(s, tx(1), 504, 'Rung true', A2, 'middle', 17, 'bold')
lab(s, tx(6), 504, 'ACC = PRE', A2, 'middle', 17, 'bold')
lab(s, tx(8), 528, 'Rung false', A2, 'middle', 17, 'bold')
fig(slug, 'plc-diagnostic-timer-status-bits-en-tt-dn-timing-diagram',
    'PLC diagnostic timer bits timing diagram: EN, TT and DN with 5 s preset',
    'Diagram by Instrumentation Blog of TON timer status bits: EN follows the rung, TT is on while ACC counts up to the 5000 ms preset, then DN turns on.',
    'Timer Status Bits: EN, DN, TT', s.svg())

s = S(610, 'PLC fault capture rung flowchart with first scan bit, TON timer and DN bit latching a named fault')
s.head('PLC Diagnostic Fault Capture Rung Flowchart', A2)
X, W = 30, 360
s.box(X, 60, W, 56, ['1. PLC enters Run mode', 'firmware sets status bits'], L, A2, size=17)
s.ar(210, 116, 210, 134)
s.dia(210, 180, 300, 88, ['First scan bit', 'S2:1/15 on?'], '#fff7e6', A2, 17)
s.ar(360, 180, 448, 180); lab(s, 404, 170, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(450, 144, 330, 72, ['Initialise once: load', 'setpoints, clear counters'], '#ffffff', A, size=17)
s.pl([(615, 216), (615, 276), (392, 276)], A, 2)
s.ar(210, 224, 210, 246); lab(s, 222, 240, 'No', RED, 'start', 17, 'bold')
s.box(X, 248, W, 56, ['2. Motor output ON but', 'no running feedback'], L, A2, size=17)
s.ar(210, 304, 210, 322)
s.box(X, 324, W, 56, ['3. TON T4:0 starts,', 'PRE = 5000 ms'], L, A2, size=17)
s.ar(210, 380, 210, 394)
s.dia(210, 440, 300, 88, ['Feedback within', '5 s?'], '#fff7e6', A2, 17)
s.ar(360, 440, 448, 440); lab(s, 404, 430, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(450, 404, 330, 72, ['Rung goes false, timer', 'resets, no fault'], '#ecfdf5', GREEN, size=17)
s.ar(210, 484, 210, 506); lab(s, 222, 500, 'No', RED, 'start', 17, 'bold')
s.box(X, 508, W, 56, ['4. T4:0/DN fires, OTL', 'latches Motor_Start_Fault'], '#fff1f2', RED, size=17)
s.ar(390, 536, 448, 536)
s.box(450, 508, 330, 56, ['HMI shows a named', 'fault for the operator'], A, A2, '#ffffff', 17)
lab(s, 400, 594, 'Three rungs per supervised action, no extra field wiring', A2, 'middle', 17, 'bold')
fig(slug, 'plc-diagnostic-fault-capture-rung-first-scan-flowchart',
    'Flowchart of a PLC fault capture rung using first scan bit, TON timer and DN bit',
    'Diagram by Instrumentation Blog of a fault capture routine: the first scan bit initialises once, then a 5 s TON and its DN bit latch a named motor start fault.',
    'System Status Bits for Startup and Watchdog Use', s.svg())

s = S(540, 'PLC counter status bits CU, CD, DN, OV, UN and math status bits S:V, S:Z, S:N')
s.head('PLC Diagnostic Counter and Math Status Bits', A2)
table(s, 25, 60, [(80, 'Bit'), (330, 'Turns ON when'), (345, 'Fault detection use')],
      [['CU', 'CTU rung is true', 'Confirm count up pulses arrive'],
       ['CD', 'CTD rung is true', 'Confirm count down pulses arrive'],
       ['DN', 'ACC reaches PRE', 'Alarm or stop at target count'],
       ['OV', 'ACC above 32767 for INT', 'Latch a runaway counter fault'],
       ['UN', 'ACC below minus 32768', 'Detect CTD running past zero']], A, A2, L, 48, 17)
card(s, 25, 366, 240, ['Result exceeds range,', 'stored value is wrong'], A2, L, 17, 30, 'S:V Overflow')
card(s, 280, 366, 240, ['Result is zero, guard', 'DIV against zero'], A2, L, 17, 30, 'S:Z Zero')
card(s, 535, 366, 245, ['Result is negative, e.g.', 'negative flow or level'], A2, L, 17, 30, 'S:N Negative')
lab(s, 400, 520, 'Read math bits in the rung right after the math instruction', A2, 'middle', 17, 'bold')
fig(slug, 'plc-diagnostic-counter-math-status-bits-infographic',
    'PLC diagnostic counter bits CU, CD, DN, OV, UN and math bits S:V, S:Z, S:N',
    'Diagram by Instrumentation Blog of counter status bits with the INT limits 32767 and minus 32768, and the math overflow, zero and negative bits used for fault detection.',
    'Counter Status Bits: CU, CD, DN, OV, UN', s.svg())

# ================= 2. OT asset inventory =================
slug = 'ot-asset-inventory-ics-guide'
A, A2, L = '#059669', '#065f46', '#ecfdf5'

s = S(545, 'OT asset inventory discovery methods on a control network: passive span port, active query, project files and walkdown')
s.head('OT Asset Inventory Discovery Methods Diagram', A2)
s.box(30, 110, 230, 72, ['Passive monitor', 'listens, sends nothing'], L, A2, size=17)
s.box(340, 110, 170, 72, ['Network', 'switch'], A, A2, '#ffffff', 18)
s.box(580, 110, 200, 72, ['Active query', 'native protocol'], '#fff7ed', '#c2410c', size=17)
s.ar(338, 150, 264, 150, A2, 2.5); lab(s, 300, 138, 'span', A2, 'middle', 17, 'bold')
s.ar(578, 146, 514, 146, '#c2410c', 2.5, '6 4')
s.ln(425, 182, 425, 240, INK, 3); s.ln(130, 240, 640, 240, INK, 3)
for cx, ln in [(130, ['PLC', 'controller']), (300, ['HMI', 'panel']), (470, ['Engineering', 'laptop']), (640, ['Remote', 'modem'])]:
    s.ln(cx, 240, cx, 278, INK, 3)
    s.box(cx - 75, 280, 150, 64, ln, '#ffffff', A2, size=17)
s.ln(130, 344, 130, 408, GREY, 2.5, '8 5'); lab(s, 140, 382, 'serial', GREY, 'start', 17, 'bold')
s.box(30, 410, 200, 64, ['Serial device', 'not on Ethernet'], '#f3f4f6', GREY, size=17)
s.ar(470, 344, 470, 408, A2, 2.5)
s.box(385, 410, 170, 64, ['Project files', 'parsed for logic'], L, A2, size=17)
s.box(600, 410, 180, 64, ['Walkdown', 'reads nameplates'], '#fef9c3', '#a16207', size=17)
s.pl([(690, 474), (690, 500), (130, 500), (130, 477)], '#a16207', 2.5, True, '6 4')
lab(s, 400, 530, 'Walkdowns find offline and serial devices that tools miss', '#a16207', 'middle', 17, 'bold')
fig(slug, 'ot-asset-inventory-discovery-methods-network-diagram',
    'OT asset inventory discovery diagram with passive span port monitor, active query, project files and walkdown',
    'Diagram by Instrumentation Blog of four OT asset discovery methods: passive monitoring from a switch span port, tested native queries, project file parsing and physical walkdowns.',
    'Discovery Methods Compared', s.svg())

s = S(560, 'OT asset inventory five CISA steps flowchart: scope, identify, taxonomy, data management and lifecycle')
s.head('OT Asset Inventory: 5 CISA Steps Flowchart', A2)
steps = [('1. Define scope', ['Sites, zones and', 'system boundaries']),
         ('2. Identify assets', ['Walkdown plus', 'network discovery tools']),
         ('3. Build a taxonomy', ['Group by function,', 'criticality, Purdue level']),
         ('4. Manage the data', ['Store, secure and', 'reconcile the records']),
         ('5. Maintain the lifecycle', ['Update on every change,', 'review at least yearly'])]
for i, (t, note) in enumerate(steps):
    y = 60 + i * 88
    s.box(50, y, 380, 64, [t], A if i == 4 else L, A2, '#ffffff' if i == 4 else A2, 19)
    s.ln(430, y + 32, 478, y + 32, GREY, 2, '5 4')
    s.box(480, y, 300, 64, note, '#ffffff', A, size=17, bold_first=False)
    if i < 4: s.ar(240, y + 64, 240, y + 86)
s.pl([(50, 444), (24, 444), (24, 180), (48, 180)], A2, 2.5)
lab(s, 400, 534, 'Lifecycle loop: changes, replacements and disposals update the record', A2, 'middle', 17, 'bold')
fig(slug, 'ot-asset-inventory-cisa-5-steps-flowchart',
    'OT asset inventory flowchart of the five CISA steps from scope to lifecycle management',
    'Diagram by Instrumentation Blog of the five steps in the 2025 CISA asset inventory guidance, with lifecycle management feeding changes back into asset identification.',
    '5 Essential Steps From the CISA Guide', s.svg())

s = S(500, 'OT asset inventory coverage formula example with 680 of 850 assets and 102 of 120 critical assets')
s.head('OT Asset Inventory Coverage Formula Example', A2)
s.box(25, 56, 755, 80, ['Coverage = Inventoried ÷ Estimated total × 100', 'Critical coverage = Critical with full data ÷ Critical × 100'], L, A2, size=18)
for y, name, tot, val, pct, txt in [(184, 'All assets', '850 estimated', 680 / 850, '80', '680 of 850 = 80 percent'),
                                    (304, 'Critical', '120 critical', 102 / 120, '85', '102 of 120 = 85 percent')]:
    lab(s, 25, y + 30, name, A2, 'start', 19, 'bold')
    lab(s, 740, y - 8, tot, GREY, 'end', 17, 'bold')
    rect(s, 200, y, 540, 46, '#e5e7eb', GREY, 1.5, 6)
    rect(s, 200, y, 540 * val, 46, A, A2, 1.5, 6)
    lab(s, 200 + 540 * val / 2, y + 30, pct + ' percent', '#ffffff', 'middle', 18, 'bold')
    lab(s, 200, y + 72, txt, A2, 'start', 18, 'bold')
for i, ln in enumerate([['Critical first', 'aim for 100 percent'], ['Track quarterly', 'as security KPIs'], ['Estimates improve', 'as discovery grows']]):
    s.box(25 + i * 257, 410, 241, 70, ln, '#ffffff', A, size=17)
fig(slug, 'ot-asset-inventory-coverage-formula-infographic',
    'OT asset inventory coverage example: 680 of 850 assets at 80 percent, critical 85 percent',
    'Diagram by Instrumentation Blog of the inventory coverage formula: 680 of 850 estimated assets gives 80 percent and 102 of 120 critical assets gives 85 percent.',
    'Coverage Formula', s.svg())

# ================= 3. Gas analyzers =================
slug = 'gas-analyzers-explained'
A, A2, L = '#ea580c', '#9a3412', '#fff7ed'

s = S(500, 'Gas analyzers NDIR diagram with infrared source, sample cell, optical filter and detector')
s.head('Gas Analyzers: NDIR Infrared Sensor Diagram', A2)
circ(s, 90, 220, 30, '#fde68a', A2, 2.5)
for a in range(0, 360, 45):
    s.ln(90 + 36 * math.cos(math.radians(a)), 220 + 36 * math.sin(math.radians(a)), 90 + 46 * math.cos(math.radians(a)), 220 + 46 * math.sin(math.radians(a)), '#f59e0b', 2.5)
lab(s, 90, 296, 'IR source', A2, 'middle', 17, 'bold')
rect(s, 160, 180, 330, 80, L, A2, 2.5, 6)
s.ar(210, 122, 210, 178, INK, 2.5); lab(s, 210, 112, 'Gas in', INK, 'middle', 17, 'bold')
s.ar(440, 180, 440, 124, INK, 2.5); lab(s, 440, 112, 'Gas out', INK, 'middle', 17, 'bold')
for yy in (205, 220, 235):
    s.ln(140, yy, 516, yy, '#dc2626', 2, '10 6')
for x, y in [(250, 228), (300, 208), (350, 232), (400, 212)]:
    circ(s, x, y, 7, '#ffffff', A2, 2)
lab(s, 325, 296, 'Sample cell with target gas', A2, 'middle', 17, 'bold')
rect(s, 520, 170, 22, 100, '#c4b5fd', '#5b21b6', 2.5, 3)
lab(s, 531, 156, 'Optical filter', '#5b21b6', 'middle', 17, 'bold')
s.ln(542, 220, 568, 220, '#dc2626', 2, '10 6')
rect(s, 570, 185, 70, 70, '#e5e7eb', INK, 2.5, 6)
lab(s, 605, 296, 'Detector', A2, 'middle', 17, 'bold')
s.ar(640, 220, 680, 220, INK, 2.5)
s.box(682, 180, 100, 80, ['Signal', 'to CEMS'], A, A2, '#ffffff', 17)
s.box(25, 330, 755, 64, ['More target gas absorbs more IR at its own wavelength,', 'so less light reaches the detector'], '#ffffff', A2, size=18, bold_first=False)
s.box(25, 412, 220, 56, ['No moving parts'], L, A2, size=17)
s.box(260, 412, 220, 56, ['Highly selective'], L, A2, size=17)
s.box(495, 412, 285, 56, ['Multi gas: one filter each'], L, A2, size=17)
fig(slug, 'gas-analyzers-ndir-infrared-sensor-diagram',
    'Gas analyzers NDIR diagram with IR source, sample cell, optical filter and detector',
    'Diagram by Instrumentation Blog of an NDIR analyzer: infrared light passes through the sample cell and a narrow optical filter, and absorption by CO2, CO or CH4 reduces the detector signal.',
    'NDIR: How CO2, CO, and CH4 Are Measured', s.svg())

s = S(575, 'Chemiluminescence NOx analyzer flowchart: ozone reaction, light emission and photomultiplier detection')
s.head('Chemiluminescence NOx Gas Analyzer Flowchart', A2)
st = ['1. Sample gas enters (NO and NO2)', '2. Mixed with ozone (O3)', '3. NO + O3 forms excited NO2*',
      '4. NO2* decays and emits light', '5. Photomultiplier detects the light', '6. Signal proportional to NO']
for i, t in enumerate(st):
    y = 60 + i * 80
    s.box(40, y, 420, 56, [t], A if i == 5 else L, A2, '#ffffff' if i == 5 else A2, 18)
    if i < 5: s.ar(250, y + 56, 250, y + 78)
s.box(500, 56, 280, 64, ['For total NOx, NO2 is', 'converted to NO first'], '#ffffff', GREY, size=17, bold_first=False)
s.ln(462, 88, 498, 88, GREY, 2, '5 4')
s.box(500, 136, 280, 64, ['Ozone generator', 'inside the analyzer'], '#ffffff', A, size=17)
s.ar(498, 168, 462, 168, A2, 2.5)
s.box(500, 296, 280, 64, ['Chemiluminescence', 'light from NO2*'], '#fef9c3', '#a16207', size=17)
s.ln(462, 328, 498, 328, GREY, 2, '5 4')
s.box(500, 436, 280, 72, ['Very sensitive, standard', 'for regulatory NOx'], '#ffffff', A2, size=17, bold_first=False)
lab(s, 400, 554, 'Light intensity is directly proportional to NO concentration', A2, 'middle', 17, 'bold')
fig(slug, 'gas-analyzers-chemiluminescence-nox-flowchart',
    'Chemiluminescence NOx analyzer flowchart: ozone reaction, light emission and photomultiplier signal',
    'Diagram by Instrumentation Blog of chemiluminescence NOx measurement: NO reacts with analyzer made ozone, excited NO2 emits light and a photomultiplier converts it to a signal.',
    'NOx Measurement: Chemiluminescence', s.svg())

s = S(520, 'Gas analyzers comparison chart for O2, CO2, CO, CH4, SO2 and NOx measurement technologies')
s.head('Gas Analyzers Comparison: O2, CO2 and NOx', A2)
table(s, 25, 60, [(160, 'Gas'), (320, 'Technology'), (275, 'Key trait')],
      [['O2', 'Zirconia or paramagnetic', 'Nernst voltage or magnetism'],
       ['O2 portable', 'Electrochemical cell', 'Membrane, finite life'],
       ['CO2, CO, CH4', 'NDIR infrared', 'No moving parts, selective'],
       ['SO2, NO', 'NDIR or chemiluminescence', 'NDIR is common'],
       ['NOx (NO + NO2)', 'Chemiluminescence', 'Regulatory standard']], A, A2, L, 48, 17)
s.box(25, 372, 365, 80, ['Sample conditioning', 'filters, coolers and pumps'], '#ffffff', A, size=17)
s.box(410, 372, 370, 80, ['Applications', 'CEMS, O2 trim, biogas, cement'], '#ffffff', A, size=17)
lab(s, 400, 492, 'One physical principle matched to each gas', A2, 'middle', 18, 'bold')
fig(slug, 'gas-analyzers-o2-co2-nox-comparison-chart',
    'Gas analyzers comparison chart for O2, CO2, CO, CH4 and NOx measurement principles',
    'Diagram by Instrumentation Blog comparing zirconia, paramagnetic and electrochemical oxygen analyzers with NDIR for CO2, CO and CH4 and chemiluminescence for NOx.',
    'Comparison Table', s.svg())

# ================= 4. Differential pair routing =================
slug = 'differential-pair-routing-pcb'
A, A2, L = '#7c3aed', '#4c1d95', '#f5f3ff'

s = S(530, 'Differential pair routing guidelines top view with constant gap, length tuning, symmetric vias and 5W spacing')
s.head('Differential Pair Routing Guidelines Top View', A2)
rect(s, 30, 130, 80, 110, '#e5e7eb', INK, 2.5, 6); lab(s, 70, 191, 'IC', INK, 'middle', 19, 'bold')
rect(s, 690, 120, 90, 130, '#e5e7eb', INK, 2.5, 6); lab(s, 735, 180, 'USB', INK, 'middle', 18, 'bold'); lab(s, 735, 204, 'port', INK, 'middle', 18, 'bold')
s.pl([(110, 165), (690, 165)], A, 8, False)
dm = [(110, 205), (200, 205)]
for k in range(3):
    x = 200 + k * 30
    dm += [(x, 225), (x + 15, 225), (x + 15, 205), (x + 30, 205)]
dm += [(690, 205)]
s.pl(dm, A2, 8, False)
lab(s, 120, 150, 'D plus', A, 'start', 17, 'bold')
lab(s, 120, 238, 'D minus', A2, 'start', 17, 'bold')
lab(s, 260, 268, 'Length tuning near mismatch', A2, 'middle', 17, 'bold')
lab(s, 330, 150, 'Width W, gap S kept constant', INK, 'middle', 17, 'bold')
for y in (165, 205):
    circ(s, 470, y, 11, '#fde68a', '#92400e', 2.5)
for y in (125, 245):
    circ(s, 470, y, 8, GREEN, '#14532d', 2)
lab(s, 470, 104, 'Symmetric vias plus ground vias', '#14532d', 'middle', 17, 'bold')
s.pl([(110, 330), (690, 330)], GREY, 8, False)
lab(s, 120, 360, 'Other signal', GREY, 'start', 17, 'bold')
dim_v(s, 600, 211, 324, INK)
lab(s, 614, 274, 'at least 5W', INK, 'start', 17, 'bold')
rect(s, 25, 380, 755, 50, '#e5e7eb', GREY, 1.5, 6)
lab(s, 402, 412, 'Solid ground plane under the pair, no splits or slots', INK, 'middle', 17, 'bold')
rect(s, 25, 448, 755, 56, L, A2, 2, 10)
lab(s, 120, 482, '90 Ω USB', A2, 'middle', 17, 'bold')
lab(s, 380, 482, '100 Ω Ethernet, LVDS, HDMI', A2, 'middle', 17, 'bold')
lab(s, 650, 482, 'about 120 Ω CAN, RS 485', A2, 'middle', 17, 'bold')
fig(slug, 'differential-pair-routing-guidelines-pcb-layout-diagram',
    'Differential pair routing guidelines diagram with constant gap, length tuning, ground vias and 5W spacing',
    'Diagram by Instrumentation Blog of a USB pair top view: constant width and gap, serpentine tuning near the mismatch, symmetric vias with ground vias and 5W spacing to other nets.',
    '7 Smart Differential Pair Routing Rules', s.svg())

s = S(570, 'Differential pair routing PCB layout workflow flowchart from net definition to DRC and length check')
s.head('Differential Pair Routing Layout Workflow Flowchart', A2)
st = ['1. Define D plus and D minus as a pair', '2. Set width, gap, impedance, skew', '3. Place connector, ESD and IC close',
      '4. Route both traces together', '5. Tune length near the mismatch']
for i, t in enumerate(st):
    y = 60 + i * 76
    s.box(40, y, 380, 52, [t], L, A2, size=17)
    if i < 4: s.ar(230, y + 52, 230, y + 74)
s.ar(230, 416, 230, 430)
s.dia(230, 476, 300, 88, ['DRC and length', 'report pass?'], '#fff7e6', A2, 17)
s.pl([(80, 476), (20, 476), (20, 314), (38, 314)], RED, 2.5)
lab(s, 50, 466, 'No', RED, 'middle', 17, 'bold')
s.ar(380, 476, 498, 476); lab(s, 440, 466, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(500, 450, 280, 52, ['Release for fabrication'], A, A2, '#ffffff', 17)
s.ln(420, 162, 468, 162, GREY, 2, '5 4')
s.box(470, 120, 310, 84, ['Skew budget', 'USB 2.0 50 mils, USB 3 5 mils'], '#ffffff', A, size=17)
s.ln(420, 314, 468, 314, GREY, 2, '5 4')
s.box(470, 274, 310, 80, ['Route pairs first', 'before general signals'], '#ffffff', A, size=17)
lab(s, 400, 552, 'TVS parts sit at the connector with the pair through their pads', A2, 'middle', 17, 'bold')
fig(slug, 'differential-pair-routing-pcb-layout-workflow-flowchart',
    'PCB differential pair layout workflow flowchart from net definition to DRC and length check',
    'Diagram by Instrumentation Blog of the differential pair layout workflow: define the pair, set rules, place parts, route together, tune length and loop back until DRC passes.',
    'Step by Step Layout Workflow', s.svg())

s = S(470, 'Differential pair skew calculation example: 50 mil mismatch, Dk 3.4, 5 Gbps gives 7.81 ps or 3.9 percent of UI')
s.head('Differential Pair Routing Skew Calculation Example', A2)
card(s, 25, 56, 440, ['Mismatch 50 mils = 0.05 inch', 'Dk effective 3.4, rate 5 Gbps', 'Delay = 84.7 × √3.4',
                      '*= 156.2 ps per inch', 'Skew = 0.05 × 156.2 = 7.81 ps', 'UI = 1000 ÷ 5 = 200.0 ps', '*Skew = 3.9 percent of UI'], A2, L, 18, 34, 'Worked example')
s.box(490, 56, 290, 96, ['USB 2.0 High Speed', '100 ps max skew,', 'about 0.6 inch'], '#ffffff', A, size=17)
lab(s, 635, 190, 'Skew vs unit interval', A2, 'middle', 17, 'bold')
rect(s, 490, 205, 290, 40, L, A2, 2, 4)
rect(s, 490, 205, 290 * 7.81 / 200, 40, A, A, 0, 0)
lab(s, 490, 270, '7.81 ps', A, 'start', 17, 'bold')
lab(s, 780, 270, '200 ps UI', A2, 'end', 17, 'bold')
s.box(490, 296, 290, 64, ['Delay on FR4', '140 to 180 ps per inch'], '#ffffff', A, size=17)
s.box(25, 388, 755, 60, ['TI rule: 50 mils within a USB 2.0 pair, 5 mils for USB 3, PCIe, HDMI'], L, A2, size=17)
fig(slug, 'differential-pair-routing-skew-calculation-infographic',
    'Differential pair skew example: 50 mil mismatch gives 7.81 ps, 3.9 percent of 200 ps UI',
    'Diagram by Instrumentation Blog of the intra pair skew calculation: 84.7 ps times root 3.4 gives 156.2 ps per inch, so 50 mils adds 7.81 ps, 3.9 percent of the unit interval.',
    'Length Matching in Differential Pair Routing', s.svg())

# ================= 5. Material take off =================
slug = 'material-take-off-mto-guide'
A, A2, L = '#b45309', '#78350f', '#fffbeb'

s = S(540, 'Material take off diagram from P&ID, instrument list, datasheets and hook up drawings to procurement outputs')
s.head('Material Take Off (MTO) Inputs and Outputs', A2)
ins = ['P&ID', 'Instrument list', 'Datasheets', 'Hook up drawings']
outs = [['Cost budget'], ['Procurement', 'orders'], ['Project', 'schedule'], ['Construction', 'readiness']]
for i in range(4):
    y = 70 + i * 80
    s.box(25, y, 200, 60, [ins[i]], '#ffffff', A2, size=17)
    s.ar(225, y + 30, 288, y + 30, A2, 2.5)
    s.box(580, y, 200, 60, outs[i], L, A2, size=17)
    s.ar(522, y + 30, 578, y + 30, A2, 2.5)
s.box(290, 80, 230, 280, ['MTO line item', 'Item code', 'Exact quantity', 'Specification', 'Standards', 'Approved vendor'], A, A2, '#ffffff', 18)
s.box(25, 400, 755, 104, ['Example line item INST 0142', 'Pressure transmitter, 4 to 20 mA with HART, quantity 6', 'Range 0 to 40 bar, ATEX rated, 316 SS wetted parts'], L, A2, size=18)
fig(slug, 'material-take-off-mto-inputs-outputs-diagram',
    'Material take off diagram from design inputs to MTO line item fields and procurement outputs',
    'Diagram by Instrumentation Blog of a material take off: P&ID, instrument list, datasheets and hook up drawings feed MTO line items used for budget, orders, schedule and construction.',
    'What Is a Material Take Off (MTO)?', s.svg())

s = S(550, 'Material take off flowchart of six build steps and the preliminary, secondary and final MTO stages')
s.head('How a Material Take Off Is Built and Matures', A2)
st = ['1. Design review', '2. Data collection', '3. Categorization', '4. Quantity determination', '5. Specification compilation', '6. Verification']
for i, t in enumerate(st):
    y = 60 + i * 74
    s.box(40, y, 360, 52, [t], A if i == 5 else L, A2, '#ffffff' if i == 5 else A2, 18)
    if i < 5: s.ar(220, y + 52, 220, y + 72)
lab(s, 620, 72, 'Three MTO stages', A2, 'middle', 19, 'bold')
stg = [['Preliminary MTO', 'P&ID and plot plan,', 'early budget and RFQ'], ['Secondary MTO', '3D model quantities,', 'firm purchase orders'], ['Final MTO', 'all drawings approved,', 'no leftover stock']]
for i, ln in enumerate(stg):
    y = 88 + i * 130
    s.box(460, y, 320, 100, ln, '#ffffff' if i < 2 else L, A, size=17)
    if i < 2: s.ar(620, y + 100, 620, y + 128)
lab(s, 400, 530, 'Update the MTO with every approved P&ID revision', A2, 'middle', 18, 'bold')
fig(slug, 'material-take-off-build-steps-and-stages-flowchart',
    'Material take off flowchart of six build steps and preliminary, secondary and final MTO stages',
    'Diagram by Instrumentation Blog of the six step MTO build, from design review to verification, and the preliminary, secondary and final stages it passes through.',
    'How an MTO Gets Built: Step by Step', s.svg())

s = S(510, 'Material take off vs BOM vs BOQ comparison chart with purpose, users and accuracy effects')
s.head('Material Take Off vs BOM vs BOQ', A2)
table(s, 25, 60, [(110, 'Doc'), (400, 'Main purpose'), (245, 'Used by')],
      [['MTO', 'Everything to purchase for the design', 'Procurement and cost'],
       ['BOM', 'Parts for one fabrication drawing', 'Site fabricators'],
       ['BOQ', 'Early scope of material for tendering', 'Bidding contractors']], A, A2, L, 52, 17)
for i, t in enumerate(['MTO drives procurement', 'BOM supports fabrication', 'BOQ lets contractors bid']):
    s.box(25 + i * 257, 290, 241, 60, [t], A, A2, '#ffffff', 17)
s.box(25, 375, 365, 104, ['Accurate MTO', 'Materials arrive on time', 'Better prices on fixed quantities'], '#ecfdf5', GREEN, size=17)
s.box(415, 375, 365, 104, ['Sloppy MTO', 'Overordering ties up cash', 'Underordering stops crews'], '#fff1f2', RED, size=17)
fig(slug, 'material-take-off-vs-bom-vs-boq-comparison-chart',
    'Material take off vs BOM vs BOQ comparison chart of purpose and users',
    'Diagram by Instrumentation Blog comparing the MTO for procurement, the BOM for site fabrication and the BOQ for tendering, plus the effects of an accurate or sloppy MTO.',
    'Material Take Off vs BOM vs BOQ: What Is the Difference?', s.svg())

# ================= 6. Tilt switch =================
slug = 'tilt-switch-bulk-solids-level'
A, A2, L = '#0369a1', '#0c4a6e', '#f0f9ff'

s = S(545, 'Tilt switch trip geometry: 1.2 m hanger tilted 17 degrees gives 351 mm swing and 52 mm rise')
s.head('Tilt Switch Trip Angle and Swing Geometry', A2)
rect(s, 150, 60, 200, 14, '#9ca3af', GREY, 2, 0)
poly(s, [(30, 490), (384, 490), (304, 358)], '#a16207', '#713f12', 2)
lab(s, 160, 472, 'Bulk pile', '#ffffff', 'middle', 18, 'bold')
s.ln(250, 90, 250, 450, GREY, 2, '6 4')
rect(s, 230, 335, 40, 110, 'none', GREY, 2, 6, '6 4')
s.raw(f'<g transform="rotate(-17 250 90)"><line x1="250" y1="90" x2="250" y2="335" stroke="{INK}" stroke-width="3"/>'
      f'<rect x="230" y="335" width="40" height="110" rx="6" fill="{L}" stroke="{A2}" stroke-width="2.5"/></g>')
circ(s, 250, 84, 8, '#ffffff', INK, 2.5)
lab(s, 236, 110, 'Pivot', INK, 'end', 17, 'bold')
arc(s, 250, 90, 70, 90, 73, A, 2.5, False)
lab(s, 284, 178, '17°', A, 'start', 18, 'bold')
lab(s, 310, 240, 'L = 1.2 m', INK, 'start', 17, 'bold')
cx = 250 + 300 * math.sin(math.radians(17))
dim_h(s, 250, cx, 508, A2)
lab(s, 360, 514, 'x = 351 mm', A2, 'start', 17, 'bold')
card(s, 450, 60, 330, ['x = L × sin θ', 'h = L × (1 minus cos θ)', 'L = 1.2 m, θ = 17°', '*x = 351 mm', '*h = 52 mm rise'], A2, L, 18, 32, 'Trip geometry')
card(s, 450, 290, 330, ['L = 0.4 m, θ = 15°', '*x = 104 mm push', 'PLC delay 1 to 3 s'], A2, '#ffffff', 18, 32, 'Chute plug example')
lab(s, 615, 470, 'Longer hanger: lower real alarm level', A2, 'middle', 17, 'bold')
fig(slug, 'tilt-switch-trip-angle-swing-geometry-diagram',
    'Tilt switch trip geometry diagram: 1.2 m hanger at 17 degrees swings 351 mm',
    'Diagram by Instrumentation Blog of a cable suspended tilt switch pushed by a bulk pile: a 1.2 m hanger at a 17 degree trip angle swings 351 mm and rises 52 mm.',
    'Tilt Switch Trip Geometry Formula', s.svg())

s = S(620, 'Tilt switch working flowchart from rising material to trip angle, PLC delay and feeder stop')
s.head('Tilt Switch Working and PLC Alarm Flowchart', A2)
X, W = 40, 380
s.box(X, 60, W, 52, ['1. Probe hangs vertical, NC closed'], L, A2, size=17)
s.ar(230, 112, 230, 132)
s.box(X, 134, W, 52, ['2. Material rises, pushes the probe'], L, A2, size=17)
s.ar(230, 186, 230, 194)
s.dia(230, 240, 300, 88, ['Tilted past', '15 to 17°?'], '#fff7e6', A2, 17)
s.pl([(80, 240), (22, 240), (22, 160), (38, 160)], RED, 2.5); lab(s, 52, 232, 'No', RED, 'middle', 17, 'bold')
s.ar(230, 284, 230, 304); lab(s, 242, 300, 'Yes', GREEN, 'start', 17, 'bold')
s.box(X, 306, W, 52, ['3. Ball or pendulum shifts the SPDT'], L, A2, size=17)
s.ar(230, 358, 230, 378)
s.box(X, 380, W, 52, ['4. NC opens, PLC input drops'], L, A2, size=17)
s.ar(230, 432, 230, 440)
s.dia(230, 486, 300, 88, ['Still tilted after', '1 to 3 s delay?'], '#fff7e6', A2, 17)
s.ar(380, 486, 468, 486); lab(s, 424, 476, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(470, 460, 310, 52, ['Trip feeder, alarm on HMI'], '#fff1f2', RED, size=17)
s.ar(230, 530, 230, 558); lab(s, 242, 550, 'No', RED, 'start', 17, 'bold')
s.box(X, 560, W, 44, ['Surge ignored, keep running'], '#ffffff', A2, size=17)
s.box(470, 134, 310, 80, ['Reset', 'Material falls away, probe', 'swings back to vertical'], '#ecfdf5', GREEN, size=17)
s.pl([(625, 134), (625, 86), (422, 86)], GREEN, 2.5)
s.box(470, 306, 310, 126, ['Fail safe wiring', 'NC side opens on alarm', 'and on a broken wire,', 'PLC 24 V DC input'], '#ffffff', A, size=17)
s.ln(420, 406, 468, 406, GREY, 2, '5 4')
fig(slug, 'tilt-switch-working-plc-alarm-flowchart',
    'Tilt switch working flowchart from rising material to trip angle, PLC delay and feeder stop',
    'Diagram by Instrumentation Blog of tilt switch operation: material pushes the probe past 15 to 17 degrees, the fail safe NC contact opens and a short PLC delay trips the feeder.',
    'How the Probe Senses Rising Material', s.svg())

s = S(510, 'Tilt switch vs rotary paddle, vibrating fork and capacitance level switch comparison chart')
s.head('Tilt Switch vs Other Bulk Solids Level Switches', A2)
table(s, 25, 60, [(190, 'Feature'), (140, 'Tilt'), (140, 'Paddle'), (140, 'Fork'), (145, 'Capacitance')],
      [['Power to sense', 'None', 'Motor', 'Electronics', 'Electronics'],
       ['Light powders', 'Poor', 'Good', 'Good', 'Good'],
       ['Heavy lumps', 'Excellent', 'Fair', 'Fair', 'Good'],
       ['Chutes, piles', 'Excellent', 'Poor', 'Poor', 'Fair'],
       ['Relative cost', 'Low', 'Medium', 'Medium', 'Medium']], A, A2, L, 48, 17)
for i, ln in enumerate([['17°', 'Monitor TC trip'], ['15°', 'BinMaster trip'], ['15 A', 'SPDT at 250 V AC'], ['240 kg/m³', 'minimum density']]):
    s.box(25 + i * 192, 370, 178, 80, ln, '#ffffff', A, size=17)
lab(s, 400, 486, 'Use a paddle or fork for very light, fluffy powders', A2, 'middle', 17, 'bold')
fig(slug, 'tilt-switch-vs-paddle-fork-capacitance-level-switch-chart',
    'Tilt switch vs rotary paddle, vibrating fork and capacitance level switch comparison chart',
    'Diagram by Instrumentation Blog comparing a tilt switch with paddle, fork and capacitance level switches for power, light powders, lumps, chutes and cost, plus key ratings.',
    'Tilt Switch vs Other Bulk Solids Level Switches', s.svg())

# ================= 7. Increase PLC speed =================
slug = 'how-to-increase-plc-speed'
A, A2, L = '#dc2626', '#7f1d1d', '#fef2f2'

s = S(535, 'Increase PLC speed by reducing scan time: PLC scan cycle diagram with interrupt routine')
s.head('Increase PLC Speed: Scan Cycle and Scan Time', A2)
circ(s, 300, 290, 150, 'none', '#fca5a5', 2, '8 6')
s.box(185, 100, 230, 64, ['1. Read inputs', 'flow, level, pressure'], L, A2, size=17)
s.box(330, 360, 230, 64, ['2. Execute logic', 'routines, PID, math'], L, A2, size=17)
s.box(40, 360, 230, 64, ['3. Update outputs', 'and communicate'], L, A2, size=17)
arc(s, 300, 290, 150, -40, 15, A2, 3)
arc(s, 300, 290, 150, 70, 110, A2, 3)
arc(s, 300, 290, 150, 160, 228, A2, 3)
lab(s, 300, 270, 'Scan time', A2, 'middle', 20, 'bold')
lab(s, 300, 298, '10 to 50 ms typical', INK, 'middle', 17)
lab(s, 300, 322, 'fast loops below 10 ms', INK, 'middle', 17)
s.box(590, 100, 190, 104, ['Interrupt', 'turbine pulses,', 'ESD signals'], A, A2, '#ffffff', 17)
s.ar(588, 200, 446, 252, A, 2.5, '6 4')
lab(s, 685, 240, 'runs at once,', A2, 'middle', 17)
lab(s, 685, 262, 'then scan resumes', A2, 'middle', 17)
s.box(25, 470, 755, 50, ['Shorter scan time means faster alarms and tighter control loops'], '#ffffff', A2, size=17)
fig(slug, 'increase-plc-speed-scan-cycle-scan-time-diagram',
    'Increase PLC speed by reducing scan time: scan cycle diagram with interrupt routine',
    'Diagram by Instrumentation Blog of the PLC scan cycle of reading inputs, executing logic and updating outputs, with an interrupt routine for turbine pulses and ESD signals.',
    'Understanding PLC Speed', s.svg())

s = S(600, 'Flowchart to increase PLC speed: measure scan time, simplify code, interrupts, data types, timers and hardware')
s.head('Increase PLC Speed: Optimisation Flowchart', A2)
X, W = 40, 400
s.box(X, 60, W, 52, ['1. Measure scan time in diagnostics'], L, A2, size=17)
s.ar(240, 112, 240, 120)
s.dia(240, 166, 320, 88, ['Above target for', 'the process?'], '#fff7e6', A2, 17)
s.ar(400, 166, 478, 166); lab(s, 440, 156, 'No', RED, 'middle', 17, 'bold')
s.box(480, 130, 300, 72, ['Benchmark again', 'every 3 to 6 months'], '#ecfdf5', GREEN, size=17)
s.ar(240, 210, 240, 230); lab(s, 252, 224, 'Yes', GREEN, 'start', 17, 'bold')
st = ['2. Simplify code with subroutines', '3. Move fast signals to interrupts', '4. Use INT and BOOL instead of REAL',
      '5. Combine timers, cut polling', '6. Still slow: faster CPU or remote I/O']
for i, t in enumerate(st):
    y = 232 + i * 70
    s.box(X, y, W, 52, [t], A if i == 4 else L, A2, '#ffffff' if i == 4 else A2, 17)
    if i < 4: s.ar(240, y + 52, 240, y + 68)
s.pl([(40, 538), (20, 538), (20, 86), (38, 86)], A2, 2.5)
s.box(480, 260, 300, 124, ['Instrumentation examples', 'Turbine pulses: interrupt', 'Pulse count: INT tag', 'Alarms: BOOL tags'], '#ffffff', A, size=17)
s.box(480, 410, 300, 100, ['Modbus polling', 'Fast flow polled often,', 'slow level polled less'], '#ffffff', A, size=17)
fig(slug, 'increase-plc-speed-scan-time-optimisation-flowchart',
    'Flowchart to increase PLC speed: measure scan time, simplify code, interrupts, data types, hardware',
    'Diagram by Instrumentation Blog of a scan time optimisation loop: measure, simplify code, use interrupts and light data types, trim timers and polling, then upgrade hardware if needed.',
    '7 Proven Techniques for PLC Speed Optimisation', s.svg())

s = S(495, 'Increase PLC speed infographic with task priorities, event driven communication and HMI tag tips')
s.head('Increase PLC Speed: Tasks and Smart Data', A2)
rect(s, 25, 60, 360, 260, '#ffffff', A2, 2, 12)
lab(s, 205, 90, 'Multitasking', A2, 'middle', 19, 'bold')
s.box(45, 108, 320, 56, ['High priority', 'PID control loops'], A, A2, '#ffffff', 17)
s.box(45, 178, 320, 56, ['Normal task', 'temperature, pressure'], '#fca5a5', A2, size=17)
s.box(45, 248, 320, 56, ['Background', 'data logging'], L, A2, size=17)
rect(s, 405, 60, 375, 260, '#ffffff', A2, 2, 12)
lab(s, 592, 90, 'Cyclic vs event driven', A2, 'middle', 19, 'bold')
lab(s, 420, 141, 'Cyclic', A2, 'start', 17, 'bold')
s.ln(500, 135, 765, 135, GREY, 2)
for k in range(14): rect(s, 503 + k * 19, 121, 8, 14, A, A, 0, 0)
lab(s, 632, 166, 'sends every cycle', INK, 'middle', 17)
lab(s, 420, 231, 'Event', A2, 'start', 17, 'bold')
s.ln(500, 225, 765, 225, GREY, 2)
for x in (560, 655, 730): rect(s, x, 211, 8, 14, A, A, 0, 0)
lab(s, 632, 256, 'sends only when a value', INK, 'middle', 17)
lab(s, 632, 280, 'changes past a threshold', INK, 'middle', 17)
for i, ln in enumerate([['HMI screens', 'fewer tags per screen'], ['Trending', 'log needed tags only'], ['Filtering', 'moving average window']]):
    s.box(25 + i * 257, 345, 241, 80, ln, L, A2, size=17)
lab(s, 400, 466, 'Benchmark scan time, comm delay and memory regularly', A2, 'middle', 17, 'bold')
fig(slug, 'increase-plc-speed-multitasking-event-driven-infographic',
    'Increase PLC speed infographic with task priorities, event driven communication and HMI tag tips',
    'Diagram by Instrumentation Blog of advanced PLC speed tips: PID in a high priority task, logging in the background, event driven data exchange and lighter HMI and trend loads.',
    'Advanced Tips for PLC Speed Optimisation in Instrumentation Systems', s.svg())

# ================= 8. Flow measurement formulas =================
slug = 'flow-measurement-formulas-and-calculators'
A, A2, L = '#2563eb', '#1e3a8a', '#eff6ff'

s = S(530, 'Orifice plate flow formula diagram: 100 mm pipe, 60 mm bore, 20 kPa differential pressure')
s.head('Orifice Plate Flow Formula Example Diagram', A2)
rect(s, 40, 200, 720, 100, L, 'none', 0, 0)
s.ln(40, 200, 760, 200, INK, 4); s.ln(40, 300, 760, 300, INK, 4)
rect(s, 374, 172, 12, 50, '#9ca3af', INK, 2, 0); rect(s, 374, 278, 12, 50, '#9ca3af', INK, 2, 0)
s.raw(f'<path d="M150 212 C320 212 360 224 386 224 C420 224 440 232 470 232 C560 232 620 212 740 212" fill="none" stroke="{A}" stroke-width="2" stroke-dasharray="7 5"/>')
s.raw(f'<path d="M150 288 C320 288 360 276 386 276 C420 276 440 268 470 268 C560 268 620 288 740 288" fill="none" stroke="{A}" stroke-width="2" stroke-dasharray="7 5"/>')
s.ar(60, 250, 150, 250, A2, 3); lab(s, 105, 238, 'Flow Q', A2, 'middle', 17, 'bold')
s.pl([(300, 200), (300, 105), (338, 105)], INK, 2.5, False)
s.pl([(460, 200), (460, 105), (442, 105)], INK, 2.5, False)
s.box(340, 82, 100, 46, ['DPT'], '#ffffff', A2, size=18)
lab(s, 390, 70, 'ΔP = 20 kPa', A2, 'middle', 18, 'bold')
dim_v(s, 220, 202, 298, INK)
lab(s, 220, 330, 'D = 100 mm', INK, 'middle', 17, 'bold')
lab(s, 470, 330, 'Vena contracta', A, 'middle', 17, 'bold')
lab(s, 380, 362, 'd = 60 mm bore', INK, 'middle', 17, 'bold')
s.box(25, 390, 755, 116, ['Q = (Cd × A2 ÷ √(1 minus β^4)) × √(2ΔP ÷ ρ)', 'β = 60 ÷ 100 = 0.6, Cd = 0.61, ρ = 1000 kg/m³', 'Q ≈ 700 litres per minute of water'], '#ffffff', A2, size=18)
fig(slug, 'flow-measurement-formulas-and-calculators-orifice-dp-diagram',
    'Orifice plate flow formula diagram: 100 mm pipe, 60 mm bore, 20 kPa differential pressure',
    'Diagram by Instrumentation Blog of an orifice plate example: 100 mm pipe, 60 mm bore, beta 0.6, Cd 0.61 and 20 kPa give about 700 litres per minute of water.',
    'Differential Pressure Flow Rate Calculator', s.svg())

s = S(640, 'Flow measurement formulas and calculators selection flowchart for DP, velocity, weir and PD meters')
s.head('Flow Measurement Formula Selection Flowchart', A2)
cx = 230
s.dia(cx, 110, 320, 90, ['Fluid fills a', 'closed pipe?'], '#fff7e6', A2, 17)
s.ar(390, 110, 458, 110); lab(s, 424, 100, 'No', RED, 'middle', 17, 'bold')
s.box(460, 74, 320, 72, ['Open channel weir', 'Q = 1.38 × H^2.5'], L, A2, size=17)
s.ar(cx, 155, cx, 178); lab(s, cx + 12, 172, 'Yes', GREEN, 'start', 17, 'bold')
s.dia(cx, 225, 320, 90, ['Custody transfer', 'or fiscal?'], '#fff7e6', A2, 17)
s.ar(390, 225, 458, 225); lab(s, 424, 215, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(460, 189, 320, 72, ['PD or Coriolis meter', 'V = N × Vc, Q = f × Vc'], L, A2, size=17)
s.ar(cx, 270, cx, 293); lab(s, cx + 12, 287, 'No', RED, 'start', 17, 'bold')
s.dia(cx, 340, 320, 90, ['Meter measures', 'a pressure drop?'], '#fff7e6', A2, 17)
s.ar(390, 340, 458, 340); lab(s, 424, 330, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(460, 304, 320, 72, ['DP formula with Cd for', 'orifice, nozzle or venturi'], L, A2, size=17)
s.ar(cx, 385, cx, 408); lab(s, cx + 12, 402, 'No', RED, 'start', 17, 'bold')
s.box(20, 410, 420, 50, ['Velocity meter: Q = V × A'], L, A2, size=17)
s.ar(cx, 460, cx, 484)
s.box(20, 486, 420, 56, ['Check Reynolds number', 'laminar under 2,300, turbulent over 4,000'], '#ffffff', A, size=17)
s.pl([(620, 376), (620, 514), (442, 514)], A2, 2.5)
s.ar(cx, 542, cx, 566)
s.box(20, 568, 420, 50, ['Keep units consistent: m, Pa, kg/m³'], A, A2, '#ffffff', 17)
fig(slug, 'flow-measurement-formulas-and-calculators-selection-flowchart',
    'Flow measurement formulas and calculators selection flowchart for DP, velocity, weir and PD meters',
    'Diagram by Instrumentation Blog of how to pick a flow formula: weir for open channels, PD or Coriolis for custody transfer, the DP formula with the right Cd, or Q equals V times A.',
    'Formula Selection Checklist', s.svg())

s = S(510, 'Flow formula worked examples: orifice 700 L/min, Reynolds 100,000, V notch weir and positive displacement')
s.head('Flow Measurement Formulas: Worked Examples', A2)
card(s, 25, 56, 365, ['Orifice Cd 0.61: about 700 L/min', 'Venturi Cd 0.98 by mistake:', '*over 60 percent too high'], A2, L, 18, 32, 'Differential pressure')
card(s, 415, 56, 365, ['Q = V × A, Re = ρVD ÷ μ', '2 m/s, 50 mm, 0.001 Pa·s', '*Re ≈ 100,000, turbulent'], A2, L, 18, 32, 'Velocity and Reynolds')
card(s, 25, 222, 365, ['Q = 1.38 × H^2.5', 'H = 0.15 m', '*Q ≈ 0.0120 m³/s'], A2, '#ffffff', 18, 32, '90° V notch weir')
card(s, 415, 222, 365, ['V = N × Vc', 'Q = f × Vc', '*Direct volume count'], A2, '#ffffff', 18, 32, 'Positive displacement')
for i, ln in enumerate([['±0.5%', 'Coriolis'], ['±1%', 'Venturi'], ['±2%', 'Orifice plate'], ['±5%', 'Sharp weir']]):
    s.box(25 + i * 192, 388, 178, 70, ln, A if i == 0 else L, A2, '#ffffff' if i == 0 else A2, 17)
lab(s, 400, 492, 'Typical Cd values: use ISO 5167 tables for fiscal metering', A2, 'middle', 17, 'bold')
fig(slug, 'flow-measurement-formulas-and-calculators-worked-examples-infographic',
    'Flow formula worked examples: orifice 700 L/min, Reynolds 100,000, V notch weir and PD meter',
    'Diagram by Instrumentation Blog of four flow formula examples: orifice versus venturi Cd, Reynolds number for 2 m/s water, a 90 degree V notch weir and PD meter counting.',
    'Flow Measurement Formulas by Category', s.svg())

# ================= 9. LPG level measurement =================
slug = 'lpg-level-measurement-bullet-sphere'
A, A2, L = '#0891b2', '#164e63', '#ecfeff'

s = S(570, 'LPG level measurement diagram: sphere with radar still pipe, servo gauge, independent high level switch and ROV')
s.head('LPG Level Measurement on a Sphere', A2)
s.raw('<clipPath id="lpgs"><circle cx="300" cy="300" r="170"/></clipPath>')
s.raw(f'<rect x="130" y="232" width="340" height="240" fill="#a5f3fc" clip-path="url(#lpgs)"/>')
circ(s, 300, 300, 170, 'none', INK, 3)
s.ln(180, 420, 165, 500, INK, 4); s.ln(420, 420, 435, 500, INK, 4)
s.ln(145, 500, 185, 500, INK, 3); s.ln(415, 500, 455, 500, INK, 3)
lab(s, 300, 270, 'LPG liquid', A2, 'middle', 17, 'bold')
lab(s, 300, 190, 'Vapour', GREY, 'middle', 17, 'bold')
rect(s, 214, 112, 22, 340, 'none', A2, 2.5, 0)
for y in (300, 380): s.ln(214, y, 236, y, '#dc2626', 3)
valve_v(s, 225, 100, A2)
rect(s, 207, 62, 36, 24, A, A2, 2, 3)
s.ln(200, 74, 140, 74, GREY, 1.5); lab(s, 25, 80, 'Radar on', A2, 'start', 17, 'bold'); lab(s, 25, 102, 'still pipe', A2, 'start', 17, 'bold')
s.ln(212, 340, 110, 340, GREY, 1.5); lab(s, 25, 346, 'Pins', '#dc2626', 'start', 17, 'bold')
rect(s, 340, 100, 40, 30, A, A2, 2, 3)
s.ln(360, 130, 360, 225, INK, 1.5); rect(s, 348, 225, 24, 14, '#fde68a', '#92400e', 2, 2)
s.ln(382, 115, 555, 115, GREY, 1.5); lab(s, 560, 108, 'Servo gauge', A2, 'start', 17, 'bold'); lab(s, 560, 130, 'with displacer', A2, 'start', 17, 'bold')
s.ln(140, 213, 460, 213, '#dc2626', 2.5, '8 5')
lab(s, 25, 208, 'High alarm', '#dc2626', 'start', 17, 'bold'); lab(s, 25, 230, 'max 85%', '#dc2626', 'start', 17, 'bold')
s.ln(440, 180, 476, 180, INK, 2.5)
circ(s, 500, 180, 24, '#ffffff', '#dc2626', 2.5); lab(s, 500, 186, 'LS', '#dc2626', 'middle', 17, 'bold')
lab(s, 532, 176, 'Independent', A2, 'start', 17, 'bold'); lab(s, 532, 198, 'high level switch', A2, 'start', 17, 'bold')
s.ln(300, 470, 300, 492, INK, 4); valve_v(s, 300, 505, A2); s.ln(300, 518, 300, 530, INK, 4)
lab(s, 300, 556, 'ROV on single bottom nozzle', A2, 'middle', 17, 'bold')
s.box(560, 260, 220, 120, ['Two gauges', 'of different type:', 'radar plus servo'], L, A2, size=17)
fig(slug, 'lpg-level-measurement-sphere-radar-servo-gauge-diagram',
    'LPG level measurement diagram: sphere with radar still pipe, servo gauge and high level switch',
    'Diagram by Instrumentation Blog of an LPG sphere with radar in a still pipe with reference pins, a servo gauge, an independent high level switch and a bottom ROV.',
    '6 Essential LPG Level Measurement Methods', s.svg())

s = S(580, 'LPG overfill protection flowchart per OISD 144 with two gauges, 85 percent alarm, independent switch and ROV closure')
s.head('LPG Overfill Protection Flowchart (OISD 144)', A2)
X, W = 30, 420
s.box(X, 60, W, 56, ['1. Filling: gauge 1 and gauge 2', 'track the level'], L, A2, size=17)
s.ar(240, 116, 240, 126)
s.dia(240, 172, 300, 88, ['Gauges agree', 'within tolerance?'], '#fff7e6', A2, 17)
s.ar(390, 172, 488, 172); lab(s, 440, 162, 'No', RED, 'middle', 17, 'bold')
s.box(490, 136, 290, 72, ['Stop transfer, check each', 'gauge against a pin'], '#fff1f2', RED, size=17)
s.ar(240, 216, 240, 236); lab(s, 252, 232, 'Yes', GREEN, 'start', 17, 'bold')
st = [['2. High alarm at not more than', '85 percent of volume'], ['3. Independent high level', 'switch actuates'],
      ['4. Alarm at local panel and', 'control room, ROVs close'], ['5. Find the cause before', 'restarting transfer']]
for i, t in enumerate(st):
    y = 238 + i * 78
    s.box(X, y, W, 56, t, A if i == 2 else L, A2, '#ffffff' if i == 2 else A2, 17)
    if i < 3: s.ar(240, y + 56, 240, y + 76)
s.box(490, 316, 290, 110, ['Safety function', 'Switch, logic and ROV need', 'a SIL and proof tests'], '#ffffff', A, size=17)
lab(s, 400, 564, 'Two indicators of different type plus one independent switch', A2, 'middle', 17, 'bold')
fig(slug, 'lpg-level-measurement-overfill-protection-oisd-144-flowchart',
    'LPG overfill protection flowchart per OISD 144: two gauges, 85 percent alarm, switch and ROV closure',
    'Diagram by Instrumentation Blog of the OISD 144 overfill sequence: two gauges track filling, the high alarm sits at 85 percent volume and the independent switch closes the ROVs.',
    'Overfill Protection and OISD 144 Rules', s.svg())

s = S(570, 'LPG bullet and sphere level to volume example: 2.4 m of 3 m is 85.76 percent and 11.2 m of 15 m is 84.0 percent')
s.head('LPG Level to Volume: Bullet and Sphere Examples', A2)
s.raw('<clipPath id="lpgb"><circle cx="160" cy="250" r="120"/></clipPath>')
s.raw(f'<rect x="40" y="178" width="240" height="200" fill="#a5f3fc" clip-path="url(#lpgb)"/>')
circ(s, 160, 250, 120, 'none', INK, 3)
s.ln(40, 178, 280, 178, '#dc2626', 2, '6 4')
dim_v(s, 310, 178, 370, A2)
lab(s, 322, 280, 'h = 2.4 m', A2, 'start', 17, 'bold')
lab(s, 160, 400, 'Bullet D = 3 m, L = 20 m', INK, 'middle', 17, 'bold')
s.raw('<clipPath id="lpgp"><circle cx="560" cy="230" r="110"/></clipPath>')
s.raw(f'<rect x="450" y="176" width="220" height="170" fill="#a5f3fc" clip-path="url(#lpgp)"/>')
circ(s, 560, 230, 110, 'none', INK, 3)
s.ln(450, 176, 670, 176, '#dc2626', 2, '6 4')
dim_v(s, 690, 176, 340, A2)
lab(s, 702, 264, 'h = 11.2 m', A2, 'start', 17, 'bold')
lab(s, 560, 400, 'Sphere R = 7.5 m, 1767.1 m³', INK, 'middle', 17, 'bold')
s.box(25, 425, 345, 90, ['80 percent of height', 'Bullet 121.24 of 141.37 m³', '85.76 percent, above 85'], '#fff1f2', RED, size=17)
s.box(410, 425, 370, 90, ['75 percent of height', 'Sphere 1484.4 of 1767.1 m³', '84.0 percent of capacity'], L, A2, size=17)
lab(s, 400, 550, 'Set the alarm from the strapping table, not from height', A2, 'middle', 17, 'bold')
fig(slug, 'lpg-level-measurement-bullet-level-to-volume-infographic',
    'LPG bullet level to volume example: 2.4 m of 3 m equals 85.76 percent volume',
    'Diagram by Instrumentation Blog of level to volume for a 3 m by 20 m bullet at 2.4 m, 85.76 percent full, and a 15 m sphere at 11.2 m, 84.0 percent.',
    'Level to Volume Calculator for an LPG Bullet', s.svg())

# ================= 10. Instrument calibration terms =================
slug = 'instrument-calibration-common-terms'
A, A2, L = '#4d7c0f', '#365314', '#f7fee7'

s = S(540, 'Instrument calibration traceability chain from national standard to master standard, working standard and plant instrument')
s.head('Instrument Calibration Traceability Chain', A2)
lv = [(300, ['National or international', 'standard, e.g. NIST'], A, '#ffffff'),
      (380, ['Master standard', 'calibrates working standards'], '#a3e635', A2),
      (460, ['Working standard', 'used daily on plant instruments'], '#d9f99d', A2),
      (540, ['Plant instrument', 'gauge, transmitter, sensor'], L, A2)]
for i, (w, ln, f, tc) in enumerate(lv):
    y = 62 + i * 102
    s.box(300 - w / 2, y, w, 74, ln, f, A2, tc, 17)
    if i < 3: s.ar(300, y + 74, 300, y + 100)
s.ar(690, 420, 690, 90, A, 3)
lab(s, 690, 72, 'Higher accuracy', A, 'middle', 17, 'bold')
lab(s, 690, 448, 'More uncertainty', GREY, 'middle', 17, 'bold')
s.box(25, 474, 755, 50, ['Each level is calibrated by the one above it, so results are trusted'], '#ffffff', A2, size=17)
fig(slug, 'instrument-calibration-traceability-chain-diagram',
    'Instrument calibration traceability chain from national standard to master, working standard and plant gauge',
    'Diagram by Instrumentation Blog of calibration traceability: a national or NIST standard calibrates the master standard, which calibrates working standards used on plant instruments.',
    '17. Traceability', s.svg())

s = S(575, 'Instrument calibration procedure flowchart from as found readings to adjustment, as left data and certificate')
s.head('Instrument Calibration Procedure Flowchart', A2)
X, W = 30, 400
s.box(X, 60, W, 52, ['1. Apply known inputs from the standard'], L, A2, size=17)
s.ar(230, 112, 230, 130)
s.box(X, 132, W, 52, ['2. Record as found readings and errors'], L, A2, size=17)
s.ar(230, 184, 230, 204)
s.dia(230, 250, 300, 88, ['Error within', 'tolerance?'], '#fff7e6', A2, 17)
s.ar(380, 250, 478, 250); lab(s, 430, 240, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(480, 214, 300, 72, ['Calibration only,', 'as left = as found'], '#ecfdf5', GREEN, size=17)
s.ar(230, 294, 230, 314); lab(s, 242, 310, 'No', RED, 'start', 17, 'bold')
s.box(X, 316, W, 52, ['3. Adjust zero first, then span'], A, A2, '#ffffff', 17)
s.ar(230, 368, 230, 386)
s.box(X, 388, W, 52, ['4. Recheck and record as left readings'], L, A2, size=17)
s.ar(230, 440, 230, 458)
s.box(X, 460, W, 52, ['5. Certificate and next interval'], L, A2, size=17)
s.pl([(630, 286), (630, 486), (432, 486)], GREEN, 2.5)
lab(s, 400, 552, 'Calibration means checking; adjustment means correcting', A2, 'middle', 17, 'bold')
fig(slug, 'instrument-calibration-procedure-as-found-as-left-flowchart',
    'Instrument calibration procedure flowchart from as found readings to adjustment, as left data and certificate',
    'Diagram by Instrumentation Blog of a calibration procedure: record as found data, adjust zero and span only when out of tolerance, then record as left data and issue a certificate.',
    '24. Adjustment vs Calibration (Very Important)', s.svg())

s = S(535, 'Instrument calibration error graph: span shift reads 9.5 bar at 10 bar, with hysteresis and repeatability examples')
s.head('Instrument Calibration Errors: Span Shift Graph', A2)
ox, oy, k = 80, 420, 26
s.ln(ox, oy, ox + 10 * k, oy, INK, 2.5); s.ln(ox, oy, ox, oy - 10 * k, INK, 2.5)
for v in (0, 5, 10):
    lab(s, ox + v * k, oy + 24, str(v), INK, 'middle', 17)
    lab(s, ox - 12, oy - v * k + 6, str(v), INK, 'end', 17)
    if v: s.ln(ox, oy - v * k, ox + 10 * k, oy - v * k, '#e5e7eb', 1.5)
lab(s, ox + 5 * k, oy + 50, 'Input pressure, bar', INK, 'middle', 17, 'bold')
lab(s, 30, 136, 'Reading, bar', INK, 'start', 17, 'bold')
s.ln(ox, oy, ox + 10 * k, oy - 10 * k, GREY, 2.5, '8 5')
s.ln(ox, oy, ox + 10 * k, oy - 9.5 * k, A, 3.5)
dot(s, ox + 10 * k, oy - 10 * k, GREY); dot(s, ox + 10 * k, oy - 9.5 * k, A)
lab(s, ox + 10 * k + 12, oy - 10 * k - 4, 'Ideal: 10.0', GREY, 'start', 17, 'bold')
lab(s, ox + 10 * k + 12, oy - 9.5 * k + 22, 'Span shift: 9.5', A, 'start', 17, 'bold')
lab(s, 180, 402, 'Zero: 0 bar reads 0 bar', INK, 'start', 17)
card(s, 550, 56, 230, ['Rising: 5.02 bar', 'Falling: 4.98 bar', '*Difference 0.04 bar'], A2, L, 18, 32, 'Hysteresis at 5 bar')
card(s, 550, 216, 230, ['5 bar applied 3 times', '5.01, 5.00, 5.02 bar', '*Very good'], A2, '#ffffff', 18, 32, 'Repeatability')
card(s, 550, 376, 230, ['Range 0 to 100 °C', '*Span = 100 °C'], A2, L, 18, 32, 'Span')
lab(s, 260, 514, 'Span shift needs span adjustment', A2, 'middle', 17, 'bold')
fig(slug, 'instrument-calibration-span-shift-hysteresis-infographic',
    'Instrument calibration error graph of span shift reading 9.5 bar at 10 bar, with hysteresis',
    'Diagram by Instrumentation Blog of a span shift where 0 bar reads correctly but 10 bar reads 9.5 bar, with hysteresis, repeatability and span examples from calibration.',
    '10. Span Shift', s.svg())

main()
