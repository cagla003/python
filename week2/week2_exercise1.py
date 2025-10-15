# 1. İnsan Sınıfını Oluşturun
class Insan:
    def __init__(self, isim, yas, cinsiyet):
        self.isim = isim
        self._yas = yas  # Kapsülleme için _ işareti (protected/private)
        self.cinsiyet = cinsiyet

    def bilgi_ver(self):
        print(f"İsim: {self.isim}, Yaş: {self._yas}, Cinsiyet: {self.cinsiyet}")

    # Getter ve Setter metotları
    def get_yas(self):
        return self._yas

    def set_yas(self, yeni_yas):
        if yeni_yas > 0:
            self._yas = yeni_yas
        else:
            print("Yaş negatif olamaz.")

    # Polimorfizm için temel konus metodu
    def konus(self):
        return "İnsan konuşuyor."


# 2. Hoca Sınıfı (Insan'dan Miras Alır)
class Hoca(Insan):
    def __init__(self, isim, yas, cinsiyet, brans):
        super().__init__(isim, yas, cinsiyet)
        self.brans = brans

    # Polimorfizm — konus metodu yeniden tanımlandı
    def konus(self):
        return f"{self.isim} adlı hoca {self.brans} dersini anlatıyor."


# 3. Öğrenci Sınıfı (Insan'dan Miras Alır)
class Ogrenci(Insan):
    def __init__(self, isim, yas, cinsiyet, sinif, okul_no):
        super().__init__(isim, yas, cinsiyet)
        self.sinif = sinif
        self._okul_no = okul_no  # Kapsülleme

    def katil(self):
        return f"{self.isim} adlı öğrenci {self.sinif} sınıfında derse katılıyor."

    # Getter ve Setter metotları
    def get_okul_no(self):
        return self._okul_no

    def set_okul_no(self, yeni_no):
        if yeni_no > 0:
            self._okul_no = yeni_no
        else:
            print("Okul numarası negatif olamaz.")

    # Polimorfizm — konus metodu yeniden tanımlandı
    def konus(self):
        return f"{self.isim} adlı öğrenci konuşuyor."


# 4. Ana Program
if __name__ == "__main__":
    # Nesneleri oluşturma
    insan1 = Insan("Ahmet", 30, "Erkek")
    hoca1 = Hoca("Ayşe", 45, "Kadın", "Matematik")
    ogrenci1 = Ogrenci("Mehmet", 16, "Erkek", "10A", 1234)

    print("📘 Nesnelerin Bilgileri:")
    insan1.bilgi_ver()
    hoca1.bilgi_ver()
    ogrenci1.bilgi_ver()

    print("\n🗣️ Konuşma Metotları (Polymorphism):")
    print(insan1.konus())
    print(hoca1.konus())
    print(ogrenci1.konus())

    print("\n🏫 Öğrenci Metodu:")
    print(ogrenci1.katil())

    print("\n🔒 Kapsülleme (Encapsulation) Örneği:")
    print(f"Öğrenci okul numarası (getter): {ogrenci1.get_okul_no()}")
    ogrenci1.set_okul_no(5678)
    print(f"Yeni okul numarası (setter sonrası): {ogrenci1.get_okul_no()}")

    print(f"İnsan yaşı (getter): {insan1.get_yas()}")
    insan1.set_yas(35)
    print(f"Yeni yaş (setter sonrası): {insan1.get_yas()}")

    print("\n⚠️ Hatalı Değer Denemesi:")
    ogrenci1.set_okul_no(-10)
    insan1.set_yas(-5)
