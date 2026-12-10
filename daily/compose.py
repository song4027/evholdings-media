"""EV HOLDINGS daily ad image composer (4:5, 1080x1350).

Usage:
  python3 compose.py BG.jpg OUT.jpg spec.json
spec.json: {"tag": "...", "l1": "...", "l2": "...", "sub1": "...", "sub2": "...", "ar": "<optional Arabic line>"}
l2 is drawn in the accent colour. Text sits on the top ~45 %, so the AI background must
have the car in the lower half and calm sky/space at the top.
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont

D = os.path.dirname(os.path.abspath(__file__))
PF = f"{D}/fonts/PlayfairDisplay[wght].ttf"
IS = f"{D}/fonts/Inter-SemiBold.otf"
IM = f"{D}/fonts/Inter-Medium.otf"
AMB = f"{D}/fonts/Amiri-Bold.ttf"
LOGO = f"{D}/logo.png"
W, H, M = 1080, 1350, 80
WHITE = (255, 255, 255); ACC = (255, 190, 140); SUB = (236, 236, 242); NAVY = (14, 18, 40)


def pf(size):
    f = ImageFont.truetype(PF, size)
    try: f.set_variation_by_name("Bold")
    except Exception: pass
    return f


def grad(im, top_a, top_end, bot_start, bot_a):
    g = Image.new("L", (1, H))
    for y in range(H):
        a = int(top_a * max(0, 1 - y / top_end) ** 1.1)
        if y > bot_start: a = max(a, int(bot_a * ((y - bot_start) / (H - bot_start)) ** 1.2))
        g.putpixel((0, y), a)
    return Image.composite(Image.new("RGB", (W, H), NAVY), im, g.resize((W, H)))


def tracked(d, x, y, s, f, fill, tr):
    for c in s:
        d.text((x, y), c, font=f, fill=fill); x += d.textlength(c, font=f) + tr
    return x


def make(bg, out, T):
    im = Image.open(bg).convert("RGB")
    s = max(W / im.width, H / im.height)
    im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    x0 = (im.width - W) // 2; y0 = (im.height - H) // 2
    im = im.crop((x0, y0, x0 + W, y0 + H))
    foot_y, ty = 1258, 190
    im = grad(im, 170, int(H * 0.60), foot_y - 200, 215)
    d = ImageDraw.Draw(im)
    lg = Image.open(LOGO).convert("RGB").resize((56, 56), Image.LANCZOS)
    mk = Image.new("L", (56, 56), 0); ImageDraw.Draw(mk).ellipse((0, 0, 55, 55), fill=255)
    im.paste(lg, (M, ty - 120), mk)
    tracked(d, M + 74, ty - 104, "EV HOLDINGS  ·  KOREA", ImageFont.truetype(IS, 22), WHITE, 4)
    tracked(d, M, ty, T["tag"].upper(), ImageFont.truetype(IS, 24), ACC, 5)
    ts = 104
    while max(d.textlength(T["l1"], font=pf(ts)), d.textlength(T["l2"], font=pf(ts))) > W - 2 * M: ts -= 4
    tf = pf(ts); y = ty + 50
    d.text((M, y), T["l1"], font=tf, fill=WHITE); y += int(ts * 1.12)
    d.text((M, y), T["l2"], font=tf, fill=ACC); y += int(ts * 1.12) + 26
    if T.get("ar"):
        fa = ImageFont.truetype(AMB, 44, layout_engine=ImageFont.Layout.RAQM)
        d.text((W - M, y - 10), T["ar"], font=fa, fill=ACC, anchor="ra", direction="rtl", language="ar"); y += 66
    ss = 34
    while max(d.textlength(T["sub1"], font=ImageFont.truetype(IM, ss)), d.textlength(T.get("sub2", ""), font=ImageFont.truetype(IM, ss))) > W - 2 * M: ss -= 2
    sf = ImageFont.truetype(IM, ss)
    d.text((M, y), T["sub1"], font=sf, fill=SUB); y += int(ss * 1.4)
    if T.get("sub2"): d.text((M, y), T["sub2"], font=sf, fill=SUB)
    d.line((M, foot_y - 26, W - M, foot_y - 26), fill=WHITE, width=1)
    ff = ImageFont.truetype(IS, 30); fs = ImageFont.truetype(IM, 26)
    d.text((M, foot_y), "WhatsApp +82 10 5228 7329", font=ff, fill=WHITE)
    web = "evhkorea.com"
    d.text((W - M - d.textlength(web, font=fs), foot_y + 4), web, font=fs, fill=(220, 220, 228))
    im.save(out, quality=93)


if __name__ == "__main__":
    make(sys.argv[1], sys.argv[2], json.load(open(sys.argv[3])))
