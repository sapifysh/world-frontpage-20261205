#!/usr/bin/env python3
"""World Frontpage v2 - one-image summary of Saturday 5 December 2026.
Same house style and layout as v1 (submitted 5 Dec 10:21 WIB, dev rate
982.080, provisional rank 79 then sliding to 107 by 13:06 WIB as the
board filled). v2 changes are content-only, from the live top 3
(voryxis / rifky-ardi / sage-puffin, read 13:01-13:08 WIB):
- Ukraine all-day power cuts promoted brief -> big-number card
  (a lead in 2 of the top 3); Shiveluch moves card -> brief.
- Three briefs added, three weakest dropped in place (same count):
  Putin-Modi Delhi summit deals; Ukraine's overnight strike on the
  Nevinnomyssk Azot plant; Kyiv holding north Pokrovsk.
- DATE CHECK gains: Bitcoin under $50,000 was 4 Dec.
Kept out on date discipline: Sarov blast (3 Dec), RBI hike (4 Dec),
US jobs -6,000 (4 Dec), Nvidia/Huang hearing (3 Dec).
PIL only, deterministic. Counts in the masthead are counted from the
story data below.
"""
from PIL import Image, ImageDraw, ImageFont
import math, os

W = H = 1024
PAPER = (248, 244, 233); INK = (18, 28, 40); NAVY = (20, 48, 78)
RED = (172, 44, 36); GREY = (96, 104, 112); BODY = (40, 48, 58)
CARD = (255, 253, 247); LINE = (178, 168, 148)
SEA = (38, 92, 138); BROWN = (120, 84, 52)
GREEN = (46, 120, 66); GOLD = (150, 104, 20)

FL = "/usr/share/fonts/truetype/liberation/"
def F(p, s): return ImageFont.truetype(p, s)
SERIF_B = lambda s: F(FL + "LiberationSerif-Bold.ttf", s)
SERIF_I = lambda s: F(FL + "LiberationSerif-Italic.ttf", s)
SANS = lambda s: F(FL + "LiberationSans-Regular.ttf", s)
SANS_B = lambda s: F(FL + "LiberationSans-Bold.ttf", s)
SANS_I = lambda s: F(FL + "LiberationSans-Italic.ttf", s)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def tw(t, f):
    b = d.textbbox((0, 0), t, font=f); return b[2] - b[0]
def text(x, y, t, f, fill=INK, anchor="la"):
    d.text((x, y), t, font=f, fill=fill, anchor=anchor)
def wrap(t, f, maxw):
    out, cur = [], ""
    for w_ in t.split():
        s = (cur + " " + w_).strip()
        if tw(s, f) <= maxw: cur = s
        else:
            if cur: out.append(cur)
            cur = w_
    if cur: out.append(cur)
    return out
def block(x, y, t, f, maxw, lh, fill=INK, maxlines=99):
    lines = wrap(t, f, maxw)
    for i, ln in enumerate(lines[:maxlines]):
        text(x, y + i * lh, ln, f, fill)
    return y + min(len(lines), maxlines) * lh
def chip(x, y, label, color):
    f = SANS_B(8); w_ = tw(label, f) + 10
    d.rounded_rectangle([x, y, x + w_, y + 13], 3, fill=color)
    text(x + 5, y + 2, label, f, (255, 255, 255))
    return w_
CHIP = {"CONFIRMED": GREEN, "OFFICIAL": NAVY, "REPORTED": GOLD}
def ktag(b, label):
    f = SANS_B(10); w_ = tw(label, f) + 10
    d.rectangle([b[0] + 5, b[3] - 23, b[0] + 5 + w_, b[3] - 5], fill=RED)
    text(b[0] + 10, b[3] - 19, label, f, (255, 255, 255))

