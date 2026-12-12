"""Key-art card images for Sand Guardian maps (540x720).

Each card is a side-view scene: sky, layered silhouettes (dunes, peaks, skyline,
trees, walls...), the map's landmark, and on some cards a player character or the
map's boss. Sprites come from the game's own art in the repo.
Usage: python3 cards.py <repo_dir> <out_dir> [map ...]
"""
import json, math, random, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 540, 720
REPO = sys.argv[1]
OUTD = sys.argv[2]
ONLY = sys.argv[3:]
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)


def _json_after(html, marker, end='};'):
    i = html.index(marker) + len(marker)
    j = html.index(end, i)
    return json.loads(html[i:j + 1])


HTML = open(REPO + '/index.html', encoding='utf8').read()
ATL2 = json.loads(next(l for l in HTML.split('\n') if l.startswith('const ATL='))[len('const ATL='):].rstrip().rstrip(';'))['2']
ATLN = _json_after(HTML, 'ATL.n=')
NBD = _json_after(HTML, 'NBD=', '}')
CBH = _json_after(HTML, 'const CBH=')
SHEETS = {}


def sheet(path):
    if path not in SHEETS:
        SHEETS[path] = Image.open(REPO + '/' + path).convert('RGBA')
    return SHEETS[path]


def fill_holes(im):
    A0 = np.asarray(im.getchannel('A'))
    solid = Image.fromarray(((A0 > 20) * 255).astype(np.uint8))
    pad = Image.new('L', (im.width + 2, im.height + 2), 0)
    pad.paste(solid, (1, 1))
    ImageDraw.floodfill(pad, (0, 0), 128)
    outside = np.asarray(pad)[1:-1, 1:-1] == 128
    arr = np.asarray(im).copy()
    arr[..., 3][~outside] = 255
    return Image.fromarray(arr)


def clean(im, dewhite=True):
    im = fill_holes(im)
    a = im.getchannel('A').point(lambda v: 0 if v < 48 else min(255, int((v - 48) * 255 / 160)))
    a = a.filter(ImageFilter.MinFilter(3))
    im.putalpha(a)
    if dewhite:
        arr = np.asarray(im).astype(np.float32)
        near = (np.asarray(a.filter(ImageFilter.MinFilter(5))) < 128) & (np.asarray(a) > 0)
        rgb = arr[..., :3]
        wh = (rgb.min(-1) > 170) & (rgb.max(-1) - rgb.min(-1) < 60)
        arr[..., 3][near & wh] = 0
        im = Image.fromarray(arr.astype(np.uint8))
    im.putalpha(im.getchannel('A').filter(ImageFilter.GaussianBlur(.6)))
    return im


def get(src):
    """src: ('a2', name) | ('n', name) | ('img', path) | ('ch', key) | ('nb', set) | ('ab', boss)"""
    kind, name = src
    if kind == 'a2':
        x, y, w, h = ATL2['r'][name]
        return clean(sheet('s2.webp').crop((x, y, x + w, y + h)))
    if kind == 'n':
        x, y, w, h = ATLN['r'][name]
        return clean(sheet('sn.webp').crop((x, y, x + w, y + h)), dewhite=False)
    if kind == 'img':
        im = sheet(name).copy()
    elif kind == 'ch':
        im = sheet(CBH[name]['u']).copy()
    elif kind == 'nb':
        s = sheet(NBD[name + '_walk'])
        fw, fh = s.width // 5, s.height // 3
        im = s.crop((0, 0, fw, fh))
    elif kind == 'ab':
        s = sheet('assets/boss/%s_move.png' % name)
        im = s.crop((0, 0, s.height, s.height))
    im = im.crop(im.getbbox())
    return im


def fit(im, h=None, w=None, flip=False):
    if h:
        im = im.resize((max(1, round(im.width * h / im.height)), h), Image.LANCZOS)
    elif w:
        im = im.resize((w, max(1, round(im.height * w / im.width))), Image.LANCZOS)
    if flip:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    return im


def grade(im, mul=(1, 1, 1), haze=0.0, haze_col=(255, 214, 160)):
    a = np.asarray(im).astype(np.float32)
    rgb = a[..., :3] * np.array(mul)
    rgb = rgb * (1 - haze) + np.array(haze_col) * haze
    a[..., :3] = np.clip(rgb, 0, 255)
    return Image.fromarray(a.astype(np.uint8))


def rim(im, dx=-3, dy=-2, col=(255, 222, 160), alpha=0.5):
    A = np.asarray(im.getchannel('A')).astype(np.float32) / 255
    sh = np.roll(np.roll(A, dy, 0), dx, 1)
    edge = np.clip(A - sh, 0, 1) * alpha
    out = np.asarray(im).astype(np.float32)
    for i in range(3):
        out[..., i] = out[..., i] * (1 - edge) + col[i] * edge
    return Image.fromarray(out.astype(np.uint8))


def lerp(c0, c1, t):
    return np.array(c0, np.float32) * (1 - t) + np.array(c1, np.float32) * t


