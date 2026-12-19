"""Render ValeScan real-case carousel slides.

Usage: python social/render.py social/<post-id>/slides.json [--photo-file local.jpg]

Reads slides.json, downloads the background photo (free-licence Unsplash/Pexels URL),
and writes 01.jpg, 02.jpg ... next to it. Since 19 Dec 2026 every slide carries a picture
(Steve: "make sure there's some photos ... so it's not all text"):
  hook  - the main photo, full bleed (as before)
  text  - a photo panel on top: the slide's own "photo" URL, else one from
          assets/photo-bank.json picked to match the post (car/tracker or room/camera)
  steps - a real ValeScan app screen in a phone (slide "screen": bt, bt2, wifi, wifi1,
          mag, veh, veh2; picked by topic when not given), or a "photo"
  close - a real app screen in a phone above the ValeScan sign-off
Set "picture": "none" on a slide to get the old text-only look.: 1080x1350 JPEG, safe for Instagram,
Facebook and TikTok photo mode (TikTok rejects anything over 1080 wide).
"""
import io
import json
import os
import sys
import urllib.request

from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1080, 1350
NAVY = (8, 23, 38)
NAVY_2 = (24, 40, 62)
GOLD = (241, 170, 54)
GOLD_DARK = (188, 129, 43)
IVORY = (247, 243, 234)
MUTED = (201, 194, 182)
M = 88  # side margin

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "fonts")


def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


def headline_font(size):
    return font("InterDisplay-Bold.otf", size)


def body_font(size):
    return font("Inter-Medium.otf", size)


def label_font(size):
    return font("Inter-SemiBold.otf", size)


def wrap(draw, text, fnt, width):
    lines = []
    for para in text.split("\n"):
        words, line = para.split(), ""
        for w in words:
            test = (line + " " + w).strip()
            if draw.textlength(test, font=fnt) <= width:
                line = test
            else:
                if line:
                    lines.append(line)
                line = w
        lines.append(line)
    return lines


def fit(draw, text, maker, width, max_h, start, minimum, spacing=1.18):
    size = start
    while size >= minimum:
        f = maker(size)
        lines = wrap(draw, text, f, width)
        h = len(lines) * size * spacing
        if h <= max_h:
            return f, lines, size
        size -= 2
    f = maker(minimum)
    return f, wrap(draw, text, f, width), minimum


def draw_lines(draw, xy, lines, fnt, size, fill, spacing=1.18):
    x, y = xy
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += size * spacing
    return y


def cover(img):
    img = img.convert("RGB")
    r = max(W / img.width, H / img.height)
    img = img.resize((round(img.width * r), round(img.height * r)), Image.LANCZOS)
    left, top = (img.width - W) // 2, (img.height - H) // 2
    return img.crop((left, top, left + W, top + H))


def gradient(height, top_alpha, bottom_alpha):
    g = Image.new("L", (1, height))
    for y in range(height):
        t = y / max(1, height - 1)
        g.putpixel((0, y), int(top_alpha + (bottom_alpha - top_alpha) * (t ** 1.4)))
    return g.resize((W, height))


def pill(draw, x, y, text):
    f = label_font(30)
    tw = draw.textlength(text, font=f)
    draw.rounded_rectangle((x, y, x + tw + 44, y + 58), radius=29, fill=GOLD)
    draw.text((x + 22, y + 11), text, font=f, fill=NAVY)
    return y + 58


def footer(draw, n, total, swipe=True):
    f = label_font(28)
    draw.text((M, H - 92), "VALESCAN", font=f, fill=GOLD)
    right = f"{n}/{total}" + ("   Swipe →" if swipe else "")
    draw.text((W - M - draw.textlength(right, font=f), H - 92), right, font=f, fill=MUTED)


def bg_dim(photo):
    """Same photo, blurred and dimmed, for the inner slides (keeps the set coherent)."""
    base = photo.filter(ImageFilter.GaussianBlur(18))
    overlay = Image.new("RGB", (W, H), NAVY)
    return Image.blend(base, overlay, 0.84)


