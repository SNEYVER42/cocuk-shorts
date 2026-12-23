"""B04 Mavi'nin Sırtına Her Şey Yapıştı! Yapışkan kağıt yüzünden kasabanın eşyaları Mavi'nin sırtında toplanır."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2] / "motor"))
import dunya as d  # noqa: E402
from kagit import H, W, ara, elips, gecis, renk, sinir, yay, yazi_parca, yumusak  # noqa: E402
from kuklalar import defne, hayvan, mavi, pitir  # noqa: E402
from sahne import Bolum, kam, kirp, yer_golge, zipla  # noqa: E402

B = Bolum(__file__, [
    ("yuru", 2.0, [("s01", .25)]),
    ("don", .35, [("s02", .75)]),
    ("ruzgar", .15, [("a1", .10), ("a2", .10), ("a3", .15)]),
    ("yuvar", .55, [("s03", .95)]),
    ("meydan", .95, [("s04", .12), ("s05", .22), ("s06", .30)]),
    ("dagit", .75, [("a4", .60)]),
    ("dongu", 1.25, [("s01'", .55)]),
])
TOPLAM, by, ses = B.toplam, B.by, B.ses
GUZ = [("#d8a83a", "#e6c25a", "#c98f2c"), ("#c2643a", "#d9773a", "#b4552f"), ("#8a9a4e", "#a5b35e", "#6f8a46")]
# (eşya, açı (0 yukarı, + sağ), uzaklık, dönüş, boy); uzaklık Mavi'nin sırt merkezinden
SIRT = [("yapiskan", .62, 205, .3, .95), ("yaprak", -.75, 215, -.6, 2.4), ("sapka", .05, 268, .10, .95), ("ucurtma", 1.25, 262, .7, .95), ("atki", -1.35, 235, .25, 1.0), ("semsiye", -.38, 285, -.35, 1.0),
        ("kurdele", .98, 265, .3, .85), ("corap", 1.75, 240, 1.3, .95), ("balon", .36, 330, .25, 1.05), ("mektup", -1.85, 235, -.5, .95)]


def esya_koy(c, ad, x, y, r, b):
    (d.yaprak("#d8773a", 2.4, 1) if ad == "yaprak" else d.esya(ad, k=1.25)).koy(c, x, y, r, b)


def yuklu_mavi(c, x, y, b, n, t, don=1.0, gel=None, sal=.0, **kw):
    """n: sırttaki eşya sayısı (kesirli: sonuncusu yapışırken büyüyüp oturur). don: -1..1 yatay çevrilme."""
    zip_ = kw.get("zip", 0)
    c.save()
    c.translate(x, y - zip_ * b)
    c.scale(b, b)
    c.rotate(kw.get("egim", 0))
    c.translate(0, -236)
    for i, (ad, a, q, r, bb) in enumerate(SIRT):
        v = sinir(n - i)
        if v <= 0:
            continue
        otur = yay(v * .8, 13, 7) if v < 1 else 1
        uz = q + (1 - sinir(v * 3)) * 420
        s = .035 * math.sin(t * 7 + i * 2) + sal * math.sin(t * 16 + i)
        esya_koy(c, ad, math.sin(a) * uz * don, -math.cos(a) * uz, (r + s) * (1 if don >= 0 else -1), bb * (.6 + .4 * otur))
    c.restore()
    mavi(c, x, y, b, **kw)


def guz_agac(c, t, liste, sal=.012, k=1.5):
    for i, (x, y, b) in enumerate(liste):
        d.agac(i + 2, GUZ[i % 3], k=k).koy(c, x, y, sal * math.sin(t * 1.5 + i), b)


def ucan(c, t, n=12, hiz=95, yan=0):
    for i in range(n):
        y = (i * 233 + hiz * t) % 2050 - 60
        x = ((i * 137) + yan * t) % 1200 - 60
        d.yaprak(("#d8a83a", "#c2643a", "#e6c25a", "#8a9a4e")[i % 4], tur=i % 2).koy(c, x + 40 * math.sin(t * 1.4 + i), y, math.sin(t * 1.8 + i) * 1.1, .95)


# ---------------- 1 ve 7: sonbahar yolu ----------------
def yol_dunya(c, t, z, kay):
    """kay: kameranın gittiği yol (px)."""
    with kam(c, z, 540, 1050, .2):
        d.gok(("#f4b56a", "#fbd99a", "#fdf0cf"), boyali=.03).koy(c, 540, 960)
        d.gunes(k=1.2).koy(c, 850, 420, t * .06, 1.2)
        d.bulut("#fff3dd", ip=False).koy(c, 260 - kay * .05, 380, 0, .95)
    with kam(c, z, 540, 1050, .5):
        d.tepe(4, "#e2a95a", w=2600).koy(c, 640 - kay * .25, 1020)
        for i, (x, b, r) in enumerate(((180, 1.1, "#c8372f"), (620, .95, "#4c79b4"), (1050, 1.1, "#3f8f8a"))):
            d.kucuk_ev(r).koy(c, x - kay * .25, 1030, 0, b)
    with kam(c, z, 540, 1050):
        guz_agac(c, t, [(30 - kay * .6, 1270, 1.6), (980 - kay * .6, 1260, 1.7), (1420 - kay * .6, 1270, 1.5)])
        d.tepe(12, "#d79a52", w=2800, dalga=16).koy(c, 740 - kay, 1290)
        for i in range(16):
            d.yaprak(("#c2643a", "#e6c25a", "#8a9a4e")[i % 3], tur=i % 2).koy(c, (i * 191) % 1900 - kay, 1400 + (i * 83) % 420, i * 1.3, .8, .5, golge=.4)


def on_cali(c, t, kay=0):
    for i, x in enumerate((20, 380, 760, 1090)):
        d.cali(i + 3, ("#c2643a", "#d8a83a"), k=1.4).koy(c, x - kay * .3, 1985, .02 * math.sin(t * 2 + i), 1.35)


def yuru(c, t, D, T):
    s = by("s01")
    z = 1.0 + .06 * gecis(t, s - .3, s + .2)
    kay = 150 * sinir(t / (s - .1))
    dur = gecis(t, s - .35, s - .15)
    yol_dunya(c, t, z, kay)
    ucan(c, t, 8)
    with kam(c, z, 540, 1050):
        # Defne ve havada kalan yapışkan kağıtlar
        dx = 915 - kay * .2
        yer_golge(c, dx, 1450, 120)
        defne(c, dx, 1445, .92, bas=.05 * math.sin(t * 3), bak=(-.8, .1), kol1=(1.5, .5), kol2=(-.3, -.6), kirp=kirp(t, .8), duygu="saskin" if .35 < t < 1.4 else "gul", kasa=.4)
        ad = math.sin(t * 11.4) * .5 * (1 - dur)
        n = 1 + sum(gecis(t, a, a + .30) for a in (.42, .98, 1.54))
        vur = sum(math.exp(-9 * (t - a - .1)) * math.sin((t - a - .1) * 30) for a in (.42, .98, 1.54) if t > a + .1)
        mx = 560
        yer_golge(c, mx, 1602, 150)
        yuklu_mavi(c, mx, 1600, 1.12, n, t, bas=.05 * math.sin(t * 5.7) + .06 * vur, bak=(ara(.7, -.9, dur), ara(0, -.2, dur)), duygu="gul", kol1=.35 + ad, kol2=-.35 + ad, bacak=(ad, -ad), zip=9 * abs(math.sin(t * 11.4)) * (1 - dur), kirp=kirp(t, 1.5), agiz=0, k=1.15)
        px = ara(-200, 190, gecis(t, .9, 1.7))
        pk = math.sin(t * 13) * .5 * (1 - gecis(t, 1.6, 1.8))
        yer_golge(c, px, 1682, 160)
        pitir(c, px, 1680, 1.0, bas=.06, agiz=ses("pitir", T), duygu="saskin", bak=(.9, -.25), kasa=.8, kol1=(.5, 1.4), kol2=(ara(-.3, -1.5, dur), ara(-.2, -.5, dur)), bacak=(pk, -pk), kirp=kirp(t, 2.0), kuyruk=.12 * math.sin(t * 5))
    on_cali(c, t, kay)
    sol = 1 - gecis(t, 2.2, 2.45)
    if sol > 0:
        q = 1 + .05 * math.sin(min(t, .6) / .6 * math.pi)
        yazi_parca("Mavi'nin sırtına", 98, "#fff6dc").koy(c, 540, 320, -.03, q, al=sol)
        yazi_parca("NE YAPIŞTI?", 128, "#ffd23f").koy(c, 540, 440, -.03, q, al=sol)


# ---------------- 2: döner, bulamaz ----------------
def don(c, t, D, T):
    s = by("s02")
    d.gok(("#f7c98a", "#fbe0ac", "#fdf3d8"), boyali=.085).koy(c, 540, 960)
    e = B.son("s02")
    u = sinir((t - e + .05) / .75)
    a = math.pi * 4 * yumusak(u)                 # iki tur
    with kam(c, 1.0 + .04 * gecis(t, 0, D), 540, 1050):
        d.isin(20, "#fff3c4", 5).koy(c, 540, 1000, t * .12, 1.0, al=.55)
        guz_agac(c, t, [(60, 1330, 1.6), (1030, 1330, 1.7)])
        d.tepe(9, "#cf9d55", boyali=.1, dalga=20).koy(c, 540, 1340)
        ucan(c, t, 8)
        yer_golge(c, 540, 1602, 230)
        yuk = gecis(t, s, s + .25)
        sin_ = math.sin(t * 7) * (1 - sinir(u * 5))
        yuklu_mavi(c, 540, 1600, 1.5, 4, t, don=math.cos(a), sal=.05 * (0 < u < 1), yon=1 if math.cos(a) >= 0 else -1, k=1.5, bas=.16 * sin_ * yuk, agiz=ses("mavi", T), duygu="saskin", bak=(.95 * sin_, -.5), kasa=.6, kol1=.8, kol2=-.8, kirp=kirp(t, 2.3), zip=26 * abs(math.sin(a)))
        if 0 < u < 1:
            c.set_line_width(12)
            c.set_line_cap(1)
            for i, (rx, y) in enumerate(((330, 1180), (380, 1330), (300, 1480))):
                c.save()
                c.translate(540, y)
                c.scale(1, .22)
                c.new_sub_path()
                c.arc(0, 0, rx, a + i, a + i + 1.7)
                c.restore()
                c.set_source_rgba(1, 1, 1, .8 * math.sin(math.pi * u))
                c.stroke()


# ---------------- 3: rüzgâr eşyaları getirir ----------------
def ruzgar(c, t, D, T):
    egim = .13 * gecis(t, 0, .3) + .02 * math.sin(t * 21)
    with kam(c, 1.02, 540, 1000, .3):
        d.gok(("#8d9fc4", "#c4c3cf", "#f0d9b4"), boyali=.05).koy(c, 540, 960)
        for i in range(3):
            d.bulut("#e9e6ee", ip=False).koy(c, (200 + i * 420 + 330 * t) % 1500 - 200, 300 + 110 * (i % 2), 0, .9)
        d.tepe(4, "#c99f5f").koy(c, 540, 1060)
        for x, r in ((250, "#c8372f"), (560, "#e9a93c"), (850, "#4c79b4")):
            d.kucuk_ev(r).koy(c, x, 1080, 0, 1.0)
    with kam(c, 1.02, 540, 1000):
        for i, (x, y, b) in enumerate(((60, 1290, 1.7), (1020, 1290, 1.7))):
            d.agac(i + 2, GUZ[i], k=1.5).koy(c, x, y, egim, b)
        d.tepe(12, "#cf9550", dalga=22).koy(c, 540, 1320)
        for i in range(9):  # rüzgâr çizgileri
            y = 420 + (i * 151) % 1150
            x = ((i * 347) + 2100 * t) % 1900 - 500
            c.set_line_width(9 - i % 3 * 2)
            c.set_line_cap(1)
            c.set_source_rgba(1, 1, 1, .62)
            c.move_to(x, y)
            c.curve_to(x + 120, y - 26, x + 230, y + 26, x + 360, y)
            if i % 3 == 0:
                c.curve_to(x + 440, y - 20, x + 430, y - 84, x + 376, y - 66)
            c.stroke()
        n = 4 + 6 * sinir((t - by("a2")) / (D - by("a2") - .5))
        ucan(c, t, 14, 260, 1300)
        yer_golge(c, 500, 1602, 180)
        yuklu_mavi(c, 500, 1600, 1.2, n, t, sal=.10, egim=.07 * gecis(t, .1, .5) + .02 * math.sin(t * 24), bas=.10, duygu="saskin", agiz=ses("mavi", T), bak=(.6, -.6), kasa=.95, kol1=1.3 + .3 * math.sin(t * 25), kol2=-1.8 + .3 * math.sin(t * 25), k=1.2, titre=3 * math.sin(t * 40))
        yer_golge(c, 900, 1722, 130)
        pitir(c, 905, 1720, .86, egim=.10, bas=.10, duygu="saskin", agiz=ses("pitir", T), bak=(-.8, -.3), kasa=.8, kol1=(2.4, -.9), kol2=(-1.2, -.4), kuyruk=-.8 + .2 * math.sin(t * 25), kirp=0)


# ---------------- 4: dev yumak yuvarlanır ----------------
def yumak(c, x, y, b, r, t, agiz=0, duygu="saskin", don=None, ek=1.0, bak=(0, 0), kasa=.9, kirp_=0):
    """Eşyalardan dev top; ortasında Mavi'nin yüzü. Merkez (x,y). ek: eşyaların kaçta kaçı duruyor."""
    c.save()
    c.translate(x, y)
    c.scale(b, b)
    c.save()
    c.rotate(r)
    for halka, (q, m, bb) in enumerate(((300, 13, 1.12), (205, 9, 1.05))):
        for i in range(m):
            j = (i * 7 + halka * 3) % len(SIRT)
            if (i * 5 + halka * 2) % m >= ek * m:
                continue
            a = 2 * math.pi * i / m + halka * .3
            esya_koy(c, SIRT[j][0], math.sin(a) * q, -math.cos(a) * q, a + (.5 if i % 2 else -.4), bb * (1 if SIRT[j][0] != "yaprak" else 2.2))
    c.restore()
    c.rotate(r if don is None else don)
    mavi(c, 0, 215, .95, k=1.1, bas=0, agiz=agiz, duygu=duygu, bak=bak, kasa=kasa, kol1=2.2 + .3 * math.sin(t * 22), kol2=-2.2 + .3 * math.sin(t * 22), kirp=kirp_, bacak=(.5 + .4 * math.sin(t * 20), -.5 + .4 * math.sin(t * 20)))
    c.restore()


