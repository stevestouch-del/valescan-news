import sys, os, random
sys.path.insert(0, '/home/user/valescan-news/social')
from render import *
from PIL import Image, ImageDraw, ImageFilter
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
SHIELD = Image.open('/home/user/valescan-news/social/assets/shield.png').convert('RGBA')

def base(seed):
    img = Image.new('RGB', (W, H), NAVY)
    # soft radial glow
    glow = Image.new('L', (W, H), 0); g = ImageDraw.Draw(glow)
    g.ellipse((W*0.25, -300, W*1.35, 700), fill=90)
    glow = glow.filter(ImageFilter.GaussianBlur(160))
    img.paste(Image.new('RGB', (W, H), NAVY_2), (0, 0), glow)
    d = ImageDraw.Draw(img)
    r = random.Random(seed)
    for _ in range(400):  # gold snow sparkle
        x, y, s = r.randint(0, W), r.randint(0, H-200), r.choice([2, 2, 3, 4])
        if not (y < 105 or y > 1215 or x < 62 or x > W - 62): continue
        c = GOLD if r.random() < .5 else MUTED
        d.ellipse((x-s, y-s, x+s, y+s), fill=c)
    return img

def foot(d, n, total, swipe=True):
    footer(d, n, total, swipe)

def phone(img, x, y, w):
    scr = Image.open('/mnt/project-files/app-screens/11-bluetooth-scan.jpg').convert('RGB').crop((4, 0, 510, 1100))
    h = int(scr.height * w / scr.width)
    scr = scr.resize((w, h), Image.LANCZOS)
    pad = 18
    frame = Image.new('RGBA', (w + 2*pad, h + 2*pad), (0, 0, 0, 0))
    fd = ImageDraw.Draw(frame)
    fd.rounded_rectangle((0, 0, w + 2*pad - 1, h + 2*pad - 1), radius=60, fill=(20, 20, 24, 255), outline=(90, 90, 100, 255), width=3)
    mask = Image.new('L', (w, h), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, w-1, h-1), radius=44, fill=255)
    frame.paste(scr, (pad, pad), mask)
    sh = Image.new('L', img.size, 0); ImageDraw.Draw(sh).rounded_rectangle((x+20, y+30, x+w+2*pad+20, y+h+2*pad+30), radius=60, fill=150)
    img.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(30)))
    img.paste(frame, (x, y), frame)

def s1():
    img = base(1); d = ImageDraw.Draw(img)
    phone(img, 620, 300, 360)
    pill(d, M, 120, os.environ.get('PILL','CHRISTMAS GIVEAWAY'))
    y = 230
    for ln in ['WIN', 'lifetime', 'ValeScan']:
        f = headline_font(132 if ln == 'WIN' else 104)
        d.text((M, y), ln, font=f, fill=GOLD if ln == 'WIN' else IVORY); y += 150 if ln == 'WIN' else 118
    y += 30
    f = body_font(44)
    for ln in ['5 lifetime', 'memberships', 'to give away']:
        d.text((M, y), ln, font=f, fill=IVORY); y += 58
    y += 30
    d.text((M, y), 'Worth £129.99', font=label_font(48), fill=GOLD); y += 62
    d.text((M, y), 'each', font=label_font(48), fill=GOLD)
    f = label_font(40)
    l1, l2 = os.environ.get('BOT', 'Free to enter.|Closes 21 Dec.').split('|')
    d.text((M, H - 300), l1, font=f, fill=IVORY)
    d.text((M, H - 248), l2, font=f, fill=GOLD if 'BOT' in os.environ else IVORY)
    d.text((M, H - 185), 'iPhone & Android', font=body_font(30), fill=MUTED)
    foot(d, 1, 3); return img

def s2():
    img = base(2); d = ImageDraw.Draw(img)
    y = 140
    d.text((M, y), 'HOW TO ENTER', font=label_font(34), fill=GOLD)
    d.line((M, y+62, M+90, y+62), fill=GOLD, width=5)
    y += 120
    steps = [('1', 'Comment on this post:', 'where would you check first? Hotel room, car, Airbnb or bag.'),
             ('2', "That's it.", 'Free to enter. One entry per person, however many times you comment.'),
             ('3', 'Winners drawn 22 Dec', 'at random, and messaged here before Christmas.')]
    for n, a, b in steps:
        d.ellipse((M, y, M+84, y+84), fill=GOLD)
        nf = headline_font(52); d.text((M+42 - d.textlength(n, font=nf)/2, y+8), n, font=nf, fill=NAVY)
        x = M + 120; wdt = W - x - M
        f1 = headline_font(50); d.text((x, y+8), a, font=f1, fill=IVORY)
        f2 = body_font(38); lines = wrap(d, b, f2, wdt)
        yy = draw_lines(d, (x, y + 80), lines, f2, 38, MUTED, 1.3)
        y = max(y + 140, yy + 50)
    y += 10
    d.text((M, y), 'Tagging a friend is welcome but optional.', font=body_font(32), fill=IVORY); y += 44
    d.text((M, y), "It doesn't give extra entries.", font=body_font(32), fill=IVORY)
    note = ('UK residents 18+. Closes 21 Dec 2026, 23:59 UK time. No purchase needed. '
            'Promoter: Vale Strategic Ltd. Not sponsored, endorsed or run by Instagram, Facebook, Meta or TikTok. '
            'Full terms: valescan.app/news/christmas-giveaway')
    nf = body_font(27); nl = wrap(d, note, nf, W - 2*M)
    draw_lines(d, (M, H - 150 - len(nl)*27*1.32), nl, nf, 27, MUTED, 1.32)
    foot(d, 2, 3); return img

def s3():
    img = base(3); d = ImageDraw.Draw(img)
    sh = SHIELD.copy(); sh.thumbnail((230, 230))
    img.paste(sh, ((W - sh.width)//2, 150), sh)
    def centre(t, f, y, c):
        d.text(((W - d.textlength(t, font=f))/2, y), t, font=f, fill=c)
    centre("Can't wait for the draw?", headline_font(64), 450, IVORY)
    centre('First month free', headline_font(96), 570, GOLD)
    centre('with code XMAS', headline_font(80), 690, IVORY)
    d.rounded_rectangle((M+60, 850, W-M-60, 960), radius=55, fill=GOLD)
    centre('valescan.app/r/xmas', label_font(52), 875, NAVY)
    centre('Check rooms, cars and bags for hidden', body_font(36), 1020, MUTED)
    centre('cameras and trackers. iPhone & Android.', body_font(36), 1068, MUTED)
    centre('Offer ends 24 Dec. Cancel any time.', body_font(32), 1140, MUTED)
    foot(d, 3, 3, swipe=False); return img

for i, fn in enumerate([s1, s2, s3], 1):
    fn().save(f'{OUT}/0{i}.jpg', quality=92)
