import csv
from collections import Counter
from pathlib import Path
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.cluster import KMeans
from sklearn.ensemble import IsolationForest
from sklearn.metrics import accuracy_score, adjusted_rand_score

SEED = 42
X, y = load_iris(return_X_y=True)
print(f"{len(X)} örnek, {X.shape[1]} ölçüm")

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, stratify=y, random_state=SEED
)
# Ölçekleme, eğitim/test ayrımından sonra pipeline içinde öğrenilir.
classifier = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
classifier.fit(X_train, y_train)
prediction = classifier.predict(X_test)
accuracy = accuracy_score(y_test, prediction)
print(f"Test doğruluğu: {accuracy:.1%} ({sum(prediction == y_test)}/{len(y_test)})")

# Denetimsiz yöntemlere tür etiketlerini (y) vermiyoruz.
X_scaled = StandardScaler().fit_transform(X)
clusters = KMeans(n_clusters=3, n_init=10, random_state=SEED).fit_predict(X_scaled)
ari = adjusted_rand_score(y, clusters)
cluster_sizes = dict(sorted((int(cluster), int(size)) for cluster, size in Counter(clusters).items()))
print("Küme büyüklükleri:", cluster_sizes)
print(f"Türlerle küme uyumu (ARI): {ari:.3f}")

CONTAMINATION = 0.05
flags = IsolationForest(contamination=CONTAMINATION, random_state=SEED).fit_predict(X_scaled)
n_flagged = int((flags == -1).sum())
print(f"İncelenecek örnek sayısı: {n_flagged}/{len(X)}")

rows = [
    ("Sınıflandırma", "Evet", "Tür tahmini", "E-posta spam filtresi", f"Test doğruluğu: {accuracy:.1%}"),
    ("K-Means", "Hayır", "Küme numarası", "Banka müşteri segmentasyonu", f"ARI: {ari:.3f}"),
    ("IsolationForest", "Hayır", "Anomali adayı", "Fabrika sensör sapması", f"İşaretlenen örnek: {n_flagged}/{len(X)}"),
]
out = Path("outputs")
out.mkdir(exist_ok=True)
with (out / "karsilastirma.csv").open("w", encoding="utf-8-sig", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Yöntem", "Etiket gerekli mi?", "Çıktı", "Kullanım örneği", "Iris sonucu"])
    writer.writerows(rows)
for row in rows:
    print(" | ".join(row))