def yuvar(c, t, D, T):
    eg = .20
    with kam(c, 1.0, 540, 960, .2):
        d.gok(("#5fa9d6", "#a9d4e4", "#ffe2b0"), boyali=.085).koy(c, 540, 960)
        d.isin(22, "#ffffff", 7).koy(c, 540, 1000, 0, 1.0, al=.35)
    c.save()
    c.translate(540, 1000)
    c.rotate(eg)
    c.translate(-540, -1000)
    kay = 1500 * t
    for i in range(5):
        x = (i * 420 - kay * .45) % 2100 - 420
        d.agac(i + 2, GUZ[i % 3], boyali=.1, k=1.3).koy(c, x, 1290, -eg, 1.3)
    d.tepe(12, "#c88f4b", w=2400, dalga=4, boyali=.1).koy(c, 540, 1330)
    for i in range(8):
        x = (i * 300 - kay) % 2400 - 500
        d.cali(i + 1, ("#c2643a", "#d8a83a", "#8a9a4e"), boyali=.1).koy(c, x, 1420 + 60 * (i % 2), 0, .8)
    c.restore()
    zz = 46 * abs(math.sin(t * 9.5))
    sars = 5 * math.sin(t * 47)
    x = ara(330, 600, sinir(t / D))
    bx, by_ = x + sars, 1010 + (x - 540) * math.tan(eg) - zz
    yer_golge(c, x - 40, 1420 + (x - 540) * math.tan(eg), 300)
    yumak(c, bx, by_, 1.0, t * 8.2, t, agiz=max(ses("mavi", T), .3), don=t * 8.2 if t < .45 or t > B.son("s03") else .20 * math.sin(t * 13), bak=(.4 * math.sin(t * 20), -.3))
    for i in range(6):  # toz
        u = (t * 2.2 + i / 6) % 1
        d.bulut("#f3ead2", ip=False, k=.6).koy(c, x - 200 - 330 * u, 1400 - 110 * u - 40 * (i % 2), 0, .35 + .55 * u, al=.9 * (1 - u))
    ucan(c, t, 10, 60, -1500)


