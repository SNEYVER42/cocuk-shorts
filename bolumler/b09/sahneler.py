"""B09 Bütün Kasaba Dümdüz Oldu!"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2] / "motor"))
from ortak import *  # noqa: E402,F403

B = Bolum(__file__, [
    ("yat", .55, [("s01", .45), ("s02", .35)]),
    ("kaldir", .35, [("s03", .10), ("s04", .75)]),
    ("sapka", .45, [("s05", .75)]),
    ("ac", .35, [("s06", .55), ("s07", .75)]),
    ("dongu", .35, [("s08", .85), ("s09", .75)]),
])
TOPLAM, by = B.toplam, B.by
EV = [(120, 1010, 1.5, "#4c79b4"), (330, 985, 1.25, "ag"), (520, 1000, 1.45, "#c8372f"), (720, 985, 1.2, "ag2"), (920, 1010, 1.5, "#e9a93c"), (40, 1200, 1.9, "#3f8f8a"), (300, 1210, 1.7, "ag"), (760, 1210, 1.75, "#8d6cc0"), (1030, 1200, 1.9, "#c8372f")]


def kasaba(c, t, dik, z=1.0, x=540, y=960):
    """Açılır kitap kasabası. dik(i) -> 1 ayakta, 0 yatık."""
    d.gok(("#8c5f41", "#a9774f", "#7d5236"), boyali=.05).koy(c, 540, 960)
    with kam(c, z, x, y):
        d.gok(("#8ccfe6", "#c9e9ea", "#fbf0d2"), w=1300, h=1100).koy(c, 540, 520)
        d.gunes(True, 13).koy(c, 880, 330, t * .06, .9)
        d.bulut(cikartma=12, ip=False).koy(c, 240 + 8 * t, 350, 0, .8)
        d.kitap_sayfa(k=1.2).koy(c, 540, 1010, 0, 1.12, 1.25)
        for i, (xx, yy, b, r) in enumerate(EV):
            q = dik(i)
            sy = b * max(.07, q)
            if q < .5:
                yer_golge(c, xx, yy + 4, 120 * b, 16)
            (d.agac(3 if r == "ag" else 4, m.GUZ[0] if r == "ag" else ("#4f8c49", "#67a653", "#86bf62"), k=1.3) if r[:2] == "ag" else d.kucuk_ev(r, k=1.8)).koy(c, xx, yy, 0, b * (1 if r[:2] != "ag" else .5), sy * (1 if r[:2] != "ag" else .5))


def esinti(c, t, al):
    for i in range(8):
        x = ((i * 347) + 2300 * t) % 1900 - 500
        c.set_line_width(9)
        c.set_line_cap(1)
        c.set_source_rgba(1, 1, 1, .7 * al)
        y = 420 + (i * 151) % 900
        c.move_to(x, y)
        c.curve_to(x + 120, y - 26, x + 230, y + 26, x + 360, y)
        c.stroke()


def yat(c, t, D, T):
    s1, s2 = by("s01"), by("s02")
    P = s2 - .30
    dus = lambda i: 1 - sinir((t - P - .03 * i) / .16) ** 2
    sars = 16 * math.exp(-8 * (t - P - .2)) * sin((t - P - .2) * 46) if t > P + .2 else 0
    kasaba(c, t, dus, 1.0, 540, 960 + sars)
    esinti(c, t, gecis(t, .1, .4) * (1 - gecis(t, P + .3, P + .7)))
    for i in (150, 540, 930):
        toz(c, t - P - .15, i, 1230, 120)
    eg = .10 * gecis(t, .1, .4) * (1 - gecis(t, P + .2, P + .5))
    oyna(B, c, t, T, "pitir", [(0, dict(x=310, y=1660, bak=(.2, -.6), egim=eg)), (P, dict(poz="kork", duygu="saskin", kasa=.9, egim=0))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=760, y=1690, poz="yukari_sol", duygu="saskin", bak=(-.8, -.6), kasa=.9, egim=eg)), (P, dict(poz="kork", egim=0))], faz=1)
    baslik(c, t, "Bütün kasaba", "DÜMDÜZ OLDU!")


def kaldir(c, t, D, T):
    s3, s4 = by("s03"), by("s04")
    q = gecis(t, s4 + .4, s4 + 1.1)
    kasaba(c, t, lambda i: .5 * q if i == 7 else 0, 1.12, 620, 1100)
    oyna(B, c, t, T, "mavi", [(0, dict(x=330, y=1690, poz="sag", bak=(.7, .3), duygu="uzgun", kasa=.8))], faz=1)
    oyna(B, c, t, T, "pitir", [(0, dict(x=960, y=1700, bak=(-.6, .2), kasa=.4)), (s4, dict(x=800, poz="bel", s=.4)), (s4 + .5, dict(poz="tasi", bak=(0, -.8), duygu="saskin"))])


def sapka(c, t, D, T):
    s = by("s05")
    kasaba(c, t + 3, lambda i: 0, 1.0)
    q = sinir((t - .05) / .35)
    x = 540 + 90 * sin(t * 4.4) * gecis(t, .5, .8)
    y0 = 1680 - 372 * 1.25
    egil = .10 * sin(t * 4.4 + .6)
    oyna(B, c, t, T, "pitir", [(0, dict(x=170, y=1720, poz="sasir", duygu="saskin", bak=(.8, -.4), kasa=.8))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=x, y=1680, b=1.25, poz="dur", duygu="saskin", bak=(0, -.8), kasa=.9)), (.35, dict(poz="kork"))], faz=1, bas=egil * .6)
    ak = 1 + .22 * math.exp(-5 * max(0, t - .4)) * sin(max(0, t - .4) * 26)  # akordeon gibi esner
    c.save()
    c.translate(x + 120 * egil, ara(500, y0 + 40, q * q))
    c.rotate(egil * .7)
    for i in range(4):
        kat(c, lambda c: kutu(c, -135, -18 - i * 17 * ak, 270, 18, 4), ("#f6e3bd", "#e8cf9f")[i % 2], 4)
    d.kucuk_ev("#8d6cc0", k=2.6).koy(c, 0, -58 * ak, 0, 2.1, 1.6 * ak)
    c.restore()


def ac(c, t, D, T):
    s6, s7 = by("s06"), by("s07")
    P = s7 - .45
    dik = lambda i: yay(t - P - .16 * i, 11, 6.5)
    kasaba(c, t + 6, dik, 1.0)
    cek = gecis(t, P - .2, P + .1)
    for s in (-1, 1):
        cizgi(c, [(540 + s * 130, 1500), (540 + s * 330, 1440 - 40 * cek), (540 + s * (520 + 60 * cek), 1300)], 10, "#fdf6e6")
    oyna(B, c, t, T, "defne", [(0, dict(x=540, y=1700, b=1.05, poz="dur", bak=(0, -.4))), (.1, dict(poz="sasir")), (P - .2, dict(poz=((1.75, .1), (-1.75, -.1)), bak=(0, -.8)))])
    oyna(B, c, t, T, "pitir", [(0, dict(x=170, y=1760, bak=(.6, -.3))), (P + .3, dict(poz="sevin", bak=(.4, -.8), zip=24))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=900, y=1770, bak=(-.6, -.3))), (P + .5, dict(poz="sevin", bak=(-.4, -.8), zip=20))], faz=1)
    for i, (xx, yy, b, r) in enumerate(EV):
        u = t - P - .16 * i
        if 0 < u < .5:
            d.yaprak("#ffd23f", 1.4, 1).koy(c, xx - 60, yy - 200 - 120 * u, u * 6, 1.2, al=1 - u * 2)
            d.yaprak("#fdf6e6", 1.4, 1).koy(c, xx + 60, yy - 180 - 150 * u, -u * 6, 1.0, al=1 - u * 2)


def dongu(c, t, D, T):
    s8, s9 = by("s08"), by("s09")
    P = B.son("s08") + .30
    dus = lambda i: 1 - sinir((t - P - .03 * i) / .16) ** 2
    sars = 16 * math.exp(-8 * (t - P - .2)) * sin((t - P - .2) * 46) if t > P + .2 else 0
    kasaba(c, t + 9, dus, 1.0, 540, 960 + sars)
    ufle = gecis(t, P - .5, P - .3) * (1 - gecis(t, P + .1, P + .25))
    for i in (150, 540, 930):
        toz(c, t - P - .15, i, 1230, 120)
    oyna(B, c, t, T, "mavi", [(0, dict(x=640, y=1690, b=1.1, poz="dur", bak=(0, 0))), (P - .5, dict(goz=.9, agiz=.55, duygu="saskin", bas=-.12)), (P + .1, dict(goz=0, agiz=0, poz="kork", bak=(.2, -.6), kasa=.9, bas=0, duygu="uzgun"))], faz=1)
    for i in range(5):
        u = ((t - P + .5) * 2.2 + i / 5) % 1
        if ufle > .05:
            d.bulut("#ffffff", ip=False, k=.7).koy(c, 640 - 60 * i * u, 1380 - 330 * u, 0, .2 + .45 * u, al=ufle * (1 - u))
    oyna(B, c, t, T, "pitir", [(0, dict(x=240, y=1710, bak=(.6, 0))), (P + .1, dict(poz="sasir", duygu="saskin", kasa=.9, bak=(.8, -.1)))])


ISLER = dict(yat=yat, kaldir=kaldir, sapka=sapka, ac=ac, dongu=dongu)


def ciz(c, T):
    B.ciz(c, T, ISLER, {"ac"})
