import sys; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
import math
GREY = '#4b5563'
INK = '#1a2b4a'

# ================= 1. Conditioning orifice plate =================
slug = 'conditioning-orifice-plate-and-standard-orifice-plate'
A, A2, L = '#0f766e', '#134e4a', '#f0fdfa'

s = S(500, 'Standard orifice plate with one bore compared with a conditioning orifice plate with four bores')
s.head('Standard Plate vs Conditioning Orifice Plate', A2)
for cx, title, cop in [(210, 'Standard orifice plate', False), (590, 'Conditioning orifice plate', True)]:
    s.t(cx, 80, title, 20, A2, 'bold')
    s.raw(f'<circle cx="{cx}" cy="230" r="125" fill="#e5e7eb" stroke="{INK}" stroke-width="2.5"/>')
    s.raw(f'<circle cx="{cx}" cy="230" r="92" fill="#f8fafc" stroke="#9ca3af" stroke-width="1.5" stroke-dasharray="6 5"/>')
    s.raw(f'<rect x="{cx-14}" y="90" width="28" height="22" fill="#e5e7eb" stroke="{INK}" stroke-width="2"/>')
    if not cop:
        s.raw(f'<circle cx="{cx}" cy="230" r="46" fill="#ffffff" stroke="{A}" stroke-width="3"/>')
    else:
        for dx, dy in [(-40, -40), (40, -40), (-40, 40), (40, 40)]:
            s.raw(f'<circle cx="{cx+dx}" cy="{230+dy}" r="23" fill="#ffffff" stroke="{A}" stroke-width="3"/>')
s.t(210, 395, 'Single sharp edged concentric bore', 18, INK, 'bold')
s.t(210, 422, 'Beta ratio 0.1 to 0.75', 18, GREY)
s.t(210, 449, 'Needs long straight pipe runs', 18, GREY)
s.t(590, 395, 'Four symmetric bores', 18, INK, 'bold')
s.t(590, 422, 'Beta ratio about 0.4 or 0.65', 18, GREY)
s.t(590, 449, 'Restricts and conditions the flow', 18, GREY)
s.t(400, 486, 'Dashed circle shows the pipe inside diameter; tab carries the plate data', 17, GREY)
fig(slug, 'conditioning-orifice-plate-vs-standard-bore-diagram',
    'conditioning orifice plate with four bores compared with a standard single bore orifice plate',
    'Diagram by Instrumentation Blog comparing a standard orifice plate with one concentric bore and a conditioning orifice plate with four symmetric bores and their beta ratios.',
    'Understanding the Basic Design Difference', s.svg())

s = S(560, 'Straight pipe run needed upstream and downstream for each orifice plate type')
s.head('Straight Pipe Length Needed', A2)
# scale: 1D = 10 px, plate at x=560
PX = 560
def run(y, up_min, up_max, down, label, col):
    s.t(40, y - 30, label, 20, A2, 'bold', 'start')
    s.raw(f'<rect x="40" y="{y}" width="720" height="34" fill="#f3f4f6" stroke="{INK}" stroke-width="2"/>')
    if up_max > up_min:
        s.raw(f'<rect x="{PX-up_max*10}" y="{y+2}" width="{(up_max-up_min)*10}" height="30" fill="{col}" opacity="0.3"/>')
    s.raw(f'<rect x="{PX-up_min*10}" y="{y+2}" width="{up_min*10}" height="30" fill="{col}" opacity="0.75"/>')
    s.raw(f'<rect x="{PX+6}" y="{y+2}" width="{down*10}" height="30" fill="{col}" opacity="0.75"/>')
    s.raw(f'<rect x="{PX}" y="{y-12}" width="6" height="58" fill="{INK}"/>')
run(110, 10, 50, 5, 'Standard orifice plate', '#b45309')
s.t(PX - 300, 172, '10D to 50D upstream', 18, '#b45309', 'bold')
s.t(PX + 35, 172, '5D', 18, '#b45309', 'bold', 'start')
run(250, 2, 2, 2, 'Conditioning orifice plate', A)
s.t(PX - 20, 312, '2D upstream', 18, A, 'bold', 'end')
s.t(PX + 35, 312, '2D downstream', 18, A, 'bold', 'start')
s.ar(40, 345, 140, 345, GREY, 2); s.t(150, 351, 'Flow direction: from the upstream disturbance to the plate', 17, GREY, 'normal', 'start')
s.box(40, 380, 340, 150, ['Standard plate', 'Length depends on the', 'upstream fitting: elbow,', 'tee, valve, pump or reducer'], '#fff7e6', '#b45309', size=18)
s.box(420, 380, 340, 150, ['Conditioning plate', 'Multi hole design breaks', 'up swirl, so skids and', 'retrofits fit in 2D plus 2D'], L, A, size=18)
fig(slug, 'conditioning-orifice-plate-straight-run-infographic',
    'straight pipe length for standard and conditioning orifice plate, 10D to 50D versus 2D',
    'Diagram by Instrumentation Blog showing straight run needs: 10D to 50D upstream and 5D downstream for a standard plate against about 2D and 2D for a conditioning plate.',
    'Straight Pipe Length Requirement', s.svg())

