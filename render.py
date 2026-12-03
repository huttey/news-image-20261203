"""Local build script: draws entry.png for news-image-20261203.

Runs in MY session only (Pillow allowed here). NOT run at grade time:
main.py only copies the pre-rendered entry.png. Deterministic output:
same bytes on every run (fixed layout, no timestamps in the image).
"""

import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024

PAPER = (246, 241, 231)
INK = (26, 26, 26)
NAVY = (20, 33, 61)
NAVY2 = (30, 48, 88)
RED = (180, 35, 24)
GOLD = (201, 162, 39)
CREAM = (246, 241, 231)
WHITE = (255, 255, 255)
GREY = (110, 110, 100)
LIGHT = (232, 226, 214)
GREEN = (30, 122, 52)
BLUE = (29, 78, 216)
AMBER = (180, 83, 9)
PURPLE = (124, 58, 237)

F_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(F_DIR, name), size)


F_TITLE = font("DejaVuSerif-Bold.ttf", 44)
F_DATE = font("DejaVuSans-Bold.ttf", 30)
F_KICK = font("DejaVuSans-Bold.ttf", 13)
F_H1 = font("DejaVuSans-Bold.ttf", 27)
F_H2 = font("DejaVuSans-Bold.ttf", 20)
F_DECK = font("DejaVuSans.ttf", 14)
F_BODY = font("DejaVuSans.ttf", 13)
F_SMALL = font("DejaVuSans.ttf", 11)
F_TINY = font("DejaVuSans.ttf", 10)
F_TAG = font("DejaVuSans-Bold.ttf", 9)
F_NUM = font("DejaVuSans-Bold.ttf", 12)
F_BIGNUM = font("DejaVuSans-Bold.ttf", 26)


