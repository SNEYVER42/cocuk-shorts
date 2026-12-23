"""B03 Pıtır'ın Gölgesi Nereye Kaçtı? Gölge koyu bir kağıttır: katlanır, kurbağa, uçak, kuş olur."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[2] / "motor"))
import dunya as d  # noqa: E402
from kagit import H, W, ara, boya, elips, gecis, renk, sinir, yay, yazi_parca, yumusak  # noqa: E402
from kuklalar import mavi, pitir  # noqa: E402
from sahne import Bolum, kam, kirp, siluet, yer_golge, zipla  # noqa: E402

B = Bolum(__file__, [
    ("duvar", .85, [("s01", .50)]),
    ("sarilma", .55, [("s02", .55)]),
    ("park", .90, [("a1", .08), ("s03", .15), ("a2", .30)]),
    ("kus", .30, [("a3", .30), ("s04", .45)]),
    ("oyun", .12, [("a4", .95), ("s05", .30)]),
    ("kacis", .95, [("s06", .65)]),
])
TOPLAM, by, ses = B.toplam, B.by, B.ses
GUZ = [("#d8a83a", "#e6c25a", "#c98f2c"), ("#c2643a", "#d9773a", "#b4552f")]


def canli_golge(c, kim, x, y, b=1.0, yon=1, al=.86, bak=(0, 0), dil=0.0, gul=1.0, k=1.0, kirp_=0, **kw):
    """Kuklanın gölgesi, kendi gözleri ve gülüşüyle."""
    f = pitir if kim == "pitir" else mavi
    siluet(c, lambda c: f(c, x, y, b, yon, k, **kw), al=al)
    c.save()
    c.translate(x, y)
    c.scale(b * yon, b)
    c.translate(0, -kw.get("zip", 0))
    c.rotate(kw.get("egim", 0))
    c.translate(0, -350 if kim == "pitir" else -208)
    c.rotate(kw.get("bas", 0))
    gx, gy, q, my = (68, -128, 30, -52) if kim == "pitir" else (54, -108, 24, -44)
    for s in (-1, 1):
        if kirp_ > .8:
            c.set_line_width(6)
            c.set_source_rgba(1, 1, 1, .95)
            c.new_sub_path()
            c.arc(s * gx, gy, q * .7, .2, math.pi - .2)
            c.stroke()
            continue
        elips(c, s * gx, gy, q, q * 1.1)
        boya(c, "#fdfaf0")
        elips(c, s * gx + bak[0] * 9, gy + bak[1] * 9, q * .52, q * .58)
        boya(c, "#2b2540")
    c.set_line_width(7)
    c.set_line_cap(1)
    c.set_source_rgba(1, 1, .96, .95)
    c.move_to(-26, my)
    c.curve_to(-12, my + 18 * gul, 12, my + 18 * gul, 26, my)
    c.stroke()
    if dil > .02:
        c.save()
        c.translate(6, my + 12)
        c.scale(1, dil)
        c.new_path()
        c.move_to(-15, 0)
        c.curve_to(-17, 46, 17, 46, 15, 0)
        c.close_path()
        boya(c, "#f27a93")
        c.restore()
    c.restore()


def origami(c, ad, x, y, r=0, b=1.0, kat_=1.0, yon=1):
    """kat_: katlanma anında 0'a iner."""
    d.golge_sekil(ad, k=1.3).koy(c, x, y, r, b * yon * max(.04, kat_), b * (1.12 - .12 * kat_))


# ---------------- 1 ve 6: kasaba duvarı ----------------
def sokak(c, t, z, y=980):
    with kam(c, z, 540, y, .3):
        d.gok(("#8fd3e8", "#cdebea", "#fdf3d8")).koy(c, 540, 960)
        d.gunes(True, 13).koy(c, 160, 330, t * .05)
        d.bulut(cikartma=12, ip=False).koy(c, 700 + t * 9, 270)
    with kam(c, z, 540, y, .6):
        for x, yy, b, r in ((130, 640, 1.5, "#4c79b4"), (930, 640, 1.7, "#e9a93c")):
            d.kucuk_ev(r, cikartma=11, k=1.4).koy(c, x, yy, 0, b)
        d.agac(2, cikartma=11, k=1.1).koy(c, 540, 680, .01 * math.sin(t * 1.4), 1.0)
    with kam(c, z, 540, y):
        d.tas_duvar(h=800).koy(c, 540, 1385)
        d.tepe(12, "#e9d3a2", dalga=10).koy(c, 540, 1395)
        for i in range(14):
            elips(c, 60 + (i * 173) % 1000, 1470 + (i * 97) % 330, 44, 13)
            c.set_source_rgba(*renk("#d3b87f", .6))
            c.fill()


