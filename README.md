# Sultan Barrack Han: Döner Fermanı

Tarayıcıda çalışan, üçüncü şahıs kameralı bir aksiyon oyunu. Hatay soslu döneri tüm vatandaşlara sevdir, Dev İskender Paşa'nın sakladığı sos tarifini beş bölümde geri al.

**Bu bir parodidir.** Olaylar, sözler ve dükkân adları kurgudur. Oyunun Tom Barrack, ABD Büyükelçiliği ya da görsellerde geçen markalarla hiçbir bağlantısı yoktur.

## Oynamak

`index.html` dosyasını tarayıcıda aç. Three.js CDN'den yüklendiği için internet bağlantısı gerekir. Bilgisayarda klavye ve fare, iPhone/iPad ve Android'de dokunmatik ile oynanır (iOS 16.4+, yatay ekran önerilir).

| Tuş | İşlev |
|---|---|
| `WASD` | Yürü |
| `Shift` | Koş |
| `Space` | Zıpla |
| Fare | Kamera |
| Sol tık | Fırlat |
| `1`-`4` / tekerlek | Yiyecek seç (ilk dört bölümde birer tane açılır) |
| `Q` | Ferman |
| `E` | Hücum: basılı tutup yeri işaretle, bırak (en az 3 kişi) |
| `M` | Sesi kapat / aç |
| `Esc` | Duraklat |

**Dokunmatik:** sol yarı yürütür (sonuna kadar itince koşar), sağ yarı kamerayı çevirir, dürüm düğmesi fırlatır (basılı tut: seri), alttaki kutular yiyecek seçer.

## Geliştirmek

`src.html` dosyasını düzenle, sonra `python3 build.py` çalıştır. Betik görselleri gömüp `index.html` dosyasını üretir.

`strateji.html`, oyunun sıra tabanlı ilk sürümüdür.

Çizgi ikonlar [Lucide](https://lucide.dev) setinden (ISC lisansı).
