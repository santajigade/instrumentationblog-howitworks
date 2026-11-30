import sys; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'
INK = '#1a2b4a'

def zig(s, x1, y1, x2, y2, c=INK, n=6, amp=10, w=2.5):
    """resistor zigzag between two points (horizontal or vertical)"""
    pts = [(x1, y1)]
    if y1 == y2:
        L = x2 - x1; a = x1 + L * 0.2; b = x2 - L * 0.2; pts.append((a, y1)); st = (b - a) / n
        for i in range(n): pts.append((a + st * (i + 0.5), y1 + (amp if i % 2 == 0 else -amp)))
        pts += [(b, y1), (x2, y2)]
    else:
        L = y2 - y1; a = y1 + L * 0.2; b = y2 - L * 0.2; pts.append((x1, a)); st = (b - a) / n
        for i in range(n): pts.append((x1 + (amp if i % 2 == 0 else -amp), a + st * (i + 0.5)))
        pts += [(x1, b), (x2, y2)]
    s.pl(pts, c, w, arrow=False)

def dot(s, x, y, c=INK, r=5): s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')

# ================= 1. Winding resistance test =================
slug = 'motor-winding-resistance-test'
A, A2, L = '#b45309', '#7c2d12', '#fff7ed'
s = S(520, 'Four wire Kelvin connection of a micro ohmmeter to one motor winding')
s.head('4 Wire Kelvin Connection to a Winding', A2)
s.box(260, 64, 280, 110, ['Micro ohmmeter', 'DC current source', 'and voltmeter'], L, A, size=18)
# terminals on meter bottom
for x, lab in [(290, 'I+'), (350, 'V+'), (450, 'V minus'), (510, 'I minus')]:
    dot(s, x, 174, A2, 6)
for x, lab in [(290, 'C1'), (350, 'P1'), (450, 'P2'), (510, 'C2')]:
    s.t(x + 8, 206, lab, 17, A2, 'bold', 'start')
# winding between U1 (x=200) and U2 (x=600) at y=380
s.raw(f'<rect x="170" y="360" width="60" height="40" rx="6" fill="#e5e7eb" stroke="{INK}" stroke-width="2"/>')
s.raw(f'<rect x="570" y="360" width="60" height="40" rx="6" fill="#e5e7eb" stroke="{INK}" stroke-width="2"/>')
s.t(200, 387, 'U1', 18, INK, 'bold'); s.t(600, 387, 'U2', 18, INK, 'bold')
zig(s, 230, 380, 570, 380, A, n=8, amp=14, w=3)
s.t(400, 430, 'Winding under test, often below 1 Ω', 18, A2, 'bold')
# current leads (outer) red thick
s.pl([(290, 174), (290, 240), (140, 240), (140, 370), (170, 370)], '#dc2626', 3, arrow=False)
s.pl([(510, 174), (510, 240), (660, 240), (660, 370), (630, 370)], '#dc2626', 3, arrow=False)
# sense leads (inner) blue
s.pl([(350, 174), (350, 290), (215, 290), (215, 360)], '#2563eb', 3, arrow=False)
s.pl([(450, 174), (450, 290), (585, 290), (585, 360)], '#2563eb', 3, arrow=False)
dot(s, 215, 360, '#2563eb', 6); dot(s, 585, 360, '#2563eb', 6)
dot(s, 170, 370, '#dc2626', 6); dot(s, 630, 370, '#dc2626', 6)
# legend
s.ln(30, 90, 80, 90, '#dc2626', 4); s.t(30, 120, 'Current leads', 17, '#dc2626', 'bold', 'start')
s.t(30, 142, 'outer clips', 17, GREY, 'normal', 'start')
s.ln(600, 90, 650, 90, '#2563eb', 4); s.t(600, 120, 'Sense leads', 17, '#2563eb', 'bold', 'start')
s.t(600, 142, 'inner clips', 17, GREY, 'normal', 'start')
s.t(400, 470, 'Sense leads carry almost no current, so lead and clip resistance cause no error', 17, GREY)
s.t(400, 498, 'Test current stays below 10 percent of rated winding current', 17, GREY)
fig(slug, 'winding-resistance-test-4-wire-kelvin-connection-diagram',
    'winding resistance test 4 wire Kelvin connection with current and sense clips on a winding',
    'Diagram by Instrumentation Blog showing a micro ohmmeter connected to a motor winding by the 4 wire Kelvin method, with sense clips placed inside the current clips.',
    'Why the 4 Wire Kelvin Method Is Used', s.svg())

s = S(540, 'Flowchart of the seven steps of a motor winding resistance test')
s.head('Winding Resistance Test Procedure', A2)
steps = [('Isolate and lock', 'prove motor dead'), ('Disconnect cables', 'and links'), ('Record winding', 'temperature'),
         ('Connect 4 wire leads', 'sense clips inside'), ('Inject DC current', 'wait until stable'), ('Measure all phases', 'same current'),
         ('Discharge, correct', 'and compare')]