def duvar(c, t, D, T):
    s = by("s01")
    z = 1.0 + .05 * gecis(t, 0, D)
    sokak(c, t, z)
    with kam(c, z, 540, 980):
        gor = gecis(t, s - .35, s - .1)
        kac = max(0, t - s - .35)
        ad = math.sin(t * 13) * .42 * (1 - gor)
        # gölge: durur, el sallar, kaçar
        gx = 745 + 620 * kac ** 1.6
        kos = math.sin(t * 22) * .7 * sinir(kac * 4)
        el = .35 * math.sin(t * 16)
        canli_golge(c, "pitir", gx, 1400, 1.12, bak=(ara(-.8, .8, sinir(kac * 4)), 0), kol1=(.4 + abs(kos), .5), kol2=(-2.5 + el, -.4 + el), bacak=(kos, -kos), egim=.14 * sinir(kac * 4), bas=.06 * math.sin(t * 8), zip=18 * abs(math.sin(t * 11)) * sinir(kac * 4),
                    kirp_=kirp(t, 2.0), kuyruk=.2 * math.sin(t * 9))
        px = ara(560, 315, sinir(t / .62))
        yer_golge(c, px, 1552, 90, 12, .14)
        zp = zipla(t, s - .1, 1, .4, 70)
        pitir(c, px, 1550, 1.0, yon=1, bas=.05 * math.sin(t * 13) * (1 - gor) + .10 * gor, agiz=ses("pitir", T), duygu="saskin" if gor > .5 else "gul", bak=(ara(-.8, .95, gor), ara(0, -.15, gor)), kasa=.8 * gor, zip=zp + 8 * abs(math.sin(t * 13)) * (1 - gor),
              kol1=(.35 + ad + .9 * gor, .3 + .6 * gor), kol2=(-.35 + ad - 1.1 * gor, -.3 - .4 * gor), bacak=(ad, -ad), kirp=kirp(t, .9), kuyruk=.15 * math.sin(t * 8))
    q = 1 + .05 * math.sin(min(t, .6) / .6 * math.pi)
    yazi_parca("Gölge nereye", 104, "#fff6dc").koy(c, 540, 330, -.03, q)
    yazi_parca("KAÇTI?", 140, "#ffd23f").koy(c, 540, 456, -.03, q)


# ---------------- 2: Mavi gölgesine sarılır ----------------
def sarilma(c, t, D, T):
    s = by("s02")
    z = 1.0 + .08 * gecis(t, 0, D)
    d.gok(("#f7c98a", "#fbe0ac", "#fdf3d8"), boyali=.03).koy(c, 540, 960)
    with kam(c, z, 560, 1050, .4):
        d.tepe(4, "#e2b56a").koy(c, 540, 1080)
        for i, (x, y, b) in enumerate(((90, 1130, 1.5), (380, 1090, 1.1), (980, 1120, 1.6))):
            d.agac(i + 2, GUZ[i % 2], k=1.5).koy(c, x, y, .012 * math.sin(t * 1.5 + i), b)
    with kam(c, z, 560, 1050):
        d.tas_duvar(h=620).koy(c, 700, 1420)
        d.tepe(12, "#cf9d55", dalga=14).koy(c, 540, 1430)
        sar = gecis(t, .10, .45)
        titre = 2.2 * math.sin(t * 36)
        gb = (.9 * math.sin(t * 2.1), -.2)
        canli_golge(c, "mavi", ara(790, 700, sar), 1440, 1.35, bak=gb, kol1=ara(.4, 1.9, sar), kol2=-.4, bas=-.06 * sar, k=1.4, gul=1.0, kirp_=kirp(t, 1.2))
        x = ara(330, 440, yumusak(sar))
        yer_golge(c, x, 1560, 90, 12, .14)
        mavi(c, x, 1556, 1.35, bas=ara(0, .16, sar), agiz=ses("mavi", T), duygu="uzgun", bak=(.8, -.1), kasa=.9, kol1=ara(.5, -1.5, sar), kol2=ara(-.5, -1.95, sar), egim=.05 * sar, titre=titre * sar, kirp=kirp(t, 2.1), k=1.4)
        for i, x in enumerate((60, 330, 760, 1010)):
            d.cali(i + 3, ("#c2643a", "#d8a83a"), k=1.4).koy(c, x, 1975, .02 * math.sin(t * 2 + i), 1.4)
    for i in range(9):
        y = (i * 233 + 95 * t) % 2050 - 60
        d.yaprak(("#d8a83a", "#c2643a", "#e6c25a")[i % 3]).koy(c, (i * 137) % 1080 + 40 * math.sin(t * 1.4 + i), y, math.sin(t * 1.8 + i), .9)