# ---------------- 5 ve 6: meydan ----------------
def meydan_dunya(c, t, z, y=1000):
    with kam(c, z, 540, y, .25):
        d.gok(("#8fd3e8", "#cdebea", "#fdf3d8")).koy(c, 540, 960)
        d.gunes(True, 13).koy(c, 880, 330, t * .05)
        d.bulut(cikartma=12, ip=False).koy(c, 260 + t * 8, 360)
    with kam(c, z, 540, y, .6):
        d.tepe(4, "#9fd184", cikartma=12).koy(c, 540, 1010)
        for x, yy, b, r in ((110, 1060, 1.9, "#4c79b4"), (420, 1020, 1.5, "#c8372f"), (690, 1030, 1.6, "#e9a93c"), (990, 1060, 1.9, "#3f8f8a")):
            d.kucuk_ev(r, cikartma=11, k=1.5).koy(c, x, yy, 0, b)
    with kam(c, z, 540, y):
        d.tepe(12, "#ecd9ad", dalga=8).koy(c, 540, 1180)
        for i in range(26):
            elips(c, (i * 197) % 1080, 1240 + (i * 61) % 640, 46, 15)
            c.set_source_rgba(*renk("#d8bf8a", .65))
            c.fill()


def meydan(c, t, D, T):
    s4, s5, s6 = by("s04"), by("s05"), by("s06")
    P = .42
    dus = ara(-900, 0, sinir(t / P) ** 2)
    ez = math.exp(-7 * (t - P)) * math.cos((t - P) * 17) if t > P else 0
    sars = 16 * math.exp(-8 * (t - P)) * math.sin((t - P) * 46) if t > P else 0
    z = 1.0 + .05 * gecis(t, s4 - .2, s6)
    meydan_dunya(c, t, z, 1000 + sars)
    with kam(c, z, 540, 1000 + sars):
        yer_golge(c, 540, 1500, 340, 50, .32)
        c.save()
        c.translate(540, 1490 + dus)
        c.scale(1 + .16 * ez, 1 - .16 * ez)
        bas_ = math.exp(-1.6 * max(0, t - P))
        yumak(c, 0, -330, 1.0, .12 * math.sin(t * 5) * bas_ + 2.1, t if t < P else 0, duygu="saskin" if t < s6 else "gul", don=.10 * math.sin(t * 6) * bas_, agiz=.2 * (t < P + .5), bak=(ara(.8 * math.sin(t * 9) * bas_, (-.8 if t < s5 else .8), gecis(t, s4, s4 + .1)) if t < s6 else -.3, .2 * (t > s4)), kasa=.5, kirp_=kirp(t, .3))
        c.restore()
        u = t - P
        if 0 < u < .7:
            for i in range(8):
                s = -1 if i % 2 else 1
                d.bulut("#fdf6e6", ip=False, k=.7).koy(c, 540 + s * (240 + 420 * u + 40 * i), 1480 - 30 * i * u, 0, .5 + .6 * u, al=1 - u / .7)
        if 0 < u < .55:
            yazi_parca("POF!", 200, "#ffd23f", k=1.1).koy(c, 540, 440, -.08, yay(u, 13, 7) * (1 - gecis(u, .42, .55)) + .001)
        # halk
        kx = ara(-200, 165, gecis(t, .55, .95))
        yer_golge(c, kx, 1652, 130)
        hayvan(c, "koyun", kx, 1650, 1.25, yon=-1, k=1.3, zip=zipla(t, s4, 4, .28, 40) + 14 * abs(math.sin(t * 13)) * (t < .95), agiz=ses("koyun", T), bak=(-.7, -.5), kirp=kirp(t, 1.0))
        tx = ara(1300, 935, gecis(t, .75, 1.15))
        yer_golge(c, tx, 1662, 110)
        hayvan(c, "tavuk", tx, 1660, 1.2, k=1.25, zip=zipla(t, s5, 6, .25, 44) + 14 * abs(math.sin(t * 13)) * (t < 1.15), agiz=ses("tavuk", T), bak=(-.7, -.5), kirp=kirp(t, 1.9))
        gel = gecis(t, s6 - .35, s6)
        if gel > 0:
            px = ara(1300, 660, gel)
            pitir(c, px, 1810, .82, bas=-.05 + .04 * math.sin(t * 6), agiz=ses("pitir", T), bak=(-.3, -.8), kasa=.4, kol1=(1.6 + .2 * math.sin(t * 9), .5), kol2=(-1.3, -.8), kirp=kirp(t, .4), kuyruk=.2 * math.sin(t * 9), zip=14 * abs(math.sin(t * 9)))