ASSETS = os.path.join(HERE, "assets")
SCREENS = os.path.join(ASSETS, "screens")
_CACHE = {}


def fetch_photo(url):
    """Download a free-licence photo (cached per run) and return it as RGB."""
    if url in _CACHE:
        return _CACHE[url]
    if url.startswith("http"):
        u = url
        if "images.unsplash.com" in u and "w=" not in u:
            u += ("&" if "?" in u else "?") + "w=1600&fm=jpg&q=85"
        req = urllib.request.Request(u, headers={"User-Agent": "valescan-social-render/1.0"})
        raw = urllib.request.urlopen(req, timeout=60).read()
        img = Image.open(io.BytesIO(raw)).convert("RGB")
    else:  # local file (tests)
        img = Image.open(url).convert("RGB")
    _CACHE[url] = img
    return img


def bank_url(pid):
    return pid if pid.startswith("http") else f"https://images.unsplash.com/photo-{pid}"


def topic_of(spec):
    words = json.dumps(spec.get("slides", [])).lower()
    car = sum(words.count(k) for k in ("car", "tracker", "airtag", "gps", "vehicle", "bumper", "wheel", "driv", "tyre"))
    room = sum(words.count(k) for k in ("camera", "hotel", "airbnb", "room", "bathroom", "shower", "wi-fi", "clock",
                                         "smoke", "charger", "landlord", "rental", "router", "lens"))
    return "car" if car >= room else "room"


class Pictures:
    """Hands out a different picture to each slide of one post (deterministic per post folder)."""

    def __init__(self, spec, seed, local=None):
        import random
        self.topic = topic_of(spec)
        self.local = local
        bank = json.load(open(os.path.join(ASSETS, "photo-bank.json")))
        main = spec.get("photo", "")
        if self.topic == "car":
            pool = bank["tracker"] + bank["car"]
        else:
            pool = bank["room"]
        rnd = random.Random(seed)
        tr = list(bank["tracker"]) if self.topic == "car" else []
        rest = [p for p in pool if p not in tr]
        rnd.shuffle(tr)
        rnd.shuffle(rest)
        people = list(bank["people"])
        rnd.shuffle(people)
        # car posts: lead with an AirTag close-up, then cars; room posts: rooms, then a person on their phone
        order = (tr[:1] + rest[:3] + people[:1] + rest[3:]) if self.topic == "car" else (rest[:3] + people[:1] + rest[3:])
        self.queue = [p for p in order if p not in main]
        used_screens = set()
        self.used_screens = used_screens

    def photo(self, s):
        if self.local:
            return fetch_photo(self.local)
        url = s.get("photo") or bank_url(self.queue.pop(0))
        try:
            return fetch_photo(url)
        except Exception as e:  # never fail the whole post over one panel photo
            print("photo failed, trying next:", url, e)
            return fetch_photo(bank_url(self.queue.pop(0)))

    def screen(self, s, kind):
        name = s.get("screen")
        if not name:
            if kind == "steps":
                text = json.dumps(s).lower()
                if "magnetic" in text and "bluetooth" not in text:
                    name = "mag"
                elif self.topic == "car":
                    name = "bt"
                else:
                    name = "wifi1"
            else:  # close
                name = "veh" if self.topic == "car" else "wifi"
            if name in self.used_screens:
                name = {"bt": "veh2", "veh": "bt2", "wifi1": "wifi", "wifi": "bt", "mag": "bt"}[name]
        self.used_screens.add(name)
        return Image.open(os.path.join(SCREENS, name + ".jpg")).convert("RGB")