# ---------------- 3: parkta kovalamaca ----------------
def park(c, t, D, T):
    s = by("s03")
    X = by("a2") - .20  # uçağa döndüğü an
    N = round((X - .80) / .5) + .5  # kurbağanın sekiş sayısı
    with kam(c, 1.02, 540 + 30 * math.sin(t * .8), 960, .3):
        d.gok(("#5fa9d6", "#a9d4e4", "#ffe2b0"), boyali=.085).koy(c, 540, 960)
        d.gunes(boyali=.06).koy(c, 900, 400, t * .1, 1.0)
        d.bulut(boyali=.07, ip=False).koy(c, 250 + 12 * t, 430, 0, .9)
        d.tepe(4, "#a8cd7c", boyali=.10).koy(c, 540, 1100)
    with kam(c, 1.02, 540, 960):
        d.tepe(9, "#86c065", boyali=.10, ot="#5e9442").koy(c, 540, 1230)
        for i, (x, b) in enumerate(((60, 1.5), (1030, 1.4))):
            d.agac(i + 4, ("#4f8c49", "#67a653", "#86bf62"), boyali=.1, k=1.4).koy(c, x, 1260, .012 * math.sin(t * 1.5 + i), b)
        d.kaydirak(k=1.3).koy(c, 560, 1330, 0, 1.25)
        # gölge: kaydıraktan iner, katlanır
        yer = 1530
        F = [(.0, .62, "p"), (.62, .80, "kare"), (.80, X, "kurbaga"), (X, 99, "ucak")]
        ad = next(a for x0, x1, a in F if x0 <= t < x1)
        if ad == "p":
            u = yumusak(t / .55)
            x, y = ara(530, 860, u), ara(945, 1490, u ** 1.2)
            canli_golge(c, "pitir", x, y, .62, bak=(-.6, 0), kol1=(2.3, .3), kol2=(-2.3, -.3), bacak=(-.6, -.9), dil=.9, egim=-.1)
        elif ad == "kare":
            u = (t - .62) / .18
            origami(c, "kare", 860, 1400, u * .8, .95, abs(math.cos(math.pi * u)))
        elif ad == "kurbaga":
            u = (t - .80) / (X - .80)
            h = abs(math.sin(math.pi * u * N))
            x = ara(860, 610, u)
            yer_golge(c, x, yer, 110, 14, .16)
            origami(c, "kurbaga", x, yer - 95 - 250 * h, .25 * math.cos(math.pi * u * N) * (1 if u < .9 else 0), .92, sinir((t - .80) / .1) * (1 - gecis(t, X - .10, X)))
            for sx in (-1, 1):
                elips(c, x + sx * 34, yer - 125 - 250 * h, 15, 17)
                boya(c, "#fdfaf0")
                elips(c, x + sx * 34 + 5, yer - 125 - 250 * h, 8, 9)
                boya(c, "#2b2540")
        else:
            u = sinir((t - X) / (D - X))
            a = u * 1.15
            x = 610 + 560 * a - 200 * math.sin(a * math.pi * 2) * .8
            y = 1360 - 620 * a - 170 * math.sin(a * math.pi * 1.6)
            dx, dy = 560 - 200 * .8 * 2 * math.pi * math.cos(a * 2 * math.pi), -620 - 170 * 1.6 * math.pi * math.cos(a * math.pi * 1.6)
            origami(c, "ucak", x, y, math.atan2(dy, max(120, dx)) * .8, ara(1.0, .8, u), sinir((t - X) / .1))
        # Pıtır peşinde
        kx = ara(-140, 215, gecis(t, .1, .9)) + 130 * gecis(t, X + .05, D)
        kos = math.sin(t * 17) * .6 * (1 - .4 * gecis(t, s, s + .2))
        zp = 12 * abs(math.sin(t * 17)) + zipla(t, s + .15, 1, .5, 130) + zipla(t, X + .30, 1, .55, 150)
        yer_golge(c, kx, 1622, 130)
        pitir(c, kx, 1620, 1.0, bas=.06 + .03 * math.sin(t * 12), agiz=ses("pitir", T), duygu="saskin" if t < s else "gul", bak=(.8, ara(.1, -.8, gecis(t, X - .05, X + .35))), kasa=.7, egim=.10, kol1=(-1.2 - .3 * math.sin(t * 12), -.4), kol2=(-1.7 - .5 * gecis(t, X + .05, X + .35), -.3),
              bacak=(kos, -kos), kuyruk=.25 * math.sin(t * 14), zip=zp, kirp=kirp(t, 1.3))
        mx = ara(1250, 965, gecis(t, .9, 1.6))
        mk = math.sin(t * 15) * .5 * (1 - gecis(t, 1.5, 1.7))
        if mx < 1230:
            yer_golge(c, mx, 1702, 110)
            mavi(c, mx, 1700, .92, bas=-.06, bak=(-.8, ara(-.1, -.8, gecis(t, X - .05, X + .35))), duygu="saskin", kasa=.7, agiz=ses("mavi", T), kol1=1.5, kol2=-.8, bacak=(mk, -mk), kirp=kirp(t, .4), zip=zipla(t, X + .10, 2, .3, 26))
    for i, x in enumerate((30, 420, 760, 1060)):
        d.cali(i + 2, ("#4c8544", "#67a653"), boyali=.1, cicek=("#fdf6e6", "#f7c548", "#e8505b", "#b58ad6")[i], k=1.2).koy(c, x, 1990, .02 * math.sin(t * 2 + i), 1.15)


