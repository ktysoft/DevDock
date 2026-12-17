# Güvenlik politikası

## Desteklenen sürümler
DevDock henüz yayınlanmadı. İlk sürüm çıktığında desteklenen sürümler burada listelenecek.

## Açık bildirme
Güvenlik açığını **herkese açık bir issue olarak açmayın.** Bunun yerine GitHub'ın özel bildirim özelliğini kullanın:
**Security** sekmesi > **Report a vulnerability**.

Bildiriminize şunları ekleyin:
- Etkilenen bileşen (ör. Git motoru, hesap doğrulama, başlatıcı, IPC)
- Yeniden üretme adımları ve beklenen/gerçekleşen davranış
- Olası etki

Bildirimde gerçek token, parola veya özel anahtar paylaşmayın.

## Kapsam
Özellikle önemsenen alanlar ([`docs/10-security.md`](docs/10-security.md)):
- Yanlış GitHub hesabıyla uzak depoya yazma
- Token veya kimlik bilgisinin log, SQLite, komut argümanı ya da arayüze sızması
- Güvenilmeyen repo içeriği (README, Git config, URL) üzerinden komut çalıştırma
- Veri kaybına yol açan Git işlemleri