for i, (a, b) in enumerate(steps):
    col = 0 if i < 4 else 1; row = i if i < 4 else i - 4
    x = 30 + col * 270; y = 60 + row * 74
    s.box(x, y, 250, 58, [a, b], A if i in (0, 6) else L, A, '#ffffff' if i in (0, 6) else INK, size=17)
    num(s, x + 4, y + 4, i + 1, A2, 14)
    if (i < 3) or (4 <= i < 6): s.ar(x + 125, y + 58, x + 125, y + 72)
s.pl([(280, 311), (290, 311), (290, 89), (298, 89)], A2, 2.5)
s.dia(670, 237, 220, 100, ['Unbalance above', '2 to 5 percent?'], '#ffffff', A, size=17)
s.ar(550, 237, 558, 237)
s.ar(670, 187, 670, 132); s.t(686, 166, 'No', 17, A2, 'bold', 'start')
s.box(565, 64, 210, 66, ['Record value', 'and trend it'], '#dcfce7', '#15803d', size=17)
s.ar(670, 287, 670, 318); s.t(686, 308, 'Yes', 17, A2, 'bold', 'start')
s.box(555, 320, 230, 84, ['Find the cause', 'one high: loose joint', 'one low: shorted turns'], '#fee2e2', '#b91c1c', size=17)
s.t(400, 450, 'Unbalance % = (R max minus R min) ÷ R average × 100', 19, A2, 'bold')
s.t(400, 484, 'Example: 1.02, 1.00 and 0.98 Ω give 0.04 ÷ 1.00 × 100 = 4 %', 18, INK)
s.t(400, 518, 'Always compare with the factory report or the last test on the same machine', 17, GREY)
fig(slug, 'winding-resistance-test-procedure-flowchart',
    'flowchart of seven steps to perform a motor winding resistance test and judge unbalance',
    'Diagram by Instrumentation Blog showing the seven winding resistance test steps from lockout to discharge, then judging phase unbalance against a 2 to 5 percent limit.',
    '7 Steps to Perform a Winding Resistance Test', s.svg())

s = S(560, 'Worked example of temperature correction and unbalance for winding resistance')
s.head('Temperature Correction Worked Example', A2)
for i, (ph, v) in enumerate([('R1', '1.250 Ω'), ('R2', '1.262 Ω'), ('R3', '1.247 Ω')]):
    x = 60 + i * 240
    s.raw(f'<rect x="{x}" y="66" width="200" height="86" rx="14" fill="{L}" stroke="{A}" stroke-width="2.5"/>')
    s.t(x + 100, 100, ph + ' at 30 °C', 18, A2, 'bold'); s.t(x + 100, 136, v, 24, INK, 'bold')
s.box(60, 176, 680, 60, ['R average = (1.250 + 1.262 + 1.247) ÷ 3 = 1.253 Ω'], '#ffffff', A, size=19, bold_first=False)
s.box(60, 252, 680, 60, ['Unbalance = (1.262 minus 1.247) ÷ 1.253 × 100 = 1.20 %'], '#ffffff', A, size=19, bold_first=False)
s.box(60, 328, 680, 60, ['Factor to 75 °C = (234.5 + 75) ÷ (234.5 + 30) = 309.5 ÷ 264.5 = 1.1701'], '#ffffff', A, size=18, bold_first=False)
s.box(60, 404, 680, 64, ['R average at 75 °C = 1.253 × 1.1701 = 1.4662 Ω'], A, A2, '#ffffff', size=21)
s.t(400, 504, 'K = 234.5 for copper, 225 for aluminium', 18, A2, 'bold')
s.t(400, 536, 'A 10 °C change shifts copper resistance by about 4 percent', 17, GREY)
fig(slug, 'winding-resistance-test-temperature-correction-infographic',
    'temperature correction of winding resistance to 75 °C with unbalance worked example',
    'Diagram by Instrumentation Blog working the example: 1.250, 1.262 and 1.247 Ω at 30 °C give 1.20 percent unbalance and 1.4662 Ω average at 75 °C.',
    'Temperature Correction Formula', s.svg())

