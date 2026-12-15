"""Arayüz modülü: konsol menüsü ve kullanıcı girdisinin doğrulanması."""

from pathlib import Path

from src import analiz, veri_islemleri
from src.ogrenci import Ogrenci

KOK_KLASOR = Path(__file__).resolve().parent.parent
VERI_DOSYASI = KOK_KLASOR / "data" / "ogrenciler.csv"
RAPOR_DOSYASI = KOK_KLASOR / "data" / "risk_raporu.txt"
MENU_METNI = """
=== DEVAMTAKİP ===
1) Öğrencileri listele
2) Devamsızlık ekle
3) Yeni öğrenci ekle
4) Risk analizi yap ve rapor oluştur
5) Çıkış"""


def sayi_al(mesaj, en_kucuk, en_buyuk):
    """Aralıkta geçerli bir tam sayı girilene kadar kullanıcıya sorar."""
    while True:
        try:
            sayi = int(input(mesaj))
        except ValueError:
            print("Hata: lütfen bir sayı giriniz.")
            continue
        if en_kucuk <= sayi <= en_buyuk:
            return sayi
        print(f"Hata: sayı {en_kucuk} ile {en_buyuk} arasında olmalı.")


def listele(ogrenciler):
    """Kayıtlı öğrencileri ekrana yazdırır."""
    if not ogrenciler:
        print("Kayıtlı öğrenci yok.")
    for ogrenci in ogrenciler:
        print(ogrenci)


def devamsizlik_ekle(ogrenciler):
    """Numarası girilen öğrenciye devamsızlık saati ekler."""
    numara = input("Öğrenci numarası: ").strip()
    ogrenci = veri_islemleri.ogrenci_bul(ogrenciler, numara)
    if ogrenci is None:
        print("Hata: bu numarada öğrenci yok.")
        return
    saat = sayi_al("Eklenecek saat (1-10): ", 1, 10)
    ogrenci.devamsizlik_ekle(saat)
    print(f"{ogrenci.ad_soyad} için {saat} saat eklendi.")


def ogrenci_ekle(ogrenciler):
    """Kullanıcıdan alınan bilgilerle yeni öğrenci ekler."""
    numara = input("Yeni öğrenci numarası: ").strip()
    ad_soyad = input("Ad soyad: ").strip()
    if not numara or not ad_soyad:
        print("Hata: numara ve ad soyad boş olamaz.")
    elif veri_islemleri.ogrenci_bul(ogrenciler, numara):
        print("Hata: bu numara zaten kayıtlı.")
    else:
        ogrenciler.append(Ogrenci(numara, ad_soyad))
        print("Öğrenci eklendi.")


def analiz_ve_rapor(ogrenciler):
    """Risk analizini yapar, ekrana yazar ve rapor dosyasına kaydeder."""
    gecen_saat = sayi_al("Şu ana kadar işlenen ders saati "
                         f"(1-{analiz.TOPLAM_DERS_SAATI}): ",
                         1, analiz.TOPLAM_DERS_SAATI)
    sonuclar = analiz.analiz_yap(ogrenciler, gecen_saat)
    satirlar = analiz.rapor_satirlari(sonuclar, gecen_saat)
    print("\n".join(satirlar))
    if veri_islemleri.rapor_yaz(RAPOR_DOSYASI, satirlar):
        print(f"Rapor kaydedildi: {RAPOR_DOSYASI.name}")
    else:
        print("Hata: rapor dosyası yazılamadı.")


def calistir():
    """Veriyi yükler, menüyü gösterir, çıkışta veriyi kaydeder."""
    ogrenciler, hatali = veri_islemleri.ogrencileri_oku(VERI_DOSYASI)
    if hatali:
        print(f"Uyarı: {hatali} hatalı satır atlandı (kayıtta silinir).")
    try:
        while True:
            print(MENU_METNI)
            secim = sayi_al("Seçiminiz: ", 1, 5)
            if secim == 1:
                listele(ogrenciler)
            elif secim == 2:
                devamsizlik_ekle(ogrenciler)
            elif secim == 3:
                ogrenci_ekle(ogrenciler)
            elif secim == 4:
                analiz_ve_rapor(ogrenciler)
            elif secim == 5:
                break
    except (EOFError, KeyboardInterrupt):
        print()
    if veri_islemleri.ogrencileri_kaydet(VERI_DOSYASI, ogrenciler):
        print("Değişiklikler kaydedildi. Program kapatıldı.")
    else:
        print("Hata: veri dosyası kaydedilemedi.")
