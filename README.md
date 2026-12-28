# BGP 215, Konu 10: Öğrenme Türleri Mini Atölyesi

Bu mini atölye, aynı Iris verisinde üç öğrenme yaklaşımını karşılaştırır: etiketli örneklerden tür tahmini, etiketsiz kümeleme ve anomali adayı bulma. Her yöntemin etikete ihtiyaç duyup duymadığını, ürettiği çıktıyı ve benzer bir gerçek kullanım alanını gösterir.

## Veri ve problem

Deney, scikit-learn içindeki Iris veri kümesini kullanır. Veri 150 çiçek örneği ve her örnek için dört ölçüm içerir. Tür etiketleri sınıflandırma modelinin eğitiminde kullanılır. K-Means ve IsolationForest bu etiketleri modele vermez; ARI metriği, K-Means kümeleri oluştuktan sonra kümelerin türlerle ne kadar örtüştüğünü değerlendirmek için hesaplanır.

Kaynak: [scikit-learn `load_iris` belgesi](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_iris.html).

## Çalıştırma

Python 3.12 ile proje klasöründe:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe iris_atolye.py
```

Karşılaştırma tablosu `outputs/karsilastirma.csv` dosyasına yazılır. Defteri Google Colab'a yükleyip **Tümünü çalıştır** ile baştan sona çalıştırabilirsiniz. Yerel Jupyter kullanıyorsanız `BGP215_Iris.ipynb` dosyasını açın ve tüm hücreleri sırayla çalıştırın. Defter de aynı göreli yola CSV üretir.

## Bulgular

| Yöntem | Etiket gerekiyor mu? | Çıktı | Nerede kullanılır? | Iris sonucu |
| --- | --- | --- | --- | --- |
| Sınıflandırma (Logistic Regression) | Evet | Çiçek türü tahmini | E-posta spam filtresi | Test doğruluğu: %92,1 (35/38) |
| K-Means | Hayır | Küme numarası | Banka müşteri segmentasyonu | ARI: 0,620; küme büyüklükleri 53, 50 ve 47 |
| IsolationForest | Hayır | İncelenecek anomali adayı | Fabrika sensör sapması | contamination=0,05 iken 8/150 örnek |

Spam filtresi ve banka/fabrika örnekleri kullanım benzetmesidir; Iris deneyi bu iş sonuçlarını ölçmez. ARI, kümelerin türlerle benzerliğini eğitimden sonra ölçer; K-Means'e etiket verilmez.

## Akış şeması

```mermaid
flowchart TD
    A["Iris verisi: 150 örnek, 4 ölçüm"]
    A --> B["Etiketli sınıflandırma dalı"]
    B --> C["%75 eğitim / %25 test; ölçekleme + Logistic Regression"]
    C --> D["Tür tahmini ve test doğruluğu"]
    A --> E["Ölçümleri ölçekle; tür etiketlerini modele verme"]
    E --> F["K-Means, k=3"]
    F --> G["Küme numarası; ARI ile sonradan değerlendirme"]
    E --> H["IsolationForest, contamination=0,05"]
    H --> I["Anomali adayları"]
    D --> J["outputs/karsilastirma.csv"]
    G --> J
    I --> J
```

## 0,05 → 0,10 demo provası

Başlangıç değeri `iris_atolye.py` dosyasında ve defterde `CONTAMINATION = 0.05` olarak kalır. Önce mevcut sonucu not edin: **8/150**. Defterin ayrı bir Colab kopyasında yalnızca bu değeri `0.10` yapın; IsolationForest hücresini ve ardından karşılaştırma/CSV hücresini çalıştırın. Bu çalıştırmada **15/150** görülür. Sunumdan sonra değeri yeniden `0.05` yapıp aynı iki hücreyi çalıştırın; teslim CSV'si varsayılan sonucu içersin.

## Sınırlılıklar

- Iris küçük ve düzenli bir eğitim veri kümesidir; spam, müşteri veya fabrika sensörü verisi değildir.
- Sınıflandırma sonucu tek bir sabit, katmanlı %75/%25 bölmeye dayanır. Test bölümünde 38 örnek vardır; farklı bölmeler farklı doğruluk verebilir.
- K-Means için küme sayısı `k=3` önceden seçilmiştir. ARI gerçek tür etiketlerini yalnızca kümeleme tamamlandıktan sonra değerlendirmede kullanır.
- Iris için doğrulanmış anomali etiketleri yoktur. IsolationForest'in işaretlediği örnekler gerçek arıza/anomali kanıtı değildir; `contamination` seçim eşiğini belirler.
- Doğruluk, ARI ve işaretlenen örnek sayısı farklı soruları yanıtlar; tek bir başarı puanı gibi karşılaştırılamaz.

## Dosyalar

- `iris_atolye.py`: terminalden çalışan deney.
- `BGP215_Iris.ipynb`: açıklamalı ve sunum provası içeren defter.
- `outputs/karsilastirma.csv`: çalıştırma sonucu.
- `yedek_sunum.png`: gerçek çalıştırma sonuçlarının sunum için yedek görseli.
- `SUNUM_REHBERI.md`: e-postadaki 5 dakikalık süreye göre kısa sunum ve canlı demo akışı.
- `akis_semasi.md`: ayrı akış şeması.
- `NOTLAR.md`: gerçekten denenenler, sorunlar/çözümler ve yapay zekâ desteği.
- `rapor.pdf`: kısa Türkçe rapor.
