# Sunum Savunması — Muhtemel Sorular ve Cevaplar

> Sunumdan önce 2–3 kez oku. Cevapları ezberleme; fikri anla, kendi cümlenle söyle.

---

## A. Temel Kavram Soruları

**S1. Neden denetimsiz öğrenme kullandın? Sınıflandırma yapamaz mıydın?**
Sınıflandırma için her müşterinin "doğru grubu" önceden etiketlenmiş olmalı. Bizim
verimizde böyle bir etiket yok — gerçek hayatta da olmaz. Kümeleme, etiketsiz veride
benzer müşterileri kendiliğinden bir araya getirir; bu yüzden problemin doğası gereği
denetimsiz öğrenme tek doğru yaklaşımdı.

**S2. Denetimli ve denetimsiz öğrenmenin farkı nedir?**
Denetimli öğrenmede girdiyle birlikte doğru cevap (etiket) verilir, model girdiden
cevaba giden ilişkiyi öğrenir (ör. spam/değil). Denetimsizde etiket yoktur; model
verinin içindeki yapıyı (gruplar, örüntüler) kendisi keşfeder.

**S3. Veriyi neden ölçeklendirdin (StandardScaler)?**
Kümeleme algoritmaları noktalar arası **uzaklığa** dayanır. Gelir 15–137 bin aralığında,
yaş 18–70 aralığında; ölçeklemezsek gelir, uzaklık hesabını tek başına domine eder ve
yaş neredeyse hiç etki etmezdi. Z-skoru standardizasyonu ile her özelliği ortalama 0,
standart sapma 1 yaptım; böylece üç özellik de eşit söz hakkına sahip oldu.

**S4. Cinsiyeti neden kümelemede kullanmadın?**
İki nedenle: (1) Kutu grafiğinde harcama davranışı cinsiyete göre anlamlı farklılaşmıyor,
yani ayırt edici bilgi taşımıyor. (2) Cinsiyet kategorik bir değişken; Öklid uzaklığına
dayalı algoritmalarda kategorik değişkenler sorun çıkarır. Bunun yerine cinsiyeti grup
profillerini yorumlarken kullandım. (İstenirse one-hot kodlama veya k-prototypes gibi
karma-veri algoritmalarıyla dahil edilebilirdi — bu bir geliştirme fikri.)

---

## B. Grup Sayısı (K) Soruları

**S5. K=5'e nasıl karar verdin?**
Üç kanıtla: (1) **Dirsek yöntemi** — küme içi hata (WCSS) eğrisindeki kırılma ~5'te.
(2) **Silhouette skoru** — 5 ve 6'da tepe yapıyor (0.417 / 0.428, fark ihmal edilebilir).
(3) Gelir-harcama grafiğinde **gözle görülen 5 doğal öbek**. Skorlar 5 ile 6 arasında
neredeyse eşit olduğu için daha sade ve yorumlanabilir olan 5'i seçtim.

**S6. Silhouette 6'da biraz daha yüksekti; neden 6 seçmedin? (tuzak soru)**
Fark sadece 0.011 — istatistiksel olarak anlamsız denecek kadar küçük. Eşit kalitede
iki seçenek varsa daha az grup tercih edilir (sadelik ilkesi): yorumlaması, sunması ve
iş kararına dönüştürmesi daha kolay. Ayrıca 5 grup, verideki görsel yapıyla birebir uyuşuyor.

**S7. Gap istatistiği ne diyor? Seninkiyle çelişmiyor mu?**
Gap, küme içi dağılımı rastgele üretilmiş veriyle kıyaslar. Bizim veride eğri sürekli
yükseldiği için kesin bir K önermedi. Bu normaldir — hiçbir tek ölçüt mutlak doğru
değildir; bu yüzden kararı birden çok yönteme (Dirsek + Silhouette + görsel yapı)
dayandırdım, Gap'i tamamlayıcı kontrol olarak sundum.

---

## C. Algoritma Soruları

**S8. K-Means nasıl çalışır? Adım adım anlat.**
(1) K tane merkez rastgele seçilir. (2) Her nokta en yakın merkeze atanır.
(3) Her kümenin merkezi, üyelerinin ortalaması olarak güncellenir.
(4) Atamalar değişmeyene kadar 2–3 tekrarlanır. Amaç: küme içi kareli uzaklıklar
toplamını (inertia) en aza indirmek.

