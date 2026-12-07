import sys, math; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'
RED = '#dc2626'
GREEN = '#15803d'
BLUE = '#2563eb'

def dot(s, x, y, c='#1a2b4a', r=5): s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def rect(s, x, y, w, h, fill='#ffffff', stroke='#1a2b4a', sw=2.5, rx=0):
    s.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def circ(s, x, y, r, fill='#ffffff', stroke='#1a2b4a', sw=2.5):
    s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def inst(s, x, y, tag, c, r=26):
    circ(s, x, y, r, '#ffffff', c, 2.5); s.t(x, y + 6, tag, 17, c, 'bold')

# ================= 1. DPT calibration =================
slug = 'calibration-process-differential-pressure-transmitter'
A, A2, L = '#0f766e', '#134e4a', '#f0fdfa'

s = S(560, 'Calibration setup of a differential pressure transmitter with 24 V supply, multimeter, HART calibrator and pressure source')
s.head('DP Transmitter Calibration Setup', A2)
s.box(40, 80, 170, 90, ['24 V DC', 'power supply'], L, A, size=18)
s.box(300, 80, 170, 90, ['Multimeter', 'in series, mA'], L, A, size=18)
rect(s, 560, 190, 200, 120, '#ffffff', A2, 2.5, 10)
s.t(660, 240, 'DP transmitter', 18, A2, 'bold'); s.t(660, 268, '4 to 20 mA output', 17, GREY)
# loop wiring
s.ln(210, 112, 300, 112, RED, 3); s.t(232, 102, '+', 18, RED, 'bold')
s.pl([(470, 112), (660, 112), (660, 190)], RED, 3, False)
s.pl([(560, 286), (125, 286), (125, 170)], A2, 3, False); s.t(140, 196, '−', 20, A2, 'bold')
# HART across loop
s.box(300, 330, 190, 80, ['HART calibrator', 'trim zero and span'], '#ffffff', A, size=17)
s.ln(345, 330, 345, 286, A, 2.5, '6 4'); s.ln(445, 330, 445, 286, A, 2.5, '6 4')
dot(s, 345, 286, A); dot(s, 445, 286, A)
# ports
circ(s, 610, 330, 14, A, A2, 2); s.t(610, 336, 'H', 17, '#ffffff', 'bold')
circ(s, 710, 330, 14, '#ffffff', A2, 2); s.t(710, 336, 'L', 17, A2, 'bold')
s.ln(610, 316, 610, 310, A2, 2.5); s.ln(710, 316, 710, 310, A2, 2.5)
s.box(440, 440, 170, 80, ['Pressure source', 'hand pump'], '#fef9c3', '#a16207', size=17)
s.pl([(525, 440), (525, 400), (610, 400), (610, 346)], '#a16207', 4, True)
s.ln(710, 344, 710, 400, A2, 2.5, '5 4')
s.t(710, 425, 'L port open', 17, A2, 'bold'); s.t(710, 447, 'to atmosphere', 17, GREY)
s.t(40, 470, 'Manifold:', 17, A2, 'bold', 'start')
s.t(40, 494, 'equalizing valve closed,', 17, GREY, 'normal', 'start')
s.t(40, 518, 'block valves open', 17, GREY, 'normal', 'start')
fig(slug, 'calibration-process-of-differential-pressure-transmitter-setup-diagram',
    'calibration process of differential pressure transmitter setup with multimeter, HART calibrator and hand pump',
    'Diagram by Instrumentation Blog of the DPT calibration circuit: 24 V DC supply, multimeter in series, HART calibrator on the loop and pressure on the H port.',
    'Tools Required in Calibration Process of Differential Pressure Transmitter', s.svg())

s = S(560, 'Flowchart of the seven step calibration process of a differential pressure transmitter')
s.head('Calibration Process of DP Transmitter: 7 Steps', A2)
left = [['Step 1: Record details', 'range, span, LRL, URL, MWP'], ['Step 2: Set up circuit', '24 V DC, meter in series'],
        ['Step 3: Apply 0 to 100%', 'rising then falling, record mA'], ['Step 4: Zero trim', '0% pressure must read 4 mA']]
right = [['Step 5: Span trim', '100% must read 20 mA'], ['Step 6: Recheck zero', 'span trim can shift zero'],
         ['Step 7: Final validation', 'all 5 points, both directions'], ['Error within limits', 'transmitter is calibrated']]
ys = [64, 172, 280, 388]
for i, st in enumerate(left):
    s.box(40, ys[i], 330, 76, st, L if i % 2 == 0 else '#ffffff', A, size=17)
    if i < 3: s.ar(205, ys[i] + 76, 205, ys[i + 1] - 2)
for i, st in enumerate(right):
    y = ys[3 - i]
    last = i == 3
    s.box(430, y, 330, 76, st, A if last else (L if i % 2 == 0 else '#ffffff'), A2 if last else A, '#ffffff' if last else '#1a2b4a', size=17)
    if i < 3: s.ar(595, y, 595, ys[2 - i] + 78)
s.ar(370, 426, 428, 426)
s.t(400, 510, 'If any point is outside limits, repeat zero and span trim', 17, A2, 'bold')
s.t(400, 536, 'Test points: 0, 25, 50, 75 and 100% of span', 17, GREY)
fig(slug, 'calibration-process-of-differential-pressure-transmitter-flowchart',
    'step by step flowchart of DP transmitter calibration with zero trim, span trim and validation',
    'Diagram by Instrumentation Blog of the seven calibration steps for a DP transmitter, from recording details to zero trim, span trim and final validation.',
    'Step-by-Step Calibration Process of Differential Pressure Transmitter', s.svg())

s = S(540, 'Chart of calibration errors for a 0 to 1000 Pa DP transmitter at five test points')
s.head('Example: 0 to 1000 Pa Calibration Results', A2)
pts = [(0, '4.00', '4.02', 0.02), (250, '8.00', '8.05', 0.05), (500, '12.00', '12.01', 0.01), (750, '16.00', '16.03', 0.03), (1000, '20.00', '19.98', -0.02)]
zero = 300; k = 3000
s.ln(100, zero, 760, zero, A2, 2.5)
s.ln(100, 120, 100, 380, A2, 2)
for v in (0.05, -0.02):
    y = zero - v * k
    s.ln(96, y, 760, y, '#d1d5db', 1.5, '4 4')
s.t(92, zero - 0.05 * k + 6, '+0.05', 17, GREY, 'normal', 'end')
s.t(92, zero + 6, '0', 17, GREY, 'normal', 'end')
s.t(92, zero + 0.02 * k + 6, '−0.02', 17, GREY, 'normal', 'end')
s.t(40, 100, 'Error, mA', 17, A2, 'bold', 'start')
for i, (p, e, a, err) in enumerate(pts):
    x = 160 + i * 130
    y1 = zero - err * k
    col = A if err >= 0 else RED
    rect(s, x - 30, min(y1, zero), 60, abs(err * k), col, col, 1, 2)
    lab = f'+{err:.2f}' if err >= 0 else f'−{abs(err):.2f}'
    s.t(x, (y1 - 10) if err >= 0 else (y1 + 24), lab, 17, col, 'bold')
    s.t(x, 410, f'{p} Pa', 17, A2, 'bold')
    s.t(x, 436, f'expect {e}', 17, GREY)
    s.t(x, 460, f'read {a}', 17, GREY)
