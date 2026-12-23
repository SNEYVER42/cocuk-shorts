"""Kıpır Kukla günlük planlayıcı: plan.csv'de "sırada" olan videoları Buffer'dan YouTube Shorts'a planlar, günde 1, 19:00.
Yalnız "sırada" satırlar girer (onaysız video "taslak" kalır). Açıklama metin.json'da. Buffer'da olan video ikinci kez planlanmaz.
plan.csv'yi Buffer'la eşitler: planlı saat, paylaşıldı günü, YouTube adresi. MODE=dry yalnız yazar, MODE=live planlar.
Kanal çocuklara özel: madeForKids hep açık."""
import csv, json, os, subprocess, sys, urllib.error, urllib.request
from datetime import datetime, timedelta, timezone

CANLI = os.environ.get("MODE") == "live"
RAW = "https://raw.githubusercontent.com/SNEYVER42/cocuk-shorts/main/final/"


def gql(q, v=None):
    r = urllib.request.Request("https://api.buffer.com", json.dumps({"query": q, "variables": v or {}}).encode(),
                               {"Authorization": "Bearer " + os.environ["T"].strip(), "Content-Type": "application/json", "User-Agent": "kipir-kukla"})
    try:
        d = json.load(urllib.request.urlopen(r, timeout=90))
    except urllib.error.HTTPError as e:
        sys.exit(f"HATA HTTP {e.code} {e.read().decode()[:600]}")
    if d.get("errors"):
        sys.exit("HATA " + json.dumps(d["errors"], ensure_ascii=False)[:900])
    return d["data"]


if not os.environ.get("T", "").strip():
    sys.exit("HATA secret BUFFER_KIPIR_KUKLA bulunamadı ya da boş")
org, = gql("{account{organizations{id}}}")["account"]["organizations"]
kanallar = gql("query($o:OrganizationId!){channels(input:{organizationId:$o}){id service name displayName}}", {"o": org["id"]})["channels"]
print("SONUC hesaplar", [(c["service"], c["name"], c["displayName"]) for c in kanallar])
yt = [c for c in kanallar if c["service"] == "youtube" and "kukla" in f"{c['name']} {c['displayName']}".lower()]
if len(yt) != 1:
    sys.exit("HATA bu Buffer hesabında Kıpır Kukla YouTube kanalı yok (ya da birden çok var)")
kanal = yt[0]["id"]


def gonderiler():  # shortcut: son 100 gönderi, kanal 100'ü geçince sayfalama ekle
    d = gql("query($o:OrganizationId!,$c:[ChannelId!]){posts(input:{organizationId:$o,filter:{channelIds:$c,status:[scheduled,sending,sent,draft,error]},sort:[{field:dueAt,direction:desc}]},first:100){edges{node{id status dueAt text externalLink assets{source}}}}}", {"o": org["id"], "c": [kanal]})
    return [e["node"] for e in d["posts"]["edges"]]


TR = timezone(timedelta(hours=3))
AY = ["Oca", "Şub", "Mar", "Nis", "May", "Haz", "Tem", "Ağu", "Eyl", "Eki", "Kas", "Ara"]
yerel = lambda p: datetime.fromisoformat(p["dueAt"].replace("Z", "+00:00")).astimezone(TR)
gun = lambda t: f"{t.day} {AY[t.month - 1]}"
METIN = json.load(open("paylasim/metin.json", encoding="utf-8"))
FINAL = set(subprocess.check_output(["git", "ls-tree", "-r", "--name-only", "HEAD", "final/"], text=True).replace("final/", "").split())
with open("paylasim/plan.csv", encoding="utf-8") as f:
    oku = csv.DictReader(f)
    satirlar, sutun = list(oku), oku.fieldnames


def esitle():
    """Buffer'daki durumu satırlara yazar, planlı saatleri döndürür."""
    hepsi = gonderiler()
    for r in satirlar:
        for p in hepsi:
            if not any((a.get("source") or "").endswith("/" + r["dosya"]) for a in p["assets"] or []):
                continue
            if p["status"] == "sent":
                r["durum"], r["youtube_url"] = f"paylaşıldı {gun(yerel(p))}", p["externalLink"] or r["youtube_url"]
            elif p["status"] in ("scheduled", "sending"):
                r["durum"] = f"{gun(yerel(p))} {yerel(p):%H:%M} planlı"
            else:
                print("SONUC DİKKAT Buffer'da", p["status"], r["dosya"])
                r["durum"] = "taslak"  # hata/taslak gönderi: elle bakılmadan yeniden planlanmaz
            break
    return [p for p in hepsi if p["dueAt"] and p["status"] in ("scheduled", "sending", "sent")]


for t in ("Post", "PostMetadata", "YoutubePostMetadata"):
    d = gql('{__type(name:"%s"){fields{name} possibleTypes{name}}}' % t)["__type"]
    print("SONUC tip", t, d and [x["name"] for x in (d["fields"] or []) + (d["possibleTypes"] or [])])
print("SONUC oku", json.dumps(gql("query($o:OrganizationId!,$c:[ChannelId!]){posts(input:{organizationId:$o,filter:{channelIds:$c}},first:5){edges{node{status dueAt metadata{__typename ... on YoutubePostMetadata{title madeForKids isAiGenerated privacy}}}}}}", {"o": org["id"], "c": [kanal]}), ensure_ascii=False))
dolu = esitle()
dolu_gun = {yerel(p).date() for p in dolu}
bos = 10 - sum(p["status"] == "scheduled" for p in dolu)  # ücretsiz Buffer: kanal başına en çok 10 planlı
simdi = datetime.now(TR)
zaman = simdi.replace(hour=19, minute=0, second=0, microsecond=0)
yeni = 0
for r in [r for r in satirlar if r["durum"] == "sırada"]:
    if bos <= 0:
        break
    if r["dosya"] not in FINAL or r["dosya"] not in METIN:
        print("SONUC ATLANDI, video ya da açıklama yok:", r["dosya"])
        continue
    while zaman.date() in dolu_gun or zaman < simdi + timedelta(minutes=15):
        zaman += timedelta(days=1)
    v = METIN[r["dosya"]]
    print("SONUC", "PLANLANIYOR" if CANLI else "DENEME", r["dosya"], zaman, r["baslik"])
    dolu_gun.add(zaman.date())
    bos -= 1
    if CANLI:
        y = gql("mutation($i:CreatePostInput!){createPost(input:$i){__typename ... on MutationError{message}}}", {"i": {
            "channelId": kanal, "needsApproval": False, "schedulingType": "automatic", "mode": "customScheduled", "dueAt": zaman.isoformat(), "text": v["metin"],
            "assets": [{"video": {"url": RAW + r["dosya"], "metadata": {"thumbnailOffset": v["kapak_ms"]}}}],
            "metadata": {"youtube": {"type": "short", "title": r["baslik"], "categoryId": "1", "privacy": "public", "madeForKids": True, "isAiGenerated": True}}}})["createPost"]
        print("SONUC yanıt", y)
        if y.get("message"):
            sys.exit("HATA Buffer kabul etmedi")
        yeni += 1
if CANLI:
    if yeni:
        esitle()
    with open("paylasim/plan.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, sutun, lineterminator="\n")
        w.writeheader()
        w.writerows(satirlar)
print("SONUC", [(r["dosya"], r["durum"], r["youtube_url"]) for r in satirlar])
