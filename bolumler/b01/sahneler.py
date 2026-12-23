"""B01 Yürüyen Orman. Kuklalar hep aynı; dünya sahneden sahneye değişir (numaralar motor galerisinden)."""
import json
import math
import sys
from contextlib import contextmanager
from pathlib import Path

import cairocffi as cairo
import numpy as np

sys.path.insert(0, str(Path(__file__).parents[2] / "motor"))
import dunya as d  # noqa: E402
from kagit import H, W, ara, boya, elips, gecis, sinir, yay, yazi_parca, yumusak  # noqa: E402
from kuklalar import cinar_bacak, cinar_bas, cinar_govde, mavi, pitir  # noqa: E402

FPS = 24
HIZ = 1.12  # konuşma hızı (ses perdesi değişmez); zarf ham kayda göredir
OLC = json.loads((Path(__file__).parent / "olcum.json").read_text())
for _o in OLC.values():
    _o["sure"] /= HIZ
# (sahne, önce, [(replik, sonraki boşluk)])
PLAN = [
    ("pencere", .38, [("s01", .12)]),
    ("kapi", .15, [("s02", .08), ("s03", .36)]),
    ("cam_arasi", .32, [("s04", .06), ("s05", .14)]),
    ("kitap", .95, [("s06", .45)]),
    ("ayak", .15, [("s07", .22)]),
    ("hapsu", .10, [("s08", .0), ("s09", .15)]),
    ("acilis", .70, [("s10", .20)]),
    ("golge", .30, [("s11", .12), ("s12", .12), ("s13", .90)]),
    ("sabah", 1.0, [("s14", .75)]),
]
BAS, SURE, SAHNELER = {}, {}, []
_t = 0.0
for ad, on, rep in PLAN:
    a = _t
    _t += on
    for r, bos in rep:
        BAS[r] = _t
        _t += OLC[r]["sure"] + bos
    _t = math.ceil(_t * FPS) / FPS
    SAHNELER.append((ad, a, _t))
TOPLAM = _t


def ses(kim, T):
    """Ses zarfından ağız açıklığı (0..1), 3 kareye yumuşatılmış."""
    for r, o in OLC.items():
        if o["kim"] != kim:
            continue
        i = (T - BAS[r]) * FPS * HIZ
        if -1 <= i < len(o["zarf"]) + 1:
            z = o["zarf"]
            v = sum(z[int(i) + k] * w for k, w in ((-1, .2), (0, .5), (1, .3)) if 0 <= int(i) + k < len(z))
            return sinir((v / (max(z) * .75)) ** .75) if v > max(z) * .05 else 0
    return 0


def kirp(t, f=0.0, ara_=2.9):
    x = (t + f) % ara_
    return math.sin(math.pi * x / .2) if x < .2 else 0


@contextmanager
def kam(c, z=1.0, x=W / 2, y=H / 2, p=1.0, r=0.0):
    """x,y: bakılan nokta; p: paralaks (0 = sabit arka plan)."""
    c.save()
    c.translate(W / 2, H / 2)
    c.rotate(r)
    q = 1 + (z - 1) * p
    c.scale(q, q)
    c.translate(-W / 2 - (x - W / 2) * p, -H / 2 - (y - H / 2) * p)
    yield
    c.restore()


def yer_golge(c, x, y, rx, ry=None, al=.28):
    c.save()
    c.translate(x, y)
    c.scale(rx, ry or rx * .2)
    g = cairo.RadialGradient(0, 0, .1, 0, 0, 1)
    g.add_color_stop_rgba(0, .1, .06, .1, al)
    g.add_color_stop_rgba(1, .1, .06, .1, 0)
    c.set_source(g)
    c.arc(0, 0, 1, 0, 7)
    c.fill()
    c.restore()


CAM_R = ("#2c5140", "#38644b", "#467a55")
CAM_K = ("#24453a", "#2f5644", "#3b6a50")
GUZ = [("#d8a83a", "#e6c25a", "#c98f2c"), ("#c2643a", "#d9773a", "#b4552f"), ("#8a9a4e", "#a5b35e", "#6f8a46")]
rng = np.random.default_rng(11)
UCAN = [dict(a=rng.uniform(0, 6.28), h=rng.uniform(500, 1500), r=rng.uniform(-9, 9), b=rng.uniform(.8, 1.9), t=int(rng.integers(0, 2)),
             k=("#d8a83a", "#c2643a", "#67a653", "#e6c25a", "#4f8c49")[int(rng.integers(0, 5))], g=rng.uniform(.0, .25)) for _ in range(64)]
DUSEN = [dict(x=rng.uniform(0, W), y=rng.uniform(0, H), v=rng.uniform(60, 130), f=rng.uniform(0, 6), k=("#d8a83a", "#c2643a", "#86bf62")[int(rng.integers(0, 3))]) for _ in range(12)]


def dusen_yaprak(c, t, al=1.0):
    for q in DUSEN:
        y = (q["y"] + q["v"] * t) % (H + 100) - 50
        d.yaprak(q["k"]).koy(c, q["x"] + 40 * math.sin(t * 1.3 + q["f"]), y, math.sin(t * 1.7 + q["f"]) * 1.1, .8, al=al)


