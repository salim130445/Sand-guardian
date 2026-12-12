"""Build a key-art card image for a Sand Guardian map (540x720 webp).

Composes a side-view scene (sky, sun, dune layers, landmarks, hero, boss)
from the game's own sprite atlas, instead of a top-down crop of the ground.
Usage: python3 build_mapcard.py <repo_dir> <out_png>
"""
import json, math, random, re, sys
import numpy as np
from PIL import Image, ImageFilter, ImageChops

W, H = 540, 720
REPO = sys.argv[1]
OUT = sys.argv[2]
random.seed(7)


def load_atlas():
    html = open(REPO + '/index.html', encoding='utf8').read()
    line = next(l for l in html.split('\n') if l.startswith('const ATL='))
    return json.loads(line[len('const ATL='):].rstrip().rstrip(';'))


ATL = load_atlas()
SHEET = Image.open(REPO + '/s2.webp').convert('RGBA')


def sprite(name, h=None, w=None, flip=False, dewhite=True):
    x, y, sw, sh = ATL['2']['r'][name]
    im = SHEET.crop((x, y, x + sw, y + sh))
    # fill see-through holes inside the sprite (background-removal leftovers)
    from PIL import ImageDraw
    A0 = np.asarray(im.getchannel('A'))
    solid = Image.fromarray(((A0 > 20) * 255).astype(np.uint8))
    pad = Image.new('L', (sw + 2, sh + 2), 0)
    pad.paste(solid, (1, 1))
    ImageDraw.floodfill(pad, (0, 0), 128)
    outside = np.asarray(pad)[1:-1, 1:-1] == 128
    arr0 = np.asarray(im).copy()
    arr0[..., 3][~outside] = 255
    im = Image.fromarray(arr0)
    # clean the light halo left around atlas sprites
    a = im.getchannel('A').point(lambda v: 0 if v < 48 else min(255, int((v - 48) * 255 / 160)))
    a = a.filter(ImageFilter.MinFilter(3))
    im.putalpha(a)
    # drop near-white fringe pixels that sit within 4px of transparency
    arr = np.asarray(im).astype(np.float32)
    near = (np.asarray(a.filter(ImageFilter.MinFilter(5 if dewhite else 3))) < 128) & (np.asarray(a) > 0)
    rgb = arr[..., :3]
    whiteish = (rgb.min(-1) > (170 if dewhite else 215)) & (rgb.max(-1) - rgb.min(-1) < 60)
    if dewhite:
        arr[..., 3][near & whiteish] = 0
    im = Image.fromarray(arr.astype(np.uint8))
    im.putalpha(im.getchannel('A').filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.6)))
    if h:
        im = im.resize((max(1, round(sw * h / sh)), h), Image.LANCZOS)
    elif w:
        im = im.resize((w, max(1, round(sh * w / sw))), Image.LANCZOS)
    if flip:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    return im


def grade(im, mul=(1, 1, 1), add=(0, 0, 0), haze=0.0, haze_col=(255, 214, 160)):
    a = np.asarray(im).astype(np.float32)
    rgb = a[..., :3] * np.array(mul) + np.array(add)
    rgb = rgb * (1 - haze) + np.array(haze_col) * haze
    a[..., :3] = np.clip(rgb, 0, 255)
    return Image.fromarray(a.astype(np.uint8))


def rim(im, dx=-3, dy=-2, col=(255, 222, 160), alpha=0.5):
    """Light edge on the sun-facing side."""
    A = np.asarray(im.getchannel('A')).astype(np.float32) / 255
    sh = np.roll(np.roll(A, dy, 0), dx, 1)
    edge = np.clip(A - sh, 0, 1) * alpha
    out = np.asarray(im).astype(np.float32)
    for i in range(3):
        out[..., i] = out[..., i] * (1 - edge) + col[i] * edge
    return Image.fromarray(out.astype(np.uint8))


def paste(base, im, cx, by, shadow=None):
    """Paste with centre-x / bottom-y anchoring and an optional ground shadow."""
    x, y = round(cx - im.width / 2), round(by - im.height)
    if shadow:
        sw, op = shadow
        pad = 16
        sh = Image.new('L', (int(sw * 2) + 2 * pad, int(sw * .5) + 2 * pad), 0)
        from PIL import ImageDraw
        ImageDraw.Draw(sh).ellipse((pad, pad, sh.width - 1 - pad, sh.height - 1 - pad), fill=int(255 * op))
        sh = sh.filter(ImageFilter.GaussianBlur(6))
        layer = Image.new('RGBA', sh.size, (60, 22, 8, 0))
        layer.putalpha(sh)
        base.alpha_composite(layer, (round(cx - sh.width / 2), round(by - sh.height / 2)))
    base.alpha_composite(im, (x, y))


def vgrad(c0, c1, y0, y1):
    t = np.clip((np.arange(H) - y0) / max(1, y1 - y0), 0, 1)[:, None]
    col = np.array(c0) * (1 - t) + np.array(c1) * t
    return np.repeat(col[:, None, :], W, 1)


