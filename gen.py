"""Render entry.png for make.fun news-image-20261126 (V98 layout).

Thursday 26 November 2026, 50 stories, 10+ regions.
Layout V98: masthead + DATE CHECK; 3 inverted heroes (text above,
art band below); 5x2 cards; ALSO in 2 columns; full-width map strip;
timeline strip; footer. All facts from the 26 Nov 2026 canon.
Drawn with Pillow at build time; main.py only copies the PNG.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 12
GUT = 8
PAPER = (247, 243, 232)
INK = (17, 17, 17)
NAVY = (15, 42, 68)
NAVY2 = (23, 58, 92)
RED = (179, 38, 30)
BLUE = (29, 78, 216)
GOLD = (201, 162, 39)
TEAL = (14, 116, 144)
GREY = (90, 90, 90)
LINE = (180, 175, 160)
CARD_BG = (255, 255, 255)
HERO_BG = (255, 255, 255)
MAP_BG = (214, 232, 240)
SEA = (190, 216, 230)

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONTB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(size, bold=False):
    return ImageFont.truetype(FONTB if bold else FONT, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns list of lines fitting width."""
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, width, fill=INK, leading=None,
               max_lines=None):
    """Draw wrapped text; returns (lines_used, bottom_y)."""
    lh = leading or int(fnt.size * 1.22)
    lines = wrap(draw, text, fnt, width)
    if max_lines:
        lines = lines[:max_lines]
    for i, line in enumerate(lines):
        draw.text((x, y + i * lh), line, font=fnt, fill=fill)
    return len(lines), y + len(lines) * lh


def box(draw, xy, fill=None, outline=None, width=1):
    draw.rectangle(xy, fill=fill, outline=outline, width=width)


def rects_overlap(a, b):
    return not (a[2] <= b[0] or b[2] <= a[0] or a[3] <= b[1] or b[3] <= a[1])


def inside(inner, outer):
    return (inner[0] >= outer[0] and inner[1] >= outer[1]
            and inner[2] <= outer[2] and inner[3] <= outer[3])


TEXT_BOXES = []  # (x0, y0, x1, y1) of every text block, for art asserts
ART_BOXES = []   # (x0, y0, x1, y1) of every art element


def note_text(x0, y0, x1, y1):
    TEXT_BOXES.append((x0, y0, x1, y1))


def note_art(x0, y0, x1, y1):
    ART_BOXES.append((x0, y0, x1, y1))

# ---------------------------------------------------------------- heroes
# Inverted heroes: kicker + headline + body + WHY IT MATTERS on top,
# art band drawn below each hero block.
HEROES = [
    {
        "kick": "HERO 1  |  CULTURE  |  NEW YORK",
        "head": "MACY'S 100TH PARADE POSTPONED",
        "sub": "First weather delay ever",
        "body": "Thanksgiving Day parade delayed by a huge East Coast "
                "storm. Wind warning from 10:00 Thu, gusts to 60 mph; "
                "balloons banned over 23 mph sustained.",
        "why": "WHY IT MATTERS: America's most iconic Thanksgiving "
               "parade, in its 100th year, delayed by weather for the "
               "first time - the story that defined Thanksgiving Day.",
        "num": "100TH",
        "art": "balloon",
    },
    {
        "kick": "HERO 2  |  WAR  |  STRAIT OF HORMUZ  [CL]",
        "head": "IRGC CLAIMS 2 TANKERS HIT BY MINES",
        "sub": "Supertanker carried 2M barrels",
        "body": "Iran's IRGC claims two tankers exploded and burned "
                "after hitting sea mines north of Khasab, Oman. Claim "
                "not independently verified.",
        "why": "WHY IT MATTERS: the Iran war widened on the day itself "
               "- an unverified claim that moved oil and raised the "
               "stakes in the world's busiest oil chokepoint.",
        "num": "2M BARRELS",
        "art": "tanker",
    },
    {
        "kick": "HERO 3  |  ECONOMY  |  GLOBAL MARKETS",
        "head": "TRUMP TARIFFS: MARKETS REBOUND",
        "sub": "Salvo judged milder than feared",
        "body": "Europe and Asia rebound: STOXX 600 +1.6%, MSCI +0.4%. "
                "Tariffs on 14 partners, China 20% top, will not stack "
                "on July rates; Wall St shut for holiday.",
        "why": "WHY IT MATTERS: the world's biggest economic-policy "
               "story - markets judged the salvo milder than feared, "
               "a relief rally across Europe and Asia.",
        "num": "14 PARTNERS",
        "art": "chart",
    },
]

