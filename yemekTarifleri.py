import os

klasor = "Dosyalar"

bilgilerDosyasi = os.path.join(klasor, "bilgiler.txt")
tariflerDosyasi = os.path.join(klasor, "tarifler.txt")

def dosyaOlustur():
    dosya = open(bilgilerDosyasi, "w", encoding="utf-8")
    dosya2 = open(tariflerDosyasi, "w", encoding="utf-8")
    dosya.close()
    dosya2.close()

def ilkBilgileriGir():
    dosya = open(bilgilerDosyasi, "a", encoding="utf-8")
    dosya.write("mtamer93|Metehan Tamer\n")

    dosya2 = open(tariflerDosyasi, "a", encoding="utf-8")
    dosya2.write("mtamer93|Mercimek Çorbası|Mercimek, soğan, yağ|Malzemeleri pişir ve blenderdan geçir|30 dakika\n")

    dosya.close()
    dosya2.close()

def kullaniciVeTarifEkle():
    kullaniciAdi = input("Kullanıcı adınız: ")
    if kullaniciAdiBul(kullaniciAdi) != "Kullanıcı bulunamadı":
        print("Bu kullanıcı adı zaten kayıtlı!")
        return
    
    isim = input("Adınız ve soyadınız: ")
    yemekAdi = input(f"Yemek Adı: ")
    malzemeler = input(f"Malzemeler: ")
    hazirlanisi = input(f"Hazırlanışı: ")
    pisirmeSuresi = input(f"Pişirme Süresi: ")

    print("-----------------------------")

    if kullaniciAdi != "" and isim != "" and yemekAdi != "" and malzemeler != "" and hazirlanisi != "" and pisirmeSuresi != "":
        with open(bilgilerDosyasi, "a", encoding="utf-8") as dosya:
            dosya.write(f"{kullaniciAdi}|{isim}\n")
        with open(tariflerDosyasi, "a", encoding="utf-8") as dosya2:
            dosya2.write(f"{kullaniciAdi}|{yemekAdi}|{malzemeler}|{hazirlanisi}|{pisirmeSuresi}\n")
        print("Kullanıcı ve tarif başarıyla eklendi.")

def kullaniciAdiBul(kullaniciAdi):

    with open(bilgilerDosyasi, "r", encoding="utf-8") as dosya:

        for satir in dosya:

            bilgiler = satir.strip().split("|")

            if bilgiler[0] == kullaniciAdi:
                return bilgiler[1]

    return "Kullanıcı bulunamadı"

def tumBilgileriListele():
    try:
        with open(tariflerDosyasi, "r", encoding="utf-8") as dosya:
            tarifler = dosya.readlines()

        if len(tarifler) == 0:
            print("Henüz kayıtlı yemek tarifi bulunmuyor.")
            return

        print("\n====== YEMEK TARİFLERİ ======")

        for i, tarif in enumerate(tarifler, start=1):

            bilgiler = tarif.strip().split("|")

            print(f"\nTarif No: {i}")
            print(f"Kullanıcı Adı: {bilgiler[0]}")
            print(f"Kullanıcı Adı ve Soyadı: {kullaniciAdiBul(bilgiler[0])}")
            print(f"Yemek Adı: {bilgiler[1]}")
            print(f"Malzemeler: {bilgiler[2]}")
            print(f"Hazırlanışı: {bilgiler[3]}")
            print(f"Pişirme Süresi: {bilgiler[4]}")

            print("-----------------------------")

    except FileNotFoundError:
        print("Tarif dosyası bulunamadı.")

