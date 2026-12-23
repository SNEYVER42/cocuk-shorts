"""Kıpır Kukla: plan.json'daki videoları Buffer üzerinden YouTube Shorts olarak planlar (nur-yolu-videos/paylasim/planla.py'den sadeleştirildi).
MODE=dry yalnız yazar, MODE=live planlar. Buffer'da olan video ikinci kez planlanmaz. Kanal çocuklara özel: madeForKids hep açık."""
import json, os, sys, urllib.error, urllib.request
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


def var(ad):
    return [(p["status"], p["dueAt"], p["externalLink"]) for p in gonderiler() if any((a.get("source") or "").endswith("/" + ad) for a in p["assets"] or [])]


for v in json.load(open("paylasim/plan.json", encoding="utf-8")):
    zaman = datetime.fromisoformat(v["youtube"])
    if var(v["dosya"]):
        print("SONUC zaten var", v["dosya"], var(v["dosya"]))
        continue
    if zaman < datetime.now(timezone.utc) + timedelta(minutes=10):
        print("SONUC saat geçmiş, atlandı", v["dosya"])
        continue
    boy = urllib.request.urlopen(urllib.request.Request(RAW + v["dosya"], method="HEAD"), timeout=60).headers["Content-Length"]
    print("SONUC", "PLANLANIYOR" if CANLI else "DENEME", v["dosya"], boy, "bayt", zaman, v["baslik"])
    if not CANLI:
        continue
    print("SONUC yanıt", gql("mutation($i:CreatePostInput!){createPost(input:$i){__typename ... on MutationError{message}}}", {"i": {
        "channelId": kanal, "needsApproval": False, "schedulingType": "automatic", "mode": "customScheduled", "dueAt": zaman.isoformat(), "text": v["metin"],
        "assets": [{"video": {"url": RAW + v["dosya"], "metadata": {"thumbnailOffset": v["kapak_ms"]}}}],
        "metadata": {"youtube": {"type": "short", "title": v["baslik"], "categoryId": "1", "privacy": "public", "madeForKids": True, "isAiGenerated": True}}}}))
    print("SONUC Buffer'da", var(v["dosya"]))