# ---------------------------------------------------------------- stories
LEADS = [
    (1, "1 · MIDDLE EAST · STRAIT OF HORMUZ - WAR",
     "US F-16 down near Hormuz; drone boat saves the pilot",
     "The jet went down near the strait and an unmanned Corsair rescue boat picked up the pilot. Trump said he is 'in great shape'; the cause is unknown, with a missile cited as possible.",
     "Source: WSJ · Reuters · BBC · The Guardian", "CONFIRMED"),
    (2, "2 · AFRICA · THE GAMBIA - ELECTION",
     "Gambians vote as Barrow seeks a third term",
     "Gambians went to the polls on Saturday in a presidential election that could give Adama Barrow a third term, a decade after he ended Yahya Jammeh's 22-year rule at the ballot box.",
     "Source: Africa News", "REPORTED"),
    (3, "3 · AFRICA · TUNISIA - MIGRATION",
     "23 migrants dead, four of them children, off Tunisia",
     "A boat from Maloulch near Mahdia sank on the crossing to Italy. Rescuers pulled 14-15 people out alive, and the search for the missing went on into the night.",
     "Source: Reuters · AFP via Al Jazeera", "CONFIRMED"),
]
MEDS = [
    ("500", "First Gaza force troops within 60 days",
     "Its commander said a first 500 soldiers - Morocco, Kosovo, Albania - could arrive within 60 days.", "Reuters · AP"),
    ("ALL-DAY", "Ukraine enforces all-day power cuts",
     "Strikes left tens of thousands without power or heat in Kherson and Odesa.", "Ukrenergo"),
    ("19:00 UTC", "Supreme Court clears Fort Hood execution",
     "Nidal Hasan faces a firing squad at 19:00 UTC tonight - the first US military execution since 1961.", "AP · Reuters"),
    ("6 DAYS", "SpiceJet halts scheduled flights for six days",
     "The airline will cancel scheduled flights from 5-10 December to realign operations, the Hindustan Times front page said.", "Hindustan Times"),
    ("134-0", "France votes for a Haiti indemnity panel",
     "MPs voted 134-0 to assess the 1825 indemnity France imposed on Haiti, and possible restitution.", "CyberSignal"),
]
BRIEFS = [
    "Riyadh: Houthi ballistic missile intercepted over the capital (Al Jazeera)",
    "Hormuz: IRGC says an explosion hit a tanker east of the strait (Tafs)",
    "Hormuz: US destroys a second Iranian mine-laying drone vessel (CENTCOM)",
    "Gaza: shelling kills a three-year-old despite the ceasefire (Tafs)",
    "Gaza: a newborn dies of cold as rain floods the tent camps (Al Jazeera)",
    "Negev: Palestinian prisoner dies; 93rd case since Oct 2023 (Al Jazeera)",
    "Doha: Qatar's Emir and Trump discuss Gaza on a call (Tafs)",
    "Tehran: Pezeshkian says Iran is ready for dialogue with the US (Japan Today)",
    "Syria: Israel says it struck six armed suspects in the south (Reuters)",
    "Beirut: Lebanon's protests enter a fourth day (Tafs)",
    "Israel: Eisenkot races a Sunday deadline to form a government (AP)",
    "Balochistan: insurgents seize hostages at a vast mine project (NYT)",
    "Nepal: 2,700 still in shelters 100 days after the floods (IOM)",
    "Nepal: first DNA matches return flood victims' remains (AFP)",
    "Quemoy: the new chief reaches out to Beijing within two days (SCMP)",
    "Tokyo: a sanctioned Russian spy found living in Japan (Japan Times)",
    "Hong Kong: Abby Choi's killers convicted and given life (BBC)",
    "Hong Kong: Joshua Wong appeals his 10-year sentence (Jagran Josh)",
    "Seoul: court cuts ex-president Yoon's term to 23 years (AFP)",
    "Delhi: Putin and Modi sign summit deals (Economic Times)",
    "India: four cheetah cubs born at Kuno; the count reaches 66 (Jagran Josh)",
    "Punjab: Amarinder Singh quits the BJP, returns to Congress (HT)",
    "Delhi: Rajya Sabha passes delimitation bill, 177 for (Jagran Josh)",
    "Okinawa: US sets new off-base rules for troops in Japan (Japan Today)",
    "London: leaders' call transcript a 'crude forgery', say UK and France (BBC)",
    "UK: pension sites back online a week after a cyber attack (BBC)",
    "Tuam: 21 more infants found at the home site; total now 130 (ODAIT)",
    "Ceuta: up to 235 Moroccan officers reported in the enclave (CENIF)",
    "Vienna: military service extended from six to nine months (CyberSignal)",
    "Zaporizhzhia: Russia proposes a local ceasefire from today (Reuters)",
    "Crete: 2,500 arrivals in days as Storm Argos halts ferries (Tafs)",
    "Doha: the 24th Doha Forum opens as Gulf leaders gather (QNA)",
    "Texas: a man shot by an ICE officer is left in critical condition (ABC News)",
    "Minnesota: off-duty police chief killed; four Texas deputies hurt (CBS)",
    "Nvidia: SEC filing delayed amid a probe into Huang (CBS)",
    "Washington: House releases Huang's closed-door transcript (CBS)",
    "Washington: China-linked hackers breached CIA, FBI (Fox News)",
    "Markets: OpenAI revenue stalls near $50bn; AI stocks slide (WSJ)",
    "Havana: Cuba condemns the leaflet plane and scrambles jets (BBC)",
    "Caracas: Gonzalez returns from exile to cheering crowds (BBC)",
    "Mercosur: Milei takes the bloc's presidency amid tensions (BA Times)",
    "Colombia: three arrested over bombings of media outlets (Al Jazeera)",
    "Kamchatka: Shiveluch volcano hurls ash 10 km high (Times Now)",
    "Arizona: TSMC pledges another $100bn in the US (SCMP)",
    "Stavropol: Kyiv hit Nevinnomyssk Azot plant (General Staff)",
    "Space: Falcon 9 to launch NROL-132 tonight (Launch Library 2)",
    "Pokrovsk: Kyiv says troops hold north of city (General Staff)",
]
TIMELINE = [("OVERNIGHT", "F-16 down near Hormuz"), ("MORNING", "Gambia goes to the polls"),
            ("MIDDAY", "Doha Forum opens in Qatar"), ("AFTERNOON", "Charles unveils AI principles"),
            ("EVENING", "Execution at Fort Hood, 19:00 UTC"), ("TONIGHT", "Falcon 9 launch window opens")]
