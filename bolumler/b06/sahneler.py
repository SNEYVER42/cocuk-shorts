"""B06 Güneş Nerede? Bugün Neden Gelmedi?"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2] / "motor"))
from ortak import *  # noqa: E402,F403

B = Bolum(__file__, [
    ("yok", .55, [("s01", .15), ("s02", .35)]),
    ("isilti", .45, [("s03", .20), ("s04", .35)]),
    ("uyku", .75, [("s05", .55), ("s06", .30)]),
    ("sabah", .55, [("s07", .25), ("s08", .45)]),
    ("dongu", .85, [("s09", .65)]),
])
TOPLAM, by = B.toplam, B.by


def ip(c, x, y, sal=0.0):
    cizgi(c, [(x, -60), (x + sal * .4, y * .5), (x + sal, y)], 6, "#e8e2d0")
    elips(c, x + sal, y + 14, 17, 17)
    c.set_line_width(7)
    c.set_source_rgba(*renk("#dcae49"))
    c.stroke()


def yok(c, t, D, T):
    s1, s2 = by("s01"), by("s02")
    m.kasaba(c, t, 1.0 + .04 * gecis(t, 0, D), gece=1)
    ip(c, 700, 560, 46 * sin(t * 2.4))
    hayv(B, c, t, T, "tavuk", [(0, dict(x=900, y=1560, b=1.0, agiz=.8, bas=-.15)), (.6, dict(agiz=0, bas=.1, bak=(-.4, -.8)))])
    oyna(B, c, t, T, "pitir", [(0, dict(x=330, y=1640, poz="yukari", bak=(.6, -1), duygu="saskin", kasa=.8)), (s2, dict(poz="sasir"))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=640, y=1700, bak=(.1, -1), kasa=.6)), (s2 - .1, dict(poz="kork", duygu="uzgun", kasa=.9, titre=2.5, bak=(-.5, -.2)))], faz=1)
    baslik(c, t, "Güneş bugün", "NEREDE?")


def bulutlu(c, t, x, y, b, sis=0.0, isi=0.0):
    if isi:
        isik(c, x, y + 30, 420 * b, "#ffd75c", .75 * isi)
    e.bulut_buyuk("#c9d3ea", k=1.5).koy(c, x, y, 0, b * (1 + .05 * sis), b * (1 - .05 * sis))


def isilti(c, t, D, T):
    s = by("s04")
    m.kasaba(c, t, 1.06, 540, 800, gece=1)
    n = sin(t * 3.2)
    bulutlu(c, t, 540, 600, 1.35, n, .6 + .3 * sin(t * 4))
    ip(c, 540, 330, 6 * sin(t * 2))
    for i in range(5):  # bulutun altından sızan ışık
        c.save()
        c.translate(540, 700)
        c.rotate(-.7 + i * .35)
        c.move_to(-10, 0)
        c.line_to(10, 0)
        c.line_to(44, 420)
        c.line_to(-44, 420)
        c.close_path()
        c.set_source_rgba(1, .86, .4, .16 + .08 * sin(t * 4 + i))
        c.fill()
        c.restore()
    oyna(B, c, t, T, "pitir", [(0, dict(x=300, y=1690, poz="yukari", bak=(.5, -1), duygu="saskin", kasa=.6))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=730, y=1720, bak=(-.4, -1), poz="dur")), (s - .1, dict(poz="sus", duygu="saskin", kasa=.9))], faz=1)


def gunes_(c, t, T, x, y, b, uyku=0.0, r=0.0):
    e.gunes_buyuk(k=1.8).koy(c, x, y, r, b)
    a = B.ses("gunes", T)
    yuz(c, x, y - 10 * b, 1.35 * b, max(a, .25 * uyku * (sin(t * 3) > .3)), (0, .1), uyku, "gul", "#ffd75c", ara=44, q=24, yanak="#f08a4a", asagi=46, g=52)


def uyku(c, t, D, T):
    s5, s6 = by("s05"), by("s06")
    d.gok(("#33457f", "#6673ad", "#e8b98a"), boyali=.05).koy(c, 540, 960)
    m.yildizlar(c, t, 26, 0, 1500)
    kal = yumusak(sinir((t - .05) / .6))
    gul = gecis(t, s6 - .1, s6 + .1)
    isik(c, 540, 860, 780, "#ffd75c", .55 + .35 * gul)
    sar = 12 * sin(t * 34) * gul
    gunes_(c, t, T, 540 + sar, 860, 1.5, 1 - gecis(t, s6 + .55, s6 + .75), .05 * sin(t * 2) + .06 * sin(t * 30) * gul)
    bulutlu(c, t, 540, ara(860, 1270, kal), 1.75, sin(t * 3))
    if t < s6:
        for i in range(3):
            v = (t * .5 + i / 3) % 1
            yazi_parca("z", 110, "#ffffff").koy(c, 760 + 120 * v, 620 - 240 * v, .2, .5 + .7 * v, al=1 - v)
    gid = gecis(t, s5 + 1.0, s5 + 1.3)
    kip = .5 * sin(t * 26) * gid
    oyna(B, c, t, T, "pitir", [(0, dict(x=250, y=1700, bak=(.6, -.8), poz="sus")), (s5 + 1.0, dict(poz="yukari", bak=(.7, -.9)))], bas=.1 + .1 * kip)
    oyna(B, c, t, T, "mavi", [(0, dict(x=850, y=1730, bak=(-.6, -.8), poz="sus")), (s5 + 1.0, dict(poz="yukari_sol"))], faz=1)
    if gid:  # gıdıklayan patiler
        for sx in (-1, 1):
            cizgi(c, [(540 + sx * 250, 1290), (540 + sx * 215, 1130), (540 + sx * 175 + 24 * sin(t * 26), 1010)], 40, "#dc6824" if sx < 0 else "#38558a")
            elips(c, 540 + sx * 170 + 24 * sin(t * 26), 1000, 32, 30)
            boya(c, "#7c4128" if sx < 0 else "#263a62")
    e.bulut_buyuk("#dbe3f4", k=1.5).koy(c, 540, 1830, 0, 2.2)


def sabah(c, t, D, T):
    s7, s8 = by("s07"), by("s08")
    m.kasaba(c, t, 1.0, gece=1 - gecis(t, 0, .7))
    cik = yay(t, 7, 5)
    y = ara(1100, 520, cik)
    isik(c, 540, y, 700, "#ffe37a", .6)
    c.save()
    gunes_(c, t, T, 540, y, .95, 0, t * .12)
    c.restore()
    cizgi(c, [(540, -60), (540, y - 190)], 6, "#e8e2d0")
    oyna(B, c, t, T, "mavi", [(0, dict(x=780, y=1690, poz="sevin", zip=40, bak=(-.3, -.9))), (s8, dict(poz="dur", zip=0, bak=(-.8, 0)))], faz=1)
    oyna(B, c, t, T, "pitir", [(0, dict(x=300, y=1670, poz="sevin", zip=30, bak=(.3, -.9))), (s8 - .1, dict(poz="bel", zip=0, bak=(.7, -.2)))])
    konfeti(c, t - .1, 540, 1300, 20, .9, ("#ffd23f", "#fdf6e6", "#f5a92c"))


def dongu(c, t, D, T):
    s = by("s09")
    q = gecis(t, 0, .6)
    m.kasaba(c, t, 1.0, gece=q)
    gunes_(c, t, T, 540 + 260 * q, ara(560, 1500, yumusak(sinir(t / .7))), .8, 1) if q < 1 else None
    ip(c, 400, ara(200, 560, q), 50 * sin(t * 2.6))
    oyna(B, c, t, T, "pitir", [(0, dict(x=300, y=1670, bak=(.6, .2))), (s - .3, dict(poz="sasir", duygu="saskin", bak=(.2, -1), kasa=.7))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=720, y=1700, bak=(.2, -.2))), (s - .3, dict(poz="yukari_sol", duygu="uzgun", bak=(-.7, -1), kasa=.9))], faz=1)


ISLER = dict(yok=yok, isilti=isilti, uyku=uyku, sabah=sabah, dongu=dongu)


def ciz(c, T):
    B.ciz(c, T, ISLER, {"isilti"})
