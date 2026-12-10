import numpy as np
import pandas as pd
class Urun:
    def __init__(self, urun_adi, kategori, fiyat, stok_miktari, satis_adedi):
        self.urun_adi = urun_adi
        self.kategori = kategori
        self.fiyat = fiyat
        self.stok_miktari = stok_miktari
        self.satis_adedi = satis_adedi

    def bilgileri_goster(self):
        print("Ürün:", self.urun_adi)
        print("Kategori:", self.kategori)
        print("Fiyat:", self.fiyat, "TL")
        print("Stok:", self.stok_miktari)
        print("Satış:", self.satis_adedi)
        


class Market:
    def __init__(self):
        self.urunler = []

    # Yeni ürün ekleme
    def urun_ekle(self, urun):
        self.urunler.append(urun)
        print("Ürün başarıyla eklendi.")

    # Ürünleri listeleme
    def urunleri_listele(self):
        if len(self.urunler) == 0:
            print("Markette ürün bulunmuyor.")
            return

        for urun in self.urunler:
            print("--------------------")
            urun.bilgileri_goster()

    # Ürün silme
    def urun_sil(self, urun_adi):
        for urun in self.urunler:
            if urun.urun_adi.lower() == urun_adi.lower():
                self.urunler.remove(urun)
                print("Ürün silindi.")
                return

        print("Ürün bulunamadı.")

    # Ürün güncelleme
    def urun_guncelle(self, urun_adi, yeni_fiyat, yeni_stok):
        for urun in self.urunler:
            if urun.urun_adi.lower() == urun_adi.lower():
                urun.fiyat = yeni_fiyat
                urun.stok_miktari = yeni_stok
                print("Ürün güncellendi.")
                return

        print("Ürün bulunamadı.")


# Market nesnesi oluşturuyoruz
market = Market()


# Örnek 20 ürün
ornek_urunler = [
    Urun("Süt", "Süt Ürünleri", 35, 25, 40),
    Urun("Peynir", "Süt Ürünleri", 120, 8, 32),
    Urun("Yoğurt", "Süt Ürünleri", 55, 18, 27),
    Urun("Tereyağı", "Süt Ürünleri", 150, 12, 15),
    Urun("Ekmek", "Fırın", 15, 30, 80),
    Urun("Simit", "Fırın", 12, 7, 45),
    Urun("Poğaça", "Fırın", 18, 14, 35),
    Urun("Pirinç", "Bakliyat", 65, 20, 22),
    Urun("Makarna", "Bakliyat", 25, 40, 60),
    Urun("Mercimek", "Bakliyat", 45, 9, 18),
    Urun("Elma", "Meyve", 30, 16, 25),
    Urun("Muz", "Meyve", 50, 6, 38),
    Urun("Portakal", "Meyve", 28, 22, 19),
    Urun("Domates", "Sebze", 35, 5, 42),
    Urun("Salatalık", "Sebze", 25, 13, 30),
    Urun("Patates", "Sebze", 20, 35, 55),
    Urun("Su", "İçecek", 10, 50, 100),
    Urun("Meyve Suyu", "İçecek", 40, 11, 28),
    Urun("Çay", "İçecek", 90, 17, 20),
    Urun("Kahve", "İçecek", 130, 4, 16)
]

# Örnek ürünleri markete ekliyoruz
for urun in ornek_urunler:
    market.urun_ekle(urun)

# NumPy ile stok ve fiyat analizi
def numpy_analizi():

    # Ürünlerin fiyatlarını NumPy dizisine aktarıyoruz
    fiyatlar = np.array([urun.fiyat for urun in market.urunler])

    # Ürünlerin stok miktarlarını NumPy dizisine aktarıyoruz
    stoklar = np.array([urun.stok_miktari for urun in market.urunler])

    # Her ürünün stok değerini hesaplıyoruz
    stok_degerleri = fiyatlar * stoklar

    # Toplam stok değerini hesaplıyoruz
    toplam_stok_degeri = np.sum(stok_degerleri)

    # Ortalama ürün fiyatını hesaplıyoruz
    ortalama_fiyat = np.mean(fiyatlar)

    # En pahalı ürünün fiyatını buluyoruz
    en_pahali_fiyat = np.max(fiyatlar)

    # En ucuz ürünün fiyatını buluyoruz
    en_ucuz_fiyat = np.min(fiyatlar)

    print("\n===== NUMPY STOK ANALİZİ =====")
    print("Toplam stok değeri:", toplam_stok_degeri, "TL")
    print("Ortalama ürün fiyatı:", round(ortalama_fiyat, 2), "TL")
    print("En pahalı ürün:", en_pahali_fiyat, "TL")
    print("En ucuz ürün:", en_ucuz_fiyat, "TL")


# Pandas ile ürünleri tabloya dönüştürme
def pandas_analizi():

    veriler = []

    for urun in market.urunler:
        veriler.append({
            "Ürün Adı": urun.urun_adi,
            "Kategori": urun.kategori,
            "Fiyat": urun.fiyat,
            "Stok": urun.stok_miktari,
            "Satış Adedi": urun.satis_adedi
        })

    df = pd.DataFrame(veriler)

    print("\n===== PANDAS ÜRÜN TABLOSU =====")
    print(df)