s = S(590, 'Flowchart to choose between a standard and a conditioning orifice plate')
s.head('Which Orifice Plate Should You Select?', A2)
s.box(300, 60, 200, 50, ['New DP flow point'], L, A, size=18)
s.ar(400, 110, 400, 138)
s.dia(400, 195, 380, 110, ['Custody transfer or strict', 'ISO 5167 compliance?'], '#ffffff', A, size=18)
s.ar(590, 195, 623, 195); s.t(606, 180, 'Yes', 17, A2, 'bold')
s.box(625, 160, 165, 70, ['Standard', 'orifice plate'], '#fff7e6', '#b45309', size=18)
s.ar(400, 250, 400, 282); s.t(420, 272, 'No', 17, A2, 'bold', 'start')
s.dia(400, 340, 380, 110, ['10D to 50D upstream and', '5D downstream available?'], '#ffffff', A, size=18)
s.ar(590, 340, 623, 340); s.t(606, 325, 'Yes', 17, A2, 'bold')
s.box(625, 300, 165, 80, ['Standard plate', 'beta 0.1', 'to 0.75'], '#fff7e6', '#b45309', size=18)
s.ar(400, 395, 400, 427); s.t(420, 417, 'No', 17, A2, 'bold', 'start')
s.box(220, 430, 360, 100, ['Conditioning orifice plate', '2D upstream, 2D downstream', 'beta about 0.4 or 0.65'], A, A2, '#ffffff', size=18)
s.t(400, 565, 'Also favoured for wet gas, skids and retrofit projects', 18, GREY)
fig(slug, 'conditioning-orifice-plate-selection-flowchart',
    'flowchart for choosing a conditioning orifice plate or a standard orifice plate',
    'Diagram by Instrumentation Blog showing how custody transfer needs and available straight pipe length decide between a standard orifice plate and a conditioning orifice plate.',
    'Typical Application Areas', s.svg())

# ================= 2. Hook up drawing =================
slug = 'instrument-hook-up-drawing-guide'
A, A2, L = '#b45309', '#7c2d12', '#fff7ed'

def manifold_tx(s, x, y, col):
    # 3 valve manifold block with transmitter
    s.raw(f'<rect x="{x}" y="{y}" width="120" height="40" rx="6" fill="#e5e7eb" stroke="{INK}" stroke-width="2"/>')
    s.t(x + 60, y + 27, '3 valve', 17, INK, 'bold')
    s.raw(f'<rect x="{x+10}" y="{y+40}" width="100" height="60" rx="8" fill="{col}" stroke="{INK}" stroke-width="2"/>')
    s.t(x + 60, y + 77, 'DP TX', 18, '#ffffff', 'bold')

s = S(560, 'DP flow hook up for liquid and gas service showing tap position and impulse line slope')
s.head('DP Flow Hook Up: Liquid vs Gas', A2)
# Liquid panel: section view, tap on the horizontal side, TX below
s.t(200, 76, 'Liquid service', 20, A2, 'bold')
s.raw(f'<circle cx="120" cy="170" r="60" fill="#dbeafe" stroke="{INK}" stroke-width="2.5"/>')
s.t(120, 176, 'Pipe', 18, INK, 'bold')
s.ln(180, 170, 215, 170, INK, 3)
s.raw(f'<polygon points="215,159 215,181 226,170" fill="#ffffff" stroke="{INK}" stroke-width="2"/>')
s.raw(f'<polygon points="237,159 237,181 226,170" fill="#ffffff" stroke="{INK}" stroke-width="2"/>')
s.pl([(240, 170), (262, 170), (262, 380)], A, 3, False)
manifold_tx(s, 202, 380, A)
s.t(275, 160, 'Root valve', 17, INK, 'normal', 'start')
s.t(280, 280, 'Line falls', 18, A2, 'bold', 'start'); s.t(280, 304, 'to the TX', 18, A2, 'bold', 'start')
s.t(200, 510, 'Tap on the side; TX below', 18, INK)
# Gas panel: section view, tap on top, TX above
s.t(600, 76, 'Gas service', 20, A2, 'bold')
manifold_tx(s, 540, 100, '#0369a1')
s.raw(f'<circle cx="600" cy="420" r="60" fill="#e0f2fe" stroke="{INK}" stroke-width="2.5"/>')
s.t(600, 426, 'Pipe', 18, INK, 'bold')
s.ln(600, 360, 600, 340, INK, 3); valve_v(s, 600, 326)
s.pl([(600, 314), (600, 200)], '#0369a1', 3, False)
s.t(615, 330, 'Root valve', 17, INK, 'normal', 'start')
s.t(440, 250, 'Line rises', 18, '#0369a1', 'bold', 'start'); s.t(440, 274, 'to the TX', 18, '#0369a1', 'bold', 'start')
s.t(600, 510, 'Tap on top half; TX above', 18, INK)
s.t(400, 548, 'Pipe section view, one tap shown. Slope at least 1 in 12, no pockets', 17, GREY)
fig(slug, 'hook-up-drawing-dp-flow-liquid-gas-diagram',
    'hook up drawing of DP flow transmitter for liquid and gas service with sloped impulse lines',
    'Diagram by Instrumentation Blog showing DP flow hook ups: liquid taps on the side falling to a transmitter below, gas taps on top rising to a transmitter above.',
    '6 Essential Typical Hook Ups', s.svg())