# ----------------------------------------------------------------- cards
# 10 supporting stories. Every card carries its literal tag:
# [C] confirmed, [R] reported, [CL] claim.
CARDS = [
    ("GAZA  [C]",
     "Israel kills Hamas education deputy",
     "Strike on Deir al-Balah flat kills Khaled Abu Nada and his "
     "wife. 9 Palestinians killed overnight, 3rd night running."),
    ("KYIV  [C]",
     "Russian missiles hit Kyiv mall",
     "Ballistic missiles + 113 drones overnight; mall in Desnianskyi "
     "hit, 7 wounded, 2 seriously, says Mayor Klitschko."),
    ("BOGOR  [C]",
     "Flooded gold mine: 13 dead, 13 missing",
     "Illegal gold mine in Bogor, Indonesia, floods ~100 m "
     "underground after heavy rain. Toll updated 26 Nov."),
    ("NETANYAHU  [C]",
     "Judge urges bribery charge dropped",
     "Judge in PM Netanyahu's corruption trial recommends prosecutors "
     "drop Case 4000, the only bribery charge."),
    ("NORTH KOREA  [C]",
     "Kim tours nuclear plant",
     "Kim Jong Un visits a nuclear-material plant and urges wider "
     "use of tactical nuclear weapons, state media say."),
    ("SPACEX  [C]",
     "FCC clears 1M space data satellites",
     "FCC authorises SpaceX Starmind: up to 1 million orbital compute "
     "modules. Approved 25 Nov, reported widely 26 Nov."),
    ("UNITED KINGDOM  [C]",
     "Net migration falls to 77,000",
     "Lowest since 1997 outside the pandemic, ONS figures to "
     "June 2026 show. Sharp fall on the year."),
    ("RUSSIA  [C]",
     "Record post-Soviet military budget",
     "Russia approves a record post-Soviet-era military budget, "
     "as the war in Ukraine grinds on."),
    ("BANGKOK  [C]",
     "Bangkok oil depot blast injures 7",
     "Explosion at a Bangkok oil depot injures 7 and triggers an "
     "evacuation warning; fire controlled in ~30 minutes."),
    ("GERMANY  [C]",
     "2 held over synagogue attack plot",
     "Two Iraqi suspects arrested in Cologne and Heidelberg over a "
     "plot to attack a synagogue in late March."),
]