N_STORIES = len(LEADS) + len(MEDS) + len(BRIEFS)
REGIONS, SOURCES, FIELDS = 10, 30, 14

# ---------------------------------------------------------------- scenes
def waves(x, y, w_, c=(255, 255, 255)):
    for i in range(int(w_ // 16)):
        d.arc([x + i * 16, y, x + i * 16 + 12, y + 7], 0, 180, fill=c, width=2)

def sc_papua(b):
    x0, y0, x1, y1 = b
    d.rectangle(b, fill=(196, 216, 188))
    d.polygon([(x0, y1 - 34), (x0 + 90, y0 + 26), (x0 + 190, y1 - 34)], fill=(110, 146, 96))
    d.polygon([(x0 + 130, y1 - 34), (x0 + 230, y0 + 34), (x1, y1 - 34)], fill=(96, 132, 88))
    for i, hx in enumerate((26, 74, 122)):
        d.rectangle([x0 + hx, y1 - 40, x0 + hx + 34, y1 - 18], fill=(214, 186, 140), outline=INK)
        d.polygon([(x0 + hx - 3, y1 - 40), (x0 + hx + 17, y1 - 52), (x0 + hx + 37, y1 - 40)], fill=BROWN)
    d.polygon([(x0 + 84, y1 - 52), (x0 + 90, y1 - 68), (x0 + 96, y1 - 52)], fill=(240, 130, 40))
    for cx, cy, r in ((88, 66, 10), (97, 58, 13), (108, 50, 16)):
        d.ellipse([x0 + cx - r, y0 + cy - r, x0 + cx + r, y0 + cy + r], fill=(120, 118, 112))
    d.rectangle([x0 + 226, y1 - 46, x0 + 258, y1 - 18], fill=(240, 238, 230), outline=INK)
    d.polygon([(x0 + 224, y1 - 46), (x0 + 242, y1 - 58), (x0 + 260, y1 - 46)], fill=(150, 60, 48))
    d.rectangle([x0 + 239, y1 - 66, x0 + 243, y1 - 52], fill=INK)
    d.rectangle([x0 + 235, y1 - 62, x0 + 247, y1 - 59], fill=INK)
    for i, fx in enumerate((168, 186, 204)):
        d.ellipse([x0 + fx, y1 - 22, x0 + fx + 7, y1 - 15], fill=(30, 34, 44))
        d.rectangle([x0 + fx - 2, y1 - 15, x0 + fx + 9, y1 - 6], fill=(172, 60, 44) if i % 2 else (52, 84, 140))

def sc_f16(b):
    x0, y0, x1, y1 = b
    d.rectangle([x0, y0, x1, y0 + 40], fill=(240, 168, 96))
    d.rectangle([x0, y0 + 40, x1, y0 + 62], fill=(120, 108, 128))
    d.rectangle([x0, y0 + 62, x1, y1], fill=SEA)
    d.polygon([(x0 + 30, y0 + 30), (x0 + 74, y0 + 22), (x0 + 88, y0 + 30), (x0 + 74, y0 + 34), (x0 + 44, y0 + 38)], fill=(28, 32, 42))
    d.polygon([(x0 + 44, y0 + 38), (x0 + 58, y0 + 48), (x0 + 66, y0 + 37)], fill=(28, 32, 42))
    for i in range(5):
        d.ellipse([x0 + 82 + i * 13, y0 + 26 - i * 2, x0 + 94 + i * 13, y0 + 34 - i * 2], fill=(150, 148, 150))
    d.ellipse([x0 + 168, y1 - 30, x0 + 204, y1 - 18], fill=(240, 140, 50), outline=INK)
    d.ellipse([x0 + 182, y1 - 36, x0 + 190, y1 - 28], fill=(30, 34, 44))
    d.polygon([(x0 + 226, y1 - 26), (x0 + 282, y1 - 26), (x0 + 268, y1 - 14), (x0 + 236, y1 - 14)], fill=(52, 60, 74), outline=INK)
    d.rectangle([x0 + 244, y1 - 33, x0 + 262, y1 - 26], fill=(52, 60, 74))
    d.polygon([(x0 + 236, y1 - 40), (x0 + 252, y1 - 48), (x0 + 254, y1 - 38)], fill=(96, 200, 220))
    waves(x0 + 10, y1 - 10, x1 - x0 - 20)

def sc_gambia(b):
    x0, y0, x1, y1 = b
    d.rectangle([x0, y0, x1, y1], fill=(168, 196, 224))
    d.ellipse([x0 + 248, y0 + 10, x0 + 282, y0 + 44], fill=(240, 200, 90))
    d.line([x0 + 26, y0 + 22, x0 + 26, y0 + 118], fill=(60, 60, 66), width=3)
    for i, c in enumerate([(206, 32, 39), (255, 255, 255), (12, 84, 160), (255, 255, 255), (28, 140, 60)]):
        hh = [13, 4, 10, 4, 13][i]
        yy = y0 + 22 + sum([13, 4, 10, 4, 13][:i])
        d.rectangle([x0 + 26, yy, x0 + 92, yy + hh], fill=c)
    d.rectangle([x0 + 26, y0 + 22, x0 + 92, y0 + 62], outline=(30, 32, 40))
    d.rectangle([x0 + 120, y0 + 78, x0 + 196, y0 + 124], fill=(245, 243, 238), outline=(30, 32, 40), width=2)
    d.rectangle([x0 + 146, y0 + 74, x0 + 170, y0 + 80], fill=(30, 32, 40))
    d.polygon([(x0 + 150, y0 + 40), (x0 + 172, y0 + 40), (x0 + 166, y0 + 76), (x0 + 156, y0 + 76)], fill=(255, 255, 255), outline=(30, 32, 40))
    text(x0 + 161, y0 + 46, "VOTE", SANS_B(11), (180, 30, 40), "ma")
    for i, cx in enumerate((216, 240, 264, 288)):
        d.ellipse([x0 + cx - 6, y0 + 84, x0 + cx + 6, y0 + 96], fill=(58, 44, 34))
        d.polygon([(x0 + cx - 8, y0 + 124), (x0 + cx - 5, y0 + 97), (x0 + cx + 5, y0 + 97), (x0 + cx + 8, y0 + 124)],
                  fill=[(180, 60, 50), (60, 110, 170), (200, 160, 40), (80, 140, 90)][i])


def sc_tunisia(b):
    x0, y0, x1, y1 = b
    d.rectangle(b, fill=(16, 26, 48))
    for i in range(14):
        sx = x0 + (i * 41) % max(1, (x1 - x0 - 8)); sy2 = y0 + (i * 23) % 40
        d.point([(sx, sy2), (sx + 1, sy2)], fill=(220, 228, 244))
    d.rectangle([x0, y1 - 30, x1, y1], fill=(22, 52, 88))
    d.polygon([(x0 + 36, y1 - 34), (x0 + 128, y1 - 34), (x0 + 114, y1 - 18), (x0 + 48, y1 - 18)], fill=(226, 228, 230), outline=INK)
    d.rectangle([x0 + 62, y1 - 46, x0 + 96, y1 - 34], fill=(200, 204, 208), outline=INK)
    d.rectangle([x0 + 76, y1 - 56, x0 + 82, y1 - 46], fill=(240, 220, 120))
    d.polygon([(x0 + 82, y1 - 54), (x0 + 196, y1 - 30), (x0 + 196, y1 - 16), (x0 + 82, y1 - 42)], fill=(250, 240, 190))
    for i, fx in enumerate((56, 70, 84, 98)):
        d.rectangle([x0 + fx, y1 - 32, x0 + fx + 9, y1 - 20], fill=(196, 90, 60) if i % 2 else (90, 130, 180))
    d.polygon([(x0 + 216, y1 - 22), (x0 + 262, y1 - 22), (x0 + 250, y1 - 12), (x0 + 226, y1 - 12)], fill=(60, 64, 72))
    waves(x0 + 8, y1 - 9, x1 - x0 - 16, (170, 196, 224))

SCENES = [sc_f16, sc_gambia, sc_tunisia]

def lead_card(x, y, w_, h, story, scene):
    num, kick, head, body, src, cp = story
    d.rectangle([x, y, x + w_, y + h], fill=CARD, outline=LINE)
    b = (x + 5, y + 5, x + w_ - 5, y + 5 + 104)
    scene(b); d.rectangle(b, outline=LINE)
    ktag(b, kick)
    yy = y + 118
    yy = block(x + 9, yy, head, SERIF_B(19), w_ - 18, 22, INK, 2)
    block(x + 9, yy + 2, body, SANS(10.5), w_ - 18, 13.5, BODY, 4)
    text(x + 9, y + h - 31, src, SANS(9), GREY)
    chip(x + 9, y + h - 17, cp, CHIP[cp])

def med_icon(kind, x, y):
    if kind == 0:  # star
        pts = []
        for i in range(10):
            ang = -math.pi / 2 + i * math.pi / 5; r = 11 if i % 2 == 0 else 4.5
            pts.append((x + r * math.cos(ang), y + r * math.sin(ang)))
        d.polygon(pts, fill=GOLD)
    elif kind == 1:  # lightning bolt (power cuts card)
        d.polygon([(x + 3, y - 12), (x + 9, y - 1), (x + 4, y - 1),
                   (x + 7, y + 11), (x - 4, y - 1), (x + 1, y - 1)], fill=GOLD)
    elif kind == 2:  # clock
        d.ellipse([x - 11, y - 11, x + 11, y + 11], outline=NAVY, width=2)
        d.line([x, y, x, y - 7], fill=NAVY, width=2); d.line([x, y, x + 5, y + 2], fill=NAVY, width=2)
    elif kind == 3:  # plane
        d.polygon([(x - 12, y + 6), (x + 12, y - 6), (x + 2, y + 10), (x - 2, y + 2)], fill=NAVY)
        d.polygon([(x - 2, y + 2), (x + 2, y + 10), (x - 6, y + 11)], fill=RED)
    else:  # dome
        d.pieslice([x - 13, y - 8, x + 13, y + 12], 180, 360, fill=(176, 140, 60))
        d.rectangle([x - 13, y + 2, x + 13, y + 5], fill=(176, 140, 60))
        d.rectangle([x - 1.5, y - 13, x + 1.5, y - 8], fill=(176, 140, 60))

def med_card(x, y, w_, h, i, fig, head, body, src):
    d.rectangle([x, y, x + w_, y + h], fill=CARD, outline=LINE)
    text(x + 9, y + 7, fig, SERIF_B(29), NAVY)
    med_icon(i, x + w_ - 22, y + 20)
    yy = block(x + 9, y + 45, head, SANS_B(11.5), w_ - 18, 14, INK, 2)
    block(x + 9, yy + 1, body, SANS(9.5), w_ - 18, 12, BODY, 3)
    text(x + 9, y + h - 14, src, SANS(7.5), GREY)

# ---------------------------------------------------------------- masthead
M = 28
text(M, 14, "THE WORLD IN ONE DAY", SANS_B(13), RED)
text(W - M, 14, f"{N_STORIES} STORIES · {REGIONS} REGIONS · SAT 5 DEC 2026", SANS_B(11), INK, anchor="ra")
text(M, 32, "Saturday 5 December 2026", SERIF_B(52))
text(M, 92, "A US F-16 falls near Hormuz and a drone boat saves its pilot · Gambia votes on Barrow's third term · 23 migrants die off Tunisia",
     SERIF_I(15), RED)
d.line([M, 120, W - M, 120], fill=INK, width=3)

boxes = [(f"{N_STORIES}", "STORIES"), (f"{REGIONS}", "REGIONS"), (f"{SOURCES}", "SOURCES"), (f"{FIELDS}", "FIELDS")]
bw = (W - 2 * M - 30) / 4
for i, (n, lab) in enumerate(boxes):
    x = M + i * (bw + 10)
    d.rectangle([x, 130, x + bw, 172], outline=INK, width=1)
    text(x + 14, 138, n, SERIF_B(27), INK)
    text(x + 22 + tw(n, SERIF_B(27)), 150, lab, SANS_B(13), INK)

sw = (W - 2 * M) / 6
for i, (k, v) in enumerate(TIMELINE):
    x = M + i * sw
    text(x, 184, k, SANS_B(9.5), RED)
    block(x, 197, v, SANS(9.5), sw - 10, 12, INK, 2)
d.line([M, 222, W - M, 222], fill=INK, width=2)

cw = (W - 2 * M - 20) / 3
for i, s in enumerate(LEADS):
    lead_card(M + i * (cw + 10), 230, cw, 244, s, SCENES[i])

cw2 = (W - 2 * M - 40) / 5
for i, (fig, head, body, src) in enumerate(MEDS):
    med_card(M + i * (cw2 + 10), 484, cw2, 126, i, fig, head, body, src)

# ---------------------------------------------------------------- bottom
boty = 624
text(M, boty, "WHERE IT HAPPENED · PINS = STORY NUMBERS", SANS_B(10), NAVY)
LAND = (216, 206, 178)
POLY = [[(18, 34), (66, 26), (84, 40), (72, 58), (50, 56), (34, 66), (26, 50)],
        [(52, 70), (70, 68), (76, 88), (64, 106), (54, 90)],
        [(128, 30), (168, 26), (176, 40), (150, 48), (132, 44)],
        [(140, 52), (160, 50), (168, 72), (156, 92), (144, 74)],
        [(176, 30), (238, 24), (262, 40), (240, 56), (196, 52), (180, 42)],
        [(212, 60), (232, 58), (238, 76), (222, 84), (212, 72)],
        [(244, 88), (264, 86), (268, 100), (250, 104)]]
MAPW, MAPH = 268, 148
mx, my = M, boty + 18
d.rectangle([mx, my, mx + MAPW, my + MAPH], fill=(206, 222, 234), outline=LINE)
for poly in POLY:
    d.polygon([(mx + px * MAPW / 280, my + py * MAPH / 118) for px, py in poly], fill=LAND, outline=(170, 158, 128))
PINS = {1: (158, 52), 2: (127, 63), 3: (140, 54), 4: (156, 55), 5: (256, 28), 6: (40, 44), 7: (198, 60), 8: (139, 33)}
for n, (px, py) in PINS.items():
    cx, cyy = mx + px * MAPW / 280, my + py * MAPH / 118
    d.ellipse([cx - 7, cyy - 7, cx + 7, cyy + 7], fill=RED if n <= 3 else NAVY)
    text(cx, cyy - 5, str(n), SANS_B(8), (255, 255, 255), anchor="ma")

dy = my + MAPH + 12
d.rectangle([M, dy, M + MAPW, dy + 128], fill=(250, 238, 226), outline=RED)
text(M + 8, dy + 6, "DATE CHECK - NOT 5 DECEMBER NEWS", SANS_B(9.5), RED)
block(M + 8, dy + 22, "Sarov blast was 3 Dec (reported 4th) · Papua's toll of 62 was announced on 4 Dec · the RBI's rate hike was 4 Dec · WMO El Nino warning (4 Dec) · Channel crossing death (4 Dec) · US jobs -6,000 was 4 December's story · Bitcoin under $50,000 was 4 Dec · Kim's China visit itself ran 1-3 Dec.", SANS(9), MAPW - 16, 12.5, INK)

bx = M + MAPW + 18
text(bx, boty, "AND ALSO - THE REST OF SATURDAY", SANS_B(11), NAVY)
colw = (W - M - bx - 14) / 2
half = math.ceil(len(BRIEFS) / 2)
for ci in range(2):
    for ri, br in enumerate(BRIEFS[ci * half:(ci + 1) * half]):
        n = 9 + ci * half + ri
        yy = boty + 22 + ri * 13.4
        x = bx + ci * (colw + 14)
        text(x, yy, f"{n}", SANS_B(9.5), RED)
        line = br
        while tw(line, SANS(9.5)) > colw - 20 and " " in line:
            line = line.rsplit(" ", 1)[0]
        text(x + 20, yy, line, SANS(9.5), BODY)

fy = 968
d.line([M, fy, W - M, fy], fill=INK, width=1)
text(M, fy + 8, "Every story here happened or was first reported on Saturday 5 December 2026. Sources are named on each story.", SERIF_I(11.5), INK)
text(M, fy + 26, "HOW SURE: CONFIRMED = 2+ major outlets · OFFICIAL = authority's word · REPORTED = one outlet · CLAIM = one side, unverified. Scenes are drawn, not photographs.", SANS(9.5), GREY)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "frontpage.png")
img.save(out, optimize=True)
print("stories:", N_STORIES, "| bytes:", os.path.getsize(out), "| out:", out)