s = S(560, 'Six step flowchart for using a hook up drawing at site')
s.head('Using the Hook Up Drawing at Site', A2)
steps = [('Match the tag', 'tag list and service', 'against the P&ID'), ('Confirm orientation', 'mount above or below', 'the tapping as drawn'),
         ('Route the lines', 'keep the slope, no', 'high or low pockets'), ('Fit the manifold', 'valves in the drawn', 'order and direction'),
         ('Leak test', 'pressure test tubing', 'before commissioning'), ('Loop check', 'verify signal and', 'range end to end')]
for i, (h, a, b) in enumerate(steps):
    col, row = i % 3, i // 3
    x = 30 + col * 255; y = 80 + row * 220
    s.box(x, y, 230, 150, [h, a, b], L if i % 2 == 0 else '#ffffff', A, size=18)
    num(s, x + 22, y + 22, i + 1, A)
    if col < 2: s.ar(x + 232, y + 75, x + 253, y + 75, A)
s.pl([(715, 232), (715, 262), (145, 262), (145, 298)], A, 2.5)
s.t(400, 520, 'Keep the hook up, loop diagram and location plan at the same revision', 18, GREY)
fig(slug, 'hook-up-drawing-site-installation-flowchart',
    'flowchart of six steps to install an instrument from its hook up drawing',
    'Diagram by Instrumentation Blog listing six site steps from a hook up drawing: match the tag, confirm orientation, route lines, fit the manifold, leak test and loop check.',
    'Reading and Using the Drawing at Site', s.svg())

s = S(540, 'Impulse line slope and tubing length worked example card')
s.head('Slope and Tubing: Worked Example', A2)
# slope triangle
s.raw(f'<polygon points="60,110 380,110 380,190" fill="{L}" stroke="{A}" stroke-width="2.5"/>')
s.ln(60, 110, 380, 190, A2, 5)
s.t(220, 96, 'Horizontal run 3 m', 18, INK, 'bold')
s.t(395, 156, '250 mm', 18, A2, 'bold', 'start')
s.t(200, 196, 'Slope 1 in 12', 18, A2, 'bold')
s.box(500, 80, 270, 120, ['Rule', 'at least 1 in 12', 'along the whole route'], L, A, size=18)
s.box(40, 240, 350, 200, ['Vertical drop', 'Drop = Length x 1000 / N', '= 3 x 1000 / 12', '= 250 mm'], '#ffffff', A, size=19)
s.box(410, 240, 350, 200, ['Tubing length', 'Length x Lines x (1 + 10%)', '= 3 x 2 x 1.1', '= 6.6 m'], '#ffffff', A, size=19)
s.t(400, 480, 'Two impulse lines, 10% allowance for bends, offsets and cutting waste', 18, GREY)
s.t(400, 512, 'Plan 250 mm of fall and 6.6 m of tubing', 20, A2, 'bold')
fig(slug, 'hook-up-drawing-slope-tubing-infographic',
    'impulse line slope 1 in 12 drop 250 mm and tubing length 6.6 m example',
    'Diagram by Instrumentation Blog working the article example: a 3 m run at 1 in 12 needs 250 mm of fall and two lines with 10% allowance need 6.6 m of tubing.',
    'Slope and Tubing Formula', s.svg())

