"""Pillow overlays: upscale each render to 1080x1920 and add tag, title, word-by-word captions,
fact chips, footer and THE REAL SCIENCE card. Usage: python3 overlay.py [start end]"""
import sys, os, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from timeline import LINES, CARD_START, FPS, DUR

W, H = 1080, 1920
F = "/usr/share/fonts/opentype/inter/"
def font(w, s): return ImageFont.truetype(F + f"Inter-{w}.otf", s)
AMBER = (255, 176, 46); WHITE = (255, 255, 255); INK = (18, 12, 6)

# ---- per-episode content: the only block to change for a new episode ----
EP_NUM = 55   # Recovery plan r4 · V3 OUTLIER (binding from TIL-54) · all-Blender
TITLE = ["A TEASPOON OF", "NEUTRON STAR"]
FACTS = [  # (start, end, text) — times match the narration lines
    (4.40, 6.10, "≈ 500 MILLION MILLION kg PER m³"),
    (8.60, 10.10, "1 TEASPOON ≈ 2.5 BILLION TONNES"),
    (11.20, 13.40, "1 m AWAY: ≈ 17 × EARTH'S PULL"),
]
CARD_SUB = "Thought experiment: neutron-star matter on Earth"
CARD = [("Neutron-star matter", "≈ 5×10¹⁷ kg/m³", "average density · UIUC Physics Van"),
        ("1 teaspoon (5 mL)", "≈ 2.5 billion t", "NASA: 1 sugar cube ≈ a mountain"),
        ("Its pull at 1 m", "≈ 17 g", "Newton G·m/r² · our estimate"),
       ]
DISCLAIMER = "Don't try this. Outside its star, it would explode."
DISC_COLOR = (255, 120, 90)   # red "Don't try this."
NEXT = "TOMORROW: ICE ON WOOD OR METAL?"   # binds TIL-56 = B2
# bet (recovery plan rule 2): two options side by side from frame 0, then the reveal
RED_B, GREEN_B = (225, 55, 40), (30, 170, 75)
BET_X = 335             # pills sit over the spoon (left) and the mountain (right)
BET_END = 2.40          # both options through the hook line (chip 1 needs the band at 4.4 s)
REVEAL_START = 6.55     # "IT'S A TIE" from the reveal word
OUT_END = 8.50          # "IT'S A TIE" until the drop
STUCK_START = 99.0      # unused this episode
SHIFT_UP = (247, 346, 72)   # frames f0..f1 shifted up by dy px (set C)
LOW_LINES = set()   # two-row captions that start 40 px lower; empty by default
NEXT_START = round(CARD_START + 0.40, 2)

# ---- follow invite (Claudio, 20 Nov 2026: "invite the viewer to subscribe to the channel") — house rule, every reel ----
# Shown mid-reel, while most viewers are still watching (avg watch ≈ 9 s; the 13.5 s end card is seen by few),
# and again on the end card. Placed between the captions (~1330 px) and Instagram's bottom UI (> 1540 px).
FOLLOW_TEXT = "FOLLOW · A NEW IMPOSSIBLE EXPERIMENT EVERY DAY"
FOLLOW_START, FOLLOW_END = 5.0, 8.2
END_FOLLOW = "FOLLOW @the.impossible.lab"

def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3

def shadow_text(base, xy, text, fnt, fill, anchor="mm", blur=10, alpha=170, stroke=0):
    sh = Image.new("RGBA", base.size, (0, 0, 0, 0)); d = ImageDraw.Draw(sh)
    d.text((xy[0], xy[1] + 4), text, font=fnt, fill=(0, 0, 0, alpha), anchor=anchor, stroke_width=stroke + 3, stroke_fill=(0, 0, 0, alpha))
    base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))
    ImageDraw.Draw(base).text(xy, text, font=fnt, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=INK)

