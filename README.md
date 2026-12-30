# Banka Müşterilerinin Vadeli Mevduat Aboneliğinin Tahmini

FET445 Veri Madenciliği final projesi (bireysel).

Soru: Bir müşterinin vadeli mevduat hesabı açıp açmayacağı, müşteri aranmadan önce tahmin edilebilir mi?

## Kurulum
Python 3.12 veya daha yeni bir sürüm gerekir (3.13 ile denendi).

    python -m venv .venv
    .venv\Scripts\activate
    pip install -r requirements.txt

Linux ve macOS için etkinleştirme komutu: `source .venv/bin/activate`

## Çalıştırma sırası
Not defterleri `notebooks` klasöründen, şu sırayla çalıştırılır:

1. `notebooks/AbdulrahmanSmet_22040101134_BankaAnalizi_FET445_1.ipynb`
2. `notebooks/AbdulrahmanSmet_22040101134_BankaAnalizi_FET445_2.ipynb`

Komut satırından:

    cd notebooks
    jupyter nbconvert --to notebook --execute --inplace AbdulrahmanSmet_22040101134_BankaAnalizi_FET445_1.ipynb
    jupyter nbconvert --to notebook --execute --inplace AbdulrahmanSmet_22040101134_BankaAnalizi_FET445_2.ipynb

## Klasörler
- `data`: ham veri
- `docs`: yönerge, ölçütler, veri sözlüğü ve kaynaklar
- `src/shared.py`: veri okuma, bölme, Pipeline, çapraz doğrulama ve ölçütler
- `reports`: rapor (PDF), sonuç tabloları ve grafikler

## Değerlendirme protokolü
`src/shared.py`: SEED = 42, katmanlı %80/%20 eğitim/test bölmesi, katmanlı 5 katlı çapraz doğrulama. Birincil ölçüt makro F1'dir. Diğer ölçütler ROC-AUC, PR-AUC ve "yes" sınıfının duyarlılığıdır. Test kümesi en sonda, üç yolun kazananları için birlikte ve bir kez kullanılır.

## Veri
`data/bank-full.csv`, UCI Bank Marketing, CC BY 4.0, https://doi.org/10.24432/C5K306

## Hazırlayan
Abdulrahman Smet, 22040101134 (grup adı: BankaAnalizi)