s.box(110, 480, 580, 48, ['Expected mA = 4 + 16 × (P ÷ 1000)'], L, A, size=18)
fig(slug, 'calibration-process-of-differential-pressure-transmitter-chart',
    'DP transmitter calibration table chart with expected and actual mA and error at five points',
    'Diagram by Instrumentation Blog of the 0 to 1000 Pa calibration example: expected 4 to 20 mA, measured output and the error at each test point.',
    'Example: Calibration Table (0 to 1000 Pa)', s.svg())

# ================= 2. Emergency shutdown system =================
slug = 'emergency-shutdown-system-esd'
A, A2, L = '#b91c1c', '#7f1d1d', '#fef2f2'

s = S(540, 'Emergency shutdown system with three pressure transmitters, safety logic solver, shutdown valve and blowdown valve')
s.head('Emergency Shutdown System: Key Components', A2)
# vessel
rect(s, 300, 290, 200, 150, '#e0f2fe', '#1a2b4a', 3, 40)
s.t(400, 372, 'Process vessel', 18, '#1a2b4a', 'bold')
# inlet with SDV
s.ln(40, 400, 300, 400, '#1a2b4a', 5)
s.ar(50, 420, 110, 420, '#0369a1', 2.5); s.t(80, 444, 'feed', 17, '#0369a1', 'bold')
valve_v(s, 200, 400, A2)
s.raw(f'<polygon points="189,389 211,389 200,400" fill="{A}"/>')
s.ln(200, 389, 200, 366, A2, 2.5); rect(s, 186, 346, 28, 20, '#ffffff', A2, 2)
s.t(200, 470, 'SDV', 18, A2, 'bold'); s.t(200, 494, 'fail closed', 17, GREY)
# BDV to flare
s.pl([(500, 330), (640, 330), (640, 470)], '#1a2b4a', 5, False)
valve_v(s, 640, 400, A2)
s.ln(640, 400, 666, 400, A2, 2.5); rect(s, 666, 390, 22, 20, '#ffffff', A2, 2)
s.ar(640, 470, 640, 510, '#ea580c', 3); s.t(700, 520, 'to flare', 17, '#ea580c', 'bold')
s.t(560, 470, 'BDV', 18, A2, 'bold'); s.t(560, 494, 'fail open', 17, GREY)
# transmitters
for i, x in enumerate((330, 400, 470)):
    inst(s, x, 232, f'PT{i+1}', A2, 28)
    s.ln(x, 260, x, 290, A2, 2.5)
s.t(400, 186, '2oo3 voting', 18, A, 'bold')
# logic solver
s.box(270, 66, 260, 84, ['Safety logic solver', 'de energise to trip'], A, A2, '#ffffff', size=17)
for x in (330, 400, 470): s.ln(x, 204, x, 150, A2, 2, '6 4')
s.pl([(270, 108), (200, 108), (200, 344)], A, 2.5, True, '6 4')
s.pl([(530, 108), (677, 108), (677, 388)], A, 2.5, True, '6 4')
fig(slug, 'emergency-shutdown-system-components-diagram',
    'emergency shutdown system diagram with 2oo3 transmitters, logic solver, SDV and BDV to flare',
    'Diagram by Instrumentation Blog of an emergency shutdown system: three voting pressure transmitters, a safety logic solver, a fail closed SDV and a fail open BDV.',
    'Key Components', s.svg())

s = S(580, 'Flowchart of how an emergency shutdown trip happens from process deviation to safe state')
s.head('How an ESD Trip Happens', A2)
s.box(230, 60, 340, 64, ['Process deviation', 'pressure exceeds trip point'], L, A, size=17)
s.ar(400, 124, 400, 150)
s.dia(400, 202, 300, 100, ['2 of 3 transmitters', 'agree?'], '#ffffff', A2, size=17)
s.pl([(550, 202), (685, 202), (685, 228)], A2)
s.t(612, 192, 'No', 17, A2, 'bold'); s.box(600, 230, 170, 70, ['No trip,', 'alarm only'], '#ffffff', GREY, size=17)
s.ar(400, 252, 400, 282); s.t(420, 274, 'Yes', 17, A2, 'bold', 'start')
s.box(230, 284, 340, 64, ['Logic solver', 'de energises outputs'], L, A, size=17)
s.ln(400, 348, 400, 362, A2, 2.5)
s.box(60, 376, 300, 64, ['SDVs close', 'isolate inventory'], '#ffffff', A, size=17)
s.box(440, 376, 300, 64, ['BDVs open', 'depressurise to flare'], '#ffffff', A, size=17)
s.ln(210, 362, 590, 362, A2, 2.5); s.ar(210, 362, 210, 374); s.ar(590, 362, 590, 374)
s.ar(210, 440, 210, 470); s.ar(590, 440, 590, 470)
s.box(150, 472, 500, 60, ['Safe state: unit isolated and depressurised'], A, A2, '#ffffff', size=18)
s.t(400, 562, 'Reset only after the cause is found and cleared', 17, GREY)
fig(slug, 'emergency-shutdown-system-trip-sequence-flowchart',
    'ESD trip sequence flowchart from 2oo3 voting to shutdown valves closing and blowdown',
    'Diagram by Instrumentation Blog of an ESD trip: deviation, 2oo3 vote, logic solver de energises, SDVs close and BDVs open to reach a safe state.',
    'How a Trip Happens', s.svg())

s = S(570, 'PFDavg formula card for a single channel ESD function with worked example and SIL 2 band')
s.head('PFDavg for a 1oo1 ESD Function', A2)
s.box(120, 60, 560, 60, ['PFDavg ≈ λDU × TI ÷ 2,  RRF = 1 ÷ PFDavg'], A, A2, '#ffffff', size=20)
rows = [('λDU', '0.000002 per hour', '2 failures per million hours'), ('TI', '8760 h', 'proof test once a year'),
        ('PFDavg', '0.000002 × 8760 ÷ 2', '= 0.00876'), ('RRF', '1 ÷ 0.00876', '≈ 114')]
for i, (a, b, c) in enumerate(rows):
    y = 140 + i * 58
    rect(s, 60, y, 680, 50, L if i % 2 == 0 else '#ffffff', '#fecaca', 1.5, 6)
    s.t(80, y + 32, a, 18, A2, 'bold', 'start'); s.t(210, y + 32, b, 18, '#1a2b4a', 'normal', 'start'); s.t(500, y + 32, c, 18, A, 'bold', 'start')
# SIL band bar (log scale 1e-5 to 1e-1)
y0 = 430
bands = [('SIL 4', 1e-5, 1e-4), ('SIL 3', 1e-4, 1e-3), ('SIL 2', 1e-3, 1e-2), ('SIL 1', 1e-2, 1e-1)]
cols = ['#e5e7eb', '#e5e7eb', A, '#e5e7eb']
X = lambda v: 80 + (math.log10(v) + 5) * 160
for (n, lo, hi), c in zip(bands, cols):
    rect(s, X(lo), y0, 160, 44, c, '#9ca3af', 1.5)
    s.t(X(lo) + 80, y0 + 29, n, 18, '#ffffff' if c == A else '#1a2b4a', 'bold')
xv = X(0.00876)
s.ar(xv, y0 - 24, xv, y0 - 2, A2, 3); s.t(xv, y0 - 30, '0.00876', 17, A2, 'bold')
s.t(400, y0 + 76, 'PFDavg bands: SIL 2 is 0.001 to 0.01, so this function meets SIL 2', 17, GREY)
s.t(400, y0 + 102, 'Shorter proof test interval TI gives a lower PFDavg', 17, GREY)
fig(slug, 'emergency-shutdown-system-pfdavg-sil-infographic',
    'emergency shutdown system PFDavg formula example 0.00876 with RRF 114 in the SIL 2 band',
    'Diagram by Instrumentation Blog of the PFDavg formula with the article example: 0.000002 per hour and 8760 h give 0.00876, RRF about 114, SIL 2.',
    'PFDavg Formula', s.svg())

