"""What-If format test: timeline, captions/notes overlay on AI clips, music bed, mix."""
import json, re, math, sys, os
import numpy as np, soundfile as sf
from scipy.signal import resample_poly, butter, sosfilt
from PIL import Image, ImageDraw, ImageFont, ImageFilter
DUR, FPS, W, H = 30.0, 24, 1080, 1920
START, GAP = 0.3, 0.38
VOICE = "am_michael"
L = json.load(open("vo/lines.json"))
t = START
for l in L:
    l["start"] = round(t, 3); l["end"] = round(t + l["dur"], 3); t = l["end"] + GAP
    words = l["text"].split(); w = [len(re.sub(r"[^\w]", "", x)) + 2 + (3 if x[-1] in ",.?" else 0) for x in words]
    tot = sum(w); acc = l["start"] + l["dur"] * 0.03; ws = []
    for word, wt in zip(words, w): ws.append((word, acc)); acc += l["dur"] * 0.92 * wt / tot
    # chunk: split at punctuation, then into balanced groups of <= 3 words
    segs, cur = [], []
    for word, tt in ws:
        cur.append((word, tt))
        if word[-1] in ",.?": segs.append(cur); cur = []
    if cur: segs.append(cur)
    ch = []
    for sg in segs:
        g = math.ceil(len(sg) / 4); q, r = divmod(len(sg), g); k = 0
        for j in range(g):
            n = q + (1 if j < r else 0); ch.append(sg[k:k + n]); k += n
    l["chunks"] = [(" ".join(x[0] for x in c), c[0][1]) for c in ch]
END_SPEECH = L[-1]["end"]
CHUNKS = [(txt, t0) for l in L for txt, t0 in l["chunks"]]
NOTES = [  # tiny top-left source notes (reference style)
    (L[0]["start"], L[1]["end"] + 0.2, "tryptophan: an amino acid used to make serotonin and melatonin"),
    (L[2]["start"], L[3]["end"] + 0.3, "tryptophan per 100 g: turkey 0.24 · chicken 0.24 · cheddar 0.32 g (USDA)"),
    (L[4]["start"], L[5]["end"] + 0.3, "turkey ≈ 250 mg per 85 g · supplements 1,000–3,000 mg · Harvard Health"),
    (L[6]["start"], L[6]["end"] + 0.3, "it competes with other large neutral amino acids to enter the brain"),
    (L[7]["start"], L[7]["end"] + 0.3, "post-meal sleepiness: digesting a big meal · Harvard Health"),
]
F = "/usr/share/fonts/opentype/inter/"
def font(w, s): return ImageFont.truetype(F + f"Inter-{w}.otf", s)
def stext(img, xy, txt, fnt, fill, anchor="mm", blur=6, stroke=3):
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(sh)
    d.text((xy[0], xy[1] + 3), txt, font=fnt, fill=(0, 0, 0, 190), anchor=anchor, stroke_width=stroke + 2, stroke_fill=(0, 0, 0, 190))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))
    ImageDraw.Draw(img).text(xy, txt, font=fnt, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=(0, 0, 0))
def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3
CAP_Y = 1300
def overlay(t):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    if t < END_SPEECH + 0.2:
        cur = [c for c in CHUNKS if c[1] <= t]
        if cur:
            txt, t0 = cur[-1]
            # hide during long gaps
            line = next(l for l in L if any(c[1] == t0 for c in l["chunks"]))
            if t <= line["end"] + 0.25:
                stext(img, (W / 2, CAP_Y), txt, font("Bold", 58), (255, 255, 255, 255))
    for a, b, txt in NOTES:
        if a <= t <= b:
            al = int(215 * min(ease((t - a) / 0.3), ease((b - t) / 0.3)))
            stext(img, (64, 120), txt, font("Medium", 26), (255, 255, 255, al), anchor="lm", blur=4, stroke=0)
    if t >= END_SPEECH + 0.4:
        a = ease((t - END_SPEECH - 0.4) / 0.5)
        stext(img, (W / 2, CAP_Y - 40), "Follow @the.impossible.lab", font("Bold", 50), (255, 255, 255, int(255 * a)))
        stext(img, (W / 2, CAP_Y + 30), "a new impossible experiment every day", font("Medium", 32), (235, 230, 220, int(235 * a)), stroke=2)
        stext(img, (64, 120), "Don't try this: no supplements or giant meals to test it · ask a doctor", font("Medium", 26), (255, 150, 120, int(230 * a)), anchor="lm", blur=4, stroke=0)
    return img