# Stok miktarı 10'un altında olan ürünleri bulma
def kritik_stoklari_listele():
    veriler = []
    for urun in market.urunler:
        veriler.append({
            "Ürün Adı": urun.urun_adi,
            "Kategori": urun.kategori,
            "Fiyat": urun.fiyat,
            "Stok": urun.stok_miktari,
            "Satış Adedi": urun.satis_adedi
        })

    df = pd.DataFrame(veriler)
    kritik_urunler = df[df["Stok"] < 10]
    print("\n===== KRİTİK STOKTAKİ ÜRÜNLER =====")
    print(kritik_urunler)
# Kategorilere göre toplam satış gelirini hesaplama
def kategori_satis_analizi():

    veriler = []

    for urun in market.urunler:
        veriler.append({
            "Ürün Adı": urun.urun_adi,
            "Kategori": urun.kategori,
            "Fiyat": urun.fiyat,
            "Satış Adedi": urun.satis_adedi
        })

    df = pd.DataFrame(veriler)

    # Her ürünün satış gelirini hesaplıyoruz
    df["Satış Geliri"] = df["Fiyat"] * df["Satış Adedi"]

    # Kategorilere göre gelirleri topluyoruz
    kategori_gelirleri = df.groupby("Kategori")["Satış Geliri"].sum()

    print("\n===== KATEGORİ BAZLI SATIŞ GELİRLERİ =====")
    print(kategori_gelirleri)

# En çok satılan 5 ürünü bulma
def en_cok_satilan_urunler():
    veriler = []
    for urun in market.urunler:
        veriler.append({
            "Ürün Adı": urun.urun_adi,
            "Kategori": urun.kategori,
            "Satış Adedi": urun.satis_adedi
        })
    df = pd.DataFrame(veriler)

    # Satış adedine göre büyükten küçüğe sıralıyoruz
    sirali_urunler = df.sort_values(
        by="Satış Adedi",
        ascending=False
    )
    # İlk 5 ürünü alıyoruz
    ilk_bes = sirali_urunler.head(5)
    print("\n===== EN ÇOK SATILAN 5 ÜRÜN =====")
    print(ilk_bes)

# Ürünlerin satış performansını değerlendirme
def satis_performansi_analizi():
    veriler = []
    for urun in market.urunler:
        if urun.satis_adedi < 20:
            performans = "Düşük"
        elif urun.satis_adedi <= 40:
            performans = "Orta"
        else:
            performans = "Yüksek"
        veriler.append({
            "Ürün Adı": urun.urun_adi,
            "Satış Adedi": urun.satis_adedi,
            "Performans": performans
        })

    df = pd.DataFrame(veriler)
    print("\n===== SATIŞ PERFORMANSI =====")
    print(df)

# Konsol menüsü
def menu():
    while True:
        print("\n===== AKILLI MARKET STOK ANALİZ SİSTEMİ =====")
        print("1 - Ürünleri Listele")
        print("2 - Ürün Ekle")
        print("3 - Ürün Sil")
        print("4 - Ürün Güncelle")
        print("5 - Çıkış")
        print("6 - NumPy Stok Analizi")
        print("7 - Pandas Ürün Tablosu")
        print("8 - Kritik Stokları Listele")
        print("9 - Kategori Satış Analizi")
        print("10 - En Çok Satılan 5 Ürün")
        print("11 - Satış Performansı Analizi")

        secim = input("İşlem seçiniz: ")

        if secim == "1":
            market.urunleri_listele()
        elif secim == "2":
            try:
                ad = input("Ürün adı: ")
                kategori = input("Kategori: ")
                fiyat = float(input("Fiyat: "))
                stok = int(input("Stok miktarı: "))
                satis = int(input("Satış adedi: "))
                if fiyat < 0 or stok < 0 or satis < 0:
                    print("Değerler negatif olamaz.")
                else:
                    yeni_urun = Urun(ad, kategori, fiyat, stok, satis)
                    market.urun_ekle(yeni_urun)
            except ValueError:
                print("Lütfen sayısal alanlara geçerli sayı giriniz.")
        elif secim == "3":
            ad = input("Silmek istediğiniz ürün: ")
            market.urun_sil(ad)
        
        elif secim == "4":
            try:
                ad = input("Güncellemek istediğiniz ürün: ")
                yeni_fiyat = float(input("Yeni fiyat: "))
                yeni_stok = int(input("Yeni stok miktarı: "))
                if yeni_fiyat < 0 or yeni_stok < 0:
                    print("Değerler negatif olamaz.")
                else:
                    market.urun_guncelle(ad, yeni_fiyat, yeni_stok)
            except ValueError:
                print("Lütfen geçerli sayısal değerler giriniz.")
        elif secim == "6":
           numpy_analizi()
        elif secim == "7":
           pandas_analizi()
        elif secim == "8":
            kritik_stoklari_listele()
        elif secim == "9":
            kategori_satis_analizi()
        elif secim == "10":
            en_cok_satilan_urunler()
        elif secim == "11":
            satis_performansi_analizi()
        elif secim == "5":
            print("Programdan çıkılıyor...")
            break

        else:
            print("Geçersiz seçim. Tekrar deneyiniz.")


# Programı başlat
menu()
