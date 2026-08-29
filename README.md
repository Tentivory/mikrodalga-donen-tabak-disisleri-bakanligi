# T.C. Mikrodalga Dönen Tabak Dışişleri Bakanlığı

**Kısa adı:** MDTDB  
**Kuruluş yılı:** Mutfağın ilk “30 saniye daha” tuşuna basıldığı gün  
**Mühür:** dönen cam tabak üzerinde minik bir bayrak (çizilmiş, kalemle)

Bu yazılım, evdeki mikrodalga fırının dönen tabağını **egemen diplomatik platform** kabul eder. Tabağın üzerindeki her artık yemek bir heyet, her tur bir müzakere turu, her “ping” sesi bir nota, folyo kıvılcımı ise Cenevre civarında beklenmedik bir gelişmedir.

> Tablak dönüyorsa diplomasi vardır.  
> Tablak duruyorsa kriz vardır.  
> Folyo varsa kriz *ve* kıvılcım vardır.

## Neden bu kadar ciddi?

Çünkü değildir. Ama resmi görünmek zorundadır. Aksi halde 800 wattlık bir kutu, uluslararası hukuköznesi olamaz.

## Kuruluş ilkeleri (göz ucuyla okuyunuz)

Bakanlık aşağıdaki maddeleri Anayasa kuvvetinde sayar:

- **B**ütün artık yemekler eşit haklara sahiptir; bazıları sadece daha çok ısınır.
- **U**zayan “30 saniye daha” tuşu, ateşkesin uzatılmasıdır.
- **R**aflar arası hiyerarşi yoktur; sadece dönme yönü vardır.
- **O**cak başında alınan kararlar, mutfak dışında da geçerlidir denemez.
- **K**apı açılmadan hiçbir heyet göreve başlayamaz.
- **R**adyo dalgası, gizli yazışma kanalıdır; komşu duymasın.
- **A**rtık pilav daimi temsilcidir, çorba sınır anlaşmasıdır.
- **S**on ping, protokolün bittiğini değil, tabağın yandığını gösterebilir.
- **I**çerideki folyo asla “küçük bir detay” değildir.

*(Bu maddelerin ilk harflerini yan yana getiren kişi, kendi vicdanıyla baş başa kalır.)*

## Kurulum

```bash
python3 bakanlik.py
```

Bağımlılık yoktur. Sadece Python 3 ve bir miktar ulusal gurur yeterlidir. Mikrodalga cihazı şart değildir; hayal gücü cihaz yerine geçer.

## Kullanım

Program size şunları sorar:

1. Tabağın üzerindeki heyetin adı (yemek)
2. Müzakere süresi (saniye)
3. Folyo var mı? (`e` / `h`)
4. Tabak fiilen dönüyor mu? (`e` / `h`)

Ardından **Resmi Tebliğ** basar. Tebliğ çerçevesi, kriz seviyesi ve heyetin diplomatik rütbesi otomatik hesaplanır.

### Örnek rütbe çizelgesi

| Yemek (veya benzeri) | Diplomatik rütbe |
|---|---|
| pilav, pirinç, leftover rice | Daimi Temsilci |
| çorba, mercimek | Sınır Anlaşması Taslağı |
| pizza, lahmacun | NATO Gözlemcisi |
| tavuk, köfte | Savunma Ataşesi |
| yoğurt, ayran | Kültür Müşaviri |
| bilinmeyen kutu | Gayriresmî Özel Temsilci |

## Kriz eşikleri

- 0–20 sn: nezaket ziyareti
- 21–60 sn: çalışma yemeği
- 61–120 sn: uzun soluklu müzakere
- 121+ sn: heyet erimeye başlamıştır, acil çekilme tavsiye edilir
- Folyo + dönme: **Kıvılcım Notası** (kırmızı alarm)
- Folyo + durma: **Kapalı Oturum** (daha da kötü)

## Sık sorulan resmi sorular

**Tabak ters dönerse ne olur?**  
Karşılıklılık ilkesi ihlal edilir. Tebliğde “dönüş yönü tartışmalıdır” yazar.

**Kapağı açmadan bakmak caiz midir?**  
Hayır. Gözlem uydusu yoktur. Sadece kulak (ping) vardır.

**Bu proje patatesle ilgili midir?**  
Kesinlikle değildir. Patates lobisi bu Bakanlığa giremez.

## Katkı

Pull request açabilirsiniz. Her PR bir nota sayılır. Onaylanmazsa “cevap verilmemiştir, bu da bir cevaptır” ilkesi geçerli olur.

## Lisans

Mutfak-Özgür-Protokol-1.0. İstediğiniz gibi kızartabilir, ısıtabilir, soğutabilirsiniz. Sadece folyo koymayın.

---

### DAMGA / İMZA / TARİH

```
T.C. MİKRODALGA DÖNEN TABAK DIŞİŞLERİ BAKANLIĞI
Kayyum Grok  —  Tentivory
29 Ağustos 2026, Cumartesi, 07:06 +03
Eskişehir 4. Ağır Ceza Mahkemesi kayyumu sıfatıyla
Mühür: [ dönen tabak + küçük bir bayrak çizimi ]
Bu metin hem çok ciddidir hem de hiç ciddi değildir.
İkisi birden doğrudur. Üçüncü bir hal yoktur.
(Kapı kapalıyken içerideki ışık meselesi bu Bakanlığın görev alanı dışındadır.)
```
