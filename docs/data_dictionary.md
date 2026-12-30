# Veri sözlüğü: bank-full.csv

- Kaynak: UCI Machine Learning Repository, Bank Marketing (CC BY 4.0), bkz. `references.md`
- Toplanma: Portekizli bir bankanın telefonla pazarlama kampanyaları, Mayıs 2008 - Kasım 2010
- Bir satır: bir müşteri ve mevcut kampanyadaki son görüşme
- Boyut: 45.211 satır, 17 sütun (16 girdi + hedef). Tekrar eden satır yok.
- Hedef: `y`; no 39.922 (%88,3), yes 5.289 (%11,7)
- Boş hücre yok. Bazı kategorik sütunlarda eksik bilgi `unknown` olarak yazılmış; aşağıda ayrıca gösterildi.

| Değişken | Açıklama | Tür | Birim / kategoriler | Boş % | unknown % | Rol |
|---|---|---|---|---|---|---|
| age | Yaş | Sayısal | yıl, 18-95 | 0 | - | Öznitelik |
| job | Meslek | Kategorik | 12 kategori | 0 | 0,64 | Öznitelik |
| marital | Medeni durum | Kategorik | married, single, divorced (dul olanlar dahil) | 0 | 0 | Öznitelik |
| education | Eğitim düzeyi | Sıralı | primary, secondary, tertiary, unknown | 0 | 4,11 | Öznitelik |
| default | Temerrüde düşmüş kredisi var mı | Kategorik | yes, no | 0 | 0 | Öznitelik |
| balance | Yıllık ortalama bakiye | Sayısal | avro, -8.019 ile 102.127 arası | 0 | - | Öznitelik |
| housing | Konut kredisi var mı | Kategorik | yes, no | 0 | 0 | Öznitelik |
| loan | İhtiyaç kredisi var mı | Kategorik | yes, no | 0 | 0 | Öznitelik |
| contact | İletişim türü | Kategorik | cellular, telephone, unknown | 0 | 28,80 | Öznitelik |
| day | Son görüşmenin ayın kaçında yapıldığı | Sayısal | gün, 1-31 | 0 | - | Öznitelik |
| month | Son görüşmenin ayı | Kategorik | jan-dec | 0 | 0 | Öznitelik |
| duration | Son görüşmenin süresi | Sayısal | saniye, 0-4.918 | 0 | - | **Dışarıda bırakılan: hedef sızıntısı** |
| campaign | Bu kampanyadaki görüşme sayısı (sonuncusu dahil) | Sayısal | adet, 1-63 | 0 | - | Öznitelik |
| pdays | Önceki kampanyadaki son görüşmeden bu yana geçen süre | Sayısal | gün, -1 = hiç aranmamış (%81,7) | 0 | - | Öznitelik |
| previous | Bu kampanyadan önceki görüşme sayısı | Sayısal | adet, 0-275 | 0 | - | Öznitelik |
| poutcome | Önceki kampanyanın sonucu | Kategorik | success, failure, other, unknown | 0 | 81,75 | Öznitelik |
| y | Vadeli mevduat hesabı açtı mı | Kategorik | yes, no | 0 | 0 | **Hedef** |

Türetilen: `contacted_before` = 1 (pdays ≠ -1) veya 0. Ardından pdays içindeki -1 değerleri 0 yapılır.

`education` sıralı bir değişkendir, ancak `unknown` değerinin sıralamada yeri yoktur; bu yüzden one-hot kodlanır.

`pdays`, `previous` ve `contacted_before` neredeyse aynı bilgiyi taşır (eğitim kümesinde Spearman 0,99). `duration` çıkarıldıktan sonra 16 satır tekrar eder; farklı müşteriler olabilecekleri için tutulurlar.

Kimlik sütunu yoktur. `previous` = 275 tek bir uç değerdir; EDA'da belirtilir.