def ridge(base_y, amp, seeds, xs):
    y = np.full_like(xs, base_y, dtype=np.float32)
    for f, a, p in seeds:
        y += amp * a * np.sin(xs * f + p)
    return y


def dune_layer(img, base_y, amp, seeds, top, bot, crest=None, crest_w=3):
    xs = np.arange(W, dtype=np.float32)
    ry = ridge(base_y, amp, seeds, xs)
    Y = np.arange(H, dtype=np.float32)[:, None]
    mask = (Y >= ry[None, :]).astype(np.float32)
    # soft anti-aliased edge
    mask = np.clip(Y - ry[None, :] + 1, 0, 1)
    t = np.clip((Y - ry[None, :]) / 220, 0, 1)
    col = np.array(top)[None, None] * (1 - t[..., None]) + np.array(bot)[None, None] * t[..., None]
    # lit faces: slope facing the sun (to the right) is brighter
    slope = np.gradient(ry)
    light = np.clip(-slope * 0.9, -0.35, 0.35)[None, :, None]
    col = col * (1 + light * 0.55)
    if crest is not None:
        c = np.clip(1 - np.abs(Y - ry[None, :] - 1.5) / crest_w, 0, 1)[..., None] * 0.8
        col = col * (1 - c) + np.array(crest)[None, None] * c
    a = np.asarray(img).astype(np.float32)
    a[..., :3] = a[..., :3] * (1 - mask[..., None]) + col * mask[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)), ry


# ---------- sky ----------
sky = vgrad((150, 66, 84), (232, 112, 78), 0, 170) * (np.arange(H) < 170)[:, None, None] + \
      vgrad((232, 112, 78), (255, 212, 140), 170, 340) * (np.arange(H) >= 170)[:, None, None]
sky = Image.fromarray(np.clip(sky, 0, 255).astype(np.uint8)).convert('RGBA')
img = sky
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
SUN = (300, 196)
d = np.hypot(xx - SUN[0], yy - SUN[1])
glow = np.clip(1 - d / 330, 0, 1) ** 2.2 * 0.85
a = np.asarray(img).astype(np.float32)
for i, c in enumerate((255, 238, 190)):
    a[..., i] = a[..., i] * (1 - glow) + c * glow
disc = np.clip((50 - d) / 2.5, 0, 1)
for i, c in enumerate((255, 248, 222)):
    a[..., i] = a[..., i] * (1 - disc) + c * disc
img = Image.fromarray(a.astype(np.uint8))

# sun rays
rays = np.zeros((H, W), np.float32)
ang = np.arctan2(yy - SUN[1], xx - SUN[0])
for k in range(9):
    th = -math.pi + k * (2 * math.pi / 9) + 0.2
    rays += np.clip(1 - np.abs(np.angle(np.exp(1j * (ang - th)))) / 0.07, 0, 1)
