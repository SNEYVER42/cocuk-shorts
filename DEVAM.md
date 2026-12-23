# Kaldığımız yer

## 2026-12-23
- Depo kuruldu. Ana seri eklemli kağıt kukla, yalnız YouTube Shorts.
- Motor henüz çalıştırılmadı. Eksikleri: konuşmaya göre ağız hareketi, dikey kadraj, kendi karakterlerimiz.
- Kanal açıldı: Kıpır Kukla (UC8biopJT6TIQX-6K_S_8Zew). Profil ve banner promptları: kanal/gorsel-promptlari.md.
- Profil ve banner hazır: kanal/kipir_kukla_profil.jpg, kanal/kipir_kukla_banner.jpg. Karakterlerin temel tasarımı bu iki görsel.
- Profil ve banner YouTube'a yüklendi, kontrol edildi. Açıklama, anahtar kelime ve ayarlar: kanal/kanal-metinleri.md.
- Karar: günde 1 Shorts. B01 senaryosu yazıldı: senaryo/b01-yuruyen-orman.md.
- Karakter ses örnekleri üretildi: karakterler/kadro.md.
- Sesler seçildi: Pıtır = Zuu, Lila = Gamze, Anlatıcı = CAGLAYAN, Mavi = Bholu. Koca Çınar sesi seçim bekliyor, aday Gappu ka Bhai (karakterler/kadro.md).
- KARAR: seçilen 13 motor/stil harmanlanır, video içinde sahneden sahneye de karıştırılır. B01 sahne planı senaryo dosyasının sonunda (öneri, onay yok).
- 11:21'de kullanıcı "ilk bölümü hazırla" dedi: B01 üretildi, final/b01_yuruyen_orman.mp4 (1440x2560, 24 kare/sn, 40,5 sn, -14,5 LUFS). v2 (11:57): konuşma %12 hızlı (sahneler.py HIZ), altyazı kaldırıldı, sahne hataları düzeltildi. İzleme onayı bekliyor.
- KARAR ÖNERİSİ: çocuklar okuyamadığı için konuşma altyazısı yok; yalnız açılış yazısı (ebeveyn için) ve HAPŞUU gibi efekt yazıları var.
- Motor bizim: motor/kagit.py (kağıt dokusu, gölge), motor/kuklalar.py (Pıtır, Mavi, Koca Çınar), motor/dunya.py (mekân parçaları). reelmimic kodu KULLANILMADI, lisans yükü yok.
- Yeni bölüm yolu: bolumler/bXX/ses.json (ElevenLabs adresleri) push -> ses.yml ölçer (olcum.json + ses/) -> bolumler/bXX/sahneler.py ve ses_kur.py (b01'den kopyala, sahneleri yaz) -> `python motor/render.py bolumler/bXX kare 0 40` ile kare kontrolü -> render.yml'yi bolum ve dosya girdisiyle elle başlat -> final/.
- Müzik ve efektler ses_kur.py içinde kodla üretilir.
- Koca Çınar'ın sesi geçici: Gappu ka Bhai, kullanıcı onaylamadı. Lila'nın kuklası henüz çizilmedi.
- B02–B21 taslağı ve yapay zekâ denetim promptu: senaryo/b02-b21-yz-denetim.txt (ONAY YOK, üretim yok). Kullanıcı diğer yapay zekâlara soracak.
- 3 yapay zekâ raporu geldi ve birleştirildi: senaryo/b02-b21-son.md (v2 son metin, yayın sırasıyla; ONAYLANDI 12:51). Konuşan dere ve En küçük dev çıktı; Kasaba dümdüz ve Kaçan kağıt girdi.
- Buffer planlayıcı: paylasim/planla.py + .github/workflows/paylas.yml. Her gün 20:40'ta çalışır, plan.csv'deki `sırada` videoları günde 1, 19:00'a planlar. Onaysız video `taslak` yazılır. Anahtar GitHub secret: BUFFER_KIPIR_KUKLA (dosyaya ve sohbete yazılmaz). 23 Aralık 12:44: gerçek Buffer ile çalıştı, B01 23 Aralık 19:00 planlı. Elle: paylas.yml, mode=dry ya da live.
- Panel: index.html + .github/workflows/panel.yml, adres https://sneyver42.github.io/cocuk-shorts/ . Yayında (23 Aralık 12:51).
- Render 10 parçada paralel çalışır, sonra birleşir (render.yml). ffmpeg artık pip'ten (motor/kur.sh); apt bir parçayı 5,5 dakika bekletmişti. Yeni kurulum Actions'ta henüz denenmedi.
- KARAR 12:51: metinler uygun, Lila'nın yeni adı Defne, Koca Çınar'ın sesi (Gappu ka Bhai) kalıyor.
- 13:20: B02 Ters ev (19,8 sn), B03 Kaçan gölge (20,8 sn), B04 Her şey yapıştı (25,9 sn) ÜRETİLDİ, final/ içinde. plan.csv'de `taslak`; kullanıcı izleyip onaylayınca `sırada` yapılır, 20:40 planlayıcısı günde 1, 19:00'a koyar.
- Yeni ortak kod: motor/sahne.py (Bolum zamanlaması, geçiş, gölge silueti), motor/miks.py (müzik, efekt, karışım), kuklalar.py içinde Defne, koyun, tavuk; dunya.py içinde oda, kitap, origami, yapışan eşyalar. Yeni bölüm için b02'yi örnek al (b01 eski düzen).
- ses.json push'unda birden çok bölüm tek seferde ölçülür. Render 1,5 dakika sürüyor (kuyruk yoksa). Kare tablosu: `python motor/render.py bolumler/bXX kare ...`.
- Metinden küçük farklar: "Bir daha!" iki kez, "Sen sakın kaçma!", "Sen oyun istiyorsun!", koyun "Meee! Bu benim atkım!", tavuk "Gıt gıt gıdak! Şapkam!"; B03'te kuş buruna değil başa konuyor (yüzü kapatıyordu).
- Sırada: B02-B04 izleme onayı -> `sırada`; sonra B05, B06, B07.
