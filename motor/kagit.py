"""Kıpır Kukla kağıt motoru: dokulu, gölgeli kağıt parçaları üretir ve sahneye koyar.

Parca bir kez çizilir (doku, kesik kenar, çıkartma kenarı, boya izi) ve her karede döndürülüp taşınır.
Doku parçaya yapışık olduğu için kareler arasında titremez.
"""
import math
from pathlib import Path

import cairocffi as cairo
import cv2
import numpy as np

W, H = 1080, 1920
S = 1440 / 1080  # çıktı ölçeği (1440x2560)
_rng = np.random.default_rng(7)


def renk(h, a=1.0):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)) + (a,)


def ara(a, b, x):
    return a + (b - a) * x


def sinir(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def yumusak(x):
    x = sinir(x)
    return x * x * (3 - 2 * x)


def gecis(t, a, b):
    return yumusak((t - a) / (b - a))


def yay(t, hiz=9.0, son=5.0):
    """0'dan 1'e, hedefi biraz aşıp oturan hareket."""
    return 0.0 if t <= 0 else 1 - math.exp(-son * t) * math.cos(hiz * t)


# ---------- dokular ----------
def _gurultu(n, hucre):
    k = max(2, n // hucre)
    return cv2.resize(_rng.normal(0, 1, (k, k)).astype(np.float32), (n, n), interpolation=cv2.INTER_CUBIC)


def _lif(n):
    im = np.zeros((n, n), np.float32)
    for _ in range(n * 2):
        x, y = _rng.integers(0, n, 2)
        a, u = _rng.uniform(0, math.pi), _rng.uniform(6, 26)
        cv2.line(im, (int(x), int(y)), (int(x + math.cos(a) * u), int(y + math.sin(a) * u)),
                 float(_rng.choice([-1, 1])), 1, cv2.LINE_AA)
    return im


def _tarama(n):
    im = np.zeros((n, n), np.float32)
    for _ in range(n * 9):
        x, y = _rng.integers(-40, n, 2)
        a, u = _rng.normal(-0.55, 0.13), _rng.uniform(30, 120)
        cv2.line(im, (int(x), int(y)), (int(x + math.cos(a) * u), int(y + math.sin(a) * u)),
                 float(_rng.normal(0, 1)), int(_rng.integers(1, 4)), cv2.LINE_AA)
    return im


_N = 2048
KAGIT = np.clip(0.55 * _gurultu(_N, 2) + 0.5 * _gurultu(_N, 9) + 0.35 * _gurultu(_N, 90) + 0.55 * _lif(_N), -2.5, 2.5)
BOYA = np.clip(_tarama(_N) + 0.3 * _gurultu(_N, 3), -2.2, 2.2)


def _parca_doku(d, h, w):
    y, x = _rng.integers(0, 400, 2)
    return np.take(np.take(d, np.arange(y, y + h) % _N, 0), np.arange(x, x + w) % _N, 1)


def _yuzey(a):
    a = np.ascontiguousarray(a)
    h, w = a.shape[:2]
    return cairo.ImageSurface.create_for_data(bytearray(a.tobytes()), cairo.FORMAT_ARGB32, w, h, w * 4)


class Parca:
    """fn(ctx) kendi biriminde çizer; (ox, oy) parçanın dönme noktasıdır."""

    def __init__(self, w, h, ox, oy, fn, k=1.0, doku=.055, boya=0.0, kenar=.16, cikartma=0, bulanik=0,
                 golge=7, koyu=.34):
        self.s = S * k
        pw, ph = int(math.ceil(w * self.s)), int(math.ceil(h * self.s))
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, pw, ph)
        c = cairo.Context(surf)
        c.scale(self.s, self.s)
        c.translate(ox, oy)
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        fn(c)
        a = np.frombuffer(surf.get_data(), np.uint8).reshape(ph, pw, 4).astype(np.float32) / 255
        rgb, al = a[..., :3].copy(), a[..., 3].copy()
        rgb *= (1 + doku * _parca_doku(KAGIT, ph, pw))[..., None]
        if boya:
            rgb *= (1 + boya * _parca_doku(BOYA, ph, pw))[..., None]
        if kenar:
            d = max(1, int(round(2.2 * self.s)))
            kay = lambda n: np.roll(np.roll(al, n, 0), n, 1)
            rgb += (np.clip(al - kay(d), 0, 1) * kenar * al)[..., None]
            rgb *= 1 - (np.clip(al - kay(-d), 0, 1) * kenar * 1.3)[..., None]
        if cikartma:
            for gen, rk in ((cikartma * .36, "#5a3423"), (cikartma, "#fdf1e2")):
                n = int(round(gen * self.s)) * 2 + 1
                dis = cv2.GaussianBlur(cv2.dilate(al, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (n, n))), (3, 3), 0)
                r = renk(rk)
                rgb = rgb + (np.array([r[2], r[1], r[0]], np.float32) * np.clip(dis - al, 0, 1)[..., None])
                al = np.maximum(al, dis)
        if bulanik:
            q = bulanik * self.s
            rgb, al = cv2.GaussianBlur(rgb, (0, 0), q), cv2.GaussianBlur(al, (0, 0), q)
        rgb = np.minimum(np.clip(rgb, 0, 1), al[..., None])
        self.yuz = _yuzey((np.dstack([rgb, al]) * 255 + .5).astype(np.uint8))
        self.ox, self.oy = ox, oy
        self.golge = None
        if golge:
            p = int(golge * self.s * 2)
            g = cv2.copyMakeBorder(al, p, p, p, p, cv2.BORDER_CONSTANT)
            g = cv2.resize(g, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA)
            g = cv2.GaussianBlur(g, (0, 0), max(.6, golge * self.s * .25 * .62)) * koyu
            self.golge = _yuzey((np.dstack([g * .10, g * .09, g * .16, g]) * 255 + .5).astype(np.uint8))
            self.gp, self.gd = p, golge

    def koy(self, c, x=0, y=0, r=0, sx=1.0, sy=None, golge=1.0, al=1.0):
        sy = sx if sy is None else sy
        if abs(sx) < 1e-3 or abs(sy) < 1e-3:  # cairo sıfır ölçekte hata verir
            return
        c.save()
        c.translate(x, y)
        if r:
            c.rotate(r)
        c.scale(sx, sy)
        if self.golge is not None and golge:
            m = c.get_matrix()
            z = math.hypot(m[0], m[1]) * self.gd * golge
            c.save()
            c.set_matrix(cairo.Matrix(m[0], m[1], m[2], m[3], m[4] + z * .55, m[5] + z * .95))
            c.translate(-self.ox, -self.oy)
            c.scale(1 / self.s, 1 / self.s)
            c.translate(-self.gp, -self.gp)
            c.scale(4, 4)
            c.set_source_surface(self.golge, 0, 0)
            c.get_source().set_filter(cairo.FILTER_BILINEAR)
            c.paint_with_alpha(al)
            c.restore()
        c.translate(-self.ox, -self.oy)
        c.scale(1 / self.s, 1 / self.s)
        c.set_source_surface(self.yuz, 0, 0)
        c.get_source().set_filter(cairo.FILTER_GOOD)
        c.paint_with_alpha(al)
        c.restore()