# ================= 3. Circuit breaker coordination =================
slug = 'circuit-breaker-coordination-time-current-curves-selectivity'
A, A2, L = '#7c3aed', '#4c1d95', '#f5f3ff'
RED = '#dc2626'; OKC = '#15803d'

def brk(s, x, y, open_=False, col=INK):
    s.raw(f'<rect x="{x-16}" y="{y-16}" width="32" height="32" fill="{"#fee2e2" if open_ else "#ffffff"}" stroke="{col}" stroke-width="2.5"/>')
    if open_: s.ln(x - 9, y - 9, x + 9, y + 9, col, 3); s.ln(x + 9, y - 9, x - 9, y + 9, col, 3)

s = S(560, 'Main breaker feeding four feeders with only the faulted feeder breaker tripping')
s.head('Coordination: Only the Nearest Breaker Trips', A2)
s.box(320, 60, 160, 50, ['Transformer'], L, A, size=18)
s.ln(400, 110, 400, 140, INK, 3); brk(s, 400, 156, False, OKC); s.ln(400, 172, 400, 210, INK, 3)
s.t(430, 162, '2500 A main stays closed', 18, OKC, 'bold', 'start')
s.ln(100, 210, 700, 210, INK, 6); s.t(90, 202, 'Bus', 18, INK, 'bold', 'end')
for i, x in enumerate((130, 310, 490, 670)):
    faulted = i == 1
    c = RED if faulted else OKC
    s.ln(x, 210, x, 260, INK, 3); brk(s, x, 276, faulted, c); s.ln(x, 292, x, 360, RED if faulted else INK, 3)
    s.t(x, 245 if False else 330, '', 17)
    s.box(x - 75, 360, 150, 60, [f'Feeder {i+1}', '400 A'], '#fee2e2' if faulted else '#ecfdf5', c, size=18)
    s.t(x, 446, 'TRIPPED' if faulted else 'Live', 18, c, 'bold')
# fault bolt
s.raw(f'<polygon points="330,312 352,312 338,330 358,330 326,356 336,336 318,336" fill="{RED}"/>')
s.t(370, 330, 'Fault', 18, RED, 'bold', 'start')
s.t(400, 495, 'Three feeders and the main incomer stay live; production continues', 18, INK)
s.t(400, 525, 'Poor coordination trips the 2500 A main and the whole factory stops', 17, GREY)
fig(slug, 'circuit-breaker-coordination-feeder-fault-diagram',
    'circuit breaker coordination single line diagram where only the faulted 400 A feeder trips',
    'Diagram by Instrumentation Blog of a 2500 A main feeding four 400 A feeders: with good coordination only the faulted feeder breaker trips and the rest stay live.',
    'Why Circuit Breaker Coordination Matters', s.svg())

s = S(600, 'Five step circuit breaker coordination study flowchart')
s.head('Coordination Study in 5 Steps', A2)
steps = [('Gather system data', 'max and min fault current at each bus'),
         ('Work top down', 'from the main incomer to final circuits'),
         ('Overlay the TCCs', 'downstream curve fully below upstream'),
         ('Check selectivity table', 'tested limit for the breaker pair'),
         ('Verify cable protection', 'minimum fault trips its own breaker')]
y = 64
for i, (h, d) in enumerate(steps):
    s.box(150, y, 500, 74, [h, d], L if i % 2 == 0 else '#ffffff', A, size=18)
    num(s, 120, y + 37, i + 1, A, 18)
    if i < 4: s.ar(400, y + 74, 400, y + 96, A)
    y += 98
s.box(674, 320, 115, 100, ['Above', 'limit?', 'add delay', 'or ZSI'], '#fff7e6', '#b45309', size=17, bold_first=True)
s.ar(652, 395, 672, 395, '#b45309')
s.t(400, 575, 'Maximum fault current for coordination, minimum for cable protection', 17, GREY)
fig(slug, 'circuit-breaker-coordination-study-steps-flowchart',
    'circuit breaker coordination study flowchart in five steps from system data to cable check',
    'Diagram by Instrumentation Blog showing the five study steps: gather data, work top down, overlay curves, check the selectivity table and verify cable protection.',
    'How to Do a Circuit Breaker Coordination Study in 5 Steps', s.svg())

s = S(600, 'Time current curves of a 630 A and a 160 A MCCB at 12 kA fault current')
s.head('Worked Example: 630 A over 160 A at 12 kA', A2)
gx, gy, gw, gh = 110, 470, 640, 380   # x: 100 A to 100 kA (3 decades), y: 0.01 s to 1000 s (5 decades)
def X(i): return gx + (math.log10(i) - 2) / 3 * gw
def Y(t): return gy - (math.log10(t) + 2) / 5 * gh
s.raw(f'<rect x="{gx}" y="{gy-gh}" width="{gw}" height="{gh}" fill="#fafafa" stroke="{INK}" stroke-width="2"/>')
for i, lab in [(100, '100 A'), (1000, '1 kA'), (10000, '10 kA'), (100000, '100 kA')]:
    s.ln(X(i), gy, X(i), gy - gh, '#e5e7eb', 1); s.t(X(i), gy + 24, lab, 17, INK)
