# Kullanıcı geçerli bir desen seçeneği girene kadar menüyü tekrarlar
while True:
    desen = input("Lutfen olusturmak istediğiniz deseni giriniz(Lütfen seçenekler arasindan seçiniz):\n1-Satranc Deseni\n2-Bayrak Deseni\n3-Gradyan Gecis\n4-Daire Deseni\nSeçiminiz: ")
    secim = desen.lower().strip() # .strip() başta ve sonda yazılan boşlukları temizler
                                  # .lower() büyük veya küçük harf duyarlılığını ortadan kaldırır

    # Kullanıcı numara (1, 2, 3) veya Türkçe karakterle yazarsa da kabul edilir
    if (secim == "1" or secim == "satranc deseni" or secim == "satranç deseni"):
        secim = "satranc deseni"
        break
    elif(secim == "2" or secim == "bayrak deseni"):
        secim = "bayrak deseni"
        while True:
            cizgi= input("Lutfen yatay veya dikey cizgi seciniz(Y/D): ")
            secim2 = cizgi.lower().strip()
            if(secim2 == "y" or secim2 == "d"):
                break #1. break: İçteki döngüyü bitirir
            else:
                print("Lutfen Y veya D giriniz!")
        break # 2. break: Dışdaki döngüyü bitirir

    elif (secim == "3" or secim == "gradyan gecis" or secim == "gradyan geçiş"):
        secim = "gradyan gecis"
        while True:
            gecis = input("Lutfen yatay veya dikey gecis seciniz(Y/D): ")
            secim3 = gecis.lower().strip()
            if(secim3 == "y" or secim3 == "d"):
                break # İçteki döngüyü bitirir
            else:
                print("Lutfen Y veya D giriniz!")
        break #Dıştaki döngüyü bitirir
    elif (secim == "4" or secim == "daire deseni"):
        secim = "daire deseni"
        break
    else:
        print("Lutfen gecerli bir desen seciniz!") #En başta sunduğumuz seçeneklerden biri yazılmazsa geçerli bir tane yazılmasını söyler.
    
# Boyut bilgisini doğrulayarak alma döngüsü
while True:
    boyut = input("Lutfen gorsel boyutunu giriniz (Örn: 500x500): ")
    try:  #Kod bir geri değer döndüreceği için yanlış bir değer girildiğinde çökmemesi için try-except yapısını kullandık.
        # Girilen metni 'x' harfinden ikiye bölüp map(int, ...) ile her iki parçayı tam sayıya çeviririz
        genislik, yukseklik = map(int,boyut.lower().split("x"))
        if genislik > 0 and yukseklik > 0:
            break
        else:
            print("Sifirdan buyuk sayilar giriniz!") #Yanlış bir değer girildiğinde ValueError hatası vererek uygulamanın çökmesini engelledik
    except ValueError:
        print("Hatalı format! Lütfen araya 'x' koyarak yazın (Örn: 500x500)")

# Bu fonksiyon kullanıcıdan sira numaralı rengin RGB değerlerini (0-255 arası) güvenli şekilde alıp (r, g, b) olarak döndürür
def renk_al(sira): #Her seferinde bütün döngülerde kullanılacak renkleri ayrı ayrı yazmak yerine bir fonksiyonda topladık.
    while True:
            try:
               girdi = input(f"Lutfen kullanılacak {sira}. rengin RGB degerlerini arada bosluk birakarak giriniz: ")
               # Girilen metni boşluklardan bölüp 3 ayrı tam sayıya (R, G, B) dönüştürür
               r, g, b = map(int,girdi.split()) # .split() birden fazla boşluk girildiğinde de hatasız ayırır
               if (0 <= r <= 255 and 0 <= g <= 255 and 0 <= b <= 255): # Her RGB kanalı 1 byte (8 bit) olduğu için 0-255 aralığında olmalıdır
                   return r,g,b
               else:
                   print("Hata: RGB degerleri 0 ile 255 arasinda olmalidir!")
            except ValueError:
                print( "Hatali formatta giris yapildi! Lutfen araya bosluk koyarak 3 adet sayi giriniz (Ornek: 255 150 0)")


