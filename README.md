# Müşteri Segmentasyonu — Denetimsiz Öğrenme (Clustering)

**Makine Öğrenmesi Final Projesi**

Bir alışveriş merkezinin müşterilerini, **etiketsiz (denetimsiz)** biçimde davranış
ve demografik özelliklerine göre anlamlı **segmentlere** ayıran uçtan uca bir kümeleme
projesi. Amaç: pazarlama ve müşteri ilişkileri kararlarını besleyecek doğal müşteri
gruplarını keşfetmek.

> Tüm analiz tek bir Jupyter defterinde adım adım, Türkçe açıklamalarla sunulur:
> [`musteri_segmentasyonu.ipynb`](musteri_segmentasyonu.ipynb)

---

## İçerik (işlenen ders konuları)

| Konu | Yöntem |
|------|--------|
| Uzaklık & özellik ölçekleme | `StandardScaler` (Z-skoru) |
| **8 kümeleme algoritması** | K-Means, Hiyerarşik (Ward), DBSCAN, GMM, **Spectral, OPTICS, Affinity Propagation, Fuzzy C-Means** |
| Optimal küme sayısı | **Elbow (WCSS)** + **Silhouette** + **Gap istatistiği** |
| Boyut indirgeme & görselleştirme | **PCA** ve **t-SNE** (2B) |
| İç geçerlilik indeksleri | Silhouette, Calinski-Harabasz, Davies-Bouldin, **Dunn**, **RUI** (R. Tanju Sirmen) |
| Dış / uyum indeksleri | **ARI, NMI, Fowlkes-Mallows** (algoritmalar arası uyum) |
| Yorumlama | Segment profilleme + iş stratejisi önerileri |

---

## Veri Seti — Gerçek "Mall Customers"

Denetimsiz öğrenmenin klasik kıyaslama veri setlerinden biri: **200 gerçek müşteri**.
Veri [`data/mall_customers.csv`](data/mall_customers.csv) içinde gelir; dosya yoksa
defterdeki `veri_yukle()` fonksiyonu onu otomatik **indirir ve temizler**.

| Sütun | Açıklama |
|-------|----------|
| `CustomerID` | Müşteri kimliği |
| `Gender` | Cinsiyet (Kadın/Erkek) — profil çıkarımında kullanılır |
| `Age` | Yaş |
| `Annual_Income_k` | Yıllık gelir (bin $) |
| `Spending_Score` | Harcama skoru (1–100) |

> **Gerçek veride doğru etiket (ground truth) yoktur.** Bu, ders notlarındaki
> *"No Ground Truth"* durumudur; bu yüzden kümeleme kalitesi **dış indekslerle değil,
> iç geçerlilik indeksleri + iş yorumu** ile değerlendirilir. *(Orijinal kaynakta
> sütunlar "Genre", "Annual Income (k$)" vb. adlarla geçer; okunabilirlik için
> yeniden adlandırıldı ve cinsiyet Türkçeleştirildi.)*

---

## Proje Yapısı

```
makine öğrenmesi 3.0/
├── musteri_segmentasyonu.ipynb   # Ana proje defteri (uçtan uca analiz)
├── data/
│   └── mall_customers.csv        # Gerçek Mall Customers verisi (200 müşteri)
├── requirements.txt
└── README.md
```

---

## Kurulum ve Çalıştırma

```bash
# 1) Bağımlılıkları yükleyin
pip install -r requirements.txt

# 2) Jupyter'i başlatın
jupyter notebook musteri_segmentasyonu.ipynb
```

Ardından defterde **Kernel → Restart & Run All** ile tüm hücreleri sırayla çalıştırın.
Defter tamamen tekrarlanabilirdir (`RANDOM_STATE = 42`).

---

## Sonuçların Özeti

- **Optimal K = 5**: Silhouette eğrisi K=5 ve K=6'da neredeyse eşittir; parsimonluk
  ve bu veri setinin bilinen beş-segment yapısı gereği **5** seçildi.
- **PCA**, yalnızca 2 bileşenle bilginin büyük kısmını koruyarak kümeleri 2 boyutta
  görselleştirmemizi sağladı.
- 8 algoritmanın iç geçerlilik indeksleriyle karşılaştırması:

  | Algoritma | Küme | Silhouette ↑ | Calinski-Harabasz ↑ | Davies-Bouldin ↓ |
  |-----------|:---:|:---:|:---:|:---:|
  | **K-Means** | 5 | **0.417** | 125.1 | 0.875 |
  | Affinity Propagation | 5 | 0.409 | 121.6 | 0.902 |
  | Fuzzy C-Means | 5 | 0.405 | ~120 | ~0.89 |
  | Hiyerarşik | 5 | 0.390 | 107.8 | 0.916 |
  | GMM | 5 | 0.376 | 105.0 | 0.890 |
  | Spectral | 5 | 0.329 | 77.0 | 1.029 |
  | DBSCAN | 5 | 0.194 | 31.1 | 1.115 |
  | OPTICS* | 6 | 0.498* | 185.7* | 0.684* |

  \* OPTICS'in yüksek skoru yanıltıcıdır: 46 noktayı *gürültü* sayıp dışladığı için
  yalnızca en temiz çekirdeği puanlar. **Tüm müşterileri kümeleyen** algoritmalar
  arasında **K-Means** en iyisidir.

- **K-Means / GMM / FCM / Hiyerarşik** en tutarlı, yüksek kaliteli kümeleri üretti.
  **DBSCAN / OPTICS** aykırı değer tespitinde değerli ama tek küresel `eps` nedeniyle
  bu veride daha zayıf — ders notuyla örtüşen öğretici bir sonuç. Optimal K ayrıca
  **Gap istatistiği** ile, kalite ise **Dunn** ve **RUI** (entropi temelli, hocanın
  kendi indeksi) ile de değerlendirildi.

### Keşfedilen 5 segment

| Segment | Yaş | Gelir | Harcama | İş adı |
|---------|:---:|:---:|:---:|--------|
| 0 | ~46 | düşük | düşük | 💰 Dikkatli Tutumlu |
| 1 | ~25 | orta | yüksek | 🎯 Genç Savurgan |
| 2 | ~33 | yüksek | yüksek | 💎 Premium / Hedef Kitle |
| 3 | ~40 | yüksek | düşük | 🧊 Tutumlu Varlıklı |
| 4 | ~56 | orta | orta | 🛒 Standart Çoğunluk |

Her segment için defterde somut pazarlama stratejileri (VIP sadakat, indirim
kampanyaları, çapraz satış vb.) önerilmiştir.

---

## Notlar

- Cinsiyet, mesafe temelli kümelemede küme yapısını bozmamak için sürekli davranışsal
  özelliklerden (Yaş, Gelir, Harcama) ayrı tutulup yalnızca **segment profillemede**
  kullanılmıştır.
- Veri kaynağı: yaygın olarak kullanılan açık "Mall_Customers.csv" (Kaggle/UCI
  kökenli) genel bir kopyadan indirilir.