# ---------- çizim yardımcıları ----------
def yol(c, pts, yumus=True, kapali=True):
    """Noktalardan geçen yumuşak (Catmull-Rom) ya da düz yol."""
    n = len(pts)
    c.move_to(*pts[0])
    if not yumus:
        for p in pts[1:]:
            c.line_to(*p)
    else:
        g = (lambda i: pts[i % n]) if kapali else (lambda i: pts[int(sinir(i, 0, n - 1))])
        for i in range(n if kapali else n - 1):
            a, b, d, e = g(i - 1), g(i), g(i + 1), g(i + 2)
            c.curve_to(b[0] + (d[0] - a[0]) / 6, b[1] + (d[1] - a[1]) / 6,
                       d[0] - (e[0] - b[0]) / 6, d[1] - (e[1] - b[1]) / 6, d[0], d[1])
    if kapali:
        c.close_path()


def boya(c, r, cizgi=None, kal=0):
    c.set_source_rgba(*renk(r))
    if cizgi:
        c.fill_preserve()
        c.set_source_rgba(*renk(cizgi))
        c.set_line_width(kal)
        c.stroke()
    else:
        c.fill()


def kat(c, cizen, r, g=5):
    """Parçanın içindeki ikinci kağıt katı: altına küçük yumuşak gölge."""
    for i in range(4):
        c.save()
        c.translate(g * .5 * (i + 1) / 4, g * (i + 1) / 4)
        cizen(c)
        c.set_source_rgba(.17, .09, .06, .085)
        c.fill()
        c.restore()
    cizen(c)
    boya(c, r)


def elips(c, x, y, rx, ry, rot=0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(rx, ry)
    c.new_sub_path()
    c.arc(0, 0, 1, 0, 2 * math.pi)
    c.restore()


def kutu(c, x, y, w, h, r=0):
    if not r:
        c.rectangle(x, y, w, h)
        return
    c.new_sub_path()
    for cx, cy, a in ((x + w - r, y + r, -90), (x + w - r, y + h - r, 0), (x + r, y + h - r, 90), (x + r, y + r, 180)):
        c.arc(cx, cy, r, math.radians(a), math.radians(a + 90))
    c.close_path()


FONT = str(Path(__file__).parent / "font" / "Baloo2_800ExtraBold.ttf")
_yazi = {}


def yazi_parca(metin, boy, r="#ffffff", kontur="#3a2418", kal=.2, k=1.0):
    """Yazıyı (Pillow ile) kağıt parçası yapar; dönme noktası ortasıdır."""
    ana = (metin, boy, r, kontur, k)
    if ana not in _yazi:
        from PIL import Image, ImageDraw, ImageFont
        s = S * k
        f = ImageFont.truetype(FONT, int(boy * s))
        kl = int(boy * s * kal / 2)
        x0, y0, x1, y1 = (int(v) for v in f.getbbox(metin, stroke_width=kl))
        im = Image.new("RGBA", (x1 - x0 + 8, y1 - y0 + 8))
        ImageDraw.Draw(im).text((4 - x0, 4 - y0), metin, font=f, fill=r, stroke_width=kl, stroke_fill=kontur)
        a = np.asarray(im).astype(np.float32) / 255
        a = np.dstack([a[..., 2] * a[..., 3], a[..., 1] * a[..., 3], a[..., 0] * a[..., 3], a[..., 3]])
        yz = _yuzey((a * 255 + .5).astype(np.uint8))
        w, h = im.width / s, im.height / s

        def ciz(c):
            c.translate(-w / 2, -h / 2)
            c.scale(1 / s, 1 / s)
            c.set_source_surface(yz, 0, 0)
            c.paint()
        _yazi[ana] = Parca(w + 20, h + 20, w / 2 + 10, h / 2 + 10, ciz, k=k, doku=.02, kenar=.05, golge=5)
        _yazi[ana].w = w
    return _yazi[ana]