def fade_panel(img, ph):
    """Photo cropped to W x ph with its lower part fading into navy."""
    r = max(W / img.width, ph / img.height)
    im = img.resize((round(img.width * r), round(img.height * r)), Image.LANCZOS)
    left, top = (im.width - W) // 2, max(0, int((im.height - ph) * 0.45))
    im = im.crop((left, top, left + W, top + ph))
    g = Image.new("L", (1, ph))
    for y in range(ph):
        t = y / max(1, ph - 1)
        a = 0 if t < 0.55 else int(255 * ((t - 0.55) / 0.45) ** 1.3)
        g.putpixel((0, y), a)
    im.paste(Image.new("RGB", (W, ph), NAVY), (0, 0), g.resize((W, ph)))
    return im


def phone_panel(screen, bg, ph, phone_w=440, top=44):
    """A real app screen inside a simple phone frame, rising out of the bottom of the panel."""
    panel = bg.copy().resize((W, ph)) if bg is not None else Image.new("RGB", (W, ph), NAVY)
    if bg is not None:
        panel = Image.blend(panel.filter(ImageFilter.GaussianBlur(22)), Image.new("RGB", (W, ph), NAVY), 0.72)
    bez = 14
    sw = phone_w - 2 * bez
    scr = screen.resize((sw, round(screen.height * sw / screen.width)), Image.LANCZOS)
    body_h = ph - top + 80
    x0 = (W - phone_w) // 2
    # soft gold glow behind the phone
    glow = Image.new("L", (W, ph), 0)
    ImageDraw.Draw(glow).ellipse((x0 - 160, top + 40, x0 + phone_w + 160, ph + 260), fill=120)
    panel.paste(Image.new("RGB", (W, ph), GOLD_DARK), (0, 0), glow.filter(ImageFilter.GaussianBlur(90)))
    d = ImageDraw.Draw(panel)
    d.rounded_rectangle((x0, top, x0 + phone_w, top + body_h), radius=52, fill=(18, 20, 24), outline=(70, 74, 82), width=3)
    mask = Image.new("L", (sw, min(scr.height, body_h - bez)), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, sw - 1, mask.height + 60), radius=40, fill=255)
    panel.paste(scr.crop((0, 0, sw, mask.height)), (x0 + bez, top + bez), mask)
    # fade the bottom of the panel into navy so the text below sits cleanly
    g = Image.new("L", (1, ph))
    for y in range(ph):
        t = y / max(1, ph - 1)
        g.putpixel((0, y), 0 if t < 0.7 else int(255 * ((t - 0.7) / 0.3) ** 1.2))
    panel.paste(Image.new("RGB", (W, ph), NAVY), (0, 0), g.resize((W, ph)))
    return panel


def picture_panel(pics, photo, s, kind, ph):
    if kind in ("steps", "close") and not s.get("photo") and not s.get("_photo_first"):
        return phone_panel(pics.screen(s, kind), photo, ph)
    return fade_panel(pics.photo(s), ph)


def slide_hook(photo, s, n, total):
    img = photo.copy()
    shade = Image.new("RGB", (W, H), NAVY)
    img.paste(shade, (0, 0), gradient(H, 40, 245))
    d = ImageDraw.Draw(img)
    f, lines, size = fit(d, s["headline"], headline_font, W - 2 * M, 520, 104, 64, 1.08)
    block_h = len(lines) * size * 1.08
    y0 = H - 170 - block_h
    pill(d, M, y0 - 96, s.get("kicker", "REAL CASE").upper())
    draw_lines(d, (M, y0), lines, f, size, IVORY, 1.08)
    footer(d, n, total)
    return img


def slide_text(photo, s, n, total, pics=None):
    if pics is not None and s.get("picture") != "none":
        return slide_text_pic(photo, s, n, total, pics)
    img = bg_dim(photo)
    d = ImageDraw.Draw(img)
    y = 150
    d.text((M, y), s["label"].upper(), font=label_font(32), fill=GOLD)
    d.line((M, y + 60, M + 90, y + 60), fill=GOLD, width=5)
    f, lines, size = fit(d, s["body"], body_font, W - 2 * M, 820, 68, 40, 1.3)
    draw_lines(d, (M, y + 120), lines, f, size, IVORY, 1.32)
    if s.get("note"):
        nf, nl, ns = fit(d, s["note"], body_font, W - 2 * M, 150, 32, 26, 1.3)
        draw_lines(d, (M, H - 150 - len(nl) * ns * 1.3), nl, nf, ns, MUTED, 1.3)
    footer(d, n, total)
    return img