for t, lab in [(0.01, '0.01'), (0.1, '0.1'), (1, '1'), (10, '10'), (100, '100'), (1000, '1000')]:
    s.ln(gx, Y(t), gx + gw, Y(t), '#e5e7eb', 1); s.t(gx - 8, Y(t) + 6, lab, 17, INK, 'normal', 'end')
s.t(40, gy - gh / 2 - 10, 'Time', 17, INK, 'bold', 'middle'); s.t(40, gy - gh / 2 + 12, 's', 17, INK, 'bold', 'middle')
# downstream 160 A: long time (schematic) to Isd 800 A, 0.1 s to Ii 1280 A, then instantaneous
DN = '#0369a1'
s.pl([(X(176), Y(1000)), (X(300), Y(60)), (X(500), Y(8)), (X(800), Y(2)), (X(800), Y(0.1)), (X(1280), Y(0.1)), (X(1280), Y(0.02)), (X(12000), Y(0.02))], DN, 4, False)
# upstream 630 A with Ii OFF: long time to Isd 3780 A, then 0.3 s flat to 12 kA and beyond
s.pl([(X(693), Y(1000)), (X(1200), Y(60)), (X(2000), Y(10)), (X(3780), Y(3)), (X(3780), Y(0.3)), (X(30000), Y(0.3))], A, 4, False)
s.ln(X(6300), Y(0.3), X(6300), Y(0.045), A, 2.5, '6 5')
s.ln(X(12000), gy, X(12000), gy - gh, RED, 3)
s.t(X(12000) + 6, gy - gh + 22, '12 kA', 18, RED, 'bold', 'start')
s.t(X(1280) + 10, Y(0.02) - 8, '160 A trips instantly', 17, DN, 'bold', 'start')
s.t(X(12000) + 8, Y(0.3) - 10, '630 A waits 0.3 s', 17, A, 'bold', 'start')
s.t(X(6300) - 6, Y(0.12), 'Ii OFF', 17, A, 'bold', 'end')
s.t(X(240), Y(30), '160 A', 18, DN, 'bold', 'end')
s.t(X(1000) + 8, Y(300), '630 A', 18, A, 'bold', 'start')
s.t(gx + gw / 2, gy + 50, 'Current, log scale', 17, INK, 'bold')
s.t(400, 572, 'Downstream: Isd 800 A at 0.1 s, Ii 1280 A. Upstream: Isd 3780 A at 0.3 s.', 17, GREY)
fig(slug, 'circuit-breaker-coordination-tcc-worked-example-chart',
    'time current curves for 630 A and 160 A MCCB showing selective coordination at 12 kA',
    'Diagram by Instrumentation Blog plotting the article example: with the 630 A instantaneous trip set off, its 0.3 s delay lets the 160 A MCCB clear 12 kA first.',
    'Worked Example: Coordination Check at 12 kA', s.svg())

# ================= 4. IGBT =================
slug = 'igbt-working-principle-applications'
A, A2, L = '#be123c', '#881337', '#fff1f2'

s = S(580, 'IGBT cross section with P plus collector, N drift, P body, N plus emitter and insulated gate')
s.head('IGBT Structure: Inside One Cell', A2)
x0, x1 = 150, 650
# collector metal
s.raw(f'<rect x="{x0}" y="470" width="500" height="26" fill="#9ca3af" stroke="{INK}" stroke-width="2"/>')
s.raw(f'<rect x="{x0}" y="410" width="500" height="60" fill="#fecdd3" stroke="{INK}" stroke-width="2"/>')
s.raw(f'<rect x="{x0}" y="200" width="500" height="210" fill="#dbeafe" stroke="{INK}" stroke-width="2"/>')
# P body wells and N+ emitters
for px in (x0, 470):
    s.raw(f'<rect x="{px}" y="200" width="180" height="90" fill="#fecdd3" stroke="{INK}" stroke-width="2"/>')