# ================= 2. Common emitter amplifier =================
slug = 'transistor-common-emitter-amplifier'
A, A2, L = '#7c3aed', '#4c1d95', '#f5f3ff'
s = S(580, 'Common emitter amplifier circuit with voltage divider bias')
s.head('Common Emitter Amplifier Circuit', A2)
# rails
s.ln(150, 70, 640, 70, INK, 3); s.t(680, 77, 'VCC', 19, A2, 'bold')
s.ln(150, 520, 640, 520, INK, 3); s.t(680, 527, '0 V', 19, A2, 'bold')
# R1 (x=250) VCC to base node y=290
zig(s, 250, 70, 250, 260, INK, n=6, amp=10); s.t(222, 170, 'R1', 19, A, 'bold', 'end')
zig(s, 250, 320, 250, 520, INK, n=6, amp=10); s.t(222, 425, 'R2', 19, A, 'bold', 'end')
s.ln(250, 260, 250, 320, INK, 2.5); dot(s, 250, 290)
# transistor: base bar at x=400
s.ln(250, 290, 380, 290, INK, 2.5)
s.raw(f'<circle cx="410" cy="290" r="44" fill="{L}" stroke="{A}" stroke-width="2.5"/>')
s.ln(390, 260, 390, 320, INK, 4)
s.ln(380, 290, 390, 290, INK, 2.5)
s.ln(390, 275, 440, 245, INK, 2.5)  # collector lead
s.ar(390, 305, 438, 334, INK, 2.5)  # emitter with arrow (NPN)
s.ln(440, 245, 440, 210, INK, 2.5); s.ln(438, 334, 440, 334, INK, 2.5); s.ln(440, 334, 440, 370, INK, 2.5)
# RC
zig(s, 440, 70, 440, 210, INK, n=6, amp=10); s.t(468, 145, 'RC', 19, A, 'bold', 'start')
dot(s, 440, 210)
# RE and CE
dot(s, 440, 370)
zig(s, 440, 370, 440, 520, INK, n=5, amp=10); s.t(410, 455, 'RE', 19, A, 'bold', 'end')
s.ln(440, 370, 530, 370, INK, 2.5); s.ln(530, 370, 530, 432, INK, 2.5)
s.ln(510, 432, 550, 432, INK, 3); s.ln(510, 446, 550, 446, INK, 3)
s.ln(530, 446, 530, 520, INK, 2.5); s.t(562, 446, 'CE', 19, A, 'bold', 'start')
# Cout
s.ln(440, 210, 560, 210, INK, 2.5); s.ln(560, 190, 560, 230, INK, 3); s.ln(574, 190, 574, 230, INK, 3)
s.ln(574, 210, 650, 210, INK, 2.5); s.t(567, 180, 'Cout', 18, A, 'bold')
s.raw(f'<circle cx="656" cy="210" r="6" fill="#ffffff" stroke="{INK}" stroke-width="2"/>')
s.t(672, 216, 'Vout', 18, A2, 'bold', 'start')
# Cin
s.ln(80, 290, 150, 290, INK, 2.5); s.ln(150, 270, 150, 310, INK, 3); s.ln(164, 270, 164, 310, INK, 3)
s.ln(164, 290, 250, 290, INK, 2.5); s.t(157, 260, 'Cin', 18, A, 'bold')
s.raw(f'<circle cx="74" cy="290" r="6" fill="#ffffff" stroke="{INK}" stroke-width="2"/>')
s.t(70, 330, 'Vin', 18, A2, 'bold')
for x in (250, 440, 530): dot(s, x, 520); dot(s, 250, 70); dot(s, 440, 70)
s.t(470, 290, 'NPN', 17, A2, 'bold', 'start')
s.t(400, 562, 'Input at the base, output at the collector, emitter common to both', 17, GREY)
fig(slug, 'common-emitter-amplifier-circuit-diagram',
    'common emitter amplifier circuit with R1, R2, RC, RE, bypass capacitor and coupling capacitors',
    'Diagram by Instrumentation Blog of an NPN common emitter amplifier with R1 and R2 divider bias, collector resistor RC, emitter resistor RE with bypass CE, and coupling capacitors.',
    'Common Emitter Amplifier Circuit Components', s.svg())

s = S(600, 'Flowchart to calculate the Q point and voltage gain of a common emitter amplifier')
s.head('From Bias to Voltage Gain', A2)
fl = [['Base voltage', 'VB = VCC × R2 ÷ (R1 + R2)'], ['Emitter voltage', 'VE = VB minus 0.7 V'], ['Collector current', 'IC ≈ IE = VE ÷ RE'],
      ['Collector voltage', 'VC = VCC minus IC × RC, near VCC ÷ 2'], ['Dynamic emitter resistance', 're = 26 mV ÷ IC (mA)']]
for i, ls in enumerate(fl):
    y = 54 + i * 74
    s.box(40, y, 400, 60, ls, L if i % 2 == 0 else '#ffffff', A, size=17)
    if i < 4: s.ar(240, y + 60, 240, y + 72)
