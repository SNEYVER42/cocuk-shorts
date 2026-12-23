"""B29 Bu Kapı Nereye Açılıyor?"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2] / "motor"))
from ortak import *  # noqa: E402,F403

B = Bolum(__file__, [
    ("kapi", .35, [("s01", .55), ("s02", .55), ("s03", .30)]),
    ("ay", .55, [("s04", .15), ("s05", .55)]),
    ("arka", .45, [("s06", .15), ("s07", .45)]),
    ("dongu", .85, [("s08", .75)]),
])
TOPLAM, by = B.toplam, B.by
KX, KY = 560, 1500  # kapı eşiği


def kapi(c, ic, ac, b=1.0, isikli=0.0):
    """Tek başına duran kapı; ic(c): eşiğin içinde görünen dünya, ac 0..1."""
    w, h = 400 * b, 720 * b
    yer_golge(c, KX, KY + 8, 270 * b)
    kat(c, lambda c: kutu(c, KX - w / 2 - 34, KY - h - 34, w + 68, h + 40, 14), "#fdf6e6", 9)
    c.save()
    c.rectangle(KX - w / 2, KY - h, w, h)
    c.clip()
    if ac > 0:
        ic(c)
    c.restore()
    q = ara(1, .12, ac)
    c.save()  # kanat soldan menteşeli
    c.translate(KX - w / 2, KY - h)
    c.scale(q, 1)
    yol(c, [(0, 0), (w, 24 * ac), (w, h - 24 * ac), (0, h)], False)
    boya(c, "#e8505b")
    for y in (.08, .54):
        kutu(c, w * .14, h * y, w * .72, h * .37, 12)
        boya(c, "#d23c48")
    elips(c, w * .87, h * .52, 17, 17)
    boya(c, "#ffd23f")
    c.restore()


def kis(c, t):
    c.save()
    c.translate(KX, KY - 330)
    c.scale(.55, .55)
    c.translate(-540, -1050)
    m.kar(c, t, 1.0)
    c.restore()


def den(c, t):
    c.save()
    c.translate(KX, KY - 360)
    c.scale(.5, .5)
    c.translate(-540, -1100)
    m.deniz(c, t, 1.0)
    for i in range(7):
        x = (i * 190 + 260 * t) % 1300 - 100
        e.balik(("#f2943c", "#ffd23f", "#e8505b")[i % 3], k=1.4).koy(c, x, 700 + (i * 137) % 700, 0, -1.6, 1.6)
    c.restore()


def ak(t, a, z):
    """a anında açılır, z anında kapanır."""
    return yumusak(sinir((t - a) / .28)) * (1 - yumusak(sinir((t - z) / .22)))


def kapi_(c, t, D, T):
    s1, s2, s3 = by("s01"), by("s02"), by("s03")
    m.cayir(c, t, 1.0 + .03 * gecis(t, 0, D))
    A1, Z1, A2 = s2 - .4, B.son("s02") + .05, s3 - .28
    ac = ak(t, A1, Z1) if t < A2 else ak(t, A2, 99)
    kapi(c, lambda c: kis(c, t) if t < A2 else den(c, t), ac)
    if t < A2:
        for i in range(12):  # içeriden savrulan kar
            u = ((t - A1) * 1.2 + i / 12) % 1
            if A1 < t < Z1 + .2:
                elips(c, KX + 420 * u * cos(i), KY - 350 + 300 * u * sin(i * 2.1), 9, 9)
                c.set_source_rgba(1, 1, 1, .9 * (1 - u))
                c.fill()
    oyna(B, c, t, T, "pitir", [(0, dict(x=190, y=1690, b=.95, bak=(.7, -.4), duygu="saskin", kasa=.6)), (A1 - .2, dict(poz="sag")), (s3, dict(poz="sasir"))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=930, y=1720, bak=(-.7, -.4))), (s2 - .1, dict(poz="tut", titre=5, duygu="saskin", kasa=.8)), (Z1 + .2, dict(poz="dur", titre=0))], faz=1)
    baslik(c, t, "Bu kapı", "NEREYE AÇILIYOR?", b2=100, y=270)


def gokay(c, t, T):
    d.gok(("#1f2856", "#3b4a86", "#7b86bd")).koy(c, 540, 960)
    m.yildizlar(c, t, 30, 700, 1500)
    ay(B, c, t, T, KX, KY - 380, .72, .2, goz=.45, bak=(-.4, .3), duygu="uzgun")


def ay_(c, t, D, T):
    s4, s5 = by("s04"), by("s05")
    m.cayir(c, t + 7, 1.0)
    kapi(c, lambda c: gokay(c, t, T), ak(t, .15, B.son("s05") + .1), 1.12)
    oyna(B, c, t, T, "pitir", [(0, dict(x=170, y=1730, b=.95, bak=(.7, -.5), poz="sag")), (s4, dict(poz="sus", duygu="saskin"))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=930, y=1760, bak=(-.7, -.5), duygu="saskin", kasa=.7)), (s5 - .1, dict(poz="sol"))], faz=1)


def arka(c, t, D, T):
    s6, s7 = by("s06"), by("s07")
    m.boyama(c, t, 1.0)
    # kapının arkası: kapaklı kocaman kitap
    d.buyuk_kitap(k=1.2).koy(c, 560, 1150, .04 * sin(t * 1.5), .52)
    for i, r in enumerate(("#cfe3f5", "#5fc3cf", "#3b4a86")):  # çevrilen sayfalar
        q = cos(pi * sinir((t * .8 + i * .33) % 1))
        c.save()
        c.translate(560, 0)
        c.scale(q if abs(q) > .04 else .04, 1)
        kat(c, lambda c: kutu(c, 0, 850, 210, 420, 8), r, 5)
        c.restore()
    oyna(B, c, t, T, "defne", [(0, dict(x=560, y=1740, b=1.05, poz="yukari", bak=(0, -.7))), (s6 - .1, dict(poz="sasir", bak=(-.5, 0)))])
    oyna(B, c, t, T, "pitir", [(0, dict(x=190, y=1770, b=.95, bak=(.7, -.3), duygu="saskin", kasa=.5)), (s7 - .1, dict(poz="sevin", zip=40, duygu="gul"))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=920, y=1790, bak=(-.7, -.3), duygu="saskin", kasa=.5)), (s7 + .2, dict(poz="sevin", duygu="gul"))], faz=1)


def sirtlar(c, t):
    """Kapının içinde kendi arkaları: aynı sahne küçülerek tekrarlanır."""
    c.save()
    c.translate(KX, KY - 300)
    c.scale(.5, .5)
    c.translate(-560, -1330)
    m.cayir(c, t, 1.0)
    siluet(c, lambda c: pitir(c, 330, 1700, .95), al=.0)
    boyan(c, lambda: arkadan(c, t), "#dc6824", al=0)
    c.restore()


def arkadan(c, t):
    # Pıtır'ın sırtı: kulaklar, turuncu baş, kuyruk
    x, y = 380, 1700
    cizgi(c, [(x + 40, y - 120), (x + 170, y - 90), (x + 190 + 20 * sin(t * 6), y - 260)], 86, "#dc6824")
    elips(c, x + 190 + 20 * sin(t * 6), y - 285, 42, 50)
    boya(c, "#fdf6e6")
    kat(c, lambda c: elips(c, x, y - 170, 108, 170), "#dc6824", 6)
    for s in (-1, 1):
        kat(c, lambda c: yol(c, [(x + s * 40, y - 540), (x + s * 130, y - 690), (x + s * 160, y - 470)], False), "#dc6824", 5)
    kat(c, lambda c: elips(c, x, y - 440, 178, 140), "#dc6824", 6)
    # Mavi'nin sırtı: diken topu
    x = 760
    for k in range(3):
        for i in range(16):
            a = i * pi / 8 + k * .2
            r = 215 - k * 55
            c.save()
            c.translate(x + cos(a) * r * .62, y - 200 + sin(a) * r * .62)
            c.rotate(a + pi / 2)
            yol(c, [(-38, 0), (0, -84), (38, 0)], False)
            boya(c, ("#263a62", "#2f4a7c", "#38558a")[k])
            c.restore()
    kat(c, lambda c: elips(c, x, y - 200, 90, 90), "#38558a", 4)


def dongu(c, t, D, T):
    s = by("s08")
    m.cayir(c, t + 3, 1.0)
    kapi(c, lambda c: sirtlar(c, t), ak(t, .3, 99), 1.12)
    oyna(B, c, t, T, "pitir", [(0, dict(x=170, y=1730, b=.95, bak=(.7, -.4), poz="sag")), (s - .15, dict(poz="sasir", duygu="saskin", kasa=.9))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=930, y=1760, bak=(-.7, -.4))), (s - .1, dict(poz="sol", duygu="saskin", kasa=.9))], faz=1)


ISLER = dict(kapi=kapi_, ay=ay_, arka=arka, dongu=dongu)


def ciz(c, T):
    B.ciz(c, T, ISLER, {"arka"})