# ================= 3. DP level transmitter range =================
slug = 'how-to-calculate-the-range-for-differential-pressure-level-transmitters'
A, A2, L = '#4f46e5', '#312e81', '#eef2ff'

s = S(580, 'Wet leg DP level transmitter on a tank with HP tapping 200 mm above the transmitter and LP wet leg 1000 mm')
s.head('Wet Leg DP Level Transmitter Setup', A2)
tx, ty = 330, 500   # transmitter reference level y
sc = 0.38           # px per mm
yhp = ty - 200 * sc; ytop = yhp - 700 * sc; ylp = ty - 1000 * sc
rect(s, 130, ylp - 30, 160, (yhp - ylp) + 50, '#ffffff', '#1a2b4a', 3, 6)
s.raw(f'<rect x="133" y="{ytop}" width="154" height="{yhp - ytop + 17}" fill="#c7d2fe"/>')
s.t(210, (ytop + yhp) / 2, 'Process', 18, A2, 'bold'); s.t(210, (ytop + yhp) / 2 + 24, 'ρ₁ = 0.96', 17, A2)
# HP and LP taps with seals and capillaries
s.ln(290, yhp, 350, yhp, A2, 3); rect(s, 290, yhp - 12, 10, 24, A, A2, 1.5)
s.ln(290, ylp, 410, ylp, A2, 3); rect(s, 290, ylp - 12, 10, 24, A, A2, 1.5)
s.pl([(350, yhp), (350, ty - 30)], A, 3, False)
s.pl([(410, ylp), (410, ty - 30)], A, 3, False)
rect(s, 320, ty - 30, 120, 60, L, A2, 2.5, 8); s.t(380, ty + 6, 'DPT', 18, A2, 'bold')
s.t(350, ty - 40, 'HP', 17, A2, 'bold', 'end'); s.t(416, ty - 40, 'LP', 17, A2, 'bold', 'start')
# dimensions
def dim(s, x, y1, y2, label, sub):
    s.ln(x, y1, x, y2, GREY, 1.5); s.ln(x - 8, y1, x + 8, y1, GREY, 1.5); s.ln(x - 8, y2, x + 8, y2, GREY, 1.5)
    s.t(x + 14, (y1 + y2) / 2, label, 17, '#1a2b4a', 'bold', 'start'); s.t(x + 14, (y1 + y2) / 2 + 22, sub, 17, GREY, 'normal', 'start')
s.ln(440, ty, 680, ty, GREY, 1.5, '4 4')
dim(s, 100, ytop, yhp, '', '')
s.t(92, (ytop + yhp) / 2, 'L', 18, '#1a2b4a', 'bold', 'end'); s.t(92, (ytop + yhp) / 2 + 22, '700 mm', 17, GREY, 'normal', 'end')
s.ln(133, ytop, 287, ytop, A, 2, '6 4'); s.t(210, ytop - 8, 'max level', 17, A2, 'normal')
dim(s, 470, yhp, ty, 'h = 200 mm', 'HP tap above DPT')
dim(s, 650, ylp, ty, 'H = 1000 mm', 'LP wet leg')
s.t(664, (ylp + ty) / 2 + 44, 'ρ₂ = 0.96', 17, GREY, 'normal', 'start')
s.t(40, 556, 'Capillaries filled with fill fluid of known density', 17, GREY, 'normal', 'start')
fig(slug, 'dp-level-transmitter-range-wet-leg-diagram',
    'DP level transmitter range wet leg setup with 700 mm tank and 1000 mm leg',
    'Diagram by Instrumentation Blog of the wet leg example: tank 700 mm, HP tapping 200 mm above the DPT and a 1000 mm wet leg on the LP side.',
    'Components of a Differential Pressure Level Measurement System', s.svg())

s = S(560, 'Flowchart of calculating DP level transmitter range at 0 and 100 percent level for a wet leg')
s.head('DP Level Transmitter Range in 3 Steps', A2)
s.box(60, 64, 320, 150, ['0% level (4 mA)', 'HP = 0.96 × 200 = 192', 'LP = 0.96 × 1000 = 960', 'ΔP = 192 − 960', '= −768 mmH₂O'], L, A, size=17)
s.box(420, 64, 320, 150, ['100% level (20 mA)', 'HP = 0.96 × (700 + 200)', '= 864', 'LP = 0.96 × 1000 = 960', 'ΔP = 864 − 960 = −96'], L, A, size=17)
s.box(60, 254, 680, 60, ['ΔP = HP − LP, both in mmH₂O'], '#ffffff', A, size=18)
s.ar(220, 214, 220, 252); s.ar(580, 214, 580, 252)
s.ar(400, 314, 400, 346)
s.box(160, 348, 480, 70, ['Calibrated range', '−768 to −96 mmH₂O'], A, A2, '#ffffff', size=20)
s.t(400, 460, 'Span = −96 − (−768) = 672 mmH₂O', 18, A2, 'bold')
s.t(400, 492, 'Equal to ρ₁ × L = 0.96 × 700', 17, GREY)
s.t(400, 520, 'Negative values because the wet leg pushes on LP', 17, GREY)
fig(slug, 'dp-level-transmitter-range-calculation-flowchart',
    'DP level transmitter range calculation steps giving minus 768 to minus 96 mmH2O',
    'Diagram by Instrumentation Blog of the range calculation: ΔP at 0 percent and 100 percent level, giving minus 768 to minus 96 mmH2O for the wet leg example.',
    'Step-by-Step Calculations', s.svg())

s = S(520, 'Graph of DP level transmitter output from 4 to 20 mA against differential pressure from minus 768 to minus 96 mmH2O')
s.head('Range Mapped to 4 to 20 mA', A2)
x0, x1, y0, y1 = 140, 700, 430, 110
s.ln(x0, y0, x1 + 40, y0, '#1a2b4a', 2); s.ln(x0, y0, x0, y1 - 20, '#1a2b4a', 2)
s.ln(x0, y0 - 50, x1, y1 + 20, A, 4)
dot(s, x0, y0 - 50, A2, 7); dot(s, x1, y1 + 20, A2, 7)
s.t(x0 + 40, y0 - 18, '−768 mmH₂O, 4 mA, 0%', 17, A2, 'bold', 'start')
s.t(x0 - 10, y0 - 44, '4', 17, GREY, 'normal', 'end'); s.t(x0 - 10, y1 + 26, '20', 17, GREY, 'normal', 'end')
s.t(x1 - 14, y1 + 8, '−96 mmH₂O, 20 mA, 100%', 17, A2, 'bold', 'end')
xm, ym = (x0 + x1) / 2, (y0 - 50 + y1 + 20) / 2
dot(s, xm, ym, A, 6); s.t(xm + 14, ym + 24, '−432 mmH₂O, 12 mA, 50%', 17, GREY, 'normal', 'start')
s.t(x1 + 40, y0 - 10, 'ΔP', 18, A2, 'bold', 'end')
s.t(x0 - 10, y1 - 26, 'mA', 18, A2, 'bold', 'end')
s.t(400, 470, 'Level % = (ΔP + 768) ÷ 672 × 100', 18, A2, 'bold')
s.t(400, 500, 'Example at 50%: ΔP = −768 + 336 = −432 mmH₂O', 17, GREY)
fig(slug, 'dp-level-transmitter-range-4-20ma-graph-infographic',
    'graph of DP level transmitter output 4 to 20 mA versus wet leg differential pressure',
    'Diagram by Instrumentation Blog mapping the wet leg range to the 4 to 20 mA signal: minus 768 mmH2O at 4 mA and minus 96 mmH2O at 20 mA.',
    'DP Level Transmitter Range Calculation: Wet-Leg Measurement', s.svg())