s.ar(240, 410, 240, 428)
s.dia(240, 474, 260, 90, ['Bypass CE', 'fitted?'], '#ffffff', A, size=18)
s.ar(370, 474, 468, 474); s.t(420, 462, 'No', 17, A2, 'bold')
s.box(470, 438, 310, 72, ['Av = minus RC ÷ (RE + re)', 'lower, stable gain'], '#ffffff', A, size=17)
s.ln(240, 519, 240, 556, INK, 2.5); s.ar(240, 556, 468, 556)
s.t(300, 546, 'Yes', 17, A2, 'bold')
s.box(470, 530, 310, 52, ['Av = minus RC ÷ re (full gain)'], A, A2, '#ffffff', size=17)
s.box(470, 70, 310, 300, ['Article example', 'IC = 2 mA, RC = 4.7 kΩ', 're = 26 ÷ 2 = 13 Ω', '', 'With CE:', 'Av = 4700 ÷ 13 ≈ 362', '', 'Without CE, RE = 470 Ω:', 'Av = 4700 ÷ 483 = 9.7'], '#fef9c3', '#a16207', size=18)
s.t(625, 410, 'Minus sign means 180° inversion', 17, A2, 'bold')
fig(slug, 'common-emitter-amplifier-q-point-gain-flowchart',
    'flowchart for common emitter amplifier Q point and voltage gain with and without bypass capacitor',
    'Diagram by Instrumentation Blog showing the calculation path from VB, VE and IC to re and gain, with IC 2 mA and RC 4.7 kΩ giving gains of 362 and 9.7.',
    'Voltage Gain of the Common Emitter Amplifier', s.svg())

s = S(560, 'Comparison chart of common emitter, common collector and common base amplifiers')
s.head('Three BJT Amplifier Configurations', A2)
cols = ['Common emitter', 'Common collector', 'Common base']
rows = [('Input / output', ['Base / collector', 'Base / emitter', 'Emitter / collector']),
        ('Voltage gain', ['High, RC ÷ re', 'Less than 1', 'High']),
        ('Current gain', ['High, β', 'High, β + 1', 'Less than 1, α']),
        ('Phase shift', ['180°', 'None', 'None']),
        ('Input impedance', ['Medium, β × re', 'High, β × RE', 'Low, re']),
        ('Output impedance', ['High, ≈ RC', 'Low, ≈ re', 'High']),
        ('Main use', ['General amplifier', 'Buffer', 'RF amplifier'])]
x0, cw, fw, rh, y0 = 20, 205, 150, 56, 62
for j, c in enumerate(cols):
    x = x0 + fw + j * cw
    s.raw(f'<rect x="{x}" y="{y0}" width="{cw-6}" height="48" rx="8" fill="{A if j == 0 else A2}"/>')
    s.t(x + (cw - 6) / 2, y0 + 31, c, 18, '#ffffff', 'bold')
for i, (lab, vals) in enumerate(rows):
    y = y0 + 56 + i * rh
    s.raw(f'<rect x="{x0}" y="{y}" width="{fw + 3*cw - 6}" height="{rh-6}" rx="6" fill="{L if i % 2 == 0 else "#ffffff"}" stroke="#ddd6fe" stroke-width="1.5"/>')
    s.t(x0 + 10, y + 32, lab, 17, A2, 'bold', 'start')
    for j, v in enumerate(vals): s.t(x0 + fw + j * cw + (cw - 6) / 2, y + 32, v, 17, INK, 'bold' if j == 0 else 'normal')
s.t(400, 540, 'Only the common emitter stage gives both voltage gain and current gain', 17, GREY)
fig(slug, 'common-emitter-vs-common-collector-common-base-chart',
    'chart comparing common emitter, common collector and common base gain, phase and impedance',
    'Diagram by Instrumentation Blog comparing the three BJT amplifier configurations by terminals, voltage gain, current gain, phase shift, input and output impedance and main use.',
    'Three BJT Amplifier Configurations Compared', s.svg())

# ================= 3. RMS value =================
slug = 'rms-value-explained-ac-measurements'
A, A2, L = '#0d9488', '#134e4a', '#f0fdfa'
import math
s = S(500, 'Sine wave showing peak voltage 325 V and RMS value 230 V')
s.head('Peak and RMS on a 230 V Mains Sine Wave', A2)
ox, oy, W, Hh = 120, 260, 600, 170  # 170 px = 325 V
s.ln(ox, oy, ox + W + 20, oy, GREY, 2); s.ar(ox, oy + 190, ox, 60, GREY, 2)
pts = [(ox + W * k / 200, oy - Hh * math.sin(2 * math.pi * k / 200)) for k in range(201)]
s.pl([(round(a, 1), round(b, 1)) for a, b in pts], A, 3.5, arrow=False)
yr = oy - Hh * 0.7071
s.ln(ox, oy - Hh, ox + W, oy - Hh, '#dc2626', 2, '7 6'); s.ln(ox, round(yr, 1), ox + W, round(yr, 1), '#7c3aed', 3, '10 6')
s.ln(ox, oy + Hh, ox + W, oy + Hh, '#dc2626', 2, '7 6')
s.t(ox - 10, oy - Hh + 6, '+325 V', 17, '#dc2626', 'bold', 'end'); s.t(ox - 10, round(yr, 1) + 6, '230 V', 17, '#7c3aed', 'bold', 'end')
s.t(ox - 10, oy + 6, '0 V', 17, GREY, 'bold', 'end'); s.t(ox - 10, oy + Hh + 6, 'minus 325 V', 17, '#dc2626', 'bold', 'end')
s.t(ox + W - 140, oy - Hh - 12, 'Peak', 18, '#dc2626', 'bold')
s.box(ox + W * 0.56, oy - 60, 240, 50, ['RMS = 70.7 % of peak'], '#ede9fe', '#7c3aed', size=18)
s.t(762, oy + 28, 'time', 17, GREY)
s.t(400, 472, 'Average over one full cycle is zero; RMS gives the heating value', 18, INK, 'bold')
fig(slug, 'rms-value-sine-wave-peak-diagram',
    'rms value of a 230 V sine wave compared with its 325 V peak',
    'Diagram by Instrumentation Blog plotting one cycle of 230 V mains with the 325 V peak lines and the RMS line at 70.7 percent of peak.',
    'Visualizing RMS on a Sine Wave', s.svg())

