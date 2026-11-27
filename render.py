"""Front page for Friday 27 November 2026, drawn entirely in code.

One 1024 by 1024 PNG built with PIL and DejaVu. Nothing here moves:
every headline, coordinate and colour is a literal, so running the
program twice writes the same bytes twice. No clock, no random
numbers, no network.
"""

import os

from PIL import Image, ImageDraw, ImageFont

PAGE_W = 1024
PAGE_H = 1024
MARGIN = 28
GUTTER = 16
PAPER = (247, 243, 232)
INK = (20, 20, 20)
ACCENT = (158, 27, 27)
NAVY = (31, 42, 68)
MUTED = (85, 85, 85)
RULE = (216, 210, 192)

DEJAVU = "/usr/share/fonts/truetype/dejavu"


def typeface(kind, size):
    """Load a DejaVu face, falling back to PIL's built-in bitmap font."""
    names = {
        "serif-bold": "DejaVuSerif-Bold.ttf",
        "serif": "DejaVuSerif.ttf",
        "sans-bold": "DejaVuSans-Bold.ttf",
        "sans": "DejaVuSans.ttf",
    }
    try:
        return ImageFont.truetype(os.path.join(DEJAVU, names[kind]), size)
    except (OSError, KeyError):
        return ImageFont.load_default()


TITLE = "THE WORLD IN ONE DAY"
DATELINE = "FRIDAY, 27 NOVEMBER 2026"
COUNT = "35 STORIES, 8 REGIONS"
KICKER = "LEAD STORY, UKRAINE WAR"
HEADLINE = "Trump to Putin: Pull Back All Military Aggression in Europe"
DECK = (
    "The president says he pressed the Russian leader in China to end the "
    "complete bloodbath in Ukraine, and NATO chief Mark Rutte joined the "
    "call at Mar-a-Lago. Thirty-five stories from Friday 27 November 2026 "
    "follow, across eight regions."
)
FOOTNOTE = (
    "Stories of Friday 27 November 2026. Sources: Reuters, AP, AFP, Al Jazeera, "
    "Guardian, BBC, PANA. Rendered in code, no AI image."
)

