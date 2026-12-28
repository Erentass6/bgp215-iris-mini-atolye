# Deneme notları

- Verilen `iris_atolye.py`, `BGP215_Iris.ipynb`, `requirements.txt` ve başlangıç CSV'sini projeye aldım; mevcut deney akışını korudum.
- İlk Python ortamında `scikit-learn` kurulu değildi; proje klasöründe `.venv` oluşturdum ve denemeyi `scikit-learn 1.10.0` ile çalıştırdım.
- Defteri yürütmek için ilk kernel kaydı, yazma izni olmayan kullanıcı `.ipython` klasörüne erişmeye çalıştı; `IPYTHONDIR` değerini proje içindeki `.venv` klasörüne yöneltip kernel'i yeniden kaydettim.
- İlk PDF oluşturma denemesinde akış kutusunun çizgi kalınlığını yanlış parametreye verdim; çizgi kalınlığını ayrı ayarlayıp PDF'yi yeniden ürettim ve sayfaları görsel olarak kontrol ettim.
- `iris_atolye.py` çalıştırmasında 150 örnek, 4 ölçüm, 35/38 doğru sınıflandırma, ARI 0,620, 53/50/47 küme büyüklüğü ve varsayılan 0,05 değerinde 8/150 anomali adayı gördüm.
- Defteri ilk hücresinden son hücresine kadar aynı ortamda çalıştırdım; ürettiği `outputs/karsilastirma.csv`, Python dosyasının oluşturduğu CSV ile bayt düzeyinde aynıydı.
- 0,10 provasını ayrı geçici kopyalarda yaptım; hem `.py` hem defter 15/150 sonucu verdi ve iki CSV de birbiriyle eşleşti.
- Teslimdeki varsayılanı 0,05 bıraktım; son CSV bu değerle yeniden üretildi.
- Kodun açıklaması ve rapor metni hazırlanırken ChatGPT/Codex yapay zekâ desteği kullanıldı; rapordaki sayılar çalıştırılmış dosyalardan alındı.

## Son kontrol

Git, CSV dosyasındaki Windows satır sonlarını depoya yazarken değiştiriyordu. CSV için otomatik dönüşümü kapatıp dosyayı yeniden ekledim. Deneyi ve defteri ayrı dizinlerde çalıştırdım. İki sürüm de 0,05 ve 0,10 için kendi aralarında aynı baytları üretti. Son kontrollerde, rapor ve sunum hazırlığında da yapay zekâ desteği aldım.