# ---------------- ev (1. ve 9. sahne ortak) ----------------
def ev(c, t, T, ac, bak=(0, 0), saskin=0.0, el=0.0, kol=0.0):
    """Pencere merkezi (0,0). ac: kepenk 0 kapalı .. 1 açık."""
    d.ev_duvar().koy(c)
    d.ev_cati().koy(c, 0, -330, 0, .77, .9)
    d.pencere_ic().koy(c)
    c.save()
    c.rectangle(-186, -330, 372, 526)
    c.clip()
    y = ara(700, 352, yay(ac * 1.1 - .25, 8, 6) if ac < 1 else 1)
    pitir(c, 0, y, .74, bas=.05 * math.sin(t * 2.1) + bak[0] * .05, agiz=ses("pitir", T), duygu="gul" if saskin < .5 else "saskin",
          bak=bak, kirp=kirp(t, 1.4), kasa=saskin * .5, kol1=(.9 + kol, 1.2), kol2=(-.9 - el, -1.2 + el * .5), yarim=True)
    c.restore()
    d.pencere_cerceve().koy(c)
    aci = math.pi * .93 * yumusak(ac)
    for s in (-1, 1):
        c.save()
        c.translate(s * 188, 0)
        c.scale(-s * math.cos(aci) if abs(math.cos(aci)) > .02 else .02, 1)
        d.kepenk().koy(c)
        c.restore()
    d.saksi().koy(c, 0, 246)


def ev_agaclari(c, t, on):
    s = lambda f: .014 * math.sin(t * 1.6 + f)
    if not on:
        for x, y, b, i in ((-385, 640, 1.75, 1), (425, 640, 2.0, 2), (-240, 520, 1.8, 3), (260, 500, 1.75, 4)):
            d.cam(i, CAM_K, k=1.5).koy(c, x, y, s(i), b)
    else:
        for x, y, b, i in ((-420, 700, 1.35, 5), (430, 720, 1.5, 6), (-330, 800, .9, 7), (345, 830, .95, 8)):
            d.cam(i, CAM_R, k=1.4).koy(c, x, y, s(i), b)
        d.cali(3, ("#3f7446", "#569350"), k=1.3).koy(c, -120, 860, 0, 1.3)
        d.mantar(k=1.2).koy(c, 160, 850, 0, 1.0)


def pencere(c, t, D, T):
    z = 1.30 + .07 * t / D
    with kam(c, z, 540, 940, .2):
        d.gok(("#7cc6dd", "#bfe5ea", "#fbf0d2")).koy(c, 540, 960)
        d.gunes(True, 13).koy(c, 850, 330, t * .05)
        d.bulut(cikartma=12, ip=False).koy(c, 230 + t * 8, 390)
    with kam(c, z, 540, 940, .5):
        d.tepe(4, "#7cbf6a", cikartma=12).koy(c, 540, 1230)
    with kam(c, z):
        d.tepe(6, "#68ab58", ot="#4f8c49").koy(c, 540, 1500)
        c.translate(540, 1010)
        ev_agaclari(c, t, False)
        ac = gecis(t, .02, .42)
        ev(c, t, T, ac, bak=(ara(0, .75, gecis(t, .5, .8)) - 1.5 * gecis(t, 1.5, 1.8), -.1), saskin=gecis(t, .3, .5) * (1 - .5 * gecis(t, 2.2, 2.6)), el=.9 * gecis(t, 1.1, 1.4))
        ev_agaclari(c, t, True)
    q = 1 + .05 * math.sin(min(t, .6) / .6 * math.pi)
    if q:
        yazi_parca("Bu orman", 96, "#fff6dc").koy(c, 540, 330, -.03, q)
        yazi_parca("nereden geldi?", 96, "#ffd23f").koy(c, 540, 435, -.03, q)


# ---------------- 2: kasaba (çıkartma) + sonbahar kağıdı ----------------
def kapi(c, t, D, T):
    z = 1.0 + .06 * gecis(t, 0, D)
    git = yumusak(sinir((t - (D - .55)) / .9)) * 260
    with kam(c, z, 600, 960, .2):
        d.gok(("#8fd3e8", "#cdebea", "#fdf3d8")).koy(c, 540, 960)
        d.gunes(True, 13).koy(c, 190, 420, t * .05)
        d.bulut(cikartma=12, ip=False).koy(c, 520 + t * 7, 330)
    with kam(c, z, 600, 960, .45):
        d.tepe(4, "#9fd184", cikartma=12).koy(c, 540, 1030)
        for x, y, b, r in ((90, 1040, 1.15, "#4c79b4"), (300, 1010, 1.0, "#e9a93c"), (490, 1050, .85, "#c8372f")):
            d.kucuk_ev(r, cikartma=11).koy(c, x, y, 0, b)
        d.agac(2, cikartma=11).koy(c, 45, 1100, 0, .5)
    with kam(c, z, 600, 960, .8):
        d.tepe(9, "#79bb62", ot="#569350").koy(c, 540, 1200)
        for i, (x, y, b, g) in enumerate(((720, 1210, 1.7, 0), (980, 1230, 1.95, 1), (850, 1290, 1.5, 2), (1080, 1330, 1.6, 0), (690, 1330, 1.05, 1))):
            d.agac(i + 3, GUZ[g], k=1.5).koy(c, x, y, .012 * math.sin(t * 1.5 + i), b)
        d.cam(4, CAM_R, k=1.6).koy(c, 940, 1390, .01 * math.sin(t * 1.4), 1.7)
    with kam(c, z, 600, 960):
        d.tepe(12, "#e9d3a2", dalga=30).koy(c, 540, 1395)
        d.cali(5, ("#c2643a", "#d8a83a"), k=1.4).koy(c, 1000, 1500, 0, 1.4)
        kor = gecis(t, .0, .3) * (1 - gecis(t, BASY("s03") + .3, BASY("s03") + .7))
        adim = math.sin(t * 13) * .4 * sinir(git / 40)
        mx = ara(262, 285, 1 - kor) + git
        yer_golge(c, mx, 1430, 150)
        mavi(c, mx, 1430, 1.0, bas=-.07 * kor + .03 * math.sin(t * 3), agiz=ses("mavi", T), duygu="uzgun" if kor > .5 else "gul", kasa=.8 * kor,
             kol1=.3 + .9 * kor, kol2=-.9 - .5 * kor, bak=(.8, -.35), kirp=kirp(t, .7), titre=2.2 * kor * math.sin(t * 34), bacak=(adim, -adim))
        px = 545 + git
        zp = abs(math.sin((t - BASY("s03")) * 7)) * 34 * (BASY("s03") < t < BASY("s03") + .9)
        yer_golge(c, px, 1470, 170)
        k = gecis(t, BASY("s03"), BASY("s03") + .3)
        pitir(c, px, 1470, 1.0, bas=.06 * math.sin(t * 2.3) + .06 * k, agiz=ses("pitir", T), bak=(ara(-.7, .8, k), -.2), kirp=kirp(t, 2.2), zip=zp,
              kol1=(.3, .25), kol2=(ara(-.3, -1.75, k), ara(-.2, -.25, k)), kuyruk=.12 * math.sin(t * 5), bacak=(adim, -adim))
        d.egrelti("#a5803a").koy(c, 60, 1640, 0, 1.1)