SECTIONS = [
    {
        "name": "MIDDLE EAST",
        "items": [
            {"head": "Gaza strike kills three", "text": "Israeli drone strike kills three Palestinians in Gaza City, medics say."},
            {"head": "Gaza toll rises", "text": "Israeli strikes kill nine in Gaza, including a Hamas deputy education minister."},
            {"head": "Katz warning", "text": "Israel warns it could evict 1,000,000 Palestinians if Hamas does not disarm."},
            {"head": "Houthi strikes", "text": "Houthis claim attacks on Saudi ports at Jizan as Saudi forces hit 50 Houthi positions."},
            {"head": "Kuwait attack", "text": "Drone attack in Kuwait kills two Italian technicians; Iran denies any role."},
        ],
    },
    {
        "name": "EUROPE",
        "items": [
            {"head": "Trump to Putin", "text": "Trump says he told Putin in China to pull back all military aggression in Europe."},
            {"head": "NATO warning", "text": "Trump and NATO chief Mark Rutte urge Russia not to expand the war, in a joint statement."},
            {"head": "F-16 aid", "text": "US approves a $621.9 million F-16 support package for Ukraine, paid for by European allies."},
            {"head": "Kyiv hit", "text": "Russian missiles strike Kyiv, hitting a shopping centre; drones kill seven across Ukraine."},
            {"head": "Pyongyang pause", "text": "North Korea suspends KN-23 rocket supplies to Russia, Ukrainian intelligence says."},
        ],
    },
    {
        "name": "ASIA-PACIFIC",
        "items": [
            {"head": "Hong Kong fire", "text": "Hong Kong marks the first anniversary of its high-rise fire that killed 168."},
            {"head": "Pacific pact", "text": "Australia signs a sweeping security pact with the Solomon Islands to curb Chinese influence."},
            {"head": "Dhaka protest", "text": "Bangladesh police fire tear gas at garment workers protesting over minimum wage."},
            {"head": "Thai blast", "text": "Blast at a Thai oil refinery injures seven, four of them seriously."},
        ],
    },
    {
        "name": "AFRICA",
        "items": [
            {"head": "Ebola surge", "text": "DRC Ebola outbreak passes 12,000 cases as responders withdraw amid unrest."},
            {"head": "Sudan strikes", "text": "RSF drone strikes kill 19 civilians in Sudan Blue Nile state."},
            {"head": "Sudan talks", "text": "Khartoum rejects an Ethiopian dialogue plan for Sudan."},
            {"head": "Cairo fire", "text": "Fuel tanker fire on a Cairo highway kills 31 people."},
        ],
    },
    {
        "name": "AMERICAS",
        "items": [
            {"head": "Thanksgiving travel", "text": "US storms disrupt Thanksgiving travel across the country."},
            {"head": "ABC ruling", "text": "Judge blocks FCC from early review of ABC licences in a free speech win for Disney."},
            {"head": "Tariff plan", "text": "Trump proposes new tariffs on imports from 14 trading partners, including China and the EU."},
            {"head": "EU objects", "text": "EU rejects Trump tariff proposals as leading economies push back."},
            {"head": "Birthright blocked", "text": "Federal judge blocks Trump executive order restricting birthright citizenship."},
        ],
    },
    {
        "name": "TECH",
        "items": [
            {"head": "Nvidia slide", "text": "Nvidia falls 4.7 percent as the rally after Huang return fades."},
            {"head": "Credit watch", "text": "S&P puts Nvidia AA rating on CreditWatch negative."},
            {"head": "Space data centres", "text": "FCC approves SpaceX plan for one million satellites for data centres in space."},
            {"head": "First Pakistani in orbit", "text": "Muhammad Zeeshan Ali reaches China Tiangong station aboard Shenzhou-24."},
        ],
    },
    {
        "name": "MARKETS",
        "items": [
            {"head": "Dow comeback", "text": "Dow erases a 1,100 point intraday plunge to close up 0.33 percent at 50,182.95."},
            {"head": "Wall Street", "text": "S&P 500 slips 0.25 percent and Nasdaq 0.62 percent before the Thanksgiving close."},
            {"head": "Gold swing", "text": "Gold crashes to $3,426.53, a 2026 low, then surges back to $3,589.18 in one day."},
            {"head": "Oil rises", "text": "WTI crude rises 2.5 percent to $84.10 as Hormuz tensions linger."},
        ],
    },
    {
        "name": "SPORT",
        "items": [
            {"head": "Bears stun Lions", "text": "Caleb Williams hits Rome Odunze with 3 seconds left as the Bears beat the Lions 39-35."},
            {"head": "LeBron triple-double", "text": "LeBron James records his first triple-double for the 76ers in a win over the Heat."},
            {"head": "Record pitcher deal", "text": "Tarik Skubal and the Mets finalise a $450 million, 9-year contract, a record for a pitcher."},
            {"head": "Eagles stun Cowboys", "text": "Jake Elliott hits a 59-yard field goal with 2 seconds left as the Eagles beat the Cowboys 39-38."},
        ],
    },
]


def wrap_words(pairs, width):
    """Greedy-wrap [(word, font), ...] into lines; words keep their font."""
    lines = []
    current = []
    current_w = 0
    gaps = {}
    for word, face in pairs:
        if face not in gaps:
            gaps[face] = face.getlength(" ")
        word_w = face.getlength(word)
        extra = word_w if not current else gaps[face] + word_w
        if current and current_w + extra > width:
            lines.append(current)
            current = [(word, face)]
            current_w = word_w
        else:
            current.append((word, face))
            current_w += extra
    if current:
        lines.append(current)
    return lines


