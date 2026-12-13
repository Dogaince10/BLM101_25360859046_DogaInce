# BLM101 Bilgisayar Mühendisliğine Giriş — Dönem Projesi

## Öğrenci Bilgileri

- **Ad Soyad:** Doğa İnce
- **Öğrenci Numarası:** 25360859046
- **Üniversite / Bölüm:** Bursa Teknik Üniversitesi — Bilgisayar Mühendisliği
- **Ders:** BLM101 Bilgisayar Mühendisliğine Giriş

---

## Proje Konusu

**2. Proje (Son Rakamı 1 veya 6 olanlar):** Görsel Veri Temsili ve Piksel Sanatı (RGB & Bitmap) — *Python ile PPM Formatında Görsel Üretici (Pixel Art Generator)*

- **Kitap Referansı:** J. Glenn Brookshear — *Chapter 1 (1.4 Representing Information - Images and Color)*

Bu proje; dijital görüntülerin bilgisayar belleğinde piksel ızgarası (raster/bitmap) ve RGB (Red, Green, Blue) renk değerleri olarak nasıl temsil edildiğini uygulamalı olarak göstermek amacıyla geliştirilmiştir. Program, hiçbir harici görüntü işleme kütüphanesi kullanmadan yalnızca Python'ın standart dosya yazma özellikleriyle düz metin tabanlı **PPM (Portable Pixmap - P3)** formatında görseller üretir.

---

## Depo (Repository) Yapısı

```text
├── src/
│   └── bmg_proje.py   # PPM görsel üretici Python kaynak kodu
├── README.md          # Proje dokümantasyonu
├── .gitignore         # Geçici ve yerel rehber dosyalarını hariç tutma kuralları
└── sunum.pdf          # Konu anlatım sunumu
```

---

## Kurulum ve Çalıştırma

### Gereksinimler

- **Python 3.x** (Python 3.8 veya üzeri önerilir; Python 3.13 ile test edilmiştir.)
- Herhangi bir ek paket veya üçüncü parti kütüphane kurulumu gerekmez.

### Çalıştırma

Proje ana dizinindeyken terminalde aşağıdaki komutu çalıştırın:

```bash
python src/bmg_proje.py
```

Program çalıştırıldığında sırasıyla sizden şu bilgileri ister:

1. **Desen Seçimi:** `1` (`Satranc Deseni`), `2` (`Bayrak Deseni`), `3` (`Gradyan Gecis`) veya `4` (`Daire Deseni`)
2. **Yön Seçimi** *(Bayrak Deseni ve Gradyan Geçiş için)*: Yatay (`Y`) veya Dikey (`D`)
3. **Görsel Boyutu:** `genislikxyukseklik` formatında pozitif tamsayılar (ör. `500x500` veya `20x20`)
4. **RGB Renk Değerleri:** Her renk için `0` ile `255` arasında boşlukla ayrılmış 3 adet tamsayı (ör. `255 0 0`)

İşlem tamamlandığında çalışma dizininde `proje.ppm` adlı resim dosyası oluşturulur. Oluşturulan `.ppm` dosyası metin editörü ile açılarak piksel değerleri incelenebilir veya GIMP, IrfanView, Photoshop, VS Code PPM eklentileri gibi görsel görüntüleyicilerle resim olarak açılabilir.

### Örnek Kullanım

```text
Lutfen olusturmak istediğiniz deseni giriniz(Lütfen seçenekler arasindan seçiniz):
1-Satranc Deseni
2-Bayrak Deseni
3-Gradyan Gecis
4-Daire Deseni
Seçiminiz: 1
Lutfen gorsel boyutunu giriniz (Örn: 500x500): 20x20
Lutfen kullanılacak 1. rengin RGB degerlerini arada bosluk birakarak giriniz: 255 255 255
Lutfen kullanılacak 2. rengin RGB degerlerini arada bosluk birakarak giriniz: 0 0 0
Gorsel basariyla 'proje.ppm' olarak olusturuldu!
```

---

## Proje ve Algoritma Açıklaması

### 1. Kod Mimarisi ve Girdi Doğrulama

Program üç temel aşamadan oluşur:

- **Menü ve Yön Seçimi (`while True`):** Kullanıcının girdiği desen adı veya numarası `.lower().strip()` ile temizlenerek büyük/küçük harf ve baştaki/sondaki boşluk hataları önlenir. Bayrak ve gradyan seçeneklerinde iç içe döngüyle yalnızca `Y` veya `D` girişi kabul edilir.
- **Boyut Alma ve Hata Yakalama (`try-except ValueError`):** Kullanıcının `genislikxyukseklik` biçiminde girdiği boyut metni `split("x")` ile ayrıştırılıp tamsayıya dönüştürülür. Hatalı formatta veya `0` ve negatif değerlerde program çökmeden kullanıcıyı uyararak yeniden girdi ister.
- **`renk_al(sira)` Fonksiyonu:** Farklı desenlerde tekrar tekrar RGB renk bilgisi almak yerine tek bir yardımcı fonksiyonda toplanmıştır. Kullanıcının girdiği 3 sayıyı `split()` ile ayırır, her bileşenin `0 <= değer <= 255` aralığında olduğunu doğrular ve `(r, g, b)` üçlüsünü döndürür.