def dagit(c, t, D, T):
    z = 1.05 - .02 * gecis(t, 0, D)
    meydan_dunya(c, t + 5, z)
    with kam(c, z, 540, 1000):
        q = gecis(t, .05, .75)
        yer_golge(c, 540, 1500, ara(340, 190, q), 40, .3)
        gurur = gecis(t, .7, .95)
        zp = zipla(t, .85, 2, .32, 60)
        mavi(c, 540, 1490, ara(1.12, 1.3, q), k=1.35, bas=.05 * math.sin(t * 8), duygu="gul", agiz=max(ses("mavi", T), .25 * (t > B.son("a4"))), bak=(0, -.2), kol1=ara(2.0, .95, gurur), kol2=ara(-2.0, -.95, gurur), kirp=1.05 * (B.son("a4") - .1 < t < B.son("a4") + .4), zip=zp)
        # eşyalar sahiplerine uçar
        HEDEF = dict(atki=(170, 1440), sapka=(905, 1395), ucurtma=(1010, 1180), kurdele=(90, 1210), semsiye=(330, 1290), corap=(1000, 1330), balon=(150, 1050), mektup=(830, 1240), yaprak=(600, 420))
        for i, (ad, a, m, r, b) in enumerate(SIRT):
            if ad == "yapiskan":
                esya_koy(c, ad, 540 + 178 * ara(1.2, 1.55, q), ara(1100, 1040, q) - zp, .3 + .05 * math.sin(t * 8), .95)
                continue
            u = yumusak(sinir((t - .03 * i) / .6))
            hx, hy = HEDEF[ad]
            x0, y0 = 540 + math.sin(a) * 310, 1160 - math.cos(a) * 310
            if ad in ("atki", "sapka") and u >= 1:
                continue
            al = 1 - gecis(t, .75, .95) if ad not in ("balon", "ucurtma") else 1
            esya_koy(c, ad, ara(x0, hx, u), ara(y0, hy, u) - 300 * math.sin(math.pi * u) - (30 * math.sin(t * 5) if ad in ("balon", "ucurtma") else 0), r + 6 * u * (1 - u), b * ara(1.1, .95, u)) if al > .02 else None
        sev = lambda f: 30 * abs(math.sin(t * 9 + f)) * (t > .6)

        def atkili(c):
            if t > .58:
                d.esya("atki", k=1.3).koy(c, 6, 6, 0, .62)

        def sapkali(c):
            if t > .63:
                d.esya("sapka", k=1.3).koy(c, 0, -138, -.08, .72)
        yer_golge(c, 165, 1652, 130)
        hayvan(c, "koyun", 165, 1650, 1.25, yon=-1, k=1.3, zip=sev(0), agiz=.5 * (t > .6), bak=(-.6, -.2), kirp=1.05 * (1.0 < t < 1.3), ustune=atkili)
        yer_golge(c, 935, 1662, 110)
        hayvan(c, "tavuk", 935, 1660, 1.2, k=1.25, zip=sev(1), agiz=.5 * (t > .6), bak=(-.6, -.2), kirp=kirp(t, .4), ustune=sapkali)
        el = .35 * math.sin(t * 24)
        pitir(c, 660, 1810, .82, bas=.05 * math.sin(t * 8), agiz=.4, bak=(-.3, -.8), kol1=(1.0 + el, 1.3), kol2=(-1.0 - el, -1.3), kuyruk=.25 * math.sin(t * 12), zip=sev(2) * .6)
        for i in range(26):  # konfeti
            u = t - .55 - i * .012
            if u > 0:
                a = -math.pi * (.08 + .84 * ((i * 7) % 26) / 25)
                m = (420 + 70 * ((i * 5) % 6)) * (1 - math.exp(-2.6 * u))
                d.yaprak(("#e8505b", "#ffd23f", "#fdf6e6", "#5fb3b4")[i % 4], 1.4, i % 2).koy(c, 540 + math.cos(a) * m, 1050 + math.sin(a) * m + 210 * u * u, u * (i % 5 - 2) * 2.4, .9)


