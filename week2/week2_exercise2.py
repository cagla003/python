from abc import ABC, abstractmethod

# Abstract sınıf
class Ozgecmis(ABC):
    @abstractmethod
    def ozgecmis_bilgisi(self):
        pass


# Üst sınıf (Calisan)
class Calisan(Ozgecmis):
    def __init__(self, isim, soyisim, pozisyon):
        self.isim = isim
        self.soyisim = soyisim
        self.pozisyon = pozisyon

    def bilgi_ver(self):
        print(f"İsim: {self.isim}, Soyisim: {self.soyisim}, Pozisyon: {self.pozisyon}")

    def calis(self):
        pass  # alt sınıflar kendi davranışını tanımlar

    def ozgecmis_bilgisi(self):
        print(f"{self.isim} {self.soyisim} için genel özgeçmiş bilgisi.")


# Alt sınıf 1: Mavi Yaka
class MaviYaka(Calisan):
    def __init__(self, isim, soyisim, pozisyon, vardiya):
        super().__init__(isim, soyisim, pozisyon)
        self.vardiya = vardiya  # 3 vardiya

    def calis(self):  # overriding
        return f"{self.isim} {self.soyisim} tezgahta {self.vardiya}. vardiyada çalışıyor."

    def ozgecmis_bilgisi(self):
        print(f"{self.isim} {self.soyisim} (Mavi Yaka) için özgeçmiş bilgisi.")


# Alt sınıf 2: Beyaz Yaka
class BeyazYaka(Calisan):
    def __init__(self, isim, soyisim, pozisyon, vardiya):
        super().__init__(isim, soyisim, pozisyon)
        self.vardiya = vardiya  # 2 vardiya

    def calis(self):  # overriding
        return f"{self.isim} {self.soyisim} masabaşında {self.vardiya}. vardiyada çalışıyor."

    def ozgecmis_bilgisi(self):
        print(f"{self.isim} {self.soyisim} (Beyaz Yaka) için özgeçmiş bilgisi.")


# --- Nesneler oluşturma ---
mavi = MaviYaka("Ali", "Veli", "Operatör", 1)
beyaz = BeyazYaka("Ayşe", "Demir", "Mühendis", 2)

# Bilgi yazdırma
mavi.bilgi_ver()
print(mavi.calis())
mavi.ozgecmis_bilgisi()

print()

beyaz.bilgi_ver()
print(beyaz.calis())
beyaz.ozgecmis_bilgisi()