### 2. PPM (Portable Pixmap — P3) Dosya Formatı

Program, her desen için `proje.ppm` dosyasını ASCII kodlamasıyla oluşturur ve standart **P3** başlık bilgilerini yazar:

```text
P3
<genislik> <yukseklik>
255
R G B R G B ...
```

- **`P3`:** Dosyanın düz metin tabanlı renkli PPM görüntüsü olduğunu belirten sihirli sayı (magic number).
- **`<genislik> <yukseklik>`:** Görselin piksel cinsinden sütun ve satır sayısı.
- **`255`:** Her renk bileşeninin alabileceği en yüksek değer (8-bit renk derinliği).
- **Piksel Matrisi:** Dış döngü satırları (`yukseklik`), iç döngü sütunları (`genislik`) gezerek soldan sağa, yukarıdan aşağıya her pikselin `R G B` değerini dosyaya yazar; her satır sonunda `\n` ile alt satıra geçer.

### 3. Desen Algoritmaları

#### A. Satranç Deseni (`satranc deseni`)
- Kullanıcıdan alınan `genislik` ve `yukseklik` değerleri `10`'a bölünerek `10x10`'luk bir kare ızgarası için `kare_genisligi` ve `kare_yuksekligi` hesaplanır.
- Her pikselin bulunduğu kare koordinatı `(satir // kare_yuksekligi)` ve `(sutun // kare_genisligi)` tam bölme işlemleriyle bulunur.
- İki koordinatın toplamının mod 2 değerine göre (`% 2 == 0`) çift olan karelere 1. renk, tek olan karelere 2. renk atanarak dama/satranç tahtası görünümü elde edilir.

#### B. Bayrak / Çizgili Desen (`bayrak deseni`)
- Kullanıcıdan 3 farklı renk alınır ve görselin boyutu `3`'e bölünerek eşit şerit genişliği (`serit_genisligi = genislik / 3`) veya yüksekliği (`serit_yuksekligi = yukseklik / 3`) hesaplanır.
- **Dikey mod (`D`):** Sütun indeksi `sutun // serit_genisligi` sonucuna göre `0` ise 1. renk, `1` ise 2. renk, aksi hâlde 3. renk yazılır.
- **Yatay mod (`Y`):** Satır indeksi `satir // serit_yuksekligi` sonucuna göre `0` ise 1. renk, `1` ise 2. renk, aksi hâlde 3. renk yazılır.

#### C. İki Renk Arası Gradyan Geçiş (`gradyan gecis`)
- İki renk arasında yumuşak geçiş üretmek için **Doğrusal Enterpolasyon (Linear Interpolation — LERP)** kullanılır.
- Yatay geçişte (`Y`) pikselin konuma göre ilerleme oranı `oran = sutun / (genislik - 1)` (genişlik `1` ise `0`), dikey geçişte (`D`) ise `oran = satir / (yukseklik - 1)` (yükseklik `1` ise `0`) olarak hesaplanır.
- Her renk kanalı için ara değer şu formülle bulunur:
  - `yeni_r = int(r1 + (r2 - r1) * oran)`
  - `yeni_g = int(g1 + (g2 - g1) * oran)`
  - `yeni_b = int(b1 + (b2 - b1) * oran)`
- PPM formatı renk bileşeni olarak yalnızca tamsayı kabul ettiği için elde edilen sonuçlar `int()` ile tam sayıya dönüştürülerek dosyaya yazılır.

#### D. Daire Deseni (`daire deseni`)
- Kullanıcıdan daire rengi (`1. renk`) ve arka plan rengi (`2. renk`) alınır.
- Görselin tam ortası merkez koordinatı olarak hesaplanır: `merkez_x = (genislik - 1) / 2`, `merkez_y = (yukseklik - 1) / 2`.
- Daire yarıçapı, görselin kısa kenarıyla orantılı olarak `yaricap = min(genislik, yukseklik) / 3` biçiminde belirlenir.
- Her pikselin merkeze olan Öklid uzaklığı Pisagor bağıntısıyla (`((sutun - merkez_x) ** 2 + (satir - merkez_y) ** 2) ** 0.5`) hesaplanır; uzaklık `yaricap` değerinden küçük veya eşitse piksel daire rengiyle, değilse arka plan rengiyle boyanır.
