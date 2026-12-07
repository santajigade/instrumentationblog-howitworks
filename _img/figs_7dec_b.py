import sys, math; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'
RED = '#dc2626'
GREEN = '#15803d'

def dot(s, x, y, c='#1a2b4a', r=5): s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def rect(s, x, y, w, h, fill='#ffffff', stroke='#1a2b4a', sw=2.5, rx=0):
    s.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def circ(s, x, y, r, fill='#ffffff', stroke='#1a2b4a', sw=2.5):
    s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def path(s, d, stroke='#1a2b4a', sw=2.5, fill='none', dash=None):
    dd = f' stroke-dasharray="{dash}"' if dash else ''
    s.raw(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{dd}/>')
def poly(s, pts, fill, stroke='#1a2b4a', sw=2):
    s.raw(f'<polygon points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def curve(s, pts, c, w=3.5, dash=None):
    dd = f' stroke-dasharray="{dash}"' if dash else ''
    s.raw(f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="none" stroke="{c}" stroke-width="{w}"{dd}/>')

# ================= 1. DCS IO card types =================
slug = 'dcs-io-card-types-explained'
A, A2, L = '#0f766e', '#134e4a', '#f0fdfa'

s = S(520, 'DCS IO card types block diagram from field devices through marshalling to AI, AO, DI and DO cards and the controller')
s.head('DCS IO Card Types: Field to Controller', A2)
s.t(120, 62, 'Field devices', 17, GREY, 'bold')
s.t(310, 62, 'Cabinet', 17, GREY, 'bold')
s.t(500, 62, 'IO cards', 17, GREY, 'bold')
s.t(710, 62, 'CPU', 17, GREY, 'bold')
rows = [(['Transmitter', '4 to 20 mA, HART'], ['AI card', 'reads analog'], 1),
        (['Valve positioner', '4 to 20 mA'], ['AO card', 'drives analog'], -1),
        (['Limit switch', '24 VDC contact'], ['DI card', 'reads contacts'], 1),
        (['Solenoid valve', 'on or off'], ['DO card', 'drives on or off'], -1)]
s.box(250, 76, 120, 374, ['Marshalling', 'cabinet', 'with surge', 'protection'], '#f3f4f6', GREY, size=17)
s.box(640, 76, 140, 374, ['Controller', 'reads and', 'writes', 'digital', 'values'], L, A, size=17)
for i, (fd, cd, d) in enumerate(rows):
    y = 80 + i * 95; yc = y + 38
    s.box(20, y, 200, 76, fd, '#ffffff', A2, size=17)
    s.box(400, y, 200, 76, cd, L, A, size=17)
    if d > 0:
        s.ar(220, yc, 248, yc, A2); s.ar(370, yc, 398, yc, A2); s.ar(600, yc, 638, yc, A2)
    else:
        s.ar(248, yc, 222, yc, '#b45309'); s.ar(398, yc, 372, yc, '#b45309'); s.ar(638, yc, 602, yc, '#b45309')
s.t(400, 490, 'Inputs flow right, outputs flow left. Cards have 8, 16 or 32 channels.', 17, GREY)
fig(slug, 'dcs-io-card-types-field-to-controller-diagram',
    'DCS IO card types block diagram with AI, AO, DI and DO cards and field devices',
    'Diagram by Instrumentation Blog of the four DCS IO card types, showing which field devices wire to AI, AO, DI and DO cards through the marshalling cabinet.',
    'The Four Basic DCS IO Card Types', s.svg())

s = S(600, 'Flowchart for selecting DCS IO cards on a new project: count signals, add spares, choose redundancy and confirm HART')
s.head('Selecting DCS IO Cards for a Project', A2)
s.box(200, 56, 400, 64, ['1 Count signals by type', 'from the instrument index'], L, A, size=17)
s.ar(400, 120, 400, 146)
s.box(200, 148, 400, 64, ['2 Add spare channels', 'typically 20 percent'], L, A, size=17)
s.ar(400, 212, 400, 236)
s.dia(400, 290, 380, 108, ['3 Safety, production', 'or equipment loop?'], '#fff7e6', A2, size=17)
s.box(20, 258, 150, 64, ['Simplex', 'card'], '#ffffff', GREY, size=17)
s.box(630, 258, 150, 64, ['Redundant', 'card pair'], '#ffffff', A, size=17)
s.ar(210, 290, 172, 290); s.ar(590, 290, 628, 290)
s.t(191, 280, 'No', 17, GREY, 'bold'); s.t(609, 280, 'Yes', 17, A, 'bold')
s.box(180, 404, 440, 64, ['4 Confirm HART pass through', 'if smart diagnostics are used'], L, A, size=17)
s.pl([(95, 322), (95, 436), (178, 436)]); s.pl([(705, 322), (705, 436), (622, 436)])
s.ar(400, 468, 400, 496)
s.box(180, 498, 440, 64, ['Tip: group channels', 'by process area'], '#ffffff', A2, size=17)
fig(slug, 'dcs-io-card-types-selection-flowchart',
    'Flowchart for selecting DCS IO cards with spare capacity, redundancy and HART checks',
    'Diagram by Instrumentation Blog of the DCS IO card selection steps: count signals, add 20 percent spares, choose simplex or redundant cards and confirm HART.',
    'Selecting Cards for a New Project', s.svg())

s = S(500, 'Comparison of dedicated and universal DCS IO cards and of simplex and redundant cards')
s.head('Dedicated vs Universal, Simplex vs Redundant', A2)
for x, ttl, lines, c in [(25, 'Dedicated cards', ['Lower cost per channel', 'Simpler to troubleshoot', 'More spare part types'], GREY),
                         (420, 'Universal IO cards', ['Software sets AI, AO, DI', 'or DO per channel', 'One spare covers any type', 'Higher cost per channel'], A)]:
    rect(s, x, 60, 355, 180, '#ffffff', c, 2.5, 12)
    rect(s, x, 60, 355, 44, c, c, 2.5, 12)
    s.t(x + 177, 89, ttl, 19, '#ffffff', 'bold')
    for i, ln in enumerate(lines): s.t(x + 20, 134 + i * 30, ln, 17, '#1a2b4a', 'normal', 'start')
s.box(25, 268, 355, 110, ['Simplex card', 'No backup: a failure loses', 'every signal on the card'], '#fef2f2', RED, size=17)
s.box(420, 268, 355, 110, ['Redundant pair', 'Standby card takes over', 'within milliseconds'], L, A, size=17)
s.box(25, 402, 750, 66, ['Plan about 20 percent spare channels', 'Higher density saves space but one failure hits more signals'], '#f9fafb', A2, size=17)
fig(slug, 'dcs-io-card-types-dedicated-universal-infographic',
    'Dedicated vs universal IO cards and simplex vs redundant cards compared',
    'Diagram by Instrumentation Blog comparing dedicated and universal DCS IO cards, and simplex cards with redundant card pairs that switch over within milliseconds.',
    'Dedicated Cards vs Universal I/O', s.svg())

# ================= 2. Flow nozzle vs orifice vs venturi =================
slug = 'flow-nozzle-vs-orifice-plate-vs-venturi'
A, A2, L = '#c2410c', '#7c2d12', '#fff7ed'
s = S(560, 'Flow nozzle, orifice plate and Venturi tube cross sections with pressure taps and discharge coefficients')
s.head('Orifice Plate, Flow Nozzle and Venturi Geometry', A2)
WALL = '#374151'
def pipe_tap(s, x, yt, lab):
    s.ln(x, yt, x, yt - 24, A2, 3); dot(s, x, yt - 24, A2, 4); s.t(x, yt - 32, lab, 17, A2, 'bold')
def flowarrow(s, y): s.ar(50, y, 100, y, '#2563eb', 3)
# band 1 orifice
yc = 135; yt, yb = yc - 40, yc + 40
s.ln(40, yt, 520, yt, WALL, 4); s.ln(40, yb, 520, yb, WALL, 4)
rect(s, 256, yt, 8, 22, A, A2, 1.5); rect(s, 256, yb - 22, 8, 22, A, A2, 1.5)
flowarrow(s, yc)
path(s, f'M264 {yc-18} Q300 {yc-8} 330 {yc-10} Q400 {yc-18} 470 {yc-36}', '#2563eb', 2, dash='6 5')
path(s, f'M264 {yc+18} Q300 {yc+8} 330 {yc+10} Q400 {yc+18} 470 {yc+36}', '#2563eb', 2, dash='6 5')
pipe_tap(s, 230, yt, 'HP'); pipe_tap(s, 290, yt, 'LP')
for i, ln in enumerate(['Orifice plate', 'Cd 0.595 to 0.644', 'Loss 40 to 90% of DP']):
    s.t(550, yc - 22 + i * 26, ln, 18 if i == 0 else 17, A2 if i == 0 else '#1a2b4a', 'bold' if i == 0 else 'normal', 'start')
# band 2 nozzle
yc = 285; yt, yb = yc - 40, yc + 40
s.ln(40, yt, 520, yt, WALL, 4); s.ln(40, yb, 520, yb, WALL, 4)
s.raw(f'<path d="M200 {yt} Q235 {yt} 252 {yc-18} L300 {yc-18} L300 {yt} Z" fill="{A}" stroke="{A2}" stroke-width="1.5"/>')
s.raw(f'<path d="M200 {yb} Q235 {yb} 252 {yc+18} L300 {yc+18} L300 {yb} Z" fill="{A}" stroke="{A2}" stroke-width="1.5"/>')
flowarrow(s, yc)
path(s, f'M300 {yc-18} Q380 {yc-22} 470 {yc-36}', '#2563eb', 2, dash='6 5'); path(s, f'M300 {yc+18} Q380 {yc+22} 470 {yc+36}', '#2563eb', 2, dash='6 5')
pipe_tap(s, 150, yt, 'HP'); pipe_tap(s, 340, yt, 'LP')
for i, ln in enumerate(['Flow nozzle', 'Cd 0.96 to 0.995', 'Loss 30 to 80% of DP']):
    s.t(550, yc - 22 + i * 26, ln, 18 if i == 0 else 17, A2 if i == 0 else '#1a2b4a', 'bold' if i == 0 else 'normal', 'start')
# band 3 venturi
yc = 435; yt, yb = yc - 40, yc + 40
s.pl([(40, yt), (140, yt), (220, yc - 18), (270, yc - 18), (460, yt), (520, yt)], WALL, 4, False)
s.pl([(40, yb), (140, yb), (220, yc + 18), (270, yc + 18), (460, yb), (520, yb)], WALL, 4, False)
flowarrow(s, yc)
pipe_tap(s, 100, yt, 'HP'); s.ln(245, yc - 18, 245, yt - 24, A2, 3); dot(s, 245, yt - 24, A2, 4); s.t(245, yt - 32, 'LP', 17, A2, 'bold')
for i, ln in enumerate(['Venturi tube', 'Cd 0.984 to 0.995', 'Loss 5 to 20% of DP']):
    s.t(550, yc - 22 + i * 26, ln, 18 if i == 0 else 17, A2 if i == 0 else '#1a2b4a', 'bold' if i == 0 else 'normal', 'start')
s.t(400, 535, 'All three: Q = Cd × (π/4) × d² × √(2ΔP/ρ) ÷ √(1 minus β⁴)', 18, A2, 'bold')
fig(slug, 'flow-nozzle-orifice-plate-venturi-geometry-diagram',
    'Flow nozzle, orifice plate and Venturi tube cross sections with HP and LP taps',
    'Diagram by Instrumentation Blog of the orifice plate, flow nozzle and Venturi tube geometry, with their pressure taps, discharge coefficients and permanent pressure loss.',
    'How All Three DP Flow Meters Work', s.svg())

s = S(500, 'Flowchart for choosing between a flow nozzle, Venturi tube and orifice plate')
s.head('Choosing a DP Primary Element', A2)
s.box(230, 54, 340, 52, ['Process fluid and conditions'], L, A, size=17)
s.ar(300, 106, 300, 124)
s.dia(300, 178, 380, 104, ['Steam, hot gas or', 'high velocity?'], '#fff7e6', A2, size=17)
s.box(545, 146, 235, 64, ['Flow nozzle', 'ISO 5167 part 3'], L, A, size=17)
s.ar(490, 178, 543, 178); s.t(515, 170, 'Yes', 17, A, 'bold')
s.ar(300, 230, 300, 256); s.t(318, 248, 'No', 17, GREY, 'bold', 'start')
s.dia(300, 310, 380, 104, ['Dirty fluid or loss', 'must be low?'], '#fff7e6', A2, size=17)
s.box(545, 278, 235, 64, ['Venturi tube', 'ISO 5167 part 4'], L, A, size=17)
s.ar(490, 310, 543, 310); s.t(515, 302, 'Yes', 17, A, 'bold')
s.ar(300, 362, 300, 396); s.t(318, 384, 'No', 17, GREY, 'bold', 'start')
s.box(110, 398, 380, 70, ['Orifice plate, ISO 5167 part 2', 'clean liquid or gas, lowest cost'], '#ffffff', A2, size=17)
fig(slug, 'flow-nozzle-orifice-venturi-selection-flowchart',
    'Flowchart choosing a flow nozzle, Venturi tube or orifice plate by fluid and pressure loss',
    'Diagram by Instrumentation Blog of a selection flow: flow nozzle for steam or high velocity, Venturi for dirty fluids or low loss, otherwise an orifice plate.',
    'DP Flow Meter Primary Element Selector', s.svg())

s = S(520, 'Range chart of permanent pressure loss and cards with discharge coefficient, accuracy and length for three DP flow elements')
s.head('Pressure Loss, Cd and Accuracy Compared', A2)
s.t(400, 66, 'Permanent pressure loss, percent of measured DP', 17, GREY, 'bold')
x0, W = 230, 520
for k in range(5):
    x = x0 + k * W / 4; s.ln(x, 80, x, 238, '#e5e7eb', 1.5); s.t(x, 260, f'{k*25}%', 17, GREY)
for i, (lab, lo, hi, c) in enumerate([('Orifice plate', 40, 90, '#9a3412'), ('Flow nozzle', 30, 80, A), ('Venturi tube', 5, 20, '#fb923c')]):
    y = 92 + i * 48
    s.t(40, y + 22, lab, 17, A2, 'bold', 'start')
    xa, xb = x0 + lo / 100 * W, x0 + hi / 100 * W
    rect(s, xa, y, xb - xa, 32, c, c, 1, 6)
    txt = f'{lo} to {hi}%'
    if xb - xa > 120: s.t((xa + xb) / 2, y + 22, txt, 17, '#ffffff', 'bold')
    else: s.t(xb + 10, y + 22, txt, 17, A2, 'bold', 'start')
for i, (ttl, lines) in enumerate([('Orifice plate', ['Cd 0.595 to 0.644', 'Accuracy ±0.5 to ±2%', 'Plate thickness only']),
                                  ('Flow nozzle', ['Cd 0.96 to 0.995', 'Accuracy ±0.5 to ±1%', 'Length 1 to 2 D']),
                                  ('Venturi tube', ['Cd 0.984 to 0.995', 'Accuracy ±0.5 to ±1%', 'Length 6 to 12 D'])]):
    s.box(25 + i * 255, 290, 240, 150, [ttl] + lines, L if i == 1 else '#ffffff', A if i == 1 else A2, size=17)
s.t(400, 485, 'Accuracy is percent of rate. D is the pipe diameter.', 17, GREY)
fig(slug, 'flow-nozzle-orifice-venturi-pressure-loss-infographic',
    'Flow nozzle vs orifice plate vs Venturi permanent pressure loss, Cd and accuracy chart',
    'Diagram by Instrumentation Blog comparing permanent pressure loss, discharge coefficient, accuracy and length of the orifice plate, flow nozzle and Venturi tube.',
    'Flow Nozzle vs Orifice Plate vs Venturi: Side-by-Side', s.svg())

# ================= 3. Impulse line slope =================
slug = 'impulse-line-installation-slope'
A, A2, L = '#1d4ed8', '#1e3a8a', '#eff6ff'
s = S(520, 'Impulse line installation slope for gas service with transmitter above the tap and liquid service with transmitter below')
s.head('Impulse Line Slope: Gas vs Liquid Service', A2)
s.ln(400, 56, 400, 500, '#e5e7eb', 2)
# gas panel: pipe at bottom, transmitter above
rect(s, 30, 400, 350, 50, '#e5e7eb', '#374151', 2.5, 4); s.t(205, 432, 'Gas process pipe', 17, '#374151', 'bold')
s.pl([(110, 400), (110, 310), (300, 280), (300, 190)], A, 5, False)
rect(s, 255, 120, 90, 70, L, A, 2.5, 8); s.t(300, 162, 'TX', 18, A2, 'bold')
for (x, y) in [(150, 304), (190, 298), (230, 291), (110, 340), (110, 370)]:
    s.raw(f'<circle cx="{x}" cy="{y+12}" r="5" fill="#0ea5e9"/>')
s.ar(260, 312, 160, 328, '#0ea5e9', 2.5)
s.t(60, 120, 'Transmitter', 17, A2, 'bold', 'start'); s.t(60, 144, 'above the tap', 17, A2, 'normal', 'start')
s.t(115, 250, 'Line falls to process', 17, '#1a2b4a', 'normal', 'start')
s.t(205, 490, 'Condensate drains back to the pipe', 17, A2, 'bold')
# liquid panel: pipe at top, transmitter below
rect(s, 420, 90, 350, 50, '#dbeafe', '#374151', 2.5, 4); s.t(595, 122, 'Liquid process pipe', 17, '#374151', 'bold')
s.pl([(500, 140), (500, 240), (690, 270), (690, 340)], A, 5, False)
rect(s, 645, 340, 90, 70, L, A, 2.5, 8); s.t(690, 382, 'TX', 18, A2, 'bold')
for (x, y) in [(650, 252), (610, 246), (570, 239), (500, 200), (500, 170)]:
    s.raw(f'<circle cx="{x}" cy="{y+12}" r="6" fill="#ffffff" stroke="#0ea5e9" stroke-width="2"/>')
s.ar(640, 290, 540, 274, '#0ea5e9', 2.5)
s.t(440, 360, 'Transmitter', 17, A2, 'bold', 'start'); s.t(440, 384, 'below the tap', 17, A2, 'normal', 'start')
s.t(440, 315, 'Line rises to process', 17, '#1a2b4a', 'normal', 'start')
s.t(595, 490, 'Gas bubbles vent up to the pipe', 17, A2, 'bold')
fig(slug, 'impulse-line-installation-gas-liquid-slope-diagram',
    'Impulse line installation slope for gas and liquid service with transmitter position',
    'Diagram by Instrumentation Blog of sloped impulse lines: transmitter above the tap so condensate drains in gas service, and below the tap so gas vents in liquid service.',
    'Why Are Impulse Lines Installed in a Sloping Manner?', s.svg())

s = S(570, 'Flowchart choosing impulse line slope direction and transmitter position for gas, liquid and steam service')
s.head('Choosing Impulse Line Slope by Service', A2)
s.box(230, 54, 340, 56, ['What can collect in the line?'], L, A, size=17)
s.ar(330, 110, 142, 158); s.ar(400, 110, 400, 158); s.ar(470, 110, 657, 158)
for i, (lines, c) in enumerate([(['Gas', 'Condensate can collect', 'Transmitter above tap', 'Line falls to process', 'liquid drains back'], A),
                                (['Liquid', 'Gas bubbles trapped', 'Transmitter below tap', 'Line rises to process', 'gas vents to process'], '#0891b2'),
                                (['Steam', 'Hot vapour condenses', 'Transmitter below tap', 'Filled condensate legs', 'protect the sensor'], '#b45309')]):
    s.box(25 + i * 258, 160, 235, 160, lines, '#ffffff', c, size=17)
for x in (142, 400, 657): s.ar(x, 320, x if x == 400 else (300 if x < 400 else 500), 378)
s.box(150, 380, 500, 64, ['Continuous slope 1:10 to 1:12', 'no sags, low points or traps'], L, A, size=17)
s.ar(400, 444, 400, 476)
s.box(150, 478, 500, 64, ['Vents at high points, drains at low', 'points, HP and LP run together'], '#ffffff', A2, size=17)
fig(slug, 'impulse-line-installation-slope-direction-flowchart',
    'Flowchart for impulse line slope direction and transmitter position in gas, liquid and steam service',
    'Diagram by Instrumentation Blog choosing impulse line slope by service: what can collect, where the transmitter sits, and the continuous 1:10 to 1:12 slope.',
    'Impulse Line Slope and Routing Rules by Service', s.svg())

s = S(480, 'Impulse line installation slope of 1:10 to 1:12 shown as a triangle with the seven reasons for sloping')
s.head('Impulse Line Installation: Slope and Reasons', A2)
poly(s, [(40, 300), (340, 300), (340, 270)], L, A, 2.5)
s.t(190, 328, 'Run: 10 to 12 units', 17, A2, 'bold')
s.t(350, 292, 'Drop 1', 17, A2, 'bold', 'start')
s.t(40, 110, 'Typical slope', 18, A2, 'bold', 'start')
s.t(40, 146, '1:10 to 1:12', 26, A, 'bold', 'start')
s.t(40, 182, '1:10 is about 5.7°', 17, '#1a2b4a', 'normal', 'start')
s.t(40, 208, '1:12 is about 4.8°', 17, '#1a2b4a', 'normal', 'start')
s.t(40, 380, 'Adjust for fluid, condensation risk,', 17, GREY, 'normal', 'start')
s.t(40, 404, 'temperature, pressure and length', 17, GREY, 'normal', 'start')
reasons = ['Drains condensate in gas lines', 'Vents trapped gas in liquid lines', 'Stops debris from settling',
           'Reduces water hammer', 'Handles phase changes', 'Improves accuracy', 'Eases flushing and draining']
s.t(440, 82, 'Why slope the line', 18, A2, 'bold', 'start')
for i, r in enumerate(reasons):
    num(s, 450, 112 + i * 44, i + 1, A, 14); s.t(474, 118 + i * 44, r, 17, '#1a2b4a', 'normal', 'start')
s.t(400, 455, 'Keep the same slope end to end: no sags, low points or traps', 17, A2, 'bold')
fig(slug, 'impulse-line-installation-slope-ratio-infographic',
    'Impulse line installation slope ratio 1:10 to 1:12 with seven reasons for sloping',
    'Diagram by Instrumentation Blog of the typical 1:10 to 1:12 impulse line slope and the seven reasons the article gives for installing lines on a slope.',
    'Important Considerations for Impulse Line Installation', s.svg())

# ================= 4. ISO 17025 =================
slug = 'iso-17025-calibration-laboratory-requirements'
A, A2, L = '#4338ca', '#312e81', '#eef2ff'
s = S(470, 'ISO 17025 clause structure with general, structural, resource, process and management requirements in clauses 4 to 8')
s.head('ISO/IEC 17025:2017 Requirement Clauses', A2)
rect(s, 14, 54, 772, 40, '#f3f4f6', GREY, 1.5, 8)
s.t(400, 80, 'Clauses 1 to 3: scope, references and definitions', 17, GREY, 'bold')
cols = [('4', 'General', ['Impartiality', 'Confidential', 'information']),
        ('5', 'Structural', ['Legal entity', 'Organisation', 'Scope of work']),
        ('6', 'Resource', ['Personnel', 'Facilities', 'Equipment', 'Traceability']),
        ('7', 'Process', ['Methods', 'Uncertainty', 'Records', 'Reports']),
        ('8', 'Management', ['Option A or B', 'Documents', 'Internal audits', 'Corrective', 'action'])]
for i, (n, ttl, items) in enumerate(cols):
    x = 14 + i * 156; hl = n in ('6', '7')
    rect(s, x, 110, 148, 264, L if hl else '#ffffff', A if hl else A2, 3 if hl else 2, 10)
    rect(s, x, 110, 148, 64, A if hl else A2, A if hl else A2, 2, 10)
    s.t(x + 74, 136, f'Clause {n}', 18, '#ffffff', 'bold'); s.t(x + 74, 162, ttl, 17, '#ffffff', 'bold')
    for k, it in enumerate(items): s.t(x + 74, 210 + k * 34, it, 17, '#1a2b4a')
s.t(400, 412, 'Clause 6 sets technical competence. Clause 7 is the largest clause.', 17, A2, 'bold')
s.t(400, 442, 'Clause 7.8 sets what a calibration certificate must contain.', 17, GREY)
fig(slug, 'iso-17025-clause-structure-diagram',
    'ISO 17025 clause structure diagram showing clauses 4 to 8 and what each covers',
    'Diagram by Instrumentation Blog of the ISO/IEC 17025:2017 requirement clauses 4 to 8, from impartiality and resources to process and management system.',
    'The Five-Clause Structure of ISO/IEC 17025:2017', s.svg())

s = S(580, 'Flowchart for checking that a calibration certificate meets ISO 17025 clause 7.8')
s.head('Checking a Calibration Certificate', A2)
checks = ['1 Accreditation logo and number', '2 Item within accredited scope', '3 Calibration date and results per point',
          '4 Expanded uncertainty, k = 2', '5 Reference standards identified', '6 Decision rule stated for PASS']
for i, c in enumerate(checks):
    y = 56 + i * 72
    s.box(40, y, 440, 50, [c], L if i % 2 == 0 else '#ffffff', A, size=17, bold_first=False)
    s.ln(480, y + 25, 530, y + 25, RED, 2)
    if i < 5: s.ar(260, y + 50, 260, y + 70); s.t(272, y + 66, 'Yes', 17, GREEN, 'bold', 'start')
s.ln(530, 81, 530, 441, RED, 2)
s.ar(530, 261, 572, 261, RED)
s.t(518, 200, 'No', 17, RED, 'bold', 'end')
s.box(574, 196, 206, 130, ['Not compliant', 'query the lab or', 'calibrate again'], '#fef2f2', RED, size=17)
s.ar(260, 466, 260, 494); s.t(272, 488, 'Yes', 17, GREEN, 'bold', 'start')
s.box(40, 496, 440, 64, ['All present', 'certificate meets clause 7.8'], '#f0fdf4', GREEN, size=17)
fig(slug, 'iso-17025-calibration-certificate-check-flowchart',
    'Flowchart checking an ISO 17025 calibration certificate for scope, uncertainty and decision rule',
    'Diagram by Instrumentation Blog of the checks an engineer makes on an accredited calibration certificate under clause 7.8, from accreditation number to decision rule.',
    'What a Valid ISO/IEC 17025 Calibration Certificate Must Contain', s.svg())

s = S(500, 'Measurement traceability chain from SI units and national metrology institutes down to a field instrument')
s.head('ISO 17025 Measurement Traceability Chain', A2)
levels = ['SI unit definitions', 'National metrology institute', 'Accredited secondary laboratory', 'Field calibrator', 'Field instrument in the plant']
shades = ['#312e81', '#4338ca', '#6366f1', '#a5b4fc', '#e0e7ff']
for i, lv in enumerate(levels):
    w = 220 + i * 80; x = 290 - w / 2; y = 62 + i * 74
    rect(s, x, y, w, 58, shades[i], A2, 1.5, 8)
    s.t(290, y + 35, lv, 17, '#ffffff' if i < 3 else A2, 'bold')
for i in range(4): s.ar(585, 92 + i * 74, 585, 154 + i * 74, A2)
s.t(605, 200, 'Each level', 17, A2, 'bold', 'start')
s.t(605, 224, 'calibrates the', 17, '#1a2b4a', 'normal', 'start')
s.t(605, 248, 'one below with a', 17, '#1a2b4a', 'normal', 'start')
s.t(605, 272, 'certificate and', 17, '#1a2b4a', 'normal', 'start')
s.t(605, 296, 'stated uncertainty', 17, '#1a2b4a', 'normal', 'start')
s.t(400, 450, 'Expired certificates or an unknown source break the chain', 17, RED, 'bold')
s.t(400, 478, 'ILAC MRA: results accepted in member countries without retesting', 17, GREY)
fig(slug, 'iso-17025-measurement-traceability-chain-infographic',
    'Measurement traceability chain from SI units to a field instrument under ISO 17025',
    'Diagram by Instrumentation Blog of the unbroken traceability chain from SI units and national metrology institutes down through accredited labs to a field instrument.',
    'Measurement Traceability: The Core Requirement', s.svg())

# ================= 5. Orifice plate vs venturi tube =================
slug = 'orifice-plate-vs-venturi-tube'
A, A2, L = '#15803d', '#14532d', '#f0fdf4'
OR = '#c2410c'
s = S(540, 'Orifice plate between flanges with vena contracta, and Venturi tube with converging inlet, throat and diverging outlet')
s.head('Orifice Plate vs Venturi Tube Construction', A2)
yc = 150; yt, yb = yc - 50, yc + 50
s.ln(40, yt, 760, yt, '#374151', 4); s.ln(40, yb, 760, yb, '#374151', 4)
for xx in (362, 390): rect(s, xx, yt - 20, 18, 140, '#d1d5db', '#374151', 1.5)
rect(s, 380, yt, 10, 28, OR, OR, 1); rect(s, 380, yb - 28, 10, 28, OR, OR, 1)
s.ar(50, yc, 110, yc, '#2563eb', 3)
path(s, f'M390 {yc-22} Q430 {yc-10} 460 {yc-10} Q560 {yc-14} 700 {yc-46}', '#2563eb', 2, dash='6 5')
path(s, f'M390 {yc+22} Q430 {yc+10} 460 {yc+10} Q560 {yc+14} 700 {yc+46}', '#2563eb', 2, dash='6 5')
for x, lab in ((320, 'HP'), (440, 'LP')):
    s.ln(x, yt, x, yt - 26, A2, 3); dot(s, x, yt - 26, A2, 4); s.t(x, yt - 34, lab, 17, A2, 'bold')
s.t(520, 76, 'Vena contracta', 17, '#2563eb', 'bold', 'start'); s.ar(560, 84, 466, 140, '#2563eb', 2)
s.t(160, 76, 'Thin plate', 17, OR, 'bold', 'start'); s.ar(220, 84, 378, 118, OR, 2)
s.t(40, 236, 'Orifice plate: sudden restriction, high permanent loss', 18, OR, 'bold', 'start')
yc = 380; yt, yb = yc - 50, yc + 50
s.pl([(40, yt), (200, yt), (300, yc - 24), (370, yc - 24), (640, yt), (760, yt)], '#374151', 4, False)
s.pl([(40, yb), (200, yb), (300, yc + 24), (370, yc + 24), (640, yb), (760, yb)], '#374151', 4, False)
s.raw(f'<polygon points="200,{yt} 300,{yc-24} 370,{yc-24} 640,{yt}" fill="#e5e7eb"/>')
s.raw(f'<polygon points="200,{yb} 300,{yc+24} 370,{yc+24} 640,{yb}" fill="#e5e7eb"/>')
s.ar(50, yc, 110, yc, '#2563eb', 3)
s.ln(150, yt, 150, yt - 26, A2, 3); dot(s, 150, yt - 26, A2, 4); s.t(150, yt - 34, 'HP', 17, A2, 'bold')
s.ln(335, yc - 24, 335, yt - 26, A2, 3); dot(s, 335, yt - 26, A2, 4); s.t(335, yt - 34, 'LP', 17, A2, 'bold')
s.t(230, 456, 'Converging inlet', 17, A, 'bold'); s.t(335, 480, 'Throat', 17, A, 'bold'); s.t(530, 456, 'Diverging outlet', 17, A, 'bold')
s.t(40, 522, 'Venturi tube: gradual restriction, most pressure recovers', 18, A, 'bold', 'start')
fig(slug, 'orifice-plate-vs-venturi-tube-construction-diagram',
    'Orifice plate vs Venturi tube construction diagram with pressure taps and vena contracta',
    'Diagram by Instrumentation Blog of an orifice plate between flanges forming a vena contracta, and a Venturi tube with converging inlet, throat and diverging outlet.',
    'Orifice Plate vs Venturi Tube: An Introduction', s.svg())

s = S(570, 'Flowchart for choosing between an orifice plate and a Venturi tube by fluid, space and energy cost')
s.head('Orifice Plate or Venturi Tube?', A2)
def res(y, lines, c, fill): s.box(545, y - 35, 235, 70, lines, fill, c, size=17)
s.dia(280, 118, 360, 96, ['Dirty or slurry', 'fluid?'], '#fefce8', A2, size=17)
res(118, ['Venturi tube', 'no clogging, less wear'], A, L)
s.ar(460, 118, 543, 118); s.t(500, 110, 'Yes', 17, A, 'bold')
s.ar(280, 166, 280, 200); s.t(292, 190, 'No', 17, GREY, 'bold', 'start')
s.dia(280, 248, 360, 96, ['Installation space', 'limited?'], '#fefce8', A2, size=17)
res(248, ['Orifice plate', 'short, between flanges'], OR, '#fff7ed')
s.ar(460, 248, 543, 248); s.t(500, 240, 'Yes', 17, A, 'bold')
s.ar(280, 296, 280, 330); s.t(292, 320, 'No', 17, GREY, 'bold', 'start')
s.dia(280, 378, 360, 96, ['Large line, energy', 'cost matters?'], '#fefce8', A2, size=17)
res(378, ['Venturi tube', 'lowest pressure loss'], A, L)
s.ar(460, 378, 543, 378); s.t(500, 370, 'Yes', 17, A, 'bold')
s.ar(280, 426, 280, 460); s.t(292, 450, 'No', 17, GREY, 'bold', 'start')
s.box(130, 462, 300, 70, ['Orifice plate', 'lowest initial cost'], '#fff7ed', OR, size=17)
s.t(660, 470, 'Compare life cycle', 17, GREY, 'normal'); s.t(660, 494, 'cost, not only price', 17, GREY, 'normal')
fig(slug, 'orifice-plate-vs-venturi-tube-selection-flowchart',
    'Flowchart choosing an orifice plate or Venturi tube by fluid, space and pressure loss',
    'Diagram by Instrumentation Blog of a selection flow between an orifice plate and a Venturi tube based on dirty fluids, installation space and energy cost.',
    'How to Choose Between an Orifice Plate and a Venturi Tube', s.svg())

s = S(500, 'Pressure profile along the pipe through an orifice plate and a Venturi tube showing permanent pressure loss')
s.head('Pressure Along the Pipe: Orifice vs Venturi', A2)
x0, x1, y0, y1 = 90, 760, 80, 380
s.ln(x0, y1, x1, y1, '#1a2b4a', 2.5); s.ln(x0, y0, x0, y1, '#1a2b4a', 2.5)
s.t(x0 + 8, 74, 'Pressure', 17, GREY, 'bold', 'start'); s.t(x1, 406, 'Position along pipe', 17, GREY, 'bold', 'end')
s.ln(x0, 110, x1, 110, '#9ca3af', 1.5, '6 6'); s.t(x1, 100, 'Upstream pressure', 17, GREY, 'normal', 'end')
s.ln(340, y0 + 20, 340, y1, '#e5e7eb', 2, '4 4'); s.t(340, 406, 'Restriction', 17, GREY)
orf = [(x0, 110), (320, 110), (335, 116)]
for k in range(1, 21):
    u = k / 20; orf.append((340 + 60 * u, 116 + (335 - 116) * math.sin(u * math.pi / 2)))
for k in range(1, 31):
    u = k / 30; orf.append((400 + 220 * u, 335 - (335 - 240) * (1 - (1 - u) ** 2)))
orf.append((x1, 240))
ven = [(x0, 110), (280, 110)]
for k in range(1, 21):
    u = k / 20; ven.append((280 + 80 * u, 110 + (290 - 110) * (1 - math.cos(u * math.pi)) / 2))
ven.append((400, 290))
for k in range(1, 31):
    u = k / 30; ven.append((400 + 260 * u, 290 - (290 - 130) * (1 - math.cos(u * math.pi)) / 2))
ven.append((x1, 130))
curve(s, orf, OR, 4); curve(s, ven, A, 4)
s.raw(f'<line x1="720" y1="112" x2="720" y2="236" stroke="{OR}" stroke-width="2.5" marker-end="url(#ah)"/>')
s.t(712, 200, 'High loss', 17, OR, 'bold', 'end')
s.t(712, 150, 'Small loss', 17, A, 'bold', 'end')
s.ln(x0 + 10, 440, x0 + 60, 440, OR, 4); s.t(x0 + 72, 446, 'Orifice plate: sharp drop, poor recovery', 17, '#1a2b4a', 'normal', 'start')
s.ln(x0 + 10, 474, x0 + 60, 474, A, 4); s.t(x0 + 72, 480, 'Venturi tube: smooth drop, most pressure recovers', 17, '#1a2b4a', 'normal', 'start')
fig(slug, 'orifice-plate-vs-venturi-tube-pressure-profile-chart',
    'Orifice plate vs Venturi tube pressure profile showing drop, recovery and permanent loss',
    'Diagram by Instrumentation Blog of pressure along the pipe: the orifice plate drops sharply and recovers poorly, while the Venturi tube recovers most of its pressure.',
    'Orifice Plate vs Venturi Tube: 15 Key Differences', s.svg())

# ================= 6. PLC multiple outputs =================
slug = 'plc-multiple-outputs-configuration'
A, A2, L = '#7e22ce', '#581c87', '#faf5ff'
def contact(s, x, y, lab, c=A2):
    s.ln(x - 9, y - 13, x - 9, y + 13, c, 3); s.ln(x + 9, y - 13, x + 9, y + 13, c, 3)
    s.t(x, y - 20, lab, 17, c, 'bold')
def coil(s, x, y, lab, c=A):
    circ(s, x, y, 14, '#ffffff', c, 3); s.t(x, y - 22, lab, 17, c, 'bold')
def wire(s, pts): s.pl(pts, '#1a2b4a', 2.5, False)
s = S(600, 'PLC multiple outputs configuration ladder rungs for parallel, series interlocked, sequenced and marker bit methods')
s.head('4 Ways to Wire Multiple Outputs', A2)
LR, RR = 40, 760
s.ln(LR, 56, LR, 586, '#1a2b4a', 4); s.ln(RR, 56, RR, 586, '#1a2b4a', 4)
def rung(y, contacts, coilx, coillab):
    xs = [LR]
    for (x, lab) in contacts: wire(s, [(xs[-1], y), (x - 9, y)]); contact(s, x, y, lab); xs.append(x + 9)
    wire(s, [(xs[-1], y), (coilx - 14, y)]); coil(s, coilx, y, coillab); wire(s, [(coilx + 14, y), (RR, y)])
s.t(56, 76, '1 Parallel outputs', 17, A, 'bold', 'start')
rung(108, [(260, 'Start')], 620, 'Pump_A')
wire(s, [(480, 108), (480, 166), (606, 166)]); coil(s, 620, 166, 'Pump_B'); wire(s, [(634, 166), (RR, 166)])
s.t(56, 200, '2 Series interlocked', 17, A, 'bold', 'start')
rung(236, [(260, 'Start'), (410, 'Permissive')], 620, 'Pump_C')
s.t(56, 280, '3 Sequenced outputs', 17, A, 'bold', 'start')
rung(318, [(260, 'A')], 620, 'Out A')
rung(372, [(260, 'A'), (360, 'B')], 620, 'Out B')
rung(426, [(260, 'A'), (360, 'B'), (460, 'C')], 620, 'Out C')
s.t(56, 466, '4 Marker bit', 17, A, 'bold', 'start')
rung(502, [(260, 'Start')], 620, 'M_Bit')
rung(560, [(260, 'M_Bit'), ], 620, 'Out X')
fig(slug, 'plc-multiple-outputs-configuration-ladder-rungs-diagram',
    'PLC multiple outputs configuration ladder rungs for parallel, series, sequenced and marker bit methods',
    'Diagram by Instrumentation Blog of four ladder rung layouts for driving several outputs: parallel coils, series interlock, sequenced rungs and a marker bit.',
    '4 Ways to Configure Multiple Outputs in PLC Ladder Logic', s.svg())

s = S(580, 'Flowchart for choosing a PLC multiple outputs method: parallel, series interlocked, sequenced or marker bit')
s.head('Which Multiple Output Method?', A2)
ds = [(140, ['Devices act', 'independently', 'on one input?'], ['Parallel outputs', 'coils side by side', 'switch together']),
      (400, ['Output needs', 'a safety', 'permissive?'], ['Series interlocked', 'output plus a', 'permissive contact']),
      (660, ['Outputs must', 'switch in', 'strict order?'], ['Sequenced outputs', 'A, then A and B,', 'then A, B and C'])]
for i, (cx, q, r) in enumerate(ds):
    s.dia(cx, 160, 240, 140, q, '#fefce8', A2, size=17)
    s.ar(cx, 230, cx, 278); s.t(cx + 10, 262, 'Yes', 17, GREEN, 'bold', 'start')
    s.box(cx - 115, 280, 230, 104, r, L, A, size=17)
    if i < 2: s.ar(cx + 120, 160, cx + 140, 160); s.t(cx + 130, 146, 'No', 17, RED, 'bold')
s.pl([(780, 160), (790, 160), (790, 466), (612, 466)]); s.t(774, 146, 'No', 17, RED, 'bold')
s.box(190, 426, 420, 80, ['Marker bit method', 'one internal bit feeds many rungs'], L, A, size=17)
s.t(400, 550, 'Default to parallel outputs so one fault does not block another device', 17, GREY)
fig(slug, 'plc-multiple-outputs-configuration-method-flowchart',
    'Flowchart choosing parallel, series interlocked, sequenced or marker bit PLC outputs',
    'Diagram by Instrumentation Blog of how to pick a multiple output method in ladder logic, from independent parallel coils to sequenced rungs and marker bits.',
    'PLC Multiple Outputs Configuration Comparison Table', s.svg())

s = S(530, 'PLC sequence logic worked example with Input A 1, Input B 1 and Input C 0 giving outputs A and B on and C off')
s.head('Sequence Logic: Worked Example', A2)
for i, (lab, v) in enumerate([('Input A', 1), ('Input B', 1), ('Input C', 0)]):
    x = 90 + i * 220
    s.box(x, 60, 180, 76, [lab, f'= {v}'], '#ffffff' if v == 0 else L, GREY if v == 0 else A, size=19)
rows = [('Output_A = Input_A', '= 1', True), ('Output_B = 1 AND 1', '= 1', True), ('Output_C = 1 AND 1 AND 0', '= 0', False)]
for i, (f, r, on) in enumerate(rows):
    y = 170 + i * 92
    rect(s, 40, y, 540, 72, '#ffffff', A2, 2, 10)
    s.t(60, y + 44, f, 20, A2, 'bold', 'start'); s.t(560, y + 44, r, 20, A2, 'bold', 'end')
    rect(s, 600, y, 160, 72, GREEN if on else '#9ca3af', GREEN if on else '#6b7280', 2, 10)
    s.t(680, y + 46, 'ON' if on else 'OFF', 24, '#ffffff', 'bold')
s.t(400, 470, 'Output C waits until all three inputs are true.', 18, A2, 'bold')
s.t(400, 500, 'Each step adds one more series contact to force the order.', 17, GREY)
fig(slug, 'plc-multiple-outputs-configuration-boolean-example-infographic',
    'PLC sequence logic worked example with inputs A, B, C and outputs ON or OFF',
    'Diagram by Instrumentation Blog of the article worked example: with Input A 1, Input B 1 and Input C 0, outputs A and B are on and output C stays off.',
    'PLC Multiple Outputs Configuration: The Logic Behind the Rung', s.svg())

# ================= 7. RC and RL time constant =================
slug = 'rc-and-rl-time-constant-explained'
A, A2, L = '#be123c', '#881337', '#fff1f2'
s = S(500, 'RC and RL time constant circuits: source, switch, resistor with a capacitor or an inductor and their tau formulas')
s.head('RC and RL Circuits and Their Time Constants', A2)
s.ln(400, 56, 400, 490, '#e5e7eb', 2)
for ox, kind in ((0, 'RC'), (400, 'RL')):
    s.t(ox + 200, 74, f'{kind} circuit', 19, A2, 'bold')
    lx, rx, ty, by = ox + 70, ox + 310, 140, 340
    s.pl([(lx, 222), (lx, ty), (ox + 110, ty)], '#1a2b4a', 2.5, False)
    s.ln(ox + 50, 222, ox + 90, 222, '#1a2b4a', 3); s.ln(ox + 60, 236, ox + 80, 236, '#1a2b4a', 5)
    s.pl([(lx, 236), (lx, by), (rx, by)], '#1a2b4a', 2.5, False)
    s.t(ox + 42, 236, 'Vs', 17, A2, 'bold', 'end')
    dot(s, ox + 110, ty, '#1a2b4a', 4); s.ln(ox + 110, ty, ox + 150, ty - 20, '#1a2b4a', 3); dot(s, ox + 155, ty, '#1a2b4a', 4)
    s.t(ox + 132, ty - 26, 'S', 17, A2, 'bold')
    zz = [(ox + 155, ty), (ox + 180, ty)]
    for k in range(8): zz.append((ox + 185 + k * 10, ty + (-10 if k % 2 == 0 else 10)))
    zz += [(ox + 260, ty), (rx, ty), (rx, 216 if kind == 'RC' else 200)]
    s.pl(zz, '#1a2b4a', 2.5, False)
    s.t(ox + 220, ty - 18, 'R = 10 kΩ' if kind == 'RC' else 'R = 500 Ω', 17, A2, 'bold')
    if kind == 'RC':
        s.ln(rx - 25, 216, rx + 25, 216, A, 4); s.ln(rx - 25, 232, rx + 25, 232, A, 4); s.ln(rx, 232, rx, by, '#1a2b4a', 2.5)
        s.t(rx - 34, 230, 'C = 100 µF', 17, A, 'bold', 'end')
    else:
        d = f'M{rx} 200' + ' a 11 11 0 0 1 0 22' * 4
        path(s, d, A, 3.5); s.ln(rx, 288, rx, by, '#1a2b4a', 2.5)
        s.t(rx - 26, 250, 'L = 2 H', 17, A, 'bold', 'end')
    s.box(ox + 35, 366, 330, 64, ['τ = R × C' if kind == 'RC' else 'τ = L ÷ R', '10 kΩ × 100 µF = 1 s' if kind == 'RC' else '2 H ÷ 500 Ω = 4 ms'], L, A, size=18)
    s.t(ox + 200, 460, 'Tracks capacitor voltage' if kind == 'RC' else 'Tracks inductor current', 17, A2, 'bold')
    s.t(ox + 200, 484, 'Short at start, open at steady state' if kind == 'RC' else 'Open at start, short at steady state', 17, GREY)
fig(slug, 'rc-and-rl-time-constant-circuits-diagram',
    'RC and RL time constant circuits with switch, resistor, capacitor and inductor',
    'Diagram by Instrumentation Blog of an RC and an RL circuit with the article example values, giving tau of 1 second and 4 milliseconds.',
    'RC Time Constant vs RL Time Constant', s.svg())

s = S(590, 'Flowchart for calculating an RC or RL time constant with the worked examples and the 5 tau rule')
s.head('Calculating a Time Constant', A2)
s.box(210, 54, 380, 64, ['1 Convert units', 'ohms, farads, henries, seconds'], L, A, size=17)
s.ar(400, 118, 400, 140)
s.dia(400, 192, 330, 100, ['2 Capacitor or', 'inductor?'], '#fefce8', A2, size=17)
s.pl([(235, 192), (190, 192), (190, 250)]); s.pl([(565, 192), (610, 192), (610, 250)])
s.t(228, 182, 'Capacitor', 17, A, 'bold', 'end'); s.t(572, 182, 'Inductor', 17, A, 'bold', 'start')
s.box(40, 252, 300, 100, ['RC: τ = R × C', '10,000 Ω × 0.0001 F', '= 1 s'], '#ffffff', A, size=17)
s.box(460, 252, 300, 100, ['RL: τ = L ÷ R', '2 H ÷ 500 Ω', '= 0.004 s = 4 ms'], '#ffffff', A, size=17)
s.ar(190, 352, 300, 398); s.ar(610, 352, 500, 398)
s.box(150, 400, 500, 70, ['3 Multiply by 5 for fully charged', 'RC: 5 s, RL: 20 ms (99.3%)'], L, A, size=17)
s.ar(400, 470, 400, 498)
s.box(150, 500, 500, 64, ['At 1 τ: 63.2% of the final value', 'voltage for RC, current for RL'], '#ffffff', A2, size=17)
fig(slug, 'rc-and-rl-time-constant-calculation-flowchart',
    'Flowchart for calculating RC and RL time constant with worked examples',
    'Diagram by Instrumentation Blog of the time constant calculation steps using the article examples: 10 kΩ with 100 µF gives 1 s, and 2 H with 500 Ω gives 4 ms.',
    'Time Constant Formulas and Worked Examples', s.svg())

s = S(530, 'RC and RL time constant charging and discharging curves with 63.2, 86.5, 95.0, 98.2 and 99.3 percent at 1 to 5 tau')
s.head('The 5 Time Constant Milestones', A2)
X0, X1, Y0, Y1 = 100, 720, 420, 100
def px(t): return X0 + t / 5 * (X1 - X0)
def py(p): return Y0 - p / 100 * (Y0 - Y1)
s.ln(X0, Y0, X1 + 20, Y0, '#1a2b4a', 2.5); s.ln(X0, Y0, X0, Y1 - 20, '#1a2b4a', 2.5)
for p in (0, 50, 100): s.t(X0 - 10, py(p) + 6, f'{p}%', 17, GREY, 'normal', 'end'); s.ln(X0, py(p), X1, py(p), '#f3f4f6', 1)
for k in range(6): s.t(px(k), Y0 + 26, '0' if k == 0 else f'{k}τ', 17, GREY)
ch = [(px(t / 20), py(100 * (1 - math.exp(-t / 20)))) for t in range(101)]
dc = [(px(t / 20), py(100 * math.exp(-t / 20))) for t in range(101)]
curve(s, dc, '#9ca3af', 3, '8 6'); curve(s, ch, A, 4)
for k, v in zip(range(1, 6), ['63.2%', '86.5%', '95.0%', '98.2%', '99.3%']):
    x, y = px(k), py(float(v[:-1]))
    s.ln(x, y, x, Y0, '#fecdd3', 1.5, '4 4'); dot(s, x, y, A2, 6)
    s.t(x, y + 30, v, 17, A2, 'bold') if k > 1 else s.t(x + 12, y + 32, v, 17, A2, 'bold', 'start')
dot(s, px(1), py(36.8), '#6b7280', 5); s.t(px(1) - 12, py(36.8) + 30, '36.8%', 17, GREY, 'bold', 'end')
s.ln(X0 + 10, 470, X0 + 60, 470, A, 4); s.t(X0 + 72, 476, 'Charging: rises toward the final value', 17, '#1a2b4a', 'normal', 'start')
s.ln(X0 + 10, 502, X0 + 60, 502, '#9ca3af', 3, '8 6'); s.t(X0 + 72, 508, 'Discharging: falls toward zero, same tau', 17, '#1a2b4a', 'normal', 'start')
fig(slug, 'rc-and-rl-time-constant-milestones-chart',
    'RC and RL time constant curve marking 63.2 percent at 1 tau, 99.3 at 5 tau',
    'Diagram by Instrumentation Blog of the exponential charging and discharging curves, marking 63.2, 86.5, 95.0, 98.2 and 99.3 percent at 1 to 5 tau.',
    'The 5 Time Constant Milestones Every Engineer Should Know', s.svg())

# ================= 8. RTD temperature sensor =================
slug = 'rtd-temperature-sensor-working'
A, A2, L = '#b45309', '#78350f', '#fffbeb'
s = S(440, 'RTD temperature sensor construction with platinum sensing element, protection sheath, terminal block, connection head and extension wires')
s.head('RTD Temperature Sensor Construction', A2)
s.raw('<g transform="translate(0,-70)">')
s.raw(f'<path d="M80 220 L470 220 L470 270 L80 270 A 25 25 0 0 1 80 220 Z" fill="#e5e7eb" stroke="#374151" stroke-width="2.5"/>')
zz = [(80, 245)]
for k in range(10): zz.append((88 + k * 9, 236 if k % 2 == 0 else 254))
zz.append((180, 245))
s.pl(zz, A, 3, False)
for yy in (238, 245, 252): s.ln(180, yy, 500, yy, '#6b7280', 1.8)
rect(s, 470, 170, 160, 150, '#d1d5db', '#374151', 2.5, 14)
rect(s, 500, 210, 100, 70, '#ffffff', A2, 2, 6)
for i, yy in enumerate((228, 245, 262)):
    s.ln(500, yy, 600, yy, '#6b7280', 1.8); s.raw(f'<circle cx="550" cy="{yy}" r="5" fill="{A}"/>')
for yy, c in ((236, RED), (245, RED), (254, '#f9fafb')):
    s.ln(630, yy, 770, yy, '#374151', 6); s.ln(630, yy, 770, yy, c, 4)
num(s, 130, 196, 1, A); num(s, 330, 196, 2, A); num(s, 550, 194, 3, A); num(s, 550, 346, 4, A); num(s, 710, 212, 5, A)
s.ln(130, 212, 130, 234, A, 2); s.ln(330, 212, 330, 220, A, 2); s.ln(550, 330, 550, 320, A, 2); s.ln(710, 228, 710, 234, A, 2)
s.raw('</g>')
items = ['Sensing element: platinum or nickel', 'Protection sheath: stainless steel', 'Terminal block',
         'Connection head', 'Extension wires to the transmitter']
for i, it in enumerate(items):
    x = 40 if i < 3 else 430; y = 340 + (i if i < 3 else i - 3) * 32
    num(s, x + 12, y - 6, i + 1, A2, 13); s.t(x + 34, y, it, 17, '#1a2b4a', 'normal', 'start')
fig(slug, 'rtd-temperature-sensor-construction-diagram',
    'RTD temperature sensor construction with sensing element, sheath, terminal block and head',
    'Diagram by Instrumentation Blog of RTD construction: platinum or nickel sensing element in a stainless steel sheath, connection head, terminal block and extension wires.',
    'RTD Construction', s.svg())

s = S(600, 'Flowchart of the basic RTD checking procedure with visual check, resistance check, continuity and temperature response test')
s.head('RTD Checking Procedure', A2)
s.box(140, 54, 320, 60, ['1 Visual inspection', 'cable, terminals, moisture'], L, A, size=17)
s.ar(300, 114, 300, 136)
s.box(140, 138, 320, 60, ['2 Resistance check with a DMM', 'PT100: 100 Ω at 0 °C'], L, A, size=17)
s.ar(300, 198, 300, 222)
s.dia(300, 276, 280, 108, ['Resistance', 'reading?'], '#fefce8', A2, size=17)
s.pl([(440, 276), (470, 276), (470, 222), (568, 222)]); s.pl([(470, 276), (470, 312), (568, 312)])
s.t(478, 212, 'Infinite', 17, RED, 'bold', 'start'); s.t(478, 302, 'Very low', 17, RED, 'bold', 'start')
s.box(570, 194, 210, 56, ['Open circuit', 'broken wire'], '#fef2f2', RED, size=17)
s.box(570, 284, 210, 56, ['Short circuit', 'wires touching'], '#fef2f2', RED, size=17)
s.ar(300, 330, 300, 368); s.t(312, 356, 'Matches table', 17, GREEN, 'bold', 'start')
s.box(140, 370, 320, 60, ['3 Continuity test', 'beep means wiring OK'], L, A, size=17)
s.ar(300, 430, 300, 452)
s.box(140, 454, 320, 60, ['4 Heat gently', 'resistance should rise'], L, A, size=17)
s.ar(460, 484, 568, 484); s.t(514, 476, 'No', 17, RED, 'bold')
s.box(570, 456, 210, 56, ['Erratic or no change', 'RTD faulty'], '#fef2f2', RED, size=17)
s.ar(300, 514, 300, 536); s.t(312, 530, 'Smooth rise', 17, GREEN, 'bold', 'start')
s.box(140, 538, 320, 46, ['RTD is OK'], '#f0fdf4', GREEN, size=18)
fig(slug, 'rtd-temperature-sensor-checking-procedure-flowchart',
    'RTD checking procedure flowchart for open circuit, short circuit and faulty sensor',
    'Diagram by Instrumentation Blog of the RTD checking steps: visual inspection, resistance check against the PT100 table, continuity test and a gentle heat test.',
    'Basic RTD Checking Procedure', s.svg())

s = S(500, 'PT100 RTD temperature sensor resistance against temperature from 100 ohms at 0 degrees to 138.5 ohms at 100 degrees')
s.head('PT100 Resistance vs Temperature', A2)
X0, X1, Y0, Y1 = 90, 520, 420, 100
def tx(t): return X0 + t / 100 * (X1 - X0)
def ry(r): return Y0 - (r - 100) / 40 * (Y0 - Y1)
s.ln(X0, Y0, X1 + 10, Y0, '#1a2b4a', 2.5); s.ln(X0, Y0, X0, Y1 - 10, '#1a2b4a', 2.5)
for r in (100, 110, 120, 130, 140): s.t(X0 - 8, ry(r) + 6, str(r), 17, GREY, 'normal', 'end'); s.ln(X0, ry(r), X1, ry(r), '#f3f4f6', 1)
for t in (0, 25, 50, 75, 100): s.t(tx(t), Y0 + 26, str(t), 17, GREY)
s.t(X1, Y0 + 54, 'Temperature, °C', 17, GREY, 'bold', 'end'); s.t(X0 - 50, 76, 'Ohms', 17, GREY, 'bold', 'start')
curve(s, [(tx(0), ry(100)), (tx(100), ry(138.5))], A, 4)
for t, r in ((0, 100), (25, 109.7), (50, 119.4), (100, 138.5)):
    dot(s, tx(t), ry(r), A2, 7)
    if t == 100: s.t(tx(t) - 12, ry(r) - 12, f'{r} Ω', 17, A2, 'bold', 'end')
    elif t > 0: s.t(tx(t) + 14, ry(r) + 26, f'{r} Ω', 17, A2, 'bold', 'start')
s.box(560, 100, 220, 200, ['Rt = R0 (1 + αΔT)', 'R0 = 100 Ω at 0 °C', 'α = 0.00385 per °C', '100 × (1 + 0.385)', '= 138.5 Ω at 100 °C'], L, A, size=17)
s.box(560, 320, 220, 100, ['PT1000', '1000 Ω at 0 °C', 'for long cables'], '#ffffff', A2, size=17)
fig(slug, 'rtd-temperature-sensor-pt100-resistance-chart',
    'RTD temperature sensor PT100 resistance chart from 100 ohms at 0 °C to 138.5 ohms',
    'Diagram by Instrumentation Blog of PT100 resistance rising almost linearly with temperature: 100, 109.7, 119.4 and 138.5 ohms at 0, 25, 50 and 100 °C.',
    'RTD Working Principle', s.svg())

# ================= 9. Slip ring induction motor =================
slug = 'slip-ring-induction-motor-working'
A, A2, L = '#0369a1', '#0c4a6e', '#f0f9ff'
s = S(560, 'Slip ring induction motor construction with three phase stator, star connected wound rotor, slip rings, brushes and external resistance')
s.head('Slip Ring Induction Motor Construction', A2)
cx, cy = 210, 290
for i, x in enumerate((150, 210, 270)):
    s.ln(x, 70, x, 150, '#1a2b4a', 2.5); s.t(x, 64, f'L{i+1}', 17, A2, 'bold')
circ(s, cx, cy, 150, '#e5e7eb', '#1a2b4a', 3)
circ(s, cx, cy, 100, '#ffffff', '#1a2b4a', 2.5)
cols = ['#dc2626', '#ca8a04', '#2563eb']
for i in range(12):
    a = math.radians(i * 30 + 15); x, y = cx + 125 * math.cos(a), cy + 125 * math.sin(a)
    s.raw(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="10" fill="{cols[i % 3]}"/>')
for k, a in enumerate((270, 30, 150)):
    r = math.radians(a); x2, y2 = cx + 70 * math.cos(r), cy + 70 * math.sin(r)
    s.ln(cx, cy, x2, y2, cols[k], 4); dot(s, x2, y2, cols[k], 6)
dot(s, cx, cy, '#1a2b4a', 7)
rect(s, 360, cy - 8, 200, 16, '#9ca3af', '#374151', 1.5)
for i, x in enumerate((410, 450, 490)):
    rect(s, x - 8, cy - 42, 16, 84, '#b45309', '#78350f', 1.5, 3)
    rect(s, x - 7, cy - 66, 14, 22, '#374151', '#1a2b4a', 1, 2)
wy = [(410, 120, 700), (450, 140, 640), (490, 160, 580)]
for x, y, rx_ in wy: s.pl([(x, cy - 66), (x, y), (rx_, y), (rx_, 190)], '#1a2b4a', 2.5, False)
for rx_ in (580, 640, 700):
    zz = [(rx_, 190)]
    for k in range(10): zz.append((rx_ + (-10 if k % 2 == 0 else 10), 200 + k * 14))
    zz += [(rx_, 344), (rx_, 380)]
    s.pl(zz, A, 3, False)
s.ln(580, 380, 700, 380, '#1a2b4a', 2.5)
s.ln(568, 300, 712, 300, '#16a34a', 2.5, '6 5'); s.t(730, 306, 'K', 17, '#16a34a', 'bold', 'start')
num(s, 70, 160, 1, A2); num(s, 262, 236, 2, A2); num(s, 450, 355, 3, A2); num(s, 530, 224, 4, A2); num(s, 640, 410, 5, A2)
items = ['Three phase stator winding', 'Star connected wound rotor', 'Slip rings on the shaft', 'Carbon brushes',
         'External resistance bank', 'K: contactors cut out steps']
for i, it in enumerate(items):
    x = 40 if i < 3 else 430; y = 470 + (i % 3) * 30
    if i < 5: num(s, x + 12, y - 6, i + 1, A, 13)
    s.t(x + 34, y, it, 17, '#1a2b4a', 'normal', 'start')
fig(slug, 'slip-ring-induction-motor-construction-diagram',
    'Slip ring induction motor construction with stator, wound rotor, slip rings, brushes and resistors',
    'Diagram by Instrumentation Blog of a wound rotor motor: three phase stator, star connected rotor brought out through slip rings and brushes to an external resistance bank.',
    'Construction of a Wound Rotor Motor', s.svg())

s = S(580, 'Flowchart of the five steps to start a slip ring induction motor with the rotor resistance interlock')
s.head('Starting a Wound Rotor Motor', A2)
s.dia(300, 110, 380, 104, ['1 All rotor resistance', 'in circuit?'], '#fefce8', A2, size=17)
s.box(560, 78, 220, 64, ['Interlock blocks', 'stator closing'], '#fef2f2', RED, size=17)
s.ar(490, 110, 558, 110); s.t(524, 102, 'No', 17, RED, 'bold')
s.ar(300, 162, 300, 190); s.t(312, 182, 'Yes', 17, GREEN, 'bold', 'start')
s.box(140, 192, 320, 60, ['2 Close stator supply', 'breaker or contactor'], L, A, size=17)
s.ar(300, 252, 300, 276)
s.box(140, 278, 320, 86, ['3 Cut resistance in steps', 'timer, current relay or speed', 'peaks 1.5 to 2 × full load'], L, A, size=17)
s.ar(300, 364, 300, 388)
s.box(140, 390, 320, 60, ['4 Short the slip rings', 'at full speed'], L, A, size=17)
s.ar(300, 450, 300, 474)
s.box(140, 476, 320, 60, ['5 Lift the brushes', 'where fitted'], L, A, size=17)
s.box(520, 284, 260, 74, ['Tip: check step timers', 'against the real load'], '#ffffff', A2, size=17)
s.ln(460, 321, 518, 321, A2, 2, '5 4')
s.box(520, 476, 260, 60, ['Runs like a', 'squirrel cage motor'], '#ffffff', GREY, size=17)
s.ar(460, 506, 518, 506, GREY)
fig(slug, 'slip-ring-induction-motor-starting-flowchart',
    'Flowchart of five steps to start a slip ring induction motor with rotor resistance',
    'Diagram by Instrumentation Blog of the wound rotor motor starting sequence: interlock check, close stator, cut out rotor resistance, short the rings and lift brushes.',
    '5 Steps to Start a Wound Rotor Motor', s.svg())

s = S(590, 'Slip ring induction motor torque speed curves for slip at maximum torque of 0.2, 0.5 and 1.0 with starting torque 38, 80 and 100 percent')
s.head('Rotor Resistance Shifts the Torque Curve', A2)
X0, X1, Y0, Y1 = 90, 560, 400, 90
def sx(n): return X0 + n * (X1 - X0)
def ty_(t): return Y0 - t * (Y0 - Y1)
s.ln(X0, Y0, X1 + 10, Y0, '#1a2b4a', 2.5); s.ln(X0, Y0, X0, Y1 - 10, '#1a2b4a', 2.5)
for v in (0, 0.5, 1.0): s.t(X0 - 8, ty_(v) + 6, f'{v:g}', 17, GREY, 'normal', 'end'); s.ln(X0, ty_(v), X1, ty_(v), '#f3f4f6', 1)
s.t(X0 + 6, Y1 - 14, 'T ÷ Tmax', 17, GREY, 'bold', 'start')
s.t(X0, Y0 + 26, '0', 17, GREY); s.t(X1, Y0 + 26, 'Ns', 17, GREY); s.t((X0 + X1) / 2, Y0 + 26, 'Speed', 17, GREY, 'bold')
specs = [(0.2, '#94a3b8', 'sm 0.2', 'R2 only', 'start 38% of Tmax'), (0.5, A, 'sm 0.5', 'Rext 0.3 Ω', 'start 80% of Tmax'), (1.0, '#16a34a', 'sm 1.0', 'Rext 0.8 Ω', 'start 100% of Tmax')]
for k, (sm, c, l1, l3, l2) in enumerate(specs):
    pts = []
    for i in range(0, 201):
        sl = max(1 - i / 200, 1e-4); pts.append((sx(1 - sl), ty_(2 / (sl / sm + sm / sl))))
    curve(s, pts, c, 3.5)
    dot(s, X0, ty_(2 * sm / (1 + sm * sm)), c, 6)
    y = 100 + k * 100
    s.ln(590, y, 630, y, c, 4); s.t(640, y + 6, l1, 17, '#1a2b4a', 'bold', 'start')
    s.t(590, y + 32, l3, 17, '#1a2b4a', 'normal', 'start'); s.t(590, y + 56, l2, 17, '#1a2b4a', 'normal', 'start')
s.box(30, 446, 740, 120, ['sm = R2 ÷ X2 and Tst ÷ Tmax = 2 sm ÷ (1 + sm²)', 'Example: (0.2 + 0.3) ÷ 1.0 = 0.5, so Tst = 2 × 0.5 ÷ 1.25 = 0.80',
                         'Peak torque stays the same, it only moves toward standstill'], L, A, size=17)
fig(slug, 'slip-ring-induction-motor-torque-speed-chart',
    'Slip ring induction motor torque speed curves for different external rotor resistance',
    'Diagram by Instrumentation Blog of torque speed curves with slip at maximum torque of 0.2, 0.5 and 1.0, giving starting torque of 38, 80 and 100 percent.',
    'Torque Equation of a Slip Ring Induction Motor', s.svg())

if __name__ == '__main__': main()