# ---------------- 4: kuş burnuna konar ----------------
def kus(c, t, D, T):
    s = by("s04")
    z = 1.0 + .10 * gecis(t, .5, D)
    with kam(c, z, 540, 900, .3):
        d.gok(("#4f9fe0", "#a5dbef", "#eafbe0"), boyali=.04).koy(c, 540, 960)
        d.bulut(ip=False).koy(c, 250 + 8 * t, 380, 0, 1.0)
        d.tepe(4, "#9fd67c", boyali=.07).koy(c, 540, 1050)
    with kam(c, z, 540, 900, .65):
        YE = ("#4f9a45", "#74bd52", "#a2dc6a")
        for i, (x, y, b) in enumerate(((40, 1290, 1.9), (1060, 1260, 1.9), (860, 1180, 1.0))):
            d.agac(i + 5, YE, govde="#8a6a4a", k=1.9).koy(c, x, y, .01 * math.sin(t * 1.2 + i), b)
    with kam(c, z, 540, 900):
        d.tepe(12, "#7cc155", ot="#549a3e", dalga=25, boyali=.06).koy(c, 540, 1330)
        kon = yumusak(sinir((t - .05) / .85))
        son = t > .90
        zip_ = zipla(t, s, 3, .3, 20)
        yer_golge(c, 540, 1692, 210)
        tik = .07 * math.exp(-7 * max(0, t - .9)) * math.sin(max(0, t - .9) * 26)
        pitir(c, 540, 1690, 1.5, k=1.5, zip=zip_, bas=tik + .03 * math.sin(t * 3), agiz=ses("pitir", T), duygu="gul" if t > s - .2 else "saskin", bak=(ara(.9, 0, kon), -1), kasa=.5, kol1=(.8 + .5 * gecis(t, s, s + .2), 1.0), kol2=(-.8 - .5 * gecis(t, s, s + .2), -1.0),
              kirp=kirp(t, 1.9) if t > 1.3 else 0, kuyruk=.2 * math.sin(t * ara(4, 12, gecis(t, s, s + .2))))
        nx, ny = 540, 1690 - 1.5 * (350 + 268 + zip_)
        x = ara(1150, nx, kon) + 60 * math.sin(kon * math.pi * 2)
        y = ara(420, ny - 60, kon) - 160 * math.sin(kon * math.pi)
        kanat = 1 + .30 * math.sin(t * 30) * (1 - kon) + (.22 * max(0, math.sin(t * 13)) if son and t < s + .3 else 0)
        c.save()
        c.translate(x, y + 24)
        c.rotate(-.25 * (1 - kon) + tik * 1.5 + (.12 * math.sin(t * 13) if t > s else 0))
        c.translate(0, -64)
        d.golge_sekil("kus", k=1.3).koy(c, 0, 0, 0, -1.15, 1.15 * kanat)
        elips(c, -156, -40, 7, 7)
        boya(c, "#fdfaf0")
        c.restore()
        for i, x in enumerate((60, 300, 800, 1030)):
            d.cali(i + 2, ("#549a3e", "#8fd05e"), boyali=.06, cicek=("#e8505b", "#fdf6e6", "#f7c548", "#f27a93")[i], k=1.3).koy(c, x, 1990, .02 * math.sin(t * 2 + i), 1.2)