def mix():
    SR = 48000; N = int(DUR * SR); rng = np.random.default_rng(9)
    def put(buf, x, s, g=1.0):
        i = int(s * SR); x = x[: max(0, N - i)]; buf[i:i + len(x)] += x * g
    lp = lambda x, f: sosfilt(butter(4, f, "low", fs=SR, output="sos"), x)
    bp = lambda x, a, b: sosfilt(butter(2, [a, b], "band", fs=SR, output="sos"), x)
    vo = np.zeros(N)
    for l in L:
        x, sr = sf.read(f"vo/{VOICE}_{l['i']}.wav")
        if sr != SR: x = resample_poly(x, SR, sr)
        put(vo, x, l["start"])
    tt = np.arange(N) / SR
    # cinematic bed: slow minor pad (Dm - Bb - F - C), sub drone, soft heartbeat-like pulse, airy noise
    mtof = lambda m: 440 * 2 ** ((m - 69) / 12)
    chords = [[50, 53, 57, 62], [46, 50, 53, 58], [41, 45, 48, 53], [48, 52, 55, 60]]
    pad = np.zeros(N); seg = 7.5
    for k in range(int(DUR / seg) + 1):
        n = int(seg * 1.15 * SR); u = np.arange(n) / SR
        envl = np.sin(np.pi * np.clip(u / (seg * 1.15), 0, 1)) ** 1.2
        x = sum(np.sin(2 * np.pi * mtof(m) * u * (1 + 0.0015 * j)) + 0.4 * np.sin(2 * np.pi * mtof(m + 12) * u) for j, m in enumerate(chords[k % 4]))
        put(pad, x * envl, k * seg, 0.05)
    pad = lp(pad, 1800)
    drone = np.sin(2 * np.pi * mtof(38) * tt) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.07 * tt)) * 0.10
    air = bp(rng.standard_normal(N), 2500, 7000) * 0.012 * (0.5 + 0.5 * np.sin(2 * np.pi * 0.11 * tt))
    pulse = np.zeros(N)
    for b in np.arange(0.0, DUR, 60 / 64):
        n = int(0.25 * SR); u = np.arange(n) / SR
        put(pulse, np.sin(2 * np.pi * (52 + 30 * np.exp(-u * 30)) * u) * np.exp(-u * 14), b, 0.22)
    swell = np.zeros(N)
    for l in (L[2], L[4], L[7]):   # soft risers into the key beats
        n = int(1.2 * SR); u = np.arange(n) / SR
        put(swell, bp(rng.standard_normal(n), 300, 3000) * (u / 1.2) ** 2 * 0.25, l["start"] - 1.1)
    music = (pad + drone + air + pulse + swell)
    music *= np.where(tt > DUR - 2.5, np.clip((DUR - tt) / 2.5, 0, 1), 1)
    # duck under voice
    env = np.convolve(np.abs(vo), np.ones(4800) / 4800, "same"); duck = 1 - 0.45 * np.clip(env / (env.max() * 0.3), 0, 1)
    m = vo * 1.0 + music * 0.9 * duck
    m[:2400] *= np.linspace(0, 1, 2400); m /= np.abs(m).max() * 1.12
    sf.write("mix.wav", np.stack([m, m], 1), SR, subtype="PCM_24"); print("mix ok", END_SPEECH)

if __name__ == "__main__":
    if sys.argv[1] == "times":
        for l in L: print(l["i"], l["start"], l["end"], l["chunks"])
        print("speech ends", END_SPEECH)
    elif sys.argv[1] == "mix": mix()
    elif sys.argv[1] == "ovl":
        os.makedirs("ovl", exist_ok=True)
        for f in range(int(DUR * FPS)):
            overlay(f / FPS).save(f"ovl/{f:04d}.png", compress_level=1)