def slide_steps(photo, s, n, total, pics=None):
    if pics is not None and s.get("picture") != "none":
        return slide_steps_pic(photo, s, n, total, pics)
    img = bg_dim(photo)
    d = ImageDraw.Draw(img)
    y = 150
    d.text((M, y), s["label"].upper(), font=label_font(32), fill=GOLD)
    d.line((M, y + 60, M + 90, y + 60), fill=GOLD, width=5)
    y += 130
    steps = s["steps"]
    avail = (H - 260 - y) / len(steps)
    for i, step in enumerate(steps, 1):
        cx, cy = M + 36, y + 36
        d.ellipse((cx - 36, cy - 36, cx + 36, cy + 36), fill=GOLD)
        num = str(i)
        nf = headline_font(40)
        d.text((cx - d.textlength(num, font=nf) / 2, cy - 25), num, font=nf, fill=NAVY)
        f, lines, size = fit(d, step, body_font, W - 2 * M - 110, avail - 30, 46, 32, 1.28)
        draw_lines(d, (M + 110, y + 6), lines, f, size, IVORY, 1.28)
        y += max(len(lines) * size * 1.28, 80) + 44
    if s.get("note"):
        nf, nl, ns = fit(d, s["note"], body_font, W - 2 * M, 150, 32, 26, 1.3)
        draw_lines(d, (M, H - 150 - len(nl) * ns * 1.3), nl, nf, ns, MUTED, 1.3)
    footer(d, n, total)
    return img