# ------------------------------------------------------------------ ALSO
# 37 more stories, 2 columns. Every item carries its literal tag.
# Any 25 Nov item carries [CL] AND the words "25 Nov".
ALSO = [
    "Eisenkot wins first Israel coalition deal [C]",
    "Merz warns Russia's ambitions go beyond Ukraine [C]",
    "UK on alert over drone threat to air bases [C]",
    "Norse Atlantic suspends all flights, warns of bankruptcy [C]",
    "Poundland enters administration, 11,000 jobs at risk [C]",
    "Malaysia sues Google for $146m over harmful content [C]",
    "Kenya court halts US-backed Ebola facility [C]",
    "Belarus offers to fly Zelensky to Moscow; he refuses [C]",
    'Kushner calls Putin a "grandmaster of politics" [C]',
    "Estonia decides to close its border [C]",
    "Copernicus confirms longest stretch above 2 degC warming [C]",
    "Nvidia halts AI server shipments to 4 countries [R]",
    "US Bitcoin funds hit a record $4.94bn [C]",
    "Hernandez de Cos named ECB president [C]",
    "Musk unveils $18bn plan: 2 SpaceX shares per US child [C]",
    "Cairo tanker blast kills 31 [CL] 25 Nov",
    "Cartagena hostages freed, 76 people [CL] 25 Nov",
    "Indonesia faces 18% tariff in US salvo [C]",
    "Ukraine drones hit Savasleyka base, damage 5 aircraft [C]",
    "Saudi defences down 2 ballistic missiles over Riyadh [C]",
    "Gold $3,572/oz, down 0.2% on the day [C]",
    "Nvidia -3.91% to $149.30, $2.3tn off October peak [C]",
    "S&P futures +0.5% as Wall St shuts for Thanksgiving [C]",
    "OPEC+ meets 29 Nov on 2027 output [C]",
    "Houthis claim strike on Riyadh financial district [CL] 25 Nov",
    "DR Congo Ebola outbreak reaches 12,021 cases [C]",
    "UN rights chief Turk warns of widening atrocity risk [C]",
    "Kharkiv couple, 37 and 38, killed in apartment strike [C]",
    "18 wounded in Kryvyi Rih strike [C]",
    "Subkhankulovo pump station burns in Bashkortostan [C]",
    "Philadelphia's Thanksgiving parade also cancelled [C]",
    "NBC airs 2025 parade Thu; live 2026 parade Sat [C]",
    "NYC Mayor Mamdani to miss Sat parade after foot surgery [C]",
    "Macy's balloons inflated Wed, deflated again [C]",
    "Dollar flat at 103.71 [C]",
    "WTI +0.2% to $83.32 [C]",
    "EU faces 15% tariff in US salvo [C]",
]

# -------------------------------------------------------------------- map
# (label, lon, lat, label dx, label dy) - dots >=18px, dot-to-label
# gap >=9px, labels pairwise non-touching (asserted in render()).
MAP_POINTS = [
    ("NEW YORK", -74.0, 40.7, -78, -19),
    ("HORMUZ", 56.5, 26.5, 26, 19),
    ("KYIV", 30.5, 50.4, 26, -19),
    ("GAZA", 34.5, 31.5, -62, 19),
    ("LONDON", -0.1, 51.5, -70, -19),
    ("BERLIN", 13.4, 52.5, 26, -18),
    ("BOGOR", 106.8, -6.6, -30, -19),
    ("BANGKOK", 100.5, 13.8, 26, 19),
    ("PYONGYANG", 125.8, 39.0, 26, 19),
    ("NAIROBI", 36.8, -1.3, 26, -24),
]

# Simplified continent polygons (lon, lat) - drawn before map header.
LAND = [
    [(-168, 66), (-140, 70), (-120, 71), (-95, 69), (-75, 62), (-60, 47),
     (-70, 42), (-75, 35), (-80, 26), (-90, 21), (-97, 16), (-105, 20),
     (-115, 30), (-125, 40), (-125, 49), (-150, 60), (-168, 66)],
    [(-75, 10), (-60, 8), (-50, 0), (-40, -5), (-35, -8), (-48, -15),
     (-58, -25), (-65, -35), (-70, -45), (-73, -53), (-70, -35),
     (-80, -20), (-80, -5), (-77, 5), (-75, 10)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 53), (8, 57), (18, 56),
     (21, 55), (28, 59), (30, 60), (23, 65), (18, 69), (12, 70), (5, 60),
     (-5, 58), (-10, 54), (-10, 50), (-10, 43), (-10, 36)],
    [(30, 36), (36, 36), (43, 40), (48, 42), (50, 45), (58, 47), (60, 55),
     (68, 68), (75, 72), (90, 75), (110, 74), (130, 72), (150, 70),
     (170, 66), (178, 65), (170, 60), (160, 60), (140, 55), (135, 43),
     (127, 40), (120, 35), (110, 20), (105, 10), (100, 8), (95, 16),
     (90, 22), (80, 15), (75, 8), (70, 20), (60, 25), (55, 26), (50, 29),
     (45, 30), (40, 32), (35, 36), (30, 36)],
    [(95, -12), (110, -20), (115, -32), (125, -33), (135, -35), (145, -38),
     (150, -37), (153, -27), (146, -19), (142, -11), (135, -12), (130, -13),
     (122, -14), (114, -22), (105, -20), (95, -12)],
    [(17, 35), (20, 32), (25, 32), (30, 31), (35, 28), (40, 20), (43, 12),
     (48, 11), (51, 12), (45, 5), (40, -2), (35, -10), (30, -18), (25, -25),
     (20, -30), (17, -33), (15, -25), (12, -18), (10, -10), (9, -2),
     (10, 4), (8, 5), (12, 12), (15, 20), (17, 28), (17, 35)],
]