# ================= 4. Instrument junction box =================
slug = 'instrument-junction-box-design'
A, A2, L = '#0369a1', '#0c4a6e', '#f0f9ff'

s = S(580, 'Instrument junction box wiring with field transmitters, bottom entry glands, terminal strip, shield bar and multicore')
s.head('Instrument Junction Box Wiring', A2)
rect(s, 200, 60, 330, 320, '#ffffff', A2, 3, 8)
s.t(365, 92, 'Field JB, Ex e, IP56', 18, A2, 'bold')
tags = ['PT', 'TT', 'FT', 'Spare']
for i, tg in enumerate(tags):
    y = 112 + i * 50
    sp = tg == 'Spare'
    s.t(222, y + 22, tg, 17, GREY if sp else A2, 'bold', 'start')
    for j, sym in enumerate(['+', '−', 'S']):
        x = 300 + j * 50
        rect(s, x, y, 38, 32, '#e5e7eb' if sp else L, GREY if sp else A, 2, 3)
        s.t(x + 19, y + 22, sym, 17, GREY if sp else A2, 'bold')
    s.ln(450, y + 16, 500, y + 16, GREY if sp else A2, 2, '4 3' if sp else None)
s.ln(500, 128, 500, 380, A, 4)
rect(s, 222, 318, 250, 14, GREEN, GREEN, 1, 3)
s.t(347, 360, 'Isolated shield bar', 17, GREEN, 'bold')
# glands
for gx in (260, 330, 400, 500):
    s.raw(f'<polygon points="{gx-12},380 {gx+12},380 {gx+8},400 {gx-8},400" fill="#9ca3af" stroke="#1a2b4a" stroke-width="1.5"/>')
s.t(190, 396, 'Bottom glands', 17, GREY, 'normal', 'end')
for (ix, gx, yy, tg) in ((140, 260, 430, 'PT'), (290, 330, 440, 'TT'), (420, 400, 430, 'FT')):
    s.pl([(ix, 472), (ix, yy), (gx, yy), (gx, 400)], A2, 2.5, False)
    inst(s, ix, 500, tg, A2, 28)
s.pl([(500, 400), (500, 450), (598, 450)], A, 5, False)
s.box(600, 410, 170, 80, ['Marshalling', 'cabinet'], L, A, size=17)
s.ar(685, 410, 685, 322)
s.box(600, 240, 170, 80, ['DCS or PLC', 'input cards'], A, A2, '#ffffff', size=17)
s.t(560, 560, 'Multicore cable to the control room', 17, A, 'bold')
fig(slug, 'instrument-junction-box-wiring-diagram',
    'instrument junction box wiring diagram with bottom glands, terminal strip, shield bar and multicore',
    'Diagram by Instrumentation Blog of a field instrument junction box: transmitter cables enter bottom glands, land on plus, minus and shield terminals and leave on one multicore.',
    'What Is an Instrument Junction Box?', s.svg())

s = S(560, 'Flowchart of instrument junction box installation and testing from mounting to loop check')
s.head('JB Installation and Testing Steps', A2)
steps = [['1 Mount the box', 'rigid stand, away from heat'], ['2 Route the cables', 'on trays sized for fill'],
         ['3 Fit bottom glands', 'certified, plug unused holes'], ['4 Terminate cores', 'ferrules match JB schedule'],
         ['5 Test every pair', 'continuity and IR test'], ['6 Loop check', 'field device to DCS screen']]