def BASY(r):
    """Repliğin, bulunduğu sahne içindeki başlangıcı."""
    for _, a, z in SAHNELER:
        if a <= BAS[r] < z:
            return BAS[r] - a


# ---------------- 3: karton çam ormanı ----------------
def cam_arasi(c, t, D, T):
    adim = 2 * math.pi * t / 1.15
    sal, zip_ = .011 * math.sin(adim), 13 * abs(math.sin(adim))
    d.gok(("#bcd9c8", "#e9ecc6", "#f6dfa6"), k=.8).koy(c, 540, 960)
    with kam(c, 1.03, 540, 960 - zip_ * .3, .3):
        d.tepe(4, "#a9c489", bulanik=3, k=.7).koy(c, 540, 1000)
        q = t / D
        c.save()
        c.translate(520, ara(1000, 930, q))
        b = ara(1.75, .5, yumusak(q) ** .8)
        d.kucuk_ev(k=1.6).koy(c, 0, 0, 0, b)
        d.kucuk_ev("#4c79b4", k=1.2).koy(c, 150 * b, 10 * b, 0, b * .55)
        c.restore()
        d.tepe(15, "#8fb274", bulanik=1.5, k=.8).koy(c, 540, 1010)
    with kam(c, 1.03, 540, 960 - zip_ * .6, 1, sal * .6):
        for i, (x, y, b) in enumerate(((150, 1150, 1.45), (255, 1130, .95), (790, 1130, .95), (930, 1150, 1.5))):
            d.cam(i + 1, CAM_R, k=1.2, bulanik=1.2).koy(c, x, y, sal, b)
    with kam(c, 1.03, 540, 960 - zip_, 1, sal):
        d.tepe(12, "#5f8a56", ot="#48734f", dalga=40).koy(c, 540, 1290)
        d.agac(7, GUZ[0], k=1.5).koy(c, 985, 1330, sal, 1.35)
        d.cam(6, CAM_K, k=1.9).koy(c, 60, 1370, sal, 1.9)
        d.mantar(k=1.6).koy(c, 470, 1390, sal * 2, .8)
        d.mantar("#e08a3c", k=1.1).koy(c, 565, 1420, sal * 2, .6)
        d.mantar(k=1.0).koy(c, 1020, 1560, sal * 2, .9)
        s5 = BASY("s05")
        k = gecis(t, s5, s5 + .25)
        yer_golge(c, 215, 1470, 150)
        mavi(c, 215, 1470, .96, bas=.08 - .1 * k + sal * 3, agiz=ses("mavi", T), duygu="saskin" if t > s5 else "uzgun", kasa=.9, bak=(ara(.6, .8, k), ara(-1, -.2, k)),
             kol1=.4, kol2=ara(-2.3, -.8, k), kirp=kirp(t, 1.7), egim=-sal * 3)
        zp = abs(math.sin((t - s5 - 1.35) * 8)) * 40 * (s5 + 1.35 / HIZ < t < s5 + 2.3)
        yer_golge(c, 800, 1500, 170)
        pitir(c, 800, 1500, .98, bas=-.05 + .05 * math.sin(t * 2.2), agiz=ses("pitir", T), bak=(ara(-.2, -.7, k), ara(-.9, -.1, k)), kirp=kirp(t, .4), zip=zp,
              kol1=(ara(.4, 1.5 + .3 * math.sin(t * 9), gecis(t, s5 + 1.2, s5 + 1.4)), ara(.3, .9, k)), kol2=(-ara(.4, 1.6 + .3 * math.sin(t * 9), gecis(t, s5 + 1.2, s5 + 1.4)), -.6),
              kuyruk=.15 * math.sin(t * 6), egim=-sal * 3, kasa=.25)
    with kam(c, 1.06, 540, 960 - zip_ * 1.6, 1, sal * 1.6):
        for i, x in enumerate((40, 330, 700, 1040)):
            d.cali(i + 3, ("#3f7446", "#569350"), cicek=("#fdf6e6", "#f7c548", "#e8505b", "#fdf6e6")[i], k=1.4).koy(c, x, 1800 + (i % 2) * 40, sal, 1.35)
    dusen_yaprak(c, t)


