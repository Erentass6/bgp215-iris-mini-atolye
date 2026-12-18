# Deney akış şeması

```mermaid
flowchart TD
    A["Iris verisi\n150 örnek, 4 ölçüm"]
    A --> B["Sınıflandırma dalı\nEtiket kullanılır"]
    B --> C["Katmanlı %75 eğitim / %25 test\nStandardScaler + Logistic Regression"]
    C --> D["Tür tahmini\nTest doğruluğu"]
    A --> E["Ölçümleri ölçekle\nEtiketleri modele verme"]
    E --> F["K-Means\nk = 3"]
    F --> G["Küme numarası\nARI sonradan hesaplanır"]
    E --> H["IsolationForest\ncontamination = 0,05"]
    H --> I["Anomali adayı\n8 / 150"]
    D --> J["outputs/karsilastirma.csv"]
    G --> J
    I --> J
```

K-Means ve IsolationForest, `y` tür etiketleri olmadan çalışır. ARI yalnızca K-Means çıktısı hazır olduktan sonra tür etiketleriyle değerlendirme yapmak için kullanılır.