# ---------------- 5: birlikte oyun ----------------
POZ = [((2.5, .3), (-2.5, -.3), 0, 0), ((1.55, 0), (-1.55, 0), .16, .10), ((-.9, -.5), (-2.2, -.6), -.16, -.12), ((2.2, -1.9), (-2.2, 1.9), 0, 0)]


def poz(t, adim=.5):
    i = int(max(0, t) / adim)
    q = yay(max(0, t) - i * adim, 14, 10)
    a, b = POZ[(i - 1) % 4 if i else 0], POZ[i % 4]
    kar = lambda x, y: tuple(kar(p, r) for p, r in zip(x, y)) if isinstance(x, tuple) else ara(x, y, q)
    return kar(a, b)


def oyun(c, t, D, T):
    s = by("s05")
    bir = gecis(t, 1.85, 2.10)                  # gölge ayağa yapışır
    yak = gecis(t, s - .3, s + .1)
    z, kx, ky = ara(1.0, 1.18, yak), ara(540, 800, yak), ara(960, 1190, yak)
    with kam(c, z, kx, ky, .2):
        d.gok(("#8a6fb8", "#ef9f8f", "#ffd99a"), boyali=.06).koy(c, 540, 960)
        d.gunes(True, k=1.8).koy(c, 540, 700, t * .08, 2.1)
        for i, (x, y) in enumerate(((160, 380), (900, 480))):
            d.bulut("#ffe9d6", ip=False).koy(c, x + 10 * t, y, 0, .85)
    with kam(c, z, kx, ky, .5):
        d.tepe(4, "#b98a9c", boyali=.07).koy(c, 540, 1080)
        for i, x in enumerate((120, 330, 760, 960)):
            d.cam(i + 1, ("#5d5578", "#6d6588", "#7d7698"), govde="#4a3f55").koy(c, x, 1130, 0, .7 + .1 * (i % 2))
    with kam(c, z, kx, ky):
        d.tepe(12, "#8fae62", ot="#6d8d4b", dalga=22, boyali=.07).koy(c, 540, 1290)
        k1, k2, bs, eg = poz(t)
        if t > 1.75:
            k1, k2, bs, eg = (1.9, .4), (-1.9, -.4), 0, 0
        zp = zipla(t, 0, 3, .5, 46) + zipla(t, 1.72, 1, .4, 150)
        px = 250
        if bir < 1:  # yanında dans eden gölge
            c.save()
            c.translate(ara(560, 270, bir), ara(1400, 1610, bir))
            c.scale(1, ara(1, .12, bir))
            canli_golge(c, "pitir", 0, 0, 1.0, bak=(-.6, 0), kol1=k1, kol2=k2, bas=bs, egim=eg, zip=zp * (1 - bir), dil=0, kirp_=0)
            c.restore()
        else:
            siluet(c, lambda c: elips(c, 300, 1622, 190, 26) or boya(c, "#000000"), al=.45)
        pitir(c, px, 1610, 1.0, zip=zp, bas=bs, egim=eg, kol1=k1 if t < s else (.4, .3), kol2=k2 if t < s else (-.6, -.5), agiz=max(ses("pitir", T), .3 * (t < .1)), bak=(.8, 0) if t > .3 else (.4, 0), kirp=kirp(t, 1.0), kuyruk=.25 * math.sin(t * 12))
        kon = gecis(t, s - .1, s + .15)
        siluet(c, lambda c: elips(c, 925, 1692, 165, 24) or boya(c, "#000000"), al=.45)
        el = math.sin(t * 14) * .25
        mavi(c, 870, 1680, .98, bas=ara(.05 * math.sin(t * 12), .05, kon), agiz=ses("mavi", T), bak=(ara(-.8, .5, kon), ara(0, .4, kon)), kol1=ara(1.3 + el, .5, kon), kol2=ara(-1.3 - el, -.95, kon), kirp=kirp(t, .5) if kon < .5 else max(kirp(t, .5), .35), zip=zipla(t, 0, 3, .5, 20), kasa=0)
        for i in range(3):
            d.cali(i + 2, ("#6d8d4b", "#a5bd70"), boyali=.07, cicek=("#ffd99a", "#fdf6e6", "#f27a93")[i], k=1.2).koy(c, 80 + i * 470, 1990, 0, 1.3)