# ---------------- 4: açılır kitap + çiftlik ----------------
def yuruyen_orman(c, faz, b, genlik=.34):
    c.save()
    c.scale(b, b)
    c.translate(0, -8 * abs(math.sin(faz)))
    for i in (1, 3):
        cinar_bacak(c, i, faz, genlik)
    for i, (x, y, q, tur) in enumerate(((-300, -190, .62, 0), (-170, -270, .8, 1), (0, -300, .95, 0), (170, -275, .8, 2), (310, -190, .66, 0), (-80, -290, .66, 3), (90, -290, .7, 1))):
        r = .03 * math.sin(faz + i)
        (d.cam(i + 1, CAM_R) if tur in (0, 3) else d.agac(i + 1, GUZ[tur])).koy(c, x, y, r, q)
    d.orman_ici().koy(c, 0, 20)
    d.orman_sirti().koy(c, 0, 20)
    for i, x in enumerate((-300, -110, 90, 290)):
        d.cali(i + 1, ("#3f7446", "#5c9a50"), k=.9).koy(c, x, 46, 0, .95)
    for i in (0, 2):
        cinar_bacak(c, i, faz, genlik)
    for i, x in enumerate((-370, -200, 0, 200, 370)):
        d.cali(i + 6, ("#4c8544", "#67a653"), k=.9).koy(c, x, 84, 0, .85)
    c.restore()


def kitap(c, t, D, T):
    z = 1.0 + .04 * gecis(t, .6, D)
    d.gok(("#8c5f41", "#a9774f", "#7d5236"), boyali=.05).koy(c, 540, 960)
    with kam(c, z, 540, 900):
        d.kitap_sayfa().koy(c, 540, 1090, 0, .93)
        # arka kapak: önden kalkıp dikilen gök kartı
        a = math.pi * yumusak(sinir(t / .46))
        q = -math.cos(a)
        c.save()
        c.translate(540, 1096)
        c.scale(1, q if abs(q) > .02 else .02)
        d.gok(("#8ccfe6", "#c9e9ea", "#fbf0d2"), w=1000, h=830).koy(c, 0, -415)
        c.restore()
        if q <= 0:
            return
        k = lambda g: max(.001, yay(t - .36 - g, 11, 6.5))
        d.gunes(k=.9).koy(c, 830, 440, t * .3, .75 * k(.25))
        d.bulut(k=.8, ip=False).koy(c, 260, 470, 0, .8 * k(.2))
        d.bulut(k=.8, ip=False).koy(c, 560, 380, 0, .55 * k(.3))
        c.save()
        c.rectangle(40, 0, 1000, 1500)
        c.clip()
        d.tepe(4, "#f0dfa0", w=1100, h=420, dalga=50).koy(c, 540, 900, 0, 1, k(0))
        d.degirmen().koy(c, 190, 900, 0, 1, k(.1))
        d.pervane().koy(c, 190, 900 - 172 * k(.1), t * 1.6, .95 * min(1, k(.1)))
        d.ahir().koy(c, 880, 925, 0, 1, k(.16))
        faz = t * 7.5
        yuruyen_orman_x = ara(1330, 500, sinir((t - .7) / (D - .7)))
        c.save()
        c.translate(yuruyen_orman_x, 850)
        yuruyen_orman(c, faz, .66)
        c.restore()
        d.tepe(9, "#d9d27e", w=1100, h=420, dalga=40).koy(c, 540, 1075, 0, 1, k(.08))
        for i, (x, y) in enumerate(((250, 1130), (345, 1150), (860, 1140))):
            d.koyun().koy(c, x, y - 26 * abs(math.sin(t * 8 + i)) * (t > 1.2), 0, 1.1, 1.1 * k(.25))
        d.tepe(17, "#93bd62", w=1100, h=420, dalga=28).koy(c, 540, 1185, 0, 1, k(.14))
        for i in range(7):
            d.cali(i + 1, ("#e58aa0", "#f2b3bd", "#6fa84f"), k=.7).koy(c, 90 + i * 160, 1230, 0, .5, .5 * k(.2 + i * .02))
        d.tren().koy(c, ara(-250, 760, sinir((t - .6) / (D - .3))), 1300, 0, 1.0, k(.2))
        c.set_source_rgba(.42, .27, .16, .9 * gecis(t, .7, .9))
        c.set_line_width(6)
        c.move_to(40, 1303)
        c.line_to(1040, 1303)
        c.stroke()
        c.restore()


