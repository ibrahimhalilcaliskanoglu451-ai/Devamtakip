"""Veri işlemleri: CSV okuma/yazma, öğrenci arama ve rapor dosyası."""

import csv

from src.ogrenci import Ogrenci

CSV_BASLIK = ["numara", "ad_soyad", "devamsizlik_saati"]


def ogrencileri_oku(dosya_yolu):
    """CSV'yi okur; (öğrenci listesi, atlanan hatalı satır sayısı) verir."""
    ogrenciler = []
    hatali_satir = 0
    try:
        with open(dosya_yolu, newline="", encoding="utf-8") as dosya:
            for satir in csv.DictReader(dosya):
                try:
                    numara = satir["numara"].strip()
                    ad_soyad = satir["ad_soyad"].strip()
                    saat = int(satir["devamsizlik_saati"])
                    if not numara or not ad_soyad or saat < 0:
                        raise ValueError("Geçersiz öğrenci kaydı")
                    ogrenciler.append(Ogrenci(numara, ad_soyad, saat))
                except (KeyError, ValueError, AttributeError, TypeError):
                    # Bozuk satır tüm programı durdurmasın diye atlanır.
                    hatali_satir += 1
    except FileNotFoundError:
        print("Veri dosyası bulunamadı, boş listeyle başlanıyor.")
    return ogrenciler, hatali_satir


def ogrenci_bul(ogrenciler, numara):
    """Numarası verilen öğrenciyi döndürür; yoksa None döndürür."""
    for ogrenci in ogrenciler:
        if ogrenci.numara == numara:
            return ogrenci
    return None


def ogrenci_sil(ogrenciler, numara):
    """Numarası verilen öğrenciyi listeden siler; silindiyse True verir."""
    ogrenci = ogrenci_bul(ogrenciler, numara)
    if ogrenci is None:
        return False
    ogrenciler.remove(ogrenci)
    return True


def ogrencileri_kaydet(dosya_yolu, ogrenciler):
    """Öğrencileri CSV'ye yazar; başarılıysa True döndürür."""
    try:
        with open(dosya_yolu, "w", newline="", encoding="utf-8") as dosya:
            yazici = csv.writer(dosya)
            yazici.writerow(CSV_BASLIK)
            for ogrenci in ogrenciler:
                yazici.writerow(ogrenci.csv_satiri())
        return True
    except OSError:
        return False


def rapor_yaz(dosya_yolu, satirlar):
    """Rapor satırlarını metin dosyasına yazar; başarılıysa True verir."""
    try:
        with open(dosya_yolu, "w", encoding="utf-8") as dosya:
            dosya.write("\n".join(satirlar) + "\n")
        return True
    except OSError:
        return False