s = S(560, 'Flowchart of the root mean square calculation steps')
s.head('Root Mean Square in Three Steps', A2)
blocks = [('Start', ['Waveform v(t)', 'one full cycle T'], L), ('Square', ['v(t)²', 'negative halves', 'become positive'], '#ffffff'),
          ('Mean', ['Average the', 'squares over T'], '#ffffff'), ('Root', ['Square root', 'of the mean'], A)]
for i, (h, ls, f) in enumerate(blocks):
    x = 22 + i * 196
    s.t(x + 85, 82, h, 20, A2, 'bold')
    s.box(x, 96, 170, 120, ls, f, A, '#ffffff' if f == A else INK, size=17, bold_first=False)
    if i < 3: s.ar(x + 172, 156, x + 194, 156)
s.box(40, 250, 720, 60, ['RMS = √[ (1 ÷ T) ∫ v(t)² dt ]'], '#ffffff', A2, size=22)
s.t(400, 350, 'Sine wave example, Vpeak = 325 V', 19, A2, 'bold')
s.box(40, 370, 220, 92, ['Square', '325² = 105,625'], L, A, size=17)
s.box(290, 370, 220, 92, ['Mean of sin²', 'is one half:', '52,812.5'], L, A, size=17)
s.box(540, 370, 220, 92, ['Root', '√52,812.5', '≈ 229.8 V'], A, A2, '#ffffff', size=17)
s.ar(262, 416, 288, 416); s.ar(512, 416, 538, 416)
s.t(400, 500, 'Same as 325 × 0.707 ≈ 230 V RMS', 19, INK, 'bold')
s.t(400, 532, 'The 0.707 factor holds only for a pure, undistorted sine wave', 17, GREY)
fig(slug, 'rms-value-calculation-steps-flowchart',
    'flowchart of rms value calculation: square the waveform, take the mean, then the root',
    'Diagram by Instrumentation Blog showing root mean square as square, mean and root steps, worked for a 325 V peak sine wave giving about 230 V RMS.',
    'The RMS Formula, Step by Step', s.svg())

s = S(540, 'Infographic of RMS factor and crest factor for sine, square and triangle waves')
s.head('RMS Factor and Crest Factor by Waveform', A2)
cards = [('Sine wave', '× 0.707', '1.41', 'sine'), ('Square wave', '× 1.0', '1.0', 'sq'), ('Triangle wave', '÷ √3 = × 0.577', '1.73', 'tri')]
for i, (h, k, cf, kind) in enumerate(cards):
    x = 24 + i * 256
    s.raw(f'<rect x="{x}" y="62" width="240" height="330" rx="14" fill="{L}" stroke="{A}" stroke-width="2.5"/>')
    s.t(x + 120, 96, h, 20, A2, 'bold')
    cx, cy, w, hh = x + 30, 170, 180, 46
    s.ln(cx, cy, cx + w, cy, '#9ca3af', 1.5)
    if kind == 'sine': p = [(cx + w * k2 / 60, cy - hh * math.sin(2 * math.pi * k2 / 60)) for k2 in range(61)]
    elif kind == 'sq': p = [(cx, cy), (cx, cy - hh), (cx + w / 2, cy - hh), (cx + w / 2, cy + hh), (cx + w, cy + hh), (cx + w, cy)]
    else: p = [(cx, cy), (cx + w / 4, cy - hh), (cx + 3 * w / 4, cy + hh), (cx + w, cy)]
    s.pl([(round(a, 1), round(b, 1)) for a, b in p], A, 3, arrow=False)
    s.t(x + 120, 262, 'V RMS = V peak', 17, INK)
    s.t(x + 120, 290, k, 20, A2, 'bold')
    s.raw(f'<rect x="{x+30}" y="314" width="180" height="56" rx="10" fill="{A}"/>')
    s.t(x + 120, 350, 'Crest factor ' + cf, 18, '#ffffff', 'bold')
