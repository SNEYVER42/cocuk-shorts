"""Replikleri indirir, baş/son sessizliği kırpar, süreyi, ses zarfını ve yazıya dökümü olcum.json'a yazar."""
import json, subprocess, sys, urllib.request, wave
from pathlib import Path
import numpy as np

SR, FPS = 48000, 24
b = Path(sys.argv[1])
out = b / "ses"
out.mkdir(exist_ok=True)
from faster_whisper import WhisperModel
model = WhisperModel("small", device="cpu", compute_type="int8")
olcum = {}
for r in json.loads((b / "ses.json").read_text()):
    ham = Path(f"/tmp/{r['id']}.mp3")
    ham.write_bytes(urllib.request.urlopen(r["url"], timeout=60).read())
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", ham, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"],
                         check=True, capture_output=True).stdout
    x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    n = SR // FPS
    env = np.array([np.sqrt(np.mean(x[i:i + n] ** 2)) for i in range(0, len(x), n)])
    ses = np.where(env > max(env.max() * 0.04, 0.003))[0]
    a, z = max(0, ses[0] - 1) * n, min(len(x), (ses[-1] + 4) * n)
    x = x[a:z]
    x = x / max(np.abs(x).max(), 1e-6) * 0.89
    env = [round(float(np.sqrt(np.mean(x[i:i + n] ** 2))), 4) for i in range(0, len(x), n)]
    wav = Path(f"/tmp/{r['id']}.wav")
    with wave.open(str(wav), "wb") as w:
        w.setparams((1, 2, SR, 0, "NONE", ""))
        w.writeframes((x * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", wav, "-c:a", "flac", out / f"{r['id']}.flac"], check=True)
    x16 = x[:len(x) // 3 * 3].reshape(-1, 3).mean(1)  # 48k -> 16k
    seg, _ = model.transcribe(x16, language="tr", word_timestamps=True)
    kel = [[k.word.strip(), round(k.start, 2), round(k.end, 2)] for s in seg for k in s.words]
    olcum[r["id"]] = dict(kim=r["kim"], metin=r["metin"], sure=round(len(x) / SR, 3), duyulan=kel, zarf=env)
(b / "olcum.json").write_text(json.dumps(olcum, ensure_ascii=False))
