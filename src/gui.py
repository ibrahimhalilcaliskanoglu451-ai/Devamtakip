"""Grafik arayüz modülü: tkinter ile öğrenci tablosu ve düğmeler."""

import tkinter as tk
from tkinter import messagebox, simpledialog, ttk

from src import analiz, veri_islemleri
from src.arayuz import RAPOR_DOSYASI, VERI_DOSYASI
from src.ogrenci import Ogrenci

SUTUNLAR = ("numara", "ad_soyad", "devamsizlik", "durum", "tahmin")
BASLIKLAR = ("Numara", "Ad Soyad", "Devamsızlık (saat)", "Durum", "Tahmin")
RENKLER = {"KALDI": "#F8C9C4", "RISKLI": "#FBE3A6", "NORMAL": "#FFFFFF"}


class Pencere:
    """Ana pencere: öğrenci tablosu, düğmeler ve durum çubuğu."""

    def __init__(self, ogrenciler):
        self.ogrenciler = ogrenciler
        self.kok = tk.Tk()
        self.kok.title("DevamTakip - Devamsızlık Risk Analizi")
        self.kok.geometry("880x470")
        self.kok.protocol("WM_DELETE_WINDOW", self.kapat)
        self.gecen_saat = tk.IntVar(value=28)
        self.durum_yazisi = tk.StringVar(value="Hazır.")
        self.tablo = self.tablo_olustur()
        self.kontrolleri_olustur()
        self.tabloyu_yenile()

    def tablo_olustur(self):
        """Öğrenci tablosunu (Treeview) oluşturup döndürür."""
        tablo = ttk.Treeview(self.kok, columns=SUTUNLAR, show="headings")
        for sutun, baslik in zip(SUTUNLAR, BASLIKLAR):
            tablo.heading(sutun, text=baslik)
            tablo.column(sutun, width=140, anchor="center")
        for durum, renk in RENKLER.items():
            tablo.tag_configure(durum, background=renk)
        tablo.pack(fill="both", expand=True, padx=10, pady=10)
        return tablo

    def kontrolleri_olustur(self):
        """Ders saati kutusunu, düğmeleri ve durum çubuğunu yerleştirir."""
        cerceve = ttk.Frame(self.kok)
        cerceve.pack(fill="x", padx=10)
        ttk.Label(cerceve, text="İşlenen ders saati:").pack(side="left")
        ttk.Spinbox(cerceve, from_=1, to=analiz.TOPLAM_DERS_SAATI, width=5,
                    textvariable=self.gecen_saat,
                    command=self.tabloyu_yenile).pack(side="left", padx=5)
        for yazi, komut in (("Analiz et ve rapor yaz", self.analiz_et),
                            ("Devamsızlık ekle", self.devamsizlik_ekle),
                            ("Yeni öğrenci", self.ogrenci_ekle),
                            ("Öğrenciyi sil", self.ogrenci_sil)):
            ttk.Button(cerceve, text=yazi, command=komut).pack(side="left",
                                                               padx=5)
        ttk.Label(self.kok, textvariable=self.durum_yazisi).pack(
            anchor="w", padx=10, pady=8)

    def gecen_saat_al(self):
        """Kutudaki ders saatini döndürür; geçersizse None döndürür."""
        try:
            saat = self.gecen_saat.get()
        except tk.TclError:
            saat = 0
        if 1 <= saat <= analiz.TOPLAM_DERS_SAATI:
            return saat
        self.durum_yazisi.set("Hata: ders saati "
                              f"1-{analiz.TOPLAM_DERS_SAATI} arasında olmalı.")
        return None

    def tabloyu_yenile(self):
        """Analiz sonuçlarını tabloya yazar; (sonuçlar, saat) döndürür."""
        saat = self.gecen_saat_al()
        if saat is None:
            return None
        sonuclar = analiz.analiz_yap(self.ogrenciler, saat)
        self.tablo.delete(*self.tablo.get_children())
        for sonuc in sonuclar:
            ogr = sonuc["ogrenci"]
            self.tablo.insert(
                "", "end", iid=ogr.numara, tags=(sonuc["durum"],),
                values=(ogr.numara, ogr.ad_soyad, ogr.devamsizlik_saati,
                        sonuc["durum"], f"{sonuc['tahmin']:.1f}"))
        return sonuclar, saat

    def analiz_et(self):
        """Tabloyu yeniler ve risk raporunu dosyaya kaydeder."""
        sonuc = self.tabloyu_yenile()
        if sonuc is None:
            return
        satirlar = analiz.rapor_satirlari(*sonuc)
        if veri_islemleri.rapor_yaz(RAPOR_DOSYASI, satirlar):
            self.durum_yazisi.set(f"Rapor kaydedildi: {RAPOR_DOSYASI.name}")
        else:
            self.durum_yazisi.set("Hata: rapor dosyası yazılamadı.")

    def devamsizlik_ekle(self):
        """Tabloda seçili öğrenciye 1-10 saat devamsızlık ekler."""
        secili = self.tablo.selection()
        if not secili:
            self.durum_yazisi.set("Önce tablodan bir öğrenci seçin.")
            return
        ogrenci = veri_islemleri.ogrenci_bul(self.ogrenciler, secili[0])
        saat = simpledialog.askinteger(
            "Devamsızlık ekle", f"{ogrenci.ad_soyad} için saat (1-10):",
            minvalue=1, maxvalue=10, parent=self.kok)
        if saat:
            ogrenci.devamsizlik_ekle(saat)
            self.tabloyu_yenile()
            self.durum_yazisi.set(f"{ogrenci.ad_soyad} için {saat} saat "
                                  "eklendi.")

    def ogrenci_ekle(self):
        """Kutulardan alınan bilgilerle yeni öğrenci ekler."""
        numara = simpledialog.askstring("Yeni öğrenci", "Numara:",
                                        parent=self.kok) or ""
        ad_soyad = simpledialog.askstring("Yeni öğrenci", "Ad soyad:",
                                          parent=self.kok) or ""
        numara, ad_soyad = numara.strip(), ad_soyad.strip()
        if not numara or not ad_soyad:
            self.durum_yazisi.set("Hata: numara ve ad soyad boş olamaz.")
        elif veri_islemleri.ogrenci_bul(self.ogrenciler, numara):
            self.durum_yazisi.set("Hata: bu numara zaten kayıtlı.")
        else:
            self.ogrenciler.append(Ogrenci(numara, ad_soyad))
            self.tabloyu_yenile()
            self.durum_yazisi.set("Öğrenci eklendi.")

    def ogrenci_sil(self):
        """Tabloda seçili öğrenciyi onay alarak siler."""
        secili = self.tablo.selection()
        if not secili:
            self.durum_yazisi.set("Önce tablodan bir öğrenci seçin.")
            return
        ogrenci = veri_islemleri.ogrenci_bul(self.ogrenciler, secili[0])
        if messagebox.askyesno("Öğrenciyi sil",
                               f"{ogrenci.ad_soyad} silinsin mi?"):
            veri_islemleri.ogrenci_sil(self.ogrenciler, ogrenci.numara)
            self.tabloyu_yenile()
            self.durum_yazisi.set(f"{ogrenci.ad_soyad} silindi.")

    def kapat(self):
        """Verileri CSV'ye kaydeder ve pencereyi kapatır."""
        if not veri_islemleri.ogrencileri_kaydet(VERI_DOSYASI,
                                                 self.ogrenciler):
            messagebox.showerror("Hata", "Veri dosyası kaydedilemedi.")
        self.kok.destroy()


def calistir():
    """Veriyi yükler ve grafik arayüzü başlatır."""
    ogrenciler, hatali = veri_islemleri.ogrencileri_oku(VERI_DOSYASI)
    pencere = Pencere(ogrenciler)
    if hatali:
        pencere.durum_yazisi.set(f"Uyarı: {hatali} hatalı satır atlandı.")
    pencere.kok.mainloop()
