# 5 dakikalık sunum rehberi

E-postadaki süre dağılımı: 1 dakika canlı çalıştırma, 1 dakika akış şeması/mimari, 3 dakika soru-cevap ve canlı değişiklik.

## 0:00-1:00 — Deneyi çalıştır

Defterin bir kopyasını ayrı bir Colab oturumunda aç. Colab'da **Tümünü çalıştır** deyip üç sonucu göster: sınıflandırma %92,1 (35/38), K-Means ARI 0,620 ve IsolationForest 8/150. Bir cümleyle amaç: aynı veride etiketli ve etiketsiz öğrenme farkını karşılaştırmak.

## 1:00-2:00 — Akışı açıkla

`akis_semasi.md` veya PDF'deki şemayı göster. Sınıflandırma etiketleri eğitimde kullanır; K-Means ve IsolationForest etiket almaz. ARI, K-Means bittikten sonra kümeleri gerçek türlerle karşılaştıran ölçüdür.

## 2:00-5:00 — Sorular ve canlı değişiklik

Kodda `CONTAMINATION = 0.05` satırını bul. 150 × 0,10 = 15 olduğu için yaklaşık 15 aday beklediğini söyle. Değeri `0.10` yapıp IsolationForest hücresini çalıştır. Sonuç 15/150 olur. Ardından karşılaştırma/CSV hücresini de çalıştır ki yeni değer tabloya yazılsın. Sunum sonunda değeri `0.05` yapıp aynı iki hücreyi çalıştır; teslim CSV'si varsayılan 8/150 sonucuna döner.

Üç kısa cevap:

- Spam filtresi: etiket gerekir; çıktı spam/normal tahmini.
- Müşteri segmentasyonu: etiket gerekmez; çıktı küme/segment numarası.
- Sensör sapması: etiket gerekmez; çıktı incelenecek anomali adayı.

Platform açılmazsa `yedek_sunum.png` görselini sonuç özeti olarak aç. E-postadaki takvim, Perşembe şubesi için 31 Aralık 2026 saat 13.00'u; LMS yüklemesini ise sunumdan bir gün önce 23.59'a kadar belirtiyor. Kendi şuben için saati ayrıca kontrol et.