# ---------------- 5: dev ayak ----------------
def ayak(c, t, D, T):
    P = 1.25
    faz = (t + .35) % P / P
    vur = (t + .35 - P * .5) % P
    sars = 9 * math.exp(-7 * vur) * math.sin(vur * 42)
    d.gok(("#8ccfe6", "#d3edea", "#fdf0cf")).koy(c, 540, 960)
    with kam(c, 1.02, 540, 960 + sars * .4, .5):
        d.tepe(4, "#cfe0a2").koy(c, 540 - t * 14, 1180)
        d.ahir(k=1.2).koy(c, 860 - t * 14, 1200, 0, 1.0)
        d.degirmen().koy(c, 560 - t * 14, 1190, 0, .9)
        d.pervane().koy(c, 560 - t * 14, 1035, t * 1.6, .85)
        d.tepe(9, "#a9cc74").koy(c, 540 - t * 20, 1290)
    with kam(c, 1.02, 540, 960 + sars):
        d.tepe(17, "#86b85a", ot="#5e9442", dalga=30).koy(c, 540, 1440)
        KOYUN = []
        for i, x in enumerate((470, 680)):
            zz = 46 * max(0, math.sin(min(vur, .4) / .4 * math.pi))
            KOYUN.append((x, zz))
        for i, (x0, ff) in enumerate(((215, .5), (865, 0))):
            f = (faz + ff) % 1
            kalk = math.sin(math.pi * min(1, f / .5)) if f < .5 else 0
            dx = ara(80, -80, yumusak(f / .5)) if f < .5 else ara(-80, 80, (f - .5) / .5)
            yer_golge(c, x0 + dx, 1485, 240 - 90 * kalk, 34, .4 - .2 * kalk)
            from kuklalar import _cinar
            _cinar(2.4)["bacak"].koy(c, x0 + dx * .6, 1085 - kalk * 100, -dx * .0011, 2.0)
            if f >= .5 and f < .75:
                u = (f - .5) / .25
                for s in (-1, 1):
                    d.bulut("#f3ead2", ip=False, k=.6).koy(c, x0 + dx + s * (150 + 130 * u), 1480 - 20 * u, 0, .45 + .35 * u, al=1 - u)
        for i, x in enumerate((90, 330, 800, 1010)):
            d.cali(i + 1, ("#5e9442", "#86bf62"), cicek=("#e8505b", "#f7c548", "#b58ad6", "#fdf6e6")[i], k=.8).koy(c, x, 1640 + (i % 2) * 40, 0, 1.0)
        for x, zz in KOYUN:
            yer_golge(c, x, 1660, 80)
            d.koyun(k=2.2).koy(c, x, 1660 - zz, 0, 2.1)
        s7 = BASY("s07")
        egil = gecis(t, s7, s7 + .5)
        c.save()
        c.translate(0, sars * -.6)
        for i, x in enumerate((30, 240, 820, 1040)):
            d.agac(i + 1, (("#3f7446", "#569350", "#67a653"), GUZ[0], GUZ[1], ("#3f7446", "#569350", "#67a653"))[i], k=1.4).koy(c, x, 900, .02 * math.sin(t * 2 + i), 1.55)
        pitir(c, 690, 960, .92, bas=.10 + .04 * math.sin(t * 3), agiz=0, duygu="saskin", bak=(-.4, 1), kirp=kirp(t, 1.0), kol1=(.9, 1.0), kol2=(-1.0, -1.0), kasa=.3, yarim=True)
        mavi(c, 380, 930, 1.05, bas=-.10 * egil, agiz=ses("mavi", T), duygu="saskin", bak=(.2, 1), kirp=kirp(t, 2.0), kasa=.7, kol1=1.3, kol2=ara(-.6, -.9, egil), yarim=True)
        for i in range(8):
            d.cali(i + 1, ("#2f6338", "#3f7f45", "#569350"), k=1.5).koy(c, -40 + i * 165, 1010 + 26 * (i % 2), .02 * math.sin(t * 2 + i), 1.35)
        c.restore()


# ---------------- 6: hapşırık (pastel boyama + abartılı çizgiler + uçan yaprak) ----------------
def hapsu(c, t, D, T):
    P = BASY("s08") + 1.94 / HIZ
    ic = gecis(t, .15, P - .15) * (t < P)          # içine çekme
    u = t - P
    pat = math.exp(-3.2 * u) if u >= 0 else 0       # patlama
    sars = 26 * pat * math.sin(u * 46) if u >= 0 else 2.5 * ic * math.sin(t * 40)
    d.gok(("#5fa9d6", "#a9d4e4", "#ffe2b0"), boyali=.085).koy(c, 540, 960)
    if u >= 0 and u < 1.0:
        d.isin().koy(c, 540, 950, u * .25, 1 + .25 * u, al=1 - gecis(u, .45, 1.0))
        d.isin(18, "#ffd23f", 9).koy(c, 540, 950, -u * .3, 1.05 + .3 * u, al=1 - gecis(u, .3, .8))
    d.bulut(boyali=.07, ip=False).koy(c, 230 + 260 * (1 - pat) * (u > 0) * .3, 400, 0, 1.0)
    d.bulut(boyali=.07, ip=False).koy(c, 840, 300, 0, .8)
    egim = .24 * ic - .30 * pat + .012 * math.sin(t * 2)
    with kam(c, 1.02 + .07 * ic, 540, 1000, 1, sars * .0006):
        c.translate(sars, 0)
        for i, (x, y, b, kim) in enumerate(((60, 1290, 1.75, 0), (270, 1240, 1.3, 1), (820, 1240, 1.35, 2), (1030, 1290, 1.8, 0))):
            s = 1 if x < 540 else -1
            r = s * egim
            (d.cam(i + 1, ("#2f6a4a", "#3f8055", "#5a9a60"), boyali=.12, k=1.6) if kim == 0 else d.agac(i + 1, GUZ[kim - 1], boyali=.11, k=1.3)).koy(c, x, y, r, b)
        d.tepe(12, "#6fae5c", boyali=.10, dalga=35, ot="#4f8c49").koy(c, 540, 1270)
        for i, x in enumerate((30, 300, 800, 1060)):
            d.cali(i + 2, ("#4c8544", "#67a653"), boyali=.1, k=1.1).koy(c, x, 1330, (1 if x < 540 else -1) * egim, 1.1)
        hav = 230 * math.sin(math.pi * sinir(u / .75)) if 0 <= u < .75 else 0
        s9 = BASY("s09")
        gul = gecis(t, s9 - .1, s9 + .1)
        yer_golge(c, 300, 1480, 160 - hav * .3)
        mavi(c, 300, 1480, 1.0, zip=hav * .85, bas=.07 * ic - .1 * pat, agiz=.75 * (0 <= u < .8), duygu="saskin" if u < .9 else "gul", kasa=.7 * (1 - gul), bak=(.3, -.7 * (1 - gul)),
             kol1=.35 + 1.9 * pat + .5 * gul, kol2=-.35 - 1.9 * pat - .5 * gul, kirp=max(kirp(t, .9), pat * 1.1 if pat > .55 else 0), bacak=(.7 * pat, -.7 * pat))
        yer_golge(c, 690, 1510, 175 - hav * .3)
        pitir(c, 690, 1510, 1.0, zip=hav + 24 * abs(math.sin((t - s9) * 7)) * gul, bas=-.08 * ic + .12 * pat + .05 * math.sin(t * 6) * gul, agiz=max(ses("pitir", T), .8 * (0 <= u < .8)),
              duygu="saskin" if u < .9 else "gul", bak=(-.3, -.7 * (1 - gul)), kasa=.4 * (1 - gul), kol1=(.35 + 2.0 * pat + 1.1 * gul, .3 + .5 * gul), kol2=(-.35 - 2.0 * pat - 1.1 * gul, -.3 - .5 * gul),
              kirp=max(kirp(t, 2.3), pat * 1.1 if pat > .55 else 0), bacak=(.6 * pat, -.6 * pat), kuyruk=-.6 * pat + .15 * math.sin(t * 6))
    if t < P:  # nefes alırken yapraklar içeri çekilir
        for i, q in enumerate(UCAN[:26]):
            v = (t * .9 + i / 26) % 1
            m = 1000 * (1 - v) ** 1.6 + 330
            d.yaprak(q["k"], 1.6, q["t"]).koy(c, 540 + math.cos(q["a"]) * m, 860 + math.sin(q["a"]) * m, q["r"] * v, q["b"] * .8, al=ic * min(1, (1 - v) * 5))
    for q in UCAN:
        if u >= q["g"] * .3 and u < 2.6:
            v = u - q["g"] * .3
            m = q["h"] * (1 - math.exp(-2.6 * v))
            x, y = 540 + math.cos(q["a"]) * m, 980 + math.sin(q["a"]) * m * 1.1 + 170 * v * v
            d.yaprak(q["k"], 1.6, q["t"]).koy(c, x, y, q["r"] * v, q["b"])
    if u >= 0 and u < .95:
        k = yay(u, 12, 6)
        yazi_parca("HAPŞUU!", 190, "#ffd23f", k=1.1).koy(c, 540, 470, -.07 + .02 * math.sin(u * 30), k * (1 - gecis(u, .75, .95)) + .001)


