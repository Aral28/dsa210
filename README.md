# Trading Behavior Analysis — Kendi Yatırım Davranışımın Veri Analizi

> **DSA 210 Dönem Projesi** · Sabancı Üniversitesi

## 🎯 Motivasyon
Nisan 2026'dan beri Midas üzerinden ABD hisseleri ve ETF'lerle işlem yapıyorum. Bu projede "hangi hisse iyi?" sorusunu değil, **"ben nasıl bir yatırımcıyım?"** sorusunu soruyorum: Kararlarım veriyle bakıldığında rasyonel mi, yoksa davranışsal finansın tarif ettiği hatalara mı düşüyorum?

## 📦 Veri
| Kaynak | İçerik | Dönem |
|---|---|---|
| Midas aylık hesap ekstreleri (kişisel) | 98 emir, 41 nakit/döviz hareketi, aylık portföy snapshot'ları, pozisyonlar, temettüler | Nis–Eki 2026 |
| Yahoo Finance (`yfinance`) | İşlem yaptığım sembollerin günlük fiyatları, SPY/QQQ benchmark, VIX, USD/TRY | Mar 2026 – |

Ham PDF'ler kişisel bilgi içerdiği için repoda **yok**. `src/parse_midas.py` bu PDF'leri anonim CSV'lere çevirir (`data/processed/`).

## ❓ Araştırma Soruları ve Hipotezler
1. **Piyasayı yendim mi?** Aynı nakit akışlarıyla QQQ/SPY al-tut stratejisine kıyasla getirim.
   *H₀: Aktif işlemlerimin getirisi benchmark'tan farklı değildir.*
2. **Disposition effect:** Kazananları erken satıp kaybedenleri elde mi tutuyorum? (Odean, 1998 — PGR vs. PLR)
   *H₀: PGR = PLR*
3. **Overtrading:** Komisyonlar ve işlem sıklığı getirimi ne kadar azaltıyor?
4. **Momentum kovalama:** Alımlarım, hissenin son günlerde yükseldiği dönemlerde mi yoğunlaşıyor?
5. **Kur etkisi:** TL bazında getirim, USD bazındakinden ne kadar farklı?

## 🗂️ Repo Yapısı
```
├── data/
│   ├── raw/          # ham PDF'ler (gitignore'da, commit'lenmez)
│   ├── processed/    # anonim CSV'ler (trades, cash_flows, holdings, ...)
│   └── external/     # yfinance fiyat verisi
├── notebooks/
│   ├── 01_eda.ipynb
│   └── 02_hypothesis_tests.ipynb
├── src/
│   ├── parse_midas.py
│   └── fetch_market_data.py
└── reports/figures/
```

## ▶️ Nasıl Çalıştırılır
```bash
pip install -r requirements.txt
python src/parse_midas.py data/raw data/processed   # (ekstreler sende varsa)
python src/fetch_market_data.py
jupyter notebook notebooks/
```

## 📊 Bulgular
*Yapım aşamasında — analiz ilerledikçe güncellenecek.*

## ⚠️ Sınırlılıklar
- Küçük örneklem (~90 gerçekleşmiş işlem, 7 ay): Sonuçlar genellenemez, kişisel bir vaka çalışmasıdır.
- Portföy değerleri aylık snapshot'lardan geliyor; günlük değer fiyat verisiyle yeniden kurulur.