**S9. K-Means'in başlangıç merkezlerine duyarlı olduğunu biliyor musun?**
Evet — kötü başlangıç kötü sonuca takılabilir (yerel minimum). Bu yüzden `n_init=10`
kullandım: algoritma 10 farklı rastgele başlangıçla çalışıp en iyi sonucu seçiyor.
Ayrıca `random_state=42` ile sonuçlar tekrarlanabilir.

**S10. K-Means ile GMM / Fuzzy C-Means farkı ne?**
K-Means **kesin (hard)** atama yapar: her müşteri tek bir gruba aittir. GMM ve FCM
**esnek (soft)** atama yapar: her müşteri her gruba bir olasılık/üyelik derecesiyle
aittir (toplamı 1). Sınırda kalan müşteriler için soft yöntemler daha gerçekçi bilgi verir
— örneğin bir müşteri %60 Premium, %40 Standart olabilir.

**S11. DBSCAN nasıl çalışır, neden bu veride zayıf kaldı?**
DBSCAN noktaların yoğunluğuna bakar: yarıçapı `eps` olan komşulukta en az `min_samples`
nokta varsa orası "yoğun"dur ve küme büyür; yalnız kalan noktalar aykırı (-1) sayılır.
Avantajı: küme sayısı istemez, her şekli bulur, aykırıları ayıklar. Bu veride zayıf kaldı
çünkü gruplar farklı yoğunluklarda ve tek bir global `eps` hepsine aynı anda uyamıyor.
`eps`'i k-uzaklık grafiğindeki diz noktasından (~0.6) seçtim.

