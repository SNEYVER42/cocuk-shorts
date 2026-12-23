"""B25 Pıtır Mavi Oldu, Mavi Turuncu!"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2] / "motor"))
from ortak import *  # noqa: E402,F403

B = Bolum(__file__, [
    ("renk", .45, [("s01", .15), ("s02", .35)]),
    ("taklit", .30, [("s03", .45), ("s04", .45)]),
    ("koyun", .40, [("s05", .55)]),
    ("defne", .75, [("s06", .55), ("s07", .40)]),
    ("dongu", .75, [("s08", .65)]),
])
TOPLAM, by = B.toplam, B.by
MP = "#4c79d8"  # Pıtır'ın yeni rengi
TM = "#f2843c"


def P_(c, t, T, k, **kw):
    boyan(c, lambda: oyna(B, c, t, T, "pitir", k, **kw), MP)


def M_(c, t, T, k, **kw):
    boyan(c, lambda: oyna(B, c, t, T, "mavi", k, faz=1, **kw), TM, ac=.35)


def renk_(c, t, D, T):
    s1, s2 = by("s01"), by("s02")
    m.cayir(c, t, 1.0 + .03 * gecis(t, 0, D))
    q = t > .22
    k1 = [(0, dict(x=300, y=1680, bak=(0, .8), b=1.05)), (.25, dict(poz="tasi" if False else "sasir", duygu="saskin", kasa=.9, bak=(-.3, .7))), (s2, dict(bak=(.8, 0)))]
    k2 = [(0, dict(x=780, y=1710, bak=(-.6, 0), b=1.1)), (.25, dict(poz="sasir", duygu="saskin", kasa=.9)), (s2 - .1, dict(poz="kork", bak=(0, .8)))]
    if q:
        P_(c, t, T, k1)
        M_(c, t, T, k2)
    else:
        oyna(B, c, t, T, "pitir", k1)
        oyna(B, c, t, T, "mavi", k2, faz=1)
    konfeti(c, t - .2, 300, 1350, 14, .7, (MP, "#a9c4f5"))
    konfeti(c, t - .2, 780, 1420, 14, .7, (TM, "#ffd23f"))
    baslik(c, t, "Pıtır mavi,", "MAVİ TURUNCU!", b2=112)


def taklit(c, t, D, T):
    s3, s4 = by("s03"), by("s04")
    m.boyama(c, t, 1.0)
    M_(c, t, T, [(0, dict(x=730, y=1700, b=1.15, poz="bel")), (s3 + .3, dict(poz="sevin", zip=130, bak=(0, -.4))), (s4, dict(zip=60))])
    P_(c, t, T, [(0, dict(x=290, y=1710, bak=(.7, -.2))), (s4 - .1, dict(poz="kork", duygu="uzgun", titre=5, kasa=.9, bak=(0, 0)))])
    on_cali(c, t)


def koyun(c, t, D, T):
    s = by("s05")
    m.cayir(c, t + 5, 1.05)
    boyan(c, lambda: hayv(B, c, t, T, "koyun", [(0, dict(x=1200, y=1600, b=1.7, bak=(-.5, 0))), (.02, dict(x=600, s=.5)), (s, dict(bak=(0, .8)))]), "#5cab4a", True)
    P_(c, t, T, [(0, dict(x=170, y=1770, b=.95, bak=(.8, -.2), poz="sasir", duygu="saskin", kasa=.7))])
    M_(c, t, T, [(0, dict(x=930, y=1790, b=.95, bak=(-.8, -.2), duygu="saskin", kasa=.7)), (s + .5, dict(poz="tut", duygu="gul"))])


def pencere(c, t, T, kagitlar, cek):
    """Defne'nin önündeki küçük sahne kutusu: içinde kuklalar, önünde renkli şeffaf kağıtlar."""
    kat(c, lambda c: kutu(c, 90, 1010, 900, 640, 20), "#8a5a34", 10)
    c.save()
    c.rectangle(120, 1040, 840, 580)
    c.clip()
    c.save()
    c.translate(540, 1330)
    c.scale(.62, .62)
    c.translate(-540, -1400)
    m.cayir(c, t, 1.0)
    renkli = cek < .5
    (P_ if renkli else lambda c, t, T, k: oyna(B, c, t, T, "pitir", k))(c, t, T, [(0, dict(x=290, y=1700, bak=(0, -.9), poz="sasir"))])
    (M_ if renkli else lambda c, t, T, k: oyna(B, c, t, T, "mavi", k, faz=1))(c, t, T, [(0, dict(x=800, y=1710, bak=(0, -.9), b=1.1)), (by("s07") - .1, dict(poz="sevin", zip=24))])
    c.restore()
    for i, r in enumerate(kagitlar):
        x = 130 + i * 420 + cek * (900 if i else -900)
        c.rectangle(x, 1040, 410, 580)
        c.set_source_rgba(*renk(r, .38))
        c.fill()
    c.restore()


def defne_(c, t, D, T):
    s6, s7 = by("s06"), by("s07")
    m.atolye(c, t, 1.0)
    cek = gecis(t, B.son("s06") + .1, B.son("s06") + .5)
    oyna(B, c, t, T, "defne", [(0, dict(x=540, y=1520, b=1.6, bak=(0, .8), duygu="saskin")), (s6, dict(bak=(0, .3), duygu="gul", poz="sasir"))], golge=False)
    pencere(c, t, T, ("#4c79d8", "#f2843c"), cek)
    for s, r in ((-1, "#4c79d8"), (1, "#f2843c")):  # kenara çekilen kağıtlar
        if cek > 0:
            c.save()
            c.translate(540 + s * ara(210, 620, cek), 1330)
            c.rotate(s * .2 * cek)
            c.rectangle(-190, -280, 380, 560)
            c.set_source_rgba(*renk(r, .45 * (1 - gecis(cek, .8, 1))))
            c.fill()
            c.restore()


def dongu(c, t, D, T):
    s = by("s08")
    m.cayir(c, t + 9, 1.0)
    oyna(B, c, t, T, "pitir", [(0, dict(x=300, y=1690, bak=(.6, 0))), (.4, dict(poz="kork", duygu="saskin", kasa=.9, bak=(0, -.6)))])
    oyna(B, c, t, T, "mavi", [(0, dict(x=640, y=1740, bak=(-.6, 0))), (.4, dict(poz="kork", duygu="saskin", kasa=.9, bak=(0, -.6)))], faz=1)
    hayv(B, c, t, T, "koyun", [(0, dict(x=920, y=1650, b=1.0, bak=(-.6, 0))), (.4, dict(bak=(0, -.6), agiz=.4))])
    x = ara(-1200, 0, yumusak(sinir(t / .5)))  # kırmızı şeffaf kağıt kayarak örter
    c.save()
    import cairocffi as cairo
    c.rectangle(x, 0, 1100, 1920)
    c.set_operator(cairo.OPERATOR_MULTIPLY)
    c.set_source_rgba(1, .42, .40, 1)
    c.fill()
    c.restore()


ISLER = dict(renk=renk_, taklit=taklit, koyun=koyun, defne=defne_, dongu=dongu)


def ciz(c, T):
    B.ciz(c, T, ISLER, {"taklit"})
