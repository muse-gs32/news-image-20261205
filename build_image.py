#!/usr/bin/env python3
"""Draw 'The World Today' front page for Saturday, December 5, 2026.

One 1024x1024 PNG summing up the day's world news: a lead story,
five more stories in columns, and an 'Also today' strip. Facts were
checked against wire and major-outlet reporting of Dec 4-5, 2026
(Reuters, CNN, WSJ, Al Jazeera, WMO). Pure Pillow, no network.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
MARGIN = 46
PAPER = (246, 241, 231)
INK = (25, 23, 19)
RED = (168, 35, 26)
MUTED = (92, 86, 74)
TINT = (236, 228, 211)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_width):
    """Greedy word wrap using real glyph widths."""
    lines, cur = [], ""
    for word in text.split():
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_width:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def block(draw, x, y, width, kicker, headline, body,
          head_size, body_size, body_font=SANS):
    """One story: red kicker, serif headline, body text. Returns new y."""
    kf = font(SANS_B, 19)
    draw.rectangle([x, y + 2, x + 26, y + 7], fill=RED)
    draw.text((x + 34, y - 4), kicker, font=kf, fill=RED)
    y += 30
    hf = font(SERIF_B, head_size)
    for line in wrap(draw, headline, hf, width):
        draw.text((x, y), line, font=hf, fill=INK)
        y += int(head_size * 1.12)
    y += 6
    bf = font(body_font, body_size)
    for line in wrap(draw, body, bf, width):
        draw.text((x, y), line, font=bf, fill=(52, 48, 40))
        y += int(body_size * 1.32)
    return y


def rule(draw, y, weight=2, x0=MARGIN, x1=W - MARGIN):
    draw.rectangle([x0, y, x1, y + weight], fill=INK)
    return y + weight


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    inner = W - 2 * MARGIN

    # Masthead
    y = rule(d, 28, 3)
    mast = font(SERIF_B, 56)
    title = "THE WORLD TODAY"
    tw = d.textlength(title, font=mast)
    d.text(((W - tw) / 2, y + 8), title, font=mast, fill=INK)
    y += 76
    y = rule(d, y, 1)
    date_f = font(SANS_B, 20)
    d.text((MARGIN, y + 7), "SATURDAY, DECEMBER 5, 2026", font=date_f, fill=INK)
    tag = "THE DAY'S WORLD NEWS IN ONE IMAGE"
    d.text((W - MARGIN - d.textlength(tag, font=date_f), y + 7),
           tag, font=date_f, fill=MUTED)
    y += 36
    y = rule(d, y, 3)
    y += 16

    # Lead story
    y = block(
        d, MARGIN, y, inner,
        "BEIJING · DIPLOMACY",
        "Kim Jong Un makes first state visit to China",
        "North Korea's leader travelled by armoured train to Beijing and met "
        "President Xi Jinping on Dec 1-3, in a visit heavy with pomp and "
        "symbolism that signals a warming axis between the two neighbours.",
        head_size=48, body_size=24, body_font=SERIF)
    y += 12
    y = rule(d, y, 1)
    y += 14

    # Three columns
    stories3 = [
        ("KYIV · WAR IN UKRAINE",
         "Russian strikes pound Kyiv, embassy damaged",
         "Days of drone and missile attacks kill more than 20 in the capital "
         "this week, damaging the German embassy and National Opera. Berlin "
         "summons Russia's ambassador, pledges more IRIS-T defence."),
        ("SAROV · RUSSIA",
         "Blast at nuclear weapons centre kills five",
         "A gunpowder charge self-detonates at a conventional-arms shop in "
         "the closed city of Sarov, home of Russia's main nuclear lab. "
         "Officials say radiation is normal; no fissile material involved."),
        ("GAZA · HUMANITARIAN",
         "Winter rains flood displacement camps",
         "Torrential rain inundates tent camps across Gaza, deepening the "
         "crisis for displaced families already short of shelter, food and "
         "clean water."),
    ]
    gap = 30
    col_w = (inner - 2 * gap) // 3
    bottoms = []
    for i, (k, h, b) in enumerate(stories3):
        x = MARGIN + i * (col_w + gap)
        if i:
            d.rectangle([x - gap // 2, y, x - gap // 2 + 1, y + 248],
                        fill=(190, 180, 158))
        bottoms.append(block(d, x, y, col_w, k, h, b, 27, 18))
    y = max(bottoms) + 10
    y = rule(d, y, 1)
    y += 18

    # Two columns
    stories2 = [
        ("CLIMATE · WMO",
         "Supersized El Niño to persist into 2027",
         "The UN weather agency warns the powerful El Niño will prolong "
         "extreme heat, floods and drought around the world well into "
         "next year."),
        ("MARKETS · CRYPTO",
         "Bitcoin crashes below $50,000",
         "Encryption-security fears drive a sharp sell-off across crypto "
         "markets, pushing investor fear gauges to record lows."),
    ]
    col2_w = (inner - gap) // 2
    bottoms = []
    for i, (k, h, b) in enumerate(stories2):
        x = MARGIN + i * (col2_w + gap)
        if i:
            d.rectangle([x - gap // 2, y, x - gap // 2 + 1, y + 150],
                        fill=(190, 180, 158))
        bottoms.append(block(d, x, y, col2_w, k, h, b, 29, 19))
    y = max(bottoms) + 12

    # Also today strip
    also = [
        "UN seeks $2.8bn for Horn of Africa famine",
        "Cuba protests jet flight over Havana",
        "India's central bank hikes repo rate to 6%",
        "Four cheetah cubs born at Kuno; total 66",
        "Chess: Gukesh draws Sindarov, who leads",
        "World Soil Day marked worldwide",
    ]
    box_h = 136
    d.rectangle([MARGIN, y, W - MARGIN, y + box_h], fill=TINT)
    d.rectangle([MARGIN, y, W - MARGIN, y + 4], fill=RED)
    d.text((MARGIN + 18, y + 14), "ALSO TODAY",
           font=font(SANS_B, 21), fill=RED)
    item_f = font(SANS, 19)
    col_w2 = (inner - 36 - gap) // 2
    for i, item in enumerate(also):
        cx = MARGIN + 18 + (i % 2) * (col_w2 + gap)
        cy = y + 50 + (i // 2) * 29
        d.rectangle([cx, cy + 7, cx + 8, cy + 15], fill=RED)
        d.text((cx + 18, cy), item, font=item_f, fill=INK)
    y += box_h + 10

    foot = "Sources: Reuters, CNN, WSJ, Al Jazeera, WMO and wire reports, Dec 4-5, 2026"
    ff = font(SANS, 17)
    d.text(((W - d.textlength(foot, font=ff)) / 2, y), foot,
           font=ff, fill=MUTED)
    print("content bottom:", y + 22)
    img.save("news.png", optimize=True)


if __name__ == "__main__":
    main()