**S12. OPTICS'in Silhouette'i en yüksekti; neden onu en iyi ilan etmedin? (tuzak)**
Çünkü adil bir kıyas değil: OPTICS 46 müşteriyi (verinin ~%23'ü) aykırı diye dışladı ve
skoru sadece kalan "kolay" çekirdek üzerinden hesaplandı. Tüm 200 müşteriyi gruplayan
yöntemler arasında en iyisi K-Means. Skorları yorumlarken kapsama (kaç noktanın
gruplandığına) bakmak gerekir.

**S13. Hiyerarşik kümelemede Ward bağlantısı ne demek?**
Her birleştirme adımında, küme içi varyansı en az artıracak iki kümeyi birleştirir.
Yani K-Means'in "derli toplu küme" hedefinin hiyerarşik karşılığıdır; dengeli ve
yorumlanabilir gruplar üretir.

**S14. Spectral Clustering / Affinity Propagation nedir kısaca?**
Spectral: veriyi benzerlik grafı olarak görüp bu grafın matematiksel (özvektör)
özelliklerinden yararlanarak böler; iç içe/karmaşık şekilli gruplarda güçlüdür.
Affinity Propagation: noktalar arasında mesaj alışverişi yaparak her grubun
temsilcisini (exemplar) kendisi seçer; grup sayısını önceden istemez.

---

## D. Kalite Ölçütü Soruları

**S15. Silhouette skoru tam olarak neyi ölçüyor?**
Her nokta için iki şeye bakar: kendi grubundakilere ortalama uzaklığı (a) ve en yakın
komşu gruptakilere ortalama uzaklığı (b). Skor = (b−a)/max(a,b). −1 ile +1 arasındadır:
+1'e yakınsa nokta kendi grubuna sıkıca ait, 0 civarındaysa sınırda, negatifse muhtemelen
yanlış gruptadır. Tüm noktaların ortalaması genel kaliteyi verir; bizde 0.417.

**S16. Davies-Bouldin neden düşükken iyi?**
Her grubun "en çok benzediği" komşu grupla benzerlik oranını ölçer: grup içi dağınıklık /
gruplar arası mesafe. Gruplar ne kadar derli toplu ve birbirinden uzaksa bu oran küçülür.
Yani düşük değer = iyi ayrışma. Bizde K-Means 0.875 ile en iyiydi.

**S17. Doğru cevabı bilmiyorsan kaliteyi nasıl ölçtün?**
İç ölçütlerle — bunlar etiket istemez, sadece geometriye bakar: gruplar kendi içinde
sıkı mı (cohesion), birbirinden ayrık mı (separation)? Silhouette, Calinski-Harabasz,
Davies-Bouldin ve Dunn'ı birlikte kullandım. Ayrıca farklı algoritmaların birbirleriyle
uyumunu (ARI ısı haritası) kontrol ettim: bağımsız yöntemler aynı yapıyı buluyorsa sonuç
güvenilirdir — bir nevi çapraz doğrulama mantığı.

**S18. Belirsizlik (RUI) analizinde ne yaptın?**
Her müşterinin, atandığı grubun merkezine uzaklığı (da) ile en yakın diğer grubun
merkezine uzaklığının (dn) oranına baktım. Oran 1'e yaklaşırsa müşteri iki grubun tam
sınırındadır — atama belirsizdir. Müşterilerin yalnızca %2.5'i bu sınır bölgesinde çıktı;
yani atamaların %97.5'i net ve güvenilir.

---

## E. Boyut İndirgeme Soruları

**S19. PCA ne yapıyor? Kümelemeyi PCA üzerinde mi yaptın? (tuzak)**
Hayır — kümelemeyi orijinal 3 boyutlu ölçeklenmiş veride yaptım; PCA'yı **sadece
görselleştirme** için kullandım. PCA, verideki en çok bilgiyi (varyansı) taşıyan yeni
eksenleri bulur; ilk 2 bileşen bilginin %77.6'sını koruyor, bu yüzden 2 boyutlu grafik
güvenilir bir özet.

**S20. t-SNE ile PCA farkı ne? t-SNE'de nelere dikkat etmeli?**
PCA doğrusal ve global yapıyı korur; t-SNE doğrusal değildir, yerel komşulukları korur
ve grupları görsel olarak daha keskin ayırır. Dikkat: t-SNE'de eksenlerin ve gruplar
arası mesafelerin sayısal anlamı yoktur — sadece görselleştirme aracıdır, ben de öyle
kullandım.

---

## F. İş / Yorum Soruları

**S21. Bu analizin alışveriş merkezine somut faydası ne?**
Pazarlama bütçesini körlemesine değil hedefli harcamak: Premium grubu (yüksek gelir +
yüksek harcama) VIP programlarla elde tutulmalı; Tutumlu Varlıklı grup (yüksek gelir +
düşük harcama) en büyük büyüme fırsatı — parası var ama harcamıyor, kişiselleştirilmiş
tekliflerle harekete geçirilebilir. Genç Savurgan gruba taksit/indirim, Dikkatli Tutumlu
gruba fiyat odaklı kampanya uygundur.

**S22. Yarın yeni bir müşteri gelse hangi gruba gireceğini nasıl bulursun?**
Aynı ölçekleyiciyle (scaler.transform) yeni müşterinin yaş-gelir-harcama değerlerini
dönüştürüp eğitilmiş modele `kmeans.predict` ile veririm; en yakın merkezin grubu atanır.
Yeniden eğitim gerekmez.

**S23. Projenin sınırlılıkları neler? Nasıl geliştirirdin?**
(1) Sadece 3 özellik var; satın alma geçmişi, ziyaret sıklığı gibi davranışsal veriler
eklenebilir. (2) 200 müşteri küçük bir örneklem. (3) Cinsiyet gibi kategorik değişkenler
için k-prototypes denenebilir. (4) Segmentler zamanla değişebilir; model periyodik olarak
yeniden eğitilmeli.

---

## G. Veri Soruları

**S24. Veri seti nereden geldi, gerçek mi?**
Evet, müşteri segmentasyonu çalışmalarında yaygın kullanılan, halka açık "Mall Customers"
veri seti — 200 gerçek müşterinin yaş, yıllık gelir ve harcama skoru kayıtları.
Harcama skoru (1–100), alışveriş merkezinin müşteri davranışına göre verdiği bir puandır.

**S25. Eksik veri / aykırı değer kontrolü yaptın mı?**
Evet, ilk adımda kontrol ettim: eksik hücre yok, dağılımlarda bozucu uç değer yok.
Ayrıca DBSCAN ve OPTICS zaten aykırı adaylarını işaretliyor; bunlar da makul sayıdaydı.

---

## Altın Kurallar (sunum anı için)

1. Bilmediğin soru gelirse: "Bu projede o kısmı şu şekilde ele aldım; daha derin
   inceleme gelecek çalışma olarak düşünülebilir" de — uydurma.
2. Her cevabı kendi grafiğine bağla: "5. slaytta görüldüğü gibi..."
3. En güçlü kozun: **farklı algoritmalar aynı 5 grubu buldu** → sonuç tesadüf değil.
4. Sayıları ezberle: 200 müşteri, K=5, Silhouette 0.417, PCA %77.6, zayıf üye %2.5.