def pill(base, cx, cy, text, fnt, bg, fg, pad=(28, 14), a=1.0):
    d = ImageDraw.Draw(base); bb = d.textbbox((0, 0), text, font=fnt)
    w, h = bb[2] - bb[0] + 2 * pad[0], bb[3] - bb[1] + 2 * pad[1]
    lay = Image.new("RGBA", base.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    dl.rounded_rectangle((cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), radius=h / 2, fill=(*bg, int(235 * a)))
    dl.text((cx, cy), text, font=fnt, fill=(*fg, int(255 * a)), anchor="mm")
    base.alpha_composite(lay)

def wrap(words, fnt, maxw, d):
    rows, cur = [], []
    for w in words:
        test = " ".join(x["w"] for x in cur + [w])
        if cur and d.textlength(test, font=fnt) > maxw: rows.append(cur); cur = [w]
        else: cur.append(w)
    if cur: rows.append(cur)
    return rows

def frame(f):
    t = f / FPS
    src = Image.open(f"frames/{f:04d}.png").convert("RGBA").resize((W, H), Image.LANCZOS)
    if SHIFT_UP and SHIFT_UP[0] <= f <= SHIFT_UP[1]:   # ep55 set C: lift the spoon + 1 m line above the IG UI (y < 1540)
        dy = SHIFT_UP[2]; sh = Image.new("RGBA", (W, H)); sh.paste(src.crop((0, dy, W, H)), (0, 0))
        sh.paste(src.crop((0, H - 1, W, H)).resize((W, dy)), (0, H - dy)); src = sh
    img = src
    # top/bottom gradient for legibility
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    for y in range(520): gd.line([(0, y), (W, y)], fill=(0, 0, 0, int(150 * (1 - y / 520) ** 1.6)))
    for y in range(H - 600, H): gd.line([(0, y), (W, y)], fill=(0, 0, 0, int(170 * ((y - (H - 600)) / 600) ** 1.6)))
    img.alpha_composite(g)

    # tag
    pill(img, W / 2, 150, "THE IMPOSSIBLE LAB" if EP_NUM is None else f"THE IMPOSSIBLE LAB  ·  #{EP_NUM:02d}", font("Bold", 34), AMBER, INK)
    # title: big for the hook, then smaller
    k = ease((t - 1.3) / 0.5)
    size = int(84 - 26 * k); y0 = 250 - 10 * k
    while size > 40 and max(font("Black", size).getlength(x) for x in TITLE) > 960: size -= 1
    tf = font("Black", size)
    for i, row in enumerate(TITLE):
        shadow_text(img, (W / 2, y0 + i * size * 1.12), row, tf, WHITE if i == 0 else AMBER)

    # bet pills
    bf = font("ExtraBold", 38)
    if t < BET_END:
        al = ease((BET_END - t) / 0.25)
        pill(img, W / 2 - BET_X, 426, "TEASPOON", bf, AMBER, INK, pad=(30, 14), a=al)
        pill(img, W / 2 + BET_X, 426, "MOUNTAIN", bf, AMBER, INK, pad=(30, 14), a=al)
        shadow_text(img, (W / 2, 426), "WHICH IS HEAVIER?", font("Black", 36), WHITE, blur=6)
    elif REVEAL_START <= t < OUT_END:
        al = min(ease((t - REVEAL_START) / 0.25), ease((OUT_END - t) / 0.25))
        pill(img, W / 2, 552, "= IT'S A TIE", font("ExtraBold", 44), GREEN_B, WHITE, pad=(30, 16), a=al)
    # fact chips
    for (a, b, txt) in FACTS:
        if a <= t <= b:
            al = min(ease((t - a) / 0.25), ease((b - t) / 0.25))
            pill(img, W / 2, 440 + 20 * (1 - al), txt, font("ExtraBold", 40), (20, 60, 160), WHITE, a=al)

    # word-by-word captions
    d = ImageDraw.Draw(img)
    cf = font("Black", 68)
    for l in LINES:
        if l["start"] - 0.05 <= t <= l["end"] + 0.12:
            shown = [w for w in l["words"] if w["t"] <= t] or l["words"][:1]
            # two-sentence lines: once the second sentence starts, show only it (keeps captions to <= 2 rows)
            ends = [i for i, w in enumerate(shown[:-1]) if w["w"][-1] in ".?!"]
            if ends: shown = shown[ends[-1] + 1:]
            rows = wrap(shown, cf, W - 160, d)
            rows = rows[-2:]   # never more than 2 caption rows (a 3rd row touched the FOLLOW pill in ep. 24)
            yb = 1330 - (len(rows) - 1) * (0 if l["i"] in LOW_LINES else 40)
            for ri, row in enumerate(rows):
                xs = sum(d.textlength(w["w"] + " ", font=cf) for w in row) - d.textlength(" ", font=cf)
                x = W / 2 - xs / 2
                for w in row:
                    active = w is shown[-1]
                    pop = 1 + 0.12 * (1 - ease((t - w["t"]) / 0.12)) if active else 1
                    fnt = font("Black", int(68 * pop))
                    shadow_text(img, (x, yb + ri * 84), w["w"], fnt, AMBER if active else WHITE, anchor="lm", blur=8, stroke=4)
                    x += d.textlength(w["w"] + " ", font=cf)

    # footer
    shadow_text(img, (W / 2, H - 120), "@the.impossible.lab", font("Bold", 36), WHITE)
    shadow_text(img, (W / 2, H - 72), "real science · impossible situations", font("Medium", 28), (235, 225, 210))

    # THE REAL SCIENCE card
    if t >= CARD_START:
        a = ease((t - CARD_START) / 0.35)
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
        cx0, cy0, cw, ch = 90, 640 + 80 * (1 - a), W - 180, 640
        dl.rounded_rectangle((cx0, cy0, cx0 + cw, cy0 + ch), radius=36, fill=(16, 12, 8, int(232 * a)), outline=(*AMBER, int(255 * a)), width=4)
        dl.text((W / 2, cy0 + 80), "THE REAL SCIENCE", font=font("Black", 58), fill=(*AMBER, int(255 * a)), anchor="mm")
        dl.text((W / 2, cy0 + 138), CARD_SUB, font=font("Medium", 30), fill=(220, 210, 195, int(255 * a)), anchor="mm")
        for i, (lab, val, ref) in enumerate(CARD):
            yy = cy0 + 240 + i * 125
            dl.line((cx0 + 50, yy - 52, cx0 + cw - 50, yy - 52), fill=(255, 255, 255, int(40 * a)), width=2)
            dl.text((cx0 + 60, yy), lab, font=font("SemiBold", 40), fill=(235, 228, 215, int(255 * a)), anchor="lm")
            dl.text((cx0 + cw - 60, yy - 14), val, font=font("Black", 50), fill=(255, 255, 255, int(255 * a)), anchor="rm")
            dl.text((cx0 + cw - 60, yy + 30), ref, font=font("Medium", 26), fill=(200, 190, 175, int(255 * a)), anchor="rm")
        dl.text((W / 2, cy0 + ch - 50), DISCLAIMER, font=font("SemiBold", 30), fill=(*globals().get("DISC_COLOR", (255, 120, 90)), int(255 * a)), anchor="mm")
        img.alpha_composite(lay)
    if t >= NEXT_START:
        a2 = ease((t - NEXT_START) / 0.35)
        ns = 50
        while ns > 36 and font("Black", ns).getlength(NEXT) > 820: ns -= 2
        pill(img, W / 2, 1390 + 30 * (1 - a2), NEXT, font("Black", ns), AMBER, INK, pad=(40, 22), a=a2)
        pill(img, W / 2, 1488 + 30 * (1 - a2), END_FOLLOW, font("Black", 38), WHITE, INK, pad=(34, 16), a=a2)
    # mid-reel follow invite
    if FOLLOW_START <= t <= FOLLOW_END and t < CARD_START:
        a3 = min(ease((t - FOLLOW_START) / 0.3), ease((FOLLOW_END - t) / 0.3))
        fs = 36
        while fs > 28 and font("ExtraBold", fs).getlength(FOLLOW_TEXT) > 860: fs -= 1
        pill(img, W / 2, 1478 + 18 * (1 - a3), FOLLOW_TEXT, font("ExtraBold", fs), AMBER, INK, pad=(30, 16), a=a3)
    return img.convert("RGB")

if __name__ == "__main__":
    a, b = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (0, int(DUR * FPS) - 1)
    os.makedirs("comp", exist_ok=True)
    for f in range(a, b + 1):
        if os.path.exists(f"frames/{f:04d}.png"):
            frame(f).save(f"comp/{f:04d}.png", compress_level=1)