s.raw(f'<rect x="{x0+60}" y="200" width="100" height="36" fill="#bfdbfe" stroke="{INK}" stroke-width="2"/>')
s.raw(f'<rect x="490" y="200" width="100" height="36" fill="#bfdbfe" stroke="{INK}" stroke-width="2"/>')
# gate oxide and gate
s.raw(f'<rect x="{x0+130}" y="186" width="260" height="14" fill="#fde68a" stroke="{INK}" stroke-width="1.5"/>')
s.raw(f'<rect x="{x0+140}" y="150" width="240" height="36" fill="#6b7280" stroke="{INK}" stroke-width="2"/>')
s.t(400, 174, 'Gate G', 18, '#ffffff', 'bold')
# emitter contacts
s.raw(f'<rect x="{x0}" y="160" width="120" height="40" fill="#9ca3af" stroke="{INK}" stroke-width="2"/>')
s.raw(f'<rect x="530" y="160" width="120" height="40" fill="#9ca3af" stroke="{INK}" stroke-width="2"/>')
s.t(210, 186, 'Emitter E', 17, INK, 'bold'); s.t(590, 186, 'Emitter E', 17, INK, 'bold')
s.t(400, 489, 'Collector C', 18, INK, 'bold')
# labels on layers
s.t(x0 + 110, 225, 'N+', 18, INK, 'bold'); s.t(540, 225, 'N+', 18, INK, 'bold')
s.t(x0 + 40, 275, 'P body', 17, INK, 'bold', 'start'); s.t(640, 275, 'P body', 17, INK, 'bold', 'end')
s.t(240, 370, 'N drift region', 19, INK, 'bold')
s.t(400, 447, 'P+ collector layer', 18, INK, 'bold')
# channel and carriers
s.ln(318, 205, 330, 205, '#1d4ed8', 5); s.ln(470, 205, 482, 205, '#1d4ed8', 5)
s.ar(300, 214, 360, 300, '#1d4ed8', 3); s.ar(500, 214, 440, 300, '#1d4ed8', 3)
s.ar(360, 405, 360, 330, A, 3); s.ar(440, 405, 440, 330, A, 3)
s.t(660, 330, 'Electrons via', 17, '#1d4ed8', 'bold', 'start'); s.t(660, 352, 'MOS channel', 17, '#1d4ed8', 'bold', 'start')
s.t(660, 392, 'Holes from', 17, A, 'bold', 'start'); s.t(660, 414, 'P+ collector', 17, A, 'bold', 'start')
s.t(30, 192, 'Thin oxide', 17, '#92400e', 'bold', 'start'); s.ln(130, 192, 278, 192, '#92400e', 1.5)
s.t(400, 535, 'Holes injected into the N drift region lower its resistance', 18, INK)
s.t(400, 562, 'This conductivity modulation gives VCE(sat) of 1 to 3 V', 18, GREY)
fig(slug, 'igbt-structure-cross-section-diagram',
    'IGBT cross section showing gate, emitter, N drift region and P plus collector',
    'Diagram by Instrumentation Blog of an IGBT cell: insulated gate over the P body, N plus emitters, N drift region and P plus collector injecting holes.',
    'IGBT Structure and Terminal Identification', s.svg())

s = S(600, 'IGBT turn on and turn off sequence flowchart')
s.head('IGBT Turn On and Turn Off Sequence', A2)
on = [['Apply +15 V', 'gate to emitter'], ['MOS channel forms', 'above 4 to 8 V'], ['Electrons enter', 'the N drift region'],
      ['P+ collector', 'injects holes'], ['VCE falls to', '1 to 3 V VCE(sat)']]
off = [['Remove gate voltage', '0 V or minus 15 V'], ['Channel collapses,', 'electron flow stops'], ['Stored carriers', 'recombine slowly'],
       ['Tail current', 'adds switching loss'], ['Limits standard', 'IGBT to 1 to 20 kHz']]
s.t(205, 76, 'Turn on', 21, A2, 'bold'); s.t(595, 76, 'Turn off', 21, '#1d4ed8', 'bold')
y = 92
for i in range(5):
    s.box(70, y, 270, 78, on[i], L, A, size=18)
    s.box(460, y, 270, 78, off[i], '#eff6ff', '#1d4ed8', size=18)
    if i < 4: s.ar(205, y + 78, 205, y + 96, A); s.ar(595, y + 78, 595, y + 96, '#1d4ed8')
    y += 96
s.t(400, 585, 'Trench gate and field stop IGBTs cut the tail and switch at 20 to 100 kHz', 17, GREY)
fig(slug, 'igbt-turn-on-turn-off-sequence-flowchart',
    'IGBT turn on and turn off sequence flowchart with gate voltage and tail current',
    'Diagram by Instrumentation Blog showing IGBT turn on with 15 V gate drive and conductivity modulation, and turn off with the tail current that limits switching frequency.',
    'Why the IGBT Working Principle Combines Two Technologies', s.svg())