# -------------------------------------------------------------- timeline
TIMELINE = [
    ("00:30", "Kyiv hit by missiles + 113 drones"),
    ("10:00", "NYC high wind warning begins"),
    ("MORNING", "Europe markets rebound on tariffs"),
    ("MIDDAY", "IRGC mine claim shakes Hormuz"),
    ("EVENING", "Bogor toll updated: 13 dead, 13 missing"),
    ("SAT 28 NOV", "Macy's parade rescheduled, 08:30 ET"),
]

# ---------------------------------------------------------------- drawing

def draw_masthead(d):
    box(d, (0, 0, W, 62), fill=NAVY)
    d.text((MARGIN, 8), "THE WORLD IN ONE DAY", font=font(30, True),
           fill=(255, 255, 255))
    note_text(MARGIN, 8, MARGIN + 430, 44)
    d.text((W - MARGIN - 470, 10), "THURSDAY 26 NOVEMBER 2026",
           font=font(20, True), fill=(255, 214, 90))
    note_text(W - MARGIN - 470, 10, W - MARGIN, 38)
    d.text((MARGIN, 44), "50 STORIES  |  10+ REGIONS  |  ONE DAY",
           font=font(11, True), fill=(170, 205, 230))
    note_text(MARGIN, 44, MARGIN + 330, 60)
    d.text((W - MARGIN - 210, 44), "NEWS-IMAGE-20261126",
           font=font(11, True), fill=(170, 205, 230))
    note_text(W - MARGIN - 210, 44, W - MARGIN, 60)


def draw_datecheck(d):
    y0, y1 = 68, 106
    box(d, (MARGIN, y0, W - MARGIN, y1), fill=(255, 243, 205),
        outline=GOLD, width=2)
    line1 = ("DATE CHECK - Thu 26 Nov 2026: Macy's postponed, Hormuz mine "
             "claim, tariffs rebound - all 26 Nov.")
    f1 = font(11, True)
    w1 = d.textlength(line1, font=f1)
    assert MARGIN + 8 + w1 <= W - MARGIN - 8, "date-check line1 overflows"
    d.text((MARGIN + 8, y0 + 3), line1, font=f1, fill=INK)
    note_text(MARGIN + 8, y0 + 3, MARGIN + 8 + w1, y0 + 19)
    # Line 2 measured: 1053px at size 10 overflows the 984px box, so it
    # renders at size 9 (948px) with the full text kept.
    line2 = ("LEFT OUT (not 26 Nov): COP31 fail 22 Nov - Shenzhou-24 25 Nov "
             "- Cairo tanker 31 dead 25 Nov - Cartagena hostages 25 Nov - "
             "Australia-Solomon pact 25 Nov - UK energy +26% 25 Nov - "
             "Huawei verdict 24 Nov.")
    f2 = font(9)
    w2 = d.textlength(line2, font=f2)
    assert MARGIN + 8 + w2 <= W - MARGIN - 8, (
        f"date-check line2 {w2:.0f}px overflows canvas")
    d.text((MARGIN + 8, y0 + 20), line2, font=f2, fill=(60, 60, 60))
    note_text(MARGIN + 8, y0 + 20, MARGIN + 8 + w2, y1 - 3)