def dongu(c, t, D, T):
    s = by("s01'")
    kay = 150 * sinir(t / (s + .4))
    yol_dunya(c, t + 3, 1.0, kay)
    ucan(c, t + 3, 8)
    dur = gecis(t, s - .2, s)
    with kam(c, 1.0, 540, 1050):
        ad = math.sin(t * 11.4) * .5 * (1 - dur)
        n = 1 + gecis(t, .72, 1.02)
        mx = 560
        yer_golge(c, mx, 1602, 150)
        yuklu_mavi(c, mx, 1600, 1.12, n, t, bas=.05 * math.sin(t * 5.7), bak=(.7, 0), duygu="gul", kol1=.35 + ad, kol2=-.35 + ad, bacak=(ad, -ad), zip=9 * abs(math.sin(t * 11.4)) * (1 - dur), kirp=kirp(t, 1.0), k=1.15)
        px = 190
        pk = math.sin(t * 11.4 + 1) * .45 * (1 - dur)
        yer_golge(c, px, 1682, 160)
        pitir(c, px, 1680, 1.0, bas=ara(.03 * math.sin(t * 6), .08, dur), agiz=ses("pitir", T), duygu="saskin" if t > .95 else "gul", bak=(ara(.4, .9, gecis(t, .85, 1.05)), ara(0, -.3, dur)), kasa=.9 * gecis(t, .85, 1.05), kol1=(.35 + pk, .3 + 1.1 * dur), kol2=(-.35 + pk - 1.0 * dur, -.3), bacak=(pk, -pk),
              kirp=kirp(t, 2.3), kuyruk=.14 * math.sin(t * 7), zip=8 * abs(math.sin(t * 11.4 + 1)) * (1 - dur))
    on_cali(c, t, kay)


ISLER = dict(yuru=yuru, don=don, ruzgar=ruzgar, yuvar=yuvar, meydan=meydan, dagit=dagit, dongu=dongu)


def ciz(c, T):
    B.ciz(c, T, ISLER, {"don", "dongu"})