for i, st in enumerate(steps):
    col, row = i % 2, i // 2
    x = 60 + col * 370; y = 66 + row * 150
    s.box(x, y, 310, 84, st, L if (i // 2) % 2 == 0 else '#ffffff', A, size=17)
s.ar(370, 108, 428, 108); s.pl([(585, 150), (585, 182), (215, 182), (215, 214)], A2)
s.ar(370, 258, 428, 258); s.pl([(585, 300), (585, 332), (215, 332), (215, 364)], A2)
s.ar(370, 408, 428, 408)
s.box(60, 478, 680, 56, ['Spare cores on spare terminals, labelled, never loose'], '#fef9c3', '#a16207', size=17)
fig(slug, 'instrument-junction-box-installation-testing-flowchart',
    'instrument junction box installation and testing flowchart from mounting to loop check',
    'Diagram by Instrumentation Blog of six installation steps for a junction box: mounting, cable routing, bottom glands, termination, pair testing and loop check.',
    'Instrument Junction Box Installation and Testing', s.svg())

s = S(480, 'Instrument junction box terminal sizing formulas with two worked examples for spare terminals and multicore pairs')
s.head('Junction Box Terminal Sizing', A2)
s.box(60, 58, 680, 96, ['Used = Instruments × Terminals per loop', 'Spare = Used × Spare % ÷ 100',
                        'Pairs ≥ Instruments × (1 + Spare % ÷ 100)'], A, A2, '#ffffff', size=17, bold_first=False)
s.box(60, 180, 320, 230, ['Example 1', '20 transmitters × 3', 'Used = 60', 'Spare 20% = 12', 'Total = 72 terminals', 'Pairs ≥ 24'], L, A, size=18)
s.box(420, 180, 320, 230, ['Example 2', '14 × 3 + 6 RTDs × 4', 'Used = 66', 'Spare 15% = 9.9, so 10', 'Total = 76 terminals', '20 × 1.15 = 23 pairs', 'Choose 24 pair cable'], '#ffffff', A, size=18)
s.t(400, 450, 'Typical spare: 10 to 20 percent terminals and pairs', 17, GREY)
fig(slug, 'instrument-junction-box-terminal-sizing-infographic',
    'junction box terminal sizing card with spare percentage and multicore pair examples',
    'Diagram by Instrumentation Blog of terminal sizing rules with both article examples: 72 terminals and 24 pairs, then 76 terminals on a 24 pair cable.',
    'Terminal Sizing and Spare Philosophy', s.svg())

# ================= 5. MEMS gyroscope =================
slug = 'mems-gyroscope-working-principle'
A, A2, L = '#b45309', '#78350f', '#fffbeb'

def spring(s, x1, y1, x2, y2, c):
    n = 6; pts = []
    for i in range(n + 1):
        t = i / n; x = x1 + (x2 - x1) * t; y = y1 + (y2 - y1) * t
        off = 0 if i in (0, n) else (8 if i % 2 else -8)
        dx, dy = (y2 - y1), -(x2 - x1); d = math.hypot(dx, dy)
        pts.append((round(x + off * dx / d, 1), round(y + off * dy / d, 1)))
    s.pl(pts, c, 2, False)

s = S(540, 'MEMS gyroscope structure with proof mass, comb drives, springs and sense electrodes on drive and sense axes')
s.head('Inside a MEMS Gyroscope', A2)
rect(s, 40, 64, 540, 420, '#ffffff', '#9ca3af', 2, 8)
rect(s, 210, 200, 200, 140, L, A2, 2.5, 6)
s.t(290, 236, 'Proof mass m', 18, A2, 'bold')
for (ax, ay, mx, my) in ((110, 150, 210, 200), (510, 150, 410, 200), (110, 390, 210, 340), (510, 390, 410, 340)):
    rect(s, ax - 10, ay - 10, 20, 20, '#9ca3af', '#1a2b4a', 1.5)
    spring(s, ax, ay, mx, my, GREY)
for side in (0, 1):
    xs = 130 if side == 0 else 410
    for k in range(4):
        rect(s, xs, 230 + k * 22, 80, 8, A if k % 2 == 0 else '#9ca3af', '#1a2b4a', 1, 1)
s.t(170, 432, 'Comb drive', 17, A2, 'bold'); s.t(450, 432, 'Comb drive', 17, A2, 'bold')
rect(s, 230, 166, 160, 14, BLUE, BLUE, 1, 2); rect(s, 230, 360, 160, 14, BLUE, BLUE, 1, 2)
s.t(310, 154, 'Sense electrode C1', 17, BLUE, 'bold'); s.t(310, 400, 'Sense electrode C2', 17, BLUE, 'bold')
s.ar(310, 300, 380, 300, A, 3); s.ar(310, 300, 240, 300, A, 3); s.t(310, 326, 'drive v', 17, A, 'bold')
s.ar(392, 286, 392, 212, RED, 3); s.t(382, 270, 'F', 18, RED, 'bold', 'end')
circ(s, 500, 106, 16, '#ffffff', A2, 2); dot(s, 500, 106, A2, 4); s.t(526, 112, 'ω', 20, A2, 'bold', 'start')
s.t(310, 468, 'Rotation about z pushes the mass along y', 17, GREY)
s.box(600, 70, 180, 100, ['Drive mode', 'comb drive', '10 to 40 kHz'], L, A, size=17)
s.box(600, 190, 180, 100, ['Sense mode', 'Coriolis force', 'shifts C1, C2'], '#eff6ff', BLUE, size=17)
s.box(600, 310, 180, 100, ['Rotation ω', 'at right angles', 'to both'], '#ffffff', A2, size=17)
s.box(600, 430, 180, 54, ['F = 2 × m × v × ω'], A, A2, '#ffffff', size=17)
fig(slug, 'mems-gyroscope-structure-drive-sense-diagram',
    'MEMS gyroscope structure with proof mass, comb drives, springs and sense electrodes',
    'Diagram by Instrumentation Blog of a MEMS gyroscope: comb drives vibrate the proof mass, and rotation creates a Coriolis force sensed by capacitive electrodes.',
    'Drive Mode and Sense Mode: Inside the MEMS Gyroscope Structure', s.svg())

s = S(560, 'Flowchart of the MEMS gyroscope signal chain from drive oscillation to angular rate output')
s.head('How a MEMS Gyroscope Measures Rotation', A2)
steps = [['1 Drive the mass', 'resonance, PLL locks frequency'], ['2 Chip rotates', 'at angular rate ω'],
         ['3 Coriolis force', 'F = 2 × m × v × ω'], ['4 Mass deflects', 'x = F ÷ k on sense axis'],
         ['5 Capacitance changes', 'charge amplifier reads ΔC'], ['6 Demodulate', 'at drive frequency, deg/s out']]
for i, st in enumerate(steps):
    col, row = i % 2, i // 2
    x = 60 + col * 370; y = 66 + row * 150
    s.box(x, y, 310, 84, st, A if i == 5 else L, A2 if i == 5 else A, '#ffffff' if i == 5 else '#1a2b4a', size=17)
s.ar(370, 108, 428, 108); s.pl([(585, 150), (585, 182), (215, 182), (215, 214)], A2)
s.ar(370, 258, 428, 258); s.pl([(585, 300), (585, 332), (215, 332), (215, 364)], A2)
s.ar(370, 408, 428, 408)
s.box(60, 478, 680, 56, ['Deflection is proportional to angular rate ω'], '#ffffff', A2, size=18)
fig(slug, 'mems-gyroscope-signal-chain-flowchart',
    'MEMS gyroscope working principle flowchart from drive mode to Coriolis deflection and output',
    'Diagram by Instrumentation Blog of the MEMS gyroscope signal chain: drive oscillation, Coriolis force, sense deflection, capacitive pickup and demodulation.',
    'MEMS Gyroscope Working Principle: The Coriolis Effect Explained', s.svg())

s = S(560, 'MEMS gyroscope worked example: Coriolis force 3.49 pN and sense displacement 0.7 pm at 100 deg/s')
s.head('MEMS Gyroscope Key Numbers at 100 deg/s', A2)
rows = [('Proof mass m', '1 µg = 0.000000001 kg'), ('Drive velocity v', '1 mm/s = 0.001 m/s'),
        ('Angular rate ω', '100 deg/s = 1.745 rad/s'), ('Sense spring k', '5 N/m')]
for i, (a, b) in enumerate(rows):
    y = 62 + i * 48
    rect(s, 60, y, 680, 42, L if i % 2 == 0 else '#ffffff', '#fde68a', 1.5, 6)
    s.t(80, y + 28, a, 18, A2, 'bold', 'start'); s.t(720, y + 28, b, 18, '#1a2b4a', 'normal', 'end')
s.box(60, 268, 320, 120, ['Coriolis force', 'F = 2 × m × v × ω', '= 3.49 pN'], A, A2, '#ffffff', size=18)
s.box(420, 268, 320, 120, ['Sense displacement', 'x = F ÷ k', '= 0.698 pm'], A, A2, '#ffffff', size=18)
s.box(60, 408, 680, 60, ['0.7 pm is smaller than a hydrogen atom radius of 53 pm'], '#ffffff', A2, size=17)
s.box(60, 484, 680, 56, ['Noise: 0.01 deg/s/√Hz × √100 Hz = 0.1 deg/s RMS'], '#eff6ff', BLUE, size=17)
fig(slug, 'mems-gyroscope-coriolis-force-example-infographic',
    'MEMS gyroscope Coriolis force example giving 3.49 pN and 0.7 pm sense displacement',
    'Diagram by Instrumentation Blog of the MEMS gyroscope example: 1 µg mass at 1 mm/s and 100 deg/s gives 3.49 pN and a 0.698 pm deflection.',
    'Key MEMS Gyroscope Performance Parameters', s.svg())

# ================= 6. PLC math instructions =================
slug = 'plc-math-instructions'
A, A2, L = '#15803d', '#14532d', '#f0fdf4'

def contact(s, x, y, c, label):
    s.ln(x - 10, y - 18, x - 10, y + 18, c, 3); s.ln(x + 10, y - 18, x + 10, y + 18, c, 3)
    s.t(x, y - 28, label, 17, c, 'bold')

s = S(540, 'PLC math instruction ladder rungs: ADD block on a batch contact and DIV block guarded by a NEQ compare')
s.head('PLC Math Instructions on Ladder Rungs', A2)
s.ln(40, 60, 40, 500, A2, 4); s.ln(760, 60, 760, 500, A2, 4)
y1, y2 = 160, 390
s.ln(40, y1, 130, y1, A2, 2.5); contact(s, 140, y1, A2, 'BatchDone'); s.ln(150, y1, 330, y1, A2, 2.5)
s.box(330, 90, 330, 140, ['ADD', 'Source A: BatchCount', 'Source B: RunningTotal', 'Dest: RunningTotal'], L, A, size=17)
s.ln(660, y1, 760, y1, A2, 2.5)
s.ln(40, y2, 80, y2, A2, 2.5)
s.box(80, y2 - 50, 200, 100, ['NEQ', 'SampleCnt', 'not equal 0'], '#fef9c3', '#a16207', size=17)
s.ln(280, y2, 330, y2, A2, 2.5)
s.box(330, 320, 330, 140, ['DIV', 'Source A: TempSum', 'Source B: SampleCnt', 'Dest: AvgTemp'], L, A, size=17)
s.ln(660, y2, 760, y2, A2, 2.5)
s.t(60, 84, 'Rung 1', 17, GREY, 'bold', 'start'); s.t(60, 314, 'Rung 2', 17, GREY, 'bold', 'start')
s.t(400, 520, 'The NEQ guard stops a divide by zero fault', 17, A2, 'bold')
fig(slug, 'plc-math-instruction-ladder-rungs-diagram',
    'PLC math instruction ladder rungs with ADD block and DIV block guarded by NEQ',
    'Diagram by Instrumentation Blog of two ladder rungs: ADD totals batch counts, and DIV averages temperature only when the sample count is not zero.',
    'The 4 PLC Math Instructions Explained with Ladder Rung Examples', s.svg())

s = S(580, 'Flowchart of the SUB, MUL and DIV PLC math chain scaling a raw ADC count of 2048 to 50.01 bar')
s.head('Scaling 4 to 20 mA with SUB, MUL and DIV', A2)
chain = [(['Read raw ADC count', 'RawADC = 2048 (about 12 mA)'], '#ffffff'), (['SUB: 2048 − 0', 'AdjustedCount = 2048'], L),
         (['MUL: 2048 × 100.0', 'ScaledValue = 204,800.0'], L), (['DIV: 204,800.0 ÷ 4095.0', 'PressureBar = 50.01 bar'], L)]
for i, (ln, f) in enumerate(chain):
    y = 62 + i * 100
    s.box(190, y, 420, 70, ln, f, A, size=17)
    if i < 3: s.ar(400, y + 70, 400, y + 98)
s.ar(400, 432, 400, 458)
s.box(190, 460, 420, 60, ['Check: mid scale near 50 bar, PASS'], A, A2, '#ffffff', size=18)
s.t(400, 556, 'Pressure = (RawADC − Offset) × Span ÷ ADC max, 0 to 100 bar', 17, GREY)
for i, tx in enumerate(['Step 1', 'Step 2', 'Step 3']):
    s.t(170, 62 + (i + 1) * 100 + 42, tx, 17, A2, 'bold', 'end')
fig(slug, 'plc-math-instruction-scaling-chain-flowchart',
    'PLC math instruction chain flowchart scaling ADC count 2048 to 50.01 bar',
    'Diagram by Instrumentation Blog of the SUB, MUL and DIV chain from the article: raw count 2048 times 100 divided by 4095 gives 50.01 bar.',
    'Worked Example: PLC Math Instruction Chain for Scaling a 4 to 20 mA Signal', s.svg())

s = S(560, 'PLC data types INT, UINT, DINT and REAL with ranges, an INT overflow example and integer division truncation')
s.head('PLC Math Data Types and Overflow', A2)
rows = [('INT', '16 bit signed', '−32,768 to 32,767'), ('UINT', '16 bit unsigned', '0 to 65,535'),
        ('DINT', '32 bit signed', '−2,147,483,648 to 2,147,483,647'), ('REAL', '32 bit float', '±3.4 × 10³⁸, 7 digits')]
s.raw(f'<rect x="60" y="60" width="680" height="40" fill="{A2}"/>')
for x, h in ((80, 'Type'), (200, 'Size'), (420, 'Range')): s.t(x, 87, h, 18, '#ffffff', 'bold', 'start')
for i, (a, b, c) in enumerate(rows):
    y = 100 + i * 46
    s.raw(f'<rect x="60" y="{y}" width="680" height="46" fill="{L if i % 2 == 0 else "#ffffff"}"/>')
    s.t(80, y + 30, a, 18, A2, 'bold', 'start'); s.t(200, y + 30, b, 17, '#1a2b4a', 'normal', 'start'); s.t(420, y + 30, c, 17, '#1a2b4a', 'normal', 'start')
s.box(60, 310, 320, 170, ['ADD overflow', '20,000 + 15,000', '= 35,000', 'too big for INT', 'use DINT'], '#fef2f2', RED, size=18)
s.box(420, 310, 320, 170, ['Integer DIV', '7 ÷ 2 = 3 in INT', '9 ÷ 4 = 2 in INT', 'truncates, no rounding', 'REAL gives 3.5'], '#fef9c3', '#a16207', size=18)
s.t(400, 520, 'MUL of two INT values needs a DINT or REAL destination', 17, A2, 'bold')
fig(slug, 'plc-math-instruction-data-types-overflow-infographic',
    'PLC math instruction data types INT, DINT and REAL ranges with overflow and division examples',
    'Diagram by Instrumentation Blog of PLC data type ranges, an INT overflow from 20,000 plus 15,000 and integer division where 7 divided by 2 gives 3.',
    'PLC Math Instruction Data Types and Overflow Rules', s.svg())

# ================= 7. Sequence of events recording =================
slug = 'sequence-of-events-recording-in-dcs'
A, A2, L = '#be185d', '#831843', '#fdf2f8'

def contact_sw(s, x, label, c):
    s.t(x, 104, label, 17, c, 'bold')
    s.ln(x, 112, x, 128, c, 2.5); s.ln(x, 128, x + 16, 150, c, 2.5); s.ln(x, 156, x, 200, c, 2.5); dot(s, x, 156, c, 4)

s = S(540, 'Sequence of events recording architecture with GPS master clock, time sync, SOE input cards and SOE server')
s.head('Sequence of Events Recording Architecture', A2)
s.box(30, 200, 140, 100, ['GPS clock', 'site master'], A, A2, '#ffffff', size=17)
s.pl([(100, 200), (100, 70), (620, 70), (620, 198)], A, 2.5, True, '7 4')
s.ar(170, 250, 198, 250, A, 2.5, '7 4')
s.t(110, 140, 'IRIG B', 17, A, 'bold', 'start'); s.t(110, 162, 'or PTP', 17, A, 'bold', 'start')
s.box(200, 200, 240, 100, ['Cabinet A', 'SOE input card', '1 ms timestamp'], L, A, size=17)
s.box(500, 200, 240, 100, ['Cabinet B', 'SOE input card', '1 ms timestamp'], L, A, size=17)
contact_sw(s, 290, 'Lube oil low', A2); contact_sw(s, 400, 'Trip relay', A2)
contact_sw(s, 560, 'Vibration', A2); contact_sw(s, 690, 'Breaker', A2)
s.ar(320, 300, 320, 398); s.ar(620, 300, 620, 398)
s.t(470, 360, 'event data', 17, GREY)
s.box(200, 400, 460, 70, ['SOE server', 'merge, sort, show ms offsets'], A, A2, '#ffffff', size=18)
s.t(400, 512, 'Timestamp applied at the input card, not the controller scan', 17, A2, 'bold')
fig(slug, 'sequence-of-events-recording-architecture-diagram',
    'sequence of events recording architecture with GPS clock, IRIG B or PTP and SOE input cards',
    'Diagram by Instrumentation Blog of an SOE system: a GPS master clock synchronises cabinets whose SOE cards timestamp trip contacts to 1 ms for the SOE server.',
    'Keeping Every Cabinet on the Same Clock', s.svg())

s = S(570, 'Flowchart of reviewing a sequence of events record after a plant trip to find the initiating cause')
s.head('Reviewing an SOE Record After a Trip', A2)
s.box(230, 58, 340, 64, ['Pull the sorted event list', 'earliest to latest, ms offsets'], L, A, size=17)
s.ar(400, 122, 400, 148)
s.box(230, 150, 340, 64, ['Start at the trip relay', 'the final operation'], L, A, size=17)
s.ar(400, 214, 400, 244)
s.dia(400, 300, 320, 110, ['Upstream signal', 'changed just before?'], '#ffffff', A2, size=17)
s.ar(560, 300, 598, 300); s.t(574, 290, 'Yes', 17, A2, 'bold')
s.box(600, 265, 180, 70, ['Step back to', 'that signal'], '#ffffff', A, size=17)
s.pl([(690, 265), (690, 230), (404, 230)], A2)
s.ar(400, 355, 400, 388); s.t(414, 378, 'No', 17, A2, 'bold', 'start')
s.box(230, 390, 340, 64, ['Initiating cause found', 'not a downstream symptom'], A, A2, '#ffffff', size=17)
s.ar(400, 454, 400, 482)
s.box(230, 484, 340, 60, ['Log the root cause', 'in the plant historian'], L, A, size=17)
fig(slug, 'sequence-of-events-recording-trip-review-flowchart',
    'flowchart for reviewing a sequence of events record after a trip to find the first event',
    'Diagram by Instrumentation Blog of the trip review method: sort the SOE list, start at the trip relay and step back until the initiating cause is found.',
    'Reviewing an Event Record After a Trip', s.svg())

s = S(540, 'Compressor trip example comparing a standard alarm log scan with a millisecond sequence of events record')
s.head('Compressor Trip: Alarm Log vs SOE', A2)
s.t(60, 80, 'Standard log, 100 ms to 1 s scan', 18, GREY, 'bold', 'start')
rect(s, 60, 92, 680, 90, '#f3f4f6', '#9ca3af', 2, 8)
for i, tx in enumerate(['High vibration', 'Trip relay', 'Low lube oil']):
    s.box(80 + i * 220, 112, 200, 50, [tx], '#ffffff', GREY, size=17)
s.t(400, 210, 'Same scan, same timestamp: order unknown', 17, GREY)
s.t(60, 262, 'SOE record, 1 ms resolution', 18, A2, 'bold', 'start')
y = 350
s.ln(100, y, 720, y, A2, 3)
pts = [(140, 't = 0 ms', 'Low lube oil', 'initiating event', RED), (320, 't = 4 ms', 'Trip relay', 'operates', A), (560, 'later', 'High vibration', 'consequence', GREY)]
for x, tm, a, b, c in pts:
    circ(s, x, y, 11, c, c, 1)
    s.t(x, y - 24, tm, 17, c, 'bold')
    s.t(x, y + 40, a, 18, c, 'bold'); s.t(x, y + 64, b, 17, GREY)
s.ar(170, y - 52, 290, y - 52, A2, 2); s.t(230, y - 62, '4 ms', 17, A2, 'bold')
s.box(140, 452, 520, 60, ['Whole cascade within 40 ms'], L, A, size=18)
fig(slug, 'sequence-of-events-recording-compressor-trip-infographic',
    'compressor trip timeline showing alarm log scan versus 1 ms sequence of events record',
    'Diagram by Instrumentation Blog of the article compressor trip: one log scan hides the order, while the SOE record shows low lube oil first and the trip 4 ms later.',
    'Where SOE Recording Gets Used', s.svg())

# ================= 8. Thermocouple types =================
slug = 'thermocouple-types-comparision'
A, A2, L = '#9333ea', '#581c87', '#faf5ff'

s = S(460, 'Thermocouple circuit with hot junction in the process, two dissimilar metal legs and cold junction compensation in the transmitter')
s.head('How a Thermocouple Measures Temperature', A2)
rect(s, 40, 150, 160, 160, '#fee2e2', RED, 2, 8)
s.t(110, 184, 'Process', 18, RED, 'bold')
dot(s, 170, 230, '#1a2b4a', 8)
s.t(110, 290, 'Hot junction', 17, '#1a2b4a', 'bold')
s.pl([(170, 230), (250, 190), (520, 190)], A, 4, False)
s.pl([(170, 230), (250, 270), (520, 270)], '#0369a1', 4, False)
s.t(385, 178, 'Metal A, positive leg', 17, A, 'bold')
s.t(385, 300, 'Metal B, negative leg', 17, '#0369a1', 'bold')
rect(s, 512, 182, 16, 16, '#ffffff', '#1a2b4a', 2); rect(s, 512, 262, 16, 16, '#ffffff', '#1a2b4a', 2)
s.box(528, 140, 232, 180, ['Transmitter', 'CJC sensor at', 'the terminals', 'mV to °C by', 'IEC 60584 table'], L, A2, size=17)
s.ar(644, 320, 644, 360, A2, 3); s.t(644, 384, '4 to 20 mA', 17, A2, 'bold')
s.t(520, 112, 'Cold junction', 17, '#1a2b4a', 'bold'); s.ar(520, 120, 520, 178, '#1a2b4a', 2)
s.t(400, 432, 'Seebeck effect: mV set by the metal pair and the hot to cold difference', 17, GREY)
fig(slug, 'thermocouple-types-working-circuit-diagram',
    'thermocouple circuit diagram with hot junction, two metal legs and cold junction compensation',
    'Diagram by Instrumentation Blog of a thermocouple: the hot junction in the process, two alloy legs and the cold junction compensated in the transmitter.',
    'How Thermocouples Work: A Quick Recap', s.svg())

s = S(600, 'Flowchart for choosing thermocouple types T, S, R, B, J, N, E or K by temperature and atmosphere')
s.head('Choosing a Thermocouple Type', A2)
qs = [(['Below 0 °C?'], ['Type T', 'cryogenic, food']), (['Above 1,260 °C?'], ['S or R, B to 1,820 °C', 'ceramic tube']),
      (['Reducing', 'atmosphere?'], ['Type J', 'up to 760 °C']), (['Drift above', '800 °C with K?'], ['Type N', 'stable at high T']),
      (['Noise, need', 'high mV?'], ['Type E', 'about 68 µV/°C'])]
for i, (q, r) in enumerate(qs):
    cy = 100 + i * 92
    s.dia(250, cy, 290, 80, q, L, A2, size=17)
    s.ar(395, cy, 468, cy, A2); s.t(430, cy - 8, 'Yes', 17, A2, 'bold')
    s.box(470, cy - 34, 290, 68, r, '#ffffff', A, size=17)
    s.ar(250, cy + 40, 250, cy + 50); s.t(262, cy + 50, 'No', 17, GREY, 'bold', 'start')
s.box(100, 522, 300, 60, ['Type K', 'default general purpose'], A, A2, '#ffffff', size=17)
fig(slug, 'thermocouple-types-selection-flowchart',
    'thermocouple types selection flowchart by temperature range, atmosphere and signal level',
    'Diagram by Instrumentation Blog of a thermocouple selection path: T below 0 °C, noble S, R or B above 1,260 °C, J, N or E for special cases and K by default.',
    'How to Choose the Right Thermocouple Type', s.svg())

s = S(520, 'Temperature range chart for thermocouple types K, J, T, E, N, S, R and B')
s.head('Thermocouple Types: Temperature Ranges', A2)
rng = [('K', -270, 1260, 'base'), ('J', -210, 760, 'base'), ('T', -270, 370, 'base'), ('E', -270, 870, 'base'),
       ('N', -270, 1260, 'base'), ('S', -50, 1600, 'noble'), ('R', -50, 1600, 'noble'), ('B', 0, 1820, 'noble')]
X = lambda v: 120 + (v + 300) * 640 / 2200
for i, (n, lo, hi, kind) in enumerate(rng):
    y = 62 + i * 44
    c = A if kind == 'base' else '#b45309'
    s.t(90, y + 25, n, 20, c, 'bold', 'end')
    rect(s, X(lo), y + 4, X(hi) - X(lo), 30, c, c, 1, 4)
    lt = f'−{abs(lo)}' if lo < 0 else str(lo)
    s.t((X(lo) + X(hi)) / 2, y + 25, f'{lt} to {hi:,} °C', 17, '#ffffff', 'bold')
for v in (0, 500, 1000, 1500):
    s.ln(X(v), 412, X(v), 420, GREY, 2); s.t(X(v), 440, f'{v:,} °C', 17, GREY)
s.ln(X(-300), 412, X(1900), 412, GREY, 2)
rect(s, 140, 466, 24, 20, A, A, 1, 3); s.t(172, 482, 'Base metal', 17, A2, 'bold', 'start')
rect(s, 420, 466, 24, 20, '#b45309', '#b45309', 1, 3); s.t(452, 482, 'Noble metal', 17, '#b45309', 'bold', 'start')
fig(slug, 'thermocouple-types-temperature-range-chart',
    'thermocouple types temperature range chart for K, J, T, E, N, S, R and B',
    'Diagram by Instrumentation Blog comparing the temperature ranges of all eight thermocouple types, from Type T at minus 270 °C to Type B at 1,820 °C.',
    'Thermocouple Temperature Ranges at a Glance', s.svg())

# ================= 9. Resistor types =================
slug = 'resistor-types-fixed-variable-special-purpose'
A, A2, L = '#1d4ed8', '#1e3a8a', '#eff6ff'

def gnd(s, x, y, c):
    s.ln(x - 14, y, x + 14, y, c, 2.5); s.ln(x - 9, y + 6, x + 9, y + 6, c, 2.5); s.ln(x - 4, y + 12, x + 4, y + 12, c, 2.5)

s = S(460, 'Potentiometer wired as a voltage divider and rheostat wired as a variable series resistance')
s.head('Potentiometer vs Rheostat Wiring', A2)
rect(s, 30, 60, 360, 360, '#ffffff', '#cbd5e1', 1.5, 10); rect(s, 410, 60, 360, 360, '#ffffff', '#cbd5e1', 1.5, 10)
s.t(210, 92, 'Potentiometer: 3 terminals', 18, A2, 'bold')
rect(s, 90, 190, 240, 30, L, A2, 2.5, 4)
s.pl([(90, 205), (60, 205), (60, 140)], A2, 2.5, False); s.t(60, 130, 'V in', 17, A2, 'bold')
s.pl([(330, 205), (360, 205), (360, 280)], A2, 2.5, False); gnd(s, 360, 280, A2)
s.ar(230, 140, 230, 186, RED, 3); s.pl([(230, 140), (300, 140)], RED, 2.5, False); s.t(306, 146, 'V out', 17, RED, 'bold', 'start')
s.t(220, 172, 'wiper', 17, RED, 'normal', 'end')
s.t(210, 350, 'Voltage divider', 18, A2, 'bold')
s.t(210, 376, 'V out follows wiper position', 17, GREY)
s.t(590, 92, 'Rheostat: 2 terminals', 18, A2, 'bold')
rect(s, 470, 170, 220, 30, L, A2, 2.5, 4)
s.pl([(470, 185), (440, 185), (440, 305), (500, 305)], A2, 2.5, False)
s.box(500, 280, 120, 50, ['Supply'], '#ffffff', A2, size=17)
s.ar(640, 130, 640, 166, RED, 3); s.pl([(640, 130), (740, 130), (740, 240)], RED, 2.5, False)
s.box(705, 240, 70, 50, ['Load'], '#fef9c3', '#a16207', size=17)
s.pl([(740, 290), (740, 305), (620, 305)], A2, 2.5, False)
s.ln(690, 185, 702, 185, GREY, 2); circ(s, 706, 185, 4, '#ffffff', GREY, 2)
s.t(590, 350, 'Variable series resistance', 18, A2, 'bold')
s.t(590, 376, 'one end and wiper limit current', 17, GREY)
fig(slug, 'resistor-types-potentiometer-rheostat-wiring-diagram',
    'resistor types diagram of potentiometer voltage divider and rheostat series wiring',
    'Diagram by Instrumentation Blog comparing a potentiometer using all three terminals as a voltage divider with a rheostat using one end and the wiper.',
    'Variable Resistors: Potentiometers, Rheostats and Trimmers', s.svg())

s = S(480, 'Resistor selection flowchart from the job the resistor must do to the suitable resistor type')
s.head('Choosing the Right Resistor Type', A2)
opts = [(['Precision divider', 'metal film, thin film', '±0.1 to 1%'], L), (['General pull up', 'carbon or thick film', '±1 to 5%'], '#ffffff'),
        (['High power', 'wirewound, 5 W to kW', 'not for high frequency'], L), (['Measure current', 'shunt, milliohm', '5 to 20 ppm/°C'], '#ffffff'),
        (['Sense temperature', 'NTC thermistor', '4 to 5% per °C'], L), (['Surge protection', 'varistor (MOV)', 'clamps over voltage'], '#ffffff')]
for i, (ln, f) in enumerate(opts):
    col, row = i % 3, i // 3
    x = 40 + col * 250; y = 60 if row == 0 else 352
    s.box(x, y, 220, 110, ln, f, A, size=17)
s.box(250, 232, 300, 60, ['What must the resistor do?'], A, A2, '#ffffff', size=18)
s.ln(400, 232, 400, 202, A2, 2.5); s.ln(150, 202, 650, 202, A2, 2.5)
s.ln(400, 292, 400, 322, A2, 2.5); s.ln(150, 322, 650, 322, A2, 2.5)
for x in (150, 400, 650):
    s.ar(x, 202, x, 172); s.ar(x, 322, x, 350)
fig(slug, 'resistor-types-selection-flowchart',
    'resistor types selection flowchart for precision, general, power, current, temperature and surge uses',
    'Diagram by Instrumentation Blog of choosing a resistor by job: metal film for precision, wirewound for power, shunt for current, NTC for temperature and MOV for surges.',
    'Choosing the Right Resistor: Comparison Table', s.svg())

s = S(540, 'Resistor formula card for series, parallel and voltage divider with a 10 kilohm example')
s.head('Resistor Formulas with One Example', A2)
s.box(60, 60, 680, 50, ['Example: R1 = R2 = 10 kΩ, V in = 10 V'], A, A2, '#ffffff', size=18)
cards = [(['Series', 'R = R1 + R2', '= 20 kΩ', 'same current'], L), (['Parallel', 'R = R1 × R2 ÷ (R1 + R2)', '= 5 kΩ', 'below the smallest'], '#ffffff'),
         (['Divider', 'V out = V in × R2', '÷ (R1 + R2) = 5 V', 'load ≥ 10 × R2'], L)]
for i, (ln, f) in enumerate(cards):
    s.box(40 + i * 245, 140, 230, 190, ln, f, A, size=17)
s.box(60, 360, 680, 70, ['Ohm law: V = I × R', '10 V across 10 kΩ gives 1 mA'], '#ffffff', A2, size=18)
s.t(400, 470, 'A buffer op amp keeps a precision divider from loading', 17, GREY)
s.t(400, 500, 'Tolerance: ±0.01% precision film to ±20% carbon composition', 17, GREY)
fig(slug, 'resistor-types-formulas-series-parallel-divider-infographic',
    'resistor formulas card for series, parallel and voltage divider with 10 kilohm example',
    'Diagram by Instrumentation Blog of series, parallel and voltage divider formulas, worked with two 10 kΩ resistors on 10 V: 20 kΩ, 5 kΩ and 5 V.',
    'Resistor Formulas: Series, Parallel and Divider', s.svg())

if __name__ == '__main__': main()