if(secim == "satranc deseni"):
    r1, g1, b1 = renk_al(1)
    r2, g2, b2 = renk_al(2)

    kare_genisligi = genislik / 10     #Her karenin 10'a 10'luk olmasını istediğim için genişlik ve yükseklik değerlerini 10'a bölerek 
    kare_yuksekligi = yukseklik / 10   #kaçar tane kare olacağını hesapladık.


    # encoding="ascii" düz metin PPM uyumluluğu, newline="\n" ise tüm sistemlerde standart satır sonu için kullanılır
    with open("proje.ppm","w",encoding="ascii", newline="\n") as dosya: #ppm formatında bir dosya oluşturduk.
        dosya.write("P3\n") # P3: dosyanın düz metin tabanlı renkli PPM görüntüsü olduğunu belirten sihirli sayı
        dosya.write(f"{genislik} {yukseklik}\n")  #En başta kullanıcıdan aldığımız genişlik ve yükseklik değerlerini ppm dosyasının boyutu olarak verdik.
        dosya.write("255\n") # Her renk bileşeninin alabileceği en büyük değer

        for satir in range(yukseklik):
            for sutun in range(genislik):
                # Tam bölme (//) ile pikselin kaçıncı satır ve sütun karesinde olduğu bulunur;
                # kare koordinatlarının toplamı çiftse 1. renk, tekse 2. renk seçilerek dama düzeni oluşturulur
                if((satir // kare_yuksekligi)+ (sutun // kare_genisligi)) % 2 == 0: #Dosyanın satır ve sütun uzunluklarının her bir pixel toplamları çift olan her değerde 1. renk, tek olanlarda 2. renk oluşturduk
                    dosya.write(f"{r1} {g1} {b1} ") # 1. renk piksel (R G B)
                else:
                    dosya.write(f"{r2} {g2} {b2} ") # 2. renk piksel (R G B)
            dosya.write("\n") 

elif (secim == "bayrak deseni"):
    r1, g1, b1 = renk_al(1)
    r2, g2, b2 = renk_al(2)
    r3, g3, b3 = renk_al(3)

    serit_genisligi = genislik / 3  #Deseni üç farklı renkteki eşit genişliklerde/yüksekliklerde çizgiler ile yapmak istediğimiz için genişliği ve yüksekliği 3'e böldük
    serit_yuksekligi = yukseklik / 3

    if(secim2 == "d"):
        with open("proje.ppm","w",encoding="ascii", newline="\n") as dosya:
            dosya.write("P3\n")
            dosya.write(f"{genislik} {yukseklik}\n")
            dosya.write("255\n")

            for satir in range(yukseklik):
                for sutun in range(genislik):
                    # Sütun numarası şerit genişliğine tam bölünerek pikselin 1., 2. veya 3. dikey bölgede olduğu anlaşılır
                    if sutun // serit_genisligi == 0:
                        dosya.write(f"{r1} {g1} {b1} ")
                    elif sutun // serit_genisligi == 1:
                        dosya.write(f"{r2} {g2} {b2} ")
                    else:
                        dosya.write(f"{r3} {g3} {b3} ")

                dosya.write("\n") # Bir satırdaki tüm pikseller bitince aynı satırdan devam etmemesi için "\n" ile alt satıra geçtik
    else:
        with open("proje.ppm","w",encoding="ascii", newline="\n") as dosya: 
                    dosya.write("P3\n")
                    dosya.write(f"{genislik} {yukseklik}\n")
                    dosya.write("255\n")
        
                    for satir in range(yukseklik):
                        for sutun in range(genislik):
                            # Satır numarası şerit yüksekliğine tam bölünerek pikselin 1., 2. veya 3. yatay bölgede olduğu anlaşılır
                            if satir // serit_yuksekligi == 0:
                                dosya.write(f"{r1} {g1} {b1} ")
                            elif satir // serit_yuksekligi == 1:
                                dosya.write(f"{r2} {g2} {b2} ")
                            else:
                                dosya.write(f"{r3} {g3} {b3} ")
        
                        dosya.write("\n") # Bir satırdaki tüm pikseller bitince aynı satırdan devam etmemesi için "\n" ile alt satıra geçtik


#Doğrusal Enterpolasyon (Linear Interpolation - LERP)

elif (secim == "gradyan gecis"):
    r1, g1, b1 = renk_al(1)
    r2, g2, b2 = renk_al(2)

    with open("proje.ppm","w",encoding="ascii", newline="\n") as dosya:
                dosya.write("P3\n")
                dosya.write(f"{genislik} {yukseklik}\n")
                dosya.write("255\n")

                for satir in range(yukseklik):
                    for sutun in range(genislik):
                        # oran değeri başlangıçta 0.0, sonda 1.0 olur; iki renk arasındaki geçiş yüzdesini verir
                        if(secim3 == "y"):
                            oran = sutun / (genislik - 1) if genislik > 1 else 0  #Soldan sağa gradyan geçiş formülü (1 pikselde sıfıra bölme hatasını önler)
                        else:
                            oran = satir / (yukseklik - 1) if yukseklik > 1 else 0 #Yukarıdan aşağı gradyan geçiş formülü (1 pikselde sıfıra bölme hatasını önler)
                                 
                        # Başlangıç rengine, iki renk arasındaki farkın oran kadarı eklenerek ara ton bulunur
                        yeni_r = int(r1 + (r2-r1) * oran) #PPM formatı ondalıklı sayı kabul etmediği için integer a çevirdik
                        yeni_g = int(g1 + (g2-g1) * oran)
                        yeni_b = int(b1 + (b2-b1) * oran)

                        dosya.write(f"{yeni_r} {yeni_g} {yeni_b} ")

                    dosya.write("\n")

elif (secim == "daire deseni"):
    r1, g1, b1 = renk_al(1) # Dairenin rengi
    r2, g2, b2 = renk_al(2) # Arka plan rengi

    # Piksel indeksleri 0'dan (boyut - 1)'e kadar gittiği için tam orta nokta (boyut - 1) / 2 ile bulunur
    merkez_x = (genislik - 1) / 2 # Görselin yatay merkez noktası
    merkez_y = (yukseklik - 1) / 2 # Görselin dikey merkez noktası
    # Dikdörtgen görsellerde dairenin kenarlardan taşmaması için küçük olan kenar uzunluğu baz alınır
    yaricap = min(genislik, yukseklik) / 3 # Görselin kısa kenarına göre orantılı yarıçap

    with open("proje.ppm","w",encoding="ascii", newline="\n") as dosya:
        dosya.write("P3\n")
        dosya.write(f"{genislik} {yukseklik}\n")
        dosya.write("255\n")

        for satir in range(yukseklik):
            for sutun in range(genislik):
                # İki nokta arası Öklid (Pisagor) uzaklık formülü: kok((x2 - x1)^2 + (y2 - y1)^2)
                mesafe = ((sutun - merkez_x) ** 2 + (satir - merkez_y) ** 2) ** 0.5 # Her pikselin merkeze uzaklığı (Pisagor)
                if mesafe <= yaricap: # Uzaklık yarıçaptan küçük veya eşitse dairenin içi boyanır
                    dosya.write(f"{r1} {g1} {b1} ")
                else:
                    dosya.write(f"{r2} {g2} {b2} ")

            dosya.write("\n")

print("Gorsel basariyla 'proje.ppm' olarak olusturuldu!")
