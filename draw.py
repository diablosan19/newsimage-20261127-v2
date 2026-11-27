#!/usr/bin/env python3
"""Draw the 27 November 2026 world front page (1024x1024 PNG).

All artwork is drawn with PIL primitives. No photographs, no external
assets, no network at runtime. Every story below was first reported on
Friday 27 November 2026 (UTC times shown) by a wire or primary source
and confirmed by a second source; prior-day stories are listed only in
the DATE CHECK box, never as headlines.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (24, 24, 28)
NAVY = (18, 38, 66)
RED = (178, 34, 34)
TEAL = (14, 90, 86)
GOLD = (176, 132, 24)
GREY = (96, 96, 100)
LIGHT = (232, 226, 214)
SKY = (186, 214, 232)

FD = "/usr/share/fonts/truetype/dejavu/"
SERIF = FD + "DejaVuSerif-Bold.ttf"
SERIF_R = FD + "DejaVuSerif.ttf"
SANS = FD + "DejaVuSans.ttf"
SANS_B = FD + "DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Wrap text at word boundaries only; never split a word."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, max_w, fill=INK, leading=None, max_lines=None):
    lines = wrap(draw, text, fnt, max_w)
    if max_lines:
        lines = lines[:max_lines]
    lh = leading or int(fnt.size * 1.22)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def label_chip(draw, x, y, text, fill, fg=(255, 255, 255)):
    f = font(SANS_B, 9)
    w = int(draw.textlength(text, font=f)) + 10
    draw.rounded_rectangle([x, y, x + w, y + 15], radius=3, fill=fill)
    draw.text((x + 5, y + 2), text, font=f, fill=fg)
    return x + w + 4


# ---------------------------------------------------------------- stories
# (num, headline, deck, source, label, utc, region, field, pin lon/lat)
LEADS = [
    (1, "KIM ORDERS WIDER TACTICAL NUCLEAR DEPLOYMENT",
     "North Korea's leader inspects nuclear-weapons sites and calls for tactical arms to be spread more widely.",
     "KCNA", "REPORTED", "01:03", "East Asia", "Nuclear", (127.0, 39.0)),
    (2, "UKRAINE DRONES HIT RUSSIAN OIL HUB, REFINERY, POWER PLANT",
     "An overnight blitz strikes a pipeline hub, a refinery and a power station deep inside Russia.",
     "KYIV CLAIM", "REPORTED", "02:04", "East Europe", "Conflict", (37.0, 55.0)),
    (3, "EU SUMMIT ENDS IN DISARRAY OVER UKRAINE AID",
     "Leaders split on a \u20ac45bn loan for Kyiv as a possible Le Pen victory in France alarms capitals.",
     "EURONEWS", "REPORTED", "07:10", "West Europe", "Politics", (4.4, 50.8)),
]

PANELS = [
    (4, "UK NET MIGRATION FALLS TO LOWEST SINCE 1997",
     "ONS: net migration lowest since 1997.",
     "ONS", "OFFICIAL", "05:22", "West Europe", "Migration", (-0.1, 51.5)),
    (5, "US APPROVES $621.9M IN NEW UKRAINE DEFENCE AID",
     "Washington clears a fresh aid package.",
     "US GOVT", "OFFICIAL", "02:03", "North America", "Defence", (-77.0, 38.9)),
    (6, "DIESEL TANKER CAPSIZES OFF IBIZA; ONE KILLED",
     "Tanker carried up to 7,000t of diesel.",
     "BBC", "CONFIRMED", "03:31", "West Europe", "Shipping", (1.4, 38.9)),
    (7, "MUSK: EVERY US CHILD TO GET TWO SPACEX SHARES",
     "Musk: every US child gets two shares.",
     "MUSK", "CLAIM", "01:49", "North America", "Tech", (-97.0, 30.0)),
    (8, "NEW ZEALAND FINAL COUNT CONFIRMS PARLIAMENT",
     "Final count confirms parliament.",
     "ELECTORAL", "OFFICIAL", "04:04", "Oceania", "Elections", (174.8, -41.3)),
    (9, "ARGENTINA BARS CENTRAL BANK FROM PRINTING MONEY",
     "Senate also suspends 2027 primaries.",
     "SENATE", "CONFIRMED", "00:00", "South America", "Economy", (-58.4, -34.6)),
    (10, "IRAQ JAILS 11 FOR 15 YEARS OVER OIL SMUGGLING",
     "Court jails 11 for 15 years each.",
     "COURT", "OFFICIAL", "02:03", "Middle East", "Courts", (44.4, 33.3)),
    (11, "IRAN VOWS TO PRESS ON WITH NUCLEAR PROGRAMME",
     "Tehran presses on despite pressure.",
     "TEHRAN", "REPORTED", "02:04", "Middle East", "Nuclear", (51.4, 35.7)),
    (12, "300 RUSSIANS KILLED BACKING MALI JUNTA",
     "Leak reveals 300+ Russians killed in Mali.",
     "LEAK", "REPORTED", "06:30", "Africa", "Conflict", (-8.0, 17.6)),
    (13, "AUSTRALIA PASSES 20% GAS RESERVATION SCHEME",
     "Gas plan passes with Labor support.",
     "PARLIAMENT", "CONFIRMED", "06:40", "Oceania", "Energy", (149.1, -35.3)),
]

LISTED = [
    (14, "Kim halts military support for Russia", "Ukrainian intelligence says Pyongyang froze arms aid to Moscow.", "KYIV INTEL", "CLAIM", "01:06", "East Asia", "Diplomacy"),
    (15, "Russia lost 55,000 troops in 25 days, Kyiv says", "Ukraine claims a record monthly toll for Moscow's forces.", "KYIV CLAIM", "CLAIM", "02:03", "East Europe", "Conflict"),
    (16, "Ukraine says laser downed Russian jet drone", "Kyiv says a laser weapon destroyed a jet-powered drone.", "KYIV CLAIM", "CLAIM", "02:06", "East Europe", "Defence"),
    (17, "Israel warns Iran is building chemical weapons", "Israel cautions Tehran is formulating a chemical weapons programme.", "JERUSALEM", "CLAIM", "02:04", "Middle East", "Conflict"),
    (18, "Gulf states denounce attack on Kuwait site", "The GCC condemns the strike on a vital Kuwaiti site.", "GCC", "REPORTED", "02:06", "Middle East", "Diplomacy"),
    (19, "Yemen urges action over Red Sea Houthi threat", "Sanaa calls for stronger international action against the Houthis.", "SANAA", "REPORTED", "02:03", "Middle East", "Conflict"),
    (20, "Iraq blocks two Kurdistan border crossings", "Baghdad moves to assert control at crossings with Syria and Iran.", "BAGHDAD", "REPORTED", "01:30", "Middle East", "Politics"),
    (21, "Iraq jails eight French IS members for life", "A court hands life terms to eight French citizens in IS trials.", "COURT", "OFFICIAL", "02:06", "Middle East", "Courts"),
    (22, "China vows retaliation over US tariff plan", "Beijing says it will answer Washington's proposed duties on 14 economies.", "BEIJING", "REPORTED", "01:30", "East Asia", "Trade"),
    (23, "US tech curbs hobble China's next AI systems", "American defences are slowing China's next generation of AI, reports say.", "REPORTS", "REPORTED", "02:04", "East Asia", "Tech"),
    (24, "Poland signs defence data pact with Palantir", "Warsaw's defence ministry signs an agreement with Palantir.", "WARSAW", "CONFIRMED", "07:00", "East Europe", "Defence"),
    (25, "German court rejects AfD youth gun revocations", "A court throws out firearm permit revocations tied to the AfD youth wing.", "COURT", "REPORTED", "02:06", "West Europe", "Courts"),
    (26, "Wall Street reopens for Black Friday half day", "US markets return after Thanksgiving; futures point to gains.", "MARKETS", "REPORTED", "06:00", "North America", "Markets"),
    (27, "Black Friday: discounts deepen", "Shoppers chase everyday goods as reports show bigger November cuts.", "SALESFORCE", "REPORTED", "07:30", "North America", "Retail"),
    (28, "Vietnam races to finish US trade deal", "Hanoi seeks a deal as proposed 35% tariffs threaten clothing exports.", "HANOI", "REPORTED", "03:00", "SE Asia", "Trade"),
    (29, "Singapore and CMA CGM trial cleaner ship fuel", "Singapore and the French group test a cleaner fuel to cut emissions.", "SINGAPORE", "REPORTED", "04:30", "SE Asia", "Shipping"),
    (30, "India top court: judge must sit for PMLA seizure", "Supreme Court rules a judicial member must be on the bench.", "SUPREME COURT", "OFFICIAL", "03:46", "South Asia", "Courts"),
    (31, "BBC appeals in Trump Florida defamation case", "The BBC challenges jurisdiction over a documentary in Trump's Florida suit.", "BBC", "REPORTED", "05:00", "West Europe", "Media"),
    (32, "Judge: FCC violated ABC's free-speech rights", "A judge rules the regulator breached ABC's First Amendment rights.", "COURT", "REPORTED", "02:04", "North America", "Media"),
    (33, "Cricket Australia sets Sandpapergate terms", "Terms of reference set for an independent hearing into the scandal.", "CRICKET AUSTRALIA", "REPORTED", "05:30", "Oceania", "Sport"),
    (34, "Kenyan says Met Police ruined his life", "Ali Kololo speaks out over the Tebbutt attack case.", "BBC", "REPORTED", "06:00", "Africa", "Courts"),
    (35, "Young hikers find friendship off the trail", "Hikers swap screens for fresh air and new friends.", "BBC", "REPORTED", "06:15", "West Europe", "Culture"),
    (36, "Blade Runner 2099 boss on the finale", "Showrunner Silka Luisa on replicants and the fate of Cora and Olwen.", "VARIETY", "REPORTED", "06:20", "North America", "Culture"),
    (37, "China reports supergiant gold find worth $300bn", "A huge gold haul is reported in China.", "REPORTS", "REPORTED", "05:45", "East Asia", "Science"),
    (38, "Estonia PM: we count euros as Ukrainians fight", "Tallinn says Europe counts money while Ukraine fights.", "TALLINN", "REPORTED", "01:30", "East Europe", "Politics"),
    (39, "Syria offers condolences to Egypt after Cairo fire", "Damascus sends sympathy after the deadly Cairo tanker fire.", "DAMASCUS", "REPORTED", "01:30", "Middle East", "Diplomacy"),
    (40, "Zelenskyy warns of mass Russian grid strike", "Kyiv says Moscow is preparing another major attack on energy.", "KYIV", "REPORTED", "02:03", "East Europe", "Conflict"),
    (41, "Kim stresses party unity in letter to cadres", "North Korea's leader writes to community leaders on unity.", "KCNA", "REPORTED", "02:06", "East Asia", "Politics"),
    (42, "\u00a3200 a month on solo fine dining", "One diner defends eating alone at fancy restaurants.", "BBC", "REPORTED", "07:20", "West Europe", "Culture"),
]

DATE_CHECK = [
    ("Kuwait drone deaths, 2 Italians", "26 Nov"),
    ("Houthi hit on Jazan refinery", "26 Nov"),
    ("Gaza strikes: 16 schoolchildren this month", "26 Nov"),
    ("Trump calls GDP figures \u201cfake\u201d", "26 Nov"),
    ("ECB picks De Cos to succeed Lagarde", "26 Nov"),
    ("US proposes tariffs on 14 economies", "26 Nov"),
    ("Cairo fuel-tanker fire kills 31", "26 Nov"),
    ("Bears beat Lions 39\u201335, Thanksgiving", "26 Nov"),
]

ALL = LEADS + PANELS + LISTED
N_STORIES = len(ALL)
REGIONS = sorted({s[6] for s in ALL})
FIELDS = sorted({s[7] for s in ALL})


# ---------------------------------------------------------------- scenes
def scene_bg(d, x, y, w, h, sky, ground):
    d.rectangle([x, y, x + w, y + h], fill=sky)
    d.rectangle([x, y + int(h * 0.68), x + w, y + h], fill=ground)


def sun(d, x, y, r=10, col=(240, 200, 60)):
    d.ellipse([x - r, y - r, x + r, y + r], fill=col, outline=(200, 150, 30))


def burst(d, cx, cy, r, col=(240, 120, 30)):
    for k in range(8):
        import math
        a = k * math.pi / 4
        x2 = cx + int(r * math.cos(a))
        y2 = cy + int(r * math.sin(a))
        d.line([cx, cy, x2, y2], fill=col, width=3)
    d.ellipse([cx - r // 3, cy - r // 3, cx + r // 3, cy + r // 3], fill=(250, 200, 60))


def draw_scene_into(d, num, x, y, w, h):
    """One distinct drawn scene per illustrated story (shapes only)."""
    if num == 1:  # missile + atom
        scene_bg(d, x, y, w, h, (30, 40, 70), (60, 60, 70))
        sun(d, x + w - 22, y + 20, 9)
        d.polygon([(x + w // 2 - 8, y + h - 30), (x + w // 2 + 8, y + h - 30),
                   (x + w // 2 + 5, y + 18), (x + w // 2 - 5, y + 18)], fill=(220, 220, 225))
        d.polygon([(x + w // 2 - 5, y + 18), (x + w // 2 + 5, y + 18),
                   (x + w // 2, y + 8)], fill=RED)
        d.polygon([(x + w // 2 - 8, y + h - 34), (x + w // 2 - 20, y + h - 18),
                   (x + w // 2 - 8, y + h - 22)], fill=(150, 40, 40))
        d.polygon([(x + w // 2 + 8, y + h - 34), (x + w // 2 + 20, y + h - 18),
                   (x + w // 2 + 8, y + h - 22)], fill=(150, 40, 40))
        burst(d, x + w // 2, y + h - 12, 12)
        d.ellipse([x + 14, y + h - 34, x + 44, y + h - 4], outline=(250, 200, 60), width=2)
        d.ellipse([x + 22, y + h - 26, x + 36, y + h - 12], outline=(250, 200, 60), width=2)
        d.ellipse([x + 27, y + h - 22, x + 31, y + h - 16], fill=(250, 200, 60))
    elif num == 2:  # drone + derrick + fire
        scene_bg(d, x, y, w, h, (40, 50, 70), (50, 45, 40))
        for bx in (x + 30, x + w - 70):
            d.line([bx, y + 20, bx + 24, y + 20], fill=(200, 200, 200), width=2)
            d.line([bx + 12, y + 20, bx + 12, y + 34], fill=(200, 200, 200), width=2)
            d.rectangle([bx + 2, y + 34, bx + 22, y + 44], fill=(120, 120, 130))
        d.rectangle([x + w // 2 - 14, y + h - 46, x + w // 2 + 14, y + h - 12], fill=(90, 70, 50))
        d.polygon([(x + w // 2 - 18, y + h - 46), (x + w // 2 + 18, y + h - 46),
                   (x + w // 2 + 8, y + 30), (x + w // 2 - 8, y + 30)], fill=(110, 85, 60))
        burst(d, x + w // 2, y + 34, 16)
        burst(d, x + w - 30, y + h - 30, 12)
    elif num == 3:  # round table, EU stars
        scene_bg(d, x, y, w, h, (24, 48, 88), (40, 40, 48))
        d.ellipse([x + w // 2 - 34, y + 14, x + w // 2 + 34, y + 82], fill=NAVY,
                  outline=(240, 200, 60), width=2)
        import math
        for k in range(12):
            a = k * math.pi / 6 - math.pi / 2
            sx = x + w // 2 + int(26 * math.cos(a))
            sy = y + 48 + int(26 * math.sin(a))
            d.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=(240, 200, 60))
        d.ellipse([x + w // 2 - 52, y + h - 30, x + w // 2 + 52, y + h - 8], fill=(150, 120, 80))
        d.rectangle([x + w // 2 - 52, y + h - 34, x + w // 2 + 52, y + h - 28], fill=(120, 95, 60))
        for fx in range(5):
            px = x + 18 + fx * 26
            d.rectangle([px, y + h - 52, px + 14, y + h - 34],
                        fill=[(180, 40, 40), (40, 80, 160), (220, 220, 220),
                              (40, 120, 60), (200, 160, 40)][fx])
    elif num == 4:  # chart falling + plane
        scene_bg(d, x, y, w, h, SKY, (210, 205, 190))
        d.polygon([(x + 14, y + 26), (x + 50, y + 44), (x + 86, y + 34),
                   (x + 122, y + 62), (x + 158, y + 76)], fill=None, outline=RED, width=3)
        for px, py in [(14, 26), (50, 44), (86, 34), (122, 62), (158, 76)]:
            d.ellipse([x + px - 3, y + py - 3, x + px + 3, y + py + 3], fill=RED)
        d.polygon([(x + w - 70, y + 30), (x + w - 30, y + 30), (x + w - 44, y + 40),
                   (x + w - 70, y + 40)], fill=(240, 240, 240))
        d.polygon([(x + w - 52, y + 30), (x + w - 44, y + 18), (x + w - 38, y + 30)], fill=(200, 200, 200))
        d.rectangle([x + 14, y + h - 22, x + w - 14, y + h - 16], fill=INK)
    elif num == 5:  # shield + crates
        scene_bg(d, x, y, w, h, (60, 90, 60), (90, 80, 60))
        d.polygon([(x + w // 2, y + 12), (x + w // 2 + 26, y + 24), (x + w // 2 + 26, y + 52),
                   (x + w // 2, y + 74), (x + w // 2 - 26, y + 52), (x + w // 2 - 26, y + 24)],
                  fill=(40, 70, 130), outline=(240, 200, 60), width=2)
        d.text((x + w // 2 - 7, y + 32), "$", font=font(SANS_B, 26), fill=(240, 200, 60))
        for cx in (x + 16, x + w - 44):
            d.rectangle([cx, y + h - 34, cx + 28, y + h - 10], fill=(150, 120, 70),
                        outline=(90, 70, 40))
            d.line([cx, y + h - 22, cx + 28, y + h - 22], fill=(90, 70, 40), width=2)
    elif num == 6:  # capsized tanker + waves
        scene_bg(d, x, y, w, h, (90, 140, 180), (20, 60, 110))
        for wy in range(0, 4):
            yy = y + int(h * 0.68) + wy * 12
            d.arc([x - 10 + wy * 8, yy, x + w, yy + 18], 0, 180, fill=(220, 235, 245), width=2)
        d.polygon([(x + 30, y + h - 52), (x + w - 30, y + h - 62), (x + w - 44, y + h - 34),
                   (x + 44, y + h - 30)], fill=(120, 30, 30))
        d.rectangle([x + 60, y + h - 66, x + 90, y + h - 52], fill=(200, 200, 200))
        d.ellipse([x + w - 60, y + h - 26, x + w - 44, y + h - 10], fill=(30, 30, 30))
        d.ellipse([x + w - 90, y + h - 20, x + w - 78, y + h - 8], fill=(30, 30, 30))
    elif num == 7:  # rocket + stars + shares
        scene_bg(d, x, y, w, h, (16, 20, 44), (30, 30, 44))
        for sx, sy in [(20, 20), (60, 12), (110, 26), (150, 14), (180, 34)]:
            d.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3], fill=(255, 255, 255))
        d.polygon([(x + w // 2 - 9, y + h - 44), (x + w // 2 + 9, y + h - 44),
                   (x + w // 2 + 6, y + 16), (x + w // 2 - 6, y + 16)], fill=(225, 225, 230))
        d.polygon([(x + w // 2 - 6, y + 16), (x + w // 2 + 6, y + 16), (x + w // 2, y + 6)],
                  fill=RED)
        d.polygon([(x + w // 2 - 9, y + h - 48), (x + w // 2 - 22, y + h - 30),
                   (x + w // 2 - 9, y + h - 34)], fill=(150, 40, 40))
        d.polygon([(x + w // 2 + 9, y + h - 48), (x + w // 2 + 22, y + h - 30),
                   (x + w // 2 + 9, y + h - 34)], fill=(150, 40, 40))
        burst(d, x + w // 2, y + h - 22, 10)
        d.rectangle([x + 12, y + h - 30, x + 52, y + h - 8], fill=(240, 230, 200),
                    outline=GOLD, width=2)
        d.text((x + 20, y + h - 27), "x2", font=font(SANS_B, 14), fill=NAVY)
    elif num == 8:  # ballot box + tick
        scene_bg(d, x, y, w, h, (120, 170, 200), (200, 195, 180))
        d.rectangle([x + w // 2 - 34, y + 34, x + w // 2 + 34, y + h - 16], fill=(150, 60, 60))
        d.rectangle([x + w // 2 - 40, y + 26, x + w // 2 + 40, y + 36], fill=(120, 45, 45))
        d.rectangle([x + w // 2 - 12, y + 29, x + w // 2 + 12, y + 33], fill=(30, 30, 30))
        d.polygon([(x + 18, y + 52), (x + 30, y + 66), (x + 56, y + 26)],
                  fill=None, outline=(20, 120, 60), width=5)
        d.rectangle([x + w - 46, y + h - 40, x + w - 14, y + h - 12], fill=(230, 230, 230),
                    outline=NAVY)
        d.text((x + w - 38, y + h - 36), "1", font=font(SANS_B, 16), fill=NAVY)
    elif num == 9:  # bank + crossed press
        scene_bg(d, x, y, w, h, SKY, (200, 190, 170))
        d.polygon([(x + 20, y + 40), (x + w // 2, y + 16), (x + w - 20, y + 40)],
                  fill=(140, 110, 70))
        for cx in range(4):
            px = x + 28 + cx * 34
            d.rectangle([px, y + 42, px + 12, y + h - 14], fill=(220, 215, 200),
                        outline=(140, 110, 70))
        d.rectangle([x + 20, y + h - 16, x + w - 20, y + h - 10], fill=(140, 110, 70))
        d.ellipse([x + w - 46, y + 14, x + w - 14, y + 46], outline=RED, width=3)
        d.line([x + w - 42, y + 18, x + w - 18, y + 42], fill=RED, width=3)
        d.text((x + w - 38, y + 20), "$", font=font(SANS_B, 16), fill=RED)
    elif num == 10:  # barrel + gavel + bars
        scene_bg(d, x, y, w, h, (70, 70, 80), (60, 55, 50))
        d.ellipse([x + 24, y + h - 52, x + 66, y + h - 40], fill=(40, 40, 40))
        d.rectangle([x + 24, y + h - 48, x + 66, y + h - 12], fill=(60, 60, 60))
        d.ellipse([x + 24, y + h - 24, x + 66, y + h - 12], fill=(40, 40, 40))
        d.rectangle([x + 24, y + h - 40, x + 66, y + h - 36], fill=(90, 70, 20))
        for bx in range(4):
            px = x + w - 66 + bx * 16
            d.rectangle([px, y + 12, px + 5, y + h - 12], fill=(180, 180, 180))
        d.rectangle([x + w - 70, y + 12, x + w - 6, y + 18], fill=(120, 120, 120))
        d.rectangle([x + w - 70, y + h - 20, x + w - 6, y + h - 14], fill=(120, 120, 120))
        d.rectangle([x + 86, y + 20, x + 126, y + 30], fill=(150, 110, 60))
        d.line([x + 106, y + 30, x + 106, y + 52], fill=(150, 110, 60), width=4)
    elif num == 11:  # atom + centrifuges
        scene_bg(d, x, y, w, h, (30, 50, 60), (50, 50, 55))
        cx, cy = x + w // 2 - 20, y + 34
        d.ellipse([cx - 22, cy - 16, cx + 22, cy + 16], outline=(120, 200, 220), width=2)
        d.ellipse([cx - 22, cy - 16, cx + 22, cy + 16], outline=(120, 200, 220), width=2)
        d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=(240, 200, 60))
        for tx in (x + w - 52, x + w - 34):
            d.rectangle([tx, y + h - 46, tx + 12, y + h - 10], fill=(180, 180, 190),
                        outline=(100, 100, 110))
            d.rectangle([tx + 2, y + h - 52, tx + 10, y + h - 46], fill=(140, 140, 150))
        d.rectangle([x + 14, y + h - 30, x + 60, y + h - 12], fill=(90, 90, 100))
        d.text((x + 18, y + h - 27), "U-235", font=font(SANS_B, 10), fill=(240, 200, 60))
    elif num == 12:  # desert convoy
        scene_bg(d, x, y, w, h, (230, 190, 120), (200, 150, 90))
        sun(d, x + w - 26, y + 22, 12)
        d.polygon([(x, y + h - 26), (x + 60, y + h - 44), (x + 120, y + h - 26),
                   (x + w, y + h - 40), (x + w, y + h), (x, y + h)], fill=(180, 130, 70))
        for tx in (x + 24, x + 78, x + 132):
            d.rectangle([tx, y + h - 44, tx + 40, y + h - 26], fill=(90, 90, 80))
            d.ellipse([tx + 6, y + h - 28, tx + 14, y + h - 20], fill=(20, 20, 20))
            d.ellipse([tx + 26, y + h - 28, tx + 34, y + h - 20], fill=(20, 20, 20))
        d.rectangle([x + w - 30, y + 12, x + w - 12, y + 34], fill=(40, 120, 60))
        d.rectangle([x + w - 30, y + 12, x + w - 12, y + 19], fill=(220, 40, 40))
    else:  # 13 gas flame + pipeline
        scene_bg(d, x, y, w, h, (40, 70, 90), (70, 60, 50))
        d.rectangle([x + 14, y + h - 30, x + w - 14, y + h - 22], fill=(150, 150, 160))
        for px in range(4):
            d.rectangle([x + 30 + px * 36, y + h - 44, x + 38 + px * 36, y + h - 30],
                        fill=(120, 120, 130))
        d.polygon([(x + w // 2 - 12, y + h - 44), (x + w // 2 + 12, y + h - 44),
                   (x + w // 2 + 6, y + 18), (x + w // 2 - 6, y + 18)], fill=(240, 160, 40))
        d.polygon([(x + w // 2 - 6, y + 18), (x + w // 2 + 6, y + 18), (x + w // 2, y + 6)],
                  fill=(250, 200, 60))
        d.ellipse([x + w - 40, y + 14, x + w - 16, y + 38], fill=(240, 200, 60))



def draw_scene(img, d, num, x, y, w, h):
    """Render the scene on a fixed canvas, then paste it scaled to fit."""
    tmp = Image.new("RGB", (200, 120), PAPER)
    td = ImageDraw.Draw(tmp)
    draw_scene_into(td, num, 0, 0, 200, 120)
    scale = min(w / 200.0, h / 120.0)
    nw, nh = max(1, int(200 * scale)), max(1, int(120 * scale))
    tmp = tmp.resize((nw, nh), Image.LANCZOS)
    img.paste(tmp, (x + (w - nw) // 2, y + (h - nh) // 2))


# ---------------------------------------------------------------- layout
LABEL_FILL = {"OFFICIAL": (20, 90, 50), "CONFIRMED": (18, 60, 130),
              "REPORTED": (120, 80, 10), "CLAIM": (150, 40, 40)}


def meta_line(d, x, y, src, label, utc, size=9):
    f = font(SANS_B, size)
    txt = src + "  \u00b7  " + utc + " UTC"
    d.text((x, y), txt, font=f, fill=GREY)
    tw = int(d.textlength(txt, font=f))
    cf = font(SANS_B, size)
    w = int(d.textlength(label, font=cf)) + 10
    d.rounded_rectangle([x + tw + 5, y - 1, x + tw + 5 + w, y + 13], radius=3,
                        fill=LABEL_FILL[label])
    d.text((x + tw + 10, y + 1), label, font=cf, fill=(255, 255, 255))


# small display offsets so clustered map pins do not sit on each other
PIN_OFF = {1: (10, -6), 2: (-28, -12), 3: (14, -16), 4: (-26, 4), 6: (16, 16),
           10: (6, 16), 11: (28, -6), 12: (-30, 18), 13: (-6, -8)}


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead (0-76)
    d.rectangle([0, 0, W, 76], fill=NAVY)
    d.text((16, 6), "THE MERIDIAN WIRE", font=font(SERIF, 38), fill=(250, 244, 230))
    d.text((16, 48), "FRIDAY 27 NOVEMBER 2026  \u00b7  THE WORLD IN ONE PAGE",
           font=font(SANS_B, 13), fill=(220, 200, 120))
    stats = "%d STORIES \u00b7 %d REGIONS \u00b7 %d FIELDS" % (N_STORIES, len(REGIONS), len(FIELDS))
    sw = d.textlength(stats, font=font(SANS_B, 13))
    d.text((W - 16 - sw, 48), stats, font=font(SANS_B, 13), fill=(220, 200, 120))
    d.text((W - 16 - d.textlength("ALL TIMES UTC", font=font(SANS, 11)), 10),
           "ALL TIMES UTC", font=font(SANS, 11), fill=(180, 190, 210))
    d.line([0, 76, W, 76], fill=RED, width=3)

    # ---- three leads (80-292)
    lx, lw, gap = 12, 324, 10
    ly = 80
    for i, s in enumerate(LEADS):
        num, head, deck, src, lab, utc, reg, fld, _pin = s
        x = lx + i * (lw + gap)
        d.rectangle([x, ly, x + lw, ly + 212], fill=(255, 253, 247),
                    outline=(180, 175, 160), width=1)
        draw_scene(img, d, num, x + 4, ly + 4, lw - 8, 108)
        d.rectangle([x, ly + 116, x + 22, ly + 134], fill=RED)
        d.text((x + 6, ly + 117), str(num), font=font(SANS_B, 13), fill=(255, 255, 255))
        d.text((x + 28, ly + 118), reg.upper() + "  \u00b7  " + fld.upper(),
               font=font(SANS_B, 10), fill=RED)
        text_block(d, x + 6, ly + 136, head, font(SANS_B, 16), lw - 12,
                   leading=18, max_lines=2)
        text_block(d, x + 6, ly + 174, deck, font(SANS, 11), lw - 12,
                   leading=12, max_lines=2)
        meta_line(d, x + 6, ly + 200, src, lab, utc)

    # ---- panels header (296-318) + 10 panels (324-528)
    py = 296
    d.rectangle([0, py, W, py + 22], fill=INK)
    d.text((12, py + 4), "THE DAY IN PICTURES \u2014 TEN MORE STORIES",
           font=font(SANS_B, 12), fill=(255, 255, 255))
    d.text((W - 12 - d.textlength("EACH SCENE DRAWN FOR THIS PAGE", font=font(SANS, 10)), py + 5),
           "EACH SCENE DRAWN FOR THIS PAGE", font=font(SANS, 10), fill=(200, 200, 200))
    pw, ph = 200, 100
    px0, py0 = 12, py + 28
    for i, s in enumerate(PANELS):
        num, head, deck, src, lab, utc, reg, fld, _pin = s
        col, row = i % 5, i // 5
        x = px0 + col * (pw + 4)
        y = py0 + row * (ph + 4)
        d.rectangle([x, y, x + pw, y + ph], fill=(255, 253, 247),
                    outline=(180, 175, 160), width=1)
        draw_scene(img, d, num, x + 3, y + 3, pw - 6, 32)
        d.rectangle([x + 3, y + 37, x + 21, y + 53], fill=RED)
        d.text((x + 8, y + 38), str(num), font=font(SANS_B, 11), fill=(255, 255, 255))
        d.text((x + 24, y + 39), reg.upper(), font=font(SANS_B, 9), fill=RED)
        text_block(d, x + 4, y + 55, head, font(SANS_B, 11), pw - 8,
                   leading=12, max_lines=2)
        text_block(d, x + 4, y + 79, deck, font(SANS, 9), pw - 8, leading=11, max_lines=1)
        meta_line(d, x + 4, y + 90, src, lab, utc, size=8)

    # ---- numbered list header (534-556) + list (562-892)
    ly0 = 534
    d.rectangle([0, ly0, W, ly0 + 22], fill=INK)
    d.text((12, ly0 + 4), "THE REST OF THE DAY \u2014 29 MORE STORIES",
           font=font(SANS_B, 12), fill=(255, 255, 255))
    col_w = 496
    rows = 15
    for i, s in enumerate(LISTED):
        num, head, deck, src, lab, utc, reg, fld, = s
        col = i // rows
        row = i % rows
        x = 12 + col * (col_w + 8)
        y = ly0 + 28 + row * 22
        d.text((x, y), str(num) + ".", font=font(SANS_B, 11), fill=RED)
        d.text((x + 26, y), head, font=font(SANS_B, 11), fill=INK)
        d.text((x + 26, y + 11), deck, font=font(SANS, 9), fill=GREY)
        tag = src + " \u00b7 " + lab + " \u00b7 " + utc
        tw = d.textlength(tag, font=font(SANS, 8))
        d.text((x + col_w - tw, y + 1), tag, font=font(SANS, 8), fill=GREY)

    # ---- bottom apparatus (900-1024)
    by = ly0 + 28 + rows * 22 + 8
    d.line([0, by, W, by], fill=INK, width=2)

    # world map (left)
    mx, mw = 12, 330
    d.text((mx, by + 4), "WHERE IT HAPPENED", font=font(SANS_B, 11), fill=INK)
    map_y, map_h = by + 18, 56
    d.rectangle([mx, map_y, mx + mw, map_y + map_h], fill=(214, 228, 238),
                outline=(150, 160, 170))
    blobs = [(22, 16, 52, 26), (66, 22, 92, 16), (96, 12, 128, 22), (150, 26, 186, 18),
             (196, 44, 214, 18), (222, 16, 258, 26), (268, 38, 300, 22), (150, 50, 168, 10)]
    for bx, byy, bw, bhh in blobs:
        d.ellipse([mx + bx, map_y + byy, mx + bx + bw, map_y + byy + bhh], fill=(120, 150, 110))
    for s in LEADS + PANELS:
        num, _h, _de, _s, _l, _u, _r, _f, pin = s
        lon, lat = pin
        px = mx + int((lon + 180) / 360 * mw) + PIN_OFF.get(num, (0, 0))[0]
        py2 = map_y + int((90 - lat) / 180 * map_h) + PIN_OFF.get(num, (0, 0))[1]
        d.ellipse([px - 6, py2 - 6, px + 6, py2 + 6], fill=RED, outline=(255, 255, 255), width=1)
        d.text((px - 3, py2 - 5), str(num), font=font(SANS_B, 7), fill=(255, 255, 255))
    d.text((mx, map_y + map_h + 3), "Pins 1\u201313: the illustrated stories above.",
           font=font(SANS, 9), fill=GREY)

    # UTC timeline (middle): four labelled ticks, staggered above/below
    tx, tw = 360, 300
    d.text((tx, by + 4), "THE DAY IN UTC", font=font(SANS_B, 11), fill=INK)
    tl_y = by + 44
    d.line([tx, tl_y, tx + tw, tl_y], fill=INK, width=2)
    for hh in range(0, 9):
        px = tx + int(hh / 8 * tw)
        d.line([px, tl_y - 4, px, tl_y + 4], fill=INK, width=1)
        d.text((px - 10, tl_y + 22), "%02d:00" % hh, font=font(SANS, 8), fill=GREY)
    ticks = [(0, 0, "Argentina vote", True), (2, 4, "Ukraine blitz", False),
             (4, 4, "NZ count", True), (7, 10, "EU summit split", False)]
    for hh, mm, lab, up in ticks:
        px = tx + int((hh * 60 + mm) / 480 * tw)
        d.ellipse([px - 3, tl_y - 3, px + 3, tl_y + 3], fill=RED)
        lw8 = d.textlength(lab, font=font(SANS, 8))
        lx = px + 3 if px + 3 + lw8 <= tx + tw else px - 3 - lw8
        if up:
            d.line([px, tl_y - 3, px, tl_y - 12], fill=RED, width=1)
            d.text((lx, tl_y - 22), lab, font=font(SANS, 8), fill=INK)
        else:
            d.line([px, tl_y + 3, px, tl_y + 12], fill=RED, width=1)
            d.text((lx, tl_y + 12), lab, font=font(SANS, 8), fill=INK)
    d.text((tx, tl_y + 34), "First-wire times, 00:00\u201308:00 UTC. Later wires continue after print.",
           font=font(SANS, 8), fill=GREY)

    # DATE CHECK (right), two columns of four
    dx, dw = 676, 336
    d.rectangle([dx, by + 4, dx + dw, by + 84], fill=(255, 244, 230),
                outline=RED, width=2)
    d.text((dx + 8, by + 8), "DATE CHECK \u2014 NOT 27 NOVEMBER",
           font=font(SANS_B, 11), fill=RED)
    for i, (name, day) in enumerate(DATE_CHECK):
        col = i // 4
        row = i % 4
        xx = dx + 8 + col * 168
        yy = by + 26 + row * 12
        d.text((xx, yy), "\u2717 " + name, font=font(SANS, 8), fill=INK)
    d.text((dx + 8, by + 70), "These led yesterday's wires. Excluded, not headlines.",
           font=font(SANS, 8), fill=GREY)

    # region bar + fields + markets ticker (bottom strip)
    sy = by + 88
    d.line([0, sy, W, sy], fill=(180, 175, 160), width=1)
    counts = {}
    for s in ALL:
        counts[s[6]] = counts.get(s[6], 0) + 1
    order = ["East Asia", "East Europe", "West Europe", "Middle East", "Africa",
             "North America", "South America", "Oceania", "SE Asia", "South Asia"]
    parts = ["%s %d" % (r, counts[r]) for r in order]
    d.text((12, sy + 2), "REGIONS: " + " \u00b7 ".join(parts),
           font=font(SANS_B, 10), fill=INK)
    d.text((12, sy + 14), "FIELDS: " + ", ".join(FIELDS),
           font=font(SANS, 9), fill=GREY)
    d.text((12, sy + 25),
           "MARKETS \u2014 FRI: S&P futures +0.7%, Wall St reopens half day  \u00b7  THU CLOSES: Nikkei +0.9%, Hang Seng +1.2%, DAX +1.9%, FTSE +1.6%, Brent $95, Gold $3,590, Bitcoin $60k+",
           font=font(SANS_B, 9), fill=NAVY)
    return img


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    im = build()
    im.save(out, "PNG", optimize=True)
    print("wrote", out, im.size, os.path.getsize(out), "bytes",
          N_STORIES, "stories", len(REGIONS), "regions", len(FIELDS), "fields")