def wrap(draw, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def tag(draw, x, y, level):
    colors = {"OFFICIAL": GREEN, "CONFIRMED": BLUE,
              "REPORTED": AMBER, "CLAIM": PURPLE}
    c = colors[level]
    draw.ellipse([x, y + 1, x + 7, y + 8], fill=c)
    draw.text((x + 10, y), level, font=F_TAG, fill=c)
    return x + 10 + draw.textlength(level, font=F_TAG)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---------- masthead ----------
    d.rectangle([0, 0, W, 88], fill=NAVY)
    d.rectangle([0, 88, W, 92], fill=GOLD)
    d.text((16, 10), "THE WORLD IN ONE DAY", font=F_TITLE, fill=CREAM)
    d.text((16, 58), "THURSDAY  3  DECEMBER  2026", font=F_DATE, fill=GOLD)
    d.text((W - 16, 16), "make.fun", font=F_KICK, fill=CREAM, anchor="ra")
    d.text((W - 16, 36), "DAILY NEWS IMAGE", font=F_TINY, fill=CREAM, anchor="ra")
    d.text((W - 16, 52), "41 STORIES  •  ALL TIMES UTC", font=F_TINY,
           fill=CREAM, anchor="ra")

    # ---------- UTC timeline bar ----------
    d.rectangle([0, 92, W, 126], fill=NAVY2)
    d.text((16, 100), "THE DAY IN UTC", font=F_KICK, fill=GOLD)
    tl = [
        ("WED 2 DEC", "Lok Sabha passes bills"),
        ("16:47 UTC", "Senate passes Epstein II"),
        ("WED EVE", "Drones hit Kyiv; 8 dead"),
        ("WED EVE", "Kim-Xi tea talks"),
        ("WED NIGHT", "Kim boards train home"),
        ("00:05 UTC", "Gukesh draws Game 7"),
    ]
    x = 150
    for t, s in tl:
        d.text((x, 98), t, font=F_TAG, fill=GOLD)
        d.text((x, 110), s, font=F_TINY, fill=CREAM)
        x += 143
    d.line([16, 122, W - 16, 122], fill=GOLD, width=1)

    # ---------- day in numbers ----------
    nums = [
        ("850", "Lok Sabha seats"),
        ("363", "votes for the bills"),
        ("419-4", "House Epstein vote"),
        ("7.9%", "India Q2 GDP growth"),
        ("44 yrs", "since last NK state visit"),
        ("21", "gun salute for Kim"),
    ]
    d.text((16, 132), "THE DAY IN NUMBERS", font=F_KICK, fill=NAVY)
    x = 16
    for n, label in nums:
        d.text((x, 148), n, font=F_BIGNUM, fill=RED)
        d.text((x, 178), label, font=F_TINY, fill=INK)
        x += 168
    d.line([16, 196, W - 16, 196], fill=NAVY, width=2)

    # ---------- leads ----------
    # Lead 1 (left, wide) with drawn visual
    d.rectangle([16, 206, 600, 448], fill=WHITE, outline=NAVY, width=2)
    d.text((28, 214), "LEAD 1  •  BEIJING", font=F_KICK, fill=RED)
    d.text((28, 234), "KIM HEADS HOME AFTER", font=F_H1, fill=INK)
    d.text((28, 264), "HISTORIC CHINA VISIT", font=F_H1, fill=INK)
    deck1 = ("Xi and Kim agree to jointly defend sovereignty and security; "
             "the first North Korean state visit to China in 44 years ends "
             "with Kim boarding his train in Tianjin late Wednesday.")
    y = 298
    for ln in wrap(d, deck1, F_DECK, 560):
        d.text((28, y), ln, font=F_DECK, fill=INK)
        y += 18
    tag(d, 28, y + 2, "OFFICIAL")
    d.text((28 + 92, y + 2), "KCNA / CCTV / Yonhap", font=F_TINY, fill=GREY)

    # Drawn visual: the visit as a train route with dated stops
    vy = 366
    d.rectangle([28, vy, 588, 446], fill=(238, 240, 245), outline=NAVY)
    d.text((40, vy + 4), "THE VISIT, DRAWN: BEIJING TO THE BORDER",
           font=F_TAG, fill=NAVY)
    stops = [
        ("1 DEC", "BEIJING", "Arrives by armoured\ntrain; 21-gun salute"),
        ("2 DEC", "GREAT HALL", "Summit: pact to defend\nsovereignty, security"),
        ("2 DEC", "ZHONGNANHAI", "Tea talks with Xi;\nlunch with wives"),
        ("3 DEC", "TIANJIN", "Boards train home;\nvisit over"),
    ]
    sx = 52
    d.line([sx, vy + 26, 566, vy + 26], fill=NAVY, width=3)
    for date, place, note in stops:
        d.ellipse([sx - 7, vy + 19, sx + 7, vy + 33], fill=RED,
                  outline=WHITE, width=2)
        d.text((sx - 6, vy + 36), date, font=F_TAG, fill=RED)
        d.text((sx - 6, vy + 47), place, font=F_TAG, fill=NAVY)
        for i, ln in enumerate(note.split("\n")):
            d.text((sx - 6, vy + 58 + i * 11), ln, font=F_TINY, fill=INK)
        sx += 132

    # Lead 2 (right top)
    d.rectangle([616, 206, 1008, 326], fill=WHITE, outline=NAVY, width=2)
    d.text((628, 212), "LEAD 2  •  WASHINGTON", font=F_KICK, fill=RED)
    d.text((628, 232), "SENATE SENDS EPSTEIN", font=F_H2, fill=INK)
    d.text((628, 254), "FILES BILL II TO TRUMP", font=F_H2, fill=INK)
    deck2 = ("Unanimous consent, a day after the House voted 419-4. "
             "Survivors, states and Congress could sue the Justice Dept "
             "over withheld files. Trump has not said if he will sign.")
    y = 274
    for ln in wrap(d, deck2, F_SMALL, 364):
        d.text((628, y), ln, font=F_SMALL, fill=INK)
        y += 12
    tag(d, 628, y + 2, "OFFICIAL")
    d.text((720, y + 2), "AP / CNN / Reuters", font=F_TINY, fill=GREY)

    # Lead 3 (right bottom)
    d.rectangle([616, 332, 1008, 450], fill=WHITE, outline=NAVY, width=2)
    d.text((628, 338), "LEAD 3  •  NEW DELHI", font=F_KICK, fill=RED)
    d.text((628, 358), "LOK SABHA PASSES", font=F_H2, fill=INK)
    d.text((628, 380), "850-SEAT BILL", font=F_H2, fill=INK)
    deck3 = ("Delimitation and women's reservation bills pass 363 votes: "
             "Parliament grows to 850 seats, a 33% quota for women. "
             "Rajya Sabha takes them up next.")
    y = 396
    for ln in wrap(d, deck3, F_SMALL, 364):
        d.text((628, y), ln, font=F_SMALL, fill=INK)
        y += 12
    tag(d, 628, y + 2, "OFFICIAL")
    d.text((720, y + 2), "Times of India", font=F_TINY, fill=GREY)

    # ---------- world map with pins ----------
    d.rectangle([16, 458, 1008, 568], fill=(222, 232, 240), outline=NAVY)
    d.text((28, 464), "WHERE IT HAPPENED", font=F_KICK, fill=NAVY)
    d.text((28, 480), "Pins are story numbers.  † = in DATE CHECK below (an earlier day).",
           font=F_TINY, fill=GREY)
    draw_map(d, 16, 458, 1008, 568)

    # ---------- stories header ----------
    d.text((16, 578), "THE REST OF THE DAY — 38 MORE STORIES",
           font=F_KICK, fill=NAVY)
    d.text((470, 578), "HOW SURE: ● OFFICIAL govt ● CONFIRMED 2+ outlets "
           "● REPORTED 1 outlet ● CLAIM unverified",
           font=F_TINY, fill=GREY)

    # ---------- numbered stories ----------
    stories = [
        (4, "Russian drones hit Kyiv centre; 8 killed, embassy damaged", "CONFIRMED", "Reuters"),
        (5, "Trump authorises US military aid to Syria", "OFFICIAL", "AP"),
        (6, "Haiti opens new public hospital, a win over violent gangs", "OFFICIAL", "AP"),
        (7, "New Jersey man kills 2 children and a police officer, then dies", "CONFIRMED", "AP"),
        (8, "Pentagon: China recently tested a space weapon", "REPORTED", "AFP"),
        (9, "Extreme rain floods Southern California, mudslides shut roads", "CONFIRMED", "AFP"),
        (10, "Pope confirms excommunication of SSPX bishops", "OFFICIAL", "AFP"),
        (11, "India and US wrap up three days of trade pact talks", "CONFIRMED", "Mathrubhumi"),
        (12, "India to build new nuclear-powered submarines, Navy chief says", "OFFICIAL", "Navy"),
        (13, "Sensex falls 852 points to 83,630; Nifty at 25,670", "CONFIRMED", "BSE"),
        (14, "Tata Sons approves Rs 11,500 crore infusion for Air India", "CONFIRMED", "Tata"),
        (15, "India GDP grows 7.9% in Q2 of 2026-27", "OFFICIAL", "Govt of India"),
        (16, "ISRO's GSLV-F18 launches NVS-03 navigation satellite", "OFFICIAL", "ISRO"),
        (17, "Oxford names 'slopaganda' its Word of the Year 2026", "OFFICIAL", "OUP"),
        (18, "Gukesh draws Game 7, still trails Sindarov in chess worlds", "CONFIRMED", "India Today"),
        (19, "India-New Zealand Test ends in draw; series finishes 0-0", "CONFIRMED", "Jagran Josh"),
        (20, "Four Indian women boxers reach World Cup finals in Tashkent", "CONFIRMED", "TOI"),
        (21, "PNG MPs reject Bougainville independence bid", "OFFICIAL", "PNG Parliament"),
        (22, "Thaksin's lese-majeste acquittal upheld by Thai court", "CONFIRMED", "AFP"),
        (23, "Paraguay arrests ex-first lady in bank collapse probe", "CONFIRMED", "AFP"),
        (24, "Eisenkot confident of forming Israeli government", "REPORTED", "Manila Times"),
        (25, "UK summons Russian envoy after ambassador's Kyiv home hit", "OFFICIAL", "FCDO"),
        (26, "Zelenskyy meets US forces chief in Europe, warns of new strikes", "CONFIRMED", "AP"),
        (27, "Nvidia chief Huang faces Congress on China chips", "REPORTED", "Manila Times"),
        (28, "US missed Iranian drone before Kuwait strike killed 6", "REPORTED", "ABP Live"),
        (29, "Iran 'used Starlink' in attacks on US forces, Post reports", "REPORTED", "Wash Post"),
        (30, "UN report says Israel committed war crimes in Lebanon", "REPORTED", "UN"),
        (31, "Two MSF staff killed in Israeli strike on Gaza clinic", "REPORTED", "MSF"),
        (32, "Myanmar bus crash kills at least 24, students aboard", "REPORTED", "News wires"),
        (33, "Federal judge halts Nidal Hasan firing-squad execution", "REPORTED", "News wires"),
        (34, "Tribunal rejects Argentina bid to halt Falklands oil drilling", "OFFICIAL", "Tribunal"),
        (35, "Israeli settlers set fire to West Bank churches", "REPORTED", "UN News"),
        (36, "NASA grows strawberries and melons in space-like chambers", "CONFIRMED", "TOI"),
        (37, "Two more AAP MLAs quit and join BJP before Punjab polls", "CONFIRMED", "The Hindu"),
        (38, "Amazon ends Kindle e-book sales in India from 2027", "CONFIRMED", "Amazon"),
        (39, "EVA Air starts direct Taipei-New Delhi flights after six years", "CONFIRMED", "EVA Air"),
        (40, "UK Parliament bans smart glasses on its grounds", "CONFIRMED", "UK Parliament"),
        (41, "RBI policy meet opens; markets watch for a rate decision", "CONFIRMED", "RBI"),
    ]
    col_x = [16, 520]
    row_h = 18
    y0 = 600
    for i, (n, head, level, outlet) in enumerate(stories):
        col = i // 19
        row = i % 19
        x = col_x[col]
        y = y0 + row * row_h
        d.text((x, y), "%d." % n, font=F_NUM, fill=RED)
        tx = x + 26
        d.text((tx, y), head, font=F_SMALL, fill=INK)
        hw = d.textlength(head, font=F_SMALL)
        ex = tag(d, tx + hw + 6, y + 1, level)
        ow = d.textlength(outlet, font=F_TINY)
        if ex + 5 + ow > (1008 if col == 1 else 504):
            print("OVERFLOW story", n, "ends at", ex + 5 + ow)
        d.text((ex + 5, y + 1), outlet, font=F_TINY, fill=GREY)

    # ---------- footer: date check + legend + sources ----------
    fy = 942
    d.line([16, fy, W - 16, fy], fill=NAVY, width=2)
    d.rectangle([16, fy + 8, 700, 1012], fill=(255, 250, 230), outline=RED)
    d.text((28, fy + 14), "DATE CHECK — THESE ARE NOT 3 DECEMBER NEWS",
           font=F_TAG, fill=RED)
    dc = [
        "1 DEC: Warren Buffett dies at 96 — Berkshire Hathaway",
        "1 DEC: 224 migrants die as boat capsizes off Mauritania — BBC",
        "29 NOV: 7.5 quake off Alaska's Aleutians; tsunami warning lifted — USGS",
        "30 NOV: 6.8 quake rattles southern Mexico, felt in capital — USGS",
        "30 NOV: Cyber Monday spending set to break records — Adobe",
    ]
    for i, ln in enumerate(dc):
        d.text((28, fy + 30 + i * 12), ln, font=F_TINY, fill=INK)
    d.text((716, fy + 14), "HOW SURE — EVERY STORY IS TAGGED",
           font=F_TAG, fill=NAVY)
    leg = [
        ("OFFICIAL", "government or primary source"),
        ("CONFIRMED", "reported by 2 or more outlets"),
        ("REPORTED", "one outlet so far"),
        ("CLAIM", "unverified claim, treat with care"),
    ]
    for i, (lv, what) in enumerate(leg):
        tag(d, 716, fy + 30 + i * 12, lv)
        w = d.textlength(lv, font=F_TAG)
        d.text((716 + 10 + w + 14, fy + 30 + i * 12), what, font=F_TINY, fill=INK)
    d.text((716, fy + 80), "Sources as named on each story.",
           font=F_TINY, fill=GREY)

    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


# Simplified world map (equirectangular, rough continent outlines).
def draw_map(d, x0, y0, x1, y1):
    # lon -170..190 -> x, lat 75..-55 -> y
    def P(lon, lat):
        x = x0 + 24 + (lon + 170) / 360.0 * (x1 - x0 - 48)
        y = y0 + 34 + (75 - lat) / 130.0 * (y1 - y0 - 44)
        return (x, y)

    continents = [
        # North America
        [(-168, 66), (-140, 70), (-120, 71), (-95, 69), (-80, 73),
         (-65, 60), (-55, 47), (-70, 42), (-75, 35), (-80, 26),
         (-90, 21), (-97, 16), (-105, 20), (-115, 28), (-125, 40),
         (-125, 49), (-150, 60), (-168, 66)],
        # South America
        [(-78, 7), (-62, 10), (-52, 5), (-40, -5), (-35, -10),
         (-40, -22), (-48, -28), (-58, -38), (-65, -45), (-70, -52),
         (-73, -40), (-72, -20), (-80, -5), (-78, 7)],
        # Africa
        [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31),
         (35, 28), (43, 12), (51, 11), (48, 0), (40, -10), (35, -20),
         (30, -30), (20, -35), (15, -28), (12, -18), (8, -2),
         (-8, 5), (-17, 15)],
        # Europe
        [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 53), (8, 57),
         (12, 56), (18, 56), (21, 60), (25, 65), (30, 70), (40, 68),
         (45, 60), (40, 50), (35, 45), (28, 41), (23, 36), (19, 40),
         (12, 44), (3, 43), (-10, 36)],
        # Asia
        [(45, 68), (60, 70), (80, 73), (100, 77), (130, 72), (160, 66),
         (178, 65), (170, 60), (160, 55), (150, 42), (140, 38),
         (130, 33), (122, 30), (115, 22), (108, 12), (100, 8),
         (95, 16), (88, 22), (80, 8), (77, 8), (72, 20), (65, 25),
         (58, 26), (52, 28), (48, 30), (45, 40), (45, 55), (45, 68)],
        # Australia
        [(114, -22), (122, -14), (132, -12), (142, -11), (146, -19),
         (153, -27), (150, -37), (140, -38), (132, -32), (124, -33),
         (115, -35), (114, -22)],
    ]
    for poly in continents:
        pts = [P(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=(190, 205, 190), outline=NAVY)

    pins = [
        (116, 40, "1"),                    # Beijing
        (-77, 39, "2"),                    # Washington
        (77, 29, "3"),                     # New Delhi
        (30, 50, "4"),                     # Kyiv
        (-16, 21, "†"),                    # Nouadhibou
        (-96, 41, "†"),                    # Omaha
        (-72, 19, "6"),                    # Port-au-Prince
        (34, 31, "31"),                    # Gaza
        (69, 41, "20"),                    # Tashkent
        (-57, -25, "23"),                  # Asuncion
        (100, 14, "22"),                   # Bangkok
        (-175, 52, "†"),                   # Aleutians
    ]
    for lon, lat, label in pins:
        x, y = P(lon, lat)
        d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=RED, outline=WHITE, width=1)
        d.text((x, y - 6), label, font=F_TINY, fill=WHITE, anchor="mm")


if __name__ == "__main__":
    main()