def draw_balloon(d, x0, y0, x1, y1):
    cx = (x0 + x1) // 2
    cy = (y0 + y1) // 2 - 6
    rx, ry = (x1 - x0) // 2 - 14, (y1 - y0) // 2 - 8
    d.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), fill=RED,
              outline=(120, 20, 15), width=2)
    note_art(cx - rx, cy - ry, cx + rx, cy + ry)
    d.ellipse((cx - rx // 2, cy - ry, cx + rx // 2, cy + ry),
              fill=(255, 255, 255))
    note_art(cx - rx // 2, cy - ry, cx + rx // 2, cy + ry)
    d.rectangle((cx - 16, y1 - 16, cx + 16, y1 - 4), fill=(90, 60, 20))
    note_art(cx - 16, y1 - 16, cx + 16, y1 - 4)
    d.line((cx - rx + 18, cy + ry - 4, cx - 12, y1 - 16), fill=INK, width=2)
    d.line((cx + rx - 18, cy + ry - 4, cx + 12, y1 - 16), fill=INK, width=2)
    d.text((x0 + 8, y0 + 4), "100TH PARADE", font=font(10, True),
           fill=(255, 255, 255))
    note_art(x0 + 8, y0 + 4, x0 + 110, y0 + 18)


def draw_tanker(d, x0, y0, x1, y1):
    d.polygon([(x0 + 14, y1 - 26), (x1 - 14, y1 - 26), (x1 - 40, y1 - 8),
               (x0 + 40, y1 - 8)], fill=(40, 40, 40))
    note_art(x0 + 14, y1 - 26, x1 - 14, y1 - 8)
    d.rectangle((x0 + 60, y1 - 46, x0 + 110, y1 - 26), fill=(200, 60, 30))
    note_art(x0 + 60, y1 - 46, x0 + 110, y1 - 26)
    d.rectangle((x1 - 110, y1 - 44, x1 - 60, y1 - 26), fill=(200, 60, 30))
    note_art(x1 - 110, y1 - 44, x1 - 60, y1 - 26)
    cx = (x0 + x1) // 2
    for i, r in enumerate((26, 18, 11)):
        d.ellipse((cx - r, y0 + 8 + i * 12, cx + r, y0 + 8 + i * 12 + 2 * r),
                  fill=(120, 120, 120))
        note_art(cx - r, y0 + 8 + i * 12, cx + r, y0 + 8 + i * 12 + 2 * r)
    d.text((x0 + 8, y0 + 4), "STRAIT OF HORMUZ", font=font(10, True),
           fill=(255, 255, 255))
    note_art(x0 + 8, y0 + 4, x0 + 150, y0 + 18)


def draw_chart(d, x0, y0, x1, y1):
    pts = [(x0 + 16, y1 - 18), (x0 + 60, y1 - 44), (x0 + 100, y1 - 34),
           (x0 + 150, y1 - 58), (x0 + 200, y1 - 48), (x0 + 250, y1 - 70),
           (x1 - 16, y1 - 62)]
    for i in range(len(pts) - 1):
        d.line([pts[i], pts[i + 1]], fill=(16, 120, 60), width=5)
    for p in pts:
        d.ellipse((p[0] - 5, p[1] - 5, p[0] + 5, p[1] + 5),
                  fill=(16, 120, 60))
    note_art(x0 + 16, y1 - 75, x1 - 16, y1 - 13)
    d.text((x0 + 8, y0 + 4), "STOXX +1.6%", font=font(10, True),
           fill=(255, 255, 255))
    note_art(x0 + 8, y0 + 4, x0 + 100, y0 + 18)


ART_FNS = {"balloon": draw_balloon, "tanker": draw_tanker,
           "chart": draw_chart}
ART_BG = {"balloon": (90, 140, 190), "tanker": (30, 80, 110),
          "chart": (20, 90, 70)}


def draw_heroes(d):
    y0, y1 = 112, 372
    cw = (W - 2 * MARGIN - 2 * GUT) // 3
    for i, h in enumerate(HEROES):
        x0 = MARGIN + i * (cw + GUT)
        x1 = x0 + cw
        box(d, (x0, y0, x1, y1), fill=HERO_BG, outline=LINE, width=1)
        # Kick (9B) + right-aligned num (10B): at 10B/11B the HERO 2
        # kick (245px) + num (79px) = 332px > 312px usable and the two
        # ran together; at 9B/10B the widest pair is 293px, gap >= 8px.
        kick_fnt, num_fnt = font(9, True), font(10, True)
        kw = d.textlength(h["kick"], font=kick_fnt)
        nw = d.textlength(h["num"], font=num_fnt)
        assert kw + 8 + nw <= cw - 16, (
            f"hero {i + 1} header {kw + nw:.0f}px overflows {cw - 16}px")
        d.text((x0 + 8, y0 + 6), h["kick"], font=kick_fnt, fill=RED)
        note_text(x0 + 8, y0 + 6, x0 + 8 + kw, y0 + 20)
        d.text((x1 - 8 - nw, y0 + 6), h["num"], font=num_fnt,
               fill=RED)
        note_text(x1 - 8 - nw, y0 + 6, x1 - 8, y0 + 20)
        n, y = text_block(d, x0 + 8, y0 + 24, h["head"], font(16, True),
                          cw - 16, leading=19, max_lines=2)
        note_text(x0 + 8, y0 + 24, x1 - 8, y)
        by = y + 2
        n, y = text_block(d, x0 + 8, by, h["sub"], font(11, True),
                          cw - 16, fill=BLUE, leading=14, max_lines=1)
        note_text(x0 + 8, by, x1 - 8, y)
        by = y + 4
        n, y = text_block(d, x0 + 8, by, h["body"], font(10, True),
                          cw - 16, leading=13, max_lines=3)
        note_text(x0 + 8, by, x1 - 8, y)
        by = y + 4
        n, y = text_block(d, x0 + 8, by, h["why"], font(10),
                          cw - 16, fill=(60, 60, 60), leading=12,
                          max_lines=3)
        note_text(x0 + 8, by, x1 - 8, y)
        # art band below the text (inverted hero)
        ax0, ay0, ax1, ay1 = x0 + 8, y1 - 84, x1 - 8, y1 - 8
        ART_BANDS.append((ax0, ay0, ax1, ay1))
        box(d, (ax0, ay0, ax1, ay1), fill=ART_BG[h["art"]])
        ART_FNS[h["art"]](d, ax0, ay0, ax1, ay1)

def draw_cards(d):
    y0 = 378
    cw = (W - 2 * MARGIN - 4 * GUT) // 5
    rh, rg = 118, 6
    for i, (tag, head, body) in enumerate(CARDS):
        col, row = i % 5, i // 5
        x0 = MARGIN + col * (cw + GUT)
        y = y0 + row * (rh + rg)
        box(d, (x0, y, x0 + cw, y + rh), fill=CARD_BG, outline=LINE,
            width=1)
        d.text((x0 + 8, y + 6), tag, font=font(10, True), fill=RED)
        note_text(x0 + 8, y + 6, x0 + cw - 8, y + 20)
        n, yb = text_block(d, x0 + 8, y + 22, head, font(11, True),
                           cw - 16, leading=14, max_lines=2)
        note_text(x0 + 8, y + 22, x0 + cw - 8, yb)
        n, yb = text_block(d, x0 + 8, yb + 3, body, font(10), cw - 16,
                           leading=12.5, max_lines=4)
        note_text(x0 + 8, yb - 4 * 12.5, x0 + cw - 8, yb)


def draw_also(d):
    y0 = 626
    d.text((MARGIN, y0), "ALSO TODAY  -  37 MORE STORIES",
           font=font(13, True), fill=NAVY)
    note_text(MARGIN, y0, MARGIN + 320, y0 + 16)
    fnt = font(10)
    col_w = 492
    for half, x0 in ((ALSO[:19], MARGIN), (ALSO[19:], MARGIN + 508)):
        y = y0 + 20
        for item in half:
            d.text((x0, y), item, font=fnt, fill=INK)
            note_text(x0, y, x0 + col_w, y + 11)
            y += 11


def draw_map(d):
    y0, y1 = 858, 940
    box(d, (MARGIN, y0, W - MARGIN, y1), fill=MAP_BG, outline=LINE,
        width=1)
    # land polygons FIRST, header AFTER them (V98 rule)
    def px(lon, lat):
        return (MARGIN + (lon + 180) * (W - 2 * MARGIN) / 360.0,
                878 + (75 - lat) * 62.0 / 130.0)
    for poly in LAND:
        d.polygon([px(lon, lat) for lon, lat in poly],
                  fill=(208, 203, 168), outline=(150, 145, 125))
    hdr_text = "WHERE IT HAPPENED  -  10 PLACES"
    hdr_fnt = font(11, True)
    hdr_w = d.textlength(hdr_text, font=hdr_fnt)
    hdr_box = (MARGIN + 8, y0 + 4, MARGIN + 8 + hdr_w, y0 + 18)
    d.text((MARGIN + 8, y0 + 4), hdr_text, font=hdr_fnt, fill=NAVY)
    note_text(MARGIN + 8, y0 + 4, MARGIN + 8 + hdr_w, y0 + 18)
    fnt = font(9, True)
    labels = []
    for name, lon, lat, dx, dy in MAP_POINTS:
        cx, cy = px(lon, lat)
        d.ellipse((cx - 9, cy - 9, cx + 9, cy + 9), fill=RED,
                  outline=(255, 255, 255), width=2)
        w = d.textlength(name, font=fnt)
        if dx > 0:
            lx0 = cx + dx
        else:
            lx0 = cx + dx - w
        if dy > 0:
            ly0 = cy + dy
        else:
            ly0 = cy + dy - 12
        lab = (lx0, ly0, lx0 + w, ly0 + 12)
        rect = (lx0 - 2, ly0 - 1, lx0 + w + 2, ly0 + 13)
        if rects_overlap(rect, hdr_box):
            # flip the label to the other side of its dot so it can
            # never cover the map header (NEW YORK did: its box sat
            # at y 863-875 right over the header row 862-876)
            ly0 = cy - dy if dy < 0 else cy - dy - 12
            lab = (lx0, ly0, lx0 + w, ly0 + 12)
            rect = (lx0 - 2, ly0 - 1, lx0 + w + 2, ly0 + 13)
        assert not rects_overlap(rect, hdr_box), (
            f"map label {name} covers map header")
        assert inside(lab, (MARGIN, y0, W - MARGIN, y1)), (
            f"map label {name} outside map box")
        labels.append((name, lab,
                       (cx - 9, cy - 9, cx + 9, cy + 9)))
        d.rectangle(rect, fill=(255, 255, 255))
        d.text((lx0, ly0), name, font=fnt, fill=INK)
        note_text(lx0, ly0, lx0 + w, ly0 + 12)
    return labels


def draw_timeline(d):
    y0 = 946
    d.text((MARGIN, y0), "THE DAY IN ORDER", font=font(11, True),
           fill=NAVY)
    note_text(MARGIN, y0, MARGIN + 160, y0 + 14)
    ly = y0 + 26
    d.line((MARGIN + 20, ly, W - MARGIN - 20, ly), fill=NAVY, width=2)
    for i, (t, txt) in enumerate(TIMELINE):
        # dots re-spaced 80 + i*170 (was 72 + i*176): first/last
        # description blocks now fit fully inside the canvas
        cx = MARGIN + 68 + i * 170
        d.ellipse((cx - 6, ly - 6, cx + 6, ly + 6), fill=GOLD,
                  outline=NAVY, width=2)
        # time label sits right of its dot, on the line row - never on
        # the header row (the old (cx-34, y0+2) put "00:30" over the
        # "D" of "THE DAY IN ORDER") and clear of the next dot
        tfnt = font(9, True)
        tw = d.textlength(t, font=tfnt)
        tx = min(cx + 10, W - MARGIN - tw)
        assert tx >= cx + 8, f"timeline time {t!r} touches its dot"
        assert tx + tw <= W - MARGIN, f"timeline time {t!r} overflows"
        d.text((tx, ly - 5), t, font=tfnt, fill=RED)
        note_text(tx, ly - 5, tx + tw, ly + 7)
        # description clamped fully inside the canvas
        dx0 = min(max(cx - 78, MARGIN), W - MARGIN - 156)
        n, yb = text_block(d, dx0, ly + 10, txt, font(9), 156,
                           leading=11, max_lines=2)
        note_text(dx0, ly + 10, dx0 + 156, yb)
        assert dx0 >= MARGIN and dx0 + 156 <= W - MARGIN, (
            f"timeline desc {t!r} overflows canvas edge")
        assert yb <= H, f"timeline desc {t!r} overflows bottom"


def draw_footer(d):
    y0 = 990
    d.text((MARGIN, y0),
           "Sources: Reuters, AP, BBC, CNN, UKMTO, ONS, KCNA, FCC, NPR. "
           "All events 26 Nov 2026 unless marked.  [C] confirmed  "
           "[R] reported  [CL] claim.",
           font=font(9), fill=GREY)
    note_text(MARGIN, y0, W - MARGIN, y0 + 12)
    d.text((MARGIN, y0 + 13),
           "One image, one day: Thursday 26 November 2026. "
           "Drawn from the 26 Nov 2026 canon; no external images.",
           font=font(9), fill=GREY)
    note_text(MARGIN, y0 + 13, W - MARGIN, y0 + 25)


def check_map_labels(labels):
    # Hard all-pairs check: EVERY dot centre must sit >= 9px from EVERY
    # label box (own pair included). The old check only measured each
    # label against its OWN dot, so it missed cross-pair collisions:
    # the PYONGYANG dot centre sat INSIDE the BOGOR label box (0.0px,
    # red circle over the "OR" of BOGOR) and the HORMUZ dot centre was
    # only 5.7px from the NAIROBI label box. Both must fail the build.
    for dname, _dlab, ddot in labels:
        dcx = (ddot[0] + ddot[2]) / 2.0
        dcy = (ddot[1] + ddot[3]) / 2.0
        for lname, llab, _ldot in labels:
            nx = max(llab[0], min(dcx, llab[2]))
            ny = max(llab[1], min(dcy, llab[3]))
            dist = ((dcx - nx) ** 2 + (dcy - ny) ** 2) ** 0.5
            assert dist >= 9 - 0.01, (
                f"map dot {dname} centre {dist:.1f}px from label "
                f"{lname} box (< 9px)")
    for i in range(len(labels)):
        for j in range(i + 1, len(labels)):
            a, b = labels[i][1], labels[j][1]
            assert not rects_overlap(a, b), (
                f"map labels {labels[i][0]} / {labels[j][0]} touch")


def render():
    assert len(HEROES) == 3 and len(CARDS) == 10 and len(ALSO) == 37
    assert 3 + 10 + 37 == 50, "must total 50 stories"
    assert len(MAP_POINTS) >= 10, "need 10+ regions"
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    draw_datecheck(d)
    draw_heroes(d)
    draw_cards(d)
    draw_also(d)
    labels = draw_map(d)
    draw_timeline(d)
    draw_footer(d)
    # asserts: every art element inside its art band, clear of all text
    for art in ART_BOXES:
        assert any(inside(art, band) for band in ART_BANDS), (
            f"art {art} outside its art band")
    for art in ART_BOXES:
        for txt in TEXT_BOXES:
            assert not rects_overlap(art, txt), (
                f"art {art} overlaps text {txt}")
    check_map_labels(labels)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "entry.png")
    img.save(out, optimize=True)
    size = os.path.getsize(out)
    assert size <= 1048576, f"entry.png {size} bytes over 1 MiB"
    assert img.size == (1024, 1024)
    print(f"entry.png {size} bytes 1024x1024 stories=50 regions=10+")
    return out


ART_BANDS = []


if __name__ == "__main__":
    render()