rays = np.asarray(Image.fromarray((np.clip(rays,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(4))).astype(np.float32)/255
rays *= np.clip(1 - d / 420, 0, 1) * 0.16 * (d > 60)
a = np.asarray(img).astype(np.float32)
a[..., :3] += rays[..., None] * np.array([255, 240, 200]) * 0.5
img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

# thin evening clouds
cl = np.zeros((H, W), np.float32)
for cy, cxc, ln, th, op in [(70, 120, 260, 9, .35), (96, 420, 300, 7, .28), (140, 60, 200, 6, .25), (128, 470, 180, 5, .3), (40, 330, 220, 6, .22)]:
    cl += op * np.exp(-((yy - cy - 0.04 * (xx - cxc)) / th) ** 2) * np.exp(-((xx - cxc) / ln) ** 4)
cl = np.clip(cl, 0, .5)
a = np.asarray(img).astype(np.float32)
a[..., :3] = a[..., :3] * (1 - cl[..., None]) + np.array([255, 196, 160]) * cl[..., None]
img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

# far haze mountains (Hajar silhouette)
img, r_far = dune_layer(img, 318, 26, [(0.011, 1.0, 0.3), (0.031, 0.45, 1.4), (0.07, 0.18, 2.2)],
                        (206, 128, 120), (214, 132, 108))
# a few birds
from PIL import ImageDraw
dr = ImageDraw.Draw(img)
for bx, by, s in [(120, 120, 9), (146, 108, 7), (165, 128, 6), (90, 140, 5)]:
    dr.line([(bx - s, by - s * .5), (bx, by), (bx + s, by - s * .5)], fill=(120, 50, 40, 200), width=2)

# dust devil far right
dd = grade(sprite('dust', h=118), haze=0.45)
dd.putalpha(dd.getchannel('A').point(lambda v: int(v * .72)))
paste(img, dd, 468, 352)

# second dune layer with the fort on its crest
img, r_mid = dune_layer(img, 365, 24, [(0.009, 1.0, 2.0), (0.024, 0.5, 0.5)],
                        (240, 166, 98), (214, 128, 70), crest=(255, 220, 160))
fx = 150
fort = rim(grade(sprite('tower', h=150), mul=(1.02, .97, .92), haze=0.12))
paste(img, fort, fx, r_mid[fx] + 22, shadow=(70, .35))
for px, h, fl in [(78, 118, False), (232, 104, True), (262, 82, False)]:
    p = rim(grade(sprite('palm', h=h, flip=fl), haze=0.14, mul=(.95, .95, .9)))
    paste(img, p, px, r_mid[px] + 14)

# Boss scorpion peeking over the near dune ridge, right side (body hidden behind it)
boss = sprite('boss', h=150, flip=True)
boss = rim(grade(boss, mul=(.78, .72, .74), haze=.28, haze_col=(236, 150, 110)), dx=-3, dy=-2, col=(255, 210, 150), alpha=.45)
boss = boss.filter(ImageFilter.GaussianBlur(.7))
xs_ = np.arange(W, dtype=np.float32)
r_near_pre = ridge(430, 30, [(0.007, 1.0, 3.6), (0.02, 0.35, 0.2)], xs_)
g = np.clip(1 - np.hypot(xx - 452, yy - (r_near_pre[452] - 20)) / 110, 0, 1) ** 2 * 0.22
ga = np.zeros((H, W, 4), np.uint8)
ga[..., 0], ga[..., 1], ga[..., 2] = 255, 80, 40
ga[..., 3] = (g * 255).astype(np.uint8)
img.alpha_composite(Image.fromarray(ga))
paste(img, boss, 452, r_near_pre[452] + 48)

# near dune hides the boss body
img, r_near = dune_layer(img, 430, 30, [(0.007, 1.0, 3.6), (0.02, 0.35, 0.2)],
                         (234, 150, 82), (196, 104, 52), crest=(255, 214, 150))

# foreground dune (covers boss legs) — hero stands here
img, r_fg = dune_layer(img, 478, 22, [(0.006, 1.0, 1.0), (0.017, 0.4, 2.6)],
                       (246, 170, 92), (150, 76, 36), crest=(255, 228, 170))

# sand ripples
a = np.asarray(img).astype(np.float32)
for ry_, y0 in [(r_near, 0), (r_fg, 0)]:
    depth = yy - ry_[None, :]
    rip = np.sin((depth * 0.55 + 6 * np.sin(xx * 0.02 + depth * 0.01)) ) 
    m = (depth > 6) & (depth < 400)
    a[..., :3] *= 1 - (m * np.clip(rip, 0, 1) * 0.06)[..., None]
img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

# foreground props
cac = rim(grade(sprite('cactus', h=92)))
paste(img, cac, 58, r_fg[58] + 30, shadow=(26, .4))
rk = rim(grade(sprite('rock', h=84), mul=(.92, .88, .86)))
paste(img, rk, 508, r_fg[508] + 40, shadow=(36, .4))
sc = rim(grade(sprite('scorp', h=74, flip=True)))
paste(img, sc, 380, r_fg[380] + 36, shadow=(40, .45))
cb = rim(grade(sprite('cobra', h=70)))
paste(img, cb, 104, r_fg[104] + 50, shadow=(34, .4))

# hero
HERO_ART = 'img/a3f39c33e3db.webp'  # guardian_sword (current player art)
hero = Image.open(REPO + '/' + HERO_ART).convert('RGBA')
hero = hero.resize((round(hero.width * 214 / hero.height), 214), Image.LANCZOS)
hero = rim(hero, dx=3, dy=-2, col=(255, 230, 180), alpha=.45)
paste(img, hero, 226, r_fg[226] + 40, shadow=(62, .55))

# ---------- atmosphere ----------
a = np.asarray(img).astype(np.float32)
# blowing sand streaks
streak = np.zeros((H, W), np.float32)
for _ in range(900):
    x0, y0 = random.uniform(0, W), random.uniform(180, H)
    L = random.uniform(2, 9)
    for s in range(int(L)):
        xi, yi = int(x0 + s), int(y0 + s * 0.12)
        if 0 <= xi < W and 0 <= yi < H:
            streak[yi, xi] += random.uniform(.25, .7)
streak = np.asarray(Image.fromarray((np.clip(streak, 0, 1) * 255).astype(np.uint8)).filter(
    ImageFilter.GaussianBlur(.6))).astype(np.float32) / 255
a[..., :3] = a[..., :3] * (1 - streak[..., None] * .55) + np.array([255, 236, 196]) * streak[..., None] * .55
# low dust haze band
band = np.exp(-((yy - 470) / 70) ** 2) * 0.18
a[..., :3] = a[..., :3] * (1 - band[..., None]) + np.array([255, 210, 150]) * band[..., None]
# vignette
v = np.hypot((xx - W / 2) / (W * .62), (yy - H * .42) / (H * .62))
vig = np.clip(v - .55, 0, 1) * .9
a[..., :3] *= (1 - vig[..., None] * .7)
# warm split tone
a[..., 0] *= 1.03
a[..., 2] *= .95
img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
img.convert('RGB').save(OUT)
print('ok', OUT)