def draw_line(pen, x, y, line):
    """Draw one wrapped line of (word, font) pairs; returns its width."""
    cursor = x
    previous = None
    for word, face in line:
        if previous is not None:
            cursor += previous.getlength(" ")
        pen.text((cursor, y), word, font=face, fill=INK)
        cursor += face.getlength(word)
        previous = face
    return cursor - x


def wrap_plain(text, face, width):
    """Wrap plain text in one font into lines of (word, font) pairs."""
    return wrap_words([(w, face) for w in text.split(" ") if w], width)


def wrap_item(head, text, bold, regular, width):
    """Wrap one news item: bold head words, then the regular body."""
    pairs = [(w, bold) for w in (head + ":").split(" ")]
    pairs += [(w, regular) for w in text.split(" ") if w]
    return wrap_words(pairs, width)


def render(path):
    page = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
    pen = ImageDraw.Draw(page)
    pen.rectangle([6, 6, PAGE_W - 7, PAGE_H - 7], outline=INK, width=2)

    # Masthead.
    mast = typeface("serif-bold", 44)
    pen.text(((PAGE_W - mast.getlength(TITLE)) / 2, 16), TITLE, font=mast, fill=INK)
    pen.line([(MARGIN, 76), (PAGE_W - MARGIN, 76)], fill=ACCENT, width=2)
    dateline_face = typeface("sans-bold", 17)
    pen.text((MARGIN, 82), DATELINE, font=dateline_face, fill=INK)
    count_w = dateline_face.getlength(COUNT)
    pen.text((PAGE_W - MARGIN - count_w, 82), COUNT, font=dateline_face, fill=ACCENT)
    pen.line([(MARGIN, 108), (PAGE_W - MARGIN, 108)], fill=INK, width=3)

    # Lead story.
    pen.text((MARGIN, 118), KICKER, font=typeface("sans-bold", 13), fill=ACCENT)
    y = 136
    for line in wrap_plain(HEADLINE, typeface("serif-bold", 30), PAGE_W - 2 * MARGIN):
        draw_line(pen, MARGIN, y, line)
        y += 34
    y += 2
    for line in wrap_plain(DECK, typeface("sans", 15), PAGE_W - 2 * MARGIN):
        draw_line(pen, MARGIN, y, line)
        y += 19
    pen.line([(MARGIN, y + 4), (PAGE_W - MARGIN, y + 4)], fill=INK, width=2)
    grid_top = y + 14

    # Section grid: 2 columns by 4 rows; taller rows hold 5 items.
    col_w = (PAGE_W - 2 * MARGIN - GUTTER) // 2
    row_heights = [194, 158, 194, 158]
    row_gap = 6
    bold = typeface("sans-bold", 12)
    regular = typeface("sans", 12)
    for index, section in enumerate(SECTIONS):
        col = index % 2
        row = index // 2
        x0 = MARGIN + col * (col_w + GUTTER)
        y0 = grid_top + sum(row_heights[:row]) + row * row_gap
        pen.rectangle([x0, y0, x0 + col_w - 1, y0 + 25], fill=NAVY)
        pen.text((x0 + 8, y0 + 5), section["name"], font=typeface("sans-bold", 14), fill=(255, 255, 255))
        iy = y0 + 33
        items = section["items"]
        for j, item in enumerate(items):
            lines = wrap_item(item["head"], item["text"], bold, regular, col_w - 8)
            for ln in lines[:2]:
                draw_line(pen, x0 + 4, iy, ln)
                iy += 14
            if j < len(items) - 1:
                pen.line([(x0 + 4, iy + 1), (x0 + col_w - 4, iy + 1)], fill=RULE, width=1)
                iy += 4

    # Footer, one line.
    pen.text((MARGIN, PAGE_H - 30), FOOTNOTE, font=typeface("sans", 11), fill=MUTED)

    page.save(path, format="PNG")


if __name__ == "__main__":
    import sys

    render(sys.argv[1] if len(sys.argv) > 1 else "entry.png")