def slide_close(photo, s, n, total, pics=None):
    if pics is not None and s.get("picture") != "none":
        return slide_close_pic(photo, s, n, total, pics)
    img = Image.new("RGB", (W, H), NAVY)
    # soft navy vignette
    glow = Image.new("RGB", (W, H), NAVY_2)
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).ellipse((-200, 150, W + 200, H - 150), fill=255)
    img.paste(glow, (0, 0), mask.filter(ImageFilter.GaussianBlur(160)))
    shield = Image.open(os.path.join(HERE, "assets", "shield.png")).convert("RGBA")
    sw = 250
    shield = shield.resize((sw, round(shield.height * sw / shield.width)), Image.LANCZOS)
    img.paste(shield, ((W - sw) // 2, 200), shield)
    d = ImageDraw.Draw(img)

    def centre(text, fnt, y, fill):
        d.text(((W - d.textlength(text, font=fnt)) / 2, y), text, font=fnt, fill=fill)

    y = 200 + shield.height + 60
    centre("ValeScan", headline_font(84), y, IVORY)
    centre("Know what's around you.", body_font(40), y + 110, GOLD)
    y += 230
    d.line(((W - 120) / 2, y, (W + 120) / 2, y), fill=GOLD_DARK, width=3)
    y += 50
    f, lines, size = fit(d, s.get("line", "The full story and a step-by-step check:"), body_font, W - 2 * M, 140, 40, 30, 1.3)
    for ln in lines:
        centre(ln, f, y, IVORY)
        y += size * 1.3
    y += 20
    link = s.get("link", "valescan.app")
    lf = label_font(44)
    tw = d.textlength(link, font=lf)
    if tw > W - 2 * M:
        lf = label_font(34)
        tw = d.textlength(link, font=lf)
    d.rounded_rectangle(((W - tw) / 2 - 36, y - 6, (W + tw) / 2 + 36, y + 76), radius=41, outline=GOLD, width=3)
    centre(link, lf, y + 8, GOLD)
    if s.get("small"):
        sf, sl, ss = fit(d, s["small"], body_font, W - 2 * M, 130, 30, 24, 1.3)
        yy = H - 120 - len(sl) * ss * 1.3
        for ln in sl:
            centre(ln, sf, yy, MUTED)
            yy += ss * 1.3
    return img


NOTE_TOP = H - 150  # notes sit just above the footer


def _note_h(d, s):
    if not s.get("note"):
        return 0, None
    nf, nl, ns = fit(d, s["note"], body_font, W - 2 * M, 150, 30, 24, 1.3)
    return len(nl) * ns * 1.3 + 30, (nf, nl, ns)


def _label(d, y, text):
    d.text((M, y), text.upper(), font=label_font(32), fill=GOLD)
    d.line((M, y + 56, M + 90, y + 56), fill=GOLD, width=5)


def slide_text_pic(photo, s, n, total, pics):
    probe = ImageDraw.Draw(Image.new("RGB", (W, H)))
    nh, note = _note_h(probe, s)
    # biggest picture that still leaves the body readable (>= 44px), else shrink the picture
    for ph in (640, 590, 540, 490, 440):
        avail = NOTE_TOP - nh - (ph + 96)
        f, lines, size = fit(probe, s["body"], body_font, W - 2 * M, avail, 60, 34, 1.3)
        if size >= 44 and len(lines) * size * 1.3 <= avail:
            break
    img = Image.new("RGB", (W, H), NAVY)
    img.paste(picture_panel(pics, photo, s, "text", ph), (0, 0))
    d = ImageDraw.Draw(img)
    _label(d, ph - 20, s["label"])
    draw_lines(d, (M, ph + 72), lines, f, size, IVORY, 1.3)
    if note:
        nf, nl, ns = note
        draw_lines(d, (M, NOTE_TOP - len(nl) * ns * 1.3), nl, nf, ns, MUTED, 1.3)
    footer(d, n, total)
    return img


def _steps_layout(d, steps, avail):
    for size in range(44, 29, -2):
        f = body_font(size)
        blocks = [wrap(d, st, f, W - 2 * M - 100) for st in steps]
        h = sum(max(len(b) * size * 1.26, 64) + 30 for b in blocks)
        if h <= avail:
            return f, size, blocks
    return f, size, blocks


def slide_steps_pic(photo, s, n, total, pics):
    probe = ImageDraw.Draw(Image.new("RGB", (W, H)))
    nh, note = _note_h(probe, s)
    for ph in (600, 550, 500, 450, 400):
        avail = NOTE_TOP - nh - (ph + 96)
        f, size, blocks = _steps_layout(probe, s["steps"], avail)
        if size >= 38:
            break
    img = Image.new("RGB", (W, H), NAVY)
    img.paste(picture_panel(pics, photo, s, "steps", ph), (0, 0))
    d = ImageDraw.Draw(img)
    _label(d, ph - 20, s["label"])
    y = ph + 80
    for i, lines in enumerate(blocks, 1):
        cx, cy = M + 30, y + 30
        d.ellipse((cx - 30, cy - 30, cx + 30, cy + 30), fill=GOLD)
        nf = headline_font(34)
        d.text((cx - d.textlength(str(i), font=nf) / 2, cy - 21), str(i), font=nf, fill=NAVY)
        draw_lines(d, (M + 96, y + 4), lines, f, size, IVORY, 1.26)
        y += max(len(lines) * size * 1.26, 64) + 30
    if note:
        nf2, nl, ns = note
        draw_lines(d, (M, NOTE_TOP - len(nl) * ns * 1.3), nl, nf2, ns, MUTED, 1.3)
    footer(d, n, total)
    return img


def slide_close_pic(photo, s, n, total, pics):
    ph = 640
    img = Image.new("RGB", (W, H), NAVY)
    img.paste(picture_panel(pics, photo, s, "close", ph), (0, 0))
    d = ImageDraw.Draw(img)

    def centre(text, fnt, y, fill):
        d.text(((W - d.textlength(text, font=fnt)) / 2, y), text, font=fnt, fill=fill)

    shield = Image.open(os.path.join(ASSETS, "shield.png")).convert("RGBA")
    sw = 76
    shield = shield.resize((sw, round(shield.height * sw / shield.width)), Image.LANCZOS)
    tf = headline_font(80)
    tw = d.textlength("ValeScan", font=tf)
    x = (W - (sw + 22 + tw)) / 2
    y = ph - 6
    img.paste(shield, (int(x), int(y + 4)), shield)
    d.text((x + sw + 22, y), "ValeScan", font=tf, fill=IVORY)
    y += 104
    centre("Know what's around you.", body_font(38), y, GOLD)
    y += 74
    d.line(((W - 120) / 2, y, (W + 120) / 2, y), fill=GOLD_DARK, width=3)
    y += 34
    f, lines, size = fit(d, s.get("line", "The full story and a step-by-step check:"), body_font, W - 2 * M, 100, 38, 30, 1.3)
    for ln in lines:
        centre(ln, f, y, IVORY)
        y += size * 1.3
    y += 16
    link = s.get("link", "valescan.app")
    lf = label_font(44)
    tw = d.textlength(link, font=lf)
    if tw > W - 2 * M:
        lf = label_font(34)
        tw = d.textlength(link, font=lf)
    d.rounded_rectangle(((W - tw) / 2 - 36, y - 6, (W + tw) / 2 + 36, y + 76), radius=41, outline=GOLD, width=3)
    centre(link, lf, y + 8, GOLD)
    y += 100
    if s.get("small"):
        sf, sl, ss = fit(d, s["small"], body_font, W - 2 * M, H - 60 - y, 30, 22, 1.3)
        yy = max(y, H - 70 - len(sl) * ss * 1.3)
        for ln in sl:
            centre(ln, sf, yy, MUTED)
            yy += ss * 1.3
    return img


RENDER = {"hook": slide_hook, "text": slide_text, "steps": slide_steps, "close": slide_close}


def main():
    spec_path = sys.argv[1]
    local = sys.argv[sys.argv.index("--photo-file") + 1] if "--photo-file" in sys.argv else None
    with open(spec_path) as fh:
        spec = json.load(fh)
    if local:
        raw = open(local, "rb").read()
    else:
        url = spec["photo"]
        sep = "&" if "?" in url else "?"
        if "images.unsplash.com" in url and "w=" not in url:
            url += sep + "w=1600&fm=jpg&q=90"
        req = urllib.request.Request(url, headers={"User-Agent": "valescan-social-render/1.0"})
        raw = urllib.request.urlopen(req, timeout=60).read()
    photo = cover(Image.open(io.BytesIO(raw)))
    out = os.path.dirname(os.path.abspath(spec_path))
    slides = spec["slides"]
    seed = os.path.basename(out)
    pics = None if spec.get("pictures") == "none" else Pictures(spec, seed, local=os.environ.get("VS_TEST_PANEL_PHOTO"))
    # only the last "steps" slide shows an app screen; earlier ones get a photo, so a post
    # never runs phone, phone, phone
    steps = [x for x in slides if x["type"] == "steps"]
    for x in steps[:-1]:
        if not x.get("screen"):
            x["_photo_first"] = True
    for i, s in enumerate(slides, 1):
        if s["type"] == "hook":
            img = RENDER["hook"](photo, s, i, len(slides))
        else:
            img = RENDER[s["type"]](photo, s, i, len(slides), pics)
        assert img.size == (W, H)
        img.convert("RGB").save(os.path.join(out, f"{i:02d}.jpg"), "JPEG", quality=88, optimize=True, progressive=False)
    print(f"rendered {len(slides)} slides into {out}")


if __name__ == "__main__":
    main()