s = S(560, 'IGBT industrial applications with switching frequency and voltage figures')
s.head('Where IGBTs Work: Key Numbers', A2)
cards = [('Variable frequency drives', ['3 phase inverter bridge', '2 IGBTs and 2 diodes per leg', 'Switching 2 to 16 kHz']),
         ('Solar and wind inverters', ['DC to grid frequency AC', 'DC bus 400 to 1,000 V', 'Switching 10 to 20 kHz']),
         ('EV motor drives', ['400 V or 800 V battery', '200 to 800 A', 'Modules 650 to 1,200 V']),
         ('Inverter welding', ['High frequency AC', 'small transformer, then DC', 'Switching 20 to 100 kHz'])]
cols = [A, '#b45309', '#1d4ed8', '#047857']
for i, (h, ls) in enumerate(cards):
    x = 30 + (i % 2) * 380; y = 64 + (i // 2) * 210
    s.raw(f'<rect x="{x}" y="{y}" width="360" height="190" rx="14" fill="#ffffff" stroke="{cols[i]}" stroke-width="3"/>')
    s.raw(f'<rect x="{x}" y="{y}" width="360" height="48" rx="14" fill="{cols[i]}"/>')
    s.t(x + 180, y + 32, h, 20, '#ffffff', 'bold')
    for j, l in enumerate(ls): s.t(x + 180, y + 88 + j * 34, l, 18, INK, 'bold' if j == 2 else 'normal')
s.box(30, 488, 740, 56, ['IGBT ratings: 600 to 6,500 V blocking, 25 to 3,600 A in standard modules'], L, A, size=18)
fig(slug, 'igbt-industrial-applications-infographic',
    'IGBT applications in VFD, solar inverter, EV drive and welding with switching frequencies',
    'Diagram by Instrumentation Blog summarising IGBT applications from the article: VFDs at 2 to 16 kHz, solar inverters, EV traction drives and inverter welding machines.',
    'Industrial Applications of the IGBT', s.svg())

# ================= 5. Pressure relief valves =================
slug = '7-types-of-pressure-relief-valves'
A, A2, L = '#15803d', '#14532d', '#f0fdf4'

s = S(580, 'Spring loaded pressure relief valve cross section with force balance')
s.head('Spring Loaded Pressure Relief Valve', A2)
# body
s.raw(f'<path d="M300 560 L300 420 L250 420 L250 330 L360 330 L360 250 L440 250 L440 330 L560 330 L560 420 L500 420 L500 560 Z" fill="{L}" stroke="{INK}" stroke-width="2.5"/>')
# outlet to right
s.raw(f'<rect x="560" y="340" width="120" height="70" fill="{L}" stroke="{INK}" stroke-width="2.5"/>')
s.ar(600, 375, 760, 375, A, 4); s.t(680, 440, 'Outlet to a', 18, A2, 'bold'); s.t(680, 464, 'safe point', 18, A2, 'bold')
# nozzle
s.raw(f'<rect x="345" y="420" width="20" height="140" fill="#d1d5db" stroke="{INK}" stroke-width="2"/>')
s.raw(f'<rect x="435" y="420" width="20" height="140" fill="#d1d5db" stroke="{INK}" stroke-width="2"/>')
# disc
s.raw(f'<rect x="335" y="400" width="130" height="20" rx="4" fill="{A}" stroke="{INK}" stroke-width="2"/>')
# stem and spring in bonnet
s.raw(f'<rect x="360" y="90" width="80" height="160" fill="#f3f4f6" stroke="{INK}" stroke-width="2.5"/>')
s.ln(400, 70, 400, 400, INK, 5)
s.raw('<polyline points="400,120 375,135 425,155 375,175 425,195 375,215 425,235 400,248" fill="none" stroke="#4b5563" stroke-width="3"/>')
s.raw(f'<rect x="385" y="60" width="30" height="30" fill="#9ca3af" stroke="{INK}" stroke-width="2"/>')
# inlet arrow
s.ar(400, 575, 400, 470, '#dc2626', 4)
# labels left
for y, lab, x2 in [(75, 'Adjusting screw', 385), (180, 'Calibrated spring', 375), (290, 'Bonnet and stem', 360), (410, 'Disc', 335), (490, 'Nozzle', 345)]:
    s.t(40, y + 6, lab, 18, INK, 'bold', 'start'); s.ln(40 + len(lab) * 9.9 + 8, y, x2, y, '#9ca3af', 1.5)
s.t(250, 548, 'Inlet: system', 17, '#dc2626', 'bold', 'end'); s.t(250, 570, 'pressure', 17, '#dc2626', 'bold', 'end')
s.box(520, 90, 260, 140, ['Force balance', 'P x A on disc', 'greater than', 'spring force: lifts'], '#ffffff', A, size=18)
fig(slug, 'pressure-relief-valve-spring-loaded-cross-section-diagram',
    'spring loaded pressure relief valve cross section with disc, nozzle, spring and adjusting screw',
    'Diagram by Instrumentation Blog of a spring loaded relief valve: system pressure on the disc lifts it against the calibrated spring and discharges to the outlet.',
    '1. Spring-Loaded Relief Valves', s.svg())

s = S(580, 'Pressure relief valve working cycle flowchart based on force balance')
s.head('How a Pressure Relief Valve Works', A2)
s.box(250, 58, 300, 70, ['System pressure acts', 'on disc, piston or diaphragm'], L, A, size=18)
s.ar(400, 128, 400, 152)
s.dia(400, 215, 400, 120, ['Pressure force greater', 'than closing force?'], '#ffffff', A, size=18)
s.pl([(200, 215), (90, 215), (90, 93), (248, 93)], GREY, 2.5); s.t(140, 205, 'No', 17, GREY, 'bold')
s.t(90, 245, 'stays', 17, GREY, 'normal'); s.t(90, 267, 'closed', 17, GREY, 'normal')
s.ar(400, 275, 400, 300); s.t(420, 293, 'Yes', 17, A2, 'bold', 'start')
s.box(250, 302, 300, 60, ['Valve opens automatically'], A, A2, '#ffffff', size=18)
s.ar(400, 362, 400, 386)
s.box(250, 388, 300, 60, ['Excess fluid to safe outlet'], L, A, size=18)
s.ar(400, 448, 400, 472)
s.box(250, 474, 300, 60, ['Pressure drops, valve reseats'], L, A, size=18)
s.pl([(550, 504), (700, 504), (700, 93), (552, 93)], A, 2.5)
s.t(715, 300, 'Cycle', 17, A2, 'bold', 'start')
s.t(400, 565, 'No electrical power, signal or operator needed', 18, GREY)
fig(slug, 'pressure-relief-valve-working-flowchart',
    'pressure relief valve working flowchart showing force balance, opening, discharge and reseating',
    'Diagram by Instrumentation Blog showing the relief valve cycle: pressure acts on the disc, the valve opens when it beats the closing force, discharges and reseats.',
    'How Does a Pressure Relief Valve Work?', s.svg())

s = S(600, 'Seven types of pressure relief valves with closing element and typical use')
s.head('7 Types of Pressure Relief Valves at a Glance', A2)
rows = [('Spring loaded', 'Calibrated spring', 'Boilers, compressors'),
        ('Pilot operated', 'Pilot valve', 'High pressure gas lines'),
        ('Temperature activated', 'Thermal expansion', 'Blocked in liquid lines'),
        ('Balanced bellows', 'Bellows shields spring', 'Variable back pressure'),
        ('Nozzle type', 'Fast lift nozzle', 'High pressure steam'),
        ('Piston type', 'Sliding piston', 'Hydraulic power units'),
        ('Diaphragm type', 'Flexible diaphragm', 'Corrosive, low pressure')]
xs = [30, 290, 530]; ws = [260, 240, 240]
for j, h in enumerate(['Type', 'Closing or sensing', 'Typical use']):
    s.raw(f'<rect x="{xs[j]}" y="60" width="{ws[j]}" height="46" fill="{A}" stroke="#ffffff" stroke-width="2"/>')
    s.t(xs[j] + ws[j] / 2, 90, h, 19, '#ffffff', 'bold')
for i, r in enumerate(rows):
    y = 106 + i * 62
    for j, c in enumerate(r):
        s.raw(f'<rect x="{xs[j]}" y="{y}" width="{ws[j]}" height="62" fill="{L if i % 2 == 0 else "#ffffff"}" stroke="#bbf7d0" stroke-width="1.5"/>')
        if j == 0:
            num(s, xs[0] + 26, y + 31, i + 1, A, 15)
            s.t(xs[0] + 50, y + 38, c, 18, A2, 'bold', 'start')
        else:
            s.t(xs[j] + ws[j] / 2, y + 38, c, 18, INK)
s.t(400, 580, 'Select by MAWP, fluid, temperature, relieving capacity and back pressure', 17, GREY)
fig(slug, 'pressure-relief-valve-seven-types-infographic',
    'seven types of pressure relief valve with closing element and typical applications',
    'Diagram by Instrumentation Blog comparing seven pressure relief valve types by closing or sensing element and typical use, from spring loaded to diaphragm valves.',
    'Key Factors to Consider When Selecting a Pressure Relief Valve', s.svg())

if __name__ == '__main__': main()