def kullaniciVeTarifSil():

    kullaniciAdi = input("Silmek istediğiniz kullanıcı adı: ")

    kullaniciBulundu = False

    # Kullanıcı dosyasını oku
    try:
        with open(bilgilerDosyasi, "r", encoding="utf-8") as dosya:
            kullanicilar = dosya.readlines()

        yeniKullanicilar = []

        for satir in kullanicilar:
            bilgiler = satir.strip().split("|")

            if bilgiler[0] == kullaniciAdi:
                kullaniciBulundu = True
            else:
                yeniKullanicilar.append(satir)

        if kullaniciBulundu:
            with open(bilgilerDosyasi, "w", encoding="utf-8") as dosya:
                dosya.writelines(yeniKullanicilar)

            # Tarif dosyasını oku
            with open(tariflerDosyasi, "r", encoding="utf-8") as dosya:
                tarifler = dosya.readlines()

            yeniTarifler = []

            for satir in tarifler:
                bilgiler = satir.strip().split("|")

                if bilgiler[0] != kullaniciAdi:
                    yeniTarifler.append(satir)

            with open(tariflerDosyasi, "w", encoding="utf-8") as dosya:
                dosya.writelines(yeniTarifler)

            print("Kullanıcı ve tarif başarıyla silindi.")

        else:
            print("Kullanıcı bulunamadı.")

    except FileNotFoundError:
        print("Dosya bulunamadı.")

def kullaniciVeTarifGuncelle():

    kullaniciAdi = input("Güncellemek istediğiniz kullanıcı adı: ")

    kullaniciBulundu = False
    yeniTarifler = []

    try:
        with open(tariflerDosyasi, "r", encoding="utf-8") as dosya:
            tarifler = dosya.readlines()

        for satir in tarifler:

            bilgiler = satir.strip().split("|")

            if bilgiler[0] == kullaniciAdi:

                kullaniciBulundu = True

                print("\nMevcut Tarif Bilgileri")
                print("-----------------------------")
                print(f"Yemek Adı: {bilgiler[1]}")
                print(f"Malzemeler: {bilgiler[2]}")
                print(f"Hazırlanışı: {bilgiler[3]}")
                print(f"Pişirme Süresi: {bilgiler[4]}")

                print("\nYeni Tarif Bilgilerini Giriniz")
                print("-----------------------------")

                yemekAdi = input("Yeni yemek adı: ")
                malzemeler = input("Yeni malzemeler: ")
                hazirlanisi = input("Yeni hazırlanışı: ")
                pisirmeSuresi = input("Yeni pişirme süresi: ")

                if yemekAdi != "" and malzemeler != "" and hazirlanisi != "" and pisirmeSuresi != "":

                    yeniTarifler.append(
                        f"{kullaniciAdi}|{yemekAdi}|{malzemeler}|{hazirlanisi}|{pisirmeSuresi}\n"
                    )

                    print("\nTarif başarıyla güncellendi.")

                else:
                    yeniTarifler.append(satir)
                    print("\nBoş alan bırakılamaz. Güncelleme iptal edildi.")

            else:
                yeniTarifler.append(satir)

        if kullaniciBulundu:

            with open(tariflerDosyasi, "w", encoding="utf-8") as dosya:
                dosya.writelines(yeniTarifler)

        else:
            print("Kullanıcıya ait tarif bulunamadı.")

    except FileNotFoundError:
        print("Tarif dosyası bulunamadı.")

def anaMenu():
    print("========== YEMEK TARIFI PROGRAMI ==========")
    print("1- Yemek Tariflerini Gör")
    print("2- Yemek Tarifi Ekle")
    print("3- Yemek Tarifi Sil")
    print("4- Yemek Tarifi Güncelle")
    print("5- Çıkış (veya ENTER a bas)")

    secim = input("Seçiminizi Giriniz: ")

    if secim == "1":
        tumBilgileriListele()
    elif secim == "2":
        kullaniciVeTarifEkle()
    elif secim == "3":
        kullaniciVeTarifSil()
    elif secim == "4":
        kullaniciVeTarifGuncelle()
    elif secim == "" or secim =="5":
        print("Program kapatılıyor...")
        exit()
    else:
        print("Geçersiz Seçim")
    anaMenu()

anaMenu()