s.box(24, 412, 752, 58, ['Switch mode PSU current: crest factor 3.0 or more, use a true RMS meter'], '#fef3c7', '#b45309', size=18, bold_first=False)
s.t(400, 508, 'Crest factor = peak ÷ RMS', 19, A2, 'bold')
fig(slug, 'rms-value-crest-factor-waveforms-infographic',
    'rms value factors and crest factor for sine, square and triangle waveforms',
    'Diagram by Instrumentation Blog comparing RMS factors of 0.707, 1.0 and 0.577 and crest factors of 1.41, 1.0 and 1.73, with switch mode current above 3.0.',
    'Crest Factor: How Far Peak Sits Above RMS', s.svg())

# ================= 4. PLC compare instructions =================
slug = 'plc-compare-instructions'
A, A2, L = '#be123c', '#881337', '#fff1f2'
def cmpblk(s, x, y, op, desc, a, b, w=250):
    s.raw(f'<rect x="{x}" y="{y}" width="{w}" height="96" rx="6" fill="#ffffff" stroke="{A}" stroke-width="2.5"/>')
    s.raw(f'<rect x="{x}" y="{y}" width="{w}" height="28" rx="6" fill="{A}"/>')
    s.t(x + w / 2, y + 21, op + '  ' + desc, 17, '#ffffff', 'bold')
    s.t(x + 12, y + 54, 'Source A: ' + a, 17, INK, 'normal', 'start')
    s.t(x + 12, y + 82, 'Source B: ' + b, 17, INK, 'normal', 'start')
def coil(s, x, y, lab):
    s.raw(f'<path d="M{x} {y-18} Q{x-12} {y} {x} {y+18}" fill="none" stroke="{INK}" stroke-width="3"/>')
    s.raw(f'<path d="M{x+30} {y-18} Q{x+42} {y} {x+30} {y+18}" fill="none" stroke="{INK}" stroke-width="3"/>')
    s.t(x + 15, y + 44, lab, 17, A2, 'bold')
s = S(560, 'Ladder rungs using GRT, LES and EQU compare instructions')
s.head('PLC Compare Instructions on Ladder Rungs', A2)
s.ln(30, 60, 30, 520, INK, 4); s.ln(770, 60, 770, 520, INK, 4)
rungs = [('GRT', 'Greater Than', 'Pressure', 'HighPressLimit', 'HighPressAlarm'),
         ('LES', 'Less Than', 'TankLevel', 'LowLevelLimit', 'LowLevelAlarm'),
         ('EQU', 'Equal', 'BatchCount', 'BatchTarget', 'FillValve_Open')]
for i, (op, d, a, b, c) in enumerate(rungs):
    y = 72 + i * 150; yc = y + 48
    s.ln(30, yc, 120, yc, INK, 2.5)
    cmpblk(s, 120, y, op, d, a, b, 300)
    s.ln(420, yc, 590, yc, INK, 2.5); coil(s, 590, yc, c); s.ln(622, yc, 770, yc, INK, 2.5)
    s.t(505, yc - 12, 'true: power flows', 17, A, 'bold')
s.t(400, 532, 'Compare blocks sit on the left like contacts; coils sit on the right', 17, GREY)
fig(slug, 'plc-compare-instruction-ladder-rungs-diagram',
    'plc compare instruction rungs with GRT high alarm, LES low alarm and EQU batch target',
    'Diagram by Instrumentation Blog showing three ladder rungs where GRT, LES and EQU compare blocks act as contacts that energise alarm and valve coils when true.',
    'The 4 PLC Compare Instructions with Rung Examples', s.svg())

s = S(580, 'Flowchart of on off temperature control and delayed high alarm using compare instructions')
s.head('Tolerance Band Control With LES and GRT', A2)
s.box(270, 56, 260, 56, ['Read temperature'], L, A, size=18)
s.ar(400, 112, 400, 136)
s.dia(400, 190, 300, 104, ['LES: temp below', 'lower limit?'], '#ffffff', A, size=18)
s.ar(550, 190, 590, 190); s.t(570, 178, 'Yes', 17, A2, 'bold')
s.box(592, 160, 180, 60, ['Heater ON'], '#dcfce7', '#15803d', size=19)
s.ar(400, 242, 400, 268); s.t(420, 260, 'No', 17, A2, 'bold', 'start')
s.dia(400, 322, 300, 104, ['GRT: temp above', 'upper limit?'], '#ffffff', A, size=18)
s.ar(550, 322, 590, 322); s.t(570, 310, 'Yes', 17, A2, 'bold')
s.box(592, 292, 180, 60, ['Heater OFF'], '#fee2e2', '#b91c1c', size=19)
s.ar(400, 374, 400, 400); s.t(420, 392, 'No', 17, A2, 'bold', 'start')
s.box(270, 400, 260, 56, ['Inside band: hold'], L, A, size=18)
s.pl([(270, 428), (150, 428), (150, 84), (268, 84)], A2, 2.5)
s.t(140, 260, 'next scan', 17, A2, 'bold', 'end')
s.box(572, 388, 210, 108, ['Separate alarm rung', 'GRT on alarm limit', 'enables TON timer,', 'DN bit sets alarm'], '#fef3c7', '#b45309', size=17)
s.t(400, 520, 'The TON delay stops nuisance alarms from short spikes', 18, INK, 'bold')
s.t(400, 552, 'Compares in series act as AND, in parallel as OR', 17, GREY)
fig(slug, 'plc-compare-instruction-temperature-control-flowchart',
    'flowchart of on off heater control using LES and GRT compare instructions with TON alarm delay',
    'Diagram by Instrumentation Blog showing a tolerance band: LES below the lower limit turns the heater on, GRT above the upper limit turns it off and enables a TON alarm.',
    'Real-World Applications Using PLC Compare Instructions', s.svg())

