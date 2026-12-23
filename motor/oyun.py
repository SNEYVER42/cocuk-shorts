"""Kısa sahne yazımı: oyuncu durumları zaman anahtarlarıyla verilir, ağız/göz/yürüyüş/gölge kendiliğinden gelir.

oyna(B, c, t, T, "pitir", [(0, dict(x=300, y=1500, poz="dur")), (1.2, dict(poz="sasir", bak=(.8, 0)))], b=1.0)
Anahtar t anında başlar, s saniyede (varsayılan .3) yeni duruma geçer. Yazılmayan değer önceki durumdan gelir.
"""
import math

from kagit import ara, gecis, sinir
from kuklalar import defne, hayvan, mavi, pitir
from sahne import kirp, yer_golge, zipla

POZ = {
    "dur": ((.30, .25), (-.30, -.25)), "sasir": ((1.05, .95), (-1.05, -.95)), "kork": ((1.9, .7), (-1.9, -.7)), "sevin": ((2.45, .25), (-2.45, -.25)),
    "sag": ((.40, .35), (-1.55, -.10)), "sol": ((1.55, .10), (-.40, -.35)), "yukari": ((.40, .35), (-2.6, -.10)), "yukari_sol": ((2.6, .10), (-.40, -.35)),
    "el": ((.30, .25), (-2.35, -.45)), "tut": ((.35, -1.35), (-.35, 1.35)), "tasi": ((2.75, .15), (-2.75, -.15)), "bel": ((.85, -1.5), (-.85, 1.5)),
    "sarkar": ((2.95, 0), (-2.95, 0)), "sus": ((.35, .3), (-.75, -2.0)), "sar_sag": ((-1.3, -.5), (-1.8, -.3)), "sar_sol": ((1.8, .3), (1.3, .5)),
}
KUKLA = dict(pitir=pitir, mavi=mavi, defne=defne)
ILK = dict(x=540, y=1500, poz="dur", bak=(0, 0), bas=0.0, egim=0.0, kasa=0.0, zip=0.0, titre=0.0, b=1.0, goz=0.0, agiz=0.0, duygu="gul", s=.3)


def _kar(a, b, q):
    if isinstance(a, tuple):
        return tuple(_kar(p, r, q) for p, r in zip(a, b))
    return ara(a, b, q) if isinstance(a, (int, float)) and isinstance(b, (int, float)) else (b if q > .5 else a)


def durum(t, kareler):
    """t anındaki tüm değerler + yatay hız (px/sn)."""
    def tek(t):
        o, hedef = dict(ILK), dict(ILK)
        o["poz"] = hedef["poz"] = POZ["dur"]
        for t0, y in kareler:
            if t < t0 and t0 > 0:
                break
            y = dict(y)
            sure = y.pop("s", .3)
            if "poz" in y and isinstance(y["poz"], str):
                y["poz"] = POZ[y["poz"]]
            onceki, hedef = o, {**hedef, **y}
            q = 1 if t0 <= 0 else gecis(t, t0, t0 + sure)
            o = {k: _kar(onceki[k], hedef[k], q) for k in hedef}
        return o
    o = tek(t)
    o["hiz"] = (tek(t + .02)["x"] - tek(t - .02)["x"]) / .04 if t > .02 else 0
    return o


def oyna(B, c, t, T, kim, kareler, k=None, golge=True, faz=0.0, ses=None, **ek):
    """Kuklayı çizer, durumunu döndürür. ek: kuklaya doğrudan gidenler (yarim, eller...)."""
    temel = {a: ek.pop(a) for a in list(ek) if a in ILK}  # b=, bas= gibi sabitler ilk kareye işlenir
    o = durum(t, [(kareler[0][0], {**temel, **kareler[0][1]}), *kareler[1:]])
    yur = sinir(abs(o["hiz"]) / 160)
    ad = math.sin(t * 13 + faz) * .5 * yur
    zp = o["zip"] * abs(math.sin(t * 9 + faz)) + 10 * abs(math.sin(t * 13 + faz)) * yur
    for r, q in B.olc.items():  # replik başında küçük sıçrama: tepki okunur
        if q["kim"] == (ses or kim) and not (ek.get("yarim") or o["egim"]):
            zp += zipla(T, B.bas[r] - .04, 1, .28, 26)
    if golge:
        yer_golge(c, o["x"], o["y"] + 2, (170 if kim != "mavi" else 150) * o["b"] * (1 - min(.5, zp / 400)))
    (u1, a1), (u2, a2) = o["poz"]
    sal = .05 * math.sin(t * 2.3 + faz)
    ag = max(B.ses(ses or kim, T), o["agiz"])
    ortak = dict(bas=o["bas"] + .035 * math.sin(t * 2.1 + faz), bacak=(ad, -ad), zip=zp, agiz=ag, duygu=o["duygu"], bak=o["bak"], kirp=max(o["goz"], kirp(t, faz + .7)), kasa=o["kasa"], egim=o["egim"], k=k or max(1, o["b"]))
    x = o["x"] + o["titre"] * math.sin(t * 38 + faz)
    if kim == "mavi":
        mavi(c, x, o["y"], o["b"], kol1=u1 + a1 * .45 + ad + sal, kol2=u2 + a2 * .45 + ad - sal, **{**ortak, **ek})
    else:
        if kim == "pitir":
            ortak["kuyruk"] = .13 * math.sin(t * (5 + 6 * sinir(o["zip"] / 20)) + faz)
        KUKLA[kim](c, x, o["y"], o["b"], kol1=(u1 + ad + sal, a1), kol2=(u2 + ad - sal, a2), **{**ortak, **ek})
    return o


def hayv(B, c, t, T, tur, kareler, k=1.3, faz=0.0, **ek):
    o = durum(t, kareler)
    zp = o["zip"] * abs(math.sin(t * 9 + faz)) + 14 * abs(math.sin(t * 13 + faz)) * sinir(abs(o["hiz"]) / 160)
    yer_golge(c, o["x"], o["y"] + 2, 110 * o["b"])
    hayvan(c, tur, o["x"], o["y"], o["b"], k=k, zip=zp, bas=o["bas"], agiz=max(B.ses(tur, T), o["agiz"]), bak=o["bak"], kirp=max(o["goz"], kirp(t, faz)), egim=o["egim"], **ek)
    return o