# ---------------- 7: Koca Çınar görünür ----------------
def sirt_ustu(c, t, evli=False):
    r = lambda f: .015 * math.sin(t * 1.5 + f)
    for i, (x, y, b, g) in enumerate(((-330, -170, .50, 0), (-245, -240, .62, 1), (220, -250, .66, 2), (330, -170, .52, 0), (120, -300, .62, 3), (-60, -320, .40, 0), (275, -215, .42, 1))):
        if evli and abs(x) < 130:
            continue
        (d.cam(i + 1, ("#2f6a4a", "#3f8055", "#5a9a60"), boyali=.1, k=.95) if g in (0, 3) else d.agac(i + 1, GUZ[g - 1], boyali=.1, k=.9)).koy(c, x, y, r(i), b)
    d.orman_sirti(k=1.4).koy(c, 0, 18, 0, 1.06, 1.08)


def acilis(c, t, D, T):
    s = BASY("s10")
    q = yumusak(sinir((t - .05) / 1.25))
    q2 = gecis(t, s + 1.2, s + 2.0)
    q3 = gecis(t, s + 2.7, s + 3.4)
    z = ara(ara(ara(2.3, .78, q), 1.0, q2), 1.12, q3)
    x = ara(ara(ara(480, 455, q), 330, q2), 290, q3)
    y = ara(ara(ara(760, 940, q), 900, q2), 850, q3)
    yur = 1 - gecis(t, s - .1, s + .5)
    kay = 60 * min(t, s + .2)
    with kam(c, z, x, y, .12):
        d.gok(("#6fb4dc", "#b5dbe6", "#ffe6b8"), boyali=.085).koy(c, 540, 960)
        d.gunes(boyali=.06).koy(c, 850, 420, t * .05, 1.1)
        for bx, by, bb in ((250, 380, 1.0), (640, 250, .7)):
            d.bulut(boyali=.06, ip=False).koy(c, bx + t * 9, by, 0, bb)
    with kam(c, z, x, y, .35):
        d.tepe(4, "#9cc2b4", boyali=.09).koy(c, 540, 1090)
        d.tepe(9, "#a8cd7c", boyali=.10).koy(c, 540 + kay * .3, 1190)
        for bx, r in ((1010, "#c8372f"), (1130, "#4c79b4")):
            d.kucuk_ev(r, boyali=.09).koy(c, bx + kay * .3, 1200, 0, .6)
    with kam(c, z, x, y, .7):
        d.dere().koy(c, 540, 1330)
    with kam(c, z, x, y):
        d.tepe(12, "#8fc266", w=2400, h=1100, boyali=.11, ot="#5e9442", dalga=25).koy(c, 540 + kay, 1420)
        c.save()
        c.translate(640, 1130)
        c.scale(.98, .98)
        faz = -t * 5.2
        zz = -6 * abs(math.sin(faz)) * yur
        c.translate(0, zz)
        yer_golge(c, 0, 290 - zz, 520, 44, .35)

        def ustu(c):
            sirt_ustu(c, t)
            el = .4 * math.sin(t * 9) * q3
            pitir(c, -95, -318, .33, bas=-.08 * q2, bak=(-.8, ara(.1, .8, q)), agiz=0, duygu="saskin" if t < s + 2.7 else "gul", kol1=(.4 + 1.4 * q3 + el, .6 * q3 + .2), kol2=(-.4, -.3), kirp=kirp(t, .5), kasa=.3)
            mavi(c, -222, -292, .34, bas=-.08 * q2, bak=(-.8, ara(.1, .8, q)), duygu="saskin" if t < s + 2.7 else "gul", kol1=.6 + .8 * q3, kol2=-.6, kirp=kirp(t, 1.8), kasa=.6 * (1 - q3))
            for i, xx in enumerate((-265, -160, -60)):
                d.cali(i + 1, ("#64a04e", "#82b85c"), boyali=.1).koy(c, xx, -262 - 34 * (i > 0) + 10 * (i == 2), 0, .33)
        cinar_govde(c, ustu, faz, .30 * yur, 1.4)
        cinar_bas(c, -418, -26 + 5 * math.sin(t * 2), k=1.5, don=ara(-.05, .13, q2) + .02 * math.sin(t * 2.4), agiz=ses("cinar", T), bak=(ara(-.4, .75, gecis(t, s, s + .4)), ara(.1, -.75, gecis(t, s, s + .4))),
                  kirp=kirp(t, 2.1), kasa=.15)
        c.restore()
        for i, xx in enumerate((60, 420, 900, 1240)):
            d.cali(i + 1, ("#5e9442", "#86bf62"), boyali=.11, cicek=("#e8505b", "#f7c548", "#fdf6e6", "#b58ad6")[i]).koy(c, xx + kay, 1560, 0, 1.0)


