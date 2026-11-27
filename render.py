"""Render the Friday 27 November 2026 world news front page.

Draws one 1024x1024 PNG with PIL and DejaVu fonts. Fully deterministic:
fixed strings, fixed layout, no clock, no randomness, no network.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (20, 20, 20)
RED = (158, 27, 27)
NAVY = (31, 42, 68)
GRAY = (85, 85, 85)
HAIR = (216, 210, 192)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def _font(name, size):
    path = os.path.join(FONT_DIR, name)
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


SERIF_B = lambda s: _font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: _font("DejaVuSerif.ttf", s)
SANS_B = lambda s: _font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: _font("DejaVuSans.ttf", s)

MASTHEAD = "THE WORLD IN ONE DAY"
DATE_LINE = "FRIDAY, 27 NOVEMBER 2026"
COUNT_LINE = "35 STORIES, 8 REGIONS"
KICKER = "LEAD STORY, UKRAINE WAR"
HEADLINE = "Trump to Putin: Pull Back All Military Aggression in Europe"
DECK = (
    "The president says he pressed the Russian leader in China to end the "
    "complete bloodbath in Ukraine, and NATO chief Mark Rutte joined the "
    "call at Mar-a-Lago. Thirty-five stories from Friday 27 November 2026 "
    "follow, across eight regions."
)
FOOTER = (
    "Stories of Friday 27 November 2026. Sources: Reuters, AP, AFP, Al Jazeera, "
    "Guardian, BBC, PANA. Rendered in code, no AI image."
)

# (section title, [(bold lead, body), ...])
SECTIONS = [
    ("MIDDLE EAST", [
        ("Gaza strike kills three",
         "Israeli drone strike kills three Palestinians in Gaza City, medics say."),
        ("Gaza toll rises",
         "Israeli strikes kill nine in Gaza, including a Hamas deputy education minister."),
        ("Katz warning",
         "Israel warns it could evict 1,000,000 Palestinians if Hamas does not disarm."),
        ("Houthi strikes",
         "Houthis claim attacks on Saudi ports at Jizan as Saudi forces hit 50 Houthi positions."),
        ("Kuwait attack",
         "Drone attack in Kuwait kills two Italian technicians; Iran denies any role."),
    ]),
    ("EUROPE", [
        ("Trump to Putin",
         "Trump says he told Putin in China to pull back all military aggression in Europe."),
        ("NATO warning",
         "Trump and NATO chief Mark Rutte urge Russia not to expand the war, in a joint statement."),
        ("F-16 aid",
         "US approves a $621.9 million F-16 support package for Ukraine, paid for by European allies."),
        ("Kyiv hit",
         "Russian missiles strike Kyiv, hitting a shopping centre; drones kill seven across Ukraine."),
        ("Pyongyang pause",
         "North Korea suspends KN-23 rocket supplies to Russia, Ukrainian intelligence says."),
    ]),
    ("ASIA-PACIFIC", [
        ("Hong Kong fire",
         "Hong Kong marks the first anniversary of its high-rise fire that killed 168."),
        ("Pacific pact",
         "Australia signs a sweeping security pact with the Solomon Islands to curb Chinese influence."),
        ("Dhaka protest",
         "Bangladesh police fire tear gas at garment workers protesting over minimum wage."),
        ("Thai blast",
         "Blast at a Thai oil refinery injures seven, four of them seriously."),
    ]),
    ("AFRICA", [
        ("Ebola surge",
         "DRC Ebola outbreak passes 12,000 cases as responders withdraw amid unrest."),
        ("Sudan strikes",
         "RSF drone strikes kill 19 civilians in Sudan Blue Nile state."),
        ("Sudan talks",
         "Khartoum rejects an Ethiopian dialogue plan for Sudan."),
        ("Cairo fire",
         "Fuel tanker fire on a Cairo highway kills 31 people."),
    ]),
    ("AMERICAS", [
        ("Thanksgiving travel",
         "US storms disrupt Thanksgiving travel across the country."),
        ("ABC ruling",
         "Judge blocks FCC from early review of ABC licences in a free speech win for Disney."),
        ("Tariff plan",
         "Trump proposes new tariffs on imports from 14 trading partners, including China and the EU."),
        ("EU objects",
         "EU rejects Trump tariff proposals as leading economies push back."),
        ("Birthright blocked",
         "Federal judge blocks Trump executive order restricting birthright citizenship."),
    ]),
    ("TECH", [
        ("Nvidia slide",
         "Nvidia falls 4.7 percent as the rally after Huang return fades."),
        ("Credit watch",
         "S&P puts Nvidia AA rating on CreditWatch negative."),
        ("Space data centres",
         "FCC approves SpaceX plan for one million satellites for data centres in space."),
        ("First Pakistani in orbit",
         "Muhammad Zeeshan Ali reaches China Tiangong station aboard Shenzhou-24."),
    ]),
    ("MARKETS", [
        ("Dow comeback",
         "Dow erases a 1,100 point intraday plunge to close up 0.33 percent at 50,182.95."),
        ("Wall Street",
         "S&P 500 slips 0.25 percent and Nasdaq 0.62 percent before the Thanksgiving close."),
        ("Gold swing",
         "Gold crashes to $3,426.53, a 2026 low, then surges back to $3,589.18 in one day."),
        ("Oil rises",
         "WTI crude rises 2.5 percent to $84.10 as Hormuz tensions linger."),
    ]),
    ("SPORT", [
        ("Bears stun Lions",
         "Caleb Williams hits Rome Odunze with 3 seconds left as the Bears beat the Lions 39-35."),
        ("LeBron triple-double",
         "LeBron James records his first triple-double for the 76ers in a win over the Heat."),
        ("Record pitcher deal",
         "Tarik Skubal and the Mets finalise a $450 million, 9-year contract, a record for a pitcher."),
        ("Eagles stun Cowboys",
         "Jake Elliott hits a 59-yard field goal with 2 seconds left as the Eagles beat the Cowboys 39-38."),
    ]),
]


def wrap_runs(runs, max_width):
    """Greedy-wrap [(text, font), ...] into lines of (text, font) runs.

    Words keep their font. Returns a list of lines; each line is a list of
    (word, font) pairs without trailing spaces.
    """
    words = []
    for text, font in runs:
        for w in text.split(" "):
            if w != "":
                words.append((w, font))
    lines = []
    cur = []
    cur_w = 0
    space_w = {}
    for word, font in words:
        if font not in space_w:
            space_w[font] = font.getlength(" ")
        ww = font.getlength(word)
        add = ww if not cur else space_w[font] + ww
        if cur and cur_w + add > max_width:
            lines.append(cur)
            cur = [(word, font)]
            cur_w = ww
        else:
            cur.append((word, font))
            cur_w += add
    if cur:
        lines.append(cur)
    return lines


def draw_runs(draw, x, y, line):
    """Draw one wrapped line of (word, font) pairs; returns width used."""
    cx = x
    prev_font = None
    for word, font in line:
        if prev_font is not None:
            cx += prev_font.getlength(" ")
        draw.text((cx, y), word, font=font, fill=INK)
        cx += font.getlength(word)
        prev_font = font
    return cx - x


def draw_centered(draw, x0, x1, y, text, font, fill=INK):
    w = font.getlength(text)
    draw.text(((x0 + x1 - w) / 2, y), text, font=font, fill=fill)


def render(path):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([6, 6, W - 7, H - 7], outline=INK, width=2)

    # Masthead.
    draw_centered(d, 0, W, 16, MASTHEAD, SERIF_B(44))
    d.line([(28, 76), (W - 28, 76)], fill=RED, width=2)
    d.text((28, 82), DATE_LINE, font=SANS_B(17), fill=INK)
    cw = SANS_B(17).getlength(COUNT_LINE)
    d.text((W - 28 - cw, 82), COUNT_LINE, font=SANS_B(17), fill=RED)
    d.line([(28, 108), (W - 28, 108)], fill=INK, width=3)

    # Lead story.
    d.text((28, 118), KICKER, font=SANS_B(13), fill=RED)
    head_lines = wrap_runs([(HEADLINE, SERIF_B(30))], W - 56)
    y = 136
    for line in head_lines:
        draw_runs(d, 28, y, line)
        y += 34
    deck_lines = wrap_runs([(DECK, SANS(15))], W - 56)
    y += 2
    for line in deck_lines:
        draw_runs(d, 28, y, line)
        y += 19
    d.line([(28, y + 4), (W - 28, y + 4)], fill=INK, width=2)
    grid_top = y + 14

    # Section grid: 2 columns x 4 rows, taller rows hold 5 items.
    margin = 28
    gutter = 16
    col_w = (W - 2 * margin - gutter) // 2
    row_heights = [194, 158, 194, 158]
    row_gap = 6
    lead_f = SANS_B(12)
    body_f = SANS(12)
    for i, (title, items) in enumerate(SECTIONS):
        col = i % 2
        row = i // 2
        x0 = margin + col * (col_w + gutter)
        y0 = grid_top + sum(row_heights[:row]) + row * row_gap
        d.rectangle([x0, y0, x0 + col_w - 1, y0 + 25], fill=NAVY)
        d.text((x0 + 8, y0 + 5), title, font=SANS_B(14), fill=(255, 255, 255))
        iy = y0 + 33
        for j, (lead, body) in enumerate(items):
            runs = [(lead + ": ", lead_f), (body, body_f)]
            lines = wrap_runs(runs, col_w - 8)
            for ln in lines[:2]:
                draw_runs(d, x0 + 4, iy, ln)
                iy += 14
            if j < len(items) - 1:
                d.line([(x0 + 4, iy + 1), (x0 + col_w - 4, iy + 1)], fill=HAIR, width=1)
                iy += 4

    # Footer, one line.
    d.text((28, H - 30), FOOTER, font=SANS(11), fill=GRAY)

    img.save(path, format="PNG")


if __name__ == "__main__":
    import sys

    render(sys.argv[1] if len(sys.argv) > 1 else "entry.png")
