"""Ogrenci sınıfı: bir öğrencinin bilgilerini ve devamsızlığını tutar."""


class Ogrenci:
    """Numara, ad-soyad ve toplam devamsızlık saatini saklar."""

    def __init__(self, numara, ad_soyad, devamsizlik_saati=0):
        self.numara = numara
        self.ad_soyad = ad_soyad
        self.devamsizlik_saati = devamsizlik_saati

    def devamsizlik_ekle(self, saat):
        """Öğrencinin devamsızlığını verilen saat kadar artırır."""
        self.devamsizlik_saati += saat

    def devamsizlik_orani(self, gecen_saat):
        """Geçen ders saatine göre devamsızlık oranını (0-1) döndürür."""
        if gecen_saat <= 0:
            return 0.0
        return self.devamsizlik_saati / gecen_saat

    def csv_satiri(self):
        """CSV dosyasına yazılacak değerleri liste olarak döndürür."""
        return [self.numara, self.ad_soyad, self.devamsizlik_saati]

    def __str__(self):
        return (f"{self.numara:<10}{self.ad_soyad:<22}"
                f"{self.devamsizlik_saati:>3} saat")
