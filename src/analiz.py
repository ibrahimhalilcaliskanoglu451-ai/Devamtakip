"""Analiz modülü: devamsızlık durumunu ve dönem sonu tahminini hesaplar."""

TOPLAM_DERS_SAATI = 56  # Dönem boyunca toplam ders saati (4 saat x 14 hafta)
SINIR_ORANI = 0.30      # İzin verilen en yüksek devamsızlık oranı
SINIR_SAATI = TOPLAM_DERS_SAATI * SINIR_ORANI


def tahmini_devamsizlik(ogrenci, gecen_saat):
    """Mevcut hız sürerse dönem sonundaki devamsızlık saatini tahmin eder."""
    return ogrenci.devamsizlik_orani(gecen_saat) * TOPLAM_DERS_SAATI


def durum_belirle(ogrenci, gecen_saat):
    """Durumu 'KALDI', 'RISKLI' veya 'NORMAL' olarak döndürür."""
    if ogrenci.devamsizlik_saati > SINIR_SAATI:
        return "KALDI"
    if tahmini_devamsizlik(ogrenci, gecen_saat) > SINIR_SAATI:
        return "RISKLI"
    return "NORMAL"


def analiz_yap(ogrenciler, gecen_saat):
    """Her öğrenciyi analiz eder; en riskli en başta olacak şekilde sıralar."""
    sonuclar = []
    for ogrenci in ogrenciler:
        sonuclar.append({
            "ogrenci": ogrenci,
            "durum": durum_belirle(ogrenci, gecen_saat),
            "tahmin": tahmini_devamsizlik(ogrenci, gecen_saat),
        })
    # lambda: her sonuçtan "tahmin" değerini alan tek satırlık fonksiyon
    sonuclar.sort(key=lambda sonuc: sonuc["tahmin"], reverse=True)
    return sonuclar


def rapor_satirlari(sonuclar, gecen_saat):
    """Sonuçları ekrana ve dosyaya yazılacak metin satırlarına çevirir."""
    satirlar = [
        f"DEVAMSIZLIK RİSK RAPORU ({gecen_saat}/{TOPLAM_DERS_SAATI} saat)",
        f"Sınır: {SINIR_SAATI:.1f} saat (%{SINIR_ORANI * 100:.0f})",
        "-" * 62,
    ]
    for sonuc in sonuclar:
        satirlar.append(f"{sonuc['durum']:<7}{sonuc['ogrenci']}"
                        f"  tahmin: {sonuc['tahmin']:.1f}")
    durumlar = [sonuc["durum"] for sonuc in sonuclar]
    satirlar.append("-" * 62)
    satirlar.append(f"Özet: {durumlar.count('KALDI')} kaldı, "
                    f"{durumlar.count('RISKLI')} riskli, "
                    f"{durumlar.count('NORMAL')} normal")
    return satirlar