s = S(560, 'Truth chart of six PLC compare instructions with Source B equal to 50')
s.head('All 6 Compare Instructions, Source B = 50', A2)
ops = [('EQU', 'A = B'), ('NEQ', 'A not equal B'), ('LES', 'A < B'), ('GRT', 'A > B'), ('LEQ', 'A ≤ B'), ('GEQ', 'A ≥ B')]
res = {'EQU': (0, 1, 0), 'NEQ': (1, 0, 1), 'LES': (1, 0, 0), 'GRT': (0, 0, 1), 'LEQ': (1, 1, 0), 'GEQ': (0, 1, 1)}
x0, y0 = 40, 62
heads = ['Instruction', 'True when', 'A = 40', 'A = 50', 'A = 60']
xs = [40, 200, 420, 540, 660]; ws = [150, 210, 110, 110, 110]
for x, w, h in zip(xs, ws, heads):
    s.raw(f'<rect x="{x}" y="{y0}" width="{w}" height="46" rx="8" fill="{A2}"/>'); s.t(x + w / 2, y0 + 30, h, 18, '#ffffff', 'bold')
for i, (op, tw) in enumerate(ops):
    y = y0 + 56 + i * 60
    s.raw(f'<rect x="40" y="{y}" width="150" height="50" rx="8" fill="{L}" stroke="{A}" stroke-width="2"/>'); s.t(115, y + 32, op, 20, A2, 'bold')
    s.raw(f'<rect x="200" y="{y}" width="210" height="50" rx="8" fill="#ffffff" stroke="#fecdd3" stroke-width="2"/>'); s.t(305, y + 32, tw, 18, INK)
    for j, v in enumerate(res[op]):
        x = xs[2 + j]
        s.raw(f'<rect x="{x}" y="{y}" width="110" height="50" rx="8" fill="{"#dcfce7" if v else "#f3f4f6"}" stroke="{"#15803d" if v else "#d1d5db"}" stroke-width="2"/>')
        s.t(x + 55, y + 32, 'TRUE' if v else 'false', 18, '#15803d' if v else GREY, 'bold' if v else 'normal')
s.t(400, 500, 'LES and GRT are strict: at A = B they are false', 18, INK, 'bold')
s.t(400, 532, 'Avoid EQU on REAL values; use a LES and GRT tolerance band', 17, GREY)
fig(slug, 'plc-compare-instruction-truth-chart',
    'chart of EQU, NEQ, LES, GRT, LEQ and GEQ results for three Source A values',
    'Diagram by Instrumentation Blog showing when each PLC compare instruction is true for Source A values of 40, 50 and 60 against Source B of 50.',
    'All 6 PLC Compare Instructions: Quick Reference', s.svg())

# ================= 5. Pipe expansion loop =================
slug = 'pipe-expansion-loop-in-steam-piping'
A, A2, L = '#0369a1', '#0c4a6e', '#f0f9ff'
s = S(520, 'Plan view of a U shaped expansion loop between two anchors in a steam line')
s.head('Expansion Loop Between Two Anchors', A2)
yp = 380
# pipe path: anchor left at 60 -> loop at 340..460 going up to 150
path = [(60, yp), (340, yp), (340, 150), (460, 150), (460, yp), (740, yp)]
s.pl(path, '#94a3b8', 18, arrow=False)
s.pl(path, A, 3, arrow=False)
for x in (60, 740):
    s.raw(f'<rect x="{x-16}" y="{yp-30}" width="32" height="60" fill="{A2}"/>')
s.t(60, yp + 58, 'Anchor', 18, A2, 'bold'); s.t(740, yp + 58, 'Anchor', 18, A2, 'bold')
for x in (180, 260, 540, 620):
    s.raw(f'<rect x="{x-12}" y="{yp-22}" width="24" height="10" fill="#64748b"/><rect x="{x-12}" y="{yp+12}" width="24" height="10" fill="#64748b"/>')