def hexc(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


class Scene:
    def __init__(self, seed=1):
        self.a = np.zeros((H, W, 3), np.float32)
        self.r = random.Random(seed)
        self.light = (1, 0)  # sun direction for rims (x sign)

    # ---- sky ----
    def sky(self, stops):
        """stops: [(y, color), ...] top to bottom."""
        ys = [s[0] for s in stops]
        for c in range(3):
            self.a[..., c] = np.interp(YY, ys, [s[1][c] for s in stops])

    def disc(self, x, y, r, col, glow=300, gcol=None, gamt=.8):
        d = np.hypot(XX - x, YY - y)
        g = np.clip(1 - d / glow, 0, 1) ** 2.2 * gamt
        self.blend(g, gcol or col)
        self.blend(np.clip((r - d) / 2.5, 0, 1), col)
        self.light = (1 if x > W / 2 else -1, 0)
        self.sun = (x, y)

    def moon(self, x, y, r, col=(240, 244, 255)):
        self.disc(x, y, r, col, glow=r * 5, gcol=(200, 210, 255), gamt=.35)
        d2 = np.hypot(XX - x - r * .35, YY - y + r * .2)
        self.blend(np.clip((r * .9 - d2) / 2, 0, 1) * np.clip((r - np.hypot(XX - x, YY - y)) / 2, 0, 1) * .25, (120, 130, 170))

    def stars(self, n, ymax=380, col=(255, 255, 240)):
        m = np.zeros((H, W), np.float32)
        for _ in range(n):
            x, y = self.r.uniform(0, W), self.r.uniform(0, ymax)
            m[int(y), int(x)] = self.r.uniform(.4, 1)
        m = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.7))).astype(np.float32) / 255 * 3
        self.blend(np.clip(m, 0, 1) * np.clip(1 - YY / ymax, 0, 1), col)

    def clouds(self, items, col=(255, 230, 210)):
        cl = np.zeros((H, W), np.float32)
        for cy, cx, ln, th, op in items:
            cl += op * np.exp(-((YY - cy - 0.04 * (XX - cx)) / th) ** 2) * np.exp(-((XX - cx) / ln) ** 4)
        self.blend(np.clip(cl, 0, .6), col)

    def puffs(self, items, col, shade=None):
        """Fluffy cumulus: items=[(cx, cy, size)]."""
        m = Image.new('L', (W * 2, H * 2), 0)
        d = ImageDraw.Draw(m)
        for cx, cy, s in items:
            for k in range(9):
                ox = self.r.uniform(-1.4, 1.4) * s
                oy = self.r.uniform(-.5, .2) * s
                rr = self.r.uniform(.45, .8) * s
                d.ellipse([2 * (cx + ox - rr), 2 * (cy + oy - rr), 2 * (cx + ox + rr), 2 * (cy + oy + rr)], fill=255)
            d.rectangle([2 * (cx - 1.6 * s), 2 * (cy), 2 * (cx + 1.6 * s), 2 * (cy + .25 * s)], fill=255)
        m = np.asarray(m.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.2))).astype(np.float32) / 255
        under = np.roll(m, -10, 0)
        self.blend(m, col)
        if shade:
            self.blend(np.clip(m - under, 0, 1) * 0 + m * np.clip((YY % 1) * 0, 0, 1), shade)

    def rays(self, n=9, amt=.14, col=(255, 240, 200)):
        x, y = self.sun
        d = np.hypot(XX - x, YY - y)
        ang = np.arctan2(YY - y, XX - x)
        r = np.zeros((H, W), np.float32)
        for k in range(n):
            th = -math.pi + k * 2 * math.pi / n + .2
            r += np.clip(1 - np.abs(np.angle(np.exp(1j * (ang - th)))) / .07, 0, 1)
        r = np.asarray(Image.fromarray((np.clip(r, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(4))).astype(np.float32) / 255
        self.add(r * np.clip(1 - d / 420, 0, 1) * amt * (d > 60), col)

    # ---- helpers ----
    def blend(self, m, col):
        m = m[..., None] if m.ndim == 2 else m
        self.a = self.a * (1 - m) + np.array(col, np.float32) * m

    def add(self, m, col):
        self.a += m[..., None] * np.array(col, np.float32) * .5

    def fill(self, mask, top, bot, y0=None, y1=None, crest=None, ridge=None, shade=0.0):
        y0 = YY.min() if y0 is None else y0
        y1 = H if y1 is None else y1
        t = np.clip((YY - y0) / max(1, y1 - y0), 0, 1)[..., None]
        col = lerp(top, bot, t)
        if shade:
            col = col * (1 + shade * (XX[..., None] / W - .5) * self.light[0])
        self.a = self.a * (1 - mask[..., None]) + col * mask[..., None]
        if crest is not None and ridge is not None:
            c = np.clip(1 - np.abs(YY - ridge[None, :] - 1.5) / 3, 0, 1) * .75 * mask
            self.blend(c, crest)

    # ---- shapes (all masks are float HxW in 0..1, drawn 2x for anti-aliasing) ----
    @staticmethod
    def poly_mask(polys):
        m = Image.new('L', (W * 2, H * 2), 0)
        d = ImageDraw.Draw(m)
        for p in polys:
            if p[0] == 'ellipse':
                d.ellipse([v * 2 for v in p[1]], fill=255)
            elif p[0] == 'rect':
                d.rectangle([v * 2 for v in p[1]], fill=255)
            else:
                d.polygon([(x * 2, y * 2) for x, y in p], fill=255)
        return np.asarray(m.resize((W, H), Image.LANCZOS)).astype(np.float32) / 255

    @staticmethod
    def ridge(base, amp, seeds):
        xs = np.arange(W, dtype=np.float32)
        y = np.full(W, base, np.float32)
        for f, a, p in seeds:
            y += amp * a * np.sin(xs * f + p)
        return y

    @staticmethod
    def below(ry):
        return np.clip(YY - ry[None, :] + 1, 0, 1)

    def dunes(self, base, amp, seeds, top, bot, crest=None, depth=220, slope_light=.55):
        ry = self.ridge(base, amp, seeds)
        m = self.below(ry)
        t = np.clip((YY - ry[None, :]) / depth, 0, 1)[..., None]
        col = lerp(top, bot, t)
        sl = np.gradient(ry)
        col = col * (1 + np.clip(-sl * self.light[0] * .9, -.35, .35)[None, :, None] * slope_light)
        self.a = self.a * (1 - m[..., None]) + col * m[..., None]
        if crest:
            c = np.clip(1 - np.abs(YY - ry[None, :] - 1.5) / 3, 0, 1) * .75
            self.blend(c, crest)
        return ry

    def peaks(self, base, height, n, top, bot, snow=None, seed=0, jag=.35, y_lo=None):
        rr = random.Random(seed)
        pts = [(-10, H)]
        xs = np.linspace(-20, W + 20, n * 2 + 1)
        for i, x in enumerate(xs):
            if i % 2:
                y = base - height * rr.uniform(.55, 1.0)
            else:
                y = base - height * rr.uniform(0, jag)
            pts.append((x + rr.uniform(-12, 12), y))
        pts.append((W + 10, H))
        m = self.poly_mask([pts])
        ytop = min(p[1] for p in pts)
        self.fill(m, top, bot, ytop, base + 60, shade=.25)
        # ridge-line lighting per facet
        if snow:
            sm = m * np.clip(1 - (YY - ytop) / (height * .32), 0, 1)
            self.blend(sm * .85, snow)
        return pts

    def skyline(self, base, items, col_top, col_bot, windows=None, wseed=0, roof=None):
        """items: [(x0, w, h, kind)] kind: 'box','dome','spire','chimney','tower','minaret'."""
        polys = []
        for x0, w, h, k in items:
            y = base - h
            polys.append(('rect', (x0, y, x0 + w, base + 400)))
            if k == 'dome':
                polys.append(('ellipse', (x0 + w * .15, y - w * .35, x0 + w * .85, y + w * .35)))
            elif k == 'spire':
                polys.append([(x0 + w * .3, y), (x0 + w * .5, y - h * .45), (x0 + w * .7, y)])
            elif k == 'chimney':
                polys.append(('rect', (x0 + w * .65, y - h * .7, x0 + w * .85, y)))
            elif k == 'cren':
                for i in range(int(w // 12)):
                    polys.append(('rect', (x0 + i * 12, y - 9, x0 + i * 12 + 7, y)))
            elif k == 'minaret':
                polys.append(('rect', (x0 + w * .3, y - h * .6, x0 + w * .7, y)))
                polys.append([(x0 + w * .25, y - h * .6), (x0 + w * .5, y - h * .8), (x0 + w * .75, y - h * .6)])
            elif k == 'saw':
                for i in range(int(w // 22)):
                    polys.append([(x0 + i * 22, y), (x0 + i * 22 + 22, y - 14), (x0 + i * 22 + 22, y)])
        m = self.poly_mask(polys)
        ytop = base - max(i[2] for i in items) * 1.5
        self.fill(m, col_top, col_bot, ytop, base + 40, shade=.15)
        if windows:
            rr = random.Random(wseed)
            wm = Image.new('L', (W, H), 0)
            d = ImageDraw.Draw(wm)
            for x0, w, h, k in items:
                if k in ('chimney',):
                    continue
                for yy in range(int(base - h + 10), int(base) - 6, 13):
                    for xx in range(int(x0 + 6), int(x0 + w - 8), 11):
                        if rr.random() < windows[1]:
                            d.rectangle([xx, yy, xx + 4, yy + 6], fill=int(255 * rr.uniform(.5, 1)))
            wmf = np.asarray(wm).astype(np.float32) / 255 * m
            glow = np.asarray(wm.filter(ImageFilter.GaussianBlur(4))).astype(np.float32) / 255
            self.add(glow * .6, windows[0])
            self.blend(wmf, windows[0])
        return m

    def trees(self, ry_or_base, xs, h, col, kind='pine', seed=0, col2=None):
        rr = random.Random(seed)
        polys = []
        for x in xs:
            b = ry_or_base[int(min(W - 1, max(0, x)))] if hasattr(ry_or_base, '__len__') else ry_or_base
            hh = h * rr.uniform(.7, 1.15)
            if kind == 'pine':
                for k in range(3):
                    w = hh * (.42 - k * .1)
                    yb = b - hh * (.15 + k * .25)
                    polys.append([(x - w, yb), (x, yb - hh * .45), (x + w, yb)])
                polys.append(('rect', (x - hh * .04, b - hh * .2, x + hh * .04, b + 4)))
            elif kind == 'round':
                polys.append(('rect', (x - hh * .05, b - hh * .5, x + hh * .05, b + 4)))
                for k in range(4):
                    r = hh * rr.uniform(.22, .3)
                    polys.append(('ellipse', (x - r + rr.uniform(-.2, .2) * hh, b - hh * .62 - r + rr.uniform(-.15, .1) * hh,
                                              x + r + rr.uniform(-.2, .2) * hh, b - hh * .62 + r + rr.uniform(-.15, .1) * hh)))
            elif kind == 'acacia':
                polys.append([(x - 3, b), (x - 1, b - hh * .6), (x + 1, b - hh * .6), (x + 3, b)])
                polys.append([(x, b - hh * .45), (x - hh * .25, b - hh * .78), (x - hh * .22, b - hh * .8), (x + 1, b - hh * .5)])
                polys.append(('ellipse', (x - hh * .55, b - hh * .95, x + hh * .55, b - hh * .7)))
        m = self.poly_mask(polys)
        if col2:
            self.fill(m, col, col2, (min(ry_or_base) if hasattr(ry_or_base, '__len__') else ry_or_base) - h, (max(ry_or_base) if hasattr(ry_or_base, '__len__') else ry_or_base))
        else:
            self.blend(m, col)
        return m

    def water(self, y0, y1, top, bot, shimmer=(255, 255, 255), amt=.5, refl=None):
        m = np.clip(YY - y0, 0, 1) * (YY < y1)
        self.fill(m, top, bot, y0, y1)
        lines = np.zeros((H, W), np.float32)
        for _ in range(260):
            y = self.r.uniform(y0 + 3, y1)
            x = self.r.uniform(-40, W)
            L = self.r.uniform(8, 40) * (1 + (y - y0) / 120)
            lines[int(y), int(max(0, x)):int(min(W, x + L))] = self.r.uniform(.3, 1)
        lines = np.asarray(Image.fromarray((np.clip(lines, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.5))).astype(np.float32) / 255
        self.blend(lines * amt * m, shimmer)
        if refl:
            x, w, col = refl
            r = np.exp(-((XX - x) / w) ** 2) * m * np.clip(1 - (YY - y0) / (y1 - y0), 0, 1)
            self.blend(r * lines * 1.6 + r * .25, col)
        return m

    def glow(self, x, y, r, col, amt=.5):
        d = np.hypot(XX - x, YY - y)
        self.add(np.clip(1 - d / r, 0, 1) ** 2 * amt * 2, col)

    def fog(self, y, h, col, amt):
        self.blend(np.exp(-((YY - y) / h) ** 2) * amt, col)

    def haze_all(self, col, amt):
        self.blend(np.full((H, W), amt, np.float32), col)

    # ---- sprites ----
    def sprite(self, src, cx, by, h=None, w=None, flip=False, mul=(1, 1, 1), haze=0.0, haze_col=None,
               rimc=None, shadow=None, blur=0, alpha=1.0, under=None, sil=None):
        im = fit(get(src), h=h, w=w, flip=flip)
        im = grade(im, mul, haze, haze_col or (255, 214, 160))
        if sil:  # tint towards a silhouette colour
            im = grade(im, (1 - sil[1],) * 3, sil[1], sil[0])
        if rimc:
            im = rim(im, dx=-3 * self.light[0], dy=-2, col=rimc, alpha=.5)
        if blur:
            im = im.filter(ImageFilter.GaussianBlur(blur))
        x, y = round(cx - im.width / 2), round(by - im.height)
        if shadow:
            sw, op = shadow
            pad = 16
            sh = Image.new('L', (int(sw * 2) + 2 * pad, int(sw * .5) + 2 * pad), 0)
            ImageDraw.Draw(sh).ellipse((pad, pad, sh.width - 1 - pad, sh.height - 1 - pad), fill=int(255 * op))
            sh = np.asarray(sh.filter(ImageFilter.GaussianBlur(6))).astype(np.float32) / 255
            self.paste_mask(sh, round(cx - sh.shape[1] / 2), round(by - sh.shape[0] / 2), (50, 22, 10))
        arr = np.asarray(im).astype(np.float32)
        A = arr[..., 3] / 255 * alpha
        self.paste_rgba(arr[..., :3], A, x, y, under)

    def paste_mask(self, m, x, y, col):
        self.paste_rgba(np.broadcast_to(np.array(col, np.float32), m.shape + (3,)), m, x, y)

    def paste_rgba(self, rgb, A, x, y, under=None):
        h, w = A.shape
        x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
        if x0 >= x1 or y0 >= y1:
            return
        A = A[y0 - y:y1 - y, x0 - x:x1 - x]
        if under is not None:  # hide below a ridge line (sprite sits behind terrain)
            A = A * (YY[y0:y1, x0:x1] < under[None, x0:x1]).astype(np.float32)
        rgb = rgb[y0 - y:y1 - y, x0 - x:x1 - x]
        reg = self.a[y0:y1, x0:x1]
        self.a[y0:y1, x0:x1] = reg * (1 - A[..., None]) + rgb * A[..., None]

    # ---- finishing ----
    def particles(self, kind, n=600, col=(255, 236, 196), amt=.5, ymin=180):
        m = np.zeros((H, W), np.float32)
        for _ in range(n):
            x0, y0 = self.r.uniform(0, W), self.r.uniform(ymin, H)
            if kind == 'sand':
                for s in range(int(self.r.uniform(2, 9))):
                    xi, yi = int(x0 + s), int(y0 + s * .12)
                    if 0 <= xi < W and 0 <= yi < H:
                        m[yi, xi] += self.r.uniform(.25, .7)
            elif kind == 'dots':
                if 0 <= int(y0) < H:
                    m[int(y0), int(x0)] = self.r.uniform(.5, 1)
            elif kind == 'rain':
                for s in range(int(self.r.uniform(6, 14))):
                    xi, yi = int(x0 - s * .3), int(y0 + s)
                    if 0 <= xi < W and 0 <= yi < H:
                        m[yi, xi] += .35
        blur = 1.4 if kind == 'dots' else .6
        m = np.asarray(Image.fromarray((np.clip(m, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(blur))).astype(np.float32) / 255
        if kind == 'dots':
            m = np.clip(m * 4, 0, 1)
        self.blend(m * amt, col)

    def finish(self, vig=.7, warm=(1.03, 1, .95), path=None):
        v = np.hypot((XX - W / 2) / (W * .62), (YY - H * .42) / (H * .62))
        self.a *= 1 - (np.clip(v - .55, 0, 1) * .9 * vig)[..., None]
        self.a *= np.array(warm, np.float32)
        im = Image.fromarray(np.clip(self.a, 0, 255).astype(np.uint8))
        im.save(path)
        return im


# =====================================================================
# Map scenes. Text sits on the bottom ~44% (dark gradient), so the subject
# lives in the top 60%.
# =====================================================================
S = {}


def card(fn):
    S[fn.__name__] = fn
    return fn


@card
def shadow():  # درب الظل: hot noon desert with big cloud shadows
    s = Scene(2)
    s.sky([(0, (64, 132, 206)), (200, (128, 186, 232)), (340, (236, 222, 190))])
    s.disc(430, 92, 40, (255, 252, 236), glow=260, gamt=.7)
    s.puffs([(140, 150, 46), (360, 120, 34), (520, 180, 40)], (255, 255, 255))
    s.dunes(338, 18, [(0.012, 1, .4), (0.03, .4, 1.1)], (238, 196, 140), (226, 172, 112))
    ry = s.dunes(392, 26, [(0.008, 1, 2.0), (0.022, .5, .3)], (250, 196, 120), (222, 150, 80), crest=(255, 232, 180))
    s.sprite(('a2', 'palm'), 92, ry[92] + 24, 170, rimc=(255, 240, 200))
    s.sprite(('a2', 'palm'), 150, ry[150] + 24, 130, flip=True, rimc=(255, 240, 200))
    s.sprite(('a2', 'tent'), 410, ry[410] + 20, 100, rimc=(255, 240, 200), shadow=(40, .3))
    ry2 = s.dunes(470, 24, [(0.006, 1, .7), (0.019, .45, 2.2)], (248, 186, 104), (170, 96, 44), crest=(255, 236, 190))
    # moving cloud shadows on the sand
    cs = np.zeros((H, W), np.float32)
    for cx, cy, rx, ry_ in [(150, 450, 130, 26), (420, 520, 160, 30), (300, 380, 90, 16)]:
        cs += np.clip(1 - ((XX - cx) / rx) ** 2 - ((YY - cy) / ry_) ** 2, 0, 1) ** .6
    s.blend(np.clip(cs, 0, 1) * .32 * (YY > 330), (110, 80, 120))
    s.sprite(('a2', 'cactus'), 470, ry2[470] + 34, 92, rimc=(255, 240, 200), shadow=(24, .4))
    s.sprite(('a2', 'lizard'), 150, ry2[150] + 44, 54, shadow=(28, .4))
    s.particles('sand', 700)
    return s


@card
def wadi():  # وادي بني خالد: canyon walls, turquoise pools, palms + the falaj keeper
    s = Scene(3)
    s.sky([(0, (78, 150, 214)), (260, (168, 214, 236)), (330, (230, 236, 220))])
    s.disc(120, 110, 34, (255, 250, 230), glow=220, gamt=.6)
    s.light = (-1, 0)
    s.peaks(300, 160, 5, (186, 136, 96), (120, 82, 56), seed=4, jag=.5)
    # canyon walls left and right
    L = s.poly_mask([[(0, 120), (70, 140), (120, 230), (150, 330), (170, 720), (0, 720)]])
    s.fill(L, (176, 120, 80), (96, 62, 40), 120, 600, shade=.2)
    R = s.poly_mask([[(540, 90), (470, 130), (430, 220), (400, 330), (390, 720), (540, 720)]])
    s.fill(R, (150, 100, 66), (80, 50, 32), 90, 600)
    for y in range(150, 520, 22):  # rock strata
        s.blend(s.poly_mask([[(0, y), (150, y + 14), (150, y + 16), (0, y + 3)]]) * .25 * L, (90, 56, 36))
        s.blend(s.poly_mask([[(540, y - 10), (400, y + 6), (400, y + 8), (540, y - 7)]]) * .25 * R, (70, 44, 30))
    s.water(352, 430, (70, 196, 210), (36, 140, 170), amt=.45, refl=(300, 60, (255, 255, 240)))
    ry = s.ridge(430, 10, [(0.02, 1, .3)])
    s.fill(s.below(ry), (196, 170, 118), (120, 96, 60), 420, 720, crest=(240, 220, 170), ridge=ry)
    for x, h, f in [(190, 150, False), (238, 120, True), (338, 104, False), (372, 136, True)]:
        s.sprite(('a2', 'palm'), x, 362, h, flip=f, rimc=(255, 240, 210), haze=.08)
    s.sprite(('a2', 'rock'), 150, 470, 70, mul=(.9, .85, .8))
    s.sprite(('ch', 'falaj_spear'), 330, ry[330] + 66, 200, flip=True, shadow=(60, .45), rimc=(255, 246, 220))
    return s


@card
def coast():  # ساحل صور: sea at morning, beach, palms + the pearl diver
    s = Scene(4)
    s.sky([(0, (90, 168, 226)), (240, (178, 222, 244)), (318, (250, 236, 210))])
    s.disc(390, 236, 44, (255, 246, 214), glow=260, gamt=.75)
    s.puffs([(110, 150, 30), (300, 110, 22)], (255, 255, 255))
    s.water(318, 410, (64, 170, 214), (24, 120, 180), amt=.55, refl=(390, 70, (255, 246, 214)))
    # distant dhow silhouette
    s.blend(s.poly_mask([[(196, 318), (250, 318), (240, 326), (204, 326)], [(222, 318), (222, 282), (246, 312)], [(220, 318), (220, 290), (204, 312)]]), (40, 70, 100))
    ry = s.ridge(404, 14, [(0.01, 1, 1.2), (0.03, .3, .2)])
    s.blend(np.clip(1 - np.abs(YY - ry[None, :] + 4) / 5, 0, 1) * .9, (255, 255, 255))  # surf line
    s.fill(s.below(ry), (250, 236, 200), (200, 170, 120), 400, 720)
    s.sprite(('a2', 'palm'), 60, ry[60] + 34, 220, rimc=(255, 246, 220))
    s.sprite(('a2', 'palm'), 110, ry[110] + 36, 160, flip=True, rimc=(255, 246, 220))
    s.sprite(('a2', 'crab'), 440, ry[440] + 70, 56, shadow=(30, .35))
    s.sprite(('a2', 'shell'), 380, ry[380] + 76, 30)
    s.sprite(('ch', 'diver_spear'), 280, ry[280] + 96, 236, shadow=(70, .4), rimc=(255, 250, 230))
    return s


@card
def mount():  # جبال الحجر: jagged peaks, a watchtower on a ridge, falcon knight above
    s = Scene(5)
    s.sky([(0, (70, 92, 150)), (220, (230, 150, 120)), (330, (255, 206, 150))])
    s.disc(150, 250, 40, (255, 236, 190), glow=280, gamt=.7)
    s.light = (-1, 0)
    s.peaks(320, 190, 4, (150, 118, 132), (120, 96, 110), seed=9, jag=.5)
    s.peaks(372, 170, 5, (136, 104, 84), (96, 72, 58), seed=3, jag=.4)
    s.fog(360, 30, (255, 210, 170), .35)
    pts = s.peaks(450, 150, 3, (120, 92, 70), (70, 52, 40), seed=12, jag=.3)
    # boss: falcon knight flying behind the last ridge, half hidden
    rid = np.array([np.interp(x, [p[0] for p in pts], [p[1] for p in pts]) for x in range(W)], np.float32)
    s.sprite(('nb', 'falcon'), 400, rid[400] + 70, 170, flip=True, under=rid, haze=.18, haze_col=(230, 150, 120), mul=(.85, .8, .85))
    s.sprite(('a2', 'tower'), 150, rid[150] + 30, 120, rimc=(255, 220, 170), under=None)
    s.particles('dots', 60, col=(255, 230, 190), amt=.5)
    return s


@card
def empty():  # الربع الخالي: endless red dunes and harsh sun, a sandstorm far away
    s = Scene(6)
    s.sky([(0, (196, 96, 52)), (200, (244, 164, 92)), (330, (255, 214, 150))])
    s.disc(270, 170, 64, (255, 250, 226), glow=360, gamt=.85)
    s.rays(11, .1)
    s.dunes(330, 20, [(0.01, 1, .8), (0.028, .4, .2)], (232, 140, 84), (220, 120, 70), slope_light=.3)
    s.dunes(372, 34, [(0.006, 1, 2.6), (0.017, .5, 1.0)], (236, 130, 66), (196, 92, 44), crest=(255, 200, 140))
    s.sprite(('a2', 'dust'), 430, 360, 150, haze=.4, haze_col=(240, 160, 100), alpha=.75)
    s.dunes(440, 40, [(0.005, 1, .4), (0.014, .4, 2.0)], (226, 112, 52), (150, 60, 26), crest=(255, 190, 120))
    ry = s.dunes(520, 30, [(0.007, 1, 1.9)], (214, 100, 44), (120, 44, 18), crest=(255, 180, 110))
    s.sprite(('a2', 'rock'), 90, ry[90] + 30, 60, mul=(.9, .75, .7))
    s.sprite(('a2', 'scorp'), 420, ry[420] + 40, 56, shadow=(30, .4))
    s.particles('sand', 1200, col=(255, 220, 180), amt=.6)
    s.fog(380, 60, (255, 190, 130), .22)
    return s


@card
def nizwa():  # قلعة نزوى: the round fort, palms, warm late light
    s = Scene(7)
    s.sky([(0, (110, 90, 150)), (180, (236, 150, 110)), (330, (255, 210, 150))])
    s.disc(420, 200, 46, (255, 240, 200), glow=300, gamt=.75)
    s.peaks(330, 120, 5, (170, 120, 120), (150, 104, 100), seed=2, jag=.5)
    s.fog(330, 26, (255, 200, 160), .4)
    ry = s.dunes(396, 8, [(0.01, 1, 1.0)], (226, 186, 128), (170, 128, 80))
    s.sprite(('img', 'img/6d2177110421.webp'), 280, ry[280] + 24, 250, rimc=(255, 230, 180))
    for x, h, f in [(70, 170, False), (120, 130, True), (480, 160, True), (520, 120, False)]:
        s.sprite(('a2', 'palm'), x, ry[x] + 40, h, flip=f, rimc=(255, 236, 190))
    s.particles('dots', 50, col=(255, 230, 180), amt=.4)
    return s


@card
def city():  # شارع المدينة: night street, lit towers + the guardian under a street lamp
    s = Scene(8)
    s.sky([(0, (18, 20, 52)), (240, (60, 50, 104)), (360, (190, 110, 120))])
    s.stars(140, 260)
    s.moon(430, 96, 24)
    s.skyline(380, [(0, 70, 200, 'box'), (64, 54, 260, 'spire'), (120, 80, 170, 'box'), (196, 60, 230, 'box'),
                    (252, 90, 150, 'dome'), (340, 64, 280, 'spire'), (400, 80, 190, 'box'), (476, 70, 240, 'box')],
              (60, 58, 100), (40, 36, 70), windows=((255, 214, 130), .35), wseed=3)
    s.fog(380, 30, (220, 130, 140), .3)
    s.skyline(450, [(-10, 120, 120, 'box'), (430, 130, 140, 'box')], (40, 34, 60), (26, 22, 40), windows=((255, 200, 110), .5), wseed=8)
    road = s.poly_mask([[(0, 450), (540, 450), (540, 720), (0, 720)]])
    s.fill(road, (60, 56, 76), (30, 28, 40), 450, 720)
    for k in range(6):
        y0 = 460 + k * k * 9
        s.blend(s.poly_mask([[(268 - k, y0), (272 + k, y0), (273 + k * 1.4, y0 + 10 + k * 4), (267 - k * 1.4, y0 + 10 + k * 4)]]) * .8, (240, 210, 120))
    s.sprite(('n', 'rc_lamp'), 120, 470, 200, mul=(.6, .6, .7))
    s.glow(110, 286, 160, (255, 210, 130), .6)
    s.sprite(('ch', 'guardian_rifle'), 330, 520, 220, shadow=(64, .5), rimc=(255, 214, 150))
    return s


@card
def oldq():  # الحي القديم: old mud houses, lanterns at dusk + the incense traveller
    s = Scene(9)
    s.sky([(0, (40, 44, 96)), (200, (180, 104, 110)), (340, (250, 176, 120))])
    s.disc(300, 300, 36, (255, 220, 170), glow=240, gamt=.6)
    s.skyline(380, [(0, 90, 110, 'cren'), (80, 70, 150, 'minaret'), (150, 100, 90, 'cren'), (300, 80, 120, 'dome'), (380, 90, 100, 'cren'), (460, 90, 140, 'cren')],
              (150, 96, 80), (110, 68, 56), windows=((255, 200, 120), .12), wseed=4)
    s.skyline(470, [(-20, 160, 190, 'cren'), (400, 160, 210, 'cren')], (196, 140, 96), (120, 80, 50), windows=((255, 210, 130), .1), wseed=6)
    ground = s.poly_mask([[(0, 470), (540, 470), (540, 720), (0, 720)]])
    s.fill(ground, (210, 168, 118), (120, 86, 56), 470, 720)
    for x, y in [(130, 330), (420, 320), (270, 420)]:
        s.glow(x, y, 70, (255, 190, 90), .6)
        s.blend(s.poly_mask([('ellipse', (x - 6, y - 9, x + 6, y + 9))]), (255, 226, 150))
    s.sprite(('ch', 'incense_censer'), 280, 560, 230, shadow=(64, .45), rimc=(255, 210, 150))
    return s


@card
def factory():  # المصنع المهجور: rusty factory, chimneys and smoke, orange haze
    s = Scene(10)
    s.sky([(0, (70, 56, 70)), (220, (190, 110, 80)), (340, (236, 160, 100))])
    s.disc(130, 230, 50, (255, 220, 170), glow=280, gamt=.6)
    s.light = (-1, 0)
    s.skyline(400, [(20, 80, 120, 'saw'), (110, 50, 260, 'chimney'), (170, 140, 150, 'saw'), (320, 60, 300, 'chimney'), (390, 150, 170, 'box')],
              (96, 74, 70), (60, 46, 44))
    for cx in [140, 360]:  # smoke plumes
        for k in range(10):
            s.blend(s.poly_mask([('ellipse', (cx + k * 12 - 16 - k * 2, 100 - k * 14 - 16 - k * 2, cx + k * 12 + 16 + k * 2, 100 - k * 14 + 16 + k * 2))]) * (.35 - k * .025), (110, 96, 100))
    s.fog(400, 40, (230, 150, 100), .3)
    ry = s.dunes(470, 6, [(0.01, 1, 1)], (130, 110, 100), (70, 60, 56))
    s.blend(s.poly_mask([('rect', (60, 380, 66, 470)), ('rect', (60, 380, 220, 386)), ('rect', (200, 380, 206, 470))]), (54, 40, 38))  # broken gantry
    s.particles('dots', 160, col=(255, 170, 90), amt=.5, ymin=200)
    return s


@card
def forest():  # غابة الجبل الأخضر: misty green mountain forest
    s = Scene(11)
    s.sky([(0, (120, 180, 210)), (260, (210, 236, 226)), (330, (236, 244, 226))])
    s.disc(400, 150, 34, (255, 252, 236), glow=240, gamt=.6)
    s.peaks(310, 150, 4, (120, 168, 150), (100, 150, 130), seed=21)
    s.fog(310, 30, (230, 244, 236), .6)
    s.trees(s.ridge(350, 10, [(0.02, 1, 0)]), range(-10, 560, 22), 70, (70, 130, 96), 'pine', 1)
    s.fog(350, 30, (220, 240, 230), .5)
    ry = s.ridge(410, 16, [(0.012, 1, 2)])
    s.fill(s.below(ry), (60, 120, 70), (30, 70, 40), 400, 720)
    s.trees(ry, range(-10, 560, 30), 120, (36, 96, 56), 'pine', 2)
    s.fog(420, 26, (210, 236, 220), .3)
    ry2 = s.ridge(500, 20, [(0.01, 1, 0.5)])
    s.fill(s.below(ry2), (80, 140, 60), (30, 70, 30), 480, 720)
    s.trees(ry2, [30, 90, 470, 520], 220, (24, 70, 40), 'round', 3)
    s.rays(7, .1)
    s.particles('dots', 40, col=(240, 255, 200), amt=.6, ymin=300)
    return s


@card
def lake():  # بحيرة الوادي: still lake at dusk, pines and a small boat
    s = Scene(12)
    s.sky([(0, (40, 70, 130)), (220, (150, 150, 190)), (330, (250, 200, 170))])
    s.disc(270, 300, 40, (255, 230, 200), glow=260, gamt=.6)
    s.peaks(330, 110, 4, (100, 110, 140), (90, 100, 130), seed=15)
    s.trees(np.full(W, 336.0), list(range(-10, 150, 18)) + list(range(400, 560, 18)), 60, (50, 70, 80), 'pine', 4)
    lake_top = 338
    s.water(lake_top, 470, (110, 120, 170), (40, 70, 110), amt=.5, refl=(280, 80, (255, 220, 190)))
    s.blend(s.poly_mask([[(300, 380), (360, 380), (350, 390), (310, 390)], [(330, 380), (330, 340), (352, 376)]]), (40, 40, 60))  # small boat
    ry = s.ridge(470, 12, [(0.01, 1, 1)])
    s.fill(s.below(ry), (90, 130, 70), (40, 64, 34), 460, 720)
    s.sprite(('n', 'rp_treeG'), 60, ry[60] + 30, 190, mul=(.7, .75, .8))
    s.sprite(('n', 'rp_treeT'), 480, ry[480] + 30, 170, mul=(.7, .75, .8))
    return s


@card
def farm():  # مزارع الباطنة: green fields, palms, a falaj channel
    s = Scene(13)
    s.sky([(0, (96, 170, 226)), (250, (190, 226, 240)), (330, (240, 240, 214))])
    s.disc(110, 120, 36, (255, 252, 236), glow=240, gamt=.6)
    s.light = (-1, 0)
    s.puffs([(380, 140, 34), (200, 200, 24)], (255, 255, 255))
    s.peaks(330, 90, 5, (150, 160, 170), (130, 140, 150), seed=31)
    ry = s.ridge(352, 4, [(0.01, 1, 0)])
    s.fill(s.below(ry), (150, 196, 90), (120, 170, 70), 350, 420)
    for i in range(14):  # field rows converging
        x0 = -400 + i * 95
        s.blend(s.poly_mask([[(270 + (x0 - 270) * .05, 355), (270 + (x0 - 270) * .05 + 3, 355), (x0 + 40, 720), (x0, 720)]]) * .35, (80, 130, 40) if i % 2 else (200, 220, 110))
    s.blend(s.poly_mask([[(266, 355), (274, 355), (330, 720), (230, 720)]]), (70, 160, 200))  # falaj channel
    s.blend(s.poly_mask([[(268, 355), (271, 355), (300, 720), (270, 720)]]) * .5, (220, 245, 255))
    for x, by, h, f in [(60, 380, 200, False), (130, 370, 150, True), (430, 372, 170, False), (500, 384, 210, True), (200, 356, 80, False), (360, 356, 70, True)]:
        s.sprite(('a2', 'palm'), x, by, h, flip=f, rimc=(255, 250, 220))
    s.particles('dots', 30, col=(255, 255, 220), amt=.4)
    return s


@card
def safari():  # سفاري الشرقية: acacias against a huge sunset sun
    s = Scene(14)
    s.sky([(0, (80, 40, 70)), (160, (210, 90, 60)), (300, (255, 170, 80)), (340, (255, 210, 130))])
    s.disc(300, 280, 110, (255, 226, 140), glow=380, gamt=.8)
    s.dunes(340, 10, [(0.01, 1, 1)], (200, 110, 70), (190, 100, 60))
    ry = s.dunes(380, 14, [(0.008, 1, 2)], (150, 70, 50), (110, 50, 36))
    s.trees(ry, [120, 360], 150, (60, 26, 30), 'acacia', 7)
    s.trees(ry, [470], 90, (70, 32, 34), 'acacia', 8)
    s.blend(s.poly_mask([[(200, ry[200]), (206, ry[200] - 50), (214, ry[200] - 52), (220, ry[200] - 30), (236, ry[200] - 26), (238, ry[200]), ]]), (60, 26, 30))  # camel-ish rock
    ry2 = s.dunes(470, 20, [(0.006, 1, 2.2)], (120, 54, 40), (50, 22, 20), crest=(255, 170, 110))
    s.sprite(('a2', 'cactus'), 80, ry2[80] + 30, 90, sil=((60, 26, 30), .6))
    s.particles('sand', 500, col=(255, 200, 140), amt=.45)
    return s


@card
def towers():  # وادي الأبراج: watchtowers on cliff tops
    s = Scene(15)
    s.sky([(0, (90, 120, 160)), (220, (190, 196, 200)), (330, (236, 220, 190))])
    s.disc(420, 160, 38, (255, 250, 230), glow=250, gamt=.6)
    pts = s.peaks(340, 120, 3, (150, 140, 130), (120, 110, 104), seed=41, jag=.2)
    L = s.poly_mask([[(0, 220), (130, 230), (150, 300), (170, 720), (0, 720)]])
    s.fill(L, (170, 150, 126), (90, 76, 64), 220, 600, shade=.2)
    R = s.poly_mask([[(540, 250), (420, 258), (400, 330), (390, 720), (540, 720)]])
    s.fill(R, (150, 132, 112), (80, 66, 56), 250, 600)
    s.sprite(('a2', 'tower'), 70, 250, 130, rimc=(255, 240, 210))
    s.sprite(('a2', 'tower'), 480, 278, 110, flip=True, rimc=(255, 240, 210))
    ry = s.dunes(440, 12, [(0.01, 1, 1)], (190, 170, 130), (110, 96, 70))
    s.sprite(('a2', 'palm'), 250, ry[250] + 20, 110, rimc=(255, 240, 210))
    s.sprite(('a2', 'palm'), 300, ry[300] + 24, 84, flip=True, rimc=(255, 240, 210))
    s.particles('dots', 30, col=(255, 255, 230), amt=.3)
    return s


@card
def robo():  # مصنع الروبوتات: neon factory at night, robot king looms
    s = Scene(16)
    s.sky([(0, (14, 18, 40)), (240, (30, 50, 90)), (360, (70, 120, 160))])
    s.stars(80, 240, (200, 230, 255))
    s.skyline(400, [(0, 120, 170, 'box'), (100, 60, 240, 'chimney'), (330, 90, 200, 'box'), (420, 120, 150, 'saw')],
              (30, 44, 70), (20, 28, 46), windows=((90, 230, 255), .25), wseed=11)
    s.glow(250, 300, 200, (80, 200, 255), .35)
    s.sprite(('ab', 'bossR'), 260, 460, 250, under=np.full(W, 420.0), rimc=(120, 220, 255))
    s.fog(410, 26, (80, 180, 220), .3)
    floor = s.poly_mask([[(0, 420), (540, 420), (540, 720), (0, 720)]])
    s.fill(floor, (40, 56, 80), (14, 18, 28), 420, 720)
    for x in range(-200, 760, 60):
        s.blend(s.poly_mask([[(270 + (x - 270) * .2, 420), (272 + (x - 270) * .2, 420), (x + 2, 720), (x, 720)]]) * .4, (80, 200, 240))
    return s


@card
def base():  # القاعدة العسكرية: base at dusk, searchlights, the mother tank
    s = Scene(17)
    s.sky([(0, (40, 46, 60)), (220, (120, 110, 100)), (340, (220, 160, 110))])
    s.disc(110, 290, 34, (255, 210, 160), glow=200, gamt=.5)
    for x0, ang in [(80, -.5), (470, .45)]:  # searchlights
        poly = [(x0, 400), (x0 + math.sin(ang) * 500 - 30, 400 - math.cos(ang) * 500), (x0 + math.sin(ang) * 500 + 30, 400 - math.cos(ang) * 500)]
        s.add(np.asarray(Image.fromarray((s.poly_mask([poly]) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(8))).astype(np.float32) / 255 * .5, (255, 250, 220))
    s.skyline(400, [(20, 100, 80, 'box'), (150, 30, 170, 'box'), (380, 140, 70, 'box'), (470, 26, 150, 'box')], (70, 70, 64), (40, 40, 36))
    s.blend(s.poly_mask([('rect', (0, 386, 540, 389))] + [('rect', (x, 370, x + 2, 400)) for x in range(0, 540, 24)]), (60, 60, 56))  # fence
    s.sprite(('ab', 'bossT'), 300, 470, 220, under=np.full(W, 440.0), mul=(.85, .85, .8))
    ry = s.dunes(440, 8, [(0.01, 1, 1)], (160, 130, 96), (70, 56, 40))
    return s


@card
def plaza():  # حي الزومبي: dead town at night, green fog, zombie king
    s = Scene(18)
    s.sky([(0, (16, 24, 22)), (220, (40, 70, 50)), (340, (100, 150, 90))])
    s.moon(150, 120, 46, (230, 255, 220))
    s.skyline(410, [(0, 90, 160, 'box'), (90, 60, 220, 'spire'), (300, 100, 140, 'box'), (420, 120, 190, 'box')],
              (30, 44, 36), (18, 26, 22), windows=((190, 255, 140), .08), wseed=5)
    s.sprite(('ab', 'bossZ'), 280, 470, 240, under=np.full(W, 450.0), rimc=(180, 255, 150), mul=(.85, .95, .85))
    s.fog(440, 40, (120, 220, 110), .45)
    ground = s.poly_mask([[(0, 450), (540, 450), (540, 720), (0, 720)]])
    s.fill(ground, (50, 70, 50), (16, 22, 18), 450, 720)
    for x in [70, 450]:
        s.blend(s.poly_mask([('rect', (x - 14, 460, x + 14, 520)), ('ellipse', (x - 14, 446, x + 14, 474))]), (70, 80, 72))
    s.particles('dots', 40, col=(180, 255, 140), amt=.6)
    return s


@card
def crypt():  # سراديب القلعة: underground arches lit by torches
    s = Scene(19)
    s.sky([(0, (24, 20, 34)), (360, (60, 50, 70)), (720, (20, 16, 26))])
    # receding arches
    for k, (w, top, col) in enumerate([(420, 170, (70, 60, 84)), (300, 230, (56, 48, 70)), (200, 280, (44, 38, 56)), (120, 320, (34, 30, 46))][::-1]):
        pass
    for k, (w, h, c) in enumerate([(130, 160, (34, 30, 46)), (210, 230, (46, 40, 60)), (310, 320, (60, 52, 76)), (440, 440, (80, 70, 96))]):
        x0, x1 = 270 - w / 2, 270 + w / 2
        y1 = 470 + k * 30
        frame = s.poly_mask([('rect', (0, 0, 540, y1 + 300))])
        hole = s.poly_mask([('rect', (x0 + w * .12, y1 - h * .7, x1 - w * .12, y1 + 300)), ('ellipse', (x0 + w * .12, y1 - h * .7 - w * .38, x1 - w * .12, y1 - h * .7 + w * .38))])
        s.blend(np.clip(frame - hole, 0, 1) * (1 if k == 3 else .0) + 0, c)
        s.blend(np.clip(s.poly_mask([('rect', (x0, 0, x1, y1 + 300))]) - hole, 0, 1), c)
    s.glow(270, 330, 180, (120, 100, 200), .35)
    for x, y in [(120, 300), (420, 300)]:
        s.glow(x, y, 110, (255, 150, 60), .8)
        s.blend(s.poly_mask([[(x - 5, y), (x, y - 22), (x + 5, y)], ('rect', (x - 2, y, x + 2, y + 30))]), (255, 210, 120))
    floor = s.poly_mask([[(0, 560), (540, 560), (540, 720), (0, 720)]])
    s.fill(floor, (50, 44, 60), (16, 14, 20), 560, 720)
    s.particles('dots', 40, col=(200, 180, 255), amt=.4)
    return s


@card
def cave():  # كهف الهوتة: cave mouth, stalactites, glowing pool
    s = Scene(20)
    s.sky([(0, (30, 24, 26)), (360, (70, 58, 56)), (720, (24, 18, 18))])
    s.glow(270, 330, 230, (90, 200, 220), .5)
    # cave opening with distant light
    s.blend(s.poly_mask([('ellipse', (150, 170, 390, 420))]) * .6, (120, 150, 150))
    rr = random.Random(3)
    polys = [[(0, 0), (540, 0), (540, 110), (0, 110)]]
    for i in range(22):  # stalactites
        x = rr.uniform(0, 540)
        w = rr.uniform(10, 30)
        polys.append([(x - w, 100), (x + w, 100), (x + rr.uniform(-4, 4), 100 + rr.uniform(40, 170))])
    s.fill(s.poly_mask(polys), (60, 48, 46), (34, 26, 26), 0, 260, shade=.2)
    sides = s.poly_mask([[(0, 0), (90, 120), (60, 300), (110, 480), (0, 720)], [(540, 0), (440, 150), (480, 320), (430, 480), (540, 720)]])
    s.fill(sides, (70, 56, 52), (30, 22, 22), 0, 720)
    for x, h in [(120, 120), (170, 70), (390, 100), (440, 150)]:  # stalagmites
        s.fill(s.poly_mask([[(x - 26, 470), (x + 26, 470), (x, 470 - h)]]), (90, 74, 68), (40, 32, 30), 470 - h, 470)
    s.water(470, 560, (80, 200, 210), (20, 90, 110), amt=.5, refl=(270, 80, (200, 250, 255)))
    floor = s.poly_mask([[(0, 560), (540, 560), (540, 720), (0, 720)]])
    s.fill(floor, (60, 50, 46), (20, 16, 16), 560, 720)
    s.particles('dots', 60, col=(160, 240, 255), amt=.5, ymin=150)
    return s


@card
def realm():  # المملكة القديمة: green ruins and columns, the castle giant behind
    s = Scene(21)
    s.sky([(0, (90, 140, 200)), (250, (196, 220, 220)), (340, (240, 232, 200))])
    s.disc(130, 140, 34, (255, 252, 230), glow=240, gamt=.6)
    s.light = (-1, 0)
    s.peaks(330, 120, 4, (140, 170, 150), (120, 150, 130), seed=51)
    s.fog(340, 30, (230, 240, 220), .4)
    s.sprite(('nb', 'castle'), 330, 520, 280, under=np.full(W, 430.0), haze=.2, haze_col=(200, 210, 200), mul=(.9, .9, .9))
    # ruined columns and broken wall
    cols = []
    for x, h in [(60, 240), (150, 180), (420, 210), (500, 260)]:
        cols += [('rect', (x - 16, 440 - h, x + 16, 440)), ('rect', (x - 24, 440 - h - 12, x + 24, 440 - h))]
    s.fill(s.poly_mask(cols), (226, 214, 190), (150, 140, 120), 180, 440, shade=.3)
    s.blend(s.poly_mask([[(60, 172), (150, 250), (150, 262), (60, 186)]]), (210, 200, 176))  # fallen lintel
    ry = s.ridge(440, 6, [(0.02, 1, 1)])
    s.fill(s.below(ry), (110, 170, 80), (40, 80, 30), 430, 720)
    s.trees(ry, [250, 290], 50, (60, 120, 50), 'round', 2)
    return s


@card
def sketch():  # متاهة الحبر: an ink drawing on paper, the ghost drawn in
    s = Scene(22)
    s.sky([(0, (244, 232, 206)), (720, (222, 204, 170))])
    noise = np.random.RandomState(1).rand(H, W).astype(np.float32)
    s.blend(np.asarray(Image.fromarray((noise * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2))).astype(np.float32) / 255 * .12, (150, 120, 80))
    ink = (40, 30, 30)
    def stroke(mask, amt=1):
        e = np.clip(mask - np.asarray(Image.fromarray((mask * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3))).astype(np.float32) / 255, 0, 1)
        s.blend(np.clip(e * 2, 0, 1) * amt, ink)
    hatch = ((XX + YY) % 7 < 1.2).astype(np.float32)
    pk = s.poly_mask([[(0, 380), (90, 260), (150, 330), (240, 220), (330, 340), (420, 250), (540, 360), (540, 400), (0, 400)]])
    s.blend(pk * hatch * .25, ink)
    stroke(pk)
    s.sprite(('ab', 'bossG'), 290, 404, 240, under=np.full(W, 400.0), sil=((70, 50, 80), .55))
    for x, h, f in [(150, 150, False), (430, 130, True)]:
        s.sprite(('a2', 'palm'), x, 404, h, flip=f, sil=((60, 44, 40), .75))
    m = s.poly_mask([('rect', (0, 400, 540, 720))])
    stroke(m)
    for x, h in [(70, 120), (470, 150)]:
        t = s.poly_mask([[(x - 30, 420), (x, 420 - h), (x + 30, 420)]])
        s.blend(t * hatch * .4, ink)
        stroke(t)
    return s


@card
def mall():  # المجمع التجاري: big mall at night with neon and palms
    s = Scene(23)
    s.sky([(0, (20, 16, 44)), (240, (70, 40, 100)), (360, (200, 90, 130))])
    s.stars(80, 220)
    m = s.skyline(410, [(40, 460, 150, 'box'), (200, 140, 220, 'dome')], (70, 50, 90), (40, 28, 56), windows=((255, 190, 230), .2), wseed=2)
    for y, c in [(300, (255, 80, 180)), (350, (80, 220, 255))]:  # neon bands
        band = s.poly_mask([('rect', (40, y, 500, y + 5))])
        s.blend(band, c)
        s.add(np.asarray(Image.fromarray((band * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(8))).astype(np.float32) / 255, c)
    s.glow(270, 200, 120, (255, 210, 120), .4)
    floor = s.poly_mask([[(0, 410), (540, 410), (540, 720), (0, 720)]])
    s.fill(floor, (80, 60, 90), (20, 16, 28), 410, 720)
    s.water(410, 470, (120, 70, 140), (60, 40, 80), shimmer=(255, 150, 220), amt=.4)
    for x, h, f in [(40, 230, False), (500, 240, True)]:
        s.sprite(('a2', 'palm'), x, 500, h, flip=f, mul=(.45, .4, .6))
    return s


if __name__ == '__main__':
    import os
    os.makedirs(OUTD, exist_ok=True)
    for k, fn in S.items():
        if ONLY and k not in ONLY:
            continue
        sc = fn()
        sc.finish(path='%s/m_%s.png' % (OUTD, k))
        print('ok', k)