# ---------------- 8: güneşli orman, gölge ----------------
def golge(c, t, D, T):
    s11, s12, s13 = BASY("s11"), BASY("s12"), BASY("s13")
    uz = gecis(t, s12 - .1, s12 + .4) * (1 - gecis(t, s13, s13 + .3))
    mut = gecis(t, s13 + .1, s13 + .45)
    z = 1.0 + .07 * gecis(t, s12, s13) - .02 * mut
    with kam(c, z, 540, 930, .15):
        d.gok(("#4f9fe0", "#a5dbef", "#eafbe0"), boyali=.04).koy(c, 540, 960)
        d.bulut(ip=False).koy(c, 420 + t * 6, 420, 0, 1.0)
    YE = ("#4f9a45", "#74bd52", "#a2dc6a")
    with kam(c, z, 540, 930, .4):
        d.tepe(4, "#9fd67c", boyali=.07).koy(c, 540, 900)
        for i, (x, b) in enumerate(((330, .7), (520, .55))):
            d.agac(i + 1, ("#6fb95a", "#92d070", "#bfe98c"), bulanik=1.5).koy(c, x, 960, .01 * math.sin(t + i), b)
    with kam(c, z, 540, 930, .7):
        d.dere(boyali=.05).koy(c, 540, 1010)
        for x, y, b in ((420, 1060, .8), (600, 1090, .7), (250, 1110, 1.0)):
            d.tas().koy(c, x, y, 0, b)
        d.agac(5, YE, govde="#8a6a4a", k=2.2).koy(c, 40, 1180, .01 * math.sin(t * 1.2), 2.2)
        d.agac(6, YE, govde="#8a6a4a", k=2.2).koy(c, 1090, 1100, .01 * math.sin(t * 1.2 + 1), 2.1)
    with kam(c, z, 540, 930):
        d.tepe(12, "#7cc155", ot="#549a3e", dalga=25, boyali=.06).koy(c, 540, 1210)
        for x0, gen, al in ((250, 90, .17), (470, 130, .13), (700, 70, .15)):  # yaprakların arasından inen ışık
            c.move_to(x0, -100)
            c.line_to(x0 + gen, -100)
            c.line_to(x0 + gen * 2.6 - 330, 1420)
            c.line_to(x0 - 380, 1420)
            c.close_path()
            c.set_source_rgba(1, .97, .7, al * (.8 + .2 * math.sin(t * 1.3 + x0)))
            c.fill()
        # yerdeki ışık lekeleri
        for i in range(9):
            elips(c, 90 + i * 118, 1330 + 70 * math.sin(i * 2.1), 58, 15)
            c.set_source_rgba(1, 1, .7, .20)
            c.fill()
        sar = gecis(t, s13 - .05, s13 + .3)
        c.save()
        c.translate(1010, 1010 + 6 * math.sin(t * 1.8))
        from kuklalar import _cinar
        _cinar(1.4)["kabuk"].koy(c, 560, 150, 0, 1.5)
        c.restore()
        cinar_bas(c, 1015, 905 + 8 * math.sin(t * 1.8) + 22 * uz + 50 * sar, 1.5, k=2.0, don=ara(-.02, -.09, uz) + .05 * mut + .02 * math.sin(t * 9) * mut, agiz=ses("cinar", T), duygu="uzgun" if uz > .5 and mut < .3 else "gul",
                  bak=(-.7, ara(.55, .95, uz)), kirp=max(kirp(t, 2.4), .32 * uz, 1.05 * (mut > .6)), kasa=.9 * uz)
        mx = 178
        yer_golge(c, mx, 1465, 140)
        mavi(c, mx, 1465, .82, bas=.05 + .03 * math.sin(t * 2.6), agiz=ses("mavi", T), bak=(.85, -.75), duygu="uzgun" if s12 < t < s13 else "gul", kasa=.7 * uz, kirp=kirp(t, 1.1),
             kol1=.3 + 1.9 * mut, kol2=-.4 - 1.9 * mut, zip=30 * abs(math.sin(t * 8)) * mut)
        px = ara(410, 465, sar)
        yer_golge(c, px, 1490, 150)
        pitir(c, px, 1490, .84, bas=ara(.05, .16, sar), agiz=ses("pitir", T), bak=(.8, -.7), kasa=.6 * uz, duygu="uzgun" if s12 < t < s13 else "gul", kirp=max(kirp(t, .3), 1.05 * (mut > .85)),
              zip=26 * abs(math.sin((t - s13) * 8)) * sar * (1 - mut), kol1=(ara(.3, -1.2, sar), ara(.2, -.6, sar)), kol2=(ara(-.3, -2.1, sar), ara(-.2, -.5, sar)), kuyruk=.12 * math.sin(t * ara(3, 11, sar)))
        for i in range(32):
            u = t - s13 - .25 - i * .03
            if 0 < u:
                a = -math.pi * (.05 + .9 * ((i * 7) % 16) / 15)
                m = (330 + 75 * ((i * 5) % 6)) * (1 - math.exp(-2.4 * u))
                xx, yy = 600 + math.cos(a) * m, 930 + math.sin(a) * m + 190 * u * u
                d.yaprak(("#f27a93", "#ffd23f", "#fdf6e6", "#86d06a")[i % 4], 1.4, 1 if i % 2 else 0).koy(c, xx, yy, u * (i % 5 - 2) * 2, 1.4)