s.t(220, yp + 58, 'Guides', 17, GREY, 'bold'); s.t(580, yp + 58, 'Guides', 17, GREY, 'bold')
s.ar(150, yp - 40, 300, yp - 40, '#dc2626', 3); s.ar(660, yp - 40, 530, yp - 40, '#dc2626', 3)
s.t(225, yp - 54, 'Growth', 17, '#dc2626', 'bold'); s.t(595, yp - 54, 'Growth', 17, '#dc2626', 'bold')
# dimensions
s.ln(340, 110, 460, 110, INK, 1.5); s.ar(400, 110, 340, 110, INK, 1.5); s.ar(400, 110, 460, 110, INK, 1.5)
s.t(400, 96, 'Width W', 18, INK, 'bold')
s.ar(490, 265, 490, 152, INK, 1.5); s.ar(490, 265, 490, yp - 2, INK, 1.5)
s.t(502, 272, 'Depth ≈ 2 W', 18, INK, 'bold', 'start')
s.t(220, 220, 'Loop bends like', 17, A2, 'bold'); s.t(220, 244, 'a spring', 17, A2, 'bold')
s.t(400, 480, 'Width is set by total expansion from both sides; no moving parts', 17, GREY)
fig(slug, 'pipe-expansion-loop-in-steam-piping-plan-diagram',
    'pipe expansion loop in steam piping between two anchors with guides, width and depth',
    'Diagram by Instrumentation Blog showing a U shaped steam expansion loop between two anchors, with guides, growth from both sides and loop depth about twice the width.',
    'What Is a Pipe Expansion Loop?', s.svg())

s = S(600, 'Flowchart for sizing a steam pipe expansion loop')
s.head('Sizing a Steam Expansion Loop', A2)
st = [['1. Line data', '30 m carbon steel, 30 to 300 °C'], ['2. Temperature rise', 'ΔT = 300 minus 30 = 270 °C'],
      ['3. Expansion coefficient', 'α ≈ 0.000012 per °C'], ['4. Thermal growth', 'ΔL = α × L × ΔT ≈ 0.097 m, about 97 mm'],
      ['5. Loop width', 'from total growth of both sides'], ['6. Loop depth', 'about twice the width'],
      ['7. Check design', 'anchors, guides, space, ASME B31.1 or B31.3']]
for i, ls in enumerate(st):
    y = 54 + i * 74
    s.box(110, y, 580, 60, ls, L if i not in (3, 6) else A, A, '#ffffff' if i in (3, 6) else INK, size=18)
    if i < 6: s.ar(400, y + 60, 400, y + 72)
s.t(400, 588, 'More expansion means a larger loop width and greater flexibility', 17, GREY)
fig(slug, 'pipe-expansion-loop-in-steam-piping-sizing-flowchart',
    'flowchart for sizing a steam expansion loop from thermal growth to loop width and depth',
    'Diagram by Instrumentation Blog showing loop sizing steps for a 30 m steel steam line heated to 300 °C, growing about 97 mm, then setting width and depth.',
    'Design Considerations Engineers Evaluate', s.svg())

s = S(540, 'Bar chart of thermal growth of a 30 m carbon steel steam line')
s.head('Growth of a 30 m Carbon Steel Line', A2)
bx, by, bh = 150, 420, 300   # 300 px = 120 mm
s.ln(bx, by, 740, by, INK, 2); s.ln(bx, by, bx, by - bh - 10, INK, 2)
for mm in (0, 40, 80, 120):
    y = by - bh * mm / 120
    s.ln(bx - 6, y, bx, y, INK, 2); s.t(bx - 12, y + 6, f'{mm} mm', 17, GREY, 'normal', 'end')
    if mm: s.ln(bx, y, 740, y, '#e5e7eb', 1)
data = [(100, 36), (200, 72), (270, 97)]
for i, (dt, mm) in enumerate(data):
    x = 220 + i * 170; h = bh * mm / 120
    s.raw(f'<rect x="{x}" y="{by-h:.1f}" width="110" height="{h:.1f}" rx="6" fill="{A if dt == 270 else "#7dd3fc"}"/>')
    s.t(x + 55, by - h - 12, f'{mm} mm', 20, A2, 'bold')
    s.t(x + 55, by + 28, f'ΔT = {dt} °C', 18, INK, 'bold')
s.t(400, 486, 'ΔL = 0.000012 per °C × 30 m × ΔT', 19, A2, 'bold')
s.t(400, 520, 'Restrained growth turns into compressive stress, weld cracks and buckling', 17, GREY)
fig(slug, 'pipe-expansion-loop-in-steam-piping-thermal-growth-chart',
    'thermal growth chart of a 30 m carbon steel steam pipe at three temperature rises',
    'Diagram by Instrumentation Blog plotting growth of a 30 m carbon steel line using 0.000012 per °C: about 36, 72 and 97 mm for rises of 100, 200 and 270 °C.',
    'What Is Thermal Expansion in Piping?', s.svg())

if __name__ == '__main__': main()
