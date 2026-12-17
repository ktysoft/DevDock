# DevDock

> Dağınık yazılım projelerini tek yerden bul, doğru GitHub hesabıyla güvenle güncelle ve iki tıkla geliştirme ortamına geç.

![Durum](https://img.shields.io/badge/durum-plan%20hazır%20·%20P0%20başlamadı-lightgrey)
![Platform](https://img.shields.io/badge/platform-Windows%2010%2F11%20x64-0078D6)
![Lisans](https://img.shields.io/badge/lisans-MIT-green)
![Stack](https://img.shields.io/badge/stack-Tauri%202%20·%20Rust%20·%20React%20·%20TypeScript-24C8DB)

DevDock; hızlı erişim, proje envanteri, Git/GitHub yönetimi, çoklu hesap, IDE/AI başlatıcısı ve proje hafızasını birleştiren **yerel (local-first), Windows öncelikli bir masaüstü uygulamasıdır**. IDE, CLI ürünü, Jira, CRM veya bulut kod barındırma hizmeti değildir.

> [!NOTE]
> Bu depo şu an **uygulama kodu içermez**. İçinde uygulanabilir teknik şartname, gereksinim matrisi, geliştirme iş akışı ve Claude Code yapılandırması vardır. Uygulama P0 aşamasından itibaren bu planla geliştirilecektir.

## İçindekiler
- [Özellikler](#özellikler)
- [Teknoloji](#teknoloji)
- [Yol haritası](#yol-haritası)
- [Depo yapısı](#depo-yapısı)
- [Başlarken](#başlarken)
- [Claude Code ile geliştirme](#claude-code-ile-geliştirme)
- [Plan doğrulama](#plan-doğrulama)
- [Güvenlik ilkeleri](#güvenlik-ilkeleri)
- [Dokümantasyon](#dokümantasyon)
- [Sınırlar](#sınırlar)
- [Geliştirici](#geliştirici)
- [Lisans](#lisans)

## Özellikler
Planlanan başlıca yetenekler (ayrıntı: [`docs/01-product.md`](docs/01-product.md)):

- **Proje envanteri:** ana klasörleri tarar, adayları seçerek içe alır (projeler kopyalanmaz). Git olmayan yerel projeler ve yalnız GitHub'da bulunan projeler de kaydedilebilir.
- **Düzenleme:** proje türü (web, mobil, oyun, AI, IoT…), çalışma alanı (kişisel, alınan iş, şirket…), etiket, yaşam döngüsü, öncelik, sabitleme, arşiv, akıllı koleksiyonlar ve kayıtlı filtreler.
- **Git ve çoklu GitHub hesabı:** repo sahibi, beklenen hesap, commit yazarı, branch/upstream, ahead/behind ve değişiklikler tek panelde. Fetch, pull (yalnız fast-forward), commit, push, clone, branch, stash, diff ve toplu kontrol. Yanlış hesaba yazmayı önleyen hesap doğrulaması.
- **Başlatıcı:** sağ tık > *Kodla aç* ile IDE veya AI aracı (VS Code, Claude Code vb.), çift tıkla varsayılan editör, çalışma profilleri ve runtime başlatma.
- **Hızlı erişim:** sistem tepsisi, genel kısayol, kompakt hızlı panel ve komut paleti.
- **Project Doctor ve proje hafızası:** eksik araç ve yapılandırma tespiti (otomatik değişiklik yapmaz), notlar, görevler, kararlar ve son çalışma bilgisi.
- **Servis/port yöneticisi** ve isteğe bağlı çalışma süresi takibi.
- **Alınan işler modülü:** müşteri, bedel, tahsilat, teslim, revizyon ve yenileme tarihleri.

## Teknoloji
| Katman | Seçim |
|---|---|
| Masaüstü kabuğu | Tauri 2, Rust stable (MSVC) |
| Arayüz | React, TypeScript (strict), Vite, Tailwind CSS, shadcn/ui, Lucide |
| Veri | SQLite (Rust tarafında tek sahip), migration runner |
| Durum ve veri akışı | TanStack Query, Zustand, Zod |
| Yerelleştirme | i18next (Türkçe / English) |
| Git | Git for Windows CLI, GitHub REST API, hesap bazlı SSH/HTTPS adaptörü |
| Test | Vitest, Testing Library, Rust testleri, Windows entegrasyon smoke testleri |

Kesin sürümler P0'da ADR ve lockfile ile sabitlenir. Mimari ayrıntı: [`docs/03-architecture.md`](docs/03-architecture.md).

## Yol haritası
P0–P4 çekirdek MVP, P5–P7 sürüm 1.0. P8 ayrı onay gerektirir. Kabul kapıları: [`docs/12-roadmap.md`](docs/12-roadmap.md).

| Aşama | Kapsam | Durum |
|---|---|---|
| P0 | İskelet, araç zinciri, CI, IPC sınırı, migration, dil/tema, test altyapısı | Başlamadı |
| P1 | Envanter, tarama, kategori/etiket, proje CRUD, filtre, pin, arşiv | Planlandı |
| P2 | Git motoru, hesaplar, SSH/HTTPS, uzak işlemler | Planlandı |
| P3 | IDE/AI başlatıcı, profiller, runtime | Planlandı |
| P4 | Tepsi, hızlı erişim, kısayol, komut paleti, tek örnek | Planlandı |
| P5 | Doctor, hafıza, AI oturumları, servis/port, GitHub salt-okunur | Planlandı |
| P6 | Müşteri, ödeme, teslim, yenileme, raporlar | Planlandı |
| P7 | Yedekleme, güvenlik incelemesi, performans, erişilebilirlik, imzalı sürüm | Planlandı |
| P8 | Docker, dağıtım, AI özetleri, bulut, eklentiler (isteğe bağlı) | Onay bekliyor |

Güncel durum her zaman [`planning/STATUS.md`](planning/STATUS.md) dosyasındadır.

## Depo yapısı
```
.
├── CLAUDE.md                 # Claude Code için kalıcı proje talimatları
├── AGENTS.md                 # Diğer kodlama ajanları için talimatlar
├── START_PROMPT.md           # İlk Claude Code oturumu (P0) promptu
├── docs/                     # 01–14: ürün, UX, mimari, veri, Git, kimlik, başlatıcı,
│                             #        hafıza, iş modülü, güvenlik, test, yol haritası, yayın, kaynaklar
├── planning/
│   ├── STATUS.md             # Aktif aşama ve oturum günlüğü
│   ├── REQUIREMENTS.csv      # İzlenebilir gereksinim matrisi
│   ├── DECISIONS.md          # ADR ve risk günlüğü
│   └── RELEASE_CHECKLIST.md  # Yayın kontrol listesi
├── .claude/
│   ├── agents/               # Uzman ajanlar: mimar, git, qa, güvenlik, ux
│   ├── rules/                # Backend, frontend ve güvenlik kodlama kuralları
│   ├── skills/               # /devdock-* komutları
│   └── settings.json         # Güvenli izin varsayılanları
├── templates/                # Durum, profil ve oturum notu örnekleri
└── scripts/validate_plan.py  # Plan ve paket yapısı doğrulayıcı
```

P0'dan sonra eklenecek uygulama yapısı (`src/`, `src-tauri/`, `tests/`, `.github/workflows/`) [`docs/03-architecture.md`](docs/03-architecture.md) içinde tanımlıdır.

## Başlarken

### Gereksinimler
- Windows 11 (önerilen) veya Windows 10 x64
- [Git for Windows](https://git-scm.com/download/win)
- [Node.js](https://nodejs.org/) desteklenen LTS sürümü ve npm
- [Rust](https://www.rust-lang.org/tools/install) stable, MSVC araç zinciri
- Visual Studio Build Tools (*Desktop development with C++*) ve Windows SDK
- [WebView2 Runtime](https://developer.microsoft.com/microsoft-edge/webview2/)
- [Claude Code](https://docs.claude.com/en/docs/claude-code/overview)
- İsteğe bağlı: [GitHub CLI](https://cli.github.com/), Python 3 (plan doğrulayıcı için)

### Kurulum
```powershell
git clone https://github.com/kutayozturk/DevDock.git
cd DevDock

# Ortamı kontrol et
git --version; node --version; npm --version
rustc --version; cargo --version; claude --version
```

Uygulamanın derleme ve çalıştırma komutları (`npm ci`, `npm run tauri dev` vb.) P0 tamamlandığında bu bölüme eklenecektir.

## Claude Code ile geliştirme
1. Depo kökünde `claude` komutunu çalıştır.
2. İlk oturumda [`START_PROMPT.md`](START_PROMPT.md) içeriğini gönder veya `/devdock-phase P0` kullan. Claude önce ortamı ve planı kontrol eder, sonra P0'ı uygular.
3. Sonraki oturumlarda `claude --continue` veya `claude --resume` ile devam et.

| Komut | Ne yapar |
|---|---|
| `/devdock-next` | Güncel durumdan sıradaki aşamayı belirler |
| `/devdock-phase <Pn>` | Bir geliştirme aşamasını yürütür |
| `/devdock-review` | Değişiklikleri Git, güvenlik, mimari ve test açısından inceler |
| `/devdock-git-audit` | Git motoru ve çoklu hesap değişikliklerini denetler |
| `/devdock-release` | Yayın öncesi doğrulama kapılarını yürütür |
| `/devdock-session` | Oturumu kapatırken geliştirme kaydını günceller |

Uzman ajanlar `.claude/agents/` altındadır: `devdock-architect`, `devdock-git`, `devdock-qa`, `devdock-security`, `devdock-ux`. Commit ve push hiçbir zaman otomatik yapılmaz.

## Plan doğrulama
```powershell
python scripts/validate_plan.py
```
Gereksinim matrisini, doküman referanslarını, kabul testi kimliklerini ve skill yapısını kontrol eder. Uygulamayı test etmez, ağa çıkmaz, dosya değiştirmez.

## Güvenlik ilkeleri
- Arayüzden doğrudan shell, veritabanı veya token erişimi yoktur; her şey tipli IPC ve backend doğrulamasıyla geçer.
- GitHub kimlik bilgileri yalnız işletim sistemi kasasında tutulur. Log, SQLite, komut argümanı veya arayüzde token bulunmaz.
- Global `gh auth switch` veya global Git yapılandırma değişikliği yapılmaz. Hesap doğrulanmadan uzak depoya yazılmaz.
- Güncelleme yalnız fast-forward'dır. Otomatik push, `reset --hard`, `clean`, force push veya stash yoktur.
- Telemetri varsayılan olarak kapalıdır.

Ayrıntı: [`docs/10-security.md`](docs/10-security.md). Güvenlik açığı bildirimi: [`SECURITY.md`](SECURITY.md).

## Dokümantasyon
| # | Belge | # | Belge |
|---|---|---|---|
| 01 | [Ürün (PRD)](docs/01-product.md) | 08 | [Proje hafızası](docs/08-memory.md) |
| 02 | [UX](docs/02-ux.md) | 09 | [İş modülü](docs/09-business.md) |
| 03 | [Mimari](docs/03-architecture.md) | 10 | [Güvenlik](docs/10-security.md) |
| 04 | [Veri modeli](docs/04-data.md) | 11 | [Test](docs/11-testing.md) |
| 05 | [Git motoru](docs/05-git.md) | 12 | [Yol haritası](docs/12-roadmap.md) |
| 06 | [Hesaplar ve kimlik](docs/06-auth.md) | 13 | [Yayın ve bakım](docs/13-release.md) |
| 07 | [Başlatıcı](docs/07-launcher.md) | 14 | [Kaynaklar](docs/14-references.md) |

Katkı kuralları: [`CONTRIBUTING.md`](CONTRIBUTING.md). Değişiklik geçmişi: [`CHANGELOG.md`](CHANGELOG.md).

## Sınırlar
- PinQuick kaynak kodu mevcut değildir. Aynı kullanım felsefesi hedeflenir, birebir teknik veya görsel kopya değildir.
- Paket sürümleri henüz kilitlenmemiştir; uyumluluk P0'da doğrulanıp lockfile üretilir.
- Gerçek GitHub hesapları, Windows kurulum paketi ve uygulama kodu bu aşamada çalıştırılmamıştır.
- Bulut eşitleme, dağıtım ve eklenti sistemi ileriki aşamalara bırakılmıştır.
- Test kapıları geçmeden hiçbir sürüm hazır sayılmaz.

## Geliştirici
**Kutay Öztürk**

- Web sitesi: [ktysoft.com.tr](https://ktysoft.com.tr)
- GitHub: [@kutayozturk](https://github.com/kutayozturk)
- Depo: [github.com/kutayozturk/DevDock](https://github.com/kutayozturk/DevDock)

## Lisans
DevDock [MIT Lisansı](LICENSE) ile lisanslanmıştır. © 2026 Kutay Öztürk
