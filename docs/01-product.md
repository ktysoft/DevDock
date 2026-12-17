# Ürün gereksinimleri (PRD)
## Hedef
Çok sayıda farklı konumda ve hesapta bulunan yazılım projelerini tek yerden bul, doğru Git hesabını doğrula, son durumu gör, güvenli güncelle ve en fazla iki tıklamayla varsayılan geliştirme ortamına geç. DevDock bir IDE, CLI ürünü, Jira, CRM veya bulut kod barındırma hizmeti değildir.

## Kullanım hikâyeleri
- Kullanıcı ana klasörlerini ekler; otomatik tarama sonucu adayları seçip içeri alır, mevcut projeler kopyalanmaz. Git olmayan yerel proje ve yalnız GitHub'da bulunan uzak proje de kayıt edilebilir.
- Projeyi oyun/mobil/web/masaüstü/e-ticaret/backend-API/AI/IoT-robotik/siber güvenlik/eğitim/kütüphane/otomasyon ve özel türlerden biri veya birkaçı ile etiketler. Ayrı çalışma alanı: kişisel, alınan işler, şirket, ortak, eğitim, deneysel, açık kaynak, özel. Bir proje bir ana çalışma alanına, birden fazla türe ve etikete sahip olabilir. Kullanıcı ikon, renk, sıralama ve kategori yönetebilir.
- Yaşam döngüsü: fikir, planlama, geliştirme, test, onay, yayında, bakım, askıda, tamamlandı, arşiv. Git durumu bağımsızdır. Öncelik, proje notu, son çalışma, bağlantılar, müşteri ve teslim tarihi isteğe bağlı.
- Kullanıcı arar, filtreler, sıralar, listeler/kartlar arasında geçer, sabitler, çoklu seçer, arşivler veya yalnız uygulama kaydını kaldırır. Taşınan yolu yeniden bağlar. Akıllı koleksiyonlar ve kayıtlı filtreler oluşturur.
- GitHub hesapları ayrı tanımlanır; repo URL, owner, kullanılan/ beklenen hesap, commit yazarı, branch/upstream, son commit ve tarih, ahead/behind, değişiklikler aynı panelde. Fetch/pull/push/commit/clone, branch, stash, diff, toplu kontrol. Issues/PR/Actions/release salt-okunur öneri modülü.
- Sağ tık > Kodla aç > IDE/AI; çift tık varsayılan editör. Çalışmaya başla = profil; Projeyi çalıştır = runtime. Yeni/son/seçili Claude oturumu; birden fazla araç başlatma; komutları kullanıcı onaylar.
- Tray, kısayol, kompakt hızlı panel, komut paleti; arka planda kontrol yalnız uygulama çalışırken. Kullanıcı gerçek çıkış yapabilir.
- Project Doctor eksikleri tespit eder; otomatik kurulum/değişiklik yapmaz. Proje hafızası son çalışma, not, görev, karar, proje dokümanı ve manuel/isteğe bağlı AI özet bağlantısı sağlar.
- Servis/port yöneticisi DevDock'un başlattığı süreçleri yönetir; diğer süreçleri salt okunur gösterir. Çalışma süresi tahmini değil manuel/opt-in idle duyarlı takip.
- Alınan işler modülü: müşteri, bedel, tahsilat, teslim, revizyon, bakım, domain/hosting tarihleri, dosya bağlantıları. Muhasebe/CRM değil.

## Sürüm kapsamı
P0–P4 çekirdek MVP; P5–P7 profesyonel 1.0 hedefi (önerilen modüller dahil); P8+ opsiyonel Docker, deployment, AI analiz, cloud sync, eklenti. Kullanıcı daha önce ek seçenekleri ayrı onaylamadığı için varsayılan önerilen kapsam seçilmiştir. P8+ ayrı onay gerektirir.

## Başarı ölçümü
Yerel projeyi klavyeyle veya iki tıkla açma; taze/önbellek durumu ayrımı; iki farklı hesapla eşzamanlı işlemlerde yanlış hesaba yazmama; güvenli update senaryolarında veri kaybı olmaması; offline temel işlevler; 500 proje listesinde hedef akıcılık. Ölçüm yöntemi docs/11-testing.md.
