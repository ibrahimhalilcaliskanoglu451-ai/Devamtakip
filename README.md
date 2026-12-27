# DevamTakip – Öğrenci Devamsızlık Takip ve Risk Analizi

**Ders:** Programlama 1 – Dönem Sonu Projesi (Yapay Zekâ Operatörlüğü Programı, MYO)
**Öğretim elemanı:** Öğr. Gör. Halil İbrahim BAYAT · **Dönem:** 2026–2027 Güz

## Problem ve amaç
Bölüm sekreterlikleri ve öğretim elemanları öğrenci devamsızlıklarını çoğunlukla
elle (defter/Excel) takip eder. Öğrenci devamsızlık sınırını **aştıktan sonra**
fark edilir; bu da önlem almayı imkânsız kılar.

DevamTakip, devamsızlık kayıtlarını CSV dosyasında tutar ve **dönem sonu
tahmini** yaparak sınırı aşma riski olan öğrencileri **önceden** uyarır.

**Yenilik:** Yalnızca "kim sınırı aştı" demez; mevcut devamsızlık hızı
sürerse dönem sonunda kaç saate ulaşacağını tahmin eder ve öğrencileri
`KALDI` / `RISKLI` / `NORMAL` olarak sıralar. Rapor dosyaya da yazılır.

## Özellikler
- **Pencereli (grafik) arayüz:** renkli öğrenci tablosu ve düğmeler (tkinter)
- CSV'den öğrenci okuma (hatalı/eksik satırlar atlanır, program çökmez)
- Öğrencileri listeleme, devamsızlık saati ekleme, yeni öğrenci ekleme, öğrenci silme (onaylı)
- Risk analizi: durum + dönem sonu tahmini, en riskliden başlayarak sıralama
- Raporu ekrana yazma ve `data/risk_raporu.txt` dosyasına kaydetme
- Tüm girdiler doğrulanır (sayı aralığı, boş metin, var olmayan numara)

## Kurulum ve çalıştırma
Gerekli: Python 3.8+ (harici kütüphane yok).

```bash
git clone https://github.com/ibrahimhalilcaliskanoglu451-ai/devamtakip.git
cd devamtakip
python main.py          # pencereli arayüz açılır
python main.py konsol   # eski konsol menüsü
```

## Klasör yapısı
```
devamtakip/
├── main.py                  # Programın başlangıç noktası
├── requirements.txt         # Harici kütüphane yok
├── src/
│   ├── ogrenci.py           # Ogrenci sınıfı
│   ├── veri_islemleri.py    # CSV okuma/yazma, öğrenci arama, rapor dosyası
│   ├── analiz.py            # Durum belirleme, dönem sonu tahmini, sıralama
│   ├── arayuz.py            # Konsol menüsü ve girdi doğrulama
│   └── gui.py               # Pencereli arayüz (tkinter, Pencere sınıfı)
├── data/ogrenciler.csv      # Örnek veri
└── docs/                    # Rapor (PDF), sunum, diyagramlar
```

## Ekip ve görevler
| Üye | Sorumlu olduğu bölüm / modül | Teknoloji ve yapılar |
|---|---|---|
| İbrahim Halil Çalışkanoğlu (tek kişilik proje) | `ogrenci.py`, `veri_islemleri.py`, `analiz.py`, `arayuz.py`, `gui.py`, `main.py` | Sınıflar, `tkinter`, `csv` modülü, liste/sözlük, `try/except`, döngüler, sıralama, dosya işlemleri |

## Örnek çıktı
Pencereli arayüz:

![Pencereli arayüz](docs/ornek_gui.png)

Konsol menüsü:

![Konsol çıktısı](docs/ornek_cikti.png)

## Not
Yapay zekâ aracı (Claude) kod taslağı, diyagram ve rapor/sunum taslağı için
yardımcı olarak kullanılmıştır; kodun tamamı incelenmiş ve test edilmiştir.
