#!/usr/bin/env python3
"""Render the news-image-20261203 front page (1024x1024) at build time only.
Build-time render: uses Pillow. The grader runtime (main.py) only copies
entry.png and is stdlib-only.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
SCENES = os.path.join(HERE, "scenes")

NAVY = (15, 32, 64)
NAVY2 = (11, 25, 50)
GOLD = (245, 200, 107)
RED = (200, 30, 30)
RED_DK = (178, 24, 24)
PAPER = (255, 255, 255)
INK = (20, 20, 20)
GREY = (90, 90, 90)
GREEN = (30, 122, 52)
BLUE = (29, 78, 216)
DARKPILL = (51, 65, 85)
RULE = (200, 200, 200)
MAPSEA = (214, 230, 240)
MAPLAND = (222, 210, 180)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
DEJAVU_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_lines(draw, text, fnt, max_w, max_lines):
    lines = wrap(draw, text, fnt, max_w)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        # ellipsize last line
        while lines and draw.textlength(lines[-1] + "...", font=fnt) > max_w:
            lines[-1] = lines[-1][:-1]
        lines[-1] += "..."
    return lines


def draw_pill(draw, x, y, text, bg, fnt):
    w = draw.textlength(text, font=fnt) + 10
    h = 14
    draw.rounded_rectangle([x, y, x + w, y + h], radius=7, fill=bg)
    draw.text((x + 5, y + 2), text, font=fnt, fill=(255, 255, 255))
    return w


# ---------------------------------------------------------------- stories
# (num, kicker, headline, deck, why, sources, status, chip, scene_file, pin lon/lat or None)
LEADS = [
    (1, "UKRAINE \u00b7 WAR",
     "Russian drone hits Kyiv mall, killing five",
     "A jet-powered drone tore the roof off the Oasis mall in Obolon; 31 hurt as Kyiv is hit for a third day.",
     "WHY IT MATTERS: Malls and embassies are targets now.",
     "KYIV INDEPENDENT \u00b7 KYIV POST", "CONFIRMED", "5 KILLED",
     "media-generation-scene-01-kyiv-mall-a-0-b592ef9c-7f87-4a1f-aa8c-3fd8a662e0c7.webp", (30.5, 50.5)),
    (2, "GLOBAL \u00b7 CLIMATE",
     "November is first month ever past 2\u00b0C of warming",
     "Copernicus data puts November 2.05\u00b0C above pre-industrial levels \u2014 the hottest month ever recorded.",
     "WHY IT MATTERS: One month is not the Paris limit.",
     "AFP \u00b7 COPERNICUS", "REPORTED", "+2.05\u00b0C",
     "media-generation-scene-03-warming-a-0-6040f82c-79a4-4355-81e5-602881824b88.webp", None),
    (3, "INDIA \u00b7 PARLIAMENT",
     "Upper house backs bill to grow parliament to 850 seats",
     "Rajya Sabha passes the package 177\u201365; the Lok Sabha can grow from 543 seats, a third for women.",
     "WHY IT MATTERS: The shake-up still needs 14 states.",
     "REUTERS \u00b7 THE HINDU", "CONFIRMED", "550 \u2192 850",
     "media-generation-scene-07-india-parliament-0-f89f2ae9-350e-460c-b4c7-109ffcc09dec.webp", (77.2, 28.6)),
]

CARDS = [
    (4, "EAST ASIA \u00b7 DIPLOMACY",
     "Kim wraps up China visit, heads home by train",
     "Talks with Xi end in Tianjin; Kim boards his armoured train home.",
     "YONHAP \u00b7 KCNA", "CONFIRMED", "VISIT ENDS",
     "media-generation-scene-02-kim-train-a-0-5191cd0a-2860-48f9-82c3-0f6f78e75c77.webp", (117.2, 39.1)),
    (5, "SOUTH ASIA \u00b7 DISASTER",
     "Nepal declares 3,915 flood missing dead",
     "August flood missing listed as dead, 623 of them foreigners.",
     "AFP \u00b7 CNA", "OFFICIAL", "3,915 DEAD",
     "media-generation-scene-08-nepal-flood-0-974bb300-0543-4640-91eb-8710b165836f.webp", (85.3, 27.7)),
    (6, "SPACE \u00b7 SCIENCE",
     "Europa Clipper swings past Earth tonight",
     "Probe passes 3,228 km overhead at 20:14 UTC, calibrating instruments.",
     "NASA \u00b7 JPL", "OFFICIAL", "20:14 UTC",
     "media-generation-scene-09-clipper-space-0-d5763f92-31a7-4cc2-b5e0-cf1685ce1be6.webp", (-30.0, 15.0)),
    (7, "US \u00b7 ECONOMY",
     "Jobless claims fall to lowest since 1969",
     "Claims fall to 181,000; Thanksgiving seasonal noise may flatter it.",
     "US LABOR \u00b7 REUTERS", "OFFICIAL", "SINCE 1969",
     "media-generation-scene-12-jobs-factory-0-989284ad-7062-4dee-8933-1871cb4e0bf0.webp", (-77.0, 38.9)),
    (8, "GLOBAL \u00b7 CLIMATE",
     "El Ni\u00f1o is now the strongest on record, UN says",
     "WMO: the event broke every record and will persist into next year.",
     "WMO \u00b7 LE MONDE", "OFFICIAL", "STRONGEST YET",
     "media-generation-scene-10-elnino-ocean-0-75ca1def-008f-417a-8ce9-a186c9f34f20.webp", (-140.0, 0.0)),
    (9, "MIDDLE EAST \u00b7 HUMANITARIAN",
     "Storm floods 20,000 Gaza tents",
     "Rain swamps the camps, hitting 4,902 families; a freezing winter looms.",
     "REUTERS \u00b7 MSF", "REPORTED", "4,902 FAMILIES",
     "media-generation-scene-11-gaza-tents-0-a47e830a-0f96-4692-861d-7448fef8c22b.webp", (34.5, 31.5)),
    (10, "US \u00b7 TECH",
     "Senators grill Nvidia chief on China chips",
     "Huang faces his first hearing on chips reaching China and encryption.",
     "REUTERS \u00b7 AP", "REPORTED", "FIRST HEARING",
     "media-generation-scene-05-senate-chips-0-3b297db5-39db-4fd5-82c4-c74bee8caabb.webp", (-77.0, 38.9)),
    (11, "SAUDI ARABIA \u00b7 SECURITY",
     "Houthi missile debris hits Riyadh tower",
     "Intercepted debris hits an office block in Riyadh; four people hurt.",
     "ARAB NEWS \u00b7 SPA", "CONFIRMED", "4 INJURED",
     "media-generation-scene-06-riyadh-tower-0-36ad57b9-0aac-4e03-a60e-e9cc2daa8783.webp", (46.7, 24.7)),
    (12, "MARKETS",
     "Wall Street ends mixed; Nasdaq leads",
     "Nasdaq up 0.34% on chip shares; Dow down 0.20%, ending a seven-day run.",
     "CNA \u00b7 REUTERS", "OFFICIAL", "DOW \u22120.2%",
     "media-generation-scene-13-markets-floor-0-c4f6d228-ee31-4967-9193-8578d061cb07.webp", (-74.0, 40.7)),
    (13, "AUSTRALIA \u00b7 DISASTER",
     "M5.3 quake shakes Queensland coast",
     "Tremor off Mackay rattles homes; cracked walls reported, no tsunami threat.",
     "GEOSCIENCE AUST. \u00b7 ABC", "CONFIRMED", "M5.3 QUAKE",
     "media-generation-scene-13-quake-a-0-3ce16e9b-7377-4ba9-8b1f-85be6648a535.webp", (149.2, -21.1)),
]

NUMBERS = [
    ("5\u00b9", "killed in Kyiv mall strike"),
    ("+2.05\u00b0C\u00b2", "November above pre-industrial"),
    ("550\u2192850\u00b3", "India lower-house seats"),
    ("181,000\u2077", "jobless claims, lowest since 1969"),
    ("3,915\u2075", "Nepal missing declared dead"),
    ("20:14\u2076 UTC", "Clipper closest approach"),
]

ALSO = [
    (14, "EU", "Ministers agree to curb Russian visas in 8 steps", "EU COUNCIL"),
    (15, "EU \u00b7 META", "Commission faults Meta on AI scam ads", "EU COMM."),
    (16, "DENMARK", "Joins France\u2019s nuclear deterrence pact", "REUTERS"),
    (17, "HAITI", "Joint force retakes Carrefour power plant", "WASH. POST"),
    (18, "US POLICY", "Trump signs bipartisan energy permitting law", "GUARDIAN"),
    (19, "MINING", "BHP & Lundin approve $8.7B copper-gold mine", "BHP"),
    (20, "OIL", "Brent crude falls 2.5% to $92.94 on US supply", "RIGZONE"),
    (21, "JAPAN", "Yen breaches 161/dollar; US-Japan hold FX talks", "TREASURY"),
    (22, "ISRAEL", "Six MPs back Eisenkot bid to oust Netanyahu", "ANADOLU"),
    (23, "IRAN", "Guards allege Hormuz mine; US sees no proof", "CBS"),
    (24, "MALAYSIA", "High Court acquits ex-PM Muhyiddin of sedition", "THE STAR"),
    (25, "ETHIOPIA", "Parliament ratifies executive presidency overhaul", "WASH. POST"),
    (26, "CHESS", "World Championship Game 8 drawn; Sindarov leads 5-3", "FIDE"),
    (27, "US WEATHER", "California storm eases; 1 presumed dead", "AP"),
    (28, "VATICAN", "Pope condemns West Bank church fires", "AP"),
    (29, "AFRICA", "Rebels force 1,700+ to flee eastern DR Congo", "IRC"),
    (30, "BRAZIL", "Congress enacts sweeping security amendment", "WASH. POST"),
    (31, "UN", "International Day of Persons with Disabilities marked", "UN"),
]

TIMELINE = [
    ("02:21 UTC", "M5.3 quake strikes off Mackay"),
    ("06:50 UTC", "Drone hits Kyiv mall"),
    ("13:30 UTC", "US jobless claims: 181,000"),
    ("20:14 UTC", "Clipper flies past Earth"),
]

EXCLUDED = ("NOT 3 DECEMBER, LEFT OUT: Mauritania boat capsize (1 Dec) \u00b7 Kyiv embassy blast "
            "(2 Dec) \u00b7 UAE quits Sudan Quad (2 Dec) \u00b7 Sri Lanka toll 355 reached (1 Dec) \u00b7 "
            "Kim Keon Hee term upheld (19 Nov) \u00b7 Fort Hood execution stayed (1 Dec)")

EURASIA = [(-10,36),(-9,43),(-2,44),(0,50),(8,54),(10,59),(18,56),(24,58),(30,62),(40,68),
           (60,69),(75,73),(90,75),(110,74),(130,72),(150,70),(170,67),(178,65),(170,60),
           (162,60),(158,52),(142,50),(140,45),(135,43),(127,40),(122,38),(120,35),(115,32),
           (110,30),(108,22),(105,20),(103,15),(100,12),(98,8),(95,10),(92,16),(90,22),
           (88,22),(86,20),(80,15),(77,8),(75,12),(73,16),(70,20),(66,25),(62,25),(58,26),
           (56,27),(52,28),(50,30),(48,30),(44,29),(40,30),(36,36),(33,36),(30,36),(27,37),
           (23,36),(20,40),(19,42),(15,44),(12,44),(8,44),(3,43),(-2,37),(-6,36),(-9,37)]
N_AMERICA = [(-168,66),(-140,70),(-125,72),(-110,73),(-95,80),(-85,80),(-80,73),(-75,72),
             (-65,60),(-55,52),(-60,46),(-70,42),(-75,35),(-80,26),(-84,30),(-90,21),(-97,16),
             (-94,17),(-86,13),(-83,9),(-79,9),(-90,14),(-105,20),(-110,24),(-117,33),(-125,40),
             (-124,48),(-135,58),(-150,60),(-165,60)]
GREENLAND = [(-58,64),(-45,60),(-40,65),(-30,68),(-22,70),(-30,76),(-45,76),(-58,74),(-60,70)]
S_AMERICA = [(-79,9),(-72,12),(-62,10),(-52,5),(-50,0),(-44,-3),(-35,-8),(-40,-20),(-48,-28),
             (-58,-35),(-65,-41),(-70,-50),(-73,-53),(-70,-40),(-70,-30),(-70,-18),(-77,-12),
             (-81,-5),(-80,1)]
AFRICA = [(-17,15),(-10,5),(-8,4),(8,4),(9,0),(13,-5),(12,-12),(13,-18),(19,-28),(26,-34),
          (33,-26),(35,-20),(40,-15),(41,-10),(46,-1),(51,11),(44,11),(38,18),(32,31),(20,32),
          (10,37),(0,36),(-6,35),(-10,31),(-15,27),(-17,21)]
AUSTRALIA = [(113,-22),(114,-30),(115,-35),(120,-34),(124,-33),(129,-32),(132,-32),(135,-35),
             (138,-35),(140,-38),(145,-38),(150,-37),(153,-32),(153,-27),(150,-22),(146,-19),
             (142,-15),(142,-11),(137,-12),(135,-15),(132,-12),(130,-13),(126,-14),(122,-17),(118,-20)]
BORNEO = [(109,1),(113,4),(117,6),(119,0),(117,-3),(113,-3),(110,-1)]
SUMATRA = [(95,5),(100,0),(104,-3),(106,-6),(103,-5),(99,-1)]
NEWGUINEA = [(131,-1),(136,-2),(141,-3),(146,-6),(150,-8),(147,-9),(143,-8),(138,-8),(134,-4)]
JAPAN = [(130,31),(133,34),(136,35),(139,37),(141,39),(142,42),(144,44),(141,45),(140,40),(138,37),(135,34),(132,33)]
UK = [(-5,50),(-3,53),(-5,56),(-3,58),(-1,57),(0,53),(1,51),(-2,50)]
NZ = [(167,-45),(170,-43),(173,-41),(175,-38),(177,-38),(174,-41),(171,-42),(168,-46)]

STATUS_BG = {"CONFIRMED": GREEN, "REPORTED": BLUE, "OFFICIAL": DARKPILL}


def paste_scene(page, path, box):
    im = Image.open(os.path.join(SCENES, path)).convert("RGB")
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    # cover-crop
    scale = max(w / im.width, h / im.height)
    nw, nh = int(im.width * scale + 0.5), int(im.height * scale + 0.5)
    im = im.resize((nw, nh), Image.LANCZOS)
    left = (nw - w) // 2
    top = (nh - h) // 2
    page.paste(im.crop((left, top, left + w, top + h)), (x0, y0))


def number_badge(draw, cx, cy, num, r=13):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED, outline=(255, 255, 255), width=2)
    f = font(SANS_B, 15)
    tw = draw.textlength(str(num), font=f)
    draw.text((cx - tw / 2, cy - 8), str(num), font=f, fill=(255, 255, 255))


def chip(draw, x1, y1, text, fnt):
    w = draw.textlength(text, font=fnt) + 12
    h = 18
    x0 = x1 - w
    y0 = y1 - h
    draw.rounded_rectangle([x0, y0, x1, y1], radius=3, fill=RED)
    draw.text((x0 + 6, y0 + 3), text, font=fnt, fill=(255, 255, 255))


def status_pill(draw, x, y, status):
    f = font(SANS_B, 9)
    return draw_pill(draw, x, y, status, STATUS_BG[status], f)


def card(draw, page, x, y, w, h, story, lead=False):
    if lead:
        num, kicker, headline, deck, why, sources, status, chip_text, scene, pin = story
    else:
        num, kicker, headline, deck, sources, status, chip_text, scene, pin = story
        why = None
    img_h = 128 if lead else 96
    paste_scene(page, scene, (x, y, x + w, y + img_h))
    draw.rectangle([x, y, x + w, y + img_h], outline=(180, 180, 180), width=1)
    number_badge(draw, x + 16, y + 16, num, r=14 if lead else 12)
    chip(draw, x + w - 4, y + img_h - 4, chip_text, font(SANS_B, 11 if lead else 10))
    ty = y + img_h + 6
    kf = font(SANS_B, 12 if lead else 10)
    draw.text((x + 2, ty), kicker, font=kf, fill=RED_DK)
    ty += 17 if lead else 14
    hf = font(SERIF, 22 if lead else 15)
    hl = fit_lines(draw, headline, hf, w - 4, 2 if lead else 3)
    for ln in hl:
        draw.text((x + 2, ty), ln, font=hf, fill=INK)
        ty += 25 if lead else 18
    df = font(SERIF_R, 13 if lead else 11)
    dl = fit_lines(draw, deck, df, w - 4, 2)
    for ln in dl:
        draw.text((x + 2, ty), ln, font=df, fill=(40, 40, 40))
        ty += 16 if lead else 13
    if lead:
        wf = font(SERIF_I, 12)
        wl = fit_lines(draw, why, wf, w - 4, 1)
        for ln in wl:
            draw.text((x + 2, ty), ln, font=wf, fill=(90, 30, 30))
            ty += 15
    # source + pill at card bottom
    sf = font(SANS, 9)
    sy = y + h - 17
    draw.text((x + 2, sy + 2), sources, font=sf, fill=GREY)
    pw = draw.textlength(status, font=font(SANS_B, 9)) + 10
    status_pill(draw, x + w - pw - 2, sy, status)


def render():
    W, H = 1024, 1024
    page = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(page)
    MX = 14  # margin
    CW = W - 2 * MX  # 996

    # ---- masthead
    draw.rectangle([0, 0, W, 114], fill=NAVY)
    draw.text((MX, 8), "THE WORLD IN ONE DAY", font=font(SANS_B, 12), fill=GOLD)
    meta = "31 SOURCED STORIES \u00b7 13 DRAWN SCENES \u00b7 ALL TIMES UTC"
    mw = draw.textlength(meta, font=font(SANS_B, 11))
    draw.text((W - MX - mw, 9), meta, font=font(SANS_B, 11), fill=GOLD)
    draw.text((MX, 26), "Thursday 3 December 2026", font=font(SERIF, 54), fill=(255, 255, 255))
    draw.text((MX, 92), "Kyiv mall hit \u00b7 November past 2\u00b0C \u00b7 India backs 850-seat house \u00b7 Clipper flies past Earth",
              font=font(SANS, 14), fill=(220, 225, 235))
    draw.rectangle([0, 114, W, 117], fill=RED)

    # ---- numbers strip
    draw.rectangle([0, 117, W, 163], fill=NAVY2)
    draw.text((MX, 128), "THURSDAY", font=font(SANS_B, 12), fill=GOLD)
    draw.text((MX, 143), "IN NUMBERS", font=font(SANS_B, 12), fill=GOLD)
    x = MX + 96
    cell_w = (W - MX - x - 6) // 6
    for i, (big, label) in enumerate(NUMBERS):
        cx = x + i * cell_w
        if i:
            draw.line([cx - 6, 124, cx - 6, 156], fill=(60, 70, 95), width=1)
        draw.text((cx, 122), big, font=font(SERIF, 22), fill=(255, 255, 255))
        lf = font(SANS, 9)
        for j, ln in enumerate(wrap(draw, label, lf, cell_w - 8)):
            draw.text((cx, 146 + j * 10), ln, font=lf, fill=(190, 198, 214))

    # ---- leads
    gap = 8
    lw = (CW - 2 * gap) // 3
    ly, lh = 169, 262
    for i, story in enumerate(LEADS):
        card(draw, page, MX + i * (lw + gap), ly, lw, lh, story, lead=True)

    # ---- small cards rows
    sw = (CW - 4 * gap) // 5
    sh = 198
    for row in range(2):
        y = 439 + row * (sh + gap)
        for col in range(5):
            story = CARDS[row * 5 + col]
            card(draw, page, MX + col * (sw + gap), y, sw, sh, story)

    # ---- timeline strip
    ty = 849
    draw.rectangle([MX, ty, W - MX, ty + 20], fill=(238, 238, 238))
    draw.text((MX + 6, ty + 4), "THURSDAY TIMELINE", font=font(SANS_B, 10), fill=NAVY)
    tx = MX + 150
    tcell = (W - MX - tx) // 4
    for i, (t, label) in enumerate(TIMELINE):
        cx = tx + i * tcell
        draw.text((cx, ty + 4), t, font=font(SANS_B, 10), fill=RED_DK)
        lw_ = draw.textlength(t, font=font(SANS_B, 10))
        draw.text((cx + lw_ + 5, ty + 4), label, font=font(SANS, 10), fill=INK)

    # ---- bottom: map + also list
    by = 875
    bh = 116
    map_w = 330
    draw.rectangle([MX, by, MX + map_w, by + bh], outline=(160, 160, 160), width=1)
    draw.text((MX + 6, by + 3), "THE DAY ON THE MAP", font=font(SANS_B, 10), fill=NAVY)
    draw.text((MX + 6, by + 3 + 0), "", font=font(SANS_B, 10), fill=NAVY)
    mx0, my0 = MX, by + 18
    mw_, mh_ = map_w, bh - 18
    draw.rectangle([mx0, my0, mx0 + mw_, my0 + mh_], fill=MAPSEA)
    polys = [EURASIA, N_AMERICA, GREENLAND, S_AMERICA, AFRICA, AUSTRALIA,
             BORNEO, SUMATRA, NEWGUINEA, JAPAN, UK, NZ]
    for poly in polys:
        pts = [ (mx0 + (lon + 180) / 360 * mw_, my0 + (85 - lat) / 145 * mh_) for lon, lat in poly ]
        draw.polygon(pts, fill=MAPLAND, outline=(170, 155, 125))
    pins = [(s[0], s[-1]) for s in LEADS + CARDS if s[-1] is not None]
    # offset the two Washington pins (7 jobs, 10 senate) so both show
    pin_xy = {}
    for num, (lon, lat) in pins:
        px = mx0 + (lon + 180) / 360 * mw_
        py = my0 + (85 - lat) / 145 * mh_
        key = (round(px), round(py))
        if key in pin_xy:
            px += 12
            py -= 10
        pin_xy[key] = num
        r = 7
        draw.ellipse([px - r, py - r, px + r, py + r], fill=RED, outline=(255, 255, 255), width=1)
        f = font(SANS_B, 8)
        tw = draw.textlength(str(num), font=f)
        draw.text((px - tw / 2, py - 5), str(num), font=f, fill=(255, 255, 255))
    draw.text((MX + 6, by + bh - 12), "Pins match stories 1\u201313. 2 is global; 6 marks the Atlantic flyby.",
              font=font(SANS, 8), fill=GREY)

    # also list
    ax = MX + map_w + 10
    aw = W - MX - ax
    draw.text((ax, by), "ALSO ON THURSDAY 3 DECEMBER", font=font(SANS_B, 11), fill=RED_DK)
    draw.text((ax + aw - draw.textlength("18 MORE STORIES \u00b7 ALL SOURCED", font=font(SANS_B, 9)),
               by + 1), "18 MORE STORIES \u00b7 ALL SOURCED", font=font(SANS_B, 9), fill=NAVY)
    col_w = aw // 2
    af = font(SERIF_R, 10)
    bf = font(SANS_B, 10)
    sf = font(SANS, 8)
    for i, (num, region, text, src) in enumerate(ALSO):
        col = i // 9
        row = i % 9
        x = ax + col * col_w
        y = by + 17 + row * 10.5
        draw.text((x, y), f"{num}", font=bf, fill=RED_DK)
        nw = draw.textlength(f"{num} ", font=bf)
        draw.text((x + nw, y), f"{region}  ", font=bf, fill=INK)
        rw = draw.textlength(f"{region}  ", font=bf)
        # truncate text to fit column, keeping the source right-aligned
        t = text
        while draw.textlength(t, font=af) > col_w - nw - rw - 66 and len(t) > 4:
            t = t[:-1]
        if t != text:
            t = t.rstrip(" ,;:.") + "\u2026"
        draw.text((x + nw + rw, y), t, font=af, fill=INK)
        draw.text((x + col_w - draw.textlength(src, font=sf), y), src, font=sf, fill=GREY)

    # ---- footer
    fy = 995
    draw.rectangle([MX, fy - 3, W - MX, fy - 3], fill=RED)
    ef = font(SANS_B, 9)
    draw.text((MX, fy + 1), EXCLUDED, font=ef, fill=RED_DK)
    draw.text((MX, fy + 13),
              "Every story above happened or was first reported on Thursday 3 December 2026 (any time zone). Scenes are drawn, not photographs.",
              font=font(SANS, 9), fill=GREY)
    leg = "CONFIRMED 2+ outlets \u00b7 REPORTED one outlet \u00b7 OFFICIAL agency/data"
    draw.text((W - MX - draw.textlength(leg, font=font(SANS, 9)), fy + 13), leg,
              font=font(SANS, 9), fill=GREY)

    out = os.path.join(HERE, "entry.png")
    page.save(out, "PNG")
    print("saved", out, page.size, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    render()
