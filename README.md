# Topal Mod – GTA San Andreas

![Topal Mod](resimler/acilis.jpg)

[itsTopal](https://www.youtube.com/@itsTopal) kanalı için hazırlanmış **hayran yapımı** bir GTA San Andreas dönüşümü. Karakterden menüye, şehirdeki tabelalardan ana görevlere kadar oyunun büyük bölümünü değiştirir.

**Yapımcı: evgalli**

## İndir

| Dosya | Kimler için |
|---|---|
| [**Topal_Mod_Kurulum.exe**](https://github.com/efeevgalli/topal-gta-sa-mod/releases/latest/download/Topal_Mod_Kurulum.exe) | Kurulumlu: klasörü bulur, gerekenleri kurar, istersen kaldırır |
| [**Topal_Mod_Kurulumsuz.zip**](https://github.com/efeevgalli/topal-gta-sa-mod/releases/latest/download/Topal_Mod_Kurulumsuz.zip) | Kurulumsuz: içindekileri oyun klasörüne elle kopyalarsın |

İkisinin de içinde mod ve gerekli araçlar hazırdır: CLEO 5.5.1, Mod Loader 0.3.10, SilentPatch ve Widescreen Fix. Ayrıca bir şey indirmen gerekmez.

## Kurulum

**Gereken:** temiz bir GTA San Andreas **1.0 US** (`gta_sa.exe` 14.383.616 bayt). Güncel Steam ve Rockstar sürümlerinin önce 1.0 US'ye düşürülmesi gerekir. Oyunun kendisi bu pakette **yoktur**.

![Kurulum penceresi](resimler/kurulum.png)

**Kurulumlu:** `Topal_Mod_Kurulum.exe` dosyasını aç, oyun klasörünü denetle, **Kur**'a bas.
Program imzasız olduğu için Windows "bilgisayarınızı korudu" uyarısı gösterebilir. Dosyanın bu sayfadan indiğini aşağıdaki SHA-256 değeriyle doğrulayabilirsin.

**Kurulumsuz:** zip'in içindeki her şeyi `gta_sa.exe`'nin yanına kopyala.

**Kaldırma:** kurulum programındaki **Kaldır** düğmesi ya da `modloader` içindeki `Topal ...` klasörlerini silmek. Orijinal oyun verileri ve kayıtlar değişmez.

## Neler var?

### Karakter
CJ'nin yerinde Topal: yüz, gözlük, saç, sakal ve kanal logolu tişört.

![Karakter](resimler/karakter.jpg)

### Menü ve yükleme ekranları
![Menü](resimler/menu.jpg)
![Yükleme ekranları](resimler/yukleme_ekranlari.jpg)

### HUD ve harita
Sağ üstte duruma göre ifadesi değişen portre, yeni göstergeler ve mor harita.

![HUD](resimler/hud.jpg)
![Harita](resimler/harita.jpg)

### Şehir
Los Santos, San Fierro, Las Venturas ve kırsalda yüzlerce yeni tabela, reklam panosu ve duvar resmi.

![Los Santos](resimler/sehir_los_santos.jpg)
![Las Venturas](resimler/sehir_las_venturas.jpg)

### Çeteler, polis, dostlar
![Düşmanlar](resimler/dusmanlar.jpg)
![Dostlar](resimler/dostlar.jpg)

### Arabalar
Hikâyede geçen 38 araca yeni boya.

![Arabalar](resimler/arabalar.jpg)

### Ana görevler ve ek görevler
- Ana görevlerin özü aynı kalır; birçoğunun içine yeni adımlar eklendi.
- 100 görevde isteğe bağlı ek görevler var. Yapamazsan ana görev bozulmaz, bitirirsen **ek görev puanı** kazanırsın.
- Oyun **zor** ayarda gelir: süreler kısa, düşmanlar daha dayanıklı ve isabetli, görevlerde aldığın hasar daha fazla.

![Görevler](resimler/gorevler.jpg)

### Hayran evi
Grove Street'te, CJ'in evinin karşısındaki kapalı ev artık açılıyor. Puanlarınla minigun, daha yüksek can sınırı, zırh ve başka şeyler alabilirsin. İçeride atari, yumruk makinesi, şans çarkı, dans pisti ve tekrar yapılabilen ek görevler var.

![Hayran evi](resimler/hayran_evi.jpg)

*Resimlerin bir bölümü oyundan değil, modu hazırlarken üretilen önizlemelerdendir.*

## Tuşlar ve ayarlar

| Tuş | Ne yapar |
|---|---|
| K | Ek görevi geç |
| J | Dans et |
| E / Q | Hayran evinde kullan / kapat |

`modloader\Topal Gorevler\TopalGorev.ini`: `Zorluk=2` zor, `1` normal, `0` kolay · `Icerik=0` görevlerin içi orijinal kalır · `Oda=0` hayran evi kapanır.
Geniş ekran ayarları: `scripts\GTASA.WidescreenFix.ini`.

## Sorun olursa
- **Oyun kayıt açarken kapanıyorsa:** `modloader\Topal Ev` içinde `TopalEv.asi` dosyasının durduğunu denetle. Ev bu dosya olmadan çalışmaz.
- **Uzak dokular titriyorsa:** oyunun görüntü ayarlarında 32 bit çözünürlüğü seç.
- Bir parçayı istemiyorsan `modloader` içindeki klasörünü silmen yeter.

## Emeği geçen araçlar
[CLEO 5](https://github.com/cleolibrary/CLEO5) (MIT) · [Mod Loader](https://github.com/thelink2012/modloader) (MIT) · [SilentPatch](https://github.com/CookiePLMonster/SilentPatch) (MIT) · [Widescreen Fix](https://github.com/ThirteenAG/WidescreenFixesPack) (GPL-3.0). Değiştirilmeden eklendiler, lisans metinleri zip'teki `lisanslar` klasöründedir.

## Not
Resmî değildir; Rockstar Games, Take-Two Interactive ve Topal kanalıyla bağı yoktur. GTA San Andreas ve ilgili markalar sahiplerine aittir. Ücretsizdir, satılamaz. `kaynak` klasöründe modun kendi kodları bulunur; yollar kişiye özel olduğundan olduğu gibi derlenmeyebilir.

<details><summary>SHA-256</summary>

```
b2b9099e905af42a6bd5c135349e2130e5a08822e123d0840f101aaf2887e85d  Topal_Mod_Kurulum.exe
0dd3205b095e91a53cb10f45858a8a2a34c0326da9bc4a1d57db044af7754bcf  Topal_Mod_Kurulumsuz.zip
```
</details>
