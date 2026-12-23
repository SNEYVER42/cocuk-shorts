"""Toplu seslendirmeyi repliklere böler: bolumler/toplu/*.json -> bolumler/bXX/ses/*.flac + olcum.json (var olanlara eklenir).
Girdi: [{"url", "satirlar": [[bölüm, id, kim, metin], ...]}]; satırlar kayıttaki sırayla. Kesim yeri, yazıya dökümle eşlenip en sessiz ana konur."""
import difflib, json, re, subprocess, sys, urllib.request, wave
from pathlib import Path
import numpy as np
from faster_whisper import WhisperModel

SR, FPS = 48000, 24
model = WhisperModel("medium", device="cpu", compute_type="int8")
sade = lambda s: re.sub(r"[^a-zçğıöşü]", "", s.replace("I", "ı").replace("İ", "i").lower().replace("â", "a"))
benzer = lambda a, b: difflib.SequenceMatcher(None, a, b).ratio()


def kelimeler(x, **ek):
    seg, _ = model.transcribe(x[:len(x) // 3 * 3].reshape(-1, 3).mean(1), language="tr", word_timestamps=True, condition_on_previous_text=False, **ek)
    return [(k.word.strip(), k.start, k.end) for s in seg for k in s.words]


def esle(bek, duy):
    """bek: [(satır no, kelime)], duy: kelimeler -> satır başına duyulan ilk/son kelime sırası."""
    n, m = len(bek), len(duy)
    P = np.zeros((n + 1, m + 1))
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            P[i, j] = max(P[i - 1, j], P[i, j - 1], P[i - 1, j - 1] + max(0, benzer(bek[i - 1][1], sade(duy[j - 1][0])) - .35))
    i, j, S = n, m, {}
    while i and j:
        if P[i, j] == P[i - 1, j]:
            i -= 1
        elif P[i, j] == P[i, j - 1]:
            j -= 1
        else:
            i, j = i - 1, j - 1
            S.setdefault(bek[i][0], []).append(j)
    return {k: (min(v), max(v)) for k, v in S.items()}


def isle(is_):
    ham = Path("/tmp/toplu.mp3")
    ham.write_bytes(urllib.request.urlopen(is_["url"], timeout=90).read())
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", ham, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], check=True, capture_output=True).stdout
    x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    L, duy = is_["satirlar"], kelimeler(x)
    E = esle([(i, sade(w)) for i, s in enumerate(L) for w in s[3].split() if sade(w)], duy)
    adim = SR // 100
    guc = np.convolve([np.sqrt(np.mean(x[i:i + adim] ** 2)) for i in range(0, len(x), adim)], np.ones(12) / 12, "same")
    W = {i: (duy[a][1], duy[b][2]) for i, (a, b) in E.items()}
    for i in range(len(L)):  # "Hık!", "Gıdı gıdı" gibi tanınmayan satır: komşuların arasındaki en gürültülü ada
        if i in W:
            continue
        a = W[i - 1][1] if i - 1 in W else 0
        b = min((v[0] for k, v in W.items() if k > i), default=len(x) / SR)
        g = guc[int(a * 100) + 5:int(b * 100) - 5]
        yer = np.where(g > max(g.max() * .12, .004))[0] if len(g) else []
        if not len(yer):
            sys.exit(f"HATA satır bulunamadı: {L[i]}\nduyulan: {' '.join(k[0] for k in duy)}")
        kop = np.where(np.diff(yer) > 28)[0]  # 0,28 sn sessizlikte ada biter
        W[i] = (a + .05 + yer[0] / 100, a + .05 + (yer[kop[0]] if len(kop) and i + 1 not in W else yer[-1]) / 100)
        print("SONUC TAHMİN", L[i], [round(v, 2) for v in W[i]])
    kes = [0]
    for i in range(len(L) - 1):
        a, b = W[i][1] - .15, W[i + 1][0] + .10
        # iki kelime arasındaki en uzun/en derin sessizlik
        p, q = int(max(0, a) * 100), max(int(a * 100) + 3, int(b * 100))
        kes.append((p + int(np.argmin(guc[p:q]))) * adim)
    kes.append(len(x))
    for (bol, id_, kim, metin), a, z in zip(L, kes, kes[1:]):
        yield bol, id_, kim, metin, x[a:z]


def yaz(bol, id_, kim, metin, x):
    b = Path("bolumler") / bol
    (b / "ses").mkdir(parents=True, exist_ok=True)
    n = SR // FPS
    env = np.array([np.sqrt(np.mean(x[i:i + n] ** 2)) for i in range(0, len(x), n)])
    ses = np.where(env > max(env.max() * .04, .003))[0]
    x = x[max(0, ses[0] - 1) * n:min(len(x), (ses[-1] + 4) * n)]
    x = x / max(np.abs(x).max(), 1e-6) * .89
    w = f"/tmp/{id_}.wav"
    with wave.open(w, "wb") as f:
        f.setparams((1, 2, SR, 0, "NONE", ""))
        f.writeframes((x * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", w, "-c:a", "flac", b / "ses" / f"{id_}.flac"], check=True)
    o = b / "olcum.json"
    d = json.loads(o.read_text()) if o.exists() else {}
    duy = [[k, round(a, 2), round(z, 2)] for k, a, z in kelimeler(x, temperature=0, beam_size=1, max_new_tokens=60)]
    d[id_] = dict(kim=kim, metin=metin, sure=round(len(x) / SR, 3), duyulan=duy, zarf=[round(float(np.sqrt(np.mean(x[i:i + n] ** 2))), 4) for i in range(0, len(x), n)])
    o.write_text(json.dumps(d, ensure_ascii=False))
    s = " ".join(k[0] for k in duy)
    print("SONUC", bol, id_, kim, f"{len(x) / SR:.2f}", "TAMAM" if benzer(sade(metin), sade(s)) > .75 else "BAK", "|", metin, "|", s, flush=True)


ISLER = json.loads(Path(sys.argv[1]).read_text())
for is_ in ISLER if len(sys.argv) < 3 else [ISLER[int(sys.argv[2])]]:  # 2. değer: yalnız o kayıt (paralel çalışma)
    for s in isle(is_):
        yaz(*s)