# ---------------- 9: ertesi sabah, ev de sırtında ----------------
def sabah(c, t, D, T):
    s = BASY("s14")
    q = yumusak(sinir((t - .35) / 1.9))
    son = gecis(t, D - .62, D - .02)
    lz = ara(ara(0, 1, q), 0, son)
    z = math.exp(ara(math.log(1.30), math.log(.25), lz))
    x, y = ara(0, -225, lz), ara(-50, 900, lz)
    faz = t * -4.6
    zp = -9 * abs(math.sin(faz))
    d.gok(("#4a5fa8", "#c98fb0", "#ffd3a0")).koy(c, 540, 960)
    k = lambda p: 1 + (z - 1) * p
    c.save()
    c.translate(540, 960)
    d.gunes(k=1.2).koy(c, 270, ara(-250, -480, lz), t * .1, 1.2)
    for i, (bx, by, bb) in enumerate(((-300, -560, .8), (120, -700, .6))):
        d.bulut(ip=False).koy(c, bx + t * 12, by, 0, bb)
    kay = 34 * t
    yy = ara(420, 60, lz)
    d.dag("#8fa9cf").koy(c, -260 + kay * .3, yy + 60, 0, .95)
    d.dag("#7f9ac6").koy(c, 330 + kay * .3, yy + 80, 0, .8)
    d.tepe(4, "#eef2f8").koy(c, kay * .5, yy + 70)
    d.tepe(9, "#dfe6f4").koy(c, kay * .8, yy + 190)
    d.tepe(12, "#c9d6ec", dalga=25).koy(c, kay, yy + 420)
    c.restore()
    with kam(c, 1):
        c.translate(540, 960)
        c.scale(z, z)
        c.translate(-x, -y + zp * lz)
        c.save()
        c.translate(60, 1690)
        c.scale(3, 3)
        yer_golge(c, 0, 290 - zp * lz / 3, 520, 44, .32)

        def ustu(c):
            sirt_ustu(c, t, True)
            mavi(c, -262, -262, .36, bas=.05 * math.sin(t * 3), duygu="gul", bak=(.8, -.6), kol1=.5, kol2=-1.7 - .4 * math.sin(t * 8), kirp=kirp(t, 1.0))
            d.cali(2, ("#64a04e", "#82b85c")).koy(c, -270, -226, 0, .42)
            c.save()
            c.scale(1 / 3, 1 / 3)
            c.translate(-60, -1690)
            ev_agaclari(c, t, False)
            ev(c, t, T, 1 - gecis(t, D - .5, D - .08), bak=(ara(.1, -.2, q), ara(0, .9, gecis(t, s, s + .5))), saskin=gecis(t, .3, .6), kol=.3 * math.sin(t * 5))
            c.restore()
        cinar_govde(c, ustu, faz, .28, 1.4)
        cinar_bas(c, -418, -26 + 6 * math.sin(t * 2), k=1.5, don=.05 * math.sin(t * 2.3) + .05, agiz=0, bak=(.6, -.7), kirp=1.05 if 2.4 < t < 2.75 or 3.0 < t < 3.2 else 0, kasa=0)
        c.restore()
        ev_agaclari(c, t, True) if lz < .25 else None
    asg = 900 * (1 - lz)  # önde, pencereleri ışıklı karlı köy
    d.tepe(21, "#f1f4fb", dalga=30).koy(c, 540 + kay * 1.4, 1500 + asg)
    for i, (hx, hy, hb) in enumerate(((120, 1590, 1.35), (400, 1660, 1.15), (690, 1610, 1.3), (960, 1670, 1.4))):
        if i < 3:
            d.cam(i + 1, CAM_K, kar=True, k=.9).koy(c, hx + 150 + kay * 1.4, hy + 10 + asg, 0, .62)
        d.kucuk_ev(("#c8372f", "#4c79b4", "#e9a93c", "#3f8f8a")[i], kar=True, isik=True, k=1.4).koy(c, hx + kay * 1.4, hy + asg, 0, hb)
    if son > .55:
        c.push_group()
        pencere(c, 0.0, SAHNELER[0][2], 0.0)
        c.pop_group_to_source()
        c.paint_with_alpha(yumusak((son - .55) / .45))


KALDIR = -40  # Shorts arayüzü alt şeridi kapattığı için sahneler yukarı alınır
KAYDIR = {"cam_arasi", "golge", "sabah"}  # kağıt sayfa gibi yandan gelen sahneler


def ciz(c, T):
    c.save()
    c.translate(0, KALDIR)
    for i, (ad, a, z) in enumerate(SAHNELER):
        if a <= T < z or (i == len(SAHNELER) - 1 and T >= a):
            f, t = globals()[ad], T - a
            if ad in KAYDIR and t < .30:
                on, oa, oz = SAHNELER[i - 1]
                globals()[on](c, oz - oa - .001, oz - oa, oz - .001)
                q = yumusak(t / .30)
                x = W * (1 - q)
                gr = cairo.LinearGradient(x - 70, 0, x, 0)
                gr.add_color_stop_rgba(0, .1, .05, .05, 0)
                gr.add_color_stop_rgba(1, .1, .05, .05, .45)
                c.set_source(gr)
                c.rectangle(x - 70, 0, 70, H + 200)
                c.fill()
                c.save()
                c.rectangle(x, 0, W, H + 200)
                c.clip()
                c.translate(x, 0)
                f(c, t, z - a, T)
                c.restore()
            else:
                c.save()
                f(c, t, z - a, T)
                c.restore()
            break
    c.restore()
