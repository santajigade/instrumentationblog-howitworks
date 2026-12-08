import sys, math; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'
RED = '#dc2626'
GREEN = '#15803d'
BLUE = '#2563eb'

def dot(s, x, y, c='#1a2b4a', r=5): s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def rect(s, x, y, w, h, fill='#ffffff', stroke='#1a2b4a', sw=2.5, rx=0, extra=''):
    s.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{extra}/>')
def circ(s, x, y, r, fill='#ffffff', stroke='#1a2b4a', sw=2.5):
    s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def ground(s, x, y, c='#1a2b4a'):
    s.ln(x - 22, y, x + 22, y, c, 3); s.ln(x - 14, y + 9, x + 14, y + 9, c, 3); s.ln(x - 6, y + 18, x + 6, y + 18, c, 3)
def dim(s, x1, y1, x2, y2, c='#1a2b4a'):
    s.raw(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="2" marker-start="url(#ah)" marker-end="url(#ah)"/>')
def path(s, d, stroke='#1a2b4a', w=2.5, fill='none', dash=None):
    ds = f' stroke-dasharray="{dash}"' if dash else ''
    s.raw(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}"{ds}/>')

# ================= 1. Pressure switch setpoint =================
slug = 'pressure-switch-setpoint-deadband-configuration'
A, A2, L = '#b45309', '#78350f', '#fef3c7'

s = S(520, 'Pressure versus time graph of a high pressure switch showing trip point, reset point and deadband')
s.head('High Pressure Switch: Trip, Reset and Deadband', A2)
def yp(p): return 330 - (p - 7) / 8 * 250
s.ar(90, 330, 90, 66, A2); s.ar(90, 330, 772, 330, A2)
s.t(100, 62, 'Pressure', 17, GREY, 'normal', 'start'); s.t(770, 354, 'Time', 17, GREY, 'normal', 'end')
s.ln(92, yp(14), 760, yp(14), RED, 2.5, '8 5'); s.ln(92, yp(13), 760, yp(13), GREEN, 2.5, '8 5'); s.ln(92, yp(8), 760, yp(8), GREY, 2, '3 5')
s.t(98, yp(14) - 7, 'Trip point 14 bar', 17, RED, 'bold', 'start')
s.t(98, yp(13) - 8, 'Reset point 13 bar', 17, GREEN, 'bold', 'start')
s.t(98, yp(8) + 22, 'Normal operating pressure 8 bar', 17, GREY, 'normal', 'start')
pts = [(90, yp(8)), (200, yp(8)), (260, 180), (300, yp(14)), (330, 99), (360, 127), (390, 100), (420, 128), (450, 105), (490, 150), (530, 230), (580, yp(8)), (760, yp(8))]
s.pl(pts, A, 3, False)
dot(s, 300, yp(14), RED, 6); dot(s, 483, yp(13), GREEN, 6)
s.t(300, 84, 'Contact trips', 17, RED, 'bold')
s.ln(489, 146, 585, 165, GREY, 1.5); s.t(590, 172, 'Contact resets', 17, GREEN, 'bold', 'start')
s.t(380, 200, 'Ripple stays inside', 17, A2); s.t(380, 222, 'the deadband: no chatter', 17, A2)
dim(s, 640, yp(14) + 2, 640, yp(13) - 2, A2); s.t(650, 134, 'Deadband 1 bar', 17, A2, 'bold', 'start')
s.t(425, 372, 'Switch contact state', 18, A2, 'bold')
rect(s, 90, 386, 210, 44, '#dcfce7', GREEN, 2); s.t(195, 414, 'Normal', 18, GREEN, 'bold')
rect(s, 300, 386, 183, 44, '#fee2e2', RED, 2); s.t(391, 414, 'Tripped', 18, RED, 'bold')
rect(s, 483, 386, 277, 44, '#dcfce7', GREEN, 2); s.t(621, 414, 'Normal', 18, GREEN, 'bold')
s.t(400, 482, 'High pressure switch: reset = trip minus deadband', 18, A2, 'bold')
fig(slug, 'pressure-switch-setpoint-trip-reset-deadband-diagram',
    'pressure switch setpoint graph with trip at 14 bar, reset at 13 bar and deadband',
    'Diagram by Instrumentation Blog of a high pressure switch tripping at 14 bar and resetting at 13 bar, with pulsation staying inside the 1 bar deadband.',
    'Pressure Switch Setpoint and Deadband: Key Definitions', s.svg())

s = S(650, 'Flowchart of the high pressure switch setpoint and deadband calculation steps with reset check')
s.head('Setpoint and Deadband Calculation Steps', A2)
steps = [['Step 1: Process danger pressure (PDP)'], ['Step 2: Normal operating pressure (NOP)'], ['Step 3: Margin = PDP minus NOP'],
         ['Step 4: Trip = NOP + 0.7 × margin'], ['Step 5: Measure pulsation peak to peak'], ['Step 6: Deadband = larger of 3 × ripple', 'and 5% of the trip point']]
for i, ln in enumerate(steps):
    y = 64 + i * 76
    s.box(30, y, 440, 54, ln, L if i % 2 == 0 else '#ffffff', A2, size=17, bold_first=(i < 5))
    if i < 5: s.ar(250, y + 54, 250, y + 74, A2)
s.dia(620, 471, 230, 130, ['Reset above', 'NOP?'], '#ffffff', A2)
s.ar(472, 471, 503, 471, A2)
s.box(520, 274, 250, 90, ['Raise the margin', 'or reduce deadband'], '#fee2e2', RED, size=17)
s.ar(620, 406, 620, 367, RED); s.t(632, 392, 'No', 17, RED, 'bold', 'start')
s.ar(518, 319, 473, 319, RED)
s.ar(620, 536, 620, 566, GREEN); s.t(632, 558, 'Yes', 17, GREEN, 'bold', 'start')
s.box(470, 568, 300, 66, ['Settings done', 'auto reset possible'], '#dcfce7', GREEN, size=17)
s.box(500, 64, 280, 190, ['Example 1, pump', 'NOP 8, MAWP 16 bar', 'Trip 8 + 5.6 = 13.6', 'rounded to 14 bar', 'Deadband 1.0 bar', 'Reset 13 bar, above 8'], '#ffffff', A, size=17)
fig(slug, 'pressure-switch-setpoint-calculation-steps-flowchart',
    'flowchart of pressure switch setpoint and deadband calculation with reset check',
    'Diagram by Instrumentation Blog of the step by step method: margin, trip at 70 percent of margin, deadband from pulsation, and a check that reset stays above normal pressure.',
    'How to Calculate the Pressure Switch Setpoint and Deadband Correctly', s.svg())

s = S(570, 'Infographic of two worked examples for high and low pressure switch setpoints and the 3 times rule')
s.head('Worked Examples: Trip, Reset and Deadband', A2)
s.box(30, 64, 360, 300, ['Example 1: High pressure', 'Pump discharge, water', 'NOP 8 bar, MAWP 16 bar', 'Pulsation 0.30 bar peak to peak', 'Margin 16 minus 8 = 8 bar', 'Trip 8 + 5.6 = 13.6, use 14', 'Deadband 3 × 0.30 = 0.90', 'use 1.0 bar', 'Reset 14 minus 1 = 13 bar'], L, A2, size=17)
s.box(410, 64, 360, 300, ['Example 2: Low pressure', 'Cooling water supply', 'NOP 4.5 bar, minimum 2.0 bar', 'Pulsation 0.10 bar peak to peak', 'Margin 4.5 minus 2.0 = 2.5 bar', 'Trip 4.5 minus 1.75, use 2.8', 'Deadband 3 × 0.10 = 0.30 bar', '5% of trip is only 0.14 bar', 'Reset 2.8 + 0.30 = 3.1 bar'], '#e0f2fe', '#0c4a6e', size=17)
s.box(30, 390, 740, 84, ['3× rule for the deadband', '±0.3 bar ripple (0.6 bar peak to peak) needs at least 1.8 bar'], '#ffffff', A, size=18)
s.t(400, 512, 'Too small: the contact chatters', 18, RED, 'bold')
s.t(400, 540, 'Too large: the switch cannot reset at normal pressure', 18, A2, 'bold')
fig(slug, 'pressure-switch-setpoint-worked-examples-infographic',
    'worked examples of high and low pressure switch trip, reset and deadband values',
    'Diagram by Instrumentation Blog of a 14 bar high pressure trip with 13 bar reset and a 2.8 bar low pressure trip with 3.1 bar reset, plus the 3 times deadband rule.',
    'Worked Examples: Pressure Switch Setpoint and Deadband', s.svg())

# ================= 2. Pressure transmitter damping =================
slug = 'pressure-transmitter-damping-response-time'
A, A2, L = '#0f766e', '#134e4a', '#ccfbf1'

s = S(520, 'Block diagram of the pressure transmitter signal path showing fixed dead time, update rate and adjustable damping filter')
s.head('Where the Delays Come From', A2)
s.t(135, 72, 'Process pressure step', 17, GREY); s.ar(135, 78, 135, 98, A2)
s.box(20, 100, 230, 110, ['Sensing element', 'dead time', '90 to 150 ms', 'fixed by hardware'], '#ffffff', A2, size=17)
s.box(285, 100, 230, 110, ['Update rate', 'new value every', '100 to 500 ms', 'fixed by design'], '#ffffff', A2, size=17)
s.box(550, 100, 230, 110, ['Damping filter', 'first order, time τ', '0 to 100 s', 'user adjustable'], L, A, size=17)
s.ar(250, 155, 283, 155, A2); s.ar(515, 155, 548, 155, A2)
s.ar(740, 210, 740, 278, A2)
s.box(550, 280, 230, 80, ['4 to 20 mA output', 'damped signal'], '#ffffff', A2, size=17)
s.box(285, 280, 230, 80, ['Control system', 'DCS or PLC'], '#ffffff', A2, size=17)
s.ar(548, 320, 517, 320, A2)
s.box(20, 280, 230, 80, ['A filter, not a hold', 'output moves at once'], '#f1f5f9', GREY, size=17)
s.t(400, 404, 'Total response time = dead time + damping settling', 18, A2, 'bold')
rect(s, 60, 420, 30, 36, '#475569', '#475569', 2); rect(s, 90, 420, 650, 36, L, A, 2)
s.t(415, 444, 'Damping settling, about 5τ', 17, A2, 'bold')
s.t(60, 482, 'Dead time 0.1 s', 17, GREY, 'normal', 'start')
s.t(740, 482, 'τ = 5 s: about 25 s to settle', 17, A2, 'normal', 'end')
fig(slug, 'pressure-transmitter-damping-dead-time-signal-path-diagram',
    'pressure transmitter damping block diagram with dead time, update rate and filter',
    'Diagram by Instrumentation Blog of the transmitter signal path where a fixed dead time and update rate are followed by an adjustable first order damping filter.',
    'How Total Response Time Is Built', s.svg())

s = S(610, 'Flowchart for choosing a pressure transmitter damping value by service, with loop check')
s.head('Choosing a Damping Setting', A2)
s.box(60, 50, 340, 42, ['Identify the transmitter service'], '#ffffff', A2, size=17)
s.ar(230, 92, 230, 117, A2)
s.dia(230, 165, 280, 92, ['Safety function', '(SIF)?'], L, A2)
s.ar(370, 165, 468, 165, RED); s.t(420, 156, 'Yes', 17, RED, 'bold')
s.box(470, 130, 310, 70, ['Minimal damping', 'check response vs SRS'], '#fee2e2', RED, size=17)
s.ar(230, 211, 230, 237, A2); s.t(242, 230, 'No', 17, A2, 'bold', 'start')
s.dia(230, 285, 280, 92, ['Fast loop?', 'flow or surge'], L, A2)
s.ar(370, 285, 468, 285, A); s.t(420, 276, 'Yes', 17, A, 'bold')
s.box(470, 250, 310, 70, ['Fast loop', '0.1 to 0.5 s'], '#ffffff', A, size=17)
s.ar(230, 331, 230, 351, A2); s.t(242, 346, 'No', 17, A2, 'bold', 'start')
s.box(40, 353, 380, 70, ['Set damping to about 10 to', '25% of the process time constant'], '#ffffff', A2, size=17)
s.ln(420, 388, 468, 388, GREY, 2, '6 4')
s.box(470, 345, 310, 90, ['Typical settings', 'monitoring 1 to 3 s', 'large vessel level 2 to 10 s'], '#f1f5f9', GREY, size=17)
s.ar(230, 423, 230, 437, A2)
s.dia(230, 485, 300, 96, ['Loop sluggish', 'or overshoot?'], L, A2)
s.ar(380, 485, 468, 485, RED); s.t(420, 476, 'Yes', 17, RED, 'bold')
s.box(470, 455, 310, 60, ['Reduce damping first', 'then recheck the loop'], '#fee2e2', RED, size=17)
s.ar(230, 533, 230, 556, A2); s.t(242, 551, 'No', 17, A2, 'bold', 'start')
s.box(60, 558, 340, 42, ['Keep the setting, record it'], '#dcfce7', GREEN, size=17)
fig(slug, 'pressure-transmitter-damping-setting-selection-flowchart',
    'flowchart for selecting transmitter damping for SIF, fast loops, monitoring and level',
    'Diagram by Instrumentation Blog of how to pick a damping value: minimal for safety functions, 0.1 to 0.5 s for fast loops, otherwise about 10 to 25 percent of the process time constant.',
    'Typical Damping Settings by Application', s.svg())

s = S(540, 'Exponential damping response curve for a 20 psi step with a 5 second time constant and the five milestones')
s.head('Damped Output After a 20 psi Step, τ = 5 s', A2)
def xt(t): return 80 + t / 25 * 400
def yP(P): return 360 - P / 20 * 260
s.ar(80, 360, 80, 72, A2); s.ar(80, 360, 500, 360, A2)
s.t(88, 76, 'Output, psi', 17, GREY, 'normal', 'start')
s.ln(80, yP(20), 490, yP(20), GREY, 2, '6 5'); s.t(300, 90, 'True value 20 psi', 17, GREY)
pts = [(xt(t / 4), yP(20 * (1 - math.exp(-(t / 4) / 5)))) for t in range(0, 101)]
s.pl([(round(a, 1), round(b, 1)) for a, b in pts], A, 3.5, False)
pct = ['63.2%', '86.5%', '95.0%', '98.2%', '99.3%']
for i in range(1, 6):
    t = 5 * i; P = 20 * (1 - math.exp(-i)); x = xt(t); y = yP(P)
    s.ln(x, y, x, 360, A, 1.5, '3 4'); dot(s, x, y, A2, 6)
    s.t(x, 382, f'{t} s', 17, A2, 'bold'); s.t(x, 405, pct[i - 1], 17, A)
s.t(80, 382, '0', 17, A2, 'bold')
s.box(530, 76, 250, 290, ['Worked example', 'Step change 20 psi', 'τ = 5 s', 'At t = 5 s', '20 × (1 minus 0.368)', '= 12.6 psi (63.2%)', 'At t = 25 s (5τ)', '19.86 psi (99.3%)'], L, A2, size=17)
s.box(40, 440, 740, 64, ['Pout(t) = Pin × (1 minus e^(minus t ÷ τ))'], '#ffffff', A2, size=20)
fig(slug, 'pressure-transmitter-damping-time-constant-curve-infographic',
    'pressure transmitter damping curve reaching 63.2, 86.5, 95, 98.2 and 99.3 percent',
    'Diagram by Instrumentation Blog of the first order damping curve for a 20 psi step with a 5 s time constant, reading 12.6 psi at 5 s and 19.86 psi at 25 s.',
    'Damping Formula and Worked Example', s.svg())

# ================= 3. Corona effect =================
slug = 'corona-effect-transmission-line'
A, A2, L = '#7c3aed', '#4c1d95', '#ede9fe'

s = S(500, 'Cross section of two stranded line conductors with a violet ionised air layer and radial electric field lines')
s.head('Corona Around a High Voltage Conductor', A2)
for cx in (200, 600):
    for k in range(12):
        a = math.radians(15 + 30 * k)
        s.ln(round(cx + 62 * math.cos(a), 1), round(250 - 62 * math.sin(a), 1), round(cx + 112 * math.cos(a), 1), round(250 - 112 * math.sin(a), 1), '#a78bfa', 2, '5 4')
    circ(s, cx, 250, 58, '#ddd6fe', A, 2)
    circ(s, cx, 250, 14, '#94a3b8', '#334155', 2)
    for k in range(6):
        a = math.radians(60 * k)
        circ(s, round(cx + 29 * math.cos(a), 1), round(250 + 29 * math.sin(a), 1), 14, '#94a3b8', '#334155', 2)
s.t(400, 244, 'Air insulates', 17, A2, 'bold'); s.t(400, 266, 'the gap', 17, A2, 'bold')
s.t(200, 92, 'Surface field above 30 kV/cm peak', 17, A2, 'bold'); s.ln(200, 98, 200, 190, GREY, 1.5)
s.t(600, 92, 'Ionised layer glows violet', 17, A, 'bold'); s.ln(600, 98, 600, 190, GREY, 1.5)
dim(s, 200, 400, 600, 400, A2)
s.t(400, 428, 'd = spacing between conductors', 17, A2)
s.t(200, 384, 'Stranded conductor, radius r', 17, GREY)
s.t(400, 472, 'Corona starts when the gradient reaches g0 = 21.2 kV/cm rms', 18, A2, 'bold')
fig(slug, 'corona-effect-conductor-ionised-air-layer-diagram',
    'corona effect around stranded conductors with ionised air layer and field lines',
    'Diagram by Instrumentation Blog of two stranded line conductors where the strong surface field ionises a thin layer of air while the wider gap still insulates.',
    'How Corona Starts Around a Conductor', s.svg())

s = S(600, 'Flowchart of the critical disruptive voltage calculation by the Peek formula with the worked example values')
s.head('Critical Disruptive Voltage, Step by Step', A2)
steps = [['1. Conductor and weather data', 'r = 1.5 cm, d = 700 cm, m0 = 0.85'],
         ['2. Air density δ = 3.92 b ÷ (273 + t)', '3.92 × 76 ÷ 298 = 1.000'],
         ['3. Spacing term ln(d ÷ r)', 'ln(700 ÷ 1.5) = 6.146'],
         ['4. Vc = m0 × δ × g0 × r × ln(d ÷ r)', '0.85 × 1 × 21.2 × 1.5 × 6.146 = 166.07 kV'],
         ['5. Line voltage = 1.732 × Vc', '1.732 × 166.07 = 287.64 kV']]
for i, ln in enumerate(steps):
    y = 56 + i * 70
    s.box(30, y, 420, 56, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 4: s.ar(240, y + 56, 240, y + 68, A2)
s.ar(240, 392, 240, 404, A2)
s.dia(240, 455, 300, 96, ['Phase voltage', 'above Vc?'], '#ffffff', A2)
s.ar(390, 455, 478, 455, RED); s.t(432, 446, 'Yes', 17, RED, 'bold')
s.box(480, 410, 300, 90, ['Corona present', 'loss, noise and', 'radio interference'], '#fee2e2', RED, size=17)
s.ar(240, 503, 240, 520, GREEN); s.t(252, 516, 'No', 17, GREEN, 'bold', 'start')
s.box(40, 522, 400, 56, ['Little fair weather corona', '220 kV line: 127 kV is below 166 kV'], '#dcfce7', GREEN, size=17)
s.box(480, 56, 300, 126, ['Visual critical voltage', 'mv = 0.82, term 1.245', 'Vv ≈ 199.5 kV per phase', '345.6 kV line to line'], '#ffffff', A, size=17)
s.box(480, 206, 300, 100, ['Foul weather', 'Vc falls to about 0.8 × Vc', 'glow and loss start sooner'], '#ffffff', A, size=17)
fig(slug, 'corona-effect-critical-disruptive-voltage-flowchart',
    'corona effect critical disruptive voltage calculation flowchart using the Peek formula',
    'Diagram by Instrumentation Blog of the Peek formula steps giving 166.07 kV per phase for r of 1.5 cm and d of 700 cm, with the visual and foul weather checks.',
    'Critical Disruptive Voltage and Peek Formula', s.svg())

s = S(520, 'Infographic of corona power loss on a 132 kV line in foul weather compared with fair weather')
s.head('Corona Loss on a 132 kV Line in Rain', A2)
s.box(30, 64, 440, 300, ['Peek loss example', 'r = 0.75 cm, d = 250 cm, f = 50 Hz', 'Fair weather Vc = 78.51 kV', 'Foul Vc = 0.8 × 78.51 = 62.81 kV', 'V = 132 ÷ 1.732 = 76.21 kV', 'V minus Vc = 13.40 kV', 'P = 241 × 75 × 0.0548 × 13.40²', '÷ 100000 = 1.78 kW per km'], L, A2, size=17)
s.t(635, 84, 'Loss per km per phase', 18, A2, 'bold')
s.ln(510, 340, 770, 340, A2, 2.5)
rect(s, 545, 337, 70, 3, '#64748b', '#64748b', 1); s.t(580, 326, 'about 0', 17, GREY, 'bold')
rect(s, 665, 140, 70, 200, A, A2, 2); s.t(700, 130, '1.78 kW', 17, A2, 'bold')
s.t(580, 364, 'Fair weather', 17, A2); s.t(700, 364, 'Rain', 17, A2)
cards = [['5.33 kW per km', 'three phases, in rain'], ['533 kW', 'over a 100 km route'], ['Loss grows', 'with (V minus Vc)²']]
for i, ln in enumerate(cards): s.box(30 + i * 253, 396, 234, 84, ln, '#ffffff', A, size=17)
fig(slug, 'corona-effect-power-loss-peek-formula-infographic',
    'corona power loss example for a 132 kV line in rain versus fair weather',
    'Diagram by Instrumentation Blog of the Peek loss formula giving 1.78 kW per km per phase on a 132 kV line in rain, against almost zero loss in fair weather.',
    'Peek Formula for Corona Effect Power Loss', s.svg())

# ================= 4. Electrical safety PPE =================
slug = 'electrical-safety-ppe-selection-guide'
A, A2, L = '#c2410c', '#7c2d12', '#ffedd5'

s = S(560, 'Worker wearing layered electrical PPE: hard hat, arc rated face shield, arc rated clothing, gloves, boots and mat')
s.head('Electrical PPE Is a Layered System', A2)
cx = 400
rect(s, 290, 492, 220, 16, '#334155', '#1e293b', 2, 3)
rect(s, 360, 330, 36, 140, '#fdba74', A2, 2, 4); rect(s, 404, 330, 36, 140, '#fdba74', A2, 2, 4)
rect(s, 352, 462, 48, 28, '#1f2937', '#111827', 2, 6); rect(s, 400, 462, 48, 28, '#1f2937', '#111827', 2, 6)
rect(s, 350, 186, 100, 150, '#fb923c', A2, 2.5, 10)
rect(s, 322, 192, 28, 132, '#fb923c', A2, 2, 8); rect(s, 450, 192, 28, 132, '#fb923c', A2, 2, 8)
rect(s, 318, 322, 36, 26, '#78350f', '#451a03', 2, 4); rect(s, 318, 346, 36, 18, '#dc2626', '#7f1d1d', 2, 4)
rect(s, 446, 322, 36, 26, '#78350f', '#451a03', 2, 4); rect(s, 446, 346, 36, 18, '#dc2626', '#7f1d1d', 2, 4)
s.ln(470, 360, 504, 404, '#94a3b8', 4); rect(s, 458, 344, 16, 26, '#facc15', '#a16207', 2, 3)
circ(s, cx, 142, 30, '#fde68a', A2, 2)
path(s, 'M 364 120 A 36 30 0 0 1 436 120 Z', A2, 2, '#facc15'); s.ln(352, 120, 448, 120, A2, 4)
s.raw('<rect x="366" y="126" width="68" height="52" rx="8" fill="#bfdbfe" fill-opacity="0.6" stroke="#1d4ed8" stroke-width="2"/>')
def lab(x, y, a, b, anchor, lx, ly):
    s.t(x, y, a, 18, A2, 'bold', anchor); s.t(x, y + 22, b, 17, GREY, 'normal', anchor)
    s.ln(lx[0], lx[1], ly[0], ly[1], GREY, 1.5)
lab(280, 100, 'Class E hard hat', 'tested to 20,000 V', 'end', (284, 106), (352, 116))
lab(280, 168, 'Arc rated face shield', 'rated in cal/cm²', 'end', (284, 162), (365, 155))
lab(280, 330, 'Insulating gloves', 'leather over rubber', 'end', (284, 340), (317, 342))
lab(280, 440, 'EH rated boots', 'EN ISO 20345', 'end', (284, 456), (351, 474))
lab(520, 230, 'Arc rated clothing', 'ATPV, no synthetics', 'start', (516, 236), (451, 236))
lab(520, 386, 'Insulated tools', 'rated 1,000 V AC', 'start', (516, 392), (500, 398))
lab(520, 470, 'Insulating mat', 'IEC 61111', 'start', (516, 488), (508, 496))
s.t(400, 540, 'Every item is matched to the voltage and the arc flash category', 17, A2)
fig(slug, 'electrical-safety-ppe-worker-equipment-diagram',
    'electrical safety PPE on a worker: hard hat, face shield, arc rated clothing, gloves, boots',
    'Diagram by Instrumentation Blog of a worker in layered electrical PPE with a Class E hard hat, arc rated face shield and clothing, insulating gloves, EH boots and mat.',
    'Complete Electrical PPE: Every Item and Its Standard', s.svg())

s = S(600, 'Flowchart for selecting electrical PPE by isolation, voltage level, arc flash label and glove class')
s.head('Selecting PPE for an Electrical Task', A2)
s.box(40, 50, 380, 40, ['Electrical task planned'], '#ffffff', A2, size=17)
s.ar(230, 90, 230, 104, A2)
s.dia(230, 146, 300, 80, ['Can it be', 'isolated?'], L, A2)
s.ar(380, 146, 458, 146, GREEN); s.t(418, 137, 'Yes', 17, GREEN, 'bold')
s.box(460, 108, 320, 76, ['Isolate first', 'LOTO, test dead with a', 'proven voltage detector'], '#dcfce7', GREEN, size=17)
s.ar(230, 186, 230, 214, A2); s.t(242, 206, 'No', 17, A2, 'bold', 'start')
s.dia(230, 256, 300, 80, ['Below 50 V AC', '(SELV)?'], L, A2)
s.ar(380, 256, 458, 256, GREEN); s.t(418, 247, 'Yes', 17, GREEN, 'bold')
s.box(460, 224, 320, 64, ['Standard PPE', 'no live work permit'], '#ffffff', A2, size=17)
s.ar(230, 296, 230, 324, A2); s.t(242, 316, 'No', 17, A2, 'bold', 'start')
s.dia(230, 366, 300, 80, ['Arc flash study', 'label available?'], L, A2)
s.ar(380, 366, 458, 366, A); s.t(418, 357, 'Yes', 17, A, 'bold')
s.box(460, 336, 320, 60, ['Use the PPE category', 'shown on the label'], '#ffffff', A, size=17)
s.ar(230, 406, 230, 418, RED); s.t(242, 416, 'No', 17, RED, 'bold', 'start')
s.box(40, 420, 380, 44, ['No study: assume Category 4'], '#fee2e2', RED, size=17)
s.ar(230, 464, 230, 484, A2); s.ar(620, 396, 620, 484, A2)
s.box(40, 486, 740, 46, ['Glove class above the system voltage, never at its upper limit'], L, A2, size=17)
s.ar(400, 532, 400, 546, A2)
s.box(40, 548, 740, 44, ['Inspect: inflate gloves, check retest date, then permit'], '#ffffff', A2, size=17)
fig(slug, 'electrical-safety-ppe-selection-decision-flowchart',
    'electrical safety PPE selection flowchart by isolation, voltage, arc label and glove class',
    'Diagram by Instrumentation Blog of the PPE decision path: isolate if possible, treat SELV separately, use the arc flash label or assume Category 4, then pick and inspect gloves.',
    'PPE Selection Tool: Match Your Task to the Right Equipment', s.svg())

s = S(570, 'Bar chart of NFPA 70E arc flash PPE categories in cal per square cm with insulating glove class voltages')
s.head('Arc Flash Categories and Glove Classes', A2)
cats = [(1, 4, 'Arc rated shirt or coverall, face shield, glasses'), (2, 8, 'Arc rated shirt and pants, face shield or hood'),
        (3, 25, 'Arc rated suit, 25 cal/cm² hood, balaclava'), (4, 40, 'Heavy arc rated suit, 40 cal/cm² hood, balaclava')]
cols = ['#fdba74', '#fb923c', '#ea580c', '#9a3412']
for i, (c, cal, d) in enumerate(cats):
    y = 64 + i * 74
    s.t(40, y + 30, f'Cat {c}', 18, A2, 'bold', 'start')
    rect(s, 120, y + 10, cal * 10, 28, cols[i], A2, 1.5, 3)
    s.t(120 + cal * 10 + 10, y + 31, f'{cal} cal/cm²', 17, A2, 'bold', 'start')
    s.t(120, y + 62, d, 17, GREY, 'normal', 'start')
s.t(400, 384, 'Insulating glove classes, maximum AC working voltage', 18, A2, 'bold')
gl = [('Class 00', '500 V'), ('Class 0', '1,000 V'), ('Class 1', '7,500 V'), ('Class 2', '17,000 V'), ('Class 3', '26,500 V'), ('Class 4', '36,000 V')]
for i, (a, b) in enumerate(gl): s.box(31 + i * 124, 400, 118, 64, [a, b], L if i % 2 == 0 else '#ffffff', A2, size=17)
s.t(400, 506, 'Never wear synthetics under arc rated clothing', 18, RED, 'bold')
s.t(400, 536, '1.2 cal/cm² is enough for a second degree burn on bare skin', 17, A2)
fig(slug, 'electrical-safety-ppe-arc-categories-glove-classes-infographic',
    'electrical safety PPE arc flash categories 4, 8, 25 and 40 cal/cm² with glove classes',
    'Diagram by Instrumentation Blog of the four NFPA 70E arc flash PPE categories from 4 to 40 cal/cm² and the six insulating glove classes from 500 V to 36,000 V AC.',
    'NFPA 70E Arc Flash PPE Categories: What Each Covers', s.svg())

# ================= 5. Barometric pressure sensor =================
slug = 'barometric-pressure-sensor-working'
A, A2, L = '#0369a1', '#0c4a6e', '#e0f2fe'

s = S(500, 'Cross section of a MEMS barometric pressure sensor with silicon diaphragm, vacuum cavity, piezoresistors and ASIC')
s.head('Inside a MEMS Barometric Pressure Sensor', A2)
s.t(380, 80, 'Air pressure', 18, A2, 'bold')
for x in (330, 380, 430): s.ar(x, 90, x, 172 if x == 380 else 168, A)
rect(s, 200, 260, 360, 50, '#cbd5e1', '#334155', 2)
rect(s, 200, 170, 70, 90, '#cbd5e1', '#334155', 2); rect(s, 490, 170, 70, 90, '#cbd5e1', '#334155', 2)
rect(s, 270, 186, 220, 74, '#f8fafc', '#334155', 1.5)
path(s, 'M 270 170 Q 380 196 490 170 L 490 186 Q 380 212 270 186 Z', '#334155', 2, '#94a3b8')
rect(s, 280, 166, 24, 9, RED, '#7f1d1d', 1.5, 2); rect(s, 456, 166, 24, 9, RED, '#7f1d1d', 1.5, 2)
s.t(380, 230, 'Vacuum cavity', 18, A2, 'bold'); s.t(380, 252, 'absolute reference', 17, GREY)
s.t(185, 140, 'Piezoresistors', 18, RED, 'bold', 'end'); s.ln(190, 146, 279, 167, GREY, 1.5)
s.t(185, 220, 'Silicon frame', 18, A2, 'bold', 'end'); s.ln(190, 214, 200, 214, GREY, 1.5)
s.t(500, 112, 'Diaphragm bends', 18, A2, 'bold', 'start'); s.ln(505, 118, 472, 176, GREY, 1.5)
path(s, 'M 540 168 Q 575 128 620 170', '#a16207', 2)
s.box(600, 170, 170, 110, ['ASIC', 'amplifier, ADC', 'compensation'], L, A2, size=17)
s.ar(685, 280, 685, 326, A2); s.t(685, 348, 'I²C or SPI', 17, A2, 'bold'); s.t(685, 370, 'pressure in Pa', 17, GREY)
chain = [['Bridge', 'microvolts'], ['Amplifier', 'gain'], ['ADC', 'digitise'], ['Compensate', 'temperature'], ['Output', 'I²C or SPI']]
for i, ln in enumerate(chain):
    x = 20 + i * 156
    s.box(x, 398, 136, 70, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 4: s.ar(x + 136, 433, x + 154, 433, A2)
fig(slug, 'barometric-pressure-sensor-mems-cross-section-diagram',
    'barometric pressure sensor MEMS cross section with diaphragm, vacuum cavity and ASIC',
    'Diagram by Instrumentation Blog of a MEMS barometer where air bends a silicon diaphragm over a sealed vacuum cavity and piezoresistors feed an amplifier, ADC and compensation.',
    'How a MEMS Barometric Pressure Sensor Works Inside', s.svg())

s = S(560, 'Flowchart of seven calibration steps for a barometric pressure sensor with a pre sign off checklist')
s.head('7 Calibration Steps for a Barometer', A2)
steps = [['1. Stabilise', '30 minutes powered, room temperature'], ['2. Choose reference', 'traceable, 3 to 4 times better'],
         ['3. Connect', 'common manifold or closed chamber'], ['4. Set points', '800, 900, 950, 1013, 1100 hPa'],
         ['5. Record', 'reference and device after settling'], ['6. Calculate', 'offset and span error vs tolerance'],
         ['7. Adjust and document', 'offset to firmware, as found and as left']]
for i, ln in enumerate(steps):
    y = 54 + i * 70
    s.box(30, y, 420, 56, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 6: s.ar(240, y + 56, 240, y + 68, A2)
s.box(480, 54, 290, 300, ['Check before sign off', 'Reference certificate valid', 'Same height or corrected', '1 m ≈ 0.12 hPa', 'No heat or airflow nearby', 'Readings after settling', 'Errors within tolerance', 'Repeat reading verifies'], '#ffffff', A, size=17)
s.box(480, 378, 290, 96, ['MEMS parts', 'offset drift dominates,', 'one point at ambient'], L, A2, size=17)
fig(slug, 'barometric-pressure-sensor-calibration-steps-flowchart',
    'seven step barometric pressure sensor calibration flowchart with reference barometer',
    'Diagram by Instrumentation Blog of the seven calibration steps for a barometer, from stabilising and choosing a traceable reference to five set points, offset correction and records.',
    '7 Simple Calibration Steps for a Barometric Pressure Sensor', s.svg())

s = S(530, 'Infographic of the barometric altitude formula with two worked examples and key pressure numbers')
s.head('From Pressure to Altitude', A2)
s.box(30, 56, 740, 66, ['h = 44330 × (1 minus (p ÷ p0)^(1 ÷ 5.255))', 'h in metres, p and p0 in hPa'], L, A2, size=18)
s.box(30, 142, 360, 214, ['Altitude from pressure', 'p = 950 hPa, p0 = 1013.25', 'p ÷ p0 = 0.93758', '0.93758^0.19030 = 0.98781', '1 minus 0.98781 = 0.01219', 'h = 44330 × 0.01219', '= 540.4 m'], '#ffffff', A2, size=17)
s.box(410, 142, 360, 214, ['Sea level pressure, Pune', 'station 560 m, 950.5 hPa', '(1 minus 560 ÷ 44330)^5.255', '= 0.98737^5.255 = 0.93538', 'p0 = 950.5 ÷ 0.93538', '= 1016.2 hPa'], '#ffffff', A, size=17)
chips = [['1013.25 hPa', 'sea level'], ['1 hPa ≈ 8 m', 'near sea level'], ['1 hPa = 1 mbar', '= 100 Pa'], ['29.92 inHg', '= 760 mmHg']]
for i, ln in enumerate(chips): s.box(30 + i * 190, 378, 170, 74, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
s.t(400, 494, 'Use local QNH as p0, or weather shifts altitude by tens of metres', 17, A2, 'bold')
fig(slug, 'barometric-pressure-sensor-altitude-formula-infographic',
    'barometric altitude formula example: 950 hPa gives 540.4 m, Pune sea level pressure',
    'Diagram by Instrumentation Blog of the standard atmosphere altitude formula with 950 hPa giving 540.4 m, and a Pune station at 560 m reduced to 1016.2 hPa.',
    'The Barometric Altitude Formula', s.svg())

# ================= 6. 4 to 20 mA =================
slug = '4-20ma-the-best-signal-for-industrial-automation'
A, A2, L = '#1d4ed8', '#1e3a8a', '#dbeafe'

s = S(500, 'Two wire 4 to 20 mA current loop with 24 V supply, 500 m cable resistance and 250 ohm receiver resistor')
s.head('Why Cable Resistance Does Not Matter', A2)
rect(s, 30, 60, 300, 340, '#f8fafc', GREY, 1.5, 8, ' stroke-dasharray="8 6"')
rect(s, 560, 60, 220, 340, '#f8fafc', GREY, 1.5, 8, ' stroke-dasharray="8 6"')
s.t(44, 88, 'Control room', 17, GREY, 'bold', 'start'); s.t(670, 88, 'Field', 17, GREY, 'bold')
s.ln(80, 120, 400, 120, A2, 2.5); s.ln(470, 120, 675, 120, A2, 2.5); s.ln(675, 120, 675, 150, A2, 2.5)
s.ln(80, 120, 80, 210, A2, 2.5); s.ln(60, 210, 100, 210, A2, 3); s.ln(70, 224, 90, 224, A2, 3); s.ln(80, 224, 80, 320, A2, 2.5)
s.t(104, 214, '24 V DC', 17, A2, 'bold', 'start'); s.t(104, 236, 'supply', 17, GREY, 'normal', 'start')
s.ln(80, 320, 170, 320, A2, 2.5); rect(s, 170, 310, 90, 20, L, A2, 2); s.ln(260, 320, 400, 320, A2, 2.5)
s.ln(470, 320, 675, 320, A2, 2.5); s.ln(675, 290, 675, 320, A2, 2.5)
s.t(215, 352, '250 Ω receiver', 17, A2, 'bold'); s.t(215, 374, '1 to 5 V to ADC', 17, GREY)
rect(s, 400, 110, 70, 20, '#fde68a', '#a16207', 2); rect(s, 400, 310, 70, 20, '#fde68a', '#a16207', 2)
s.t(435, 100, 'Cable 5.95 Ω', 17, '#a16207', 'bold'); s.t(435, 352, '5.95 Ω', 17, '#a16207', 'bold')
s.t(435, 214, 'Cable pair 500 m', 17, A2, 'bold'); s.t(435, 238, '11.9 Ω in total', 17, GREY)
s.ar(250, 120, 310, 120, RED, 3); s.t(280, 108, 'I = 4 to 20 mA', 17, RED, 'bold')
s.box(590, 150, 170, 140, ['Two wire', 'transmitter', 'loop powered'], L, A2, size=17)
s.t(400, 440, 'At 20 mA: 0.020 × 250 = 5.000 V, cable has no effect', 18, A2, 'bold')
s.t(400, 468, 'Same cable with a 1 to 5 V signal: about 0.12% reading error', 17, RED)
fig(slug, '4-20ma-current-loop-cable-resistance-diagram',
    '4-20mA current loop with 24 V supply, 500 m cable and 250 ohm receiver',
    'Diagram by Instrumentation Blog of a two wire 4 to 20 mA loop over 500 m of cable with 11.9 ohm resistance, still giving exactly 5 V across the 250 ohm receiver.',
    'The Engineering Genius: Why Current Wins Over Distance', s.svg())

s = S(570, 'Flowchart comparing a wire break in a 0 to 20 mA system and a 4 to 20 mA live zero system')
s.head('Wire Break: Dead Zero vs Live Zero', A2)
s.box(200, 52, 400, 46, ['Wire breaks in the field loop'], '#ffffff', A2, size=18)
s.ar(400, 98, 400, 118, A2)
s.box(200, 120, 400, 46, ['Loop current falls to 0 mA'], '#ffffff', A2, size=18)
s.pl([(400, 166), (400, 184), (200, 184), (200, 204)], A2, 2.5, True); s.pl([(400, 184), (600, 184), (600, 204)], A2, 2.5, True)
left = [(['0 to 20 mA system'], '#e5e7eb', GREY), (['0 mA is read as', '0% of range'], '#ffffff', GREY),
        (['False zero shown', 'reactor looks empty'], '#ffffff', GREY), (['Operator may act', 'on a false reading'], '#fee2e2', RED)]
right = [(['4 to 20 mA system'], L, A), (['0 mA is below the', '4 mA live zero'], '#ffffff', A2),
         (['Input card flags fault', 'below 3.6 mA'], '#ffffff', A2), (['Fail safe action', 'and alarm'], '#dcfce7', GREEN)]
for col, x in ((left, 40), (right, 440)):
    for i, (ln, f, c) in enumerate(col):
        y = 206 + i * 80
        s.box(x, y, 320, 58, ln, f, c, size=17)
        if i < 3: s.ar(x + 160, y + 58, x + 160, y + 78, c)
s.t(400, 540, 'The 4 mA baseline also powers the two wire transmitter', 18, A2, 'bold')
fig(slug, '4-20ma-live-zero-wire-break-flowchart',
    'live zero flowchart: a wire break gives 0 mA, flagged as a loop fault',
    'Diagram by Instrumentation Blog of a broken wire: a 0 to 20 mA system shows a false zero, while the 4 mA live zero lets the input card flag a fault.',
    'The Live Zero: The Single Greatest Idea in Instrumentation History', s.svg())

s = S(520, 'Infographic of seven reasons 4 to 20 mA remains the best signal for industrial automation')
s.head('7 Reasons 4 to 20 mA Still Wins', A2)
rs = [('Noise immune', 'mV of EMI is small against mA'), ('Two wire loop power', 'signal and power on one pair'),
      ('Cable length irrelevant', 'loop limit about 600 to 900 Ω'), ('Live zero', 'open circuit 0 mA is a fault'),
      ('HART on top', 'digital data, FSK at 1200 baud'), ('Intrinsically safe', 'low energy, Ex ia loops'),
      ('Universal', 'every DCS, PLC and multimeter')]
for i, (a, b) in enumerate(rs):
    x = 30 + (i % 2) * 380; y = 56 + (i // 2) * 110
    rect(s, x, y, 360, 96, L if i % 2 == 0 else '#ffffff', A2, 2, 10)
    num(s, x + 32, y + 48, i + 1, A, 18)
    s.t(x + 62, y + 42, a, 18, A2, 'bold', 'start'); s.t(x + 62, y + 68, b, 17, GREY, 'normal', 'start')
s.box(410, 386, 360, 96, ['More than 80%', 'of field instruments still', 'use 4 to 20 mA'], A, A2, '#ffffff', size=17)
fig(slug, '4-20ma-seven-reasons-infographic',
    'seven reasons 4 to 20 mA signal remains best: noise, loop power, live zero, HART',
    'Diagram by Instrumentation Blog of seven reasons the current signal survives: noise immunity, loop power, cable length, live zero, HART, intrinsic safety and universal support.',
    'Seven Reasons 4-20 mA Remains the Best Signal for Industrial Automation', s.svg())

# ================= 7. Under frequency load shedding =================
slug = 'under-frequency-load-shedding-ufls'
A, A2, L = '#be123c', '#881337', '#ffe4e6'

s = S(560, 'One line diagram of a grid with a tripped generator and four distribution feeders tripped by under frequency relays')
s.head('Under Frequency Relays on Distribution Feeders', A2)
for i, gx in enumerate((160, 320, 480)):
    circ(s, gx, 100, 30, '#ffffff', A2, 2.5); s.t(gx, 107, f'G{i + 1}', 18, A2, 'bold')
    s.ln(gx, 130, gx, 190, A2, 2.5); rect(s, gx - 9, 150, 18, 18, '#ffffff', A2, 2)
s.ln(471, 141, 489, 177, RED, 4); s.ln(489, 141, 471, 177, RED, 4)
s.t(530, 98, 'Unit trips', 18, RED, 'bold', 'start'); s.t(530, 120, 'generation lost', 17, GREY, 'normal', 'start')
s.ln(90, 190, 760, 190, A2, 5); s.t(760, 180, 'Grid bus', 17, GREY, 'normal', 'end')
s.ln(400, 190, 400, 222, A2, 2.5); circ(s, 400, 240, 18, 'none', A2, 2.5); circ(s, 400, 266, 18, 'none', A2, 2.5); s.ln(400, 284, 400, 320, A2, 2.5)
s.t(110, 246, 'Frequency falls', 18, A2, 'bold', 'start'); s.t(110, 268, 'below 50 Hz', 17, GREY, 'normal', 'start')
s.ln(90, 320, 760, 320, A2, 5)
st = [('49.4 Hz', 'Stage 1', '5%'), ('49.2 Hz', 'Stage 2', '6%'), ('49.0 Hz', 'Stage 3', '7%'), ('48.8 Hz', 'Stage 4', '7%')]
for i, (f, n, p) in enumerate(st):
    fx = 130 + i * 150
    s.ln(fx, 320, fx, 440, A2, 2.5); rect(s, fx - 10, 352, 20, 20, '#ffffff', A2, 2)
    s.box(fx + 16, 340, 100, 46, ['UFR', f], L, A, size=17)
    s.ln(fx + 16, 362, fx + 10, 362, A, 2, '4 3')
    s.ar(fx, 420, fx, 446, A2)
    s.t(fx, 470, n, 17, A2, 'bold'); s.t(fx, 492, p + ' of peak', 17, GREY)
s.ln(730, 320, 730, 440, GREEN, 2.5); s.ar(730, 420, 730, 446, GREEN)
s.t(760, 470, 'Essential', 17, GREEN, 'bold', 'end'); s.t(760, 492, 'not shed', 17, GREY, 'normal', 'end')
s.t(400, 534, 'Each relay sheds its feeder when frequency stays below its setting', 17, A2)
fig(slug, 'under-frequency-load-shedding-ufr-feeder-diagram',
    'under frequency load shedding one line diagram with UFR relays on four feeders',
    'Diagram by Instrumentation Blog of a grid where a generator trip lowers frequency and under frequency relays at 49.4, 49.2, 49.0 and 48.8 Hz trip planned feeders.',
    'What Is Under Frequency Load Shedding?', s.svg())

s = S(590, 'Flowchart of the sequence of events during a generation loss with under frequency load shedding')
s.head('Sequence of Events After a Unit Trips', A2)
steps = [['1. Unit trips', 'generation below demand'], ['2. Inertia response', 'rotors slow, frequency falls'],
         ['3. Storage and pumps', 'pumping trips, storage at 49.5 Hz']]
for i, ln in enumerate(steps):
    y = 52 + i * 70
    s.box(30, y, 400, 52, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
    s.ar(230, y + 52, 230, y + 68 if i < 2 else y + 78, A2)
s.dia(230, 308, 300, 92, ['Frequency below', '49.4 Hz?'], '#ffffff', A2)
s.ar(380, 308, 478, 308, GREEN); s.t(428, 298, 'No', 17, GREEN, 'bold')
s.box(480, 278, 290, 60, ['No shedding needed', 'governors recover'], '#dcfce7', GREEN, size=17)
s.ar(230, 354, 230, 372, A); s.t(242, 368, 'Yes', 17, A, 'bold', 'start')
steps2 = [['4. UFR stages shed load', '49.4, 49.2, 49.0, 48.8 Hz'], ['5. Governor recovery', 'turbines raise output'], ['6. Restoration', 'operators reconnect feeders']]
for i, ln in enumerate(steps2):
    y = 374 + i * 70
    s.box(30, y, 400, 52, ln, L if i % 2 == 1 else '#ffffff', A if i == 0 else A2, size=17)
    if i < 2: s.ar(230, y + 52, 230, y + 68, A2)
s.ln(430, 400, 478, 400, GREY, 2, '6 4')
s.box(480, 364, 290, 110, ['If still falling', 'after stage 4,', 'islanding separates', 'a plant or city'], '#ffffff', GREY, size=17)
s.box(480, 52, 290, 192, ['Initial fall', 'df/dt = f0 × ΔP ÷ 2H', 'bigger inertia H,', 'slower fall', 'governors need', 'several seconds'], '#ffffff', A, size=17)
fig(slug, 'under-frequency-load-shedding-sequence-of-events-flowchart',
    'sequence of events after a generator trip: inertia, storage, UFR stages, recovery',
    'Diagram by Instrumentation Blog of a generation loss sequence: inertia response, pumping load trip, UFR stages from 49.4 Hz, governor recovery and feeder restoration.',
    'Sequence of Events During a Generation Loss', s.svg())

s = S(540, 'Frequency decay chart with rate of change of frequency example and four Indian UFR stage settings')
s.head('How Fast Frequency Reaches Stage 1', A2)
def xs(t): return 300 + t * 150
def yf(f): return 90 + (50.1 - f) * 200
s.ar(300, 380, 300, 80, A2); s.ar(300, 380, 612, 380, A2)
s.ln(300, yf(50), 600, yf(50), GREY, 2, '3 4'); s.t(290, yf(50) + 6, '50.0', 17, A2, 'bold', 'end'); s.t(608, yf(50) + 6, 'Nominal', 17, GREY, 'normal', 'start')
for i, f in enumerate((49.4, 49.2, 49.0, 48.8)):
    s.ln(300, yf(f), 600, yf(f), A, 2, '8 5')
    s.t(290, yf(f) + 6, f'{f:.1f}', 17, A2, 'bold', 'end')
    s.t(608, yf(f) + 6, f'Stage {i + 1}, {[5, 6, 7, 7][i]}%', 17, A, 'bold', 'start')
s.ln(xs(0), yf(50), xs(2.0), yf(48.75), A2, 3)
x96 = xs(0.96); dot(s, x96, yf(49.4), A, 7)
s.ln(x96, yf(49.4), x96, 380, A, 1.5, '3 4'); s.t(x96, 402, '0.96 s', 17, A, 'bold')
s.t(300, 402, '0', 17, A2, 'bold'); s.t(600, 402, '2 s', 17, A2, 'bold')
s.box(20, 76, 220, 300, ['Initial df/dt', '= f0 × ΔP ÷ 2H', 'f0 50 Hz, ΔP 0.10', 'H = 4 s', '50 × 0.10 ÷ 8', '= 0.625 Hz/s', 'Time to 49.4 Hz', '0.6 ÷ 0.625', '= 0.96 s'], L, A2, size=17)
s.box(20, 426, 760, 70, ['Second example: 20,000 MW peak, 25% relief = 5,000 MW', '1,000 + 1,200 + 1,400 + 1,400 MW across the four stages'], '#ffffff', A, size=17)
s.t(400, 522, 'Linear estimate: real frequency falls a little slower', 17, GREY)
fig(slug, 'under-frequency-load-shedding-rocof-stages-infographic',
    'under frequency load shedding ROCOF example reaching 49.4 Hz in 0.96 s with four stages',
    'Diagram by Instrumentation Blog of the swing equation estimate: a 10 percent loss with H of 4 s falls at 0.625 Hz/s and reaches stage 1 at 49.4 Hz in 0.96 s.',
    'Rate of Change of Frequency Formula', s.svg())

# ================= 8. Orifice plate =================
slug = 'orifice-plate-flow-measurement'
A, A2, L = '#15803d', '#14532d', '#dcfce7'

s = S(520, 'Orifice plate between flanges with high and low pressure taps, vena contracta and pressure profile along the pipe')
s.head('Orifice Plate: Taps, Vena Contracta and Pressure', A2)
rect(s, 40, 150, 720, 120, '#f0fdf4', '#f0fdf4', 0)
s.ln(40, 150, 360, 150, A2, 4); s.ln(400, 150, 760, 150, A2, 4); s.ln(40, 270, 360, 270, A2, 4); s.ln(400, 270, 760, 270, A2, 4)
for fx in (360, 386):
    rect(s, fx, 125, 14, 25, '#94a3b8', '#334155', 2); rect(s, fx, 270, 14, 25, '#94a3b8', '#334155', 2)
rect(s, 375, 122, 10, 56, '#334155', '#334155', 1); rect(s, 375, 242, 10, 56, '#334155', '#334155', 1)
path(s, 'M 40 165 C 300 165, 350 178, 380 180 C 410 182, 430 190, 460 192 C 520 194, 580 160, 700 157', A, 2, 'none', '6 4')
path(s, 'M 40 255 C 300 255, 350 242, 380 240 C 410 238, 430 230, 460 228 C 520 226, 580 260, 700 263', A, 2, 'none', '6 4')
s.ar(60, 210, 160, 210, A2, 3); s.t(110, 200, 'Flow', 17, A2, 'bold')
s.ln(345, 150, 345, 92, A2, 2.5); s.ln(415, 150, 415, 92, A2, 2.5)
s.box(300, 52, 160, 40, ['DP transmitter'], L, A2, size=17)
s.t(337, 122, 'H', 18, RED, 'bold', 'end'); s.t(423, 122, 'L', 18, BLUE, 'bold', 'start')
s.t(180, 300, 'Upstream p1', 17, A2, 'bold'); s.t(380, 318, 'Orifice plate', 17, A2, 'bold')
s.ln(518, 292, 462, 232, GREY, 1.5); s.t(520, 300, 'Vena contracta', 17, A2, 'bold', 'start')
s.t(40, 356, 'Pressure along the pipe', 17, GREY, 'normal', 'start')
s.ln(300, 372, 760, 372, GREY, 1.5, '3 4'); s.ln(300, 470, 460, 470, GREY, 1.5, '3 4')
path(s, 'M 40 372 L 340 372 C 380 376, 420 470, 460 470 C 520 470, 600 410, 700 410 L 760 410', RED, 3)
dim(s, 300, 374, 300, 468, A2); s.t(290, 426, 'ΔP measured', 17, A2, 'bold', 'end')
dim(s, 745, 374, 745, 408, A2); s.t(735, 396, 'Permanent loss', 17, A2, 'bold', 'end')
s.t(400, 504, 'Flow is proportional to the square root of ΔP', 17, A2)
fig(slug, 'orifice-plate-pressure-profile-vena-contracta-diagram',
    'orifice plate cross section with flange taps, vena contracta and pressure profile',
    'Diagram by Instrumentation Blog of an orifice plate between flanges with H and L taps to a DP transmitter, the vena contracta and the pressure drop with partial recovery.',
    'Construction of Orifice Plate', s.svg())

s = S(530, 'Flowchart of how an orifice plate measures flow from inlet to flow calculation, with the square root law')
s.head('How an Orifice Plate Measures Flow', A2)
steps = [['1. Inlet', 'full pipe area, pressure p1'], ['2. Restriction', 'fluid squeezes through the bore'],
         ['3. Speed up', 'velocity rises, pressure falls to p2'], ['4. Recovery', 'fluid expands, pressure partly recovers'],
         ['5. Measure', 'DP transmitter reads ΔP = p1 minus p2'], ['6. Calculate', 'flow from √ΔP with coefficient C']]
for i, ln in enumerate(steps):
    y = 56 + i * 72
    s.box(30, y, 440, 56, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 5: s.ar(250, y + 56, 250, y + 70, A2)
s.box(500, 56, 270, 200, ['Square root law', 'Q varies as √ΔP', '2 × flow gives', '4 × ΔP', 'low flow gives', 'a tiny ΔP'], '#ffffff', A, size=17)
s.box(500, 278, 270, 90, ['Turndown', 'about 4:1 to 5:1'], L, A2, size=17)
s.box(500, 390, 270, 90, ['Accuracy', '±1% to ±3% of reading'], '#ffffff', A2, size=17)
s.t(400, 512, 'Coefficient C corrects for viscosity, turbulence and geometry', 17, A2)
fig(slug, 'orifice-plate-working-principle-flowchart',
    'orifice plate working principle flowchart from restriction to DP and flow calculation',
    'Diagram by Instrumentation Blog of the orifice plate measuring steps from restriction and pressure drop to DP measurement, with the square root law and typical turndown.',
    'How Does Orifice Plate Work? (Working Principle)', s.svg())

s = S(520, 'Comparison of five orifice plate types: concentric, eccentric, segmental, quadrant edge and conditioning')
s.head('5 Orifice Plate Types and Where They Fit', A2)
types = [('Concentric', 'clean fluids', 'most common'), ('Eccentric', 'oil with water', 'wet steam'),
         ('Segmental', 'slurries', 'dirty liquids'), ('Quadrant edge', 'viscous fluids', 'crude oil'), ('Conditioning', 'short straight', 'runs, skids')]
for i, (n, a, b) in enumerate(types):
    x = 20 + i * 154; cx = x + 72; cy = 150
    rect(s, x, 60, 144, 320, L if i % 2 == 0 else '#ffffff', A2, 2, 10)
    circ(s, cx, cy, 52, '#94a3b8', '#334155', 2)
    if i == 0: circ(s, cx, cy, 26, '#ffffff', '#334155', 2)
    if i == 1: circ(s, cx, cy + 22, 26, '#ffffff', '#334155', 2)
    if i == 2: path(s, f'M {cx - 38} {cy + 20} L {cx + 38} {cy + 20} A 43 43 0 0 1 {cx - 38} {cy + 20} Z', '#334155', 2, '#ffffff')
    if i == 3:
        circ(s, cx, cy, 30, '#cbd5e1', '#334155', 2); circ(s, cx, cy, 22, '#ffffff', '#334155', 2)
    if i == 4:
        for dx, dy in ((-20, -20), (20, -20), (-20, 20), (20, 20)): circ(s, cx + dx, cy + dy, 12, '#ffffff', '#334155', 2)
    circ(s, cx, cy, 44, 'none', '#ffffff', 1.5)
    s.t(cx, 240, n, 18, A2, 'bold'); s.t(cx, 280, a, 17, GREY); s.t(cx, 304, b, 17, GREY)
s.t(400, 406, 'White ring: pipe bore, grey: plate', 17, GREY)
s.box(20, 424, 760, 76, ['Beta ratio β = d ÷ D', 'edge thickness limits: D ÷ 50, d ÷ 8 and (D minus d) ÷ 8'], '#ffffff', A, size=17)
fig(slug, 'orifice-plate-types-comparison-infographic',
    'orifice plate types compared: concentric, eccentric, segmental, quadrant edge, conditioning',
    'Diagram by Instrumentation Blog of five orifice plate bore shapes and their typical services, with the beta ratio and plate edge thickness limits.',
    'Different Types of Orifice Plate', s.svg())

# ================= 9. Sensor trim and output trim =================
slug = 'sensor-trim-and-output-trim'
A, A2, L = '#4338ca', '#312e81', '#e0e7ff'

s = S(500, 'Smart transmitter signal path from sensor through ADC, processor and DAC to 4 to 20 mA, with sensor trim and output trim')
s.head('Smart Transmitter Signal Path and the Two Trims', A2)
rect(s, 172, 96, 458, 138, '#f8fafc', GREY, 1.5, 10, ' stroke-dasharray="8 6"')
s.t(401, 86, 'Inside the smart transmitter', 17, GREY, 'bold')
blk = [['Sensor', 'pressure'], ['ADC', 'to digital'], ['Processor', 'LRV, URV'], ['DAC', 'to current'], ['Output', '4 to 20 mA']]
for i, ln in enumerate(blk):
    x = 30 + i * 153
    s.box(x, 120, 128, 90, ln, L if i in (1, 3) else '#ffffff', A2, size=17)
    if i < 4: s.ar(x + 128, 165, x + 151, 165, A2)
def brk(x1, x2, c):
    s.pl([(x1, 246), (x1, 256), (x2, 256), (x2, 246)], c, 2.5, False); s.ln((x1 + x2) / 2, 256, (x1 + x2) / 2, 266, c, 2.5)
brk(183, 311, '#0e7490'); brk(336, 464, GREY); brk(489, 617, GREEN)
s.t(247, 290, 'Sensor trim', 18, '#0e7490', 'bold'); s.t(247, 313, 'corrects ADC', 17, GREY)
s.t(400, 290, 'Set range', 18, GREY, 'bold'); s.t(400, 313, 'scaling only', 17, GREY)
s.t(553, 290, 'Output trim', 18, GREEN, 'bold'); s.t(553, 313, 'corrects DAC', 17, GREY)
s.box(30, 360, 740, 96, ['Analog transmitter: only zero and span', 'Smart transmitter: sensor trim, range, output trim'], '#ffffff', A, size=18)
fig(slug, 'sensor-trim-and-output-trim-signal-path-diagram',
    'sensor trim and output trim on smart transmitter ADC, processor and DAC signal path',
    'Diagram by Instrumentation Blog of a smart transmitter signal path where sensor trim corrects the ADC, LRV and URV only scale, and output trim corrects the DAC.',
    'From Conventional Transmitters to Smart Transmitters', s.svg())

s = S(550, 'Flowchart of the correct smart transmitter calibration order: sensor trim, set range, output trim and check')
s.head('Correct Calibration Order', A2)
steps = [['1. Sensor trim', 'apply known pressures, match the reading'], ['2. Set LRV and URV', 'define the 4 and 20 mA points'],
         ['3. Output trim', 'command 4 and 20 mA, match a meter']]
for i, ln in enumerate(steps):
    y = 60 + i * 90
    s.box(60, y, 420, 64, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
    s.ar(270, y + 64, 270, y + 88 if i < 2 else y + 96, A2)
s.dia(270, 385, 320, 110, ['Reading and', 'mA correct?'], '#ffffff', A2)
s.pl([(430, 385), (560, 385), (560, 92), (482, 92)], RED, 2.5, True); s.t(495, 375, 'No', 17, RED, 'bold')
s.ar(270, 440, 270, 468, GREEN); s.t(282, 460, 'Yes', 17, GREEN, 'bold', 'start')
s.box(110, 470, 320, 52, ['Transmitter calibrated'], '#dcfce7', GREEN, size=18)
s.box(600, 150, 180, 170, ['Order matters', 'input first,', 'then range,', 'then output'], '#ffffff', A, size=17)
fig(slug, 'sensor-trim-and-output-trim-calibration-sequence-flowchart',
    'smart transmitter calibration order: sensor trim, set LRV and URV, then output trim',
    'Diagram by Instrumentation Blog of the correct smart transmitter calibration order, sensor trim first, then LRV and URV, then output trim, with a final check.',
    'Correct Calibration Sequence for Smart Transmitters', s.svg())

s = S(520, 'Side by side comparison of sensor trim and output trim with example errors and the calibration order')
s.head('Sensor Trim vs Output Trim', A2)
s.box(30, 64, 360, 290, ['Sensor trim', 'Corrects the ADC', 'measured digital value', 'matches applied pressure', 'Error source: ADC drift', 'Symptom: wrong output even', 'with correct LRV and URV'], '#cffafe', '#0e7490', size=17)
s.box(410, 64, 360, 290, ['Output trim', 'Corrects the DAC', 'calculated value becomes', 'an exact current', 'Example: calculated 4.00 mA', 'but output is 4.10 mA', 'DCS reads a wrong value'], L, GREEN, size=17)
for i, ln in enumerate([['1', 'Sensor trim'], ['2', 'LRV and URV'], ['3', 'Output trim']]):
    s.box(30 + i * 260, 378, 220, 70, ln, '#ffffff', A2, size=18)
    if i < 2: s.ar(250 + i * 260, 413, 288 + i * 260, 413, A2)
s.t(400, 488, 'LRV and URV only scale between 4 and 20 mA, they fix no errors', 17, A2, 'bold')
fig(slug, 'sensor-trim-and-output-trim-comparison-infographic',
    'comparison of sensor trim fixing ADC drift and output trim fixing DAC error',
    'Diagram by Instrumentation Blog comparing sensor trim, which corrects the ADC reading, and output trim, which corrects a DAC that sends 4.10 mA for 4.00 mA.',
    'Difference Between Sensor Trim and Output Trim (Quick View)', s.svg())

# ================= 10. Transimpedance amplifier =================
slug = 'transimpedance-amplifier-photodiode'
A, A2, L = '#0e7490', '#164e63', '#cffafe'

s = S(520, 'Photodiode transimpedance amplifier circuit with op amp, feedback resistor Rf and feedback capacitor Cf')
s.head('Photodiode Transimpedance Amplifier Circuit', A2)
s.raw(f'<polygon points="380,230 380,390 540,310" fill="{L}" stroke="{A2}" stroke-width="2.5"/>')
s.ln(392, 270, 406, 270, A2, 2.5); s.ln(392, 350, 406, 350, A2, 2.5); s.ln(399, 343, 399, 357, A2, 2.5)
s.t(440, 316, 'Op amp', 17, A2, 'bold')
s.ln(300, 270, 380, 270, A2, 2.5); s.ln(300, 100, 300, 270, A2, 2.5); dot(s, 300, 270, A2)
s.ln(300, 170, 420, 170, A2, 2.5); rect(s, 420, 160, 100, 20, '#ffffff', A2, 2.5); s.ln(520, 170, 620, 170, A2, 2.5)
s.ln(300, 100, 465, 100, A2, 2.5); s.ln(465, 84, 465, 116, A2, 3); s.ln(477, 84, 477, 116, A2, 3); s.ln(477, 100, 620, 100, A2, 2.5)
dot(s, 300, 170, A2); dot(s, 620, 170, A2)
s.t(470, 152, 'Rf', 18, A2, 'bold'); s.t(471, 76, 'Cf', 18, A2, 'bold')
s.ln(620, 100, 620, 310, A2, 2.5); s.ln(540, 310, 700, 310, A2, 2.5); dot(s, 620, 310, A2)
s.t(710, 316, 'Vout', 18, A2, 'bold', 'start')
s.ar(540, 198, 400, 198, RED, 2); s.t(470, 222, 'Iph through Rf', 17, RED, 'bold')
s.ln(300, 270, 300, 322, A2, 2.5); s.ln(284, 322, 316, 322, A2, 3)
s.raw(f'<polygon points="284,364 316,364 300,324" fill="{A}" stroke="{A2}" stroke-width="2"/>')
s.ln(300, 364, 300, 420, A2, 2.5); ground(s, 300, 420, A2)
s.ar(228, 300, 274, 332, '#ca8a04', 2.5); s.ar(222, 330, 270, 356, '#ca8a04', 2.5)
s.t(218, 296, 'Light', 17, '#a16207', 'bold', 'end')
s.t(276, 404, 'Photodiode', 17, A2, 'bold', 'end')
s.t(290, 246, 'Virtual ground', 17, A, 'bold', 'end')
s.ln(380, 350, 350, 350, A2, 2.5); s.ln(350, 350, 350, 420, A2, 2.5); ground(s, 350, 420, A2)
s.t(400, 482, 'Vout = Iph × Rf, so 10 µA × 100 kΩ = 1.000 V', 18, A2, 'bold')
s.t(400, 508, 'Cf across Rf keeps the loop stable', 17, GREY)
fig(slug, 'transimpedance-amplifier-photodiode-circuit-diagram',
    'transimpedance amplifier circuit with photodiode at virtual ground, Rf and Cf feedback',
    'Diagram by Instrumentation Blog of a photodiode on the inverting input of an op amp with feedback resistor Rf and capacitor Cf, giving Vout equal to Iph times Rf.',
    'What Is a Transimpedance Amplifier?', s.svg())

s = S(590, 'Flowchart of six transimpedance amplifier design steps with a loop back when noise or bandwidth fails')
s.head('6 Design Steps for a Photodiode TIA', A2)
steps = [['1. Define current range', 'minimum and maximum photocurrent'], ['2. Choose Rf', 'max current gives near full swing'],
         ['3. Find total Cin', 'diode plus op amp input capacitance'], ['4. Check GBW', 'can the op amp reach the bandwidth?'],
         ['5. Calculate Cf', 'square root rule, next standard value'], ['6. Verify noise', 'compare with the smallest signal']]
for i, ln in enumerate(steps):
    y = 54 + i * 62
    s.box(40, y, 420, 48, ln, L if i % 2 == 0 else '#ffffff', A2, size=17)
    s.ar(240, y + 48, 240, y + 61 if i < 5 else y + 64, A2, 1.8)
s.dia(240, 470, 300, 84, ['Noise and', 'bandwidth OK?'], '#ffffff', A2)
s.pl([(390, 470), (500, 470), (500, 140), (462, 140)], RED, 2.5, True); s.t(430, 460, 'No', 17, RED, 'bold')
s.ar(240, 512, 240, 530, GREEN); s.t(252, 526, 'Yes', 17, GREEN, 'bold', 'start')
s.box(60, 532, 360, 44, ['Build and check the step response'], '#dcfce7', GREEN, size=17)
s.box(540, 54, 240, 250, ['Example', 'Iph 10 µA', 'Rf 100 kΩ', 'Vout 1.000 V', 'GBW 10 MHz', 'Cin 20 pF', 'f3dB 892 kHz', 'Cf 1.78 pF'], '#ffffff', A, size=17)
s.box(540, 330, 240, 110, ['Bigger Rf', 'less noise but', 'less bandwidth'], L, A2, size=17)
fig(slug, 'transimpedance-amplifier-design-steps-flowchart',
    'six transimpedance amplifier design steps flowchart from current range to noise check',
    'Diagram by Instrumentation Blog of the six TIA design steps, from current range, Rf and Cin to GBW, Cf and noise, looping back when bandwidth or noise falls short.',
    '6 Essential Transimpedance Amplifier Design Steps', s.svg())

s = S(530, 'Formula card for transimpedance amplifier gain, bandwidth and feedback capacitor with worked examples and noise numbers')
s.head('TIA Formulas With Worked Numbers', A2)
tiles = [['Gain', 'Vout = Iph × Rf', '10 µA × 100 kΩ', '= 1.000 V'], ['Bandwidth', '√(GBW ÷ (2π Rf Cin))', '10 MHz, 20 pF', '≈ 892.1 kHz'],
         ['Feedback Cf', '√(Cin ÷ (2π Rf GBW))', 'same values', '≈ 1.78 pF']]
for i, ln in enumerate(tiles): s.box(30 + i * 250, 60, 240, 180, ln, L if i % 2 == 0 else '#ffffff', A2, size=18)
s.box(30, 264, 740, 116, ['TI SBOA220 example, OPA323', '2.4 µA × 2 MΩ = 4.8 V full scale', 'Cf ≤ 3.98 pF for 20 kHz, 3.3 pF chosen, corner 24.1 kHz'], '#ffffff', A, size=17)
ch = [['40.7 nV/√Hz', '100 kΩ Johnson'], ['0.41 pA/√Hz', 'as current noise'], ['45°', 'phase margin'], ['60%', 'of GBW (ADI)']]
for i, ln in enumerate(ch): s.box(30 + i * 188, 404, 176, 80, ln, L if i % 2 == 1 else '#ffffff', A2, size=17)
s.t(400, 516, 'Larger Cin or Rf always lowers the bandwidth', 17, GREY)
fig(slug, 'transimpedance-amplifier-gain-bandwidth-cf-infographic',
    'transimpedance amplifier formulas: gain, bandwidth 892 kHz and Cf 1.78 pF example',
    'Diagram by Instrumentation Blog of TIA gain, bandwidth and feedback capacitor formulas, worked for 10 µA, 100 kΩ, 10 MHz and 20 pF, plus the TI 2 MΩ example.',
    'Transimpedance Amplifier Gain, Bandwidth and Cf Formulas', s.svg())

if __name__ == '__main__': main()