# ---------------- 6: Mavi'nin gölgesi de kaçar ----------------
def kacis(c, t, D, T):
    s = by("s06")
    z = 1.05 - .05 * gecis(t, 0, .5)
    sokak(c, t, z)
    with kam(c, z, 540, 980):
        gor = gecis(t, s - .2, s)
        kac = max(0, t - s - .15)
        ad = math.sin(t * 13) * .45 * (1 - gor)
        kos = math.sin(t * 22) * .8 * sinir(kac * 4)
        gx = 730 + 600 * kac ** 1.6
        canli_golge(c, "mavi", gx, 1400, 1.25, bak=(ara(-.8, .8, sinir(kac * 4)), 0), kol1=.6 + abs(kos), kol2=-2.5 + .35 * math.sin(t * 16), bacak=(kos, -kos), egim=.12 * sinir(kac * 4), zip=16 * abs(math.sin(t * 11)) * sinir(kac * 4),
                    dil=gecis(t, .25, .4) * (1 + .15 * math.sin(t * 24)), k=1.3)
        px = ara(560, 330, sinir(t / .7))
        yer_golge(c, px, 1552, 80, 12, .14)
        mavi(c, px, 1550, 1.12, bas=.05 * math.sin(t * 13) * (1 - gor) + .10 * gor, agiz=ses("mavi", T), duygu="saskin" if gor > .5 else "gul", bak=(ara(-.7, .95, gor), 0), kasa=.9 * gor, kol1=.4 + ad + 1.6 * gor, kol2=-.4 + ad - 1.6 * gor, bacak=(ad, -ad),
             zip=zipla(t, s, 1, .4, 80), kirp=kirp(t, 1.7), k=1.15)
        if gor > 0:  # Pıtır güler
            pitir(c, ara(-160, 40, gor), 1700, .95, bas=.12, bak=(.9, -.2), agiz=.55 + .3 * math.sin(t * 20), kol1=(.5, .8), kol2=(-1.0, -1.3), kirp=.0, zip=10 * abs(math.sin(t * 12)))


ISLER = dict(duvar=duvar, sarilma=sarilma, park=park, kus=kus, oyun=oyun, kacis=kacis)


def ciz(c, T):
    B.ciz(c, T, ISLER, {"sarilma", "kus"})
