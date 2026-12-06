import sys, math; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'
RED = '#b91c1c'
CAP = 'Diagram by Instrumentation Blog '

def rect(s, x, y, w, h, fill, stroke, sw=2, r=8, extra=''):
    s.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{extra}/>')

def circ(s, x, y, r, fill, stroke, sw=2):
    s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

def dbl(s, x1, y1, x2, y2, c, w=2.5):
    s.raw(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" marker-start="url(#ah)" marker-end="url(#ah)"/>')

def path(s, d, c, w=3, fill='none', dash=None):
    ds = f' stroke-dasharray="{dash}"' if dash else ''
    s.raw(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}"{ds}/>')

def fuse(s, x, y, c, h=50):
    rect(s, x - 12, y, 24, h, '#ffffff', c, 2.5, 3)
    s.ln(x, y - 4, x, y + h + 4, c, 2)

# ================= 1. Fuse selection =================
slug = 'fuse-selection-guide'; FK = 'fuse-selection'
A, A2, L = '#c2410c', '#7c2d12', '#fff7ed'

s = S(520, 'Fuse utilisation categories gG aM and aR in a distribution system with a line side gG fuse')
s.head('Which Fuse Category Goes Where', A2)
s.box(300, 54, 200, 48, ['Main incomer'], A, A2, '#ffffff', size=18)
s.ln(400, 102, 400, 128, A2, 3)
fuse(s, 400, 128, A2)
s.t(424, 148, 'gG line side fuse', 17, A2, 'bold', 'start')
s.t(424, 170, 'at least 2 × load side rating', 17, GREY, 'normal', 'start')
s.ln(400, 182, 400, 215, A2, 3)
s.ln(130, 215, 670, 215, A2, 5)
for x, cat in [(150, 'gG'), (400, 'aM'), (650, 'aR')]:
    s.ln(x, 215, x, 245, A2, 3)
    fuse(s, x, 245, A)
    s.t(x + 22, 276, cat, 19, A, 'bold', 'start')
    s.ar(x, 299, x, 338, A2)
s.box(50, 340, 200, 100, ['Cable or feeder', 'gG clears overload', 'and short circuit'], L, A, size=17)
s.box(300, 340, 200, 100, ['Motor branch', 'aM + overload relay', '1.5 to 2.5 × FLC'], L, A, size=17)
s.box(550, 340, 200, 100, ['VFD or thyristor', 'aR ultra fast fuse', 'very low I²t'], L, A, size=17)
s.t(400, 482, 'Breaking capacity of every fuse must exceed the prospective fault current', 17, A2, 'bold')
fig(slug, FK + '-categories-diagram',
    'fuse selection diagram of gG, aM and aR fuses below a line side fuse',
    CAP + 'showing where gG, aM and aR fuse categories sit in a distribution system, with the line side fuse at least twice the load side rating.',
    'Fuse Types and IEC Utilisation Categories', s.svg())

s = S(600, 'Four step fuse selection flowchart with a coordination check')
s.head('Fuse Selection Step by Step', A2)
steps = [((40, 60), ['Step 1: Rated current', 'above max load current', 'at or below cable ampacity']),
         ((420, 60), ['Step 2: Voltage rating', 'at or above system voltage', 'AC and DC not interchangeable']),
         ((420, 210), ['Step 3: Breaking capacity', 'above prospective', 'short circuit current']),
         ((40, 210), ['Step 4: Utilisation category', 'gG cables, aM motors', 'aR semiconductors'])]
for (x, y), lines in steps:
    s.box(x, y, 340, 110, lines, L if x == 40 else '#ffffff', A, size=18)
s.ar(380, 115, 418, 115, A2)
s.ar(590, 170, 590, 208, A2)
s.ar(420, 265, 382, 265, A2)
s.pl([(210, 320), (210, 340), (400, 340), (400, 353)], A2)
s.dia(400, 410, 300, 110, ['Selective with', 'line side fuse?'], '#ffedd5', A2)
s.pl([(250, 410), (190, 410), (190, 468)], A2); s.t(225, 400, 'Yes', 18, A, 'bold')
s.pl([(550, 410), (670, 410), (670, 468)], A2); s.t(605, 400, 'No', 18, RED, 'bold')
s.box(40, 470, 300, 100, ['Fuse selected', 'right category', 'and rating'], A, A2, '#ffffff', size=18)
s.box(540, 470, 240, 100, ['Raise line side', 'rating to 2 × or', 'more, check I²t'], '#ffffff', RED, size=18)
fig(slug, FK + '-steps-flowchart',
    'fuse selection flowchart: rated current, voltage, breaking capacity, category and coordination check',
    CAP + 'of the four fuse selection checks, rated current, voltage rating, breaking capacity and utilisation category, followed by the selectivity check against the line side fuse.',
    'How to Select the Correct Fuse Rating: Fuse Selection Step by Step', s.svg())

s = S(540, 'Fuse coordination rule with time current curves and key numbers')
s.head('Fuse Coordination: I²t Rule and Key Numbers', A2)
s.box(60, 54, 680, 62, ['I²t clearing (load side)  <  I²t pre arcing (line side)'], A, A2, '#ffffff', size=20)
s.ln(80, 140, 80, 452, '#1a2b4a', 2.5); s.ln(80, 452, 410, 452, '#1a2b4a', 2.5)
s.t(110, 158, 'Time', 17, GREY, 'bold')
s.t(245, 480, 'Current, multiples of rating', 17, GREY)
path(s, 'M100 160 Q120 420 300 440', A, 4)
path(s, 'M170 160 Q190 420 390 440', A2, 4, dash='9 5')
s.ln(240, 190, 280, 190, A, 4); s.t(290, 196, 'Load side', 17, A, 'bold', 'start')
s.ln(240, 222, 280, 222, A2, 4, '9 5'); s.t(290, 228, 'Line side', 17, A2, 'bold', 'start')
s.t(290, 300, 'Curves never', 17, GREY, 'normal', 'start'); s.t(290, 322, 'cross: selective', 17, GREY, 'normal', 'start')
for i, (a, b) in enumerate([('10 × rating', 'gG clears in 0.1 to 5 s'), ('20 × rating', 'clears in milliseconds'),
                            ('HRC breaking capacity', '50 kA to 120 kA'), ('Motor starting inrush', '6 to 7 × full load current')]):
    s.box(450, 140 + i * 85, 320, 70, [a, b], L if i % 2 == 0 else '#ffffff', A, size=18)
s.t(400, 520, 'Verify with manufacturer I²t data at the actual fault current', 17, A2, 'bold')
fig(slug, FK + '-coordination-infographic',
    'fuse coordination infographic with I squared t rule, time current curves and key fuse numbers',
    CAP + 'of fuse coordination: load side clearing I²t below line side pre arcing I²t, non crossing time current curves and key gG and HRC values.',
    'Fuse Coordination and Selectivity', s.svg())

# ================= 2. H2S gas detector =================
slug = 'h2s-gas-detector-working-principle-safety'; FK = 'h2s-gas-detector'
A, A2, L = '#7c3aed', '#4c1d95', '#f5f3ff'

s = S(545, 'Cross section of an electrochemical H2S gas detector cell with three electrodes and electronics')
s.head('Inside an Electrochemical H2S Sensor', A2)
s.t(350, 66, 'H2S from air diffuses in', 17, A2, 'bold')
for x in (290, 350, 410): s.ar(x, 74, x, 106, A)
rect(s, 220, 110, 260, 320, '#e0f2fe', A2, 3, 10)
rect(s, 220, 110, 260, 22, '#d1d5db', A2, 2, 4, ' stroke-dasharray="4 3"')
rect(s, 240, 150, 220, 14, A2, A2, 1, 3)
rect(s, 280, 284, 160, 12, '#6b7280', '#374151', 1, 3)
rect(s, 240, 388, 220, 14, '#0f766e', '#0f766e', 1, 3)
for y, txt in [(127, 'Membrane'), (162, 'Working electrode'), (230, 'Electrolyte'), (296, 'Reference electrode'), (400, 'Counter electrode')]:
    s.t(205, y, txt, 17, A2, 'bold', 'end')
s.pl([(460, 157), (520, 157), (520, 240), (558, 240)], A2, 2.5, False)
s.pl([(440, 290), (558, 290)], A2, 2.5, False)
s.pl([(460, 395), (520, 395), (520, 330), (558, 330)], A2, 2.5, False)
s.box(560, 205, 210, 150, ['Electronics', 'nA current to ppm', '4 to 20 mA out'], A, A2, '#ffffff', size=18)
s.ar(665, 355, 665, 398, A2)
s.box(580, 400, 170, 50, ['DCS or alarm'], L, A, size=17)
s.t(400, 487, 'Working electrode: H2S → S + 2H+ + 2e−, current rises with ppm', 18, A2, 'bold')
s.t(400, 517, '0 ppm gives 4 mA, full scale (50 or 100 ppm) gives 20 mA', 17, GREY)
fig(slug, FK + '-electrochemical-cell-diagram',
    'H2S gas detector electrochemical cell with membrane, working, reference and counter electrodes',
    CAP + 'of an electrochemical H2S cell: gas passes the membrane, oxidises at the working electrode and the current becomes a ppm reading and 4 to 20 mA.',
    'H2S Gas Detector Working Principle: Electrochemical Cell', s.svg())

s = S(590, 'Flowchart comparing an H2S bump test with a full calibration')
s.head('Bump Test vs Full Calibration', A2)
s.box(250, 54, 300, 48, ['H2S detector check'], A, A2, '#ffffff', size=18)
s.pl([(400, 102), (400, 116), (165, 116), (165, 128)], A2)
s.pl([(400, 116), (550, 116), (550, 128)], A2)
s.box(30, 130, 270, 62, ['Bump test', 'daily, before entry'], L, A, size=18)
s.ar(165, 192, 165, 218, A2)
s.box(30, 220, 270, 70, ['Brief exposure to', 'calibration gas'], '#ffffff', A, size=18, bold_first=False)
s.ar(165, 290, 165, 318, A2)
s.box(30, 320, 270, 70, ['Response and alarms', 'confirmed, under 30 s'], '#ffffff', A, size=17, bold_first=False)
s.ar(165, 390, 165, 418, A2)
s.box(30, 420, 270, 70, ['Does not verify', 'accuracy'], '#fee2e2', RED, size=18)
s.box(330, 130, 440, 62, ['Full calibration', 'monthly or per maker schedule'], L, A, size=18)
s.ar(550, 192, 550, 218, A2)
s.box(330, 220, 440, 50, ['Apply zero gas first'], '#ffffff', A, size=18, bold_first=False)
s.ar(550, 270, 550, 293, A2)
s.box(330, 295, 440, 62, ['Apply span gas', '25 ppm on a 0 to 50 ppm detector'], '#ffffff', A, size=18)
s.ar(500, 357, 500, 372, A2)
s.dia(500, 420, 260, 92, ['Within ± 10%', 'of span?'], '#ede9fe', A2)
s.ar(500, 466, 500, 488, A2); s.t(520, 484, 'Yes', 18, A, 'bold', 'start')
s.box(370, 490, 260, 62, ['Log and return', 'to service'], A, A2, '#ffffff', size=18)
s.pl([(630, 420), (700, 420), (700, 488)], A2); s.t(660, 410, 'No', 18, RED, 'bold')
s.box(640, 490, 140, 90, ['Adjust; if', 'ppm not met,', 'replace cell'], '#fee2e2', RED, size=17, bold_first=False)
fig(slug, FK + '-calibration-flowchart',
    'H2S gas detector bump test vs full calibration flowchart with zero and span gas',
    CAP + 'comparing the daily bump test, which only proves response and alarms, with full calibration using zero gas, span gas and a plus or minus 10 percent check.',
    'H2S Gas Detector Calibration: Bump Test vs Full Calibration', s.svg())

s = S(560, 'H2S concentration ladder from alarm setpoints to the lower explosive limit')
s.head('H2S Concentration Ladder', A2)
rows = [('10 ppm', 'Low alarm, NIOSH STEL (15 min)', '#fde68a', '#1a2b4a'),
        ('15 ppm', 'High alarm, evacuate immediately', '#fbbf24', '#1a2b4a'),
        ('20 ppm', 'OSHA ceiling, never exceed', '#f97316', '#ffffff'),
        ('100 ppm', 'IDLH, sense of smell lost', '#dc2626', '#ffffff'),
        ('500 to 700 ppm', 'Unconscious, death within minutes', '#b91c1c', '#ffffff'),
        ('Above 1,000 ppm', 'Single breath knockdown', '#7f1d1d', '#ffffff'),
        ('4.3% (43,000 ppm)', 'Lower explosive limit (LEL)', '#4c1d95', '#ffffff')]
for i, (v, txt, f, tc) in enumerate(rows):
    y = 60 + i * 64
    s.box(30, y, 250, 52, [v], f, f, tc, size=19)
    s.t(300, y + 33, txt, 19, '#1a2b4a', 'bold' if i in (0, 1) else 'normal', 'start')
s.t(400, 530, 'Toxic levels sit far below the 4.3% LEL, so toxicity is the main hazard', 17, A2, 'bold')
fig(slug, FK + '-alarm-levels-infographic',
    'H2S alarm levels infographic from 10 ppm low alarm to IDLH and the 4.3 percent LEL',
    CAP + 'of H2S concentration levels from the article: 10 and 15 ppm alarms, 20 ppm ceiling, 100 ppm IDLH, knockdown above 1,000 ppm and the LEL.',
    'H2S Alarm Setpoints and Safety Requirements', s.svg())

# ================= 3. I/O list =================
slug = 'instrument-io-list-dcs-plc'; FK = 'io-list'
A, A2, L = '#0369a1', '#0c4a6e', '#f0f9ff'

s = S(590, 'Where the IO list sits among instrument documents and how one control valve becomes three IO rows')
s.head('I/O List in the Document Chain', A2)
docs = [((40, 56), ['P&ID', 'instruments, loops']), ((290, 56), ['Instrument index', 'one row per tag']),
        ((540, 56), ['I/O list', 'one row per signal']), ((540, 186), ['Cable schedule', 'cables, cores, JBs']),
        ((290, 186), ['Loop drawings', 'field to card wiring']), ((40, 186), ['DCS database', 'tags, ranges, alarms'])]
for (x, y), lines in docs:
    hl = lines[0] == 'I/O list'
    s.box(x, y, 220, 80, lines, A if hl else L, A2, '#ffffff' if hl else '#1a2b4a', size=18)
s.ar(260, 96, 288, 96, A2); s.ar(510, 96, 538, 96, A2)
s.ar(650, 136, 650, 184, A2); s.ar(540, 226, 512, 226, A2); s.ar(290, 226, 262, 226, A2)
s.t(400, 312, 'One control valve: 1 index row, 3 I/O rows', 20, A2, 'bold')
# valve with positioner and two limit switches
s.raw('<polygon points="105,530 105,566 145,548" fill="#ffffff" stroke="#1a2b4a" stroke-width="2.5"/>')
s.raw('<polygon points="185,530 185,566 145,548" fill="#ffffff" stroke="#1a2b4a" stroke-width="2.5"/>')
s.ln(145, 548, 145, 400, '#1a2b4a', 2.5)
s.box(90, 360, 110, 40, ['Positioner'], A, A2, '#ffffff', size=17)
s.box(36, 455, 50, 34, ['LS'], L, A, size=17); s.ln(86, 472, 145, 472)
s.box(204, 455, 50, 34, ['LS'], L, A, size=17); s.ln(204, 472, 145, 472)
s.ln(20, 548, 105, 548, '#1a2b4a', 4); s.ln(185, 548, 260, 548, '#1a2b4a', 4)
rect(s, 280, 340, 490, 44, L, A, 2, 6)
s.t(295, 368, 'Instrument index: 1 row for the valve tag', 18, A2, 'bold', 'start')
rect(s, 280, 400, 490, 38, A, A2, 2, 6)
s.t(295, 425, 'I/O list: 3 rows, one per signal', 18, '#ffffff', 'bold', 'start')
for i, (tp, txt) in enumerate([('AO', '4 to 20 mA to positioner'), ('DI', 'open limit switch'), ('DI', 'closed limit switch')]):
    y = 438 + i * 42
    rect(s, 280, y, 490, 42, '#ffffff' if i % 2 else L, A, 1.5, 0)
    s.t(300, y + 28, tp, 18, A, 'bold', 'start'); s.t(360, y + 28, txt, 18, '#1a2b4a', 'normal', 'start')
fig(slug, FK + '-document-chain-diagram',
    'IO list position between P&ID, instrument index, cable schedule, loop drawings and DCS database',
    CAP + 'showing the I/O list after the P&ID and instrument index, and how one control valve with a positioner and two limit switches gives three signal rows.',
    'How the I/O List Fits With Other Instrument Documents', s.svg())

s = S(590, 'Seven steps to prepare an IO list')
s.head('7 Steps to Prepare an I/O List', A2)
st7 = [('Collect inputs', 'P&IDs, instrument index, motor list, vendor packages'),
       ('Create rows', 'one row per signal, never one row per device'),
       ('Fill signal data', 'type, range, power, fail state and IS status'),
       ('Apply segregation', 'group by IS, SIS, BPCS and redundancy rules'),
       ('Add spares', 'agreed spare philosophy per type and area'),
       ('Allocate channels', 'controller, rack, slot and channel'),
       ('Issue and control', 'revision marks and one master copy')]
for i, (a, b) in enumerate(st7):
    y = 54 + i * 76
    num(s, 95, y + 29, i + 1, A)
    s.box(130, y, 620, 58, [a, b], A if i == 6 else (L if i % 2 == 0 else '#ffffff'), A2, '#ffffff' if i == 6 else '#1a2b4a', size=17)
    if i < 6: s.ar(440, y + 58, 440, y + 74, A2)
fig(slug, FK + '-preparation-flowchart',
    'IO list preparation flowchart in seven steps from P&IDs to issue and revision control',
    CAP + 'of the seven steps to prepare an I/O list: collect inputs, create one row per signal, fill data, segregate, add spares, allocate channels and issue.',
    'Steps to Prepare an I/O List', s.svg())

s = S(560, 'IO list channel and card count formula with the worked example from the article')
s.head('I/O Count With 20% Spare on 16 Channel Cards', A2)
s.box(40, 54, 720, 84, ['Channels = Ceiling(Signals × (100 + Spare %) ÷ 100)', 'Cards = Ceiling(Channels ÷ Channels per card)'], L, A, size=19, bold_first=False)
cols = [(60, 'Type'), (230, 'Signals'), (420, 'With 20% spare'), (640, 'Cards')]
rect(s, 40, 160, 720, 46, A, A2, 2, 6)
for x, h in cols: s.t(x if x == 60 else x, 190, h, 19, '#ffffff', 'bold', 'start' if x == 60 else 'middle')
data = [('AI', '120', '144', '9'), ('AO', '40', '48', '3'), ('DI', '200', '240', '15'), ('DO', '80', '96', '6'), ('Total', '440', '528', '33')]
for i, r in enumerate(data):
    y = 206 + i * 46
    last = i == 4
    rect(s, 40, y, 720, 46, '#dbeafe' if last else ('#ffffff' if i % 2 else L), A, 1.5, 0)
    for (x, _), v in zip(cols, r):
        s.t(x, y + 30, v, 19, A2 if last else '#1a2b4a', 'bold' if (last or x == 60) else 'normal', 'start' if x == 60 else 'middle')
s.box(40, 460, 720, 76, ['Pump skid, 8 channel cards: 8 AI, 3 AO, 17 DI, 8 DO', 'needs 1, 1, 3 and 1 cards'], '#ffffff', A, size=18)
fig(slug, FK + '-card-count-infographic',
    'IO list card count infographic for AI, AO, DI and DO with 20 percent spare',
    CAP + 'of the I/O count formula with the worked example: 440 signals plus 20 percent spare give 528 channels on 33 cards of 16 channels.',
    'I/O List Formula for Channel and Card Count', s.svg())

# ================= 4. Marshalling cabinet =================
slug = 'marshalling-cabinet-dcs-wiring'; FK = 'marshalling-cabinet'
A, A2, L = '#15803d', '#14532d', '#f0fdf4'
AI_C, DI_C = '#1d4ed8', '#c2410c'

s = S(540, 'Marshalling cabinet cross wiring from field terminals grouped by area to system terminals grouped by card type')
s.head('Cross Wiring Inside a Marshalling Cabinet', A2)
rect(s, 170, 56, 460, 430, L, A2, 3, 12)
s.t(400, 86, 'Marshalling cabinet', 20, A2, 'bold')
field = ['AI', 'DI', 'AI', 'DI', 'AI', 'DI']
sysl = ['AI', 'AI', 'AI', 'DI', 'DI', 'DI']
fy = [110 + 46 * i for i in range(6)]
for i in range(6):
    c = AI_C if field[i] == 'AI' else DI_C
    rect(s, 200, fy[i], 50, 32, '#ffffff', c, 2.5, 4); s.t(225, fy[i] + 23, field[i], 17, c, 'bold')
    c2 = AI_C if sysl[i] == 'AI' else DI_C
    rect(s, 550, fy[i], 50, 32, '#ffffff', c2, 2.5, 4); s.t(575, fy[i] + 23, sysl[i], 17, c2, 'bold')
mp = {0: 0, 1: 3, 2: 1, 3: 4, 4: 2, 5: 5}
for f, t in mp.items():
    c = AI_C if field[f] == 'AI' else DI_C
    s.ln(250, fy[f] + 16, 550, fy[t] + 16, c, 2.5)
s.t(400, 405, 'Cross wired to the right channel', 17, A2, 'bold')
s.box(190, 422, 200, 44, ['IS barriers'], '#ffffff', A, size=17, bold_first=False)
s.box(410, 422, 200, 44, ['Interposing relays'], '#ffffff', A, size=17, bold_first=False)
s.box(20, 116, 130, 110, ['JB area 1', 'multipair'], '#ffffff', A2, size=17)
s.box(20, 254, 130, 110, ['JB area 2', 'multipair'], '#ffffff', A2, size=17)
for i in range(3): s.ln(150, 171, 200, fy[i] + 16, '#374151', 2)
for i in range(3, 6): s.ln(150, 309, 200, fy[i] + 16, '#374151', 2)
s.box(660, 110, 120, 124, ['AI card'], '#dbeafe', AI_C, size=18)
s.box(660, 248, 120, 124, ['DI card'], '#ffedd5', DI_C, size=18)
for i in range(6): s.ln(600, fy[i] + 16, 660, fy[i] + 16, AI_C if i < 3 else DI_C, 2.5)
s.t(20, 515, 'Field side: grouped by plant area', 17, A2, 'bold', 'start')
s.t(780, 515, 'System side: grouped by card type', 17, A2, 'bold', 'end')
fig(slug, FK + '-cross-wiring-diagram',
    'marshalling cabinet cross wiring diagram from junction boxes to AI and DI cards',
    CAP + 'of a marshalling cabinet: field cores arrive by plant area, cross wiring regroups them by signal type, and system cables run to AI and DI cards.',
    'What Is a Marshalling Cabinet?', s.svg())

s = S(590, 'Signal flow from a field instrument through the marshalling panel to the IO card with loop test check')
s.head('Signal Flow Through the Panel', A2)
flow = [['Field instrument', '4 to 20 mA or contact signal'], ['Junction box', 'local terminals by area'],
        ['Multipair cable', '16 or 24 pairs to control room'], ['Marshalling terminals', 'cross wired to the right channel'],
        ['System cabinet', 'I/O card in the controller rack']]
for i, ln_ in enumerate(flow):
    y = 54 + i * 76
    s.box(160, y, 380, 58, ln_, A if i == 3 else (L if i < 3 else '#ffffff'), A2, '#ffffff' if i == 3 else '#1a2b4a', size=17)
    if i < 4: s.ar(350, y + 58, 350, y + 74, A2)
s.ln(140, 56, 140, 262, A2, 3); s.t(70, 150, 'Field', 18, A2, 'bold'); s.t(70, 174, 'wiring', 18, A2, 'bold')
s.ln(140, 284, 140, 416, A, 3); s.t(70, 342, 'System', 18, A, 'bold'); s.t(70, 366, 'wiring', 18, A, 'bold')
s.t(560, 278, 'Isolators, IS barriers', 17, GREY, 'normal', 'start')
s.t(560, 300, 'and interposing relays', 17, GREY, 'normal', 'start')
s.t(560, 322, 'sit here', 17, GREY, 'normal', 'start')
s.ar(350, 416, 350, 458, A2)
s.dia(350, 510, 280, 100, ['Loop test', 'end to end OK?'], '#dcfce7', A2)
s.pl([(490, 510), (560, 510)], A2); s.t(525, 500, 'Yes', 18, A, 'bold')
s.box(562, 482, 210, 56, ['Loop accepted'], A, A2, '#ffffff', size=18)
s.pl([(210, 510), (190, 510)], A2); s.t(205, 492, 'No', 18, RED, 'bold')
s.box(20, 476, 168, 68, ['Trace using', 'terminal tags'], '#ffffff', RED, size=17, bold_first=False)
fig(slug, FK + '-signal-flow-flowchart',
    'marshalling cabinet signal flow flowchart from field instrument to IO card and loop test',
    CAP + 'of the signal path from field instrument, junction box and multipair cable to the marshalling terminals and system cabinet, checked by an end to end loop test.',
    'Signal Flow Through the Panel', s.svg())

s = S(510, 'Marshalling cabinet sizing formula with the 300 analog input example')
s.head('Sizing Example: 300 AI With 20% Spare', A2)
s.box(40, 54, 720, 110, ['Channels with spare = I/O count × (1 + spare %)', 'Cards = ceiling(Channels ÷ Channels per card)',
                         'Multipair cables = ceiling(Channels ÷ Pairs per cable)'], L, A, size=18, bold_first=False)
for i, (big, unit, calc) in enumerate([('360', 'channels', '300 × 1.2'), ('23', 'cards', '360 ÷ 16, round up'),
                                        ('15', 'multipair cables', '360 ÷ 24 pairs')]):
    x = 30 + i * 255
    rect(s, x, 190, 230, 170, '#ffffff', A, 2.5, 12)
    s.t(x + 115, 250, big, 44, A, 'bold')
    s.t(x + 115, 290, unit, 19, A2, 'bold')
    s.t(x + 115, 330, calc, 18, GREY)
s.box(30, 390, 355, 90, ['20% spare', 'terminals, channels, pairs'], A, A2, '#ffffff', size=18)
s.box(415, 390, 355, 90, ['30% spare', '24 V DC supply capacity'], L, A, size=18)
fig(slug, FK + '-sizing-infographic',
    'marshalling cabinet sizing infographic: 360 channels, 23 cards and 15 multipair cables',
    CAP + 'of the sizing formula worked for 300 analog inputs with 20 percent spare: 360 channels, 23 cards of 16 channels and 15 cables of 24 pairs.',
    'Sizing Formula', s.svg())

# ================= 5. Meter prover =================
slug = 'meter-prover-flow-meter-proving'; FK = 'meter-prover'
A, A2, L = '#0e7490', '#164e63', '#ecfeff'

s = S(540, 'Displacement meter prover in series with a flow meter, detector switches and flow computer')
s.head('Meter and Displacement Prover in Series', A2)
rect(s, 10, 315, 780, 30, '#e5e7eb', '#374151', 2, 0)
rect(s, 300, 298, 450, 64, L, A2, 3, 10)
s.box(100, 300, 120, 60, ['Meter'], A, A2, '#ffffff', size=18)
s.ar(30, 330, 92, 330, '#1a2b4a', 3); s.t(52, 304, 'Flow', 17, A2, 'bold')
circ(s, 360, 330, 24, A2, A2); s.ar(388, 330, 418, 330, '#1a2b4a', 3)
s.t(360, 392, 'Sphere', 17, A2, 'bold')
for x, d in [(440, 'D1'), (680, 'D2')]:
    rect(s, x - 12, 272, 24, 26, '#fbbf24', '#92400e', 2, 3)
dbl(s, 440, 392, 680, 392, A2)
s.t(560, 420, 'Calibrated base volume', 17, A2, 'bold')
s.ar(752, 330, 785, 330, '#1a2b4a', 3)
s.box(300, 60, 300, 90, ['Flow computer', 'pulses ÷ K, corrections, MF'], A, A2, '#ffffff', size=18)
s.pl([(160, 300), (160, 105), (298, 105)], A2, 2.5, True, '7 5')
s.t(150, 200, 'Meter', 17, A2, 'bold', 'end'); s.t(150, 222, 'pulses', 17, A2, 'bold', 'end')
s.ar(440, 272, 440, 152, A2, 2.5, '7 5')
s.t(452, 210, 'D1 starts count', 17, A2, 'bold', 'start')
s.pl([(680, 272), (680, 105), (602, 105)], A2, 2.5, True, '7 5')
s.t(668, 210, 'D2 stops', 17, A2, 'bold', 'end')
s.t(668, 232, 'count', 17, A2, 'bold', 'end')
s.t(400, 470, 'Same product, pressure and temperature pass both', 17, GREY)
s.t(400, 500, 'Pipe prover: at least 10,000 whole meter pulses per pass', 17, A2, 'bold')
fig(slug, FK + '-displacement-diagram',
    'meter prover diagram with flow meter, sphere, D1 and D2 detector switches and flow computer',
    CAP + 'of a displacement meter prover in series with the meter: the sphere trips detector D1 to start and D2 to stop the pulse count over the base volume.',
    'How a Displacement Meter Prover Measures Volume', s.svg())

s = S(590, 'Meter proving procedure flowchart with repeatability check from API MPMS 4.8')
s.head('Meter Proving Procedure', A2)
pb = [(56, ['Stabilise flow', 'steady pressure and temperature']), (136, ['Check seals', 'double block and bleed check']),
      (216, ['Run passes', 'consecutive runs, same flow'])]
for y, lines in pb:
    s.box(130, y, 340, 60, lines, L, A, size=17)
s.ar(300, 116, 300, 134, A2); s.ar(300, 196, 300, 214, A2); s.ar(300, 276, 300, 288, A2)
s.dia(300, 345, 320, 110, ['Repeatability', 'band within limit?'], '#cffafe', A2)
s.ar(300, 400, 300, 418, A2); s.t(318, 414, 'Yes', 18, A, 'bold', 'start')
s.box(130, 420, 340, 60, ['Apply factor', 'average runs into flow computer'], A, A2, '#ffffff', size=17)
s.ar(300, 480, 300, 498, A2)
s.box(130, 500, 340, 60, ['Record and sign', 'witness signatures, both parties'], L, A, size=17)
s.ar(460, 345, 518, 345, A2); s.t(489, 335, 'No', 18, RED, 'bold')
s.box(520, 315, 250, 60, ['Reject the set', 'find the cause'], '#fee2e2', RED, size=17)
s.pl([(645, 315), (645, 246), (472, 246)], RED, 2.5); s.t(655, 280, 'repeat', 17, RED, 'normal', 'start')
s.box(520, 420, 250, 140, ['API MPMS 4.8 bands', '5 runs: 0.05%', '10 runs: 0.12%', '20 runs: 0.22%'], '#ffffff', A2, size=18)
fig(slug, FK + '-procedure-flowchart',
    'meter prover procedure flowchart with repeatability band check and API MPMS 4.8 limits',
    CAP + 'of the proving steps: stabilise flow, check seals, run passes, test repeatability against the API MPMS 4.8 band, then apply the meter factor and record.',
    'Step by Step Meter Prover Procedure', s.svg())

s = S(560, 'Meter factor worked example from the article')
s.head('Meter Factor Worked Example', A2)
rect(s, 30, 56, 350, 236, L, A, 2.5, 14)
s.t(205, 90, 'Prover side', 21, A2, 'bold')
for i, tx in enumerate(['Base volume 1000 L', '× prover corrections 0.9985', '= 998.5 L']):
    s.t(205, 140 + i * 50, tx, 19, A2 if i == 2 else '#1a2b4a', 'bold' if i == 2 else 'normal')
rect(s, 420, 56, 350, 236, '#ffffff', A, 2.5, 14)
s.t(595, 90, 'Meter side', 21, A2, 'bold')
for i, tx in enumerate(['50,120 pulses ÷ 50 per L', '= 1002.4 L × 0.9990', '= 1001.40 L']):
    s.t(595, 140 + i * 50, tx, 19, A2 if i == 2 else '#1a2b4a', 'bold' if i == 2 else 'normal')
s.ar(205, 292, 300, 326, A2); s.ar(595, 292, 500, 326, A2)
s.box(170, 328, 460, 110, ['MF = 998.5 ÷ 1001.40 = 0.9971', 'meter reads high by 0.29%'], A, A2, '#ffffff', size=21)
s.box(60, 466, 320, 70, ['MF above 1', 'meter reads low'], '#ffffff', A2, size=18)
s.box(420, 466, 320, 70, ['MF below 1', 'meter reads high'], L, A2, size=18)
fig(slug, FK + '-meter-factor-infographic',
    'meter prover meter factor example: 998.5 L prover volume over 1001.40 L meter volume',
    CAP + 'of the meter factor example: corrected prover volume 998.5 L divided by corrected meter volume 1001.40 L gives 0.9971, so the meter reads high.',
    'Meter Prover and Meter Factor Formula', s.svg())

# ================= 6. Motor nameplate =================
slug = 'motor-nameplate-details-explained'; FK = 'motor-nameplate'
A, A2, L = '#b45309', '#78350f', '#fffbeb'

s = S(510, 'Sample 11 kW four pole induction motor nameplate with each field labelled')
s.head('Reading a Sample Motor Nameplate', A2)
rect(s, 60, 54, 680, 400, '#f3f4f6', '#6b7280', 4, 14)
for x, y in [(80, 74), (720, 74), (80, 434), (720, 434)]: circ(s, x, y, 7, '#d1d5db', '#6b7280')
s.t(400, 92, '3 PHASE INDUCTION MOTOR', 20, '#1f2937', 'bold')
cells = [('Output', '11 kW, 15 HP'), ('Voltage', '415 V Δ'), ('Current', '20.5 A'), ('Frequency', '50 Hz'),
         ('Speed', '1460 rpm'), ('Power factor', 'cos φ 0.85'), ('Efficiency', '91.4 %, IE3'), ('Insulation', 'Class F'),
         ('Duty', 'S1'), ('Enclosure', 'IP55'), ('Frame', '160M'), ('Ambient', '40 °C'),
         ('DE bearing', '6309 2Z C3'), ('NDE bearing', '6209 2Z C3')]
for i, (lab, val) in enumerate(cells):
    x = 90 if i % 2 == 0 else 410; y = 110 + (i // 2) * 46
    rect(s, x, y, 300, 40, '#ffffff' if (i // 2) % 2 else L, '#9ca3af', 1.5, 4)
    s.t(x + 12, y + 27, lab, 17, GREY, 'normal', 'start')
    s.t(x + 288, y + 27, val, 19, '#1a2b4a', 'bold', 'end')
s.t(400, 484, 'Read the output first: kW is shaft power, not electrical input', 17, A2, 'bold')
fig(slug, FK + '-sample-diagram',
    'motor nameplate sample for an 11 kW 415 V 1460 rpm IE3 induction motor',
    CAP + 'of a sample 11 kW, 4 pole, 415 V delta motor nameplate with current, speed, power factor, efficiency, insulation, duty, IP, frame and bearings.',
    'Reading a Sample Motor Nameplate', s.svg())

s = S(590, 'Flowchart for using motor nameplate data in the field')
s.head('Using Nameplate Data in the Field', A2)
s.box(120, 54, 360, 62, ['Read the plate', 'kW, V, A, rpm, PF, efficiency'], L, A, size=17)
s.ar(300, 116, 300, 134, A2)
s.box(120, 136, 360, 62, ['Check supply', 'voltage, frequency, star or delta'], L, A, size=17)
s.ar(300, 198, 300, 218, A2)
s.dia(300, 270, 300, 100, ['Matches the', 'nameplate?'], '#fef3c7', A2)
s.ar(450, 270, 538, 270, A2); s.t(492, 260, 'No', 18, RED, 'bold')
s.box(540, 240, 230, 62, ['Correct supply', 'or terminal connection'], '#fee2e2', RED, size=17)
s.pl([(655, 240), (655, 167), (482, 167)], RED)
s.ar(300, 320, 300, 338, A2); s.t(318, 334, 'Yes', 18, A, 'bold', 'start')
s.box(120, 340, 360, 62, ['Size protection', 'overload near FLC, select breaker'], '#ffffff', A, size=17)
s.ar(300, 402, 300, 418, A2)
s.box(120, 420, 360, 62, ['Size cable', 'use FLC with derating factors'], '#ffffff', A, size=17)
s.ar(300, 482, 300, 498, A2)
s.box(120, 500, 360, 62, ['Commission', 'measure current, compare to plate'], A, A2, '#ffffff', size=17)
s.box(530, 380, 240, 150, ['Also check', 'duty type suits starts', 'IP suits the location', 'ambient and altitude'], '#ffffff', A2, size=17)
fig(slug, FK + '-field-use-flowchart',
    'motor nameplate field use flowchart from reading the plate to commissioning checks',
    CAP + 'of how to use a motor nameplate in the field: read the plate, check supply and connection, size protection and cable, then compare running current.',
    'How to Use a Motor Nameplate in the Field', s.svg())

s = S(540, 'Synchronous speed, slip, input power and current worked from the sample nameplate')
s.head('Nameplate Calculations: 11 kW, 4 Pole Motor', A2)
calc = [('Ns = 120 × f ÷ P', '120 × 50 ÷ 4', '1500 rpm'),
        ('Slip = (Ns − N) ÷ Ns × 100', '(1500 − 1460) ÷ 1500 × 100', '2.67 %'),
        ('Input = Output ÷ Efficiency', '11 ÷ 0.914', '12.04 kW'),
        ('I = Input × 1000 ÷ (√3 × V × PF)', '12035 ÷ (1.732 × 415 × 0.85)', '19.7 A')]
for i, (f, sub, r) in enumerate(calc):
    y = 54 + i * 80
    s.box(30, y, 500, 68, [f, sub], L if i % 2 == 0 else '#ffffff', A, size=18)
    s.ar(532, y + 34, 560, y + 34, A2)
    s.box(562, y, 208, 68, [r], A, A2, '#ffffff', size=22)
s.t(400, 397, 'Plate shows 20.5 A: rounded PF, efficiency and tolerance', 17, GREY)
for i, (pl, rpm) in enumerate([('2 pole', '2900 rpm'), ('4 pole', '1450 rpm'), ('6 pole', '960 rpm'), ('8 pole', '720 rpm')]):
    s.box(30 + i * 190, 420, 170, 80, [pl, 'near ' + rpm], A if i == 1 else '#ffffff', A2, '#ffffff' if i == 1 else '#1a2b4a', size=18)
s.t(400, 528, 'Rated rpm at 50 Hz reveals the pole count', 17, A2, 'bold')
fig(slug, FK + '-slip-current-infographic',
    'motor nameplate calculation card for synchronous speed, slip, input kW and full load current',
    CAP + 'of the sample plate calculations: 1500 rpm synchronous speed, 2.67 percent slip, 12.04 kW input and 19.7 A against 20.5 A on the plate.',
    'Speed, Slip and Synchronous Speed', s.svg())

# ================= 7. Op amp integrator =================
slug = 'op-amp-integrator-differentiator'; FK = 'op-amp-integrator'
A, A2, L = '#be185d', '#831843', '#fdf2f8'

def opamp(s, x0, y0):
    s.raw(f'<polygon points="{x0},{y0-50} {x0},{y0+50} {x0+90},{y0}" fill="#ffffff" stroke="#1a2b4a" stroke-width="2.5"/>')
    s.t(x0 + 14, y0 - 19, '−', 22, '#1a2b4a', 'bold'); s.t(x0 + 14, y0 + 33, '+', 22, '#1a2b4a', 'bold')

def gnd(s, x, g):
    s.ln(x - 14, g, x + 14, g, '#1a2b4a', 2.5); s.ln(x - 9, g + 6, x + 9, g + 6, '#1a2b4a', 2.5); s.ln(x - 4, g + 12, x + 4, g + 12, '#1a2b4a', 2.5)

def res_h(s, x, y, w=60): rect(s, x, y - 9, w, 18, '#ffffff', A2, 2.5, 2)
def cap_v(s, x, y, c=A2):
    s.ln(x, y - 16, x, y + 16, c, 3.5); s.ln(x + 12, y - 16, x + 12, y + 16, c, 3.5)

s = S(480, 'Op amp integrator and differentiator circuit diagrams')
s.head('Integrator vs Differentiator Circuits', A2)
for k, ox in enumerate((20, 410)):
    rect(s, ox, 54, 370, 400, L if k == 0 else '#ffffff', A, 2.5, 12)
    x0, y0 = ox + 170, 272
    s.t(ox + 185, 86, 'Integrator' if k == 0 else 'Differentiator', 21, A2, 'bold')
    s.t(ox + 185, 112, 'C in feedback, R at input' if k == 0 else 'R in feedback, C at input', 17, GREY)
    s.t(ox + 20, y0 - 37, 'Vin', 18, A2, 'bold', 'start')
    yi = y0 - 25
    if k == 0:
        s.ln(ox + 10, yi, ox + 60, yi); res_h(s, ox + 60, yi); s.ln(ox + 120, yi, x0, yi)
        s.t(ox + 90, y0 - 38, 'R', 18, A2, 'bold')
    else:
        s.ln(ox + 10, yi, ox + 84, yi); cap_v(s, ox + 84, yi); s.ln(ox + 96, yi, x0, yi)
        s.t(ox + 90, y0 - 50, 'C', 18, A2, 'bold')
    nx = ox + 150
    s.ln(nx, yi, nx, y0 - 110); s.ln(x0 + 130, y0 - 110, x0 + 130, y0)
    if k == 0:
        s.ln(nx, y0 - 110, x0 + 50, y0 - 110); cap_v(s, x0 + 50, y0 - 110); s.ln(x0 + 62, y0 - 110, x0 + 130, y0 - 110)
        s.t(x0 + 56, y0 - 134, 'C', 18, A2, 'bold')
    else:
        s.ln(nx, y0 - 110, x0 + 26, y0 - 110); res_h(s, x0 + 26, y0 - 110); s.ln(x0 + 86, y0 - 110, x0 + 130, y0 - 110)
        s.t(x0 + 56, y0 - 126, 'R', 18, A2, 'bold')
    opamp(s, x0, y0)
    s.ln(x0, y0 + 25, nx, y0 + 25); s.ln(nx, y0 + 25, nx, y0 + 60); gnd(s, nx, y0 + 60)
    s.ln(x0 + 90, y0, ox + 355, y0)
    s.raw(f'<circle cx="{x0 + 130}" cy="{y0}" r="4" fill="#1a2b4a"/><circle cx="{nx}" cy="{yi}" r="4" fill="#1a2b4a"/>')
    s.t(ox + 355, y0 - 12, 'Vout', 18, A2, 'bold', 'end')
    s.t(ox + 185, 388, 'Vout = −(1 ÷ RC) ∫ Vin dt' if k == 0 else 'Vout = −R × C × dVin ÷ dt', 19, A2, 'bold')
    s.t(ox + 185, 414, 'Square in, triangle out' if k == 0 else 'Triangle in, square out', 17, GREY)
    s.t(ox + 185, 438, 'Gain falls with frequency' if k == 0 else 'Gain rises with frequency', 17, GREY)
fig(slug, FK + '-circuit-diagram',
    'op amp integrator and differentiator circuit diagrams with R and C positions swapped',
    CAP + 'of the inverting op amp integrator with C in feedback and the differentiator with C at the input, with their output formulas.',
    'What Is an Op Amp Integrator?', s.svg())

s = S(600, 'Flowchart of how the integrator output builds up and how drift is fixed')
s.head('How the Integrator Output Builds Up', A2)
ib = [['Input voltage', 'applied through resistor R'], ['Constant current', 'I = Vin ÷ R into virtual ground'],
      ['Capacitor charges', 'voltage rises as current flows'], ['Output ramps', 'opposite polarity to the input']]
for i, lines in enumerate(ib):
    y = 54 + i * 78
    s.box(90, y, 360, 60, lines, L if i % 2 == 0 else '#ffffff', A, size=17)
    s.ar(270, y + 60, 270, y + 76 if i < 3 else y + 84, A2)
s.dia(270, 422, 320, 100, ['DC input or', 'offset present?'], '#fce7f3', A2)
s.ar(430, 422, 498, 422, A2); s.t(462, 412, 'No', 18, A, 'bold')
s.box(500, 392, 270, 60, ['AC signal', 'integrates correctly'], '#ffffff', A, size=17)
s.ar(270, 472, 270, 498, A2); s.t(288, 492, 'Yes', 18, RED, 'bold', 'start')
s.box(90, 500, 360, 60, ['Saturation', 'output reaches a supply rail'], '#fee2e2', RED, size=17)
s.ar(450, 530, 498, 530, A2)
s.box(500, 495, 270, 70, ['Fix: resistor across C', 'or a reset switch'], A, A2, '#ffffff', size=17)
fig(slug, FK + '-output-flowchart',
    'op amp integrator output flowchart from input current to ramp, saturation and drift fixes',
    CAP + 'of how the integrator output builds up: input current charges C, the output ramps, and any DC offset drives it to a rail unless fixed.',
    'How the Integrator Output Builds Up', s.svg())

s = S(540, 'Integrator and differentiator waveforms with worked examples')
s.head('Waveforms and Worked Examples', A2)
s.t(156, 80, 'Square wave in', 17, GREY, 'bold'); s.t(644, 80, 'Triangle out, inverted', 17, A2, 'bold')
xs = [30 + 63 * i for i in range(5)]
sq = [(xs[0], 100), (xs[1], 100), (xs[1], 160), (xs[2], 160), (xs[2], 100), (xs[3], 100), (xs[3], 160), (xs[4], 160)]
s.pl(sq, '#1a2b4a', 3, False)
s.ar(288, 130, 328, 130, A2)
s.box(330, 108, 150, 44, ['Integrator'], A, A2, '#ffffff', size=18)
s.ar(482, 130, 514, 130, A2)
xo = [518 + 63 * i for i in range(5)]
s.pl([(xo[0], 100), (xo[1], 160), (xo[2], 100), (xo[3], 160), (xo[4], 100)], A, 3, False)
s.t(156, 200, 'Triangle wave in', 17, GREY, 'bold'); s.t(644, 200, 'Square out, inverted', 17, A2, 'bold')
s.pl([(xs[0], 290), (xs[1], 220), (xs[2], 290), (xs[3], 220), (xs[4], 290)], '#1a2b4a', 3, False)
s.ar(288, 255, 328, 255, A2)
s.box(330, 233, 150, 44, ['Differentiator'], A, A2, '#ffffff', size=17)
s.ar(482, 255, 514, 255, A2)
s.pl([(xo[0], 290), (xo[1], 290), (xo[1], 220), (xo[2], 220), (xo[2], 290), (xo[3], 290), (xo[3], 220), (xo[4], 220)], A, 3, False)
cards = [['Integrator ramp', '1 V, 10 kΩ, 1 µF', 'for 5 ms', '= 0.5 V fall'],
         ['Differentiator', '1 V per ms ramp', '10 kΩ, 0.1 µF', '= 1 V, inverted'],
         ['Unity gain', '1 ÷ (2π R C)', '10 kΩ, 10 nF', '≈ 1.6 kHz']]
for i, c in enumerate(cards):
    s.box(30 + i * 253, 320, 235, 190, c, L if i != 1 else '#ffffff', A, size=19)
fig(slug, FK + '-waveforms-infographic',
    'op amp integrator waveforms: square to triangle, triangle to square, with worked examples',
    CAP + 'of integrator and differentiator waveforms and the worked examples: 0.5 V ramp in 5 ms, 1 V differentiator output and 1.6 kHz unity gain.',
    'Integrator and Differentiator Formulas', s.svg())

# ================= 8. pH meter calibration =================
slug = 'ph-meter-calibration-buffers'; FK = 'ph-meter-calibration'
A, A2, L = '#4d7c0f', '#365314', '#f7fee7'

s = S(510, 'pH meter with glass electrode and temperature probe in pH 7 buffer beside pH 4 and pH 10 buffers')
s.head('pH Meter Calibration Setup With 3 Buffers', A2)
s.box(520, 60, 250, 90, ['pH meter', 'mV to pH, slope, offset'], A, A2, '#ffffff', size=18)
for cx, liq, a, b, c in [(150, '#fecaca', 'pH 4.01', 'phthalate', 'open life 4 to 8 weeks'),
                          (400, '#bbf7d0', 'pH 7.00', 'phosphate', 'sets offset, first point'),
                          (650, '#bfdbfe', 'pH 10.01', 'carbonate', 'absorbs CO2, 1 to 2 weeks')]:
    rect(s, cx - 68, 300, 136, 100, liq, liq, 0, 0)
    s.pl([(cx - 70, 240), (cx - 70, 400), (cx + 70, 400), (cx + 70, 240)], '#374151', 3, False)
    s.t(cx, 432, a, 19, A2, 'bold'); s.t(cx, 456, b, 17, '#1a2b4a'); s.t(cx, 480, c, 17, GREY)
rect(s, 384, 120, 22, 220, '#e5e7eb', '#374151', 2, 4)
circ(s, 395, 346, 14, '#e0f2fe', '#374151')
rect(s, 424, 160, 8, 190, '#374151', '#374151', 1, 2)
s.pl([(395, 120), (395, 100), (518, 100)], '#374151', 2.5, False)
s.pl([(428, 160), (428, 130), (518, 130)], '#374151', 2.5, False)
s.t(374, 180, 'Glass', 17, A2, 'bold', 'end'); s.t(374, 202, 'electrode', 17, A2, 'bold', 'end')
s.t(442, 220, 'Temperature', 17, A2, 'bold', 'start'); s.t(442, 242, 'probe (ATC)', 17, A2, 'bold', 'start')
fig(slug, FK + '-buffer-setup-diagram',
    'pH meter calibration setup with electrode, ATC probe and pH 4.01, 7.00 and 10.01 buffers',
    CAP + 'of the calibration setup: glass electrode and temperature probe in pH 7.00 first, with pH 4.01 phthalate and pH 10.01 carbonate buffers beside.',
    'Buffer Solutions: pH 4, 7 and 10', s.svg())

s = S(540, 'Eight step pH meter calibration flowchart with slope and offset check')
s.head('8 Step pH Meter Calibration', A2)
r1 = [['1 Inspect', 'bulb, junction'], ['2 Fresh buffers', 'clean beakers'], ['3 Rinse, blot', 'never wipe'], ['4 pH 7 first', 'wait for stable']]
for i, lines in enumerate(r1):
    s.box(30 + i * 192, 56, 172, 70, lines, L, A, size=17)
    if i < 3: s.ar(202 + i * 192, 91, 220 + i * 192, 91, A2)
s.ar(692, 126, 692, 168, A2)
s.box(606, 170, 172, 70, ['5 Second buffer', 'pH 4 or pH 10'], '#ffffff', A, size=17)
s.ar(606, 205, 588, 205, A2)
s.box(414, 170, 172, 70, ['6 Third buffer', 'wide range work'], '#ffffff', A, size=17)
s.pl([(414, 205), (200, 205), (200, 273)], A2)
s.dia(200, 330, 320, 110, ['7 Slope 95 to 103%,', 'offset within ±30 mV?'], '#ecfccb', A2, size=17)
s.ar(200, 385, 200, 428, A2); s.t(218, 412, 'Yes', 18, A, 'bold', 'start')
s.box(40, 430, 320, 80, ['8 Record results', 'in the calibration log'], A, A2, '#ffffff', size=18)
s.ar(360, 330, 430, 330, A2); s.t(395, 320, 'No', 18, RED, 'bold')
s.box(432, 290, 340, 90, ['Clean or replace', 'electrode, then recalibrate'], '#fee2e2', RED, size=18)
s.t(602, 430, 'Ideal: 59.16 mV per pH at 25 °C', 17, A2, 'bold')
s.t(602, 456, 'pH at 0 mV: 6.8 to 7.2', 17, GREY)
fig(slug, FK + '-steps-flowchart',
    'pH meter calibration flowchart with eight steps and a slope and offset acceptance check',
    CAP + 'of the eight calibration steps, from electrode inspection and pH 7 first to slope and offset acceptance and recording the results.',
    '8 Simple pH Meter Calibration Steps', s.svg())

s = S(530, 'Two point calibration line in mV against pH with slope, offset and sample reading')
s.head('Slope and Offset From Two Buffers', A2)
def X(ph): return 90 + (ph - 3) * 47.5
def Y(mv): return 270 - mv * 0.76
s.ln(90, 80, 90, 460, '#1a2b4a', 2.5); s.ln(90, 460, 470, 460, '#1a2b4a', 2.5)
s.ln(90, Y(0), 470, Y(0), '#9ca3af', 1.5, '4 4')
for ph in (4, 7, 10): s.ln(X(ph), 460, X(ph), 466, '#1a2b4a', 2); s.t(X(ph), 486, str(ph), 17, GREY)
for mv, lab in [(200, '200'), (0, '0'), (-200, '−200')]: s.t(82, Y(mv) + 6, lab, 17, GREY, 'normal', 'end')
s.t(280, 516, 'pH', 18, A2, 'bold'); s.t(110, 76, 'mV', 18, A2, 'bold', 'start')
s.ln(X(3), Y(59.16 * 4), X(11), Y(-59.16 * 4), '#9ca3af', 2.5, '8 5')
s.ln(X(3), Y(3 + 57.19 * 4), X(11), Y(3 - 57.19 * 4), A, 3.5)
pH_s = 7 - (100 - 3) / 57.19
s.ln(90, Y(100), X(pH_s), Y(100), RED, 2, '3 4'); s.ln(X(pH_s), Y(100), X(pH_s), 460, RED, 2, '3 4')
s.t(X(pH_s), 486, '5.30', 17, RED, 'bold'); s.t(82, Y(100) + 6, '100', 17, RED, 'bold', 'end')
for ph, mv, c in [(4.01, 174, A2), (7.0, 3, A2), (pH_s, 100, RED)]: circ(s, X(ph), Y(mv), 7, c, '#ffffff')
s.t(X(4.01) + 14, Y(174) - 8, '174 mV', 17, A2, 'bold', 'start')
s.t(X(7) + 14, Y(3) - 10, '3 mV', 17, A2, 'bold', 'start')
s.ln(330, 110, 370, 110, A, 3.5); s.t(378, 116, 'Measured', 17, A2, 'normal', 'start')
s.ln(330, 140, 370, 140, '#9ca3af', 2.5, '8 5'); s.t(378, 146, 'Ideal', 17, GREY, 'normal', 'start')
cards = [['Slope', '171 ÷ 2.99 = 57.19 mV per pH'], ['Slope %', '57.19 ÷ 59.16 = 96.7%'],
         ['Offset', '3.0 mV at pH 7'], ['Sample at 100 mV', 'pH = 7 − 97 ÷ 57.19 = 5.30']]
for i, c in enumerate(cards):
    s.box(500, 70 + i * 100, 280, 84, c, L if i % 2 == 0 else '#ffffff', A, size=17)
fig(slug, FK + '-slope-offset-infographic',
    'pH meter calibration slope and offset graph with pH 4.01 and pH 7.00 buffer readings',
    CAP + 'of the worked example: 3 mV at pH 7.00 and 174 mV at pH 4.01 give a 57.19 mV per pH slope, 96.7 percent, and a sample of pH 5.30.',
    'Slope and Offset Calculation', s.svg())

# ================= 9. Pressure snubber =================
slug = 'pressure-snubber-working-principle-types-selection'; FK = 'pressure-snubber'
A, A2, L = '#1d4ed8', '#1e3a8a', '#eff6ff'

s = S(540, 'Cross sections of porous, piston and fixed orifice pressure snubbers between process and gauge')
s.head('Pressure Snubber Types in Cross Section', A2)
for k, (ox, title, d1, d2) in enumerate([(20, 'Porous', 'excellent damping', 'plugs in dirty fluid'),
                                         (280, 'Piston', 'fast static response', 'orifice changeable'),
                                         (540, 'Fixed orifice', 'no moving parts', 'simple, reliable')]):
    cx = ox + 120
    circ(s, cx, 96, 36, '#ffffff', '#374151', 3)
    s.ln(cx, 96, cx + 22, 76, RED, 3); circ(s, cx, 96, 4, '#374151', '#374151')
    rect(s, cx - 8, 132, 16, 30, '#d1d5db', '#374151', 2, 0)
    rect(s, cx - 50, 160, 100, 200, L, A2, 3, 6)
    if k == 0:
        rect(s, cx - 48, 236, 96, 40, '#9ca3af', '#4b5563', 1.5, 0)
        for i in range(9):
            for j in range(3): circ(s, cx - 42 + i * 10.5, 244 + j * 12, 2.5, '#ffffff', '#ffffff', 0)
        s.t(cx + 58, 250, 'sintered', 17, A2, 'bold', 'start'); s.t(cx + 58, 272, 'disc', 17, A2, 'bold', 'start')
    elif k == 1:
        rect(s, cx - 30, 220, 60, 34, '#93c5fd', A2, 2, 3)
        s.ln(cx, 220, cx, 254, '#ffffff', 3)
        s.pl([(cx, 256), (cx - 14, 266), (cx + 14, 278), (cx - 14, 290), (cx + 14, 302), (cx - 14, 314), (cx, 324)], A2, 2.5, False)
        s.t(cx + 58, 250, 'spring', 17, A2, 'bold', 'start'); s.t(cx + 58, 272, 'piston', 17, A2, 'bold', 'start')
    else:
        rect(s, cx - 48, 252, 44, 12, A2, A2, 1, 0); rect(s, cx + 4, 252, 44, 12, A2, A2, 1, 0)
        s.t(cx + 58, 250, 'drilled', 17, A2, 'bold', 'start'); s.t(cx + 58, 272, 'orifice', 17, A2, 'bold', 'start')
    s.ar(cx, 398, cx, 364, '#1a2b4a', 3)
    s.t(cx, 428, title, 20, A2, 'bold'); s.t(cx, 454, d1, 17, '#1a2b4a'); s.t(cx, 478, d2, 17, GREY)
s.t(400, 520, 'Orifice 0.3 to 0.8 mm, 316 SS body, 1/4 NPT is the common connection', 17, A2, 'bold')
fig(slug, FK + '-types-diagram',
    'pressure snubber types diagram: porous sintered disc, spring piston and fixed orifice',
    CAP + 'of porous, piston and fixed orifice pressure snubbers fitted between the process and the gauge, with the damping element of each type.',
    'Pressure Snubber Types Explained', s.svg())

s = S(600, 'Pressure snubber selection decision flowchart')
s.head('Pressure Snubber Selection Flow', A2)
s.box(290, 52, 220, 46, ['Select snubber'], A, A2, '#ffffff', size=18)
s.ar(400, 98, 400, 108, A2)
s.dia(400, 160, 340, 100, ['Dirty, viscous or', 'particles over 5 µm?'], '#dbeafe', A2, size=17)
s.pl([(230, 160), (125, 160), (125, 228)], A2); s.t(180, 150, 'Yes', 18, A, 'bold')
s.box(20, 230, 210, 80, ['Piston or fixed', 'orifice, no sintered'], '#ffffff', A, size=17)
s.ar(400, 210, 400, 248, A2); s.t(418, 236, 'No', 18, A2, 'bold', 'start')
s.dia(400, 300, 300, 100, ['Transmitter on', 'a control loop?'], '#dbeafe', A2, size=17)
s.pl([(550, 300), (660, 300), (660, 348)], A2); s.t(600, 290, 'Yes', 18, A, 'bold')
s.box(550, 350, 230, 80, ['Piston type', 'fast static response'], L, A, size=17)
s.ar(400, 350, 400, 368, A2); s.t(418, 366, 'No', 18, A2, 'bold', 'start')
s.box(290, 370, 220, 80, ['Sintered or', 'fixed orifice'], L, A, size=17)
s.ar(125, 310, 125, 478, A2); s.ar(400, 450, 400, 478, A2); s.ar(665, 430, 665, 478, A2)
s.box(40, 480, 720, 100, ['Then specify', 'orifice: liquid 0.3 to 0.5 mm, gas and steam 0.5 to 0.8 mm',
                          'rating at least 1.5 × MAOP, matching thread and material'], A, A2, '#ffffff', size=17)
fig(slug, FK + '-selection-flowchart',
    'pressure snubber selection flowchart by fluid cleanliness, control loop use and orifice size',
    CAP + 'of snubber selection: dirty fluids rule out sintered types, control loop transmitters suit piston snubbers, then orifice size and 1.5 × MAOP rating follow.',
    'Pressure Snubber Selection: 5 Parameters to Specify', s.svg())

s = S(570, 'Pressure spikes damped by a snubber with water hammer and time constant numbers')
s.head('What a Pressure Snubber Removes', A2)
rect(s, 30, 54, 740, 226, '#ffffff', A, 2.5, 12)
s.ln(60, 80, 60, 232, '#1a2b4a', 2); s.ln(60, 232, 750, 232, '#1a2b4a', 2)
pts = []
for i in range(30):
    x = 64 + i * 23.5
    pts.append((round(x, 1), 92 if i % 5 == 2 else (180 if i % 2 else 192)))
s.pl(pts, '#ef4444', 2.5, False)
s.pl([(64, 172), (750, 172)], A, 4, False)
s.ln(80, 258, 120, 258, '#ef4444', 2.5); s.t(128, 264, 'Process side spikes and pulsation', 17, '#1a2b4a', 'normal', 'start')
s.ln(450, 258, 490, 258, A, 4); s.t(498, 264, 'At the gauge, damped', 17, '#1a2b4a', 'normal', 'start')
s.box(30, 300, 360, 200, ['Water hammer spike', 'ΔP = ρ × c × ΔV', '1000 × 1400 × 3', '= 4.2 MPa (42 bar)'], L, A, size=19)
s.box(410, 300, 360, 200, ['Snubber time constant', '0.5 mm orifice, water 20 °C', 'about 0.1 to 0.5 s', 'acts as a low pass filter'], '#ffffff', A, size=19)
s.t(400, 540, 'A snubber protects the gauge from the spike, not the pipe itself', 17, A2, 'bold')
fig(slug, FK + '-damping-infographic',
    'pressure snubber damping infographic with water hammer spike of 42 bar and time constant',
    CAP + 'of snubber damping: process spikes are filtered to a steady gauge reading, with the Joukowski water hammer example of 42 bar and a 0.1 to 0.5 s time constant.',
    'Orifice Pressure Snubber: Response Time Calculation', s.svg())

# ================= 10. Pressure switch wiring =================
slug = 'pressure-switch-wiring-no-nc'; FK = 'pressure-switch-wiring'
A, A2, L = '#0f766e', '#134e4a', '#f0fdfa'

def term(s, x, y, lab, side='up'):
    circ(s, x, y, 7, '#ffffff', '#1a2b4a', 2.5)

s = S(500, 'Fail safe pressure switch wiring to a 24 V DC PLC input for high and low pressure alarms')
s.head('Pressure Switch Wiring to a PLC Input', A2)
for k, ox in enumerate((20, 410)):
    hi = k == 0
    rect(s, ox, 54, 370, 390, L if hi else '#ffffff', A, 2.5, 12)
    s.t(ox + 185, 84, 'High pressure alarm' if hi else 'Low pressure alarm', 20, A2, 'bold')
    s.box(ox + 20, 102, 120, 44, ['+24 V DC'], A, A2, '#ffffff', size=18)
    cx, cy = ox + 80, 230
    nox, noy, ncx, ncy = ox + 200, 190, ox + 200, 270
    s.ln(cx, 146, cx, cy - 7, '#1a2b4a', 2.5)
    for x, y in [(cx, cy), (nox, noy), (ncx, ncy)]: term(s, x, y, '')
    s.t(cx - 14, cy + 6, 'C', 19, A2, 'bold', 'end')
    s.t(nox, noy - 16, 'NO', 18, A2, 'bold'); s.t(ncx, ncy + 30, 'NC', 18, A2, 'bold')
    tx, ty = (ncx, ncy) if hi else (nox, noy)
    ux, uy = (nox, noy) if hi else (ncx, ncy)
    s.ln(cx + 6, cy + (4 if hi else -4), tx - 8, ty + (-3 if hi else 3), RED, 3.5)
    s.pl([(tx + 7, ty), (ox + 300, ty), (ox + 300, 318)], '#1a2b4a', 2.5)
    s.box(ox + 250, 320, 100, 56, ['PLC DI'], '#ffffff', A2, size=18)
    s.t(ux + 16, uy + 6, 'spare', 17, GREY, 'normal', 'start')
    s.t(ox + 185, 404 if True else 0, 'Healthy: C to NC closed' if hi else 'Healthy: C to NO closed', 17, A2, 'bold')
    s.t(ox + 185, 428, 'On high pressure it opens' if hi else 'On low pressure it opens', 17, GREY)
s.t(400, 474, 'Wire the contact that is closed when healthy, so a cut wire also alarms', 17, A2, 'bold')
fig(slug, FK + '-plc-input-diagram',
    'pressure switch wiring diagram to a 24 V DC PLC input with fail safe contacts',
    CAP + 'of fail safe wiring: a high pressure alarm uses C to NC and a low pressure alarm uses C to NO, both closed while the process is healthy.',
    'Pressure Switch Wiring Diagram for PLC Input', s.svg())

s = S(600, 'Flowchart for choosing the fail safe pressure switch contact')
s.head('Choosing the Fail Safe Contact', A2)
s.box(275, 52, 250, 46, ['Pressure switch duty'], A, A2, '#ffffff', size=18)
s.ar(400, 98, 400, 113, A2)
s.dia(400, 165, 340, 100, ['Alarm or trip on', 'high or low pressure?'], '#ccfbf1', A2, size=17)
s.pl([(230, 165), (170, 165), (170, 228)], A2); s.t(200, 155, 'High', 18, A, 'bold')
s.pl([(570, 165), (630, 165), (630, 228)], A2); s.t(600, 155, 'Low', 18, A, 'bold')
s.box(40, 230, 260, 70, ['High switch', 'healthy below setpoint'], L, A, size=17)
s.box(500, 230, 260, 70, ['Low switch', 'healthy above setpoint'], L, A, size=17)
s.ar(170, 300, 170, 328, A2); s.ar(630, 300, 630, 328, A2)
s.box(40, 330, 260, 70, ['Wire C to NC'], A, A2, '#ffffff', size=20)
s.box(500, 330, 260, 70, ['Wire C to NO'], A, A2, '#ffffff', size=20)
s.pl([(170, 400), (170, 425), (400, 425), (400, 448)], A2)
s.pl([(630, 400), (630, 425), (400, 425)], A2, 2.5, False)
s.box(210, 450, 380, 56, ['Configure PLC: 0 means alarm'], '#ffffff', A2, size=18)
s.ar(400, 506, 400, 528, A2)
s.box(210, 530, 380, 56, ['Test with hand pump and gauge'], L, A2, size=18)
fig(slug, FK + '-fail-safe-flowchart',
    'pressure switch wiring flowchart for choosing the fail safe NC or NO contact',
    CAP + 'of fail safe contact choice: high pressure duty uses C to NC, low pressure duty uses C to NO, then a 0 at the PLC means alarm.',
    'Fail Safe Alarm vs Trip Logic', s.svg())

s = S(540, 'High pressure switch setpoint, reset and margin solved example with contact state')
s.head('Setpoint, Reset and Margin: Solved Example', A2)
def Yb(b): return 440 - (b - 4.0) * 134.6
s.ln(80, 70, 80, 440, '#1a2b4a', 2.5); s.ln(80, 440, 520, 440, '#1a2b4a', 2.5)
s.t(90, 78, 'bar', 17, GREY, 'bold', 'start')
s.ln(80, Yb(6.0), 520, Yb(6.0), RED, 2.5, '8 5'); s.t(90, Yb(6.0) - 8, 'Setpoint 6.00 bar', 17, RED, 'bold', 'start')
s.ln(80, Yb(5.5), 520, Yb(5.5), A, 2.5, '8 5'); s.t(90, Yb(5.5) - 8, 'Reset 5.50 bar', 17, A, 'bold', 'start')
s.t(90, Yb(4.8) + 24, 'Operating 4.80 bar', 17, GREY, 'bold', 'start')
s.pl([(80, Yb(4.8)), (180, Yb(4.8)), (280, Yb(6.3)), (330, Yb(6.3)), (430, Yb(4.8)), (520, Yb(4.8))], '#1a2b4a', 3.5, False)
circ(s, 260, Yb(6.0), 7, RED, '#ffffff'); circ(s, 383, Yb(5.5), 7, A, '#ffffff')
s.t(300, Yb(6.3) - 14, 'Trip', 17, RED, 'bold'); s.t(400, Yb(5.5) + 28, 'Reset', 17, A, 'bold', 'start')
for x0, x1, col, lab in [(80, 260, A, 'C to NC closed'), (260, 383, RED, 'open'), (383, 520, A, 'closed')]:
    rect(s, x0, 470, x1 - x0, 40, col, col, 0, 0); s.t((x0 + x1) / 2, 496, lab, 17, '#ffffff', 'bold')
for i, c in enumerate([['Reset', '6.00 − 0.50 = 5.50 bar'], ['Margin', '6.00 − 4.80 = 1.20 bar'],
                       ['Margin %', '1.20 ÷ 6.00 = 20.0%'], ['Fail safe', 'high switch: C to NC']]):
    s.box(550, 60 + i * 110, 230, 90, c, L if i % 2 == 0 else '#ffffff', A, size=18)
fig(slug, FK + '-setpoint-infographic',
    'pressure switch wiring setpoint and reset graph with 6.00 bar trip and 5.50 bar reset',
    CAP + 'of the solved example: a high switch trips at 6.00 bar rising, resets at 5.50 bar falling, and runs at 4.80 bar with a 1.20 bar, 20 percent margin.',
    'Setpoint and Reset Formula With Solved Example', s.svg())

if __name__ == '__main__': main()
