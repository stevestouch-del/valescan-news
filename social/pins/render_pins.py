"""Render ValeScan Pinterest pins (1000x1500, 2:3).

Usage: python social/pins/render_pins.py social/pins/pins.json
Writes social/pins/out/<id>.jpg for every pin that has no image yet.
Types: "case" (photo + headline) and "list" (photo top, numbered list below).
"""
import io, json, os, sys, urllib.request
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1000, 1500
NAVY = (8, 23, 38); NAVY_2 = (24, 40, 62)
GOLD = (241, 170, 54); IVORY = (247, 243, 234); MUTED = (201, 194, 182)
M = 72
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = os.path.join(ROOT, "fonts")
SHIELD = os.path.join(ROOT, "assets", "shield.png")

def F(name, s): return ImageFont.truetype(os.path.join(FONTS, name), s)
def HF(s): return F("InterDisplay-Bold.otf", s)
def BF(s): return F("Inter-Medium.otf", s)
def LF(s): return F("Inter-SemiBold.otf", s)

def wrap(d, text, f, width):
    out = []
    for para in text.split("\n"):
        line = ""
        for w in para.split():
            t = (line + " " + w).strip()
            if d.textlength(t, font=f) <= width: line = t
            else:
                if line: out.append(line)
                line = w
        out.append(line)
    return out

def fit(d, text, mk, width, max_h, start, minimum, sp):
    s = start
    while s >= minimum:
        f = mk(s); ls = wrap(d, text, f, width)
        if len(ls) * s * sp <= max_h: return f, ls, s
        s -= 2
    f = mk(minimum); return f, wrap(d, text, f, width), minimum

def photo(url):
    u = url + ("&" if "?" in url else "?") + "w=1400&q=85&fm=jpg"
    req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
    return Image.open(io.BytesIO(urllib.request.urlopen(req, timeout=60).read())).convert("RGB")

def cover(img, w, h):
    r = max(w / img.width, h / img.height)
    img = img.resize((round(img.width * r), round(img.height * r)), Image.LANCZOS)
    l, t = (img.width - w) // 2, (img.height - h) // 2
    return img.crop((l, t, l + w, t + h))

def grad(w, h, a0, a1, p=1.3):
    g = Image.new("L", (1, h))
    for y in range(h):
        t = y / max(1, h - 1); g.putpixel((0, y), int(a0 + (a1 - a0) * t ** p))
    return g.resize((w, h))

def brand(img, d, y=56):
    sh = Image.open(SHIELD).convert("RGBA"); sw = 64
    sh = sh.resize((sw, round(sh.height * sw / sh.width)), Image.LANCZOS)
    img.paste(sh, (M, y), sh)
    d.text((M + sw + 18, y + sh.height / 2 - 20), "ValeScan", font=HF(38), fill=IVORY)

def pill(d, x, y, text, size=28):
    f = LF(size); tw = d.textlength(text, font=f)
    d.rounded_rectangle((x, y, x + tw + 40, y + size + 26), radius=(size + 26) // 2, fill=GOLD)
    d.text((x + 20, y + 11), text, font=f, fill=NAVY)

def footer(d, cta):
    d.line((M, H - 150, W - M, H - 150), fill=(60, 76, 98), width=2)
    d.text((M, H - 118), cta, font=LF(34), fill=GOLD)
    f = BF(28); t = "valescan.app  ·  Android & iPhone"
    d.text((M, H - 70), t, font=f, fill=MUTED)

def top_shade(img):
    sh = Image.new("RGB", (W, 220), NAVY)
    img.paste(sh, (0, 0), grad(W, 220, 170, 0, 1.0))

def case(p):
    img = cover(photo(p["photo"]), W, H)
    sh = Image.new("RGB", (W, H), NAVY)
    img.paste(sh, (0, 0), grad(W, H, 10, 250, 1.6))
    top_shade(img)
    d = ImageDraw.Draw(img); brand(img, d)
    f, ls, s = fit(d, p["headline"], HF, W - 2 * M, 560, 96, 56, 1.08)
    y = H - 200 - (s * 1.08 * len(ls)) - (90 if p.get("sub") else 0)
    pill(d, M, y - 90, p["kicker"].upper())
    for ln in ls:
        d.text((M, y), ln, font=f, fill=IVORY); y += s * 1.08
    if p.get("sub"):
        sf, sl, ss = fit(d, p["sub"], BF, W - 2 * M, 80, 36, 28, 1.25)
        y += 20
        for ln in sl:
            d.text((M, y), ln, font=sf, fill=MUTED); y += ss * 1.25
    footer(d, p.get("cta", "Read the case + 2-minute check →"))
    return img

def lst(p):
    ph_h = 560
    img = Image.new("RGB", (W, H), NAVY)
    top = cover(photo(p["photo"]), W, ph_h)
    img.paste(top, (0, 0))
    sh = Image.new("RGB", (W, ph_h), NAVY)
    img.paste(sh, (0, 0), grad(W, ph_h, 30, 255, 2.2))
    top_shade(img)
    d = ImageDraw.Draw(img); brand(img, d)
    f, ls, s = fit(d, p["headline"], HF, W - 2 * M, 250, 78, 50, 1.06)
    y = ph_h - 40 - s * 1.06 * len(ls) + 60
    pill(d, M, y - 80, p["kicker"].upper(), 26)
    for ln in ls:
        d.text((M, y), ln, font=f, fill=IVORY); y += s * 1.06
    y += 34
    items = p["items"]; avail = (H - 175) - y
    per = avail / len(items)
    for i, it in enumerate(items, 1):
        cx, cy = M + 28, y + 28
        d.ellipse((cx - 28, cy - 28, cx + 28, cy + 28), fill=GOLD)
        nf = HF(32); n = str(i)
        d.text((cx - d.textlength(n, font=nf) / 2, cy - 20), n, font=nf, fill=NAVY)
        tf, tl, ts = fit(d, it, BF, W - 2 * M - 86, per - 18, 36, 26, 1.24)
        yy = y + 6
        for ln in tl:
            d.text((M + 86, yy), ln, font=tf, fill=IVORY); yy += ts * 1.24
        y += max(per, 64)
    footer(d, p.get("cta", "Full guide at valescan.app →"))
    return img

def main(spec):
    pins = json.load(open(spec))["pins"]
    out = os.path.join(os.path.dirname(spec), "out"); os.makedirs(out, exist_ok=True)
    for p in pins:
        dst = os.path.join(out, p["id"] + ".jpg")
        if os.path.exists(dst): continue
        img = case(p) if p["type"] == "case" else lst(p)
        img.save(dst, "JPEG", quality=90, optimize=True, progressive=True)
        print("wrote", dst)

if __name__ == "__main__":
    main(sys.argv[1])
