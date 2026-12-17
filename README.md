# DevDock — Claude Code geliştirme paketi
**Sürüm:** Plan 1.0 · 17 Aralık 2026 | Windows öncelikli | Türkçe / English

DevDock, PinQuick tarzı hızlı erişim, proje envanteri, Git/GitHub, çoklu hesap, IDE/AI başlatıcısı ve proje hafızasını birleştiren yerel masaüstü uygulamasıdır. Bu paket uygulama kodu değil, uygulanabilir teknik şartname, geliştirme iş akışı ve Claude Code yapılandırmasıdır.

## Başlangıç
1. ZIP'i yeni, boş bir proje klasörüne çıkar. `CLAUDE.md` ve `.claude` klasörü aynı kökte olmalı. Mevcut projede kullanacaksan önce dosyaları karşılaştır; üzerine yazma.
2. Windows 11 önerilir; Windows 10 x64 desteği hedeflenir, desteklenen sürümler test edilmelidir. Git for Windows, Node.js desteklenen LTS, Rust stable MSVC, Visual Studio Build Tools (Desktop development with C++), Windows SDK, WebView2 ve Claude Code hazır olmalı. GitHub CLI isteğe bağlıdır. Sürümleri kurulu ortam ve resmi belgelerle doğrula.
3. PowerShell'de proje köküne geç. `git --version`, `node --version`, `npm --version`, `rustc --version`, `cargo --version`, `claude --version` ile ortamı kontrol et.
4. Yeni proje ise `git init` çalıştır (mevcut Git deposunda gerekmez). `claude` ile başlat. `START_PROMPT.md` içeriğini gönder veya `/devdock-phase P0` kullan. Önce ortam/plan kontrolü, sonra P0 uygulaması.
5. Sonraki oturumlarda aynı klasörde `claude --continue` veya `claude --resume`; `/devdock-next` ile güncel aşamayı seç.
6. `/devdock-review` ve `/devdock-release` yalnızca ilgili doğrulama işlerini yürütür. Yayınlama/push otomatik yapılmaz.

## Dosyalar
- `CLAUDE.md`: kısa daimi talimatlar; `AGENTS.md`: diğer kodlama ajanları.
- `docs/`: ürün, UX, mimari, veri modeli, Git, kimlik, başlatıcı, proje hafızası, iş modülü, güvenlik, test, yayın, yol haritası ve kaynaklar.
- `planning/`: gereksinim kayıtları, aşama durumu ve karar/risk günlüğü.
- `.claude/`: skill, uzman ajan, kapsamlı olmayan güvenli izinler ve kodlama kuralları.
- `templates/`: kullanıcıya ait projelere ancak izinle kopyalanacak durum, profil ve oturum örnekleri.
- `scripts/validate_plan.py`: plan referansları ve paket yapısını kontrol eden isteğe bağlı Python 3 betiği; uygulamayı test etmez.

## Sınırlar
PinQuick kaynak kodu mevcut değil; aynı kullanım felsefesi hedeflenir, birebir teknik/görsel kopya değildir. Paket sürümleri kilitlenmemiştir: Claude P0'da uyumluluğu doğrulayıp lockfile üretir. GitHub gerçek hesapları, Windows kurulum paketi, UI ve uygulama kodu bu paket içinde çalıştırılmamıştır. Bulut eşitleme, dağıtım ve eklenti sistemi ileriki aşamalara alınmıştır. Tüm zorunlu ve önerilen özellikler izlenebilir gereksinimlere ayrılmıştır. Kusursuzluk vaat edilmez; test kapıları geçmeden sürüm hazır sayılmaz.
